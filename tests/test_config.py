import importlib
import json
from pathlib import Path

import pytest

from search import config


@pytest.fixture
def reload_config(monkeypatch):
    """Re-import search.config under the current environment; restore it afterwards."""
    def _reload():
        return importlib.reload(config)
    yield _reload
    monkeypatch.undo()
    importlib.reload(config)


def write_settings(tmp_path, **extra):
    raw = {"model": "embeddinggemma", "dimensions": None, "ollama_url": "http://127.0.0.1:11434",
           "milvus_port": 19541, "rrf_k": 10, **extra}
    path = tmp_path / "settings.json"
    path.write_text(json.dumps(raw))
    return path


def test_root_override(monkeypatch, reload_config):
    monkeypatch.setenv("LOCALDOCS_ROOT", "/x")
    c = reload_config()
    assert c.ROOT == Path("/x")
    assert c.LIBS == Path("/x/libraries")
    assert c.DATA == Path("/x/.search")
    assert c.SETTINGS.parent.name == "search"      # settings stay next to the code


def test_root_override_made_absolute(monkeypatch, reload_config, tmp_path):
    # Supervisors are launched with cwd=CODE_ROOT, so a relative root would point somewhere else there.
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("LOCALDOCS_ROOT", "rel/root")
    assert reload_config().ROOT == tmp_path.resolve() / "rel" / "root"
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("LOCALDOCS_ROOT", "~/docs")
    assert reload_config().ROOT == tmp_path.resolve() / "docs"


def test_root_default(monkeypatch, reload_config):
    monkeypatch.delenv("LOCALDOCS_ROOT", raising=False)
    c = reload_config()
    assert c.ROOT == Path(c.__file__).resolve().parent.parent


def test_layout_defaults(tmp_path):
    s = config.load(write_settings(tmp_path))
    assert (s.layout, s.idle_minutes, s.max_servers, s.index_overrides) == ("shared", 15, 3, {})


def test_layout_env_override(tmp_path, monkeypatch):
    monkeypatch.setenv("LOCALDOCS_LAYOUT", "per-library")
    monkeypatch.setenv("LOCALDOCS_IDLE_MINUTES", "0.02")
    s = config.load(write_settings(tmp_path))
    assert s.layout == "per-library"
    assert s.idle_minutes == 0.02


def test_bad_layout_rejected(tmp_path):
    with pytest.raises(SystemExit):
        config.load(write_settings(tmp_path, layout="both"))


def test_repo_settings_defaults():
    s = config.load()
    assert (s.layout, s.idle_minutes, s.max_servers, s.index_overrides) == ("per-library", 15, 3, {})
    assert config.LIB_PORTS == range(19600, 19700)
