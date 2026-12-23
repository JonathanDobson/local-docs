"""Index docs sets into Milvus, re-embedding only files that changed.

A small state file (.search/state/<collection>.json) remembers each file's
content hash. Changed or new files have their old chunks deleted and new
ones inserted; files that disappeared have their chunks deleted.
"""
from __future__ import annotations

import json
import shutil
import sys
import time
from pathlib import Path

from search.chunker import SKIP_NAMES, TEXT_EXT, Chunk, chunk_file, chunk_ids, file_hash, has_shared_lines, identifier_parts
from search import config, libserver, store
from search.config import Settings
from search.embed import Embedder
from search.store import TEXT_MAX, client_for, create_collection, scope_filter

FLUSH_CHUNKS = 128


def _clip(text: str, max_bytes: int) -> str:
    b = text.encode("utf-8")
    return text if len(b) <= max_bytes else b[:max_bytes].decode("utf-8", errors="ignore")


def docs_sets(selector: str | None = None) -> list[Path]:
    sets = sorted(p.parent for p in config.LIBS.glob("*/*/manifest.json"))
    if selector:
        sel = selector.strip("/").removeprefix("libraries/")
        sets = [d for d in sets if f"{d.parent.name}/{d.name}" == sel or d.parent.name == sel]
        if not sets:
            raise SystemExit(f"no docs set matches '{selector}' (see INDEX.md)")
    return sets


def files_of(d: Path) -> list[Path]:
    out = [d / "OVERVIEW.md"] if (d / "OVERVIEW.md").exists() else []
    for sub in ("content", "api"):
        base = d / sub
        if base.is_dir():
            out += sorted(p for p in base.rglob("*")
                          if p.is_file() and p.suffix.lower() in TEXT_EXT and p.name not in SKIP_NAMES)
    return out


def _state_path(s: Settings) -> Path:
    return config.DATA / "state" / f"{s.collection}.json"


def _index_shared(s: Settings, selector: str | None, rebuild: bool, log, repair: bool = False) -> dict:
    emb = Embedder(s)
    c = client_for(s, None)
    sp = _state_path(s)
    sp.parent.mkdir(parents=True, exist_ok=True)
    if rebuild and c.has_collection(s.collection) and not selector:
        c.drop_collection(s.collection)
    if not c.has_collection(s.collection):
        create_collection(c, s.collection, emb.dim)
        state: dict[str, str] = {}
    else:
        state = json.loads(sp.read_text()) if sp.exists() else {}
    c.load_collection(s.collection)
    stats = _run(s, emb, c, sp, state, docs_sets(selector), selector, log, repair=repair)
    stats["collection"] = s.collection
    return stats


def _has_collection_on_disk(s: Settings, slug: str) -> bool:
    return (libserver.lib_dir(slug) / "milvus" / "collections" / s.collection / "schema.json").exists()


def _index_library(s: Settings, emb: Embedder, slug: str, sets: list[Path], selector: str | None,
                   rebuild: bool, log, repair: bool = False) -> dict:
    was_running = bool(libserver.read_server(slug))
    d = libserver.lib_dir(slug)
    sp = d / "state.json"
    try:
        if rebuild and not selector:
            libserver.stop(slug)
            shutil.rmtree(d / "milvus", ignore_errors=True)
            sp.unlink(missing_ok=True)
        if not _has_collection_on_disk(s, slug):
            with libserver.temporary_server(s, slug) as tc:
                if not tc.has_collection(s.collection):
                    create_collection(tc, s.collection, emb.dim, partition_key=False,
                                      dense_index=s.index_overrides.get(slug, "HNSW"))
            sp.unlink(missing_ok=True)
        state = json.loads(sp.read_text()) if sp.exists() else {}
        c = client_for(s, slug)
        c.load_collection(s.collection)
        # Every flush marks the library used, so a long run is not idle-stopped or evicted mid-index
        # (_run saves state.json at each flush too, so an interrupted run resumes without duplicates).
        stats = _run(s, emb, c, sp, state, sets, selector, log, on_flush=lambda: libserver.touch(slug),
                     repair=repair)
        c.flush(s.collection)
        libserver.write_meta(slug, chunks=c.query(s.collection, filter="", output_fields=["count(*)"])[0]["count(*)"])
        return stats
    finally:
        if not was_running:
            store.drop_library_clients(slug)
            libserver.stop(slug)


