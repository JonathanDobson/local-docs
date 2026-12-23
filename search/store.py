"""Milvus Lite storage: the local server, the collection schema, writes and hybrid search.

One Milvus Lite server process (bound to 127.0.0.1 only — Milvus Lite has no
authentication) serves the indexer and every Claude session's MCP server.
"""
from __future__ import annotations

import math
import os
import re
import signal
import socket
import subprocess
import sys
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import TypeVar

from pymilvus import DataType, Function, FunctionType, MilvusClient

from search import libserver, procinfo
from search.config import DATA, ROOT, Settings

TEXT_MAX = 8192
FIELDS_OUT = ["path", "library", "version", "breadcrumb", "start_line", "end_line", "text", "source_url"]


def _port_open(port: int) -> bool:
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def ensure_server(s: Settings, wait: float = 60) -> None:
    """Start the Milvus Lite server in the background if it isn't running."""
    if _port_open(s.milvus_port):
        return
    DATA.mkdir(parents=True, exist_ok=True)
    exe = os.path.join(os.path.dirname(sys.executable), "milvus-lite")
    log = open(DATA / "milvus-lite.log", "ab")
    proc = subprocess.Popen(
        libserver.milvus_cmd([exe, "server", "--data-dir", str(DATA / "milvus"), "--host", "127.0.0.1", "--port", str(s.milvus_port)]),
        stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True, cwd=ROOT)
    (DATA / "milvus-lite.pid").write_text(str(proc.pid))
    deadline = time.time() + wait
    while time.time() < deadline:
        if _port_open(s.milvus_port):
            return
        if proc.poll() is not None:
            raise SystemExit(f"Milvus Lite server exited; see {DATA / 'milvus-lite.log'}")
        time.sleep(0.3)
    raise SystemExit(f"Milvus Lite server did not start within {wait}s; see {DATA / 'milvus-lite.log'}")


def _is_shared_milvus(pid: int) -> bool:
    """Whether pid is the shared milvus-lite server (on DATA/milvus), not an unrelated process reusing the pid."""
    argv = procinfo.argv(pid)
    if argv is None:
        return False
    return b"milvus-lite" in b" ".join(argv) and str(DATA / "milvus").encode() in argv


def stop_server(timeout: float = 90) -> bool:
    """Stop the shared server gracefully: SIGINT makes milvus-lite close its database, which waits for its
    background index writes (SIGTERM can leave truncated index files). Waits up to `timeout` seconds for
    the process to exit, then kills it."""
    pidf = DATA / "milvus-lite.pid"
    if not pidf.exists():
        return False
    try:
        pid = int(pidf.read_text())
    except ValueError:
        pid = 0
    if pid > 0 and libserver._pid_alive(pid) and not _is_shared_milvus(pid):
        pidf.unlink()       # stale: the pid now belongs to some other program; never signal that
        return False
    if pid > 0:
        try:
            os.kill(pid, signal.SIGINT)
        except ProcessLookupError:
            pass
        else:
            deadline = time.time() + timeout
            while libserver._pid_alive(pid) and time.time() < deadline:
                time.sleep(0.1)
            if libserver._pid_alive(pid):
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    pass
    pidf.unlink()
    return True


def client(s: Settings) -> MilvusClient:
    ensure_server(s)
    return MilvusClient(uri=s.uri)


class LibraryRequired(Exception):
    """Per-library layout: the caller did not say which library to query."""

    def __init__(self) -> None:
        super().__init__("Name a library: call docs_list and pass its slug as `library`.")


T = TypeVar("T")
_SHARED = "\0shared"                          # cannot collide with a library slug
_clients: dict[tuple, MilvusClient] = {}      # (_SHARED, uri) or (slug, port) -> client
_clients_lock = threading.Lock()


def _drop_client(key: tuple) -> None:
    with _clients_lock:
        c = _clients.pop(key, None)
    if c is not None:
        try:
            c.close()
        except Exception:
            pass


