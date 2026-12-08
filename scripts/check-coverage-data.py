#!/usr/bin/env python3
"""
Check the coverage data in data/coverage/ before anything is rendered from it.

Two grains live there and are checked separately:

  reference/  the published category grades (the grid behind
              analysis/incumbent-tool-coverage.md): fourteen tool categories
              against the 42 CoSAI components at the pinned commit and against
              the 13 surfaces, each cell S, P or B, plus the owner-by-surface
              starting table.
  example/    synthetic organisation rows in the template schemas (tools,
              systems, controls, telemetry sources, configuration review). An
              organisation keeps its own copy elsewhere and points --org at it.

Rules for the organisation files:

  - every foreign key resolves (tool_id, component, surfaces, systems,
    control_id), against the reference files and the organisation's own files;
  - every enum value is one the schema names;
  - no `verified` control and no configuration-review `yes` without evidence:
    evidence_type own_read or owner_attestation, an evidence_ref and a read_on
    date, because a vendor document never verifies a state;
  - gap_origin is set on a gap row and blank on every other row;
  - control_id is tool_id:component:slug and matches its own tool_id and
    component columns;
  - count columns hold whole numbers, so a count is never free text such as
    "about 30".

Usage:
    python scripts/check-coverage-data.py [--root DIR] [--org DIR]

Exit 0 when clean, 1 when anything fails.
"""

import argparse
import csv
import re
import sys
from datetime import date
from pathlib import Path

GRADES = {"S", "P", "B"}
OWNERSHIP = {"org", "vendor", "split", "org-if-self-host"}
ENUMS = {
    "tools.csv": {
        "access": {"self", "ask", "none"},
        "licence_state": {"owned", "trial", "not_owned", "unknown"},
        "enabled_state": {"enabled", "partial", "disabled", "unknown"},
    },
    "systems.csv": {
        "status": {"sanctioned", "pilot", "tolerated", "blocked", "unknown"},
        "status_tier": {"A", "B", "C", "D", ""},
        "public": {"yes", "no"},
    },
    "controls.csv": {
        "state": {"verified", "unverified", "config", "gap"},
        "gap_origin": {"suite", "market", ""},
        "mode": {"inline", "toolcall", "both", "neither"},
        "team": {"iam", "dlp", "soc", "logging", "ir", "network", "endpoint", "vuln", "appsec", "platform", "grc"},
        "phase": {"quick", "w1", "w2", "w3"},
        "evidence_type": {"own_read", "owner_attestation", "none"},
    },
    "telemetry-sources.csv": {
        "content_captured": {"yes", "no", "partial"},
        "access": {"self", "ask", "none"},
        "cost_class": {"low", "medium", "high", "unknown"},
    },
    "config-review.csv": {
        "enabled": {"yes", "no", "not_checked"},
        "scoped": {"yes", "no", "not_checked"},
        "exported": {"yes", "no", "not_checked"},
        "alerted": {"yes", "no", "not_checked"},
        "owned": {"yes", "no", "not_checked"},
        "evidence_type": {"own_read", "owner_attestation", "none"},
        "question_class": {"self-serve", "attestation", "structural"},
    },
}
INTEGER_COLUMNS = {"telemetry-sources.csv": ["retention_days"]}
DATE_COLUMNS = {"systems.csv": ["owner_on"], "controls.csv": ["read_on"], "config-review.csv": ["read_on"]}
CONFIG_STATES = ["enabled", "scoped", "exported", "alerted", "owned"]

errors: list[str] = []


def fail(where: str, msg: str) -> None:
    errors.append(f"{where}: {msg}")


def load(path: Path) -> list[dict]:
    if not path.exists():
        fail(str(path), "missing")
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split_list(value: str) -> list[str]:
    return [v.strip() for v in value.split(";") if v.strip()]


def is_date(value: str) -> bool:
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def has_evidence(row: dict) -> bool:
    return (row.get("evidence_type") in {"own_read", "owner_attestation"}
            and bool(row.get("evidence_ref", "").strip()) and is_date(row.get("read_on", "")))


