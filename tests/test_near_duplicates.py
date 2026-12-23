"""Near-identical hits are shown once, but a page that differs in its numbers (another
version's upgrade steps, another limit) is a different answer and stays visible."""
from search import config
from search.cli import _fmt
from search.present import for_agent
from search.store import Hit, collapse_duplicates


def _hit(path, text, vec=(1.0, 0.0)):
    return Hit(score=1.0, path=path, library="demo", version="1", breadcrumb="Demo 1 › Page",
               start_line=1, end_line=3, text=text, source_url="", vec=list(vec))


def test_pages_with_different_version_numbers_stay_separate():
    hits = [_hit("8.0-upgrade.md", 'The 7.0 replica set must have featureCompatibilityVersion set to "7.0".'),
            _hit("7.0-upgrade.md", 'The 6.0 replica set must have featureCompatibilityVersion set to "6.0".')]
    kept = collapse_duplicates(hits, 0.97)
    assert [h.path for h in kept] == ["8.0-upgrade.md", "7.0-upgrade.md"]
    assert kept[0].also == []


def test_copies_are_collapsed():
    kept = collapse_duplicates([_hit("app/image.md", "Set quality to 75."), _hit("pages/image.md", "Set quality to 75.")], 0.97)
    assert [h.path for h in kept] == ["app/image.md"]
    assert kept[0].also == ["pages/image.md"]


def test_numbers_inside_links_do_not_keep_copies_apart():
    hits = [_hit("a.md", "See [caching](https://example.com/docs/16.4/caching) and https://example.com/v1/x for 3 options."),
            _hit("b.md", "See [caching](https://example.com/docs/16.5/caching) and https://example.com/v2/x for 3 options.")]
    assert [h.path for h in collapse_duplicates(hits, 0.97)] == ["a.md"]


def test_label_does_not_claim_the_text_is_the_same():
    h = _hit("app/image.md", "Set quality to 75.")
    h.also = ["pages/image.md"]
    for shown in (_fmt([h]), for_agent([h], config.load(), "quality")):
        assert "nearly the same text also in: pages/image.md" in shown
