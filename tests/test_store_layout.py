import dataclasses

import pytest

from search import config, libserver, store
from tests.test_libserver_manager import root  # noqa: F401  (fixture)
from tests.test_libserver_supervisor import _seed_slug


@pytest.fixture(autouse=True)
def _clean_cache():
    store._clients.clear()
    yield
    store._clients.clear()


def _per_library():
    return dataclasses.replace(config.load(), layout="per-library")


def test_shared_layout_ignores_library(monkeypatch):
    sentinel = object()
    monkeypatch.setattr(store, "client", lambda s: sentinel)
    s = dataclasses.replace(config.load(), layout="shared")
    assert store.client_for(s, None) is sentinel
    assert store.client_for(s, "gitea") is sentinel


def test_per_library_requires_library():
    with pytest.raises(store.LibraryRequired) as e:
        store.client_for(_per_library(), None)
    assert str(e.value) == "Name a library: call docs_list and pass its slug as `library`."


@pytest.mark.milvus
def test_with_library_reports_start_time(root):  # noqa: F811
    s = _per_library()
    _seed_slug(root, "t", s.collection, 3)
    n, started = store.with_library(s, "t", lambda c: c.query(s.collection, filter="", output_fields=["count(*)"])[0]["count(*)"])
    assert n == 3 and isinstance(started, float) and started > 0
    n, started = store.with_library(s, "t", lambda c: c.query(s.collection, filter="", output_fields=["count(*)"])[0]["count(*)"])
    assert n == 3 and started is None


@pytest.mark.milvus
def test_with_library_retries_after_server_gone(root):  # noqa: F811
    s = _per_library()
    _seed_slug(root, "t", s.collection, 3)

    def count(c):
        return c.query(s.collection, filter="", output_fields=["count(*)"])[0]["count(*)"]

    assert store.with_library(s, "t", count)[0] == 3
    libserver.stop("t")
    assert store.with_library(s, "t", count)[0] == 3
