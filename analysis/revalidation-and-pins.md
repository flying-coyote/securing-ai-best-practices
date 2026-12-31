---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [audit-always-fetch, owasp-ids-2025]
surfaces: [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]
pins:
  - "MITRE ATLAS v2026.11"
  - "MITRE ATT&CK Enterprise v20.1"
  - "MITRE D3FEND 1.6.0"
  - "OCSF 1.10.0"
  - "MCP specification 2026-07-28"
  - "CoSAI secure-ai-tooling 622605a1"
  - "NIST CSF 2.0"
  - "NIST IR 8596 iprd-2025-12-16"
  - "NIST AI RMF 1.0"
  - "NIST AI 600-1 2024-07"
  - "NIST AI 100-2 E2025"
  - "OWASP Top 10 for LLM Applications 2026"
  - "OWASP Top 10 for Agentic Applications 2026"
  - "ISO/IEC 42001 2023"
  - "CSA AI Controls Matrix v1.1"
  - "AIUC-1 2026-10-15"
  - "EU AI Act consolidated CELEX-02024R1689-20260727"
  - "CISA KEV catalog 2026.12.30"
summary-section: "Summary for the review"
last-verified: 2026-11-10
revalidate-by: 2027-01-04
maintenance: maintained
status: EMERGING
measurement-claims:
  - claim: "Between MITRE ATLAS v2026.06 and v2026.10 the technique count went from 173 to 221, with 56 added, 8 removed, 12 renamed and 68 of the 165 surviving IDs given changed definition text; the 8 removed IDs left the STIX bundle with no revoked flag, no deprecated flag and no revoked-by relationship"
    source: "atlas-d3fend-crosswalk@66b7726 VERSION-DIFF-2026-11.md §1 (re-derivable with scripts/01_diff_atlas_releases.py over the stix-atlas.json release assets)"
    date: 2026-11-02
    revalidate: never
    replication: none
  - claim: "Between MITRE ATLAS v2026.10 and MITRE ATLAS v2026.11 the technique count went from 221 to 235, with 15 added, 1 removed (AML.T0018.002) and 7 renamed, and 36 of the 220 surviving IDs given changed description text; every surviving ID kept its STIX id; the removed ID left the bundle with no revoked flag, no deprecated flag and no revoked-by relationship; AML.T0018.000 changed from Poison AI Model to Modify AI Model Weights under the same external ID and STIX id, while Poison AI Model reappeared as the new AML.T0147"
    source: "mitre-atlas/atlas-data release assets v2026.10 and v2026.11 (stix-atlas.json and ATLAS-2026.1x.yaml), counted 2026-11-27"
    date: 2026-11-27
    revalidate: never
    replication: none
  - claim: "Moving the MCP Python SDK from 1.30.0 to 2.3.0 on the same protocol revision added OTel spans (0 to 11 client and 12 server), moved a raising tool's failure cause from the client's text to server stderr and dropped the per-request stderr line (10 to 0), while moving from revision 2025-11-25 to 2026-07-28 on the same SDK removed the initialize handshake and the Mcp-Session-Id header and added the Mcp-Method header (11 of 11 POSTs) and per-request _meta; one fixture server, single host under contention, pre-registration frozen by agent and not reviewed by the maintainer, VERIFIED-WITH-FIXES"
    source: "sdw-lab-benchmarks@91e44df t8a-mcp-before-after/RESULTS.md:44-46, :51-62"
    date: 2026-11-10
    revalidate: 2027-04-10
    replication: same-host
  - claim: "CISA KEV catalogVersion 2026.12.30 (1,882 entries) lists, among entries added during 2026, four BerriAI LiteLLM entries (2026-05-08, 2026-06-08, 2026-09-02, 2026-11-18), one MLflow entry (2026-08-19), one Ray entry (2026-08-17), five Langflow entries (a sixth dates from 2025-05-05) and one n8n entry, and no entry for vLLM or Ollama"
    source: "CISA KEV kev.json catalogVersion 2026.12.30, released 2026-12-30T15:51:05.4745Z"
    date: 2026-12-31
    revalidate: 2027-03-30
    replication: none
---

# Revalidation and pins: what reopens a decision

Evidence tier: Mixed. The release records, STIX diffs, statute dates and catalogue entries are Tier A because they are the standards bodies' and regulators' own data; the SDK comparison and the release diff are Tier B first-party derivations; the ISO/IEC 42001 adoption note is Tier C because it rests on a national body's catalogue page; the revalidation offsets and the monthly reading cadence are Tier D, the maintainer's judgement.

## Summary for the review

A review is only as current as the framework versions it was checked against, and the AI frameworks this repo leans on are moving faster than many security teams re-read them, so every review prints the release it ran from, the pins below and this document's last-verified date, and every recommendation names what would reopen it. Release: v2026.12.1; pins last verified 2026-11-10. If the review date is past 2027-01-04, print that these pins are unverified since then.

