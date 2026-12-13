"""Per-library Milvus Lite servers: paths, state files and the supervisor.

Each library gets its own data dir and its own `milvus-lite server`, started on
demand and stopped when idle. The supervisor (`serve`) owns one such server:
it starts it, publishes `server.json`, and stops it once the library has not
been used for `idle_minutes`. `ensure_running` / `start_async` start supervisors on demand
(one per library, at most `max_servers`, least recently used evicted), `stop` stops them,
and `status` reports their state.
"""
from __future__ import annotations

import fcntl
import json
import os
import re
import signal
import socket
import subprocess
import sys
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Callable, Iterator, NoReturn

from pymilvus import MilvusClient

from search import config
from search.config import Settings


_SLUG = re.compile(r"[a-z0-9][a-z0-9._-]*")


def valid_slug(slug: str) -> bool:
    """Whether slug can name a library folder: no "/", "." or "..", nothing that leaves .search/libs/."""
    return isinstance(slug, str) and bool(_SLUG.fullmatch(slug))


def lib_dir(slug: str) -> Path:
    if not valid_slug(slug):
        raise ValueError(f"not a library slug: {slug!r}")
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
    try:    # a zombie (exited, not yet reaped by its parent) is not running
        stat = Path(f"/proc/{pid}/stat").read_text()
        return stat[stat.rindex(")") + 2] != "Z"
    except (OSError, ValueError, IndexError):
        return True


def _is_our_milvus(pid: int, slug: str) -> bool:
    """Whether pid is still this library's milvus-lite server (and not an unrelated process reusing the pid)."""
    try:
        argv = Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0")
    except OSError:
        return False
    cmd = b" ".join(argv)
    return b"milvus-lite" in cmd and str(lib_dir(slug) / "milvus").encode() in argv


def read_server(slug: str) -> dict | None:
    """The running server's {"pid", "supervisor_pid", "port", "ready", "started"}, or None. A file whose
    child or supervisor is dead is removed (and an orphaned child is stopped)."""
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
        if _is_our_milvus(pid, slug):
            try:
                os.kill(pid, signal.SIGINT)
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


_RESET_SIGINT = "import os, signal, sys; signal.signal(signal.SIGINT, signal.SIG_DFL); os.execv(sys.argv[1], sys.argv[1:])"


def milvus_cmd(argv: list[str]) -> list[str]:
    """argv wrapped so the program starts with SIGINT at its default. A process started in the background by
    a non-interactive shell (the boot script, tools/web.sh) has SIGINT ignored, and an ignored signal stays
    ignored across fork and exec: milvus-lite would then ignore the graceful stop and only go at the kill
    timeout. The wrapper resets SIGINT and execs argv, so the pid is argv's own. (Not preexec_fn, which is
    unsafe in the threaded web server.)"""
    return [sys.executable, "-c", _RESET_SIGINT, *argv]


def _stop_child(proc: subprocess.Popen, timeout: float = 60) -> None:
    """Stop a milvus-lite server gracefully. SIGINT makes it close its database, which waits for the
    background threads that write index files; SIGTERM would kill it mid-write and can leave truncated
    index files that fail to load. Only after `timeout` seconds is it killed."""
    if proc.poll() is not None:
        return
    proc.send_signal(signal.SIGINT)
    try:
        proc.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()


def _require_data(s: Settings, slug: str) -> None:
    if not (lib_dir(slug) / "milvus" / "collections" / s.collection / "schema.json").exists():
        raise SystemExit(f"no per-library data for {slug}; run: python -m search split {slug}")


def serve(s: Settings, slug: str, wait: float = 60) -> int:
    """Run one library's Milvus Lite server until it has been idle for s.idle_minutes. Returns the exit code
    (0 after an idle or signalled stop, 1 if the server died or never became ready)."""
    d = lib_dir(slug)
    _require_data(s, slug)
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
                    milvus_cmd([exe, "server", "--data-dir", str(d / "milvus"), "--host", "127.0.0.1", "--port", str(port)]),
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
        # server.json goes only once the child has exited: until then it holds the data dir, and a start
        # arriving meanwhile must see this supervisor (not ready) and wait for it rather than launch another.
        if proc is not None and proc.poll() is None:
            _write_server(slug, pid=proc.pid, supervisor_pid=os.getpid(), port=port, ready=False, started=started)
            _stop_child(proc)
        (d / "server.json").unlink(missing_ok=True)


