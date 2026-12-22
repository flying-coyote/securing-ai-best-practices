# Open problems and what to watch

This is the list of unsolved or weakly evidenced problems in securing the AI an organization rents or runs, written as of 2026-12-11. Each document's `Gap:` lines say what that one document does not know, and `scripts/list-declared-gaps.py` lists them all, but nothing there says which problems the field has not solved, so a reader had to infer the field's open questions from a count of per-document gaps. This file does that sorting, one entry per problem: what the problem is, the best answer I can source today, the signals worth watching, and whether the repo tracks it or still needs a routine to.

Every factual statement here points at the repo document that carries it, and those documents cite their primaries with the date they were read. I did not re-read those primaries when writing this file, so the dates in the cited documents are the currency of each claim, and anything marked as my reading is Tier D under `CONTRIBUTING.md`. Tracking today means what is on disk: `analysis/revalidation-and-pins.md` lines 132 to 145 list the triggers a sweep reads by hand and say at line 119 that "the repo does not watch them by feed", step 5 of `.claude/commands/maintenance/weekly-review.md` (line 113) reads the coding-agent and MCP SDK advisory lists and the KEV feed, and step 10 enumerates declared gaps without acting on them. Where I write "nothing", I searched the repo for the topic and found no feed, routine or watch row for it.

## Summary of where tracking stands

| Problem | On a list today | Tracked by | Needs a routine |
|---|---|---|---|
| Prompt injection | Prose in `reading-vendor-claims.md`; ATLAS and NIST rows in the trigger table | Pins and KEV only, by hand | Yes |
| Hook and guardrail policy | Gaps in `coding-agent-hooks-and-policy.md`; trigger row 142 | Weekly-review step 5, advisories only | Partly |
| Vetting skills, plugins and connectors | One advisory row; no gap for skills or connectors | Nothing | Yes |
| Tool-description drift | Gaps in `mcp-servers-and-manifest-drift.md`; trigger row 135 | Hand sweep of MCP revisions | Partly |
| Honeypots and deception | One section; no gap declared | Nothing | Yes |
| Agent identity and delegation | Nine gaps | Nothing | Light |
| Agent memory and transcript poisoning | Gap in `landing-ai-events-in-ocsf.md`; trigger row 134 | OCSF release, by hand | Light |
| Sandbox escape and egress | Scattered advisories | Weekly-review step 5 | Partly |
| Model and artifact provenance | Gaps in `models-you-hold.md` | Trigger row 134 for the weights digest only | Light |
| Evaluation gaming and detector claims | Gaps in `evaluating-ai-in-the-soc.md` | Nothing | Yes |
| Agents in CI and browser agents | a CI section in the hooks document with no routing signal; a browser stub | Nothing | Yes |
| Injection through security telemetry | Eight gaps | Nothing | Light |

## Prompt injection

- **Problem**: A model has no internal boundary between data and instruction, so text an agent reads can steer it, and the classifiers sold to stop that are trained against yesterday's attacks.
- **Best answer now**: No detector is a boundary. Nasr, Carlini and colleagues bypassed 12 recent defenses with tuned adaptive attacks, above 90 percent success for most of them where most had reported near-zero (Tier A, USENIX Security 2026, arXiv 2510.09023, affiliation flagged), and the UK NCSC tells buyers to be wary of any product that claims to "stop" it (Tier B, NCSC, 2025-12-08), both as read in `analysis/reading-vendor-claims.md:65`. What works is limiting what a confused model can do, since tool filtering cut targeted attack success to single digits on AgentDojo while failing in 17 percent of cases where the tools a task needs also suffice for the attack (Tier A, NeurIPS 2024, same line). The practice order is in `analysis/decision-sequence.md:154` and `analysis/reading-vendor-claims.md:54`. A capability budget helps decide where to spend that limiting: Meta's Agents Rule of Two says an agent should hold no more than two of three properties in one session, [A] processing untrusted input, [B] access to sensitive systems or private data, and [C] the ability to change state or communicate externally, and that a task needing all three should not run autonomously without human oversight (Tier B, vendor blog, https://ai.meta.com/blog/practical-ai-agent-security/, 2025-10-31, read 2026-12-21; it is a design heuristic that nobody has measured here). `analysis/telemetry-is-an-injection-surface.md:78` attributes the phrase to OWASP LLM01:2026, and the LLM01 page I read on 2026-12-21 did not contain it, so treat that attribution as unverified until the 2026 guide is read.
- **Watch**: adaptive-attack results at USENIX Security, NAACL, EMNLP and LLMSec; the AgentDojo and LLMail-Inject benchmarks named at `reading-vendor-claims.md:65`; MITRE ATLAS AML.T0051 and its mitigations (the ATLAS row at `revalidation-and-pins.md:132`); NIST SP 2400-102 going final as the successor to AI 100-2 E2025 (row 137); OWASP's LLM and agentic Top 10 lists; vendor CVEs where injection reached exfiltration, such as EchoLeak, CVE-2025-32711 (`analysis/stubs/assistant-oversharing.md:50`).
- **Tracking**: pins and KEV only, read by hand. A monthly sweep item that lists new adaptive-attack papers and new injection CVEs in rented assistants would close most of the gap, so I would add one.

