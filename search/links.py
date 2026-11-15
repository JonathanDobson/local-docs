"""Resolve links written inside a docs file to files stored in the same docs set.

Docs are written for the website that publishes them, so their links follow the
site's URL scheme, not our folder layout: no file extension (`../install`),
`.html` where the file is `.html.markdown`, a folder meaning its `index.md`,
site-absolute paths (`/reference/react/useState`) or paths meant to be read
from the docs root. `resolve()` tries those readings in turn and finally falls
back to a unique file of the same name in the set. It returns None when the
target was never downloaded; callers then show the link as dead.
"""
from __future__ import annotations

import posixpath
import re
import threading
from pathlib import Path
from urllib.parse import unquote

from search import config

DOC_EXTS = (".md", ".mdx", ".markdown", ".html.markdown", ".html.md", ".rst", ".txt", ".adoc")
INDEX_NAMES = ("index.md", "index.mdx", "README.md", "readme.md", "_index.md", "index.markdown")
_SET_PATH_PARTS = 3  # libraries/<slug>/<version>

MAX_PREFIX_DROP = 3  # site-absolute links may carry up to this many site-only leading segments (/en-US/docs/...)
_PERMALINK = re.compile(r"^(?:permalink|slug):\s*['\"]?([^'\"\s]+)", re.M)

_lock = threading.Lock()
_sets: dict[str, tuple] = {}


def _norm(seg: str) -> str:
    """Compare path segments loosely: case, spaces/underscores, numeric ordering prefixes (`01-app`)."""
    return re.sub(r"^\d+[-_.]", "", seg.lower()).replace(" ", "-").replace("_", "-")


def _segs(path: str) -> list[str]:
    """Normalized segments of a link or file path, with the last one reduced to its stem."""
    parts = [s for s in path.split("#", 1)[0].strip("/").split("/") if s not in ("", ".", "..")]
    if not parts:
        return []
    if len(parts) > 1 and _stem(parts[-1]) in ("index", "readme", "_index"):
        parts.pop()  # index page: "guide/index.md" is known as "guide"
    parts[-1] = _stem(parts[-1])
    return [_norm(p) for p in parts]


def _seg_match(want: str, have: str) -> bool:
    return want == have or have.startswith(want + "-") or have.endswith("-" + want)


def _set_root(path: str) -> str | None:
    """`libraries/<slug>/<version>` for a path inside an existing docs set, else None."""
    parts = path.split("/")
    if len(parts) <= _SET_PATH_PARTS or parts[0] != "libraries" or any(p in ("", ".", "..") for p in parts):
        return None
    root = "/".join(parts[:_SET_PATH_PARTS])
    if not (config.ROOT / root / "manifest.json").is_file():
        return None
    return root


def _stem(rel: str) -> str:
    """Name a link or file is known by: last segment minus doc extensions; folder name for index pages."""
    segs = rel.rstrip("/").split("/")
    last = segs[-1]
    for ext in (".html.markdown", ".html.md", ".html", ".htm") + DOC_EXTS:
        if last.lower().endswith(ext):
            last = last[: -len(ext)]
            break
    if last.lower() in ("index", "readme", "_index") and len(segs) > 1:
        last = segs[-2]
    return last.lower()


def _files(root: str) -> tuple[set[str], set[str], dict[str, list[str]], dict[str, str]]:
    """A docs set's files and folders (paths relative to ROOT), a name -> paths map and a permalink -> path map.

    Cached per set until its TOC.md changes (finalize.py rewrites it on every ingest)."""
    base = config.ROOT / root
    toc = base / "TOC.md"
    stamp = toc.stat().st_mtime if toc.exists() else 0.0
    with _lock:
        hit = _sets.get(root)
        if hit and hit[0] == stamp:
            return hit[1:]
    files: set[str] = set()
    dirs: set[str] = set()
    by_name: dict[str, list[str]] = {}
    perma: dict[str, str] = {}
    for p in base.rglob("*"):
        if p.is_file():
            rel = p.relative_to(config.ROOT).as_posix()
            files.add(rel)
            dirs.update(rel.rsplit("/", i)[0] for i in range(1, rel.count("/") - _SET_PATH_PARTS + 2))
            if p.name.lower().endswith(DOC_EXTS):
                by_name.setdefault(_norm(_stem(rel)), []).append(rel)
                with p.open(encoding="utf-8", errors="replace") as fh:
                    head = fh.read(2048)
                if head.startswith("---"):
                    m = _PERMALINK.search(head.split("\n---", 1)[0])
                    if m:
                        perma.setdefault("/".join(_segs(m.group(1))), rel)
    with _lock:
        _sets[root] = (stamp, files, dirs, by_name, perma)
    return files, dirs, by_name, perma