def drop_library_clients(slug: str) -> None:
    """Close and forget every cached client for this library's server(s)."""
    with _clients_lock:
        keys = [k for k in _clients if k[0] == slug]
    for k in keys:
        _drop_client(k)


def _library_client(s: Settings, slug: str) -> tuple[MilvusClient, float | None]:
    """A cached client for the library's server, starting the server if needed, and the seconds the
    start took (None if a ready server was already running)."""
    info = libserver.read_server(slug)
    ready_port = info["port"] if info and info.get("ready") else None
    with _clients_lock:
        stale = [k for k in _clients if k[0] == slug and k[1] != ready_port]
    for k in stale:
        _drop_client(k)
    t0 = time.time()
    port = libserver.ensure_running(s, slug)
    started = (time.time() - t0) if ready_port is None or ready_port != port else None
    key = (slug, port)
    with _clients_lock:
        c = _clients.get(key)
        if c is None:
            c = _clients[key] = MilvusClient(uri=f"http://127.0.0.1:{port}")
    libserver.touch(slug)
    return c, started


def _is_connection_error(e: BaseException) -> bool:
    """True when e means the server is unreachable (worth a restart + retry); False for errors the
    server itself returned (bad filter, missing collection, ...). A dead server surfaces in pymilvus as
    MilvusException(code=2, "Fail connecting to server ... server unavailable")."""
    if isinstance(e, OSError):
        return True
    if isinstance(e, ValueError) and "closed channel" in str(e).lower():
        return True     # grpc: another thread dropped (closed) the cached client while this one used it
    from pymilvus.exceptions import MilvusException
    if isinstance(e, MilvusException):
        msg = str(getattr(e, "message", "") or e).lower()
        return "fail connecting to server" in msg or "server unavailable" in msg or "connection refused" in msg
    return False


def client_for(s: Settings, library: str | None) -> MilvusClient:
    """The Milvus client for the active layout: today's shared client, or the library's own server."""
    if s.layout != "per-library":
        key = (_SHARED, s.uri)
        with _clients_lock:
            c = _clients.get(key)
        if c is None:
            c = client(s)
            with _clients_lock:
                c = _clients.setdefault(key, c)
        return c
    if not library:
        raise LibraryRequired()
    return _library_client(s, library)[0]


def with_library(s: Settings, library: str | None, fn: Callable[[MilvusClient], T]) -> tuple[T, float | None]:
    """Run fn(client) against the right server; returns (result, seconds spent starting a server or None).
    On a connection failure the cached client is dropped and fn is retried once."""
    if s.layout != "per-library":
        return fn(client_for(s, library)), None
    if not library:
        raise LibraryRequired()
    c, started = _library_client(s, library)
    try:
        return fn(c), started
    except Exception as e:
        if not _is_connection_error(e):
            raise
        drop_library_clients(library)
        c, started2 = _library_client(s, library)
        return fn(c), started2 if started is None else started


def ensure_loaded(c: MilvusClient, name: str) -> None:
    """Load the collection into memory if it isn't. A restarted Milvus Lite server starts with
    every collection released, and searches then fail with "call load() before search"
    (2026-11-13). The MCP and web servers keep one client for their whole life, so this runs
    before each search rather than only at connect time."""
    if "Loaded" not in str(c.get_load_state(name).get("state")):
        c.load_collection(name)


