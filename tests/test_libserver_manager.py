import dataclasses
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest

from search import config, libserver
from tests.test_libserver_supervisor import REPO, _seed_slug, _wait_for


@pytest.fixture
def root(tmp_path, monkeypatch):
    """A temp local-docs root: this process and every supervisor it launches use tmp_path/.search."""
    (tmp_path / ".search").mkdir()
    monkeypatch.setattr(config, "DATA", tmp_path / ".search")
    monkeypatch.setenv("LOCALDOCS_ROOT", str(tmp_path))
    yield tmp_path
    libserver.stop_all()
    libserver._errors.clear()


def _supervisors(root: Path, slug: str) -> list[int]:
    """Pids of `python -m search lib-server <slug>` processes running against this root."""
    pids = []
    if not Path("/proc").is_dir():
        # macOS: ps can't show another process's environment, so match on the command line only
        # (test slugs are made-up names, so a real supervisor won't match).
        out = subprocess.run(["ps", "-A", "-ww", "-o", "pid=,args="], capture_output=True, text=True).stdout
        for line in out.splitlines():
            pid, _, args = line.strip().partition(" ")
            argv = args.split()
            if "lib-server" in argv and slug in argv:
                pids.append(int(pid))
        return pids
    for p in Path("/proc").iterdir():
        if not p.name.isdigit():
            continue
        try:
            argv = (p / "cmdline").read_bytes().split(b"\0")
            env = (p / "environ").read_bytes().split(b"\0")
        except OSError:
            continue
        if b"lib-server" in argv and slug.encode() in argv and f"LOCALDOCS_ROOT={root}".encode() in env:
            pids.append(int(p.name))
    return pids


def test_choose_evict():
    running = [("a", 30.0), ("b", 10.0), ("c", 20.0)]
    assert libserver.choose_evict(running, 3) == ["b"]
    assert libserver.choose_evict(running[:2], 3) == []
    assert libserver.choose_evict(running[:2], 1) == ["b", "a"]


BAD_SLUGS = ["..", ".", "", "a/b", "../x", "/abs", "-x", ".hidden", "Upper", "a b"]


def test_valid_slug():
    for good in ("gitea", "aws-sdk-js-v3", "typescript-blog", "a.b", "a_b", "0x"):
        assert libserver.valid_slug(good)
    for bad in BAD_SLUGS:
        assert not libserver.valid_slug(bad)


@pytest.mark.parametrize("slug", BAD_SLUGS)
def test_lib_dir_rejects_bad_slug(root, slug):
    with pytest.raises(ValueError):
        libserver.lib_dir(slug)


@pytest.mark.parametrize("slug", ["..", "a/b"])
def test_ensure_running_never_launches_for_bad_slug(root, monkeypatch, slug):
    # ".." would otherwise resolve to .search/ itself, whose shared schema.json passes the data check.
    schema = config.DATA / "milvus" / "collections" / config.load().collection / "schema.json"
    schema.parent.mkdir(parents=True)
    schema.write_text("{}")
    launched = []
    monkeypatch.setattr(libserver, "_launch", lambda *a: launched.append(a))
    with pytest.raises(ValueError):
        libserver.ensure_running(config.load(), slug)
    assert launched == []


def test_cli_search_rejects_bad_slug(root, monkeypatch):
    from search import cli, store
    monkeypatch.setenv("LOCALDOCS_LAYOUT", "per-library")
    monkeypatch.setattr(store, "client_for", lambda *a: pytest.fail("must not connect"))
    with pytest.raises(SystemExit) as e:
        cli.main(["search", "x", "-l", ".."])
    assert "not a library slug" in str(e.value)


@pytest.mark.parametrize("cmd", [["down"], ["lib-server", "x"], ["stats"], ["mcp"], ["eval-compare", "a", "b"]])
def test_model_guard_spares_management_commands(root, monkeypatch, cmd):
    from search import cli, mcp_server, store
    monkeypatch.setenv("LOCALDOCS_LAYOUT", "per-library")
    monkeypatch.setenv("LOCALDOCS_MODEL", "nomic-embed-text")
    monkeypatch.setattr(store, "stop_server", lambda: False)
    monkeypatch.setattr(libserver, "stop_all", lambda: [])
    monkeypatch.setattr(libserver, "serve", lambda s, slug: 0)
    monkeypatch.setattr(cli, "cmd_stats", lambda s, a: None)
    monkeypatch.setattr(cli, "cmd_eval_compare", lambda a: 0)
    monkeypatch.setattr(mcp_server, "run", lambda: None)
    assert cli.main(cmd) == 0