@contextmanager
def temporary_server(s: Settings, slug: str) -> Iterator[MilvusClient]:
    """Run a Milvus Lite server on lib_dir(slug)/milvus just for this block and yield a connected client.
    For tools that build or fill a library's collection (split, the per-library indexer) when no supervisor
    owns it; refuses while one does. The port is picked under ports.lock, which is held until the port
    answers. On exit the client is closed and the server stopped gracefully (it can take a while: the server
    writes its index files while closing)."""
    if read_server(slug):
        raise SystemExit(f"a server for {slug} is running; stop it first (python -m search down)")
    d = lib_dir(slug)
    (d / "milvus").mkdir(parents=True, exist_ok=True)
    exe = os.path.join(os.path.dirname(sys.executable), "milvus-lite")
    log_path = d / "milvus-lite.log"
    proc = None
    client = None
    try:
        with open(d.parent / "ports.lock", "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if read_server(slug):
                raise SystemExit(f"a server for {slug} is running; stop it first (python -m search down)")
            port = pick_port()
            with open(log_path, "ab") as log:
                proc = subprocess.Popen(
                    milvus_cmd([exe, "server", "--data-dir", str(d / "milvus"), "--host", "127.0.0.1", "--port", str(port)]),
                    stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
            deadline = time.time() + 60
            while not _port_open(port):
                if proc.poll() is not None or time.time() > deadline:
                    raise SystemExit(f"temporary server for {slug} did not start; see {log_path}")
                time.sleep(0.1)
            if proc.poll() is not None:
                raise SystemExit(f"temporary server for {slug} did not start; see {log_path}")
        client = MilvusClient(uri=f"http://127.0.0.1:{port}")
        yield client
    finally:
        if client is not None:
            client.close()
        if proc is not None:
            _stop_child(proc, timeout=120)


# ---- Managing servers: what the web server, the MCP servers and the CLI call. ----
# Every start goes through ensure_running, which holds libs/<slug>/start.lock from its "is one running?"
# check until the new server is ready, so concurrent callers (threads or processes) start one server.

CODE_ROOT = Path(__file__).resolve().parent.parent
FULL_CHUNKS = 58147                 # chunks in the full index; a server holding them all starts in ~6 s
_errors: dict[str, str] = {}        # slug -> why its last start_async failed (cleared at the next start)
_starting: set[str] = set()         # slugs with a start_async in flight in this process
_state_lock = threading.Lock()


def _log_tail(slug: str, lines: int = 20) -> str:
    try:
        text = (lib_dir(slug) / "supervisor.log").read_text(errors="replace")
    except OSError:
        return "(no supervisor log)"
    return "\n".join(text.splitlines()[-lines:])


def _fail(slug: str, why: str) -> NoReturn:
    raise SystemExit(f"library server for {slug} {why}; see {lib_dir(slug) / 'supervisor.log'}:\n{_log_tail(slug)}")


def _launch(s: Settings, slug: str) -> subprocess.Popen:
    env = {**os.environ, "LOCALDOCS_ROOT": str(config.DATA.parent), "LOCALDOCS_IDLE_MINUTES": str(s.idle_minutes)}
    with open(lib_dir(slug) / "supervisor.log", "ab") as log:
        return subprocess.Popen([sys.executable, "-m", "search", "lib-server", slug], cwd=CODE_ROOT, env=env,
                                stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)


def _wait_ready(slug: str, sup_pid: int, alive: Callable[[], bool], deadline: float) -> dict | None:
    """The server.json of sup_pid's server once it is ready and answering; None if the supervisor exits first.
    Raises SystemExit at the deadline."""
    while True:
        info = read_server(slug)
        if info and info.get("supervisor_pid") == sup_pid and info.get("ready") and _port_open(info["port"]):
            return info
        if not alive():
            return None
        if time.time() > deadline:
            _fail(slug, "did not become ready in time")
        time.sleep(0.1)


def _terminate(slug: str, sup_pid: int | None, child_pid: int | None, timeout: float = 90) -> None:
    """Stop a library's server and wait until it is gone. With a supervisor: SIGTERM it, and it stops its
    child gracefully. Without one: SIGINT the milvus-lite child itself (see _stop_child for why not
    SIGTERM). Waits until the supervisor and the child have both exited, which can take a while because
    the child flushes indexes: the default timeout is longer than the supervisor's own wait for its child.
    At the timeout, whatever is left is killed with SIGKILL. Waiting for the child matters: until it
    exits it holds the data dir."""
    pids = [p for p in (sup_pid, child_pid) if isinstance(p, int)]
    if isinstance(sup_pid, int) and _pid_alive(sup_pid):
        target, sig = sup_pid, signal.SIGTERM
    elif isinstance(child_pid, int) and _is_our_milvus(child_pid, slug):
        target, sig = child_pid, signal.SIGINT
    else:
        return
    try:
        os.kill(target, sig)
    except OSError:
        pass
    deadline = time.time() + timeout
    while any(_pid_alive(p) for p in pids) and time.time() < deadline:
        time.sleep(0.1)
    for p in pids:
        if _pid_alive(p) and (p == sup_pid or _is_our_milvus(p, slug)):
            try:
                os.kill(p, signal.SIGKILL)
            except OSError:
                pass


def choose_evict(running: list[tuple[str, float]], max_servers: int) -> list[str]:
    """Slugs to stop, least recently used first, so that one more server fits under max_servers."""
    excess = len(running) - max(max_servers - 1, 0)
    if excess <= 0:
        return []
    return [slug for slug, _ in sorted(running, key=lambda r: r[1])[:excess]]


def running_servers() -> list[tuple[str, float]]:
    """(slug, last_used) for every library with a live server."""
    libs = config.DATA / "libs"
    if not libs.is_dir():
        return []
    return [(d.name, last_used(d.name)) for d in sorted(libs.iterdir())
            if d.is_dir() and valid_slug(d.name) and read_server(d.name)]


def stop(slug: str, timeout: float = 90) -> bool:
    """Stop a library's server and wait until its supervisor and milvus-lite have exited. True if one was running."""
    info = read_server(slug)
    if not info:
        return False
    _terminate(slug, info.get("supervisor_pid"), info.get("pid"), timeout)
    read_server(slug)       # drops a server.json left behind by a supervisor that had to be killed
    return True


def stop_all() -> list[str]:
    return [slug for slug, _ in running_servers() if stop(slug)]


def ensure_running(s: Settings, slug: str, timeout: float = 120) -> int:
    """Start the library's server unless it is already up; returns its port. Raises SystemExit (with the
    supervisor log tail) if it cannot be started."""
    _require_data(s, slug)
    deadline = time.time() + timeout
    with open(lib_dir(slug) / "start.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        info = read_server(slug)
        if info and not info.get("ready"):
            # A supervisor started outside ensure_running (by hand); give it the chance to come up.
            sup = info.get("supervisor_pid")
            if isinstance(sup, int):
                info = _wait_ready(slug, sup, lambda: _pid_alive(sup), deadline) or read_server(slug)
        if info and info.get("ready") and _port_open(info["port"]):
            touch(slug)
            return info["port"]
        if info:                # running but not answering
            stop(slug)
        for other in choose_evict([r for r in running_servers() if r[0] != slug], s.max_servers):
            stop(other)
        proc = _launch(s, slug)
        try:
            info = _wait_ready(slug, proc.pid, lambda: proc.poll() is None, deadline)
            if info is None:
                _fail(slug, f"exited while starting (code {proc.returncode})")
        except BaseException:
            started = read_server(slug)
            _terminate(slug, proc.pid, started.get("pid") if started else None)
            proc.poll()
            raise
        threading.Thread(target=proc.wait, daemon=True).start()     # reap the supervisor whenever it exits
        touch(slug)
        with _state_lock:
            _errors.pop(slug, None)
        return info["port"]


def _start_lock_held(slug: str) -> bool:
    """Whether some thread or process is inside ensure_running for slug (probed without blocking or keeping it)."""
    try:
        fd = os.open(lib_dir(slug) / "start.lock", os.O_RDONLY)
    except OSError:
        return False
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        return True
    else:
        fcntl.flock(fd, fcntl.LOCK_UN)
        return False
    finally:
        os.close(fd)


def status(slug: str) -> dict:
    """{"state": "stopped"|"starting"|"ready"|"error", "chunks", "expected_seconds"[, "error"]}."""
    meta = read_meta(slug)
    chunks = meta.get("chunks")
    if "last_start_s" in meta:
        expected = float(meta["last_start_s"])
    else:
        expected = 0.5 + 6.0 * (chunks or 0) / FULL_CHUNKS
    base = {"chunks": chunks, "expected_seconds": expected}
    info = read_server(slug)
    if info and info.get("ready"):      # a running server outranks a failure left by an earlier start
        with _state_lock:
            _errors.pop(slug, None)
        return {"state": "ready", **base}
    with _state_lock:
        err = _errors.get(slug)
        in_flight = slug in _starting
    if err is not None:
        return {"state": "error", "error": err, **base}
    if info or in_flight or _start_lock_held(slug):
        state = "starting"
    else:
        state = "stopped"
    return {"state": state, **base}


def start_async(s: Settings, slug: str) -> None:
    """ensure_running on a daemon thread; a failure is reported by status() until the next start."""
    with _state_lock:
        _errors.pop(slug, None)
        _starting.add(slug)

    def run() -> None:
        try:
            ensure_running(s, slug)
        except BaseException as e:      # SystemExit included: it is how start failures are reported
            with _state_lock:
                _errors[slug] = str(e) or type(e).__name__
        finally:
            with _state_lock:
                _starting.discard(slug)

    threading.Thread(target=run, daemon=True, name=f"libserver-start-{slug}").start()