def create_collection(c: MilvusClient, name: str, dim: int, *, partition_key: bool = True,
                      dense_index: str = "HNSW") -> None:
    schema = c.create_schema(auto_id=False)
    schema.add_field("id", DataType.VARCHAR, is_primary=True, max_length=32)
    schema.add_field("library", DataType.VARCHAR, max_length=64, is_partition_key=partition_key)
    schema.add_field("version", DataType.VARCHAR, max_length=32)
    schema.add_field("path", DataType.VARCHAR, max_length=512)
    schema.add_field("file_hash", DataType.VARCHAR, max_length=40)
    schema.add_field("breadcrumb", DataType.VARCHAR, max_length=1024)
    schema.add_field("start_line", DataType.INT32)
    schema.add_field("end_line", DataType.INT32)
    schema.add_field("source_url", DataType.VARCHAR, max_length=1024)
    schema.add_field("text", DataType.VARCHAR, max_length=TEXT_MAX)
    # Keyword-search input: breadcrumb + text + identifier parts. Lite offers only
    # the "standard" analyzer (lower-cases, splits on word boundaries, no stemming).
    schema.add_field("lexical", DataType.VARCHAR, max_length=TEXT_MAX * 2, enable_analyzer=True,
                     analyzer_params={"type": "standard"})
    schema.add_field("dense", DataType.FLOAT_VECTOR, dim=dim)
    schema.add_field("sparse", DataType.SPARSE_FLOAT_VECTOR)
    schema.add_function(Function(name="bm25", input_field_names=["lexical"], output_field_names=["sparse"],
                                 function_type=FunctionType.BM25))
    ip = c.prepare_index_params()
    ip.add_index("dense", index_type=dense_index, metric_type="COSINE", params={"M": 16, "efConstruction": 200})
    ip.add_index("sparse", index_type="SPARSE_INVERTED_INDEX", metric_type="BM25",
                 params={"bm25_k1": 1.2, "bm25_b": 0.75})
    ip.add_index("path", index_type="INVERTED")
    ip.add_index("version", index_type="INVERTED")
    c.create_collection(name, schema=schema, index_params=ip)
    c.load_collection(name)


# Document type comes from where a file sits in its docs set, so it needs no extra
# field (and no re-embedding): API reference under api/ or api-reference/, release
# notes under release-notes/ or named release_notes / changelog; everything else is a guide.
_API = "(path like '%/api/%' or path like '%api-reference/%')"   # also 03-api-reference/
_NOTES = ("(path like '%/release-notes/%' or path like '%release_notes%' or "
          "path like '%/changelog%' or path like '%/CHANGELOG%')")
DOC_TYPE_EXPR = {"api": _API, "release-notes": _NOTES, "guide": f"not {_API} and not {_NOTES}"}
DOC_TYPES = tuple(DOC_TYPE_EXPR)


def doc_type_of(path: str) -> str:
    p = path.lower()
    if "/api/" in p or "api-reference/" in p:
        return "api"
    if "/release-notes/" in p or "release_notes" in p or "/changelog" in p:
        return "release-notes"
    return "guide"


_API_WORDS = re.compile(
    r"\b(api|apis|rest|restful|endpoints?|http|https|url|request|response|json|payload|swagger|"
    r"openapi|curl|sdk|client|method|methods|function|functions|class|parameters?|arguments?|"
    r"returns?|schema|status code|webhook payload)\b", re.I)
_API_SHAPES = re.compile(
    r"\b(GET|POST|PUT|PATCH|DELETE)\b|/\w+/|\w\(|\b\w+\.\w+\(|"
    r"\b[A-Z][a-z]+[A-Z]\w*|\b[a-z]+[A-Z]\w*")


def looks_like_api_question(q: str) -> bool:
    """True when the question is probably about an API (so API pages shouldn't be demoted)."""
    return bool(_API_WORDS.search(q) or _API_SHAPES.search(q))


_IDENT = re.compile(r"[_.]|[a-z][A-Z]|^[A-Z0-9_]+$")


def looks_like_identifier(q: str) -> bool:
    """True for a short query shaped like a name from code or config (`norm_score`,
    `REQUIRE_SIGNIN_VIEW`, `useTypeScriptCli`, `mmap.enabled`) rather than a sentence.
    Meaning search is unreliable for these, so keyword search gets an equal say."""
    return len(q.split()) <= 3 and bool(_IDENT.search(q))