def check_reference(ref: Path) -> tuple[set, set, set]:
    cats = {r["category_id"] for r in load(ref / "categories.csv")}
    surfs = {r["surface_id"] for r in load(ref / "surfaces.csv")}
    comp_rows = load(ref / "component-grades.csv")
    comps = {r["component_id"] for r in comp_rows}
    if len(cats) != 14:
        fail("reference/categories.csv", f"{len(cats)} categories, expected 14")
    if surfs != {f"S{i}" for i in range(1, 14)}:
        fail("reference/surfaces.csv", "surface IDs are not exactly S1 to S13")
    if len(comps) != 42:
        fail("reference/component-grades.csv", f"{len(comps)} components, expected 42 (CoSAI at the pinned commit)")
    for name, rows, key in (("component-grades.csv", comp_rows, "component_id"),
                            ("surface-grades.csv", load(ref / "surface-grades.csv"), "surface_id")):
        seen = set()
        for i, r in enumerate(rows, start=2):
            where = f"reference/{name}:{i}"
            if r["category_id"] not in cats:
                fail(where, f"unknown category_id {r['category_id']!r}")
            if key == "surface_id" and r[key] not in surfs:
                fail(where, f"unknown surface_id {r[key]!r}")
            for col in ("grade_2026_11_09", "grade_current"):
                if r[col] not in GRADES:
                    fail(where, f"{col} {r[col]!r} is not S, P or B")
            if r["grade_2026_11_09"] != r["grade_current"] and not r["regrade_note"].strip():
                fail(where, "a regraded cell carries no regrade_note")
            cell = (r["category_id"], r[key])
            if cell in seen:
                fail(where, f"duplicate cell {cell}")
            seen.add(cell)
        expected = len(cats) * (len(comps) if key == "component_id" else len(surfs))
        if len(seen) != expected:
            fail(f"reference/{name}", f"{len(seen)} cells, expected {expected}")
    for i, r in enumerate(load(ref / "owner-by-surface-group.csv"), start=2):
        for col, v in r.items():
            if col != "component_group" and v not in OWNERSHIP:
                fail(f"reference/owner-by-surface-group.csv:{i}", f"{col} {v!r} is not one of {sorted(OWNERSHIP)}")
    return cats, surfs, comps


def check_org(org: Path, cats: set, surfs: set, comps: set) -> None:
    data = {name: load(org / name) for name in ENUMS}
    tools = {r["tool_id"] for r in data["tools.csv"]}
    systems = {r["system_id"] for r in data["systems.csv"]}
    controls = {r["control_id"] for r in data["controls.csv"]}
    for name, rows in data.items():
        for i, r in enumerate(rows, start=2):
            where = f"{org.name}/{name}:{i}"
            for col, allowed in ENUMS[name].items():
                if r.get(col, "") not in allowed:
                    fail(where, f"{col} {r.get(col)!r} is not one of {sorted(a for a in allowed if a)}")
            for col in INTEGER_COLUMNS.get(name, []):
                if not re.fullmatch(r"\d+", r.get(col, "")):
                    fail(where, f"{col} {r.get(col)!r} is not a whole number")
            for col in DATE_COLUMNS.get(name, []):
                if r.get(col) and not is_date(r[col]):
                    fail(where, f"{col} {r[col]!r} is not an ISO date")
            if "surfaces" in r or "applies" in r:
                for s in split_list(r.get("surfaces", "") or r.get("applies", "")):
                    if s not in surfs:
                        fail(where, f"unknown surface {s!r}")
    for i, r in enumerate(data["tools.csv"], start=2):
        if r["category"] not in cats:
            fail(f"{org.name}/tools.csv:{i}", f"unknown category {r['category']!r}")
    for i, r in enumerate(data["controls.csv"], start=2):
        where = f"{org.name}/controls.csv:{i}"
        if r["tool_id"] not in tools:
            fail(where, f"tool_id {r['tool_id']!r} is not in tools.csv")
        if r["component"] not in comps:
            fail(where, f"component {r['component']!r} is not a CoSAI component")
        parts = r["control_id"].split(":")
        if len(parts) != 3 or parts[0] != r["tool_id"] or parts[1] != r["component"] or not parts[2]:
            fail(where, "control_id is not tool_id:component:slug for this row")
        for s in split_list(r["systems"]):
            if s not in systems:
                fail(where, f"system {s!r} is not in systems.csv")
        if (r["state"] == "gap") != bool(r["gap_origin"]):
            fail(where, "gap_origin must be set on a gap row and blank otherwise")
        if r["state"] == "verified" and not has_evidence(r):
            fail(where, "verified without own_read or owner_attestation evidence, evidence_ref and read_on")
    for i, r in enumerate(data["telemetry-sources.csv"], start=2):
        if r["tool_id"] and r["tool_id"] not in tools:
            fail(f"{org.name}/telemetry-sources.csv:{i}", f"tool_id {r['tool_id']!r} is not in tools.csv")
    for i, r in enumerate(data["config-review.csv"], start=2):
        where = f"{org.name}/config-review.csv:{i}"
        if r["control_id"] not in controls:
            fail(where, f"control_id {r['control_id']!r} is not in controls.csv")
        if any(r[s] == "yes" for s in CONFIG_STATES) and not has_evidence(r):
            fail(where, "a yes state without own_read or owner_attestation evidence, evidence_ref and read_on")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--org", help="organisation data folder (default: data/coverage/example)")
    args = ap.parse_args()
    base = Path(args.root) / "data" / "coverage"
    cats, surfs, comps = check_reference(base / "reference")
    org = Path(args.org) if args.org else base / "example"
    check_org(org, cats, surfs, comps)
    for e in errors:
        print(f"FAIL {e}")
    print(f"check-coverage-data: {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
