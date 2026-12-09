# Coverage data

The CSVs behind `analysis/incumbent-tool-coverage.md`, plus blank templates for an organisation's own controls, so that the published grid can be rebuilt from rows and an organisation can grade what it actually holds instead of reading a category grade off a page. `analysis/coverage-model.md` explains how the files fit together and the honesty rules they enforce.

There are two grains, and they are kept apart because a category grade cannot carry the state of a control someone owns, and an organisation's controls cannot regenerate a category grid.

## reference/: the published category grid

| File | Rows | What it holds |
| --- | --- | --- |
| `categories.csv` | 14 | The tool categories graded in `incumbent-tool-coverage.md` |
| `surfaces.csv` | 13 | S1 to S13, with the "best partial or full view" text from the published surface table |
| `component-grades.csv` | 588 | Each category against each of the 42 CoSAI components at `secure-ai-tooling` commit `622605a1`, with CoSAI's own category and subcategory |
| `surface-grades.csv` | 182 | Each category against each surface |
| `owner-by-surface-group.csv` | 9 | Who owns each component group on each of six deployment groups: org, vendor, split or org-if-self-host |

Each grade is S (sees), P (partially) or B (blind), under the grading rules in `incumbent-tool-coverage.md`, "How the grades were made". Two grade columns are kept. `grade_current` is the grading the published document carries since 2026-12-08, and `render-coverage.py reference --grades current --check` rebuilds its two count tables from this column row for row. `grade_2026_11_09` is the first grading, kept as history so the change stays auditable. `grade_current` differs from it in seven cells, each from S to P and each with its reason in `regrade_note`: six from a second agent pass on 2026-11-16, which are four component cells (IAM on the authorization decision point, the API gateway on model serving, MDM on the application, vulnerability management on runtime hosting) and two surface cells (the API gateway and secrets scanning on S8), and one component cell from an agent re-test on 2026-12-08 against the partial rule as reworded on 2026-11-24 (SSE on the application, where prompt visibility depends on TLS inspection). Neither column has had a second human reader (`incumbent-tool-coverage.md`, "Gaps"). Every grade is one author's judgement (Tier D) over vendor documentation of what a feature does (Tier B).

The owner-by-surface table came in as outside feedback on 2026-12-08 and is a starting point for an organisation to edit, Tier D. Its component groups are SAIF-style labels (the agent component split into identity and access, and orchestration and tools, plus a governance and assurance row) and its six columns are deployment groups rather than S1 to S13. A crosswalk from those groups to CoSAI components and surfaces is a declared gap in `coverage-model.md`, because SAIF's component list has not yet been read at its publisher.

## templates/ and example/: an organisation's own rows

`templates/` holds the five headers and nothing else; copy it somewhere outside this repository and fill it in. `example/` holds the same files with a few synthetic rows (tools `tool-a` to `tool-c`, systems `sys-001` to `sys-003`) so the checker and the renderer have something to run on. No row in `example/` describes a real product or organisation.

| File | One row per | Foreign keys |
| --- | --- | --- |
| `tools.csv` | security tool the organisation holds | `category` to `reference/categories.csv` |
| `systems.csv` | AI system in the inventory | `surfaces` to `reference/surfaces.csv` |
| `controls.csv` | control a tool enforces on one CoSAI component | `tool_id`, `component`, `applies` (surfaces), `systems` |
| `telemetry-sources.csv` | log source | `surfaces`, `tool_id` |
| `config-review.csv` | setting checked behind a control | `control_id` |

List columns (`surfaces`, `applies`, `systems`) separate values with a semicolon. Dates are ISO. The enums and the rules are in the docstring of `scripts/check-coverage-data.py`, which is the authority if this page and the script disagree.

## Scripts

```bash
python3 scripts/check-coverage-data.py                      # reference + example
python3 scripts/check-coverage-data.py --org ../my-coverage # reference + your rows
python3 scripts/render-coverage.py reference --grades current --check analysis/incumbent-tool-coverage.md
python3 scripts/render-coverage.py reference --grades 2026_11_09   # the first grading, kept as history
python3 scripts/render-coverage.py org --org ../my-coverage
python3 scripts/test-coverage-data.py
```

Keep an organisation's filled-in rows out of any public fork: system names, owners and gap states together are a map of where its AI is least watched.