def fuse_rrf(dense: list[Hit], keyword: list[Hit], k: int, dense_weight: float = 1.0) -> list[Hit]:
    """Weighted Reciprocal Rank Fusion: score = dense_weight/(k + dense rank) + 1/(k + keyword rank).
    Done here rather than by Milvus's RRF ranker, which has no per-list weights."""
    by_id: dict[tuple[str, int, int, str], Hit] = {}
    score: dict[tuple[str, int, int, str], float] = {}
    for lst, w in ((dense, dense_weight), (keyword, 1.0)):
        for r, h in enumerate(lst, 1):
            key = (h.path, h.start_line, h.end_line, h.text)    # pieces of one long line share its lines
            if key not in by_id or (by_id[key].vec is None and h.vec is not None):
                by_id[key] = h
            score[key] = score.get(key, 0.0) + w / (k + r)
    for key, h in by_id.items():
        h.score = score[key]
    return sorted(by_id.values(), key=lambda h: -h.score)


def _q(v: str) -> str:
    return "'" + v.replace("\\", "\\\\").replace("'", "\\'") + "'"


def scope_filter(library: str | None = None, version: str | None = None, path: str | None = None,
                 doc_type: str | None = None) -> str:
    parts = []
    if doc_type:
        if doc_type not in DOC_TYPE_EXPR:
            raise ValueError(f"doc_type must be one of {DOC_TYPES}")
        parts.append(DOC_TYPE_EXPR[doc_type])
    if library:
        parts.append(f"library == {_q(library)}")
    if version:
        # "16" or "16.4" also matches folders named for an exact release (16.4.5).
        parts.append(f"(version == {_q(version)} or version like {_q(version.replace('%', '') + '.%')})")
    if path:
        parts.append(f"path == {_q(path)}")
    return " and ".join(parts)


@dataclass
class Hit:
    score: float
    path: str
    library: str
    version: str
    breadcrumb: str
    start_line: int
    end_line: int
    text: str
    source_url: str
    doc_type: str = "guide"
    sim: float | None = None      # cosine similarity to the query (meaning), when a query vector was given
    confidence: str = ""          # "strong" / "related" / "weak", when thresholds are set for the model
    also: list[str] = field(default_factory=list)   # paths of near-identical chunks collapsed into this one
    vec: list[float] | None = field(default=None, repr=False)

    @property
    def is_intro(self) -> bool:
        """The chunk before a page's first heading: breadcrumb is just "<docs set> › <title>"."""
        return self.breadcrumb.count(" › ") <= 1


def _hits(res) -> list[Hit]:
    out = []
    for h in res[0]:
        e = h.get("entity", h)
        hit = Hit(score=float(h["distance"]), **{k: e.get(k) for k in FIELDS_OUT})
        hit.doc_type = doc_type_of(hit.path)
        hit.vec = e.get("dense")
        out.append(hit)
    return out


