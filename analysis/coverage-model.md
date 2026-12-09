---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [coverage-model-absent]
surfaces: [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]
pins:
  - "CoSAI secure-ai-tooling 622605a1"
summary-section: "Summary for the review"
last-verified: 2026-12-08
maintenance: frozen
status: EMERGING
---

# The coverage model: grading your own controls against the published grid

Evidence tier: Mixed. The CoSAI component IDs the model keys on are Tier A at the pinned commit; the category grades it starts from are Tier D (one author, over Tier B vendor documentation of what a feature does); the control states, the evidence rule, the phase weights and the stoplight thresholds are Tier D author judgement, taken from outside feedback dated 2026-12-08 and not yet tested against a real organization.

## Summary for the review

Frozen reference: not revalidated since 2026-12-08. This document is outside the maintained core (`analysis/revalidation-and-pins.md`, "Maintained and frozen documents"), so the weekly review does not re-check it; read its thresholds and pins as of that date.

The published grid in `analysis/incumbent-tool-coverage.md` grades tool categories, and a team holds controls, so the grid cannot say what a given organization is covered for until its own controls are written down one row each, with a state, an owner and the evidence behind the state. This document defines that second grain, the files that carry it in `data/coverage/`, and the rules that keep a view built from it honest. The actions:

- Keep the two grains apart: use the category grades in `data/coverage/reference/` as a starting point to downscope, and record what you actually hold as control rows in your own copy of `data/coverage/templates/`. Effort M. Tier A for the CoSAI component IDs, D for the grades and states.
- Mark a control `verified` only with your own read or the system owner's written confirmation, a reference to the capture and a date; a vendor document can make a row `config`, never `verified`. Effort S. Tier D for the rule.
- Score each team by the weight of its verified controls against the weight of everything it holds, report counts and a colour, and never a percentage. Effort S. Tier D for the thresholds and weights.
- Show a surface or tool with no rows as "not read", and keep any framework bridge in its own file keyed on `control_id`, failing the build when a control it names is gone. Effort S. Tier D.
- Review each setting behind a control through five states and send the owner the exact question, classed as self-serve, attestation or structural. Effort M. Tier D, on states from `configure-before-you-buy.md`.

The model is untested on any real organization, has a single grader, and leaves several surfaces and a SAIF crosswalk as declared gaps below.

## Why this matters

A review of this repo's coverage grid by an outside reader made a point I could not argue with: the grid lives in prose tables, so nobody can filter it, diff it or replace my grades with theirs, and the repo never says what a system, a control row or a reach is. A practitioner who wants to know whether "endpoint DLP paste block to AI sites" is on in their tenant is not helped by a category grade for DLP, because the grade is about the category's position and documented capability, and the thing they own is one control with a state, a mode, a team and a next step. The grade says what a category could see, and the control row says what this organization has read, which are different questions that fail in different ways.

The failure I would watch for is a coverage view that reads as a score. A tool vendor's documented capability is usually wider than what the organization actually uses it for, an AI inventory is never complete, and a percentage on a dial invites everyone to compare a number whose denominator nobody knows. So the model below is built around what must be shown (a state, its evidence, its owner) and what must not be (a meter), and the scripts enforce the parts that can be enforced mechanically.

## The two grains

The first grain is the category grade. `data/coverage/reference/` holds fourteen tool categories graded S (sees), P (partially) or B (blind) against the 42 CoSAI components at `secure-ai-tooling` commit 622605a1 and against the 13 surfaces, which is 588 component cells and 182 surface cells, plus the nine-row owner-by-surface table described below. The published count tables in `analysis/incumbent-tool-coverage.md` are rebuilt from the `grade_current` column by `python3 scripts/render-coverage.py reference --grades current --check analysis/incumbent-tool-coverage.md`, so the published grid is the worked example of the method rather than a separate artifact. That column carries seven regrades over the first grading, each from S to P and each with its reason in `regrade_note`: six from a second agent pass on 2026-11-16 (four component cells and two surface cells) and one component cell from an agent re-test on 2026-12-08 against the partial rule as reworded on 2026-11-24. The published document took all seven on 2026-12-08, and the first grading stays beside them in the `grade_2026_11_09` column so the change can be audited and rebuilt with `--grades 2026_11_09`.

