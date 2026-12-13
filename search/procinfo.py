"""What a process is running, on Linux (/proc) and macOS (ps).

Used to make sure a pid still belongs to the milvus-lite server we started before signalling it, and to
tell a zombie (exited, not yet reaped) from a running process.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

_LINUX = sys.platform.startswith("linux")


def _ps(pid: int, field: str) -> str | None:
    try:
        out = subprocess.run(["ps", "-ww", "-o", f"{field}=", "-p", str(pid)],
                             capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout.strip() if out.returncode == 0 and out.stdout.strip() else None


def argv(pid: int) -> list[bytes] | None:
    """The process's command line as a list of arguments, or None if it can't be read.

    On macOS, ps joins the arguments with spaces, so an argument that itself contains a space comes back
    split; callers that look for an exact argument then find no match and leave the process alone."""
    if _LINUX:
        try:
            return Path(f"/proc/{pid}/cmdline").read_bytes().rstrip(b"\0").split(b"\0")
        except OSError:
            return None
    args = _ps(pid, "args")
    return args.encode().split() if args else None


def is_zombie(pid: int) -> bool:
    """Whether the process has exited but not been reaped. False if it can't be told."""
    if _LINUX:
        try:
            stat = Path(f"/proc/{pid}/stat").read_text()
            return stat[stat.rindex(")") + 2] == "Z"
        except (OSError, ValueError, IndexError):
            return False
    state = _ps(pid, "stat")
    return bool(state) and state.startswith("Z")
