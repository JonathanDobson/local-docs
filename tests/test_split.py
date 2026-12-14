import json
from pathlib import Path

import pytest

from search import config, indexer, libserver, split, store
from tests.test_libserver_supervisor import _row


def test_state_subset():
    state = {"libraries/a/1/x.md": "h1", "libraries/a/2/y.md": "h2", "libraries/ab/1/z.md": "h3",
             "libraries/b/1/w.md": "h4"}
    assert split.state_for(state, "a") == {"libraries/a/1/x.md": "h1", "libraries/a/2/y.md": "h2"}
    assert split.state_for(state, "none") == {}


@pytest.fixture
def shared(tmp_path, monkeypatch, milvus_server):
    """A shared collection holding libraries a (3 rows) and b (2), plus a docs set `empty` with no rows."""
    _, c = milvus_server
    monkeypatch.setattr(config, "DATA", tmp_path / ".search")
    s = config.load()
    store.create_collection(c, s.collection, dim=8)
    rows = []
    for lib, n in (("a", 3), ("b", 2)):
        for i in range(n):
            r = _row(len(rows))
            r.update(library=lib, path=f"libraries/{lib}/1/p{i}.md", text=f"{lib} word{i} common", lexical=f"{lib} word{i} common")
            rows.append(r)
    c.insert(s.collection, rows)
    c.flush(s.collection)
    c.search(s.collection, data=[[1.0] + [0.0] * 7], anns_field="dense", limit=1, search_params={"metric_type": "COSINE"})
    state = {f"libraries/{r['library']}/1/p.md": "hash" for r in rows}
    sp = config.DATA / "state" / f"{s.collection}.json"
    sp.parent.mkdir(parents=True)
    sp.write_text(json.dumps(state))
    monkeypatch.setattr(store, "client", lambda _s: c)
    monkeypatch.setattr(indexer, "docs_sets",
                        lambda sel=None: [Path(f"libraries/{x}/1") for x in ("a", "b", "empty") if sel in (None, x)])
    yield s, c
    libserver.stop_all()


def _own_count(s, slug):
    with libserver.temporary_server(s, slug) as c:
        store.ensure_loaded(c, s.collection)
        return c.query(s.collection, filter="", output_fields=["count(*)"])[0]["count(*)"]


@pytest.mark.milvus
def test_split_copies_and_skips(shared):
    s, _ = shared
    res = split.split(s, log=lambda *_: None)
    assert res["a"]["rows"] == 3 and not res["a"]["skipped"]
    assert res["b"]["rows"] == 2 and not res["b"]["skipped"]
    assert res["empty"] == {"rows": 0, "skipped": True, "seconds": 0.0}
    assert not libserver.lib_dir("empty").exists()
    assert (_own_count(s, "a"), _own_count(s, "b")) == (3, 2)
    assert json.loads((libserver.lib_dir("a") / "state.json").read_text()) == {"libraries/a/1/p.md": "hash"}
    assert libserver.read_meta("a")["chunks"] == 3 and libserver.read_meta("b")["chunks"] == 2
    again = split.split(s, log=lambda *_: None)
    assert again["a"]["skipped"] and again["b"]["skipped"]
    assert not list(libserver.lib_dir("a").glob("milvus.old-*"))
    assert not (config.DATA / "milvus").exists()          # shared data is never written


@pytest.mark.milvus
def test_split_fresh_dir_when_counts_differ(shared):
    s, _ = shared
    split.split(s, "a", log=lambda *_: None)
    with libserver.temporary_server(s, "a") as c:         # make the copy stale
        store.ensure_loaded(c, s.collection)
        c.delete(s.collection, ids=["id0"])
        c.flush(s.collection)
    res = split.split(s, "a", log=lambda *_: None)
    assert res["a"]["rows"] == 3 and not res["a"]["skipped"]
    assert len(list(libserver.lib_dir("a").glob("milvus.old-*"))) == 1
    assert _own_count(s, "a") == 3


@pytest.mark.milvus
def test_split_refuses_with_supervisor(shared):
    import os
    s, _ = shared
    libserver._write_server("a", pid=os.getpid(), supervisor_pid=os.getpid(), port=19999, ready=True, started=1)
    try:
        with pytest.raises(SystemExit):
            split.split(s, "a", log=lambda *_: None)
    finally:
        (libserver.lib_dir("a") / "server.json").unlink()     # it names this process; stop_all must not see it


@pytest.mark.milvus
def test_split_preserves_search(shared):
    s, shared_c = shared
    split.split(s, "a", log=lambda *_: None)
    store.ensure_loaded(shared_c, s.collection)
    qv = [0.0, 1.0] + [0.0] * 6
    kw = dict(anns_field="dense", limit=3, output_fields=["id"], search_params={"metric_type": "COSINE"})
    want_dense = shared_c.search(s.collection, data=[qv], filter="library == 'a'", **kw)[0]
    want_bm25 = shared_c.search(s.collection, data=["word2"], anns_field="sparse", limit=3, output_fields=["id"],
                                filter="library == 'a'")[0]
    with libserver.temporary_server(s, "a") as c:
        store.ensure_loaded(c, s.collection)
        got_dense = c.search(s.collection, data=[qv], **kw)[0]
        got_bm25 = c.search(s.collection, data=["word2"], anns_field="sparse", limit=3, output_fields=["id"])[0]
    assert [h["id"] for h in got_dense] == [h["id"] for h in want_dense]
    assert [h["id"] for h in got_bm25] == [h["id"] for h in want_bm25]
    assert got_dense[0]["id"] == "id1" and got_bm25[0]["id"] == "id2"


