"""Local web page for searching local-docs by hand.

  .venv/bin/python -m search web            # http://127.0.0.1:7710
  .venv/bin/python -m search web --port 8000

Binds to 127.0.0.1 only and accepts only localhost Host headers. Standard
library HTTP server; shares the Milvus Lite index with the MCP server.
"""
from __future__ import annotations

import json
import os
import threading
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

os.environ.setdefault("GRPC_VERBOSITY", "NONE")

from search import config, libserver, store  # noqa: E402

PAGE = Path(__file__).with_name("web.html")
STATIC = Path(__file__).with_name("static")
STATIC_FILES = {"marked.umd.js": "text/javascript; charset=utf-8",
                "purify.min.js": "text/javascript; charset=utf-8",
                "favicon.ico": "image/x-icon",
                "favicon.svg": "image/svg+xml"}
_lock = threading.Lock()        # serializes the embedder (and, in the shared layout, the whole search)
_init_lock = threading.Lock()
_deps: dict = {}


def _settings():
    with _init_lock:
        if "s" not in _deps:
            _deps["s"] = config.load()
        return _deps["s"]


def _get_deps():
    s = _settings()
    with _init_lock:
        if "emb" not in _deps:
            from search.embed import Embedder
            _deps["emb"] = Embedder(s)
        return _deps


def libraries() -> list[dict]:
    out = []
    for mf in sorted(config.LIBS.glob("*/*/manifest.json")):
        m = json.loads(mf.read_text())
        out.append({"slug": mf.parent.parent.name, "version": mf.parent.name, "name": m.get("name"),
                    "release": m.get("release"), "summary": m.get("summary")})
    return out


def do_search(q: str, library: str | None, version: str | None, k: int, mode: str,
              doc_type: str | None = None) -> dict:
    d = _get_deps()
    s = d["s"]
    per_library = s.layout == "per-library"
    if per_library and not library:
        raise store.LibraryRequired()
    if per_library and library not in {m["slug"] for m in libraries()}:
        raise UnknownLibrary(library)

    def query_vec():
        return None if mode == "bm25" else d["emb"].query(q)

    def search_with(vec):
        return store.with_library(s, library, lambda c: store.search(
            c, s, vec, q, mode=mode, library=library, version=version, doc_type=doc_type, limit=k))

    if per_library:
        # No global lock around the whole search: starting a library's server can take seconds and must
        # not hold up searches on other libraries. Only the embedder is serialized.
        with _lock:
            vec = query_vec()
        hits, loaded = search_with(vec)
    else:
        with _lock:
            hits, loaded = search_with(query_vec())
    out = {"model": s.model, "mode": mode,
           "thresholds": {"strong": s.sure_sim, "weak": s.weak_sim},
           "hits": [{**{k: v for k, v in asdict(h).items() if k != "vec"}, "source": config.provenance(h.path)}
                    for h in hits]}
    if loaded is not None:
        out["loaded_seconds"] = round(loaded, 2)
    return out


class UnknownLibrary(Exception):
    pass


def library_status(slug: str) -> dict | None:
    """libserver.status(slug) plus the library's name; None if no library has this slug."""
    names = [m["name"] for m in libraries() if m["slug"] == slug]
    if not names:
        return None
    return {**libserver.status(slug), "name": names[0] or slug}


def read_file(path: str) -> tuple[dict, int]:
    target = (config.ROOT / path).resolve()
    if config.LIBS.resolve() not in target.parents:
        return {"error": f"not a path inside libraries/: {path}"}, 400
    if not target.is_file():
        return {"error": f"this page isn't in the local copy of the docs: {path} "
                         "(the link that led here points at a page that was never downloaded)"}, 404
    return {"path": path, "lines": target.read_text(encoding="utf-8", errors="replace").splitlines()}, 200


MAX_RESOLVE_BODY = 1 << 20


def resolve_links(body: dict) -> dict:
    from search.links import resolve_many
    if not isinstance(body, dict):
        raise ValueError("expected a JSON object")
    frm, hrefs = body.get("from"), body.get("hrefs")
    if not isinstance(frm, str) or not isinstance(hrefs, list) or not all(isinstance(h, str) for h in hrefs):
        raise ValueError("expected {\"from\": path, \"hrefs\": [link, ...]}")
    return {"links": resolve_many(frm, hrefs[:5000])}


