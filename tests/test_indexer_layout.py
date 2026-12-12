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