## Hook and guardrail policy enforcement

- **Problem**: Coding agents enforce policy through hooks, permission rules and managed settings, and whether those fail open, can be bypassed by command shape, or are even honoured differs per product and per release.
- **Best answer now**: Put locks in the admin-owned tier, keep credentials out of the session, and treat a per-command hook as a tripwire rather than the boundary when the harness has one shell tool (`analysis/coding-agent-hooks-and-policy.md:118-130`, Tier B for the documented defaults and Tier D for the reading). The document declares seven gaps at lines 161 to 167, among them fail-open under latency, prefix-parser divergence and unmeasured managed tiers, so the evidence for the defaults is documentation and one Claude Code lab run (T9), not a cross-product measurement.
- **Watch**: coding-agent changelogs and security advisories (Claude Code GHSA-gfvf-j8jh-jxxw and GHSA-pq7j-f95f-qfcv are the two the document reads); Cursor, Copilot CLI, Gemini CLI and Codex release notes for lock and precedence changes (trigger row 142); the Freehand preprint, arXiv 2612.02442, and whatever follows it on harness-level enforcement.
- **Tracking**: weekly-review step 5 reads advisories, and trigger row 142 covers minor-version changes by hand. A changelog diff for the four named products would make row 142 a feed instead of a memory.

## Vetting skills, plugins and connectors

- **Problem**: A skill, plugin or connector is text and code an agent runs with the user's reach, and no accepted automated test says one is safe before install.
- **Best answer now**: Treat each as a supply-chain item, with an admin-owned allowlist, exact pins and a read of the text, and expect the marketplace itself to be a risk, since the Claude Code advisory GHSA-pq7j-f95f-qfcv shows a SHA-pinned marketplace install fetching the attacker's branch before 2.1.179 (Tier B, `coding-agent-hooks-and-policy.md:88`). The wider evidence sits in the sibling repository: Snyk's ToxicSkills scan reports 534 of 3,984 skills with at least one critical issue and 76 confirmed malicious payloads (Tier B, vendor research with self-tuned detectors, bias flagged), as recorded in claude-code-project-best-practices `analysis/ai-tool-vetting.md`. This repo declares no gap for skills or connectors (`coding-agent-hooks-and-policy.md` gained a vetting section from Claude Code's plugin security page on 2026-12-21), and `mcp-servers-and-manifest-drift.md:165` is the only skill-text gap. OWASP ASI04, Agentic Supply Chain Vulnerabilities, is the framework entry (`mcp-servers-and-manifest-drift.md:231`).
- **Watch**: OWASP ASI04 and the MCP Top 10, which was in beta at the repo's last read (`mcp-servers-and-manifest-drift.md:235`); the Snyk, OSV and GitHub advisory feeds for malicious packages, as in the postmark-mcp record (`VERIFICATION-LOG.md:217`); a published scanner benchmark for skills, which I have not found, and any claim of one is a vendor claim until it names an adaptive arm (`reading-vendor-claims.md:84`).
- **Tracking**: nothing. This needs a routine, and it should start by adding a declared gap here so the weekly review lists it.

## Tool-description drift and rug pulls

- **Problem**: An approved MCP server can change what its tools claim to do after approval, or answer a snapshotter differently from the agent.
- **Best answer now**: Allowlist on a key a user cannot rename, snapshot `tools/list` with canonical serialization, diff over time and send changes to review, and take the snapshot with the client identity the agent uses (`mcp-servers-and-manifest-drift.md:52-64`, Tier B for mechanism and D for the practice). Nine gaps follow at lines 157 to 165, including cloaking servers, annotation flips such as `readOnlyHint`, and the 2026-07-28 revision, so the detection rate on real drift is unmeasured.
- **Watch**: MCP specification revisions and SDK majors (trigger row 135); MCP SDK advisories such as GHSA-rvq5-wwqv-78pq (`mcp-servers-and-manifest-drift.md:219`); servers that ship skills over MCP, which Anthropic announced on 2026-11-24 (line 222).
- **Tracking**: row 135 and step 5, by hand. A re-run of the drift bench on a server implementing the 2026-07-28 revision is the dated task.

## Honeypots and deception for agents

- **Problem**: A planted credential or decoy could catch an agent that has been steered, but the repo has one vendor result and no way to tell whether it holds against a child process or an adaptive agent.
- **Best answer now**: Plant a private, revocable honeytoken string and test that reading it from a spawned shell fires a hook or alert. Anthropic's research reports that 1,209 of 1,294 recorded sandbox escapes (93%) would have been stopped by a honeytoken, which is a replay of recorded sessions against deliberately weakened sandboxes (Tier C, vendor's own evaluation), and my reading that a child process outside the model's context is a plausible miss is Tier D (`coding-agent-hooks-and-policy.md:149`). Permiso's 2024 honeypot report is the other source, and it is about attackers abusing exposed model access, not about agents (`what-to-log-and-what-it-costs.md:87`, Tier B).
- **Watch**: the Anthropic honeytokens research page, `https://www.anthropic.com/research/honeytokens`; deception work in MITRE's catalogues, which I have not surveyed for AI-specific entries and name here as a place to look; independent replications, of which I know none.
- **Tracking**: nothing, and no gap is declared. I would declare one for "honeytoken efficacy outside the vendor's replay" and add the Anthropic page to a quarterly read.

