"""Per-library Milvus Lite servers: paths, state files and the supervisor.

Each library gets its own data dir and its own `milvus-lite server`, started on
demand and stopped when idle. The supervisor (`serve`) owns one such server:
it starts it, publishes `server.json`, and stops it once the library has not
been used for `idle_minutes`.
"""
from __future__ import annotations

import fcntl
import json
import os
import signal
import socket
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Callable

from pymilvus import MilvusClient

from search import config
from search.config import Settings


def lib_dir(slug: str) -> Path:
    return config.DATA / "libs" / slug


def _read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {}


def _write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data))
    os.replace(tmp, path)


def _pid_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def read_server(slug: str) -> dict | None:
    """The running server's {"pid", "port", "ready", "started"}, or None. A file whose pid is dead is removed."""
    path = lib_dir(slug) / "server.json"
    info = _read_json(path)
    if not info:
        return None
    pid = info.get("pid")
    if not isinstance(pid, int) or not _pid_alive(pid):
        path.unlink(missing_ok=True)
        return None
    sup = info.get("supervisor_pid")
    if isinstance(sup, int) and not _pid_alive(sup):
        # The supervisor died without cleaning up: nothing will idle-stop its server any more.
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            pass
        path.unlink(missing_ok=True)
        return None
    return info


def _write_server(slug: str, **info) -> None:
    _write_json(lib_dir(slug) / "server.json", info)


def read_meta(slug: str) -> dict:
    return _read_json(lib_dir(slug) / "meta.json")


def write_meta(slug: str, **fields) -> None:
    _write_json(lib_dir(slug) / "meta.json", {**read_meta(slug), **fields})


def touch(slug: str) -> None:
    path = lib_dir(slug) / "last_used"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch()
    os.utime(path)


def last_used(slug: str) -> float:
    try:
        return (lib_dir(slug) / "last_used").stat().st_mtime
    except OSError:
        return 0.0


def port_is_free(port: int) -> bool:
    with socket.socket() as sock:
        try:
            sock.bind(("127.0.0.1", port))
        except OSError:
            return False
    return True


def pick_port(is_free: Callable[[int], bool] = port_is_free, ports=config.LIB_PORTS) -> int:
    for p in ports:
        if is_free(p):
            return p
    raise SystemExit(f"no free port in {ports.start}-{ports.stop - 1} for a library server")


def should_stop(last_used: float, now: float, idle_minutes: float) -> bool:
    return now - last_used >= idle_minutes * 60


def _port_open(port: int) -> bool:
    with socket.socket() as sock:
        sock.settimeout(0.5)
        return sock.connect_ex(("127.0.0.1", port)) == 0


def _stop_child(proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    proc.terminate()
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()


def serve(s: Settings, slug: str, wait: float = 60) -> int:
    """Run one library's Milvus Lite server until it has been idle for s.idle_minutes. Returns the exit code
    (0 after an idle or signalled stop, 1 if the server died or never became ready)."""
    d = lib_dir(slug)
    if not (d / "milvus" / "collections" / s.collection / "schema.json").exists():
        raise SystemExit(f"no per-library data for {slug}; run: python -m search split {slug}")
    if read_server(slug):
        raise SystemExit(f"a server for {slug} is already running")
    check = float(os.environ.get("LOCALDOCS_CHECK_SECONDS", 30))
    started = time.time()
    exe = os.path.join(os.path.dirname(sys.executable), "milvus-lite")
    stop = threading.Event()
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda *_: stop.set())
    proc = None
    try:
        # Port choice and the child's bind are serialized across supervisors: pick_port only probes
        # (bind and release), so two supervisors could otherwise pick the same port and one would
        # then report the other's server as its own.
        with open(d.parent / "ports.lock", "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            port = pick_port()
            with open(d / "milvus-lite.log", "ab") as log:
                proc = subprocess.Popen(
                    [exe, "server", "--data-dir", str(d / "milvus"), "--host", "127.0.0.1", "--port", str(port)],
                    stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
            _write_server(slug, pid=proc.pid, supervisor_pid=os.getpid(), port=port, ready=False, started=started)
            deadline = time.time() + wait
            while not _port_open(port):
                if proc.poll() is not None or stop.is_set() or time.time() > deadline:
                    print(f"library server for {slug} did not start; see {d / 'milvus-lite.log'}", file=sys.stderr)
                    return 1
                time.sleep(0.1)
            if proc.poll() is not None:     # something else answered on the port; our child failed to bind
                print(f"library server for {slug} did not start; see {d / 'milvus-lite.log'}", file=sys.stderr)
                return 1
        client = MilvusClient(uri=f"http://127.0.0.1:{port}")
        try:
            client.load_collection(s.collection)
        finally:
            client.close()
        _write_server(slug, pid=proc.pid, supervisor_pid=os.getpid(), port=port, ready=True, started=started)
        write_meta(slug, last_start_s=round(time.time() - started, 2))
        touch(slug)
        while not stop.wait(check):
            if proc.poll() is not None:
                print(f"library server for {slug} died; see {d / 'milvus-lite.log'}", file=sys.stderr)
                return 1
            if should_stop(last_used(slug), time.time(), s.idle_minutes):
                break
        return 0
    finally:
        (d / "server.json").unlink(missing_ok=True)
        if proc is not None:
            _stop_child(proc)