The second grain is an organization's own rows. `data/coverage/templates/` holds five headers and `data/coverage/example/` holds the same files with synthetic rows (tools `tool-a` to `tool-c`, systems `sys-001` to `sys-003`) so the scripts have something to run on. Nothing in `example/` describes a real product or organization. The two grains join on foreign keys and the join is checked: a control's `component` must be one of the 42 CoSAI component IDs, its `applies` list must be surfaces from `reference/surfaces.csv`, its `tool_id` must be a row of the organization's `tools.csv`, and a tool's `category` must be one of the fourteen. An organization copies the templates outside this repository, fills them in, and runs `python3 scripts/check-coverage-data.py --org <its copy>`; I would keep those rows out of any public fork, since system names, owners and gap states together are a map of where the organization's AI is least watched.

## The five organization files and their keys

| File | One row per | Key and foreign keys |
|---|---|---|
| `tools.csv` | security tool held | `tool_id`; `category` to `reference/categories.csv` |
| `systems.csv` | AI system in the inventory | `system_id`; `surfaces` (list) to `reference/surfaces.csv` |
| `controls.csv` | control a tool enforces on one CoSAI component | `control_id` as `tool_id:component:slug`; `tool_id`, `component`, `applies` (surfaces), `systems` |
| `telemetry-sources.csv` | log source | `source_id`; `surfaces`, `tool_id` |
| `config-review.csv` | setting checked behind a control | `control_id` |

The `control_id` is composed from the tool, the component and a slug, and the checker requires it to match its own `tool_id` and `component` columns, because joining on a display name breaks the first time someone renames a control. A control reaches a system in two ways that the data keeps apart: it names the system (`systems`), or it applies to a surface the system sits on (`applies`). A named reach is a stronger claim than a surface reach, and a view that merged them would flatter the position of a control that happens to sit near the system. List columns separate values with semicolons, dates are ISO, and count columns hold whole numbers so that "about 30" cannot be stored. The enums are in the docstring of `scripts/check-coverage-data.py`, which is the authority if this page and the script disagree. One tool's `actual_scope` column is worth filling first, because a tool's documented capability is usually far wider than what it is used for here, and every grade should be downscoped to the actual scope before it is read.

## Control states and the evidence rule

A control row has one of four states (Tier D, the maintainer's and the outside reviewer's judgement):

- `verified`: the control enforces, shown by dated evidence you captured or that the system owner confirmed in writing.
- `unverified`: believed on, not read.
- `config`: licensed and possible, not configured.
- `gap`: needs a purchase or a build, with `gap_origin` set to `suite` (an add-on from a vendor already held) or `market` (a new vendor) and blank on every other state.

The evidence rule is the part I would defend hardest. A `verified` row needs `evidence_type` of `own_read` or `owner_attestation`, an `evidence_ref` that names the capture or export, and a `read_on` date, and `scripts/check-coverage-data.py` fails a row that lacks any of them. A vendor document never verifies a state. It can show that a control is possible, which is what `src` records and what can make a row `config`, but whether the setting is on for these users on these devices is a fact about the tenant that only a read of the tenant can establish. The same rule holds in `config-review.csv`, where a `yes` needs the same three fields. Whether a control prevents or only detects is derived from `mode` (`inline`, `toolcall`, `both` or `neither`, where `neither` is detect-only) and is not stored a second time, since two columns that can disagree will.

Each control also carries a `team` (one of iam, dlp, soc, logging, ir, network, endpoint, vuln, appsec, platform, grc), a single `next` step to the following state, a `phase` (quick, w1, w2 or w3), and a `grader` and `second_read` pair, because every grade in the reference grid has one grader and no second reader, and the schema should make that visible row by row.

## Owner by surface

