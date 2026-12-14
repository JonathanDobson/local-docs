import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def pytest_configure(config):
    config.addinivalue_line("markers", "milvus: test needs a real milvus-lite server")


@pytest.fixture(autouse=True)
def _hermetic_env(monkeypatch):
    """Keep a developer's shell settings out of the tests; a test that needs one sets it itself."""
    for k in ("LOCALDOCS_ROOT", "LOCALDOCS_LAYOUT", "LOCALDOCS_IDLE_MINUTES", "LOCALDOCS_CHECK_SECONDS",
              "LOCALDOCS_MODEL", "LOCALDOCS_DIMS"):
        monkeypatch.delenv(k, raising=False)


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture
def milvus_server(tmp_path):
    """A real `milvus-lite server` on a free port in a temp data dir -> (port, MilvusClient)."""
    from pymilvus import MilvusClient

    exe = str(Path(sys.executable).parent / "milvus-lite")  # the copy the code runs (store.py, libserver.py)
    if not Path(exe).exists():
        exe = shutil.which("milvus-lite") or exe
    port = _free_port()
    data = tmp_path / "milvus"
    data.mkdir()
    proc = subprocess.Popen([exe, "server", "--data-dir", str(data), "--host", "127.0.0.1", "--port", str(port)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    client = None
    try:
        deadline = time.time() + 30
        while time.time() < deadline:
            if proc.poll() is not None:
                raise RuntimeError("milvus-lite server exited early")
            try:
                with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                    break
            except OSError:
                time.sleep(0.2)
        else:
            raise RuntimeError("milvus-lite server did not start")
        client = MilvusClient(uri=f"http://127.0.0.1:{port}")
        yield port, client
    finally:
        if client is not None:
            client.close()
        proc.kill()
        proc.wait()
