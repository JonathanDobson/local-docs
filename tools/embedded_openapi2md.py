#!/usr/bin/env python3
"""Render the OpenAPI JSON embedded in API reference pages as Markdown tables.

Docs sites built with ReadMe (docs.paymongo.com, for one) publish no standalone
spec; instead each API reference page's Markdown (<page>.md) ends with a
'# OpenAPI definition' heading and the OpenAPI JSON for that one operation.

  python3 tools/embedded_openapi2md.py libraries/paymongo/2026-12-08/content

For each page containing '# OpenAPI definition' followed by a ```json block, insert
an 'Endpoint' section (method, path, auth, parameters, flattened request-body fields
with dot paths, responses with their top-level fields) before the JSON block. The JSON
is kept unchanged. Idempotent: pages that already have the marker are skipped.
"""
import json
import re
import sys
from pathlib import Path

MARK = "<!-- rendered-from-embedded-openapi -->"
METHODS = ["get", "post", "put", "patch", "delete"]


def cell(t):
    return re.sub(r"\s+", " ", str(t or "")).replace("|", "\\|").strip()


def deref(spec, s, depth=0):
    while isinstance(s, dict) and "$ref" in s and depth < 20:
        node = spec
        for part in s["$ref"].lstrip("#/").split("/"):
            node = node.get(part, {})
        s, depth = node, depth + 1
    return s or {}


def typ(s):
    t = s.get("type", "")
    if isinstance(t, list):
        t = "/".join(map(str, t))
    if t == "array":
        it = s.get("items") or {}
        t = f"array of {it.get('type', 'object') if isinstance(it.get('type', ''), str) else it.get('type')}"
    if s.get("format"):
        t += f" ({s['format']})"
    if s.get("enum"):
        t += " enum: " + ", ".join(map(str, s["enum"][:20]))
    if "default" in s:
        t += f" default: {s['default']}"
    return t or ("object" if s.get("properties") else "")


def walk(spec, s, prefix, req, rows, depth=0):
    s = deref(spec, s)
    for key in ("allOf", "oneOf", "anyOf"):
        for sub in s.get(key, []) or []:
            walk(spec, sub, prefix, req, rows, depth)
    props = s.get("properties") or {}
    required = set(s.get("required") or [])
    for name, fs in props.items():
        fs = deref(spec, fs)
        path = f"{prefix}.{name}" if prefix else name
        rows.append(f"| `{path}` | {cell(typ(fs))} | {'yes' if name in required else ''} | {cell(fs.get('description'))} |")
        if depth < 8:
            if fs.get("properties") or any(k in fs for k in ("allOf", "oneOf", "anyOf")):
                walk(spec, fs, path, req, rows, depth + 1)
            elif fs.get("type") == "array" and isinstance(fs.get("items"), dict):
                it = deref(spec, fs["items"])
                if it.get("properties"):
                    walk(spec, it, path + "[]", req, rows, depth + 1)


def render(spec):
    out = []
    sec = spec.get("security") or []
    schemes = spec.get("components", {}).get("securitySchemes", {})
    base = (spec.get("servers") or [{}])[0].get("url", "")
    for path, item in (spec.get("paths") or {}).items():
        for m in METHODS:
            op = item.get(m)
            if not op:
                continue
            out += [f"## Endpoint: {m.upper()} {base}{path}", ""]
            if op.get("operationId"):
                out.append(f"operationId: `{op['operationId']}`")
            auth = [f"{n} ({schemes.get(n, {}).get('scheme') or schemes.get(n, {}).get('type', '')})"
                    for s in (op.get("security") or sec) for n in s]
            if auth:
                out.append(f"Auth: {', '.join(auth)}")
            params = (item.get("parameters") or []) + (op.get("parameters") or [])
            if params:
                out += ["", "| Parameter | In | Type | Required | Description |", "|---|---|---|---|---|"]
                for p in params:
                    p = deref(spec, p)
                    out.append(f"| `{p.get('name')}` | {p.get('in')} | {cell(typ(deref(spec, p.get('schema') or {})))} | "
                               f"{'yes' if p.get('required') else ''} | {cell(p.get('description'))} |")
            for ctype, media in ((op.get("requestBody") or {}).get("content") or {}).items():
                rows = []
                walk(spec, media.get("schema") or {}, "", set(), rows)
                out += ["", f"### Request body ({ctype})", ""]
                if rows:
                    out += ["| Field | Type | Required | Description |", "|---|---|---|---|", *rows]
            resp = op.get("responses") or {}
            if resp:
                out += ["", "### Responses", "", "| Code | Description |", "|---|---|"]
                for code, r in resp.items():
                    r = deref(spec, r)
                    out.append(f"| {code} | {cell(r.get('description'))} |")
            out.append("")
    return "\n".join(out)


def main():
    changed = 0
    for f in sorted(Path(sys.argv[1]).rglob("*.md")):
        text = f.read_text(encoding="utf-8")
        if MARK in text or "# OpenAPI definition" not in text:
            continue
        m = re.search(r"# OpenAPI definition\s*\n+```json\n(.*?)\n```", text, re.S)
        if not m:
            print("no json block:", f, file=sys.stderr)
            continue
        try:
            spec = json.loads(m.group(1))
        except json.JSONDecodeError as e:
            print("bad json:", f, e, file=sys.stderr)
            continue
        md = render(spec)
        if not md.strip():
            continue
        new = text[:m.start()] + MARK + "\n" + md + "\n" + text[m.start():]
        f.write_text(new, encoding="utf-8")
        changed += 1
    print(f"rendered {changed} pages")


if __name__ == "__main__":
    main()