class Handler(BaseHTTPRequestHandler):
    server_version = "local-docs"

    def log_message(self, fmt, *args):  # keep the terminal quiet
        pass

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'unsafe-inline'; "
                         "connect-src 'self'; img-src 'self' data:")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, code: int = 200) -> None:
        self._send(code, json.dumps(obj).encode(), "application/json; charset=utf-8")

    def _host_ok(self) -> bool:
        """Refuse requests addressed to other host names (DNS-rebinding protection)."""
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0]
        return host in ("127.0.0.1", "localhost")

    def do_POST(self):  # noqa: N802
        if not self._host_ok():
            return self._send(403, b"forbidden", "text/plain")
        origin = self.headers.get("Origin")     # a page on another site must not start servers
        if origin and (urlsplit(origin).hostname or "") not in ("127.0.0.1", "localhost"):
            return self._send(403, b"forbidden", "text/plain")
        url = urlsplit(self.path)
        qs = {k: v[0] for k, v in parse_qs(url.query).items()}
        try:
            if url.path == "/api/library/start":
                slug = qs.get("slug", "")
                if library_status(slug) is None:
                    return self._json({"error": f"unknown library: {slug}"}, 404)
                s = _settings()
                if s.layout != "per-library":
                    return self._json({"error": "library servers are used only in the per-library layout"}, 400)
                libserver.start_async(s, slug)
                return self._json({"state": "starting"}, 202)
            return self._send(404, b"not found", "text/plain")
        except Exception as exc:  # noqa: BLE001
            return self._json({"error": f"{type(exc).__name__}: {exc}"}, 500)

    def do_GET(self):  # noqa: N802
        if not self._host_ok():
            return self._send(403, b"forbidden", "text/plain")
        url = urlsplit(self.path)
        qs = {k: v[0] for k, v in parse_qs(url.query).items()}
        try:
            if url.path in ("/", "/view"):
                return self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
            if url.path == "/favicon.ico":  # browsers ask for it here whatever the page says
                return self._send(200, (STATIC / "favicon.ico").read_bytes(), STATIC_FILES["favicon.ico"])
            if url.path.startswith("/static/"):
                name = url.path.removeprefix("/static/")
                if name not in STATIC_FILES:
                    return self._send(404, b"not found", "text/plain")
                return self._send(200, (STATIC / name).read_bytes(), STATIC_FILES[name])
            if url.path == "/api/libraries":
                return self._json(libraries())
            if url.path == "/api/config":
                return self._json({"layout": _settings().layout})
            if url.path == "/api/library":
                st = library_status(qs.get("slug", ""))
                return self._json(st) if st else self._json({"error": f"unknown library: {qs.get('slug', '')}"}, 404)
            if url.path == "/api/search":
                q = qs.get("q", "").strip()
                if not q:
                    return self._json({"hits": []})
                mode = qs.get("mode", "hybrid")
                mode = mode if mode in ("hybrid", "dense", "bm25") else "hybrid"
                k = max(1, min(int(qs.get("k", "10") or 10), 50))
                dt = qs.get("type") or None
                dt = dt if dt in ("guide", "api", "release-notes") else None
                return self._json(do_search(q, qs.get("library") or None, qs.get("version") or None, k, mode, dt))
            if url.path == "/api/file":
                return self._json(*read_file(qs.get("path", "")))
            return self._send(404, b"not found", "text/plain")
        except store.LibraryRequired as exc:
            return self._json({"error": str(exc)}, 400)
        except UnknownLibrary as exc:
            return self._json({"error": f"unknown library: {exc}"}, 404)
        except SystemExit as exc:  # embedder/store report setup problems this way
            return self._json({"error": str(exc)}, 503)
        except Exception as exc:  # noqa: BLE001
            return self._json({"error": f"{type(exc).__name__}: {exc}"}, 500)

    def do_POST(self):  # noqa: N802
        host = (self.headers.get("Host") or "").rsplit(":", 1)[0]
        if host not in ("127.0.0.1", "localhost"):
            return self._send(403, b"forbidden", "text/plain")
        if urlsplit(self.path).path != "/api/resolve":
            return self._send(404, b"not found", "text/plain")
        if not (self.headers.get("Content-Type") or "").startswith("application/json"):
            return self._json({"error": "expected application/json"}, 415)
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = -1
        if not 0 < n <= MAX_RESOLVE_BODY:
            return self._json({"error": "bad Content-Length"}, 413)
        try:
            return self._json(resolve_links(json.loads(self.rfile.read(n))))
        except (ValueError, AttributeError) as exc:
            return self._json({"error": str(exc)}, 400)
        except Exception as exc:  # noqa: BLE001
            return self._json({"error": f"{type(exc).__name__}: {exc}"}, 500)


def serve(port: int = 7710) -> None:
    httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"local-docs search: http://127.0.0.1:{port}  (Ctrl+C to stop)", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