`data/coverage/reference/owner-by-surface-group.csv` records who owns each component group on each of six deployment groups (sanctioned platform, IDE and coding agents, org-built, unsanctioned, OAuth consent apps and SaaS-embedded), as one of `org`, `vendor`, `split` or `org-if-self-host`. It exists to hide what the organization cannot configure, since a gap in a vendor-owned cell is a contract question and a gap in an org-owned cell is a project. It came from the outside feedback as a starting table, it is Tier D, and each organization should edit it. Two limits matter. Its six columns are deployment groups and not the S1 to S13 surfaces, so it does not join to `surfaces.csv` without a mapping I have not written, and its rows use SAIF-style component group names (the single agent component split into identity and access and orchestration and tools, plus a governance and assurance row) that are not CoSAI component IDs, so it does not join to the component grid either. Both mappings are declared gaps below.

## The team stoplight

For each owning team, `python3 scripts/render-coverage.py org` counts only the controls the team holds (verified, unverified and config, leaving gap rows out because a gap is something it does not hold) and compares the verified count with the held count. A team is green at two thirds or above, amber from one fifth, and red below one fifth, and the output prints the counts, the gap count beside them unscored, and the colour, never a percentage. Phase weight (quick 3, w1 3, w2 2, w3 1) does not enter the score; it orders each team's open rows, and the number of surfaces the control reaches breaks ties. The thresholds and weights are Tier D, taken from outside feedback dated 2026-12-08, and I have no evidence they are right; I would expect to move them after the first real pass. A stacked view of states over time is a reasonable progress chart and should be labelled as control state, not risk reduction, because a team that verified ten easy controls has moved the colour and reduced very little risk.

## Honesty rules

These are the rules the views follow. The renderer and checker enforce the first two, the evidence rule and the whole-number count columns; the rest are review rules with no script behind them yet.

- Grey means not read. A surface or tool with no rows renders as "not read", never as absent, because a blank cell is an absence of looking and not an absence of the thing.
- No meters, percentage gauges or coverage scores. A coverage percentage implies the denominator is complete, and an AI inventory never is.
- Every count carries its window, its source and its completeness, and a count of people or agents under 5 is withheld. A partial query result backs no number.
- A vendor document never verifies a control state (the evidence rule above).
- A shape on a chart means a control is relevant at that point and says nothing about whether it works.
- Framework bridges, for example from ATLAS mitigations or an internal control framework, live in their own file keyed on `control_id`, each row recording relation (implements, partial or supports-evidence), confidence and tier, and the build fails closed when a bridge row names a control that no longer exists. ATLAS IDs come from MITRE's published data and not by hand, and `revalidation-and-pins.md` explains why (an ATLAS ID can change meaning under the same number).
- Licensed frameworks, such as the CSA AI Controls Matrix and AIUC-1, appear as IDs only, in line with their link-out rows in the pin table. The same applies to a SAIF crosswalk, which may carry component IDs, short names and this repo's own wording and may not copy SAIF's descriptions without reading its terms (see Gaps).

## Configuration review

The review of what an organization holds is a worksheet, `config-review.csv`, with one row per setting behind a control. It extends the five states in `analysis/configure-before-you-buy.md`: for each setting the row records whether it is enabled, scoped, exported, alerted and owned, each as yes, no or not_checked, with the admin path and setting name as the console shows them, the value expected and the value observed, and the same evidence fields as a control. A `yes` without evidence fails the checker, so a worksheet cannot be filled by recollection.

Each row also carries a `question_class` and the exact `question` to send, and the class decides who can answer. A self-serve question is one the analyst can read in the console. An attestation question is one the owner confirms in writing, which earns `owner_attestation` evidence and not `own_read`. A structural question is one where the setting does not exist or needs a design decision, so asking an owner to look would waste their time. Sorting the open rows by class is the quickest saving this worksheet gives a small team, since the self-serve rows can be closed in an afternoon. The worksheet is how `verified` is earned for a control, and the stoplight then counts the result.

## What this does not mean

