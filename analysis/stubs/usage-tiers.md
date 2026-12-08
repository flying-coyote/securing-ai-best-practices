---
evidence-tier: D
convergence: single-source
applies-to-signals: [usage-tiers-absent]
surfaces: []
pins: []
summary-section: "Summary for the review"
last-verified: 2026-12-08
maintenance: frozen
status: EMERGING
---

# Usage tiers: who uses AI, who extends it and who runs code with it (declared gap)

Evidence tier: D, outside feedback dated 2026-12-08 turned into a method; the cutoffs are an author's starting values and nothing here is measured.

## Summary for the review

Frozen reference: not revalidated since 2026-12-08. This document is outside the maintained core (`analysis/revalidation-and-pins.md`, "Maintained and frozen documents"), so the weekly review does not re-check it; read its cutoffs as of that date.

This document is a stub: risk concentrates in the people who extend AI for others and who run code with it, and treating users as one population hides them, but this repo holds no usage data and no tested cutoff. The method below uses telemetry an organization usually already has, and the cutoffs are starting values to tune locally and publish.

- Tier each enabled account that had any AI signal in the last 30 days as Consumer (any use), Extender (builds for others or extends their own AI without code: a shared agent, a published artifact, an installed or created plugin or skill, an added MCP server), Coder (runs code with AI, under 1,000 lines accepted and under 6 distinct tools in the window) or Heavy (1,000 or more lines, or 6 or more tools). Effort M. Tier D.
- Dedupe people on identity before tiering, since one person appears on several platforms, and decide and publish whether coding agents running in a vendor's cloud sandbox count. Effort S. Tier D.
- Suppress any cell under 5 and publish department tables only for departments of 50 or more people. Effort S. Tier D.

## Why this matters

The lines-of-code counters differ by vendor and undercount some tools, and desktop clients without telemetry need endpoint process counts instead, so a tier built from one source understates the people it cannot see. Who may see department-level usage is a decision to take before publishing, not after.

## What the method is

The population is enabled accounts with any AI signal in the last 30 days. The data are AI platform admin exports and audit APIs, coding-agent usage reports, endpoint process events for known coding-agent binaries and the agent registry. The view is a small multiple per platform of lines of code against tool count on one shared scale, plus the department table. The reach views in `analysis/stubs/reach-measures.md` take one flow per tier on the same scale.

## What this does not mean

A tier describes behaviour in a window and not risk, and a Heavy user is not a problem by being heavy. The 1,000-line and 6-tool cutoffs are not calibrated against any outcome.

## Gaps

- **Gap: cutoffs are uncalibrated**. The 1,000-line and 6-tool values and the 5 and 50 suppression thresholds are an outside reviewer's starting values. **Needs**: a pilot in one organization showing how many accounts change tier at half and double each cutoff.
- **Gap: counter comparability**. How each vendor counts accepted lines, and which tools it misses, was not read at any vendor for this stub. **Needs**: each coding-agent usage report's definition read and dated.

## Sources

Tier D:

- Outside feedback on making the coverage analysis rebuildable, dated 2026-12-08, section 4.6.