- Print the release tag from `RELEASES.md`, the pins list and the last-verified date in the "Staleness and open revalidation triggers" section of every output. Effort S. Tier D.
- Record the framework version on every mapping row, rule tag and coverage record that cites an ATLAS, ATT&CK, OWASP or CoSAI ID, because ATLAS removed nine technique IDs in five releases without tombstones and reused one ID for a different technique. Effort S. Tier A for the removal, B for the practice.
- Diff each ATLAS release by external ID against the last one you ingested, comparing names and definition text for the IDs that survive as well as presence, treat a disappearance or a renamed ID as a change in its own right, and resolve old IDs through a local successor table before anything is joined or scored. Effort M. Tier A data, B method.
- Where internal controls cite OWASP LLM Top 10 entries by their 2025 IDs (`owasp-ids-2025`), re-map them against the 2026 edition, published 2026-08-03, before the next control review. Effort S to M. Tier B.
- Record the MCP SDK version and the negotiated protocol revision as two separate inventory fields, since a lab run found they move different telemetry facts. Effort S. Tier B, one host.
- Put the dated triggers on a calendar now (EU AI Act 2026-12-02, 2027-12-02 and 2028-08-02; each contract renewal; each internal build's re-decision date) and read the signal list monthly. Effort S. Tier A for the dates, D for the cadence.
- Do not build or buy a mapping to NIST AI control overlays yet, because none is published: IR 8596 is still an initial preliminary draft and the overlay project has only a concept paper and an outline. Effort S. Tier A.

## Why this matters

When I re-ran an ATLAS-to-D3FEND crosswalk against the October 2026 ATLAS release, eight technique IDs, seven of which had rows in my mapping queue, were simply gone. They had not been marked revoked or deprecated, and nothing in the STIX bundle pointed from the old ID to wherever its content had moved, so the only reason I noticed is that the rebaseline script diffs every release against the previous one by external ID and printed eight lines with nothing on the right-hand side (Tier B, atlas-d3fend-crosswalk `VERSION-DIFF-2026-11.md` §1, over Tier A MITRE data). A consumer that trusted the flags, which is how ATT&CK tooling usually works, would have carried eight live-looking techniques with June definitions into its next build and never known.

That is the general problem this document exists to manage. A recommendation in this repo rests on some combination of a framework release, a schema version, a protocol revision, a catalogue snapshot and a vendor default, and each of those moves on its own schedule, some monthly, some never, and some without announcing what moved. The repo answers it in three ways: a pin list that `scripts/check-pins.py` compares every other document against, a staggered `revalidate-by` on every maintained document (three months for anything that depends on ATLAS, up to eight otherwise, and no more than three due in any 30 days), a visible frozen-reference line on every other document, and the trigger tables below, which name the event and the documents and decisions it reopens so a practitioner can tell a stale recommendation from a dated one.

## The pin table

Checked 2026-11-09 and 2026-11-10, 2026-11-17 for the NIST AI 600-1 and AI 100-2 rows, 2026-11-27 for the ATLAS, ISO/IEC 42001 and KEV rows, and 2026-11-30 for the ATLAS and OCSF rows, against each project's own release surface. "Reopens" names the repo documents whose claims a new version would put back in question.

| Framework or catalogue | Pinned | Released | What a new version reopens | Watched where | last-checked |
|---|---|---|---|---|---|
| MITRE ATLAS | v2026.11, data format 6.2.0, YAML sha256 prefix `e35c866d` | 2026-11-27 | `frameworks-and-what-they-reach.md`; every ATLAS ID in a routing row's reason | atlas-data releases | 2026-11-30 |
| MITRE ATT&CK Enterprise | v20.1 (collection modified 2026-11-05, attack-stix-data commit `f59b03e`) | v20.0 on 2026-10-13 | overlap claims in `frameworks-and-what-they-reach.md`; the injection and exfiltration rows of `agent-identity-and-delegation.md` | attack-stix-data | 2026-11-09 |
| MITRE D3FEND | 1.6.0 (tag `91629ab`) | 2026-08-31 | defence mappings in `frameworks-and-what-they-reach.md` | d3fend-ontology releases | 2026-11-09 |
| OCSF | 1.10.0 (release tag `1.10`, commit `2d20903`) | 2026-11-20 | `landing-ai-events-in-ocsf.md`; `tamper-evident-record.md`; `mcp-servers-and-manifest-drift.md`; the `delegation` table in `agent-identity-and-delegation.md`; the maintained documents moved to 1.10.0 on 2026-11-30, and the frozen ones still pinned to 1.9.0 stay there by the frozen rule | ocsf-schema releases and #1754 | 2026-11-30 |
| MCP specification | revision 2026-07-28 | 2026-07-28 | `mcp-servers-and-manifest-drift.md`; `landing-ai-events-in-ocsf.md` | specification changelog | 2026-11-09 |
| CoSAI secure-ai-tooling risk map | `main` at `622605a1`, 42 components | 2026-10-21 | `surface-ownability.md`; every CoSAI component ID in the repo | the repository's `main` | 2026-11-09 |
| NIST CSF | 2.0 | February 2024 | the CSF column in `frameworks-and-what-they-reach.md` | CSRC | 2026-11-09 |
| NIST IR 8596 Cyber AI Profile | initial preliminary draft | 2025-12-16, comments closed 2026-01-30 | any CSF-to-AI bridge; redo when the next draft lands | CSRC | 2026-11-09 |
| NIST SP 800-53 AI overlays (COSIS) | none published | concept paper 2025-08-14, outline 2026-01-08 | nothing yet; the repo writes no overlay explainer before CSRC publishes a draft | CSRC project page | 2026-11-09 |
| NIST AI RMF | 1.0 | January 2023; nist.gov says it "is being revised", no draft | the NIST section of `frameworks-and-what-they-reach.md` | nist.gov | 2026-11-09 |
| NIST AI 600-1 Generative AI Profile | July 2024 | July 2024; nist.gov landing page updated 2026-04-08, no new edition | the NIST section of `frameworks-and-what-they-reach.md`; the action IDs in `stubs/ai-you-ship.md` | nist.gov publication page | 2026-11-17 |
| NIST AI 100-2 adversarial machine learning taxonomy | E2025, final 2025-03-24 (corrected PDF 2025-04-01; a planning note of 2025-06-03 identifies an error on page x, with potential updates promised for a future update or revision) | March 2025 | the NIST section of `frameworks-and-what-they-reach.md`; redo when NIST SP 2400-102 E2026, its successor in initial public draft since 2026-11-09, goes final | CSRC | 2026-11-17 |
| OWASP Top 10 for LLM Applications | 2026 edition | 2026-08-03 | `frameworks-and-what-they-reach.md` §OWASP; the `owasp-ids-2025` row | OWASP GenAI project | 2026-11-09 |
| OWASP Top 10 for Agentic Applications | "for 2026" edition | 2025-12-09 | same | same | 2026-11-09 |
| ISO/IEC 42001 | 42001:2023 (EN ISO/IEC 42001:2026 is the CEN adoption; BSI states there are no technical differences between BS ISO/IEC 42001:2023 and BS EN ISO/IEC 42001:2026 and lists the latter as identical to ISO/IEC 42001:2023) | 2023 | management-system references only | iso.org (returned 403; adoption read from national bodies' catalogues, EVS and BSI) | 2026-11-27 |
| CSA AI Controls Matrix | v1.1, 247 control objectives in 18 domains | 2026-06-22 | link-out only, because its licence allows internal reference and no derivatives | CSA artifacts page | 2026-11-09 |
| AIUC-1 | 2026-10-15 quarterly release | 2026-10-15 | link-out only (all rights reserved) | AIUC-1 changelog | 2026-11-09 |
| EU AI Act | consolidated text CELEX 02024R1689-20260727, as amended by Regulation (EU) 2026/1744 | in force 2026-07-27 | `prompt-capture-and-the-law.md` | EUR-Lex | 2026-11-09 |
| CISA KEV | catalogVersion 2026.12.30, 1,882 entries | 2026-12-30 | dated footnotes in `models-you-hold.md` and `ai-apis-and-the-gateway.md` | CISA feed | 2026-12-31 |

## How each upstream moves, and what that does to a pin

ATLAS ships often and moves techniques without leaving a forwarding address. From v2026.06 to v2026.10 the technique count went from 173 to 221, with 56 techniques added, 8 removed, 12 renamed and 68 of the 165 surviving IDs given changed definition text, and the eight removals left the STIX bundle outright, with no `revoked` flag, no `x_mitre_deprecated` flag and no `revoked-by` relationship (Tier A data, Tier B derivation, `VERSION-DIFF-2026-11.md` §1). Successors exist only in the prose release notes, which I found carried four errors against the data, including a v2026.10 removal of `AML.T0024.002` that the notes omit, so that one successor (`AML.T0005.001`) is my inference and carries Tier D. The practical consequence goes beyond any one team's detection tags, because other frameworks ingest ATLAS too: D3FEND's importer on `develop` deprecates a technique only when one of those flags is present, and was still four ATLAS releases behind at v2026.06 on 2026-11-02, so the next bump would leave the eight IDs as live classes unless someone resolves them by hand (Tier A for the code, Tier B for my reading of what the bump would do). Definition changes are the slower form of the same drift, and they matter wherever a mapping's justification quotes the definition, since a single added hyphen breaks a substring check. I raised the missing tombstones upstream as mitre-atlas/atlas-data#33 on 2026-11-02 and have not checked its state for this document, so a reader should look before relying on either outcome. This is why ATLAS-dependent documents in this repo revalidate at three months.

MITRE ATLAS v2026.11 removed one more ID without a tombstone, `AML.T0018.002` Embed Malware, which the release notes list as the previous name of the new `AML.T0148` Embed Malicious Code in AI Artifacts, and it reused an ID, which the earlier diff did not have to handle. `AML.T0018.000` was Poison AI Model in v2026.10 and is Modify AI Model Weights in MITRE ATLAS v2026.11, under the same external ID and the same STIX id, while poisoning by training now lives at `AML.T0147` Poison AI Model with three sub-techniques. So a detection, coverage record or mapping row tagged `AML.T0018.000` for training-time poisoning reads as weight editing after the upgrade, and nothing in the data flags it (Tier A for the data, Tier B for the derivation, both release assets diffed 2026-11-27). So a release diff should compare the name and the description text of each ID that survives, as well as whether it is present, and send a renamed ID to the same review queue as a removed one.

ATT&CK handles the same situation with tombstones, which is the contrast that shows what ATLAS is missing. When ATT&CK retired T1656 on 2026-04-14 (v19), the object stayed in the bundle marked revoked with a `revoked-by` pointer to T1684.001, and ATLAS itself used that pointer to repoint its own reference by v2026.10 (Tier A data, Tier B derivation, `VERSION-DIFF-2026-11.md` §1). The Enterprise bundle counts 867 attack-pattern objects, but 149 of them are revoked and 12 deprecated, so the active set is 706 (227 techniques and 479 sub-techniques), and a pin or a coverage denominator that quotes 867 is counting tombstones (Tier A). v20 added five AI items of its own (T1698 Indirect Prompt Injection, T1699 Direct Prompt Injection, T1700 AI-Enabled Exfiltration, T1608.007 AI Result Poisoning and T1685.007 Impair Autonomous Defenses), and none of them appears anywhere in the ATLAS v2026.10 YAML, which carries ATT&CK references on 48 techniques (Tier A, re-derived 2026-11-10 by searching the pinned YAML). So `AML.T0051` and its children now have ATT&CK twins that neither framework links, and a team mapping prompt-injection detections to both will split or double-count its coverage depending on which ID an analyst picked.

MCP is the case where one pin is not enough. In a lab run against one fixture server, moving the official Python SDK from 1.30.0 to 2.3.0 while keeping the older 2025-11-25 revision added OpenTelemetry spans (from 0 to 11 client and 12 server spans), moved a raising tool's failure cause from the text the client sees to the server's stderr, and dropped the per-request stderr line (from 10 lines to 0), while moving from 2025-11-25 to 2026-07-28 on the same SDK removed the `initialize` handshake and the `Mcp-Session-Id` header and added the `Mcp-Method` routing header on 11 of 11 POSTs and per-request `_meta` (Tier B, sdw-lab-benchmarks@91e44df `t8a-mcp-before-after/RESULTS.md:44-46, :51-62`; one host under contention, so no latency claim, a pre-registration frozen by the agent and not reviewed by the maintainer, verdict VERIFIED-WITH-FIXES). A team that upgrades the SDK but pins the old revision gets the first set of changes and not the second, which is why the repo asks for both values and why `mcp-spec-pre-2026-07` routes to the MCP documents rather than here.

OCSF, CoSAI and the OWASP lists change less often but in ways that rename what a control points at. OCSF 1.10.0 is pinned since its release on 2026-11-20, which added the `ai_capability` and `ai_status` objects and the `delegation` scopes, audience and expiry that earlier documents described as main-only; the AI Agent Activity class draft (#1754) is still not in a release, and an OCSF release that carries it, or that adds a weights digest to `ai_model`, reopens the landing guidance. CoSAI's component list is the canon every surface row in this repo is keyed to, so a commit past `622605a1` that renames or splits a component reopens `surface-ownability.md` before anything else. OWASP published a 2026 edition of the LLM Top 10 on 2026-08-03, so any control text keyed to an LLM0x:2025 ID needs re-mapping, and I have not read a published crosswalk between the two editions, which is listed as a gap below.

The NIST rows pin three different things, and only one of them is an absence. The SP 800-53 overlay row pins "none published", because the project, renamed on 2026-10-20 from COSAiS to Control Overlays for Super Intelligence Systems (COSIS), has put out only a concept paper and an annotated outline (Tier A, CSRC). The IR 8596 row pins a draft, the initial preliminary draft of 2025-12-16, and the AI RMF row pins a final publication, 1.0 of January 2023, which nist.gov says "is being revised" with no draft of the revision out (Tier A, CSRC and nist.gov). So I would not spend on a mapping to the overlays until a public draft exists, and the repo will not write an overlay explainer before then, while a mapping to IR 8596 is a mapping to a draft that has to be redone when the next one lands, and a mapping to AI RMF 1.0 is a mapping to a final text that the revision will reopen (Tier D for the advice). The AI 600-1 (July 2024) and adversarial machine learning taxonomy AI 100-2 E2025 (final 2025-03-24) rows, like CSF 2.0 and AI RMF 1.0, pin final publications, and the second already has a successor in draft, NIST SP 2400-102 E2026, published as an initial public draft on 2026-11-09 with comments due 2026-12-18, which CSRC says "builds on the historical NIST AI 100-2 series" (Tier A, CSRC, read 2026-11-17), so the pin stays on the final edition until the draft is final.

KEV is pinned for the record rather than as a standard. The catalogue changes several times a week, so the pin says which snapshot a release read, and it matters for one kind of claim: in the 2026.12.30 snapshot the exploited AI-adjacent entries added during 2026 sit in orchestration and gateway software (four LiteLLM entries, five Langflow, one n8n, one MLflow, one Ray) and none names an inference engine such as vLLM or Ollama (Tier A). The fourth LiteLLM entry, CVE-2026-40217, added 2026-11-18, names the gateway's guardrail custom-code test endpoint (`/guardrails/test_custom_code`) as the vulnerable path (Tier A), and the vendor advisory behind it was published in the vendor's repository on 2026-05-07 and in the GitHub Advisory Database on 2026-05-11 and gives the affected range as >= 1.81.8 and < 1.83.10 (Tier B, vendor advisory GHSA-wxxx-gvqv-xp7p, read 2026-11-27). Any sentence in this repo that says "no KEV entries for" a product class carries the catalogue version beside it, because a "zero 2026 entries" sentence in my own earlier research was true on its date and false a day later, when MLflow entered the catalogue.

## Triggers that reopen a decision

The dated rows go on a calendar now. The signal rows are what a monthly or quarterly sweep reads by hand from release notes, the KEV feed and the standards repositories; the repo does not watch them by feed.

| Date | Event | Reopens | Applies to | Source |
|---|---|---|---|---|
| 2026-12-02 | AI Act: providers of generative systems placed on the market before 2 August 2026 must comply with the Art. 50(2) output-marking duty by this date (Art. 111(4)) | the Article 50 check in `stubs/ai-you-ship.md` (action 4), which is the document that carries Article 50; neither `prompt-capture-and-the-law.md` nor `saas-embedded-ai-and-vendor-terms.md` covers it | providers placing generative systems on the EU market | Tier A, Regulation (EU) 2026/1744, Art. 1(39)(b), read 2026-11-24; the Commission's Code of Practice on Transparency of AI-generated Content (final code published 10 June 2026 per the Commission's policy page, read 2026-11-27) is a voluntary route covering Article 50(2), (4) and (5); the page states that adherence is voluntary and the Article 50 requirements remain legal obligations; draft guidelines were published 8 May 2026 and whether final guidelines exist was not checked; the Code's text was not read (Tier B) |
| 2027-12-02 | Chapter III, Sections 1 to 3, apply to Art. 6(2) and Annex III high-risk systems, including the Art. 26 deployer duties in Section 3 (Art. 113, third paragraph, point (c)(i)) | retention and worker notice for high-risk systems in `prompt-capture-and-the-law.md` | EU-exposed organizations with, for example, an HR or credit-decision assistant | Tier A, Regulation (EU) 2026/1744, Art. 1(40)(b), read 2026-11-24 |
| 2028-08-02 | The same sections apply to Art. 6(1) and Annex I high-risk systems (Art. 113, third paragraph, point (c)(ii)) | same, for Annex I product systems | EU product manufacturers | Tier A, same provision, read 2026-11-24 |
| each contract's renewal | renewal | the export-schema and typed-verdict asks in `reading-vendor-claims.md` and `configure-before-you-buy.md` | every AI purchase | Tier D |
| each internal build's re-decision date, which I would set no later than twelve months after it ships | build sunset | `build-buy-and-the-high-priest.md` | every build, glue included | Tier D |
| rolling, per product | a vendor-held log retention window closes before an export job has been confirmed | `telemetry-by-surface.md`, `what-to-log-and-what-it-costs.md` | every sanctioned product whose record the vendor holds | Tier B, per product, dated in `telemetry-by-surface.md` |

| Signal | Example condition | Reopens |
|---|---|---|
| An ATLAS release | added, removed or renamed techniques, or an existing ID given a new name or definition; a new case study on a surface you run or rent | `frameworks-and-what-they-reach.md`; any detection or coverage record tagged with an ATLAS ID |
| An ATT&CK release | a new AI technique, or ATLAS gaining links to the v20 AI techniques | overlap claims; prompt-injection detection tagging |
| An OCSF release | the AI Agent Activity class (#1754) ships, or `ai_model` gains a weights digest | `landing-ai-events-in-ocsf.md`, `models-you-hold.md` |
| An MCP specification revision past 2026-07-28, or an SDK major version | a new revision; a new SDK release that changes what is logged | `mcp-servers-and-manifest-drift.md`, `landing-ai-events-in-ocsf.md` |
| A CoSAI commit that renames or splits a component | a new component under the agent subcategory | `surface-ownability.md` |
| A NIST AI public draft or final | IR 8596 initial public draft; a COSIS overlay draft; AI RMF revision draft; SP 2400-102 going final as the successor to AI 100-2 E2025 | `frameworks-and-what-they-reach.md` §NIST |
| A platform changes a logging default, export schema or licence tier | content logging turned on by default; an audit log arriving at a lower plan tier | `telemetry-by-surface.md` default-state rows, `rent-or-own-sized-to-the-org.md` |
| A preview feature you were waiting on goes generally available | a discovery, policy or logging feature losing its preview label | `configure-before-you-buy.md`, `incumbent-tool-coverage.md` |
| A KEV entry for software you run or rent in the AI path | a further gateway entry; a first entry for an inference engine | `models-you-hold.md`, `ai-apis-and-the-gateway.md` |
| An acquisition of a vendor you hold in a sensor family | a discovery or non-human-identity vendor changing hands | `reading-vendor-claims.md` |
| A sanctioned coding agent changes a lock, precedence or failure default | a minor version that changes how managed settings or hooks fail | `coding-agent-hooks-and-policy.md` |
| EU guidance or a ruling on prompt capture | an EDPB guideline going final; a supervisory authority ruling on AI-assistant logging | `prompt-capture-and-the-law.md` |
| A model change behind any evaluated system | a version, quantization or fine-tune change | `evaluating-ai-in-the-soc.md`, `fine-tuned-model-is-a-data-store.md` |
| A lab run lands that a declared gap names | the gap's bench or study completes | the document that declared the gap (`scripts/list-declared-gaps.py` lists them) |

## Maintained and frozen documents

This split is Decision 11 in `DECISIONS.md`, amended 2026-11-24 by maintainer ruling. An outside review of the 2026-11-22 release counted 24 of the 31 documents falling due inside five weeks, which one maintainer cannot revalidate, so the repo now revalidates a smaller core on a schedule and keeps the rest as dated reference.

The maintained core is the four Always Fetch documents plus every document the two small-organization fixtures (`fixtures/small-org-renter`, `fixtures/small-org-short`) route to, because those are the documents a small organization's review reads and the ones a stale claim would mislead most often. That is 18 documents today, and each carries `maintenance: maintained` and a `revalidate-by` date. Every other analysis document and stub carries `maintenance: frozen`, has no `revalidate-by`, and opens its Summary with the line `Frozen reference: not revalidated since <last-verified>.`; `scripts/route.py` lists any frozen document behind an action under `frozen-docs` with that date, and the review prints the line beside the action. A frozen document is still checked by every structural script (routing coverage, pins, links, the measurement-claims parser), and its measurement claims are still read and reported, but an expired claim in a frozen document no longer fails the expiry check. `maintenance` must be one of the two values, and `scripts/check-routing-coverage.py` fails on a missing or unknown value, on a frozen document with a `revalidate-by` or without the Summary line, on a maintained document without a `revalidate-by`, on an Always Fetch or small-org-routed document that is not maintained, and on more than three maintained documents due in any 30-day window.

The schedule runs from January to June 2027 at no more than three in any 30 days, with each document due on or before its own earliest measurement-claim date, so one revalidation pass covers its claims too, and the three maintained documents that pin ATLAS sit inside three months. Besides the three ATLAS-pinned documents, two fall due under the three-month floor on purpose, each no later than its earliest claim: `what-to-log-and-what-it-costs.md` on 2027-01-08 for a claim that expires on 2027-01-10, and `coding-agent-hooks-and-policy.md` on 2027-02-07 for lab claims that revalidate on 2027-02-10; this document's own date is also set by a claim that expires on 2027-01-10.

The schedule:

| Document | `revalidate-by` | What sets its place |
|---|---|---|
| `revalidation-and-pins.md` | 2027-01-04 | pins ATLAS; its KEV claim revalidates 2027-01-10 |
| `what-to-log-and-what-it-costs.md` | 2027-01-08 | its price claim revalidates 2027-01-10 |
| `surface-ownability.md` | 2027-01-18 | pins ATLAS |
| `decision-sequence.md` | 2027-02-03 | pins ATLAS |
| `coding-agent-hooks-and-policy.md` | 2027-02-07 | lab claims revalidate 2027-02-10 |
| `rent-or-own-sized-to-the-org.md` | 2027-02-17 | plan pages |
| `mcp-servers-and-manifest-drift.md` | 2027-03-05 | lab claims revalidate 2027-03-10 |
| `telemetry-by-surface.md` | 2027-03-09 | lab claims revalidate 2027-03-17 |
| `stubs/assistant-oversharing.md` | 2027-03-19 | vendor governance pages |
| `saas-embedded-ai-and-vendor-terms.md` | 2027-04-04 | vendor defaults |
| `agent-identity-and-delegation.md` | 2027-04-08 | lab claims revalidate 2027-05-09 and 2027-05-10 |
| `ai-apis-and-the-gateway.md` | 2027-04-18 | lab claims revalidate 2027-05-10 |
| `inventory-and-shadow-ai.md` | 2027-05-04 | lab claims revalidate 2027-05-10 |
| `configure-before-you-buy.md` | 2027-05-08 | vendor defaults |
| `ai-use-policy-and-intake.md` | 2027-05-18 | NIST AI RMF update |
| `prompt-capture-and-the-law.md` | 2027-06-03 | statute and regulator guidance |
| `stubs/ai-incident-response.md` | 2027-06-07 | standards |
| `evidence-tiers.md` | 2027-06-17 | repo rule |

The 15 frozen documents are `build-buy-and-the-high-priest.md`, `evaluating-ai-in-the-soc.md`, `fine-tuned-model-is-a-data-store.md`, `frameworks-and-what-they-reach.md`, `incumbent-tool-coverage.md`, `landing-ai-events-in-ocsf.md`, `models-you-hold.md`, `reading-vendor-claims.md`, `tamper-evident-record.md`, `telemetry-is-an-injection-surface.md` and the stubs `agent-builders.md`, `ai-you-ship.md`, `rag-stores.md`, `browser-agents.md` and `meeting-notetakers.md` (the last two added 2026-11-29; the small-org branch asks one question for each, and neither small-org fixture routes to them). Six of the nine ATLAS-pinned documents are among them, so the three-month rule in Decision 11 now binds only the three maintained ones, and a trigger in the tables above that names a frozen document (an ATLAS release reopening `frameworks-and-what-they-reach.md`, for one) is a reason to re-read it on demand rather than a scheduled task. A frozen document rejoins the core when a small-org fixture starts routing to it, which the routing-coverage check will flag, or when the maintainer decides to revalidate it, in which case it gets a `revalidate-by` that fits the window rule and loses the frozen line.

## What this does not mean

A document whose pins are one release behind is not wrong. It is a revalidation task, which is why `check-pins.py` counts lagging documents in the weekly self-test line and fails only when this document is behind the newest known release, since this is the one every review prints. Nor does a trigger firing mean the recommendation it reopens has changed; many ATLAS releases add techniques without touching the claims a given document makes, and the work is a re-read with a date, not a rewrite.

Pinning is also not a substitute for reading. The pins say which version the repo checked; they do not say the repo read every change in it, and a practitioner whose own controls key to a framework ID should run the diff against their own records rather than trust that this repo's revalidation covered their use. The revalidation offsets and the monthly cadence are my judgement about how fast these upstreams have moved in 2026, and if ATLAS settles into a slower cadence or starts shipping tombstones, the three-month offset should lengthen.

## Gaps

- **Gap: ATLAS successor for AML.T0024.002**. The successor (`AML.T0005.001`) is inferred from the v2026.10 definition text because the release notes omit the removal, so any mapping resolved through it is Tier D. **Needs**: MITRE errata or a revoked-by relationship in the STIX bundle (mitre-atlas/atlas-data#33).
- **Gap: OWASP 2025 to 2026 ID mapping**. The repo flags controls keyed to LLM0x:2025 IDs but carries no table from 2025 entries to 2026 entries, and I have not read a published one. **Needs**: a desk pass comparing the two editions entry by entry, or a crosswalk published by the OWASP project.
- **Gap: MCP revision and SDK split beyond one SDK**. The finding that the SDK and the revision move different telemetry facts rests on the Python SDK, one fixture server and one host. **Needs**: a repeat of the same run on the TypeScript SDK, and a gateway arm that reads whether common gateways log `Mcp-Method` and `Mcp-Name` by default.
- **Gap: newest-known versions file**. `check-pins.py --current` compares this document against a hand-written list, so a missed upstream release goes unnoticed until the weekly review. **Needs**: a scheduled probe of each release surface in the pin table that writes the newest-known versions file.
- **Gap: revalidation offsets**. The three-to-eight-month offsets are not measured against how often upstream releases actually reopen a claim. **Needs**: a year of weekly self-test counts of documents behind their pins, set against the claims each release actually changed.

## Notes

- 2026-11-24: an outside review counted 24 of the 31 documents' `revalidate-by` dates inside the five weeks from 2027-02-10 to 2027-03-17, which is the clustering Decision 11 names as the thing that would prove the stagger wrong. A first respread across January to June still left one maintainer revalidating every document, so the dates now follow the maintained and frozen split above: 18 maintained documents at no more than three in any 30 days, each due on or before its earliest measurement-claim date, and 13 frozen documents with no `revalidate-by`. No per-claim `revalidate` date was moved, and none was moved later, since that would extend a measurement nobody re-ran; 16 claims in four maintained documents still fall on 2027-05-09 and 2027-05-10, which their documents' earlier `revalidate-by` dates cover.
- 2026-12-31: the CISA KEV pin and measurement claim moved from catalogVersion `2026.11.27` (1,808 entries) to `2026.12.30` (1,882 entries, released `2026-12-30T15:51:05.4745Z`) after re-querying `known_exploited_vulnerabilities.json` across every cited product keyword (four LiteLLM, five Langflow, one n8n, one MLflow, one Ray, GPUStack `CVE-2026-102895`, MONAI Label `CVE-2026-133968`, zero vLLM/Ollama/Triton/TorchServe/llama.cpp/LM Studio/LMDeploy/PyTorch/Hugging Face/SGLang/NVIDIA). All cited counts held unchanged; `revalidate` moved to `2027-03-30`. No other pin was re-read, so `last-verified` stays `2026-11-10`.
- 2026-12-31 (DR-57 watch notes; pins, Summary and `last-verified` unchanged): (1) **EU AI Act (`32026R1744` & `OJ C/2026/6005`):** all five EUR-Lex endpoints returned HTTP 200 directly; Commission Guidelines `C/2026/6005` were published `2026-11-12` (closing the earlier "whether final guidelines exist was not checked" note); Art. `5(1)(ba)–(bb)`, `5(1a)`, and `5(1b)` took effect `2026-12-02` per Reg. (EU) `2026/1744` Art. `1(7)` and Art. `1(40)(a)`. (2) **OCSF `1.11.0-dev` watch:** release pin stays `1.10.0` (`2d20903`, `2026-11-20T20:28:00Z`); post-`1.10.0` `main` merged `#1858` (`2026-12-14`, `ai_agent` in place of `actor` on API Activity), while `#1856` (open draft superseding `#1754`, `35fc056`), `#1855` (open, `CHANGES_REQUESTED`, `2660240`), and `#1878` (open draft `delegation_management`, `36bdfca`) remain open; `ai_model` still has no weights digest and `dictionary.json` has no taint attribute. (3) **Azure AI Gateway billing watch:** Microsoft's Retail Prices API carries three `$0.0` preview meters (`eastus2`, `swedencentral`, `westcentralus`: `"10k AI Gateway Requests"`, effective `2026-09-01`); paid `$500/mo` and `$20/1M` meters for `eastus` and `westeurope` are **not** yet live and warrant a re-query on or after `2027-01-02` (blog `4572644` footnote describes a subscription-shared 10,000-request cap). (4) **KEV note:** later on `2026-12-31` a `2026.12.31` snapshot (`1,883` entries) published; the frontmatter pin stays `2026.12.30` (`1,882` entries) until the next full keyword re-query.
- 2026-11-27: the ATLAS pin moved to MITRE ATLAS v2026.11 and the KEV pin to catalogVersion 2026.11.27 after both were read at the publisher that day; no other pin was re-read by this edit, so `last-verified` stays 2026-11-10 under this document's own rule, and the Summary sentence giving that date stays as written. `surface-ownability.md` and `decision-sequence.md`, both maintained and ATLAS-pinned, were not re-read and stay pinned at v2026.10; neither they nor `routing.yaml` cite an AML technique or mitigation ID, checked by grep. The ATLAS counts in the new measurement claim were derived twice, once from the STIX bundles and once from the YAML assets, and agree; the replication field stays `none` because both derivations came from the same pass.
- 2026-11-29: the two ATLAS Summary actions now count nine removals in the five releases after v2026.06 (v2026.07 to v2026.11) and ask the diff to compare names and definition text for surviving IDs, and the signal table names a changed name or definition as a trigger; the nine was re-derived on 2026-11-29 from the `stix-atlas.json` release assets of v2026.06 to v2026.11 (three removals at v2026.07, five at v2026.10, one at v2026.11). Both tier labels are unchanged, no routing row moves, and the pins and `last-verified` do not move.
- 2026-11-27: BSI's catalogue entry for BS EN ISO/IEC 42001:2026, published 31 Mar 2026, says "There are no technical differences between BS ISO/IEC 42001:2023 and BS EN ISO/IEC 42001:2026. The 2026 version is the European and UK adoption of the same standard, with no changes to its requirements or guidance," and lists it as "Identical to: ISO/IEC 42001:2023". iso.org is still unread (it returned 403), so the adoption note stays Tier C.
- 2026-11-24: the OCSF pin moved from 1.9.0 to 1.10.0 after the 2026-11-20 release; `check-pins.py` now counts the documents still pinned to 1.9.0 as behind, which is intended, because their claims were read against 1.9.0 and each is a revalidation task rather than an error.
- 2026-11-30: the weekly standing report of 2026-11-23 showed OCSF past its pin and ATLAS at v2026.10, but both pins had already moved on `main` (OCSF on 2026-11-24, ATLAS on 2026-11-27), so neither pin date changes here and the work was the documents behind them. OCSF 1.10.0 was compared attribute by attribute with 1.9.0 at the release commit `2d20903` for every object, profile and class the repo cites: `message_context`, `record_integrity`, `attestation`, `prev_event`, `fingerprint`, `ai_model` and the `api` object are unchanged, the Security Control `action_id` and the `disposition_id` values the repo quotes are unchanged, and the changes in cited files are the ones already recorded (`ai_capability`, `ai_status`, the `delegation` scopes, audience and expiry, `ai_agent.uuid`) plus `digital_signature.value` (#1709), List (5) and a reworded description on API Activity (#1816), `received_time`, `log_facility` and a reworded `total_queued_duration` on `metadata`, and `additional_firewall_rules` with reworded `action`, `disposition` and `firewall_rule` descriptions on the Security Control profile (#1786), none of which reverses a claim; the release changed about 75 objects, profiles and classes in all, and the ones the repo does not cite were not read against it. The three maintained documents still on 1.9.0 (`what-to-log-and-what-it-costs.md`, `telemetry-by-surface.md`, `ai-apis-and-the-gateway.md`) moved to 1.10.0 with dated notes, `decision-sequence.md` moved to ATLAS v2026.11 after a re-read, the frozen `tamper-evident-record.md` and `stubs/agent-builders.md` gained notes without a pin move, and the maintained, ATLAS-pinned `surface-ownability.md` gained a note but stays at v2026.10 because its incident step counts were not recounted, which is owed by its `revalidate-by` of 2027-01-18. The ATLAS removal counts were re-derived the same day from the `stix-atlas.json` assets (3, 0, 0, 5 and 1 for v2026.07 to v2026.11, no `revoked` or `x_mitre_deprecated` flag and no `revoked-by` relationship in any of them), as was the `AML.T0018.000` reuse under the same STIX id. The source probe now treats the OCSF tag `1.10` as the 1.10.0 pin, because it had been reporting the release page as broken (404) and the pin as moved. `last-verified` does not move, since only the ATLAS and OCSF rows were re-read.
- The ATLAS release diff takes `revalidate: never` because it compares two frozen, tagged releases; re-running it on the same assets gives the same counts, and the next release gets its own row rather than an update to this one.
- KEV sits in the pin list so `RELEASES.md` can record which snapshot a release read. Because the catalogue changes several times a week, the newest-known versions file passed to `check-pins.py --current` should not list KEV, or this document would fail between weekly reviews; the weekly review bumps the KEV pin by hand, in every document that pins it and in the same commit, after re-checking the entries those documents cite against the new catalogue version. `last-verified` follows the same logic: it moves when a document's sources are re-read, and an edit that changes a claim without re-reading the rest leaves it where it is and says in the document's Notes what changed and on what date, so the field never claims a verification that did not happen.
- The `replication` values on the measurement claims: the lab row is `same-host` because the run's verifier re-ran all of its cells on the original host (`t8a-mcp-before-after/VERIFICATION.md`); the ATLAS diff and the KEV row are `none` because they are reads of published data, which anyone can repeat but nobody else has.
- ATT&CK's site dates v19.x from 28 April 2026, while the v19.2 STIX tag was cut 2026-08-05; both are right for what they describe, and the pin uses the STIX collection's own version (Tier A).
- The ISO/IEC 42001 row rests on a national standards body's catalogue page because iso.org returned 403; treat the "text unchanged" statement as Tier C until read at the primary.
- The vendor retention windows referenced in the dated table live as default-state rows with their own `last-checked` dates in `telemetry-by-surface.md`, not here, so this document carries no vendor default.
- 2026-11-17: the AI 600-1 and AI 100-2 E2025 pins were added after both were read at the publisher; neither moves a routing row, and the 600-1 pin matches the one `stubs/ai-you-ship.md` already carried.
- 2026-11-22: the NIST paragraph now says three of the six NIST rows pin an absence and names CSF 2.0 with AI 600-1 and AI 100-2 as final publications.
- Judgement marker, 2026-11-10: the monthly reading cadence and the twelve-month build sunset are the maintainer's practice, Tier D, recorded here so a review can print them as such.

## Sources

Tier A
- MITRE ATLAS data releases, v2026.06 to MITRE ATLAS v2026.11, https://github.com/mitre-atlas/atlas-data/releases (v2026.10 released 2026-10-28; `ATLAS-2026.10.yaml` and `stix-atlas.json` read 2026-11-02 and 2026-11-10, and the v2026.10 YAML sha256 prefix `ac41ee9f` confirmed 2026-11-27; v2026.11 published 2026-11-27T18:43Z, release notes, `ATLAS-2026.11.yaml` and `stix-atlas.json` read and diffed 2026-11-27).
- MITRE ATT&CK STIX data, https://github.com/mitre-attack/attack-stix-data (v20.0 2026-10-13; v20.1 collection modified 2026-11-05, commit `f59b03e`), and https://attack.mitre.org/resources/versions/ (read 2026-11-02).
- MITRE D3FEND ontology, https://github.com/d3fend/d3fend-ontology (release 1.6.0, tag `91629ab`; `develop` read 2026-11-02 and 2026-11-05).
- OCSF schema, https://github.com/ocsf/ocsf-schema (1.9.0, 2026-08-03; #1754 read 2026-11-09). Release 1.10.0, https://github.com/ocsf/ocsf-schema/releases/tag/1.10, published 2026-11-20 at commit `2d20903`, release notes read 2026-11-24; the `v1.10.0` tag points at the next commit, `9695d9b`, a post-release version bump to 1.11.0-dev with no schema change, so the pin names `2d20903`; #1754 still open and draft at `08d6f53` on 2026-11-24.
- Model Context Protocol specification, revision 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28 (read 2026-11-09).
- CoSAI secure-ai-tooling, https://github.com/cosai-oasis/secure-ai-tooling (`risk-map/yaml/components.yaml` at `622605a1`, 2026-10-21; head re-checked 2026-11-09).
- NIST CSF 2.0 and quick-start guides, https://csrc.nist.gov/news/2026/two-new-csf-2-0-quick-start-guides (read 2026-11-09).
- NIST IR 8596 initial preliminary draft, https://csrc.nist.gov/pubs/ir/8596/iprd (read 2026-11-09).
- NIST Control Overlays for Securing AI Systems, renamed COSIS, https://csrc.nist.gov/projects/cosais (read 2026-11-09).
- NIST AI Risk Management Framework, https://www.nist.gov/itl/ai-risk-management-framework (read 2026-11-09).
- NIST AI 600-1, Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, July 2024, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf (read 2026-11-17).
- NIST AI 100-2 E2025, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations, March 2025, https://csrc.nist.gov/pubs/ai/100/2/e2025/final (read 2026-11-17), and its successor draft NIST SP 2400-102 E2026 (Initial Public Draft), https://csrc.nist.gov/pubs/sp/2400-102/e2026/ipd (read 2026-11-17).
- Regulation (EU) 2024/1689, consolidated text CELEX 02024R1689-20260727, https://eur-lex.europa.eu/eli/reg/2024/1689 (read 2026-11-09), and Regulation (EU) 2026/1744 of 8 July 2026 (OJ L, 2026/1744, 24.7.2026), https://publications.europa.eu/resource/celex/32026R1744, read 2026-11-24 at the Publications Office together with the consolidated text, because EUR-Lex returned an empty page to the fetcher; the three dated AI Act rows cite the articles read that day.
- CISA Known Exploited Vulnerabilities catalog, https://www.cisa.gov/known-exploited-vulnerabilities-catalog (`kev.json` catalogVersion 2026.11.09; catalogVersion 2026.11.27, released 2026-11-27T18:03Z, 1,808 entries, read 2026-11-27 at https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json).

Tier B
- atlas-d3fend-crosswalk, `VERSION-DIFF-2026-11.md` and `scripts/01_diff_atlas_releases.py`, https://github.com/flying-coyote/atlas-d3fend-crosswalk (commit `66b7726`; own derivation over the Tier A MITRE data above).
- sdw-lab-benchmarks@91e44df (lab master), `t8a-mcp-before-after/RESULTS.md` and `VERIFICATION.md`, https://github.com/flying-coyote/sdw-lab-benchmarks/tree/91e44df/t8a-mcp-before-after (run 2026-11-10).
- mitre-atlas/atlas-data#33, https://github.com/mitre-atlas/atlas-data/issues/33 (opened 2026-11-02; state not checked for this document).
- OWASP Top 10 for LLM Applications 2026, https://genai.owasp.org/llm-top-10/ (project page for the list; 2026 edition published 2026-08-03).
- OWASP Top 10 for Agentic Applications for 2026, https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ (2025-12-09).
- CSA AI Controls Matrix v1.1, https://cloudsecurityalliance.org/artifacts/ai-controls-matrix-v1-1 (2026-06-22).
- AIUC-1 changelog, https://standard.aiuc-1.com/changelog/ (2026-10-15 release).
- BerriAI LiteLLM security advisory GHSA-wxxx-gvqv-xp7p (CVE-2026-40217), https://github.com/BerriAI/litellm/security/advisories/GHSA-wxxx-gvqv-xp7p (vendor advisory, published in the repository 2026-05-07 and in the GitHub Advisory Database 2026-05-11; affected >= 1.81.8 and < 1.83.10; read via the GitHub advisory API 2026-11-27 and re-read 2026-11-29).
- European Commission, Code of Practice on Transparency of AI-generated Content, policy page and timeline, https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content (regulator guidance; read 2026-11-27; the Code's text not read).

Tier C
- EVS catalogue entry for EN ISO/IEC 42001:2026, https://www.evs.ee/en/evs-en-iso-iec-42001-2026 (read 2026-11-09; used only because iso.org returned 403).
- BSI Knowledge catalogue entry for BS EN ISO/IEC 42001:2026, https://knowledge.bsigroup.com/products/information-technology-artificial-intelligence-management-system-1 (published 31 Mar 2026; read 2026-11-27; used only because iso.org returned 403).
