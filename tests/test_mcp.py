"""MCP docs_search: library requirement and load-time note in per-library layout."""
import json

import pytest

from search import config, libserver, mcp_server, store


class _Emb:
    def query(self, q):
        return [0.0]


@pytest.fixture(autouse=True)
def _libs(tmp_path, monkeypatch):
    """A temp libraries/ with the sets these tests name (docs_search checks `library` against it)."""
    for slug in ("entra", "gitea"):
        d = tmp_path / "libraries" / slug / "1"
        d.mkdir(parents=True)
        (d / "manifest.json").write_text(json.dumps({"name": slug}))
    monkeypatch.setattr(config, "LIBS", tmp_path / "libraries")
    monkeypatch.setattr(config, "DATA", tmp_path / ".search")


def _setup(monkeypatch, layout):
    monkeypatch.setenv("LOCALDOCS_LAYOUT", layout)
    s = config.load()
    monkeypatch.setattr(mcp_server, "_state", {"s": s, "emb": _Emb(), "client": object()})
    return s


def test_docs_search_requires_library_per_library(monkeypatch):
    _setup(monkeypatch, "per-library")
    called = []
    monkeypatch.setattr(libserver, "ensure_running", lambda *a, **k: called.append(a))
    monkeypatch.setattr(store, "with_library", lambda *a, **k: called.append(a))
    for lib in (None, ""):
        out = mcp_server.docs_search("how do I x", library=lib)
        assert out == "Name a library: call docs_list and pass its slug as `library`."
    assert called == []


@pytest.mark.parametrize("lib", ["nope", "..", "gitea/28", "a/b", "Gitea"])
def test_docs_search_unknown_library_starts_nothing(monkeypatch, lib):
    _setup(monkeypatch, "per-library")
    called = []
    monkeypatch.setattr(libserver, "ensure_running", lambda *a, **k: called.append(a))
    monkeypatch.setattr(libserver, "start_async", lambda *a, **k: called.append(a))
    out = mcp_server.docs_search("how do I x", library=lib)
    assert out == f"Unknown library `{lib}`. Call docs_list and pass one of its slugs as `library`."
    assert called == []


def test_docs_search_start_failure_returns_text(monkeypatch):
    """A library server that cannot start (SystemExit from libserver) must not kill the MCP process."""
    _setup(monkeypatch, "per-library")

    def boom(s, slug, timeout=120):
        raise SystemExit("library server for gitea did not become ready in time; see supervisor.log")

    monkeypatch.setattr(libserver, "ensure_running", boom)
    monkeypatch.setattr(libserver, "read_server", lambda slug: None)
    out = mcp_server.docs_search("how do I x", library="gitea")
    assert out == "library server for gitea did not become ready in time; see supervisor.log"


def test_docs_search_library_required_from_store_returns_text(monkeypatch):
    _setup(monkeypatch, "per-library")

    def raise_required(*a, **k):
        raise store.LibraryRequired()

    monkeypatch.setattr(store, "with_library", raise_required)
    assert mcp_server.docs_search("x", library="gitea") == str(store.LibraryRequired())


def test_docs_search_reports_load_time(monkeypatch):
    _setup(monkeypatch, "per-library")
    seen = {}

    def fake(s, library, fn):
        seen["library"] = library
        return [], 6.8

    monkeypatch.setattr(store, "with_library", fake)
    out = mcp_server.docs_search("sso", library="entra")
    assert seen["library"] == "entra"
    assert out.endswith("\n(loaded entra in 6.8 s)")


def test_no_load_note_when_server_already_running(monkeypatch):
    _setup(monkeypatch, "per-library")
    monkeypatch.setattr(store, "with_library", lambda s, lib, fn: ([], None))
    assert "loaded" not in mcp_server.docs_search("sso", library="entra")


def test_shared_layout_no_library_ok(monkeypatch):
    _setup(monkeypatch, "shared")
    monkeypatch.setattr(store, "search", lambda *a, **k: [])
    monkeypatch.setattr(store, "with_library", lambda s, lib, fn: (fn(object()), None))
    out = mcp_server.docs_search("sso")
    assert "Name a library" not in out and "loaded" not in out


def test_instructions_say_pass_library():
    assert "Always pass `library`" in mcp_server.INSTRUCTIONS