@pytest.mark.milvus
def test_split_recovers_unloadable_collection(shared):
    s, _ = shared
    split.split(s, "a", log=lambda *_: None)
    sidecars = [p for p in (libserver.lib_dir("a") / "milvus").rglob("*") if p.suffix in (".idx", ".sidx")]
    assert sidecars
    for p in sidecars:
        p.write_bytes(p.read_bytes()[:3])             # what a killed server leaves behind
    res = split.split(s, "a", log=lambda *_: None)
    assert res["a"]["rows"] == 3 and not res["a"]["skipped"]
    assert len(list(libserver.lib_dir("a").glob("milvus.old-*"))) == 1
    assert _own_count(s, "a") == 3


@pytest.mark.milvus
def test_skipped_library_keeps_its_state_file(shared):
    s, _ = shared
    split.split(s, "a", log=lambda *_: None)
    sf = libserver.lib_dir("a") / "state.json"
    sf.write_text(json.dumps({"libraries/a/1/p.md": "old-hash"}))
    sp = config.DATA / "state" / f"{s.collection}.json"
    sp.write_text(json.dumps({"libraries/a/1/p.md": "new-hash"}))      # the shared index re-indexed the file
    assert split.split(s, "a", log=lambda *_: None)["a"]["skipped"]
    assert json.loads(sf.read_text()) == {"libraries/a/1/p.md": "old-hash"}


@pytest.mark.milvus
def test_temporary_server_exit_leaves_loadable_indexes(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA", tmp_path / ".search")
    s = config.load()
    for i in range(5):
        slug = f"r{i}"
        with libserver.temporary_server(s, slug) as c:
            store.create_collection(c, s.collection, dim=8, partition_key=False)
            c.insert(s.collection, [{**_row(j), "library": slug} for j in range(50)])
            c.flush(s.collection)
        with libserver.temporary_server(s, slug) as c:
            store.ensure_loaded(c, s.collection)
            hit = c.search(s.collection, data=[[1.0] + [0.0] * 7], anns_field="dense", limit=1,
                           search_params={"metric_type": "COSINE"})
            assert hit[0]


@pytest.mark.milvus
def test_split_writes_missing_state_without_recopy(shared):
    s, _ = shared
    split.split(s, "a", log=lambda *_: None)
    sf = libserver.lib_dir("a") / "state.json"
    sf.unlink()                                                   # crash between the copy and the state write
    libserver.lib_dir("a").joinpath("meta.json").unlink()
    res = split.split(s, "a", log=lambda *_: None)
    assert res["a"]["rows"] == 3
    assert json.loads(sf.read_text()) == {"libraries/a/1/p.md": "hash"}
    assert libserver.read_meta("a")["chunks"] == 3
    assert not list(libserver.lib_dir("a").glob("milvus.old-*"))  # no re-copy


@pytest.mark.milvus
def test_stop_server_interrupts_gracefully(tmp_path, monkeypatch):
    """store.stop_server (the shared server's stop) uses SIGINT and waits for the process to exit."""
    import shutil
    import subprocess
    import sys
    import tests.conftest as cf
    monkeypatch.setattr(config, "DATA", tmp_path / ".search")
    monkeypatch.setattr(store, "DATA", tmp_path / ".search")
    exe = str(Path(sys.executable).parent / "milvus-lite")  # the copy the code runs (store.py, libserver.py)
    if not Path(exe).exists():
        exe = shutil.which("milvus-lite") or exe
    port = cf._free_port()
    data = tmp_path / ".search" / "milvus"       # the shared data dir: stop_server checks the pid is milvus-lite on it
    data.mkdir(parents=True)
    proc = subprocess.Popen([exe, "server", "--data-dir", str(data), "--host", "127.0.0.1", "--port", str(port)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        import time
        deadline = time.time() + 30
        while not store._port_open(port):
            assert time.time() < deadline and proc.poll() is None
            time.sleep(0.2)
        config.DATA.mkdir(parents=True, exist_ok=True)
        (config.DATA / "milvus-lite.pid").write_text(str(proc.pid))
        sent = []
        real_kill = store.os.kill
        monkeypatch.setattr(store.os, "kill", lambda pid, sig: (sent.append(sig), real_kill(pid, sig))[1])
        assert store.stop_server() is True
        assert proc.poll() is not None                            # already gone when stop_server returns
        import signal
        assert [sig for sig in sent if sig != 0][0] == signal.SIGINT    # 0: liveness probes
        assert not (config.DATA / "milvus-lite.pid").exists()
    finally:
        if proc.poll() is None:
            proc.kill()
        proc.wait()
