import dataclasses
import json
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

import pytest

from search import config, store, web
from search.store import Hit

LIBS = [{"slug": "gitea", "version": "1.22", "name": "Gitea", "release": "1.22.0", "summary": ""},
        {"slug": "gitea", "version": "1.21", "name": "Gitea", "release": "1.21.0", "summary": ""}]


class FakeLibserver:
    def __init__(self):
        self.started = []

    def status(self, slug):
        return {"state": "stopped", "chunks": 10, "expected_seconds": 1.5}

    def start_async(self, s, slug):
        self.started.append(slug)


class FakeEmb:
    def query(self, q):
        return [0.0] * 8


@pytest.fixture
def make_server(monkeypatch):
    servers = []

    def make(layout):
        fake = FakeLibserver()
        settings = dataclasses.replace(config.load(), layout=layout)
        monkeypatch.setattr(web, "libserver", fake)
        monkeypatch.setattr(web, "_settings", lambda: settings)
        monkeypatch.setattr(web, "_get_deps", lambda: {"s": settings, "emb": FakeEmb()})
        monkeypatch.setattr(web, "libraries", lambda: LIBS)
        httpd = ThreadingHTTPServer(("127.0.0.1", 0), web.Handler)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        servers.append(httpd)
        return httpd.server_address[1], fake, settings

    yield make
    for h in servers:
        h.shutdown()
        h.server_close()


def call(port, method, path, host=None):
    c = HTTPConnection("127.0.0.1", port, timeout=10)
    c.putrequest(method, path, skip_host=True)
    c.putheader("Host", host or f"127.0.0.1:{port}")
    c.putheader("Content-Length", "0")
    c.endheaders()
    r = c.getresponse()
    body = r.read()
    c.close()
    try:
        return r.status, json.loads(body)
    except ValueError:
        return r.status, body


def _hit():
    return Hit(score=1.0, path="libraries/gitea/1.22/a.md", library="gitea", version="1.22", breadcrumb="Gitea › A",
               start_line=1, end_line=2, text="t", source_url="")


def test_config_endpoint(make_server):
    port, _, _ = make_server("per-library")
    assert call(port, "GET", "/api/config") == (200, {"layout": "per-library"})
    port, _, _ = make_server("shared")
    assert call(port, "GET", "/api/config") == (200, {"layout": "shared"})


def test_library_status_unknown_404(make_server):
    port, _, _ = make_server("per-library")
    code, body = call(port, "GET", "/api/library?slug=nope")
    assert code == 404 and "nope" in body["error"]
    code, body = call(port, "GET", "/api/library?slug=gitea")
    assert code == 200
    assert body == {"state": "stopped", "chunks": 10, "expected_seconds": 1.5, "name": "Gitea"}
    assert call(port, "POST", "/api/library/start?slug=nope")[0] == 404


def test_start_returns_202_and_calls_start_async(make_server):
    port, fake, _ = make_server("per-library")
    assert call(port, "POST", "/api/library/start?slug=gitea") == (202, {"state": "starting"})
    assert fake.started == ["gitea"]


def test_post_rejects_foreign_host(make_server):
    port, fake, _ = make_server("per-library")
    code, _ = call(port, "POST", "/api/library/start?slug=gitea", host="evil.com")
    assert code == 403
    assert call(port, "GET", "/api/library?slug=gitea", host="evil.com")[0] == 403
    assert fake.started == []


def test_post_rejects_foreign_origin(make_server):
    port, fake, _ = make_server("per-library")
    c = HTTPConnection("127.0.0.1", port, timeout=10)
    c.request("POST", "/api/library/start?slug=gitea", headers={"Origin": "https://evil.com"})
    assert c.getresponse().status == 403
    c.close()
    assert fake.started == []


def test_search_requires_library_per_library(make_server, monkeypatch):
    port, _, _ = make_server("per-library")
    monkeypatch.setattr(store, "search", lambda *a, **k: pytest.fail("must not search"))
    code, body = call(port, "GET", "/api/search?q=hello")
    assert code == 400
    assert body == {"error": "Name a library: call docs_list and pass its slug as `library`."}
    code, body = call(port, "GET", "/api/search?q=hello&library=../etc")
    assert code == 404


def test_search_per_library_reports_loaded_seconds(make_server, monkeypatch):
    port, _, _ = make_server("per-library")
    seen = {}

    def with_library(s, library, fn):
        seen["library"] = library
        return fn("client"), 2.345

    monkeypatch.setattr(store, "with_library", with_library)
    monkeypatch.setattr(store, "search", lambda c, s, vec, q, **k: [_hit()])
    code, body = call(port, "GET", "/api/search?q=hello&library=gitea&version=1.22")
    assert code == 200 and seen["library"] == "gitea"
    assert body["loaded_seconds"] == 2.35 and len(body["hits"]) == 1


def test_shared_layout_search_unchanged(make_server, monkeypatch):
    port, fake, _ = make_server("shared")
    monkeypatch.setattr(store, "client_for", lambda s, library: "client")
    calls = []

    def fake_search(c, s, vec, q, **k):
        calls.append((c, q, k["library"]))
        return [_hit()]

    monkeypatch.setattr(store, "search", fake_search)
    code, body = call(port, "GET", "/api/search?q=hello")       # no library needed
    assert code == 200 and len(body["hits"]) == 1
    assert "loaded_seconds" not in body
    code, body = call(port, "GET", "/api/search?q=hello&library=gitea")
    assert code == 200
    assert calls == [("client", "hello", None), ("client", "hello", "gitea")]
    assert fake.started == []


def test_post_routes_resolve_and_library_start(make_server, monkeypatch):
    # Both POST endpoints share one do_POST; a second do_POST method would silently
    # replace the first (this happened in a merge and broke library start).
    port, fake, _ = make_server("per-library")
    monkeypatch.setattr(web, "resolve_links", lambda body: {"resolved": body})
    c = HTTPConnection("127.0.0.1", port, timeout=10)
    payload = json.dumps({"from": "libraries/gitea/1.22/a.md", "links": ["b.md"]})
    c.request("POST", "/api/resolve", body=payload, headers={"Content-Type": "application/json"})
    r = c.getresponse()
    assert r.status == 200
    assert json.loads(r.read()) == {"resolved": json.loads(payload)}
    c.close()
    assert call(port, "POST", "/api/library/start?slug=gitea") == (202, {"state": "starting"})
    assert fake.started == ["gitea"]