@pytest.mark.parametrize("cmd", [["index"], ["search", "q", "-l", "gitea"], ["eval", "--scoped"], ["split"], ["web"]])
def test_model_guard_still_blocks_data_commands(root, monkeypatch, cmd):
    from search import cli, indexer, split, web
    monkeypatch.setenv("LOCALDOCS_LAYOUT", "per-library")
    monkeypatch.setenv("LOCALDOCS_MODEL", "nomic-embed-text")
    for mod, name in ((indexer, "index"), (split, "split"), (web, "serve"), (cli, "cmd_search"), (cli, "cmd_eval")):
        monkeypatch.setattr(mod, name, lambda *a, **k: pytest.fail("guard did not stop the command"))
    with pytest.raises(SystemExit, match="model comparison runs in shared layout"):
        cli.main(cmd)


def test_ensure_running_waits_for_stopping_supervisor(root, monkeypatch):
    """A supervisor shutting down leaves server.json with ready=False until its child has exited (see serve).
    ensure_running must wait for that supervisor to exit before launching a new one."""
    s = config.load()
    schema = libserver.lib_dir("w") / "milvus" / "collections" / s.collection / "schema.json"
    schema.parent.mkdir(parents=True)
    schema.write_text("{}")
    stopping = subprocess.Popen(["sleep", "1.5"])       # stands in for the stopping supervisor and its child
    libserver._write_server("w", pid=stopping.pid, supervisor_pid=stopping.pid, port=19699, ready=False, started=1)
    seen = []

    def launch(s, slug):
        seen.append(libserver._pid_alive(stopping.pid))
        raise RuntimeError("stop here")

    monkeypatch.setattr(libserver, "_launch", launch)
    try:
        with pytest.raises(RuntimeError, match="stop here"):
            libserver.ensure_running(s, "w", timeout=30)
        assert seen == [False]
    finally:
        stopping.kill()
        stopping.wait()


def test_status_stopped_and_expected(root):
    assert libserver.status("x") == {"state": "stopped", "chunks": None, "expected_seconds": 0.5}
    libserver.write_meta("x", chunks=58147)
    st = libserver.status("x")
    assert st["state"] == "stopped"
    assert st["chunks"] == 58147
    assert st["expected_seconds"] == pytest.approx(6.5)
    libserver.write_meta("x", last_start_s=2.25)
    assert libserver.status("x")["expected_seconds"] == 2.25


