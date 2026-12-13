import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from search import config, libserver, store

REPO = Path(__file__).resolve().parent.parent
SERVE = "from search import config, libserver; raise SystemExit(libserver.serve(config.load(), 't'))"


def test_should_stop():
    assert libserver.should_stop(0, 899, 15) is False
    assert libserver.should_stop(0, 900, 15) is True


def test_pick_port_skips_busy():
    assert libserver.pick_port(lambda p: p != 19600) == 19601


def test_pick_port_none_free():
    with pytest.raises(SystemExit):
        libserver.pick_port(lambda p: False)


def test_read_server_removes_stale(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA", tmp_path)
    d = libserver.lib_dir("x")
    d.mkdir(parents=True)
    dead = subprocess.Popen([sys.executable, "-c", "pass"])
    dead.wait()
    (d / "server.json").write_text(json.dumps({"pid": dead.pid, "port": 19600, "ready": True, "started": 1}))
    assert libserver.read_server("x") is None
    assert not (d / "server.json").exists()


def test_read_server_live(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA", tmp_path)
    libserver._write_server("x", pid=os.getpid(), port=19600, ready=True, started=1)
    assert libserver.read_server("x")["port"] == 19600


def test_meta_merge(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA", tmp_path)
    assert libserver.read_meta("x") == {}
    libserver.write_meta("x", chunks=5)
    libserver.write_meta("x", last_start_s=1.5)
    assert libserver.read_meta("x") == {"chunks": 5, "last_start_s": 1.5}


def test_touch_and_last_used(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA", tmp_path)
    assert libserver.last_used("x") == 0
    libserver.touch("x")
    assert abs(libserver.last_used("x") - time.time()) < 5


def test_idle_stop_keeps_server_json_until_child_exits(tmp_path, monkeypatch):
    """While the supervisor stops its child, server.json stays (ready=False, with the pids), so a start
    arriving meanwhile waits for this supervisor instead of launching a second one on the locked data dir."""
    import dataclasses

    monkeypatch.setattr(config, "DATA", tmp_path / ".search")
    s = dataclasses.replace(config.load(), idle_minutes=0)
    schema = libserver.lib_dir("t") / "milvus" / "collections" / s.collection / "schema.json"
    schema.parent.mkdir(parents=True)
    schema.write_text("{}")

    class Proc:
        pid = os.getpid()

        def poll(self):
            return None

    class Client:
        def __init__(self, uri):
            pass

        def load_collection(self, name):
            pass

        def close(self):
            pass

    during_stop = []
    monkeypatch.setenv("LOCALDOCS_CHECK_SECONDS", "0.01")
    monkeypatch.setattr(libserver.signal, "signal", lambda *a: None)    # keep pytest's own handlers
    monkeypatch.setattr(libserver.subprocess, "Popen", lambda *a, **k: Proc())
    monkeypatch.setattr(libserver, "pick_port", lambda: 19698)
    monkeypatch.setattr(libserver, "_port_open", lambda port: True)
    monkeypatch.setattr(libserver, "MilvusClient", Client)
    monkeypatch.setattr(libserver, "_stop_child",
                        lambda proc, timeout=60: during_stop.append(libserver._read_json(libserver.lib_dir("t") / "server.json")))
    assert libserver.serve(s, "t") == 0
    assert len(during_stop) == 1
    info = during_stop[0]
    assert info.get("ready") is False
    assert info.get("pid") == os.getpid() and info.get("supervisor_pid") == os.getpid() and info.get("port") == 19698
    assert not (libserver.lib_dir("t") / "server.json").exists()     # removed once the child is gone


def _row(i: int, dim: int = 8) -> dict:
    return {"id": f"id{i}", "library": "t", "version": "1", "path": f"libraries/t/1/p{i}.md", "file_hash": "h",
            "breadcrumb": "t > p", "start_line": 1, "end_line": 2, "source_url": "", "text": f"hello {i}",
            "lexical": f"hello {i}", "dense": [1.0 if j == i % dim else 0.0 for j in range(dim)]}


@pytest.mark.milvus
def test_create_collection_without_partition_key(milvus_server):
    _, c = milvus_server
    store.create_collection(c, "plain", dim=8, partition_key=False)
    fields = {f["name"]: f for f in c.describe_collection("plain")["fields"]}
    assert not fields["library"].get("is_partition_key")
    c.insert("plain", [_row(i) for i in range(3)])
    c.flush("plain")
    assert c.query("plain", filter="", output_fields=["count(*)"])[0]["count(*)"] == 3


@pytest.mark.milvus
def test_create_collection_partition_key_default(milvus_server):
    _, c = milvus_server
    store.create_collection(c, "pk", dim=8)
    fields = {f["name"]: f for f in c.describe_collection("pk")["fields"]}
    assert fields["library"].get("is_partition_key")


def _seed(root: Path, name: str) -> None:
    """Create a tiny collection under root/.search/libs/t/milvus, then stop the seeding server."""
    _seed_slug(root, "t", name, 4)


def _run_supervisor(root: Path, idle: str) -> subprocess.Popen:
    env = {**os.environ, "LOCALDOCS_ROOT": str(root), "LOCALDOCS_IDLE_MINUTES": idle,
           "LOCALDOCS_CHECK_SECONDS": "0.5"}
    return subprocess.Popen([sys.executable, "-c", SERVE], cwd=REPO, env=env)


def _wait_for(pred, timeout=30):
    deadline = time.time() + timeout
    while time.time() < deadline:
        v = pred()
        if v:
            return v
        time.sleep(0.1)
    raise AssertionError("timed out")


def _ready_info(path: Path):
    def f():
        try:
            info = json.loads(path.read_text())
        except (OSError, ValueError):
            return None
        return info if info.get("ready") else None
    return f


@pytest.mark.milvus
def test_supervisor_lifecycle(tmp_path):
    from pymilvus import MilvusClient

    name = config.load().collection
    _seed(tmp_path, name)
    sj = tmp_path / ".search" / "libs" / "t" / "server.json"
    sup = _run_supervisor(tmp_path, "0.05")      # 3 s idle
    try:
        info = _wait_for(_ready_info(sj))
        c = MilvusClient(uri=f"http://127.0.0.1:{info['port']}")
        res = c.search(name, data=[[1.0] + [0.0] * 7], anns_field="dense", limit=2, output_fields=["path"],
                       search_params={"metric_type": "COSINE"})
        assert res[0]
        c.close()
        assert sup.wait(timeout=30) == 0
        assert not sj.exists()
        meta = json.loads((sj.parent / "meta.json").read_text())
        assert meta["last_start_s"] > 0
    finally:
        if sup.poll() is None:
            sup.kill()
            sup.wait()


@pytest.mark.milvus
def test_supervisor_refuses_without_data(tmp_path):
    (tmp_path / ".search").mkdir()
    sup = _run_supervisor(tmp_path, "1")
    assert sup.wait(timeout=30) != 0


@pytest.mark.milvus
def test_supervisor_sigterm_stops_child(tmp_path):
    _seed(tmp_path, config.load().collection)
    sj = tmp_path / ".search" / "libs" / "t" / "server.json"
    sup = _run_supervisor(tmp_path, "15")
    try:
        info = _wait_for(_ready_info(sj))
        sup.send_signal(signal.SIGTERM)
        assert sup.wait(timeout=30) == 0
        assert not sj.exists()
        _wait_for(lambda: not libserver._pid_alive(info["pid"]), 15)
    finally:
        if sup.poll() is None:
            sup.kill()
            sup.wait()


@pytest.mark.milvus
def test_supervisor_cleans_up_when_child_dies(tmp_path):
    _seed(tmp_path, config.load().collection)
    sj = tmp_path / ".search" / "libs" / "t" / "server.json"
    sup = _run_supervisor(tmp_path, "15")
    try:
        info = _wait_for(_ready_info(sj))
        os.kill(info["pid"], signal.SIGKILL)
        assert sup.wait(timeout=35) != 0
        assert not sj.exists()
    finally:
        if sup.poll() is None:
            sup.kill()
            sup.wait()


@pytest.mark.milvus
def test_create_collection_hnsw_sq(milvus_server):
    _, c = milvus_server
    store.create_collection(c, "sq", dim=8, dense_index="HNSW_SQ")
    c.insert("sq", [_row(i) for i in range(4)])
    c.flush("sq")
    assert c.describe_index("sq", "dense")["index_type"] == "HNSW_SQ"
    res = c.search("sq", data=[[1.0] + [0.0] * 7], anns_field="dense", limit=2, search_params={"metric_type": "COSINE"})
    assert res[0]



def _port_up(port: int) -> bool:
    import socket
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.5):
            return True
    except OSError:
        return False


def _seed_slug(root: Path, slug: str, name: str, rows: int) -> None:
    from pymilvus import MilvusClient
    import socket

    data = root / ".search" / "libs" / slug / "milvus"
    data.mkdir(parents=True)
    exe = str(Path(sys.executable).parent / "milvus-lite")  # the copy the code runs (store.py, libserver.py)
    if not Path(exe).exists():
        exe = shutil.which("milvus-lite") or exe
    with socket.socket() as sk:
        sk.bind(("127.0.0.1", 0))
        port = sk.getsockname()[1]
    proc = subprocess.Popen([exe, "server", "--data-dir", str(data), "--host", "127.0.0.1", "--port", str(port)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        _wait_for(lambda: _port_up(port))
        c = MilvusClient(uri=f"http://127.0.0.1:{port}")
        store.create_collection(c, name, dim=8, partition_key=False)
        c.insert(name, [_row(i) for i in range(rows)])
        c.flush(name)
        # Index files are written by a background thread; SIGINT (below) makes the server wait for it.
        c.search(name, data=[[1.0] + [0.0] * 7], anns_field="dense", limit=1, search_params={"metric_type": "COSINE"})
        c.close()
    finally:
        proc.send_signal(signal.SIGINT)     # graceful: SIGTERM can truncate index files being written
        proc.wait(timeout=60)


@pytest.mark.milvus
def test_concurrent_supervisors_get_distinct_ports_and_own_data(tmp_path):
    from pymilvus import MilvusClient

    name = config.load().collection
    _seed_slug(tmp_path, "a", name, 3)
    _seed_slug(tmp_path, "b", name, 5)
    env = {**os.environ, "LOCALDOCS_ROOT": str(tmp_path), "LOCALDOCS_IDLE_MINUTES": "15",
           "LOCALDOCS_CHECK_SECONDS": "0.5"}
    sups = [subprocess.Popen([sys.executable, "-c", SERVE.replace("'t'", f"'{slug}'")], cwd=REPO, env=env)
            for slug in ("a", "b")]
    try:
        infos = {slug: _wait_for(_ready_info(tmp_path / ".search" / "libs" / slug / "server.json"))
                 for slug in ("a", "b")}
        assert infos["a"]["port"] != infos["b"]["port"]
        for slug, n in (("a", 3), ("b", 5)):
            c = MilvusClient(uri=f"http://127.0.0.1:{infos[slug]['port']}")
            assert c.query(name, filter="", output_fields=["count(*)"])[0]["count(*)"] == n
            c.close()
    finally:
        for sup in sups:
            sup.terminate()
        for sup in sups:
            sup.wait(timeout=30)


@pytest.mark.milvus
def test_orphaned_server_is_reaped_when_supervisor_killed(tmp_path, monkeypatch):
    _seed(tmp_path, config.load().collection)
    sj = tmp_path / ".search" / "libs" / "t" / "server.json"
    sup = _run_supervisor(tmp_path, "15")
    try:
        info = _wait_for(_ready_info(sj))
        assert info["supervisor_pid"] == sup.pid
        sup.kill()
        sup.wait()
        assert libserver._pid_alive(info["pid"])        # the orphan is still running
        monkeypatch.setattr(config, "DATA", tmp_path / ".search")
        assert libserver.read_server("t") is None
        assert not sj.exists()
        _wait_for(lambda: not libserver._pid_alive(info["pid"]), 15)
    finally:
        if sup.poll() is None:
            sup.kill()
            sup.wait()
