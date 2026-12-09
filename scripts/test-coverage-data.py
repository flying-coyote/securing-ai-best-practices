#!/usr/bin/env python3
"""
Test that check-coverage-data.py and render-coverage.py pass on the tree and
fail on a copy with one defect planted, the same pattern test-checks.py uses:
a check that reports clean when its instrument is broken manufactures the
evidence that nothing is wrong. Nothing in the working tree is modified.

Usage: python scripts/test-coverage-data.py
"""

import csv
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
results: list[tuple[bool, str]] = []


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], capture_output=True, text=True)


def fresh(tmp: Path) -> Path:
    root = tmp / "repo"
    if root.exists():
        shutil.rmtree(root)
    shutil.copytree(ROOT / "data", root / "data")
    (root / "analysis").mkdir(parents=True)
    shutil.copy(ROOT / "analysis" / "incumbent-tool-coverage.md", root / "analysis")
    return root


def edit_csv(path: Path, fn) -> None:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    fields = list(rows[0].keys())
    fn(rows)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def expect(name: str, proc: subprocess.CompletedProcess, ok: bool, needle: str = "") -> None:
    passed = (proc.returncode == 0) == ok and needle in proc.stdout
    results.append((passed, name))
    if not passed:
        print(f"--- {name}\n{proc.stdout}{proc.stderr}")


def set_where(col, match, new, value):
    def fn(rows):
        for r in rows:
            if match(r):
                r[col] = value if new is None else new(r)
                return
    return fn


PLANTS = [
    ("unknown tool_id in controls", "example/controls.csv", set_where("tool_id", lambda r: True, None, "tool-zz"),
     "is not in tools.csv"),
    ("verified without evidence", "example/controls.csv",
     set_where("evidence_ref", lambda r: r["state"] == "verified", None, ""), "verified without"),
    ("vendor doc as evidence type", "example/controls.csv",
     set_where("evidence_type", lambda r: r["state"] == "verified", None, "vendor_doc"), "evidence_type"),
    ("gap_origin on a non-gap row", "example/controls.csv",
     set_where("gap_origin", lambda r: r["state"] != "gap", None, "suite"), "gap_origin must be set"),
    ("control_id out of step with its columns", "example/controls.csv",
     set_where("control_id", lambda r: True, None, "tool-a:componentTheModel:x"), "control_id is not"),
    ("unknown surface", "example/systems.csv", set_where("surfaces", lambda r: True, None, "S14"), "unknown surface"),
    ("free-text count", "example/telemetry-sources.csv",
     set_where("retention_days", lambda r: True, None, "about 30"), "not a whole number"),
    ("config yes without evidence", "example/config-review.csv",
     set_where("evidence_type", lambda r: "yes" in r.values(), None, "none"), "a yes state without"),
    ("bad reference grade", "reference/component-grades.csv",
     set_where("grade_current", lambda r: True, None, "Q"), "is not S, P or B"),
    ("regrade with no note", "reference/surface-grades.csv",
     set_where("grade_current", lambda r: r["grade_current"] == "S", None, "P"), "no regrade_note"),
    ("missing component cell", "reference/component-grades.csv", lambda rows: rows.pop(), "cells, expected 588"),
    ("bad ownership value", "reference/owner-by-surface-group.csv",
     set_where("unsanctioned", lambda r: True, None, "nobody"), "is not one of"),
]


def main() -> int:
    check = str(ROOT / "scripts" / "check-coverage-data.py")
    render = str(ROOT / "scripts" / "render-coverage.py")
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        root = fresh(tmp)
        expect("check: clean tree passes", run(check, "--root", str(root)), True, "0 problem(s)")
        doc = str(root / "analysis" / "incumbent-tool-coverage.md")
        expect("render: current grades reproduce the published tables",
               run(render, "--root", str(root), "reference", "--grades", "current", "--check", doc), True,
               "0 row(s) differ")
        expect("render: the default is the current grades",
               run(render, "--root", str(root), "reference", "--check", doc), True, "0 row(s) differ")
        expect("render: the 2026-11-09 history column differs from the published tables",
               run(render, "--root", str(root), "reference", "--grades", "2026_11_09", "--check", doc), False, "DIFF")
        for name, rel, fn, needle in PLANTS:
            root = fresh(tmp)
            edit_csv(root / "data" / "coverage" / rel, fn)
            expect(f"check: {name} fails", run(check, "--root", str(root)), False, needle)
        root = fresh(tmp)
        edit_csv(root / "data" / "coverage" / "reference" / "component-grades.csv",
                 set_where("grade_current", lambda r: r["grade_current"] == "B", None, "P"))
        expect("render: a changed published cell fails the document check",
               run(render, "--root", str(root), "reference", "--grades", "current", "--check",
                   str(root / "analysis" / "incumbent-tool-coverage.md")), False, "DIFF")
        # Gap rows are not held, so piling them onto a team must not move its light.
        root = fresh(tmp)
        ex = root / "data" / "coverage" / "example"

        def more_gaps(rows):
            gap = next(r for r in rows if r["state"] == "gap")
            for i in range(3):
                rows.append({**gap, "control_id": f"{gap['control_id']}-{i}"})
        edit_csv(ex / "controls.csv", more_gaps)
        expect("render: gap rows leave the stoplight unchanged",
               run(render, "--root", str(root), "org"), True, "| network | 1 | 1 | 4 | green |")
    for ok, name in results:
        print(("PASS " if ok else "FAIL ") + name)
    failed = sum(not ok for ok, _ in results)
    print(f"test-coverage-data: {len(results) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
