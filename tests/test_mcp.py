"""MCP docs_search: library requirement and load-time note in per-library layout."""
import pytest

from search import config, mcp_server, store


class _Emb:
    def query(self, q):
        return [0.0]


def _setup(monkeypatch, layout):
    monkeypatch.setenv("LOCALDOCS_LAYOUT", layout)
    s = config.load()
    monkeypatch.setattr(mcp_server, "_state", {"s": s, "emb": _Emb(), "client": object()})
    return s


def test_docs_search_requires_library_per_library(monkeypatch):
    _setup(monkeypatch, "per-library")
    called = []
    monkeypatch.setattr(store, "ensure_running", lambda *a, **k: called.append(a), raising=False)
    monkeypatch.setattr(store, "with_library", lambda *a, **k: called.append(a))
    for lib in (None, ""):
        out = mcp_server.docs_search("how do I x", library=lib)
        assert out == "Name a library: call docs_list and pass its slug as `library`."
    assert called == []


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