def test_status_starting_while_start_lock_held(root):
    import fcntl

    d = libserver.lib_dir("x")
    d.mkdir(parents=True)
    with open(d / "start.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        assert libserver.status("x")["state"] == "starting"
    assert libserver.status("x")["state"] == "stopped"
    libserver._write_server("x", pid=os.getpid(), port=19600, ready=False, started=1)
    assert libserver.status("x")["state"] == "starting"
    libserver._write_server("x", pid=os.getpid(), port=19600, ready=True, started=1)
    assert libserver.status("x")["state"] == "ready"


def test_missing_library_data_errors_fast(root):
    t = time.time()
    with pytest.raises(SystemExit) as e:
        libserver.ensure_running(config.load(), "empty")
    assert time.time() - t < 2
    assert "search split" in str(e.value)


def test_start_async_error_reported(root):
    libserver.start_async(config.load(), "empty")
    st = _wait_for(lambda: (lambda x: x if x["state"] == "error" else None)(libserver.status("empty")), 5)
    assert "search split" in st["error"]


def test_status_ready_server_outranks_stale_error(root):
    libserver._errors["x"] = "an earlier start failed"
    assert libserver.status("x")["state"] == "error"
    libserver._write_server("x", pid=os.getpid(), supervisor_pid=os.getpid(), port=19600, ready=True, started=1)
    assert libserver.status("x")["state"] == "ready"
    assert "x" not in libserver._errors     # and the stale error is dropped
    (libserver.lib_dir("x") / "server.json").unlink()
    assert libserver.status("x")["state"] == "stopped"


def test_orphan_reap_spares_unrelated_process(root):
    """A recorded child pid that now belongs to some other program (pid reuse) is not killed."""
    other = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
    dead = subprocess.Popen([sys.executable, "-c", "pass"])
    dead.wait()
    try:
        libserver._write_server("x", pid=other.pid, supervisor_pid=dead.pid, port=19600, ready=True, started=1)
        assert libserver.read_server("x") is None
        assert not (libserver.lib_dir("x") / "server.json").exists()
        time.sleep(0.3)
        assert other.poll() is None
    finally:
        other.kill()
        other.wait()


def test_lib_server_cli_refuses_without_data(root):
    r = subprocess.run([sys.executable, "-m", "search", "lib-server", "empty"], cwd=REPO,
                       capture_output=True, text=True, timeout=60)
    assert r.returncode != 0
    assert "search split" in r.stderr


@pytest.mark.milvus
def test_ensure_running_then_stop(root):
    from pymilvus import MilvusClient

    s = config.load()
    _seed_slug(root, "t", s.collection, 4)
    port = libserver.ensure_running(s, "t")
    info = libserver.read_server("t")
    assert info["ready"] and info["port"] == port
    assert libserver.status("t")["state"] == "ready"
    assert libserver.ensure_running(s, "t") == port        # already running: same server
    c = MilvusClient(uri=f"http://127.0.0.1:{port}")
    assert c.query(s.collection, filter="", output_fields=["count(*)"])[0]["count(*)"] == 4
    c.close()
    assert libserver.running_servers()[0][0] == "t"
    assert libserver.stop("t") is True
    assert not libserver._pid_alive(info["pid"])            # stop waits for the milvus-lite child too
    assert not libserver._pid_alive(info["supervisor_pid"])
    assert libserver.read_server("t") is None
    assert libserver.status("t")["state"] == "stopped"
    assert libserver.stop("t") is False
    assert (libserver.lib_dir("t") / "supervisor.log").exists()


@pytest.mark.milvus
def test_concurrent_start_single_server(root):
    s = config.load()
    _seed_slug(root, "conc", s.collection, 3)
    code = "from search import config, libserver; print(libserver.ensure_running(config.load(), 'conc'))"
    proc = subprocess.Popen([sys.executable, "-c", code], cwd=REPO, stdout=subprocess.PIPE, text=True,
                            env={**os.environ, "LOCALDOCS_ROOT": str(root)})
    ports, errors = [], []

    def run():
        try:
            ports.append(libserver.ensure_running(s, "conc"))
        except BaseException as e:      # noqa: BLE001 - reported below
            errors.append(e)

    threads = [threading.Thread(target=run) for _ in range(2)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=120)
    out, _ = proc.communicate(timeout=120)
    assert not errors and proc.returncode == 0
    ports.append(int(out.strip().splitlines()[-1]))
    assert len(set(ports)) == 1
    sups = _supervisors(root, "conc")
    assert sups == [libserver.read_server("conc")["supervisor_pid"]]


@pytest.mark.milvus
def test_eviction_respects_max_servers(root):
    s = dataclasses.replace(config.load(), max_servers=1)
    _seed_slug(root, "a", s.collection, 2)
    _seed_slug(root, "b", s.collection, 3)
    libserver.ensure_running(s, "a")
    a = libserver.read_server("a")
    libserver.ensure_running(s, "b")
    assert libserver.read_server("a") is None
    assert not libserver._pid_alive(a["pid"])
    assert [slug for slug, _ in libserver.running_servers()] == ["b"]


@pytest.mark.milvus
def test_supervisor_exit_during_start_is_reported(root):
    """A supervisor that exits while starting fails fast with its log tail. Here another milvus-lite (as a
    just-stopped server still shutting down would) holds the data dir, so the supervisor's own child exits."""
    import shutil
    import socket

    s = config.load()
    _seed_slug(root, "bad", s.collection, 2)
    exe = str(Path(sys.executable).parent / "milvus-lite")  # the copy the code runs (store.py, libserver.py)
    if not Path(exe).exists():
        exe = shutil.which("milvus-lite") or exe
    with socket.socket() as sk:
        sk.bind(("127.0.0.1", 0))
        port = sk.getsockname()[1]
    holder = subprocess.Popen([exe, "server", "--data-dir", str(libserver.lib_dir("bad") / "milvus"),
                               "--host", "127.0.0.1", "--port", str(port)],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        _wait_for(lambda: libserver._port_open(port))
        t = time.time()
        with pytest.raises(SystemExit) as e:
            libserver.ensure_running(s, "bad", timeout=60)
        assert time.time() - t < 30
        assert "bad" in str(e.value) and "supervisor.log" in str(e.value)
        assert libserver.read_server("bad") is None
        assert _supervisors(root, "bad") == []
    finally:
        holder.terminate()
        holder.wait(timeout=15)