A green team has verified two thirds of the weight of what it holds, which says nothing about what it does not hold; an organization that holds three controls and verified two is green. The model also does not rank products. The grid grades categories, and the evidence rule grades what an organization has read, so neither is a vendor comparison, and a vendor's efficacy claim never rises past Tier C here (CONTRIBUTING.md). It does not claim the thresholds are calibrated, and it does not replace the reference grades, which still carry the single-grader limitation.

## Gaps

- **Gap: single grader**. Every cell in the reference grid has one grader and no second reader, and the seven regrades now published (six of 2026-11-16, one of 2026-12-08) came from agent passes, not a human. **Needs**: an independent human grading pass against the same documentation, with agreement reported per category.
- **Gap: surfaces for AI in CI pipelines, desktop computer-use agents and OS-built-in AI**. The 13 surfaces carry no rows for these three, so a control that reaches them can only be recorded as out of scope by name. **Needs**: either three new surface rows with a classification test, or a decision to record them as out of scope, taken by the maintainer.
- **Gap: SAIF-to-CoSAI crosswalk**. I read the SAIF components page on 2026-12-08 (Tier B, see Sources) and it lists its components and four areas, but I have not read SAIF's terms of use, and the crosswalk is a mapping I have not made. No `data/coverage/saif-cosai-crosswalk.csv` exists. **Needs**: SAIF's licence terms read at Google, then a mapping carrying component IDs, short names and this repo's own wording, kept in its own file so the CoSAI backbone stays canonical.
- **Gap: owner-by-surface joins**. The owner table uses six deployment groups and SAIF-style component groups, not S1 to S13 or CoSAI IDs. **Needs**: a written mapping from the six groups to surfaces and from the nine component groups to CoSAI component IDs, with a reviewer other than the author.
- **Gap: vendor capability appendix**. The outside feedback carried an appendix of about 70 vendor documentation URLs with per-vendor capability rows, and none of it has been read at the publisher for this repo. **Needs**: each page read and dated, and a decision on whether a dated `vendor-capabilities.csv` belongs in this repo at all given the no-product-reviews rule.
- **Gap: untested on a real organization**. The stoplight thresholds, phase weights and question classes have never been run against a real control inventory. **Needs**: one anonymized pilot by a practitioner who reports where the rules produced a misleading colour.

## Notes

- 2026-12-08: the gap that listed the six 2026-11-16 regrades as untaken is closed, because `incumbent-tool-coverage.md` now publishes `grade_current` (those six plus one 2026-12-08 regrade, SSE on `componentApplication`), and the continuous-integration check compares the document with that column; the single-grader gap still covers every one of them.
- 2026-12-08: this document and its data files came from outside feedback dated 2026-12-08; the feedback is a Tier D input, and nothing in it was treated as a source for a vendor fact.
- 2026-12-08: `surfaces` lists all thirteen because the grid grades every surface; the document is frozen because no small-organization fixture routes to it, and it rejoins the maintained core if one starts to.
- 2026-12-08: the stoplight prints counts and a colour by design. A percentage was not omitted by oversight.

## Sources

Tier A:

- CoSAI, secure-ai-tooling risk map, commit 622605a1, `risk-map/yaml/components.yaml` (42 components), https://github.com/cosai-oasis/secure-ai-tooling; the pin and the component count were read 2026-11-10 and are recorded in `analysis/revalidation-and-pins.md`.

Tier B:

- Google, Secure AI Framework, components page, https://saif.google/secure-ai-framework/components, read 2026-12-08. It lists 12 components in four areas (Data, Infrastructure, Model, Application) and shows no date or version. Used only to say what it lists; no description was copied and no crosswalk was drawn.

Tier D:

- Outside feedback on making the coverage analysis rebuildable, dated 2026-12-08: the control states, evidence rule, phase weights, stoplight thresholds, owner-by-surface table and question classes.
- `data/coverage/` and `scripts/check-coverage-data.py`, `scripts/render-coverage.py`, `scripts/test-coverage-data.py` in this repo.
