#!/usr/bin/env python3
"""
Render coverage tables from data/coverage/ so the published grid is rebuildable.

  reference  the two count tables in analysis/incumbent-tool-coverage.md
             ("Where component coverage sits", "Where surface coverage sits"),
             from reference/component-grades.csv and reference/surface-grades.csv.
             --grades current (the default) reproduces the published tables,
             which carry the 2026-11-16 and 2026-12-08 regrades;
             --grades 2026_11_09 rebuilds the first grading, kept as history.
             --check DOC compares each rendered row with the row of the same
             label in DOC and fails on any difference.
  org        three views of an organisation's own rows (default
             data/coverage/example, the synthetic set): the best control state
             per surface and tool, the team stoplight, and the configuration
             review. A cell with no row renders as "not read", never as absent.

The team stoplight counts only the controls a team holds (verified,
unverified and config; a gap row is something it does not hold) and compares
the verified count with the held count: green at two thirds or above, amber at
one fifth or above, red below. Phase weight (quick 3, w1 3, w2 2, w3 1) orders
each team's open rows, then the number of surfaces the control reaches; it
does not weight the score. The stoplight prints the counts and the colour and
never a percentage, because a percentage of rows held reads as a percentage of
risk covered, which it is not.

Usage:
    python scripts/render-coverage.py reference [--grades current|2026_11_09] [--check DOC]
    python scripts/render-coverage.py org [--org DIR]
"""

import argparse
import csv
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHASE_WEIGHT = {"quick": 3, "w1": 3, "w2": 2, "w3": 1}
STATE_RANK = ["verified", "config", "unverified", "gap"]


def load(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def reference_rows(base: Path, grades: str) -> list[str]:
    col = f"grade_{grades}"
    cats = load(base / "categories.csv")
    surfs = load(base / "surfaces.csv")
    comp = defaultdict(lambda: {"S": 0, "P": 0, "B": 0})
    for r in load(base / "component-grades.csv"):
        comp[r["category_id"]][r[col]] += 1
    surf = defaultdict(lambda: {"S": 0, "P": 0, "B": 0})
    for r in load(base / "surface-grades.csv"):
        surf[r["surface_id"]][r[col]] += 1
    out = ["| Category | Sees (of 42) | Partial | Blind |", "| --- | --- | --- | --- |"]
    for c in cats:
        n = comp[c["category_id"]]
        out.append(f"| {c['name']} | {n['S']} | {n['P']} | {n['B']} |")
    out += ["", "| Surface | Categories that see it (of 14) | Blind (of 14) | Best partial or full view |",
            "| --- | --- | --- | --- |"]
    for s in surfs:
        n = surf[s["surface_id"]]
        out.append(f"| {s['surface_id']} {s['name']} | {n['S']} | {n['B']} | {s['best_view_2026_11_09']} |")
    return out


def check_against(rendered: list[str], doc: Path) -> int:
    label = lambda line: line.split("|")[1].strip()
    doc_rows = {label(l): l.strip() for l in doc.read_text(encoding="utf-8").splitlines()
                if l.startswith("| ") and not l.startswith("| ---")}
    bad = 0
    for line in rendered:
        if not line.startswith("| ") or line.startswith("| ---"):
            continue
        got = doc_rows.get(label(line))
        if got != line:
            bad += 1
            print(f"DIFF rendered: {line}\n     document: {got}")
    print(f"render-coverage: {bad} row(s) differ from {doc.name}")
    return 1 if bad else 0


def org_views(org: Path, ref: Path) -> list[str]:
    tools = {t["tool_id"]: t for t in load(org / "tools.csv")}
    controls = load(org / "controls.csv")
    surfaces = [s["surface_id"] for s in load(ref / "surfaces.csv")]
    best: dict[tuple[str, str], str] = {}
    for c in controls:
        for s in [x for x in c["applies"].split(";") if x]:
            key = (c["tool_id"], s)
            if key not in best or STATE_RANK.index(c["state"]) < STATE_RANK.index(best[key]):
                best[key] = c["state"]
    used = [s for s in surfaces if any(k[1] == s for k in best)]
    out = ["Best control state per tool and surface (blank columns dropped; a missing cell is not read):", "",
           "| Tool | " + " | ".join(used) + " |", "| --- |" + " --- |" * len(used)]
    for tid in tools:
        out.append(f"| {tools[tid]['short']} | " + " | ".join(best.get((tid, s), "not read") for s in used) + " |")
    held, verified, gaps = defaultdict(int), defaultdict(int), defaultdict(int)
    for c in controls:
        if c["state"] == "gap":
            gaps[c["team"]] += 1
            continue
        held[c["team"]] += 1
        verified[c["team"]] += c["state"] == "verified"
    out += ["", "Team stoplight (verified against held; gap rows are not held):", "",
            "| Team | Held | Verified | Gaps (not scored) | Light |", "| --- | --- | --- | --- | --- |"]
    for team in sorted(set(held) | set(gaps)):
        if not held[team]:
            light = "no controls held"
        else:
            ratio = Fraction(verified[team], held[team])
            light = "green" if ratio >= Fraction(2, 3) else "amber" if ratio >= Fraction(1, 5) else "red"
        out.append(f"| {team} | {held[team]} | {verified[team]} | {gaps[team]} | {light} |")
    open_rows = sorted((c for c in controls if c["state"] != "verified"),
                       key=lambda c: (c["team"], -PHASE_WEIGHT[c["phase"]], -len([x for x in c["applies"].split(";") if x])))
    out += ["", "Open rows per team, by phase weight then surfaces reached:", "",
            "| Team | Control | State | Phase | Next |", "| --- | --- | --- | --- | --- |"]
    for c in open_rows:
        out.append(f"| {c['team']} | {c['control_id']} | {c['state']} | {c['phase']} | {c['next']} |")
    states = ["enabled", "scoped", "exported", "alerted", "owned"]
    out += ["", "Configuration review:", "", "| Control | Setting | " + " | ".join(states) + " | Question class |",
            "| --- | --- |" + " --- |" * (len(states) + 1)]
    for r in load(org / "config-review.csv"):
        cells = [r[s].replace("not_checked", "not checked") for s in states]
        out.append(f"| {r['control_id']} | {r['setting']} | " + " | ".join(cells) + f" | {r['question_class']} |")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="mode", required=True)
    r = sub.add_parser("reference")
    r.add_argument("--grades", choices=["current", "2026_11_09"], default="current")
    r.add_argument("--check", metavar="DOC")
    o = sub.add_parser("org")
    o.add_argument("--org")
    ap.add_argument("--root", default=str(ROOT))
    args = ap.parse_args()
    base = Path(args.root) / "data" / "coverage"
    if args.mode == "reference":
        rows = reference_rows(base / "reference", args.grades)
        if args.check:
            return check_against(rows, Path(args.check))
        print("\n".join(rows))
        return 0
    print("\n".join(org_views(Path(args.org) if args.org else base / "example", base / "reference")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