def _try(base: str, files: set[str]) -> str | None:
    base = base.rstrip("/")
    cands = [base]
    low = base.lower()
    if low.endswith((".html", ".htm")):
        bare = base.rsplit(".", 1)[0]
        cands += [base + ".markdown", base + ".md", bare]
        base = bare
    cands += [base + ext for ext in DOC_EXTS]
    cands += [f"{base}/{n}" for n in INDEX_NAMES]
    for c in cands:
        if c in files:
            return c
    return None


def _common_suffix(want: list[str], have: list[str]) -> int:
    n = 0
    while n < min(len(want), len(have)) and _seg_match(want[-1 - n], have[-1 - n]):
        n += 1
    return n


def resolve(from_path: str, href: str) -> str | None:
    """Path (relative to ROOT) of the file `href` points at, or None if it isn't stored locally."""
    root = _set_root(from_path)
    target = unquote(href.split("#", 1)[0].split("?", 1)[0]).strip()
    if (not root or not target or target.startswith("//") or ":" in target.split("/", 1)[0]
            or re.search(r"[{}$<>\\]", target)):
        return None
    files, dirs, by_name, perma = _files(root)
    content = root + "/content"
    tops = sorted(d.rsplit("/", 1)[1] for d in dirs if d.rsplit("/", 1)[0] == content)
    want = _segs(target)
    bases: list[str] = []
    if target.startswith("/"):
        segs = target.strip("/").split("/")
        for k in range(min(MAX_PREFIX_DROP, len(segs) - 1) + 1):
            t = "/".join(segs[k:])
            bases += [f"{content}/{t}", f"{root}/{t}"] + [f"{content}/{d}/{t}" for d in tops]
    else:
        rel = posixpath.normpath(posixpath.join(posixpath.dirname(from_path), target))
        if rel.startswith(root + "/"):
            bases.append(rel)
        # Links written relative to the docs root rather than to this page.
        t = posixpath.normpath(target)
        while t.startswith("../"):
            t = t[3:]
        if t and t != "..":
            bases += [f"{content}/{t}"] + [f"{content}/{d}/{t}" for d in tops]
    for b in bases:
        if not b.startswith(root + "/"):
            continue
        found = _try(b, files)
        if found:
            return found
    # A folder with no index page: there is nothing to show, and guessing by name picks the wrong page.
    if any(posixpath.normpath(b) in dirs for b in bases if b.startswith(root + "/")):
        return None
    # Pages that declare their URL in front matter (permalink:/slug:).
    if target.startswith("/") and want:
        for k in range(min(MAX_PREFIX_DROP, len(want) - 1) + 1):
            hit = perma.get("/".join(want[k:]))
            if hit:
                return hit
    # Last resort: a file with the same name somewhere in the set, if it is unambiguous.
    if not want:
        return None
    cands = by_name.get(want[-1], [])
    if len(cands) == 1:
        return cands[0]
    if cands:
        # Prefer the candidate whose path ends most like the link; break ties by how much of
        # the linking page's folder it shares (a guide linking to a guide, not an SDK page).
        here = from_path.split("/")[:-1]

        def shared(c: str) -> int:
            n = 0
            for a, b in zip(here, c.split("/")[:-1]):
                if a != b:
                    break
                n += 1
            return n

        scored = sorted(((_common_suffix(want, _segs(c.split("/", _SET_PATH_PARTS + 1)[-1])), shared(c), c)
                         for c in cands), reverse=True)
        best, second = scored[0], scored[1]
        if best[0] > 1 and best[0] > second[0]:
            return best[2]
        if best[0] == second[0] and best[1] > second[1] and best[1] > _SET_PATH_PARTS + 1:
            return best[2]
    return None


def resolve_many(from_path: str, hrefs: list[str]) -> dict[str, str | None]:
    return {h: resolve(from_path, h) for h in dict.fromkeys(hrefs)}
