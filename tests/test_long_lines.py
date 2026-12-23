"""One long line (a wide table row, minified text) is cut into several passages that share a
line range. Each must be indexed, found and shown on its own."""
import json

import pytest

from search import config, indexer
from search.chunker import MAX_CHARS, chunk_file, chunk_id
from search.store import Hit, fuse_rrf

LONG_ROW = "| `opt` | " + " ".join(f"word{i}" for i in range(700)) + " |"
PAGE = f"# Options\n\n| Name | Description |\n| --- | --- |\n{LONG_ROW}\n"
REL = "libraries/demo/1/content/options.md"


class _FakeEmbedder:
    def documents(self, items):
        return [[1.0, 0.0] for _ in items]


class _FakeMilvus:
    """Keeps rows by primary key, as Milvus does: a repeated id replaces the earlier row."""

    def __init__(self):
        self.rows = {}

    def upsert(self, name, rows):
        self.rows.update({r["id"]: r for r in rows})

    def delete(self, name, filter):
        self.rows = {k: r for k, r in self.rows.items() if f"path == '{r['path']}'" not in filter}


@pytest.fixture
def demo(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "ROOT", tmp_path)
    d = tmp_path / "libraries" / "demo" / "1"
    (d / "content").mkdir(parents=True)
    (d / "manifest.json").write_text(json.dumps({"name": "Demo"}))
    (d / "content" / "options.md").write_text(PAGE)
    (d / "content" / "short.md").write_text("# Short\n\nA short page that fits in one passage and never needs cutting.\n")
    return d


def _run(d, c, state, **kw):
    return indexer._run(config.load(), _FakeEmbedder(), c, d.parent / "state.json", state, [d], None,
                        lambda *a: None, **kw)


def test_every_piece_of_a_long_line_is_stored(demo):
    pieces = chunk_file(demo / "content" / "options.md", REL)
    assert len(LONG_ROW) > 2 * MAX_CHARS and len(pieces) == 3
    assert len({(p.start_line, p.end_line) for p in pieces}) < len(pieces)       # they do share a range
    c = _FakeMilvus()
    stats = _run(demo, c, {})
    stored = [r["text"] for r in c.rows.values() if r["path"] == REL]
    assert sorted(stored) == sorted(p.text for p in pieces)
    assert stats["chunks"] == len(c.rows)


def test_first_piece_keeps_the_id_it_had(demo):
    """Ids of passages that were stored correctly must not change, or every set needs re-indexing."""
    c = _FakeMilvus()
    _run(demo, c, {})
    for rel in (REL, REL.replace("options", "short")):
        first = {}
        for p in chunk_file(config.ROOT / rel, rel):
            first.setdefault((p.start_line, p.end_line), p.text)
        for lines, text in first.items():
            assert c.rows[chunk_id(rel, *lines)]["text"] == text


def test_repair_reindexes_only_files_with_shared_line_ranges(demo):
    c, state = _FakeMilvus(), {}
    _run(demo, c, state)
    complete = dict(c.rows)
    lost = [k for k, r in c.rows.items() if r["path"] == REL][-1]
    del c.rows[lost]
    assert _run(demo, c, state)["files_indexed"] == 0                 # unchanged files are normally skipped
    c.delete = lambda *a, **k: pytest.fail("repair must only add: an interrupted run would lose passages")
    assert _run(demo, c, state, repair=True)["files_indexed"] == 1
    assert c.rows == complete


def _hit(text, start=5, end=5, path=REL):
    return Hit(score=0.0, path=path, library="demo", version="1", breadcrumb="Demo 1 › Options",
               start_line=start, end_line=end, text=text, source_url="", vec=[1.0, 0.0])


def test_fusion_keeps_pieces_of_one_line_apart():
    a, b = _hit("first piece"), _hit("second piece")
    hits = fuse_rrf([a, b], [_hit("second piece")], k=60)
    assert [h.text for h in hits] == ["second piece", "first piece"]
