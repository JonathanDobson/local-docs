import json

import pytest

from search import config, indexer, libserver, store
from search.embed import Embedder


@pytest.fixture
def root(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "ROOT", tmp_path)
    monkeypatch.setattr(config, "LIBS", tmp_path / "libraries")
    monkeypatch.setattr(config, "DATA", tmp_path / ".search")
    monkeypatch.setenv("LOCALDOCS_LAYOUT", "per-library")
    d = tmp_path / "libraries" / "demo" / "1"
    (d / "content").mkdir(parents=True)
    (d / "manifest.json").write_text(json.dumps({"name": "Demo"}))
    (d / "content" / "a.md").write_text("# Alpha\n\nalpha text about widgets and how the widget factory builds many widgets every day\n")
    (d / "content" / "b.md").write_text("# Beta\n\nbeta text about gadgets and how the gadget workshop assembles many gadgets daily\n")
    monkeypatch.setattr(Embedder, "dim", property(lambda self: 8))
    monkeypatch.setattr(Embedder, "documents",
                        lambda self, items, batch=32: [[1.0] + [0.0] * 7 for _ in items])
    yield tmp_path
    libserver.stop_all()


class _FakeClient:
    def __init__(self):
        self.rows = 0

    def load_collection(self, name):
        pass

    def upsert(self, name, rows):
        self.rows += len(rows)

    def delete(self, name, filter):
        pass

    def flush(self, name):
        pass

    def query(self, name, filter, output_fields):
        return [{"count(*)": self.rows}]


def test_per_library_index_touches_and_saves_state_each_flush(root, monkeypatch):
    """A long index run keeps its library's server from being idle-stopped or evicted (touch on every
    flush), and saves state.json as it goes, so an interrupted run resumes without duplicate rows."""
    fake = _FakeClient()
    sp = libserver.lib_dir("demo") / "state.json"
    sp.parent.mkdir(parents=True)
    touched = []
    monkeypatch.setattr(indexer, "FLUSH_CHUNKS", 1)
    monkeypatch.setattr(indexer, "_has_collection_on_disk", lambda s, slug: True)
    monkeypatch.setattr(libserver, "read_server", lambda slug: {"ready": True})    # a server already running
    monkeypatch.setattr(indexer, "client_for", lambda s, slug: fake)
    monkeypatch.setattr(libserver, "touch",
                        lambda slug: touched.append((slug, sorted(json.loads(sp.read_text())) if sp.exists() else [])))
    stats = indexer.index(config.load(), quiet=True)
    assert stats["files_indexed"] == 2
    flushes = [t for t in touched if t[1]]
    assert len(flushes) >= 2 and all(slug == "demo" for slug, _ in touched)
    assert flushes[0][1] == ["libraries/demo/1/content/a.md"]           # saved after the first file's flush
    assert flushes[-1][1] == ["libraries/demo/1/content/a.md", "libraries/demo/1/content/b.md"]


@pytest.mark.milvus
def test_index_per_library_writes_own_state(root):
    s = config.load()
    assert s.layout == "per-library"
    stats = indexer.index(s, quiet=True)
    assert stats["files_indexed"] == 2
    state = json.loads((libserver.lib_dir("demo") / "state.json").read_text())
    assert sorted(state) == ["libraries/demo/1/content/a.md", "libraries/demo/1/content/b.md"]
    assert not (config.DATA / "state").exists()                  # shared state untouched
    assert libserver.read_meta("demo")["chunks"] >= 2
    assert libserver.read_server("demo") is None                 # stopped afterwards
    # second run: nothing changed, nothing re-embedded
    again = indexer.index(s, quiet=True)
    assert again["files_indexed"] == 0
    assert libserver.read_server("demo") is None
    c = store.client_for(s, "demo")
    assert c.query(s.collection, filter="", output_fields=["count(*)"])[0]["count(*)"] == libserver.read_meta("demo")["chunks"]
