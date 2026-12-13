"""milvus-lite must stop on SIGINT even when started from a process that ignores SIGINT.

A program started in the background by a non-interactive shell (the boot script, tools/web.sh) has
SIGINT ignored, and an ignored signal stays ignored across fork and exec. A milvus-lite started from
there would ignore the graceful stop and only go after the kill timeout."""
import dataclasses
import signal
import subprocess
import time
from pathlib import Path

import pytest

from search import config, libserver, store


HAS_PROC = Path("/proc").is_dir()
# Reading another process's ignored signals needs Linux's /proc; macOS ps can't show them.
needs_proc = pytest.mark.skipif(not HAS_PROC, reason="needs /proc to read a process's ignored signals")


def _sigint_ignored(pid: int) -> bool:
    with open(f"/proc/{pid}/status") as f:
        for line in f:
            if line.startswith("SigIgn:"):
                return bool(int(line.split()[1], 16) >> (signal.SIGINT - 1) & 1)
    raise AssertionError("no SigIgn line")


@pytest.fixture
def sigint_ignored():
    old = signal.signal(signal.SIGINT, signal.SIG_IGN)
    try:
        yield
    finally:
        signal.signal(signal.SIGINT, old)


@needs_proc
def test_milvus_cmd_resets_ignored_sigint(sigint_ignored):
    proc = subprocess.Popen(libserver.milvus_cmd(["/bin/sleep", "5"]))
    try:
        deadline = time.time() + 10
        # wait for the exec: until then the pid is the wrapper (python), whose argv also holds "/bin/sleep"
        while not open(f"/proc/{proc.pid}/cmdline", "rb").read().startswith(b"/bin/sleep"):
            assert time.time() < deadline
            time.sleep(0.02)
        assert not _sigint_ignored(proc.pid)
    finally:
        proc.kill()
        proc.wait()


@needs_proc
def test_plain_popen_keeps_ignored_sigint(sigint_ignored):
    """The condition the fix is for: without the wrapper the child inherits the ignored SIGINT."""
    proc = subprocess.Popen(["/bin/sleep", "5"])
    try:
        assert _sigint_ignored(proc.pid)
    finally:
        proc.kill()
        proc.wait()


@pytest.mark.milvus
def test_shared_server_stops_on_sigint_when_started_ignoring_it(tmp_path, monkeypatch, sigint_ignored):
    import tests.conftest as cf
    monkeypatch.setattr(config, "DATA", tmp_path / ".search")
    monkeypatch.setattr(store, "DATA", tmp_path / ".search")
    s = dataclasses.replace(config.load(), milvus_port=cf._free_port())
    store.ensure_server(s)
    pid = int((tmp_path / ".search" / "milvus-lite.pid").read_text())
    try:
        if HAS_PROC:
            assert not _sigint_ignored(pid)
        sent = []
        real_kill = store.os.kill
        monkeypatch.setattr(store.os, "kill", lambda p, sig: (sent.append(sig), real_kill(p, sig))[1])
        t = time.time()
        assert store.stop_server() is True
        assert time.time() - t < 30
        assert signal.SIGKILL not in sent
    finally:
        if libserver._pid_alive(pid):
            import os
            os.kill(pid, signal.SIGKILL)


@pytest.mark.milvus
def test_temporary_server_stops_on_sigint_when_started_ignoring_it(tmp_path, monkeypatch, sigint_ignored):
    monkeypatch.setattr(config, "DATA", tmp_path / ".search")
    s = config.load()
    killed = []
    real_kill = subprocess.Popen.kill
    monkeypatch.setattr(subprocess.Popen, "kill", lambda self: (killed.append(self.pid), real_kill(self))[1])
    with libserver.temporary_server(s, "a") as c:
        store.create_collection(c, s.collection, dim=8, partition_key=False)
    assert killed == []          # stopped by SIGINT, not killed after the timeout
