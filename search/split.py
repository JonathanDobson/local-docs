"""Build per-library collections from the shared one: `python -m search split [slug]`.

Each library's rows (text, vectors, every stored field) are copied out of the shared collection into the
library's own Milvus Lite data dir, with no re-embedding. The shared server and its state file are only
read; everything written goes under .search/libs/<slug>/.
"""
from __future__ import annotations

import json
import time
from collections.abc import Callable

from search import config, indexer, libserver, store
from search.config import Settings

BATCH = 2000
# Every schema field except `sparse`, which the BM25 function regenerates on insert.
COPY_FIELDS = ["id", "library", "version", "path", "file_hash", "breadcrumb", "start_line", "end_line",
               "source_url", "text", "lexical", "dense"]


def state_for(shared_state: dict[str, str], slug: str) -> dict[str, str]:
    """The entries of the shared state file that belong to one library."""
    prefix = f"libraries/{slug}/"
    return {k: v for k, v in shared_state.items() if k.startswith(prefix)}


def _count(c, name: str, expr: str = "") -> int:
    return c.query(name, filter=expr, output_fields=["count(*)"])[0]["count(*)"]


def _dim(c, name: str) -> int:
    for f in c.describe_collection(name)["fields"]:
        if f["name"] == "dense":
            return int(f["params"]["dim"])
    raise SystemExit(f"collection {name} has no dense field")


def _own_count(s: Settings, slug: str) -> int | None:
    """Row count of the library's own collection, or None if it has none."""
    if not (libserver.lib_dir(slug) / "milvus" / "collections" / s.collection / "schema.json").exists():
        return None
    with libserver.temporary_server(s, slug) as c:
        if not c.has_collection(s.collection):
            return None
        store.ensure_loaded(c, s.collection)
        return _count(c, s.collection)


def _copy(s: Settings, shared, slug: str, expected: int, dim: int, log: Callable) -> int:
    expr = f"library == '{slug}'"
    with libserver.temporary_server(s, slug) as c:
        store.create_collection(c, s.collection, dim, partition_key=False,
                                dense_index=s.index_overrides.get(slug, "HNSW"))
        it = shared.query_iterator(s.collection, filter=expr, output_fields=COPY_FIELDS, batch_size=BATCH)
        sample = None
        done = 0
        try:
            while True:
                rows = it.next()
                if not rows:
                    break
                c.insert(s.collection, rows)
                sample = sample or rows[0]["dense"]
                done += len(rows)
                log(f"  {slug}: {done}/{expected}")
        finally:
            it.close()
        c.flush(s.collection)
        got = _count(c, s.collection)
    if got != expected:
        raise SystemExit(f"{slug}: copied {got} rows but the shared collection has {expected}")
    # The server wrote its index files while shutting down. Open the data dir afresh, load the collection
    # and search it: this proves those files load before the copy is reported as done.
    with libserver.temporary_server(s, slug) as c:
        store.ensure_loaded(c, s.collection)
        got = _count(c, s.collection)
        if got != expected:
            raise SystemExit(f"{slug}: {got} rows after reopening, expected {expected}")
        c.search(s.collection, data=[sample], anns_field="dense", limit=1, search_params={"metric_type": "COSINE"})
    return got


def _write_state(s: Settings, slug: str, shared_state: dict[str, str], rows: int) -> None:
    libserver._write_json(libserver.lib_dir(slug) / "state.json", state_for(shared_state, slug))
    libserver.write_meta(slug, chunks=rows)


def split(s: Settings, slug: str | None = None, log: Callable = print) -> dict[str, dict]:
    """Copy each library (or just `slug`) from the shared collection into its own. Returns per slug
    {"rows", "skipped", "seconds"}."""
    shared = store.client(s)
    if not shared.has_collection(s.collection):
        raise SystemExit(f"the shared server has no collection {s.collection}")
    dim = _dim(shared, s.collection)
    sp = config.DATA / "state" / f"{s.collection}.json"
    shared_state = json.loads(sp.read_text()) if sp.exists() else {}
    slugs = sorted({d.parent.name for d in indexer.docs_sets(slug)})
    out: dict[str, dict] = {}
    for lib in slugs:
        t0 = time.time()
        if libserver.read_server(lib):
            raise SystemExit(f"a server for {lib} is running; stop it first (python -m search down)")
        want = _count(shared, s.collection, f"library == '{lib}'")
        if want == 0:
            out[lib] = {"rows": 0, "skipped": True, "seconds": 0.0}
            log(f"{lib}: no rows in the shared collection, skipped")
            continue
        try:
            have = _own_count(s, lib)
        except Exception as e:      # a collection that will not load or count counts as different
            log(f"{lib}: existing collection is unusable ({type(e).__name__}: {str(e)[:120]})")
            have = -1
        if have == want:
            skipped = True
            if (libserver.lib_dir(lib) / "state.json").exists():
                log(f"{lib}: {want} rows already split, skipped")
            else:       # a crash between the copy and the state write: finish without copying again
                log(f"{lib}: {want} rows already split but state.json is missing; writing it")
                _write_state(s, lib, shared_state, want)
        else:
            skipped = False
            milvus = libserver.lib_dir(lib) / "milvus"
            if have is not None:
                aside = milvus.with_name(f"milvus.old-{time.strftime('%Y%m%d-%H%M%S')}")
                log(f"{lib}: has {have} rows, shared has {want}; moving {milvus.name} to {aside.name} and starting fresh")
                milvus.rename(aside)
            log(f"{lib}: copying {want} rows")
            _copy(s, shared, lib, want, dim, log)
            _write_state(s, lib, shared_state, want)   # a skipped library keeps its state.json: it matches its rows
        out[lib] = {"rows": want, "skipped": skipped, "seconds": round(time.time() - t0, 2)}
        if not skipped:
            log(f"{lib}: done, {want} rows in {out[lib]['seconds']}s")
    return out