def _cos(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


_LINK_TARGET = re.compile(r"\]\([^)\s]*\)|https?://\S+")


def _numbers(text: str) -> set[str]:
    """The numbers a reader sees (versions, limits, ports), leaving out those in link addresses."""
    return set(re.findall(r"\d+(?:\.\d+)*", _LINK_TARGET.sub("] ", text)))


def collapse_duplicates(hits: list[Hit], threshold: float) -> list[Hit]:
    """Fold each hit into an earlier, higher-ranked one whose vector is at least
    `threshold` similar (the same text in two places, e.g. Next.js App and Pages
    Router copies of a page). The kept hit lists the others' paths in `also`.
    Hits that mention different numbers stay apart: embeddings barely see the difference
    between "upgrade from 6.0" and "upgrade from 7.0", but the reader needs it."""
    kept: list[Hit] = []
    for h in hits:
        twin = next((k for k in kept if h.vec and k.vec and _cos(h.vec, k.vec) >= threshold
                     and _numbers(h.text) == _numbers(k.text)), None)
        if twin is None:
            kept.append(h)
        elif h.path != twin.path and h.path not in twin.also:
            twin.also.append(h.path)
    return kept


def label(hits: list[Hit], s: Settings, query: str = "") -> None:
    """Label each hit by meaning-similarity. A bare identifier has little meaning to
    embed (`norm_score` scores ~0.35 against its own docs), so for identifier-shaped
    queries a hit that contains the identifier word for word is labelled strong."""
    if not (s.sure_sim and s.weak_sim):
        return
    ident = query.strip().lower() if looks_like_identifier(query) else ""
    for h in hits:
        if ident and ident in h.text.lower():
            h.confidence = "strong"
        elif h.sim is not None:
            h.confidence = "strong" if h.sim >= s.sure_sim else "weak" if h.sim < s.weak_sim else "related"


def search(c: MilvusClient, s: Settings, query_vec: list[float] | None, query_text: str, *,
           mode: str = "hybrid", library: str | None = None, version: str | None = None,
           doc_type: str | None = None, limit: int = 10, candidates: int = 50,
           api_weight: float | None = None, intro_weight: float | None = None,
           dedupe: bool = True) -> list[Hit]:
    """Search, then tidy the list:
    - hybrid only: API results are scaled by api_weight unless the question looks
      like an API question or doc_type is set; page-intro chunks by intro_weight;
    - every mode: near-identical hits are collapsed (dedupe), and each hit gets its
      meaning-similarity `sim` and a `confidence` label when the model has thresholds."""
    ensure_loaded(c, s.collection)
    expr = scope_filter(library, version, doc_type=doc_type)
    out = FIELDS_OUT + ["dense"]
    fetch = min(max(limit * 3, 30), candidates)
    if mode == "dense":
        hits = _hits(c.search(s.collection, data=[query_vec], anns_field="dense", limit=fetch, filter=expr,
                              output_fields=out, search_params={"metric_type": "COSINE", "params": {"ef": 128}}))
    elif mode == "bm25":
        hits = _hits(c.search(s.collection, data=[query_text], anns_field="sparse", limit=fetch, filter=expr,
                              output_fields=out, search_params={"metric_type": "BM25"}))
    else:
        # Two searches fused here, so the mix can depend on the query: identifiers get
        # keywords and meaning equally (RRF k=ident_rrf_k), sentences lean on meaning
        # (dense_weight, with a lower k so top ranks count for more). See search/README.md.
        dense = _hits(c.search(s.collection, data=[query_vec], anns_field="dense", limit=candidates, filter=expr,
                               output_fields=out, search_params={"metric_type": "COSINE", "params": {"ef": 128}}))
        keyword = _hits(c.search(s.collection, data=[query_text], anns_field="sparse", limit=candidates, filter=expr,
                                 output_fields=out, search_params={"metric_type": "BM25"}))
        if looks_like_identifier(query_text):
            hits = fuse_rrf(dense, keyword, s.ident_rrf_k)
        else:
            hits = fuse_rrf(dense, keyword, s.rrf_k, s.dense_weight)
        w = s.api_weight if api_weight is None else api_weight
        iw = s.intro_weight if intro_weight is None else intro_weight
        api_down = w != 1.0 and not doc_type and not looks_like_api_question(query_text)
        for h in hits:
            if api_down and h.doc_type == "api":
                h.score *= w
            if iw != 1.0 and h.is_intro:
                h.score *= iw
        hits.sort(key=lambda h: -h.score)
        hits = hits[:fetch]
    if query_vec is not None:
        for h in hits:
            h.sim = _cos(query_vec, h.vec) if h.vec else None
    if dedupe:
        hits = collapse_duplicates(hits, s.dup_sim)
    hits = hits[:limit]
    label(hits, s, query_text)
    for h in hits:
        h.vec = None
    return hits
