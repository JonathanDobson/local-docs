"""Compare two `eval` result files: shared layout against per-library layout.

Pass mark: for hybrid mode, per-library may be at most one question worse than shared at each of
r@1, r@5 and r@10 (question counts = round(n x r@k)), and its MRR at most 0.01 lower. Improvements
always pass. Other modes are reported but never block.
"""
from __future__ import annotations

KS = ("r@1", "r@5", "r@10")
MRR_TOLERANCE = 0.01


def _count(summary: dict, k: str) -> int:
    return round(summary["n"] * summary[k])


def _moved(shared: dict, perlib: dict, mode: str) -> list[tuple[str, int | None, int | None]]:
    old = {r["id"]: r.get("rank") for r in shared.get("detail", {}).get(mode, [])}
    new = {r["id"]: r.get("rank") for r in perlib.get("detail", {}).get(mode, [])}
    return [(i, old[i], new[i]) for i in old if i in new and old[i] != new[i]]


def compare(shared: dict, perlib: dict) -> tuple[bool, str]:
    """(passed, report) for two eval JSON files (the dicts `eval` wrote)."""
    old_modes = shared["summary"]["modes"]
    new_modes = perlib["summary"]["modes"]
    ok = True
    lines: list[str] = []
    for mode in old_modes:
        if mode not in new_modes:
            continue
        a, b = old_modes[mode], new_modes[mode]
        lines.append(f"{mode}  (shared n={a['n']}, per-library n={b['n']})")
        fails: list[str] = []
        for k in KS:
            ca, cb = _count(a, k), _count(b, k)
            lines.append(f"  {k:5s} shared {a[k]:.3f} ({ca})   per-library {b[k]:.3f} ({cb})")
            if mode == "hybrid" and cb < ca - 1:
                fails.append(f"{k} fell from {ca} to {cb} questions (allowed: 1)")
        lines.append(f"  mrr   shared {a['mrr']:.3f}   per-library {b['mrr']:.3f}")
        if mode == "hybrid" and round(a["mrr"] - b["mrr"], 6) > MRR_TOLERANCE:
            fails.append(f"mrr fell by {a['mrr'] - b['mrr']:.3f} (allowed: {MRR_TOLERANCE})")
        moved = _moved(shared, perlib, mode)
        if moved:
            lines.append("  rank changed:")
            lines += [f"    {i}: {o} -> {n}" for i, o, n in moved]
        else:
            lines.append("  rank changed: none")
        for f in fails:
            lines.append(f"  FAIL {f}")
        ok = ok and not fails
    if "hybrid" not in old_modes or "hybrid" not in new_modes:
        ok = False
        lines.append("FAIL: hybrid mode missing from one of the files")
    lines.append("PASS" if ok else "FAIL")
    return ok, "\n".join(lines)