## Agent identity and delegation

- **Problem**: When agents call agents, the record often cannot say which user, agent, tool and scope produced an action.
- **Best answer now**: Log the subject token's id beside the IdP event and verify the join, because on Keycloak 26.8.1 the delegation preview kept the actor in the token but dropped `sid` from 9 of 9 delegated tokens (Tier B, lab run T7, one host; `analysis/agent-identity-and-delegation.md:35,70`). RFC 8693 allows nested `act` claims of any depth (line 80). Nine gaps at lines 154 to 162 include a second IdP, revocation latency and requested versus granted scope.
- **Watch**: RFC 8693 and RFC 9700 successors, IdP release notes for Entra, Okta and Auth0 token exchange, and OCSF #1754 (trigger row 134).
- **Tracking**: nothing beyond row 134. A light quarterly read is enough.

## Agent memory and transcript poisoning

- **Problem**: Hostile text that lands in persistent memory or a model-editable transcript can steer later sessions, and the record has nowhere to put it.
- **Best answer now**: Preserve memory, vector-store state and the tool-call record before containment wipes them (`analysis/stubs/ai-incident-response.md:32`, Tier A for the practice's source), and accept that OCSF has no agent-memory object, so poisoning has nowhere to land (`landing-ai-events-in-ocsf.md:181`). My reading of the Freehand transcript as a persistence path is Tier D (`coding-agent-hooks-and-policy.md:129`).
- **Watch**: the OCSF AI Agent Activity class (#1754) and any memory object; OWASP agentic entries on memory; ATLAS technique additions.
- **Tracking**: trigger row 134, by hand. Light.

## Sandbox escape and egress containment

- **Problem**: A guardrail or agent runtime that executes code can itself be the escape, and egress is the usual last control.
- **Best answer now**: Enforce below the command text, in the VM or container, the sandbox and session credentials (`coding-agent-hooks-and-policy.md:122`, Tier B quoting the Freehand authors). A concrete case is LiteLLM CVE-2026-40217, a sandbox escape in a custom-code guardrail, with the workaround of blocking `POST /guardrails/test_custom_code` at the proxy (`ai-apis-and-the-gateway.md:189`, `VERIFICATION-LOG.md:199`). Typed egress in practice is a declared gap (`ai-apis-and-the-gateway.md:150`).
- **Watch**: KEV entries for gateways and inference engines (trigger row 140); advisories for LiteLLM, Ollama, vLLM and the coding agents.
- **Tracking**: weekly-review step 5 covers advisories and KEV. It needs only a named product list kept current.

## Model and artifact provenance

- **Problem**: Model files have no standard identifier a scanner can match, and signing proves who published, not that the weights are safe.
- **Best answer now**: Pull through a private mirror, record a hash and verify a signature where one exists, since in lab run R4 no model component got a CPE, Syft's model components carry no PURL, and ai-bom's PURLs put a weights file in the PyPI namespace (Tier B, `models-you-hold.md:58,74`). Signing and attestation in practice is a declared gap (line 152).
- **Watch**: whether `ai_model` in OCSF gains a weights digest (trigger row 134); Sigstore model-transparency releases; any SBOM tool that adds model PURLs or CPEs.
- **Tracking**: row 134 only. Light.

## Evaluation gaming and detector claims

- **Problem**: Tests of AI security tools, and of AI analysts, can be gamed, can leak their own answers, and can fail to transfer across models.
- **Best answer now**: Give every detector, guardrail or gate a positive control, a negative control and both error directions, and keep rubrics and gold answers out of prompts and skills, because Dan Dye of Google Cloud Security reported that improvements from evolving a SOC agent's skills vanished on a different model and that embedded rubrics gave the model the answer (Tier B, conference talk, `evaluating-ai-in-the-soc.md:53,80`). Six gaps at lines 156 to 161 include cost per correct triage and detection over real agent telemetry.
- **Watch**: the [un]prompted conference agendas (the repo read the 2026-10 agenda), OpenSec, and adaptive-evaluation papers, plus a model change behind any evaluated system (trigger row 144).
- **Tracking**: nothing for the field, only the trigger for the repo's own runs. This needs a routine.

## Agents in CI pipelines and browser agents

- **Problem**: Agents that read issue text in CI, or act inside a browser, run on attacker-authored content with real credentials, and the repo's review reaches CI only if it already routes to the hooks document.
- **Best answer now**: Scope the workflow token, use OIDC rather than stored cloud keys, and run a planted-canary test (`coding-agent-hooks-and-policy.md:145-147`, Tier B for GitHub's documentation, Tier D for the test). The research on failures is a vendor blog, Aikido's PromptPwnd of 2025-12-04 (Tier C, line 217). The browser surface has a declared-gap stub (`analysis/stubs/browser-agents.md:51`), and the README now says CI has a section in `coding-agent-hooks-and-policy.md` but no routing signal of its own (README.md:25; corrected 2026-12-21, since the section has existed since 2026-12-07).
- **Watch**: GitHub Actions and Copilot cloud agent documentation changes, the Claude Code GitHub Action's stated sanitizer limits, and advisories for agent actions.
- **Tracking**: nothing. Needs a routine and a routing signal for CI.

## Injection through security telemetry

- **Problem**: Attacker-controlled fields in logs reach SOC agents, and OCSF cannot mark which fields are adversary-controllable.
- **Best answer now**: Quote or strip untrusted fields and test it, noting the lab result that one small model was exposed in 15 of 15 planted hunts while compliance was measured only at N of 3 per cell (Tier B, `telemetry-is-an-injection-surface.md:106,140`). Eight gaps follow at lines 140 to 147, including detectors on event rows, verdict steering and a sanitizer regression corpus.
- **Watch**: OCSF releases that add field-level provenance (the 1.10.0 attribute list was checked at the release commit `2d20903`, line 144), and any study of injection detectors on event rows.
- **Tracking**: row 134 only. Light.

## Topics with no document, or a stub only

Added 2026-12-21 from an external practitioner review, checked against `analysis/` and `analysis/stubs/` by grep that day (Tier D, my reading of what the repo covers). Each line is a topic a security team will be asked about, with what the repo holds now.

- **Stub only, no researched treatment**: assistant oversharing (`analysis/stubs/assistant-oversharing.md`), RAG and vector stores (`analysis/stubs/rag-stores.md`), agent builders (`analysis/stubs/agent-builders.md`) and AI incident response (`analysis/stubs/ai-incident-response.md`, now also a step in the first 90 days of `decision-sequence.md`). These are not missing; they are short documents that name the standard to read meanwhile.
- **Nothing found by grep**: SSRF from tool calls, as a class and not as the one MCP library case in `mcp-servers-and-manifest-drift.md`; red teaming as a standing program, since the word appears only in passing in two documents; deepfake and voice-clone fraud against staff; contract clauses on model-change notice and exit, beyond the sub-processor notice in `saas-embedded-ai-and-vendor-terms.md`; and continuity when a provider retires a model.
- **Touched in one place only**: egress from tool calls (gateway egress in `ai-apis-and-the-gateway.md`, sandbox escape above); cross-border inference routing (a residency check in `rent-or-own-sized-to-the-org.md`); staff AI training and EU AI Act literacy (the intake policy document, in passing); computer-use agents (named as a surface with no rows in `coverage-model.md`).

Each needs a researched primary read before it becomes a document, and none has a routing signal.

## How this file stays current

I have not added a feed or a cron prompt, because standing a routine up is a maintainer decision (Decision 9 in `DECISIONS.md` has the weekly review file no new issues, and step 5 only reads and records). The cheapest change is to extend weekly-review step 5 with the product list above and to add a quarterly read of the "Watch" lines here, with each read dated in this file. Where a problem needs a routine and the repo would be the wrong home, the hub's signal radar and the literature review carry no prompt-injection or guardrail topic today, so a routine there would be new.