def _index_per_library(s: Settings, selector: str | None, rebuild: bool, log, repair: bool = False) -> dict:
    emb = Embedder(s)
    by_slug: dict[str, list[Path]] = {}
    for d in docs_sets(selector):
        by_slug.setdefault(d.parent.name, []).append(d)
    total = {"files_seen": 0, "files_indexed": 0, "files_removed": 0, "chunks": 0}
    t0 = time.time()
    for slug, sets in by_slug.items():
        st = _index_library(s, emb, slug, sets, selector, rebuild, log, repair)
        for k in total:
            total[k] += st[k]
    total["seconds"] = round(time.time() - t0, 1)
    total["collection"] = s.collection
    return total


def index(s: Settings, selector: str | None = None, rebuild: bool = False, quiet: bool = False,
          repair: bool = False) -> dict:
    """`repair` also re-indexes unchanged files with several chunks on the same lines; indexes
    made before those chunks had ids of their own kept only one of them."""
    log = (lambda *a: None) if quiet else (lambda *a: print(*a, file=sys.stderr))
    if s.layout == "per-library":
        return _index_per_library(s, selector, rebuild, log, repair)
    return _index_shared(s, selector, rebuild, log, repair)


def _run(s: Settings, emb: Embedder, c, sp: Path, state: dict[str, str], sets: list[Path],
         selector: str | None, log, on_flush=None, repair: bool = False) -> dict:
    t0 = time.time()
    stats = {"files_seen": 0, "files_indexed": 0, "files_removed": 0, "chunks": 0}
    seen: set[str] = set()
    pending: list[tuple[Chunk, dict]] = []
    pending_files: dict[str, str] = {}

    def flush():
        if not pending:
            return
        vecs = emb.documents([(m["title"], ch.text) for ch, m in pending])
        rows = []
        for (ch, m), v in zip(pending, vecs):
            crumb = m["title"]
            rows.append({
                "id": m["id"],
                "library": m["library"], "version": m["version"], "path": ch.path,
                "file_hash": m["hash"], "breadcrumb": _clip(crumb, 1000),
                "start_line": ch.start_line, "end_line": ch.end_line,
                "source_url": _clip(ch.source_url, 1000), "text": _clip(ch.text, TEXT_MAX),
                "lexical": _clip(f"{crumb}\n{ch.text}\n{identifier_parts(crumb + ' ' + ch.text)}", TEXT_MAX * 2),
                "dense": v,
            })
        c.upsert(s.collection, rows)
        stats["chunks"] += len(rows)
        state.update(pending_files)
        sp.write_text(json.dumps(state))
        pending.clear()
        pending_files.clear()
        if on_flush:
            on_flush()

    for d in sets:
        manifest = json.loads((d / "manifest.json").read_text())
        lib, ver = d.parent.name, d.name
        label = f"{manifest.get('name', lib)} {ver}"
        files = files_of(d)
        log(f"{lib}/{ver}: {len(files)} files")
        for i, p in enumerate(files, 1):
            rel = str(p.relative_to(config.ROOT))
            seen.add(rel)
            stats["files_seen"] += 1
            h = file_hash(p)
            unchanged = state.get(rel) == h
            if unchanged and not repair:
                continue
            chunks = chunk_file(p, rel)
            if unchanged and not has_shared_lines(chunks):
                continue
            if rel in state and not unchanged:
                c.delete(s.collection, filter=scope_filter(lib, None, rel))
            for ch, cid in zip(chunks, chunk_ids(chunks)):
                pending.append((ch, {"id": cid, "library": lib, "version": ver, "hash": h,
                                     "title": " › ".join(x for x in [label, ch.breadcrumb] if x)}))
            pending_files[rel] = h
            stats["files_indexed"] += 1
            if len(pending) >= FLUSH_CHUNKS:
                flush()
                log(f"  {i}/{len(files)} files, {stats['chunks']} chunks, {time.time() - t0:.0f}s")
        flush()

    prefixes = tuple(f"libraries/{d.parent.name}/{d.name}/" for d in sets)
    for rel in [r for r in state if r not in seen and (not selector or r.startswith(prefixes))]:
        c.delete(s.collection, filter=scope_filter(path=rel))
        del state[rel]
        stats["files_removed"] += 1
    sp.write_text(json.dumps(state))
    stats["seconds"] = round(time.time() - t0, 1)
    return stats
