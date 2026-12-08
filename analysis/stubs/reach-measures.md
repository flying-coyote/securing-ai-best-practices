---
evidence-tier: D
convergence: single-source
applies-to-signals: [reach-measures-absent]
surfaces: []
pins:
  - "CoSAI secure-ai-tooling 622605a1"
summary-section: "Summary for the review"
last-verified: 2026-12-08
maintenance: frozen
status: EMERGING
---

# Reach measures: tool reach, agent reach and gateway reach (declared gap)

Evidence tier: D, outside feedback dated 2026-12-08 turned into definitions; this repo has measured none of it. The one external term it uses, the lethal trifecta, is a practitioner's (Tier C, read 2026-12-08).

## Summary for the review

Frozen reference: not revalidated since 2026-12-08. This document is outside the maintained core (`analysis/revalidation-and-pins.md`, "Maintained and frozen documents"), so the weekly review does not re-check it; read its thresholds as of that date.

This document is a stub: three questions usually follow "what do we have", namely what the AI can reach, what agents can do unattended, and how much AI traffic passes a choke point, and this repo has no measurement of any of them. The definitions below come from outside feedback and are an author's judgement, so use them to organize the counting an organization already can do and treat the numbers as its own. The coverage rows these views would join to are in `analysis/coverage-model.md`.

- Draw tool reach as flows from tool type to the resource it reaches, one flow per tool type (remote or local MCP server, skill, plugin, desktop or browser extension, consent app, built-in shell, web or file tool), widths in people, and draw a link dashed where no telemetry source covers it so it is not read as zero. Effort M. Tier D.
- Count agent reach in agents, never people, by how many of the three legs each agent has (private data, untrusted input, outbound channel), from its configuration, and withhold any count under 5. Effort M. Tier D for the method; Tier C for the trifecta term.
- Score gateway routability per link as 1 (routable by configuration), d (plausible but undocumented) or 0 (bypass, such as a desktop client with a hard-coded endpoint or a SaaS-embedded feature), and say which unit the width is. Effort M. Tier D.

## Why this matters

An agent registry is a floor and not a census, since agents built in other tools, local agents and API-built agents are often missing from it, so "not recorded" must never be read as "no leg". The same holds for traffic: agents and SaaS-embedded AI often call models from vendor infrastructure a gateway never sees, and a gateway design covering org-built apps only should say so on its own chart.

## What the definitions are

- Tool reach: a three-column flow of system, tool type and reachable resource (mail and files, code repositories, SaaS apps, local shell and file system, web, other or unknown). An MCP server maps to a resource from its tool list, not from its name.
- Agent reach: the three legs are the ones Simon Willison calls the lethal trifecta, access to private data, exposure to untrusted content and the ability to communicate externally, whose combination in one agent lets hidden instructions expose the data (Tier C, practitioner blog, read 2026-12-08). The leg tests, each from configuration evidence, are connectors or knowledge sources for private data, web search, inbound mail, public chat or file upload for untrusted input, and send mail, HTTP or webhook actions or posting for the outbound channel.
- Gateway reach: surface to system to gateway to model serving, with a selector for today's routing and each candidate design, and systems with no measurement drawn at a nominal width, hatched and labelled as such.

## What this does not mean

An agent with all three legs is not compromised, and an agent with fewer is not safe; the count says where steering by untrusted input could end in disclosure, not that it has. A routable link is not a routed one.

## Gaps

- **Gap: no measurement of any reach**. This repo has counted no tool, agent or gateway reach in any organization, and the leg tests have never been run against a real registry. **Needs**: one anonymized pilot reporting where a registry export disagreed with a second source, with each count's window, source and completeness.
- **Gap: unit and threshold choices**. The under-5 withholding rule and the choice of people, tokens or lines of code as gateway width are author judgement. **Needs**: a review by a practitioner who has published such counts, and the choice stated per chart.
- **Gap: source exports unread**. The admin exports, consent logs and extension inventories the flows need were not read at their vendors for this stub. **Needs**: each export's fields and completeness read and dated per platform.

## Sources

Tier C:

- Simon Willison, "The lethal trifecta for AI agents", 2025-06-16, https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/, read 2026-12-08. Practitioner blog; used only for the term and its three legs.

Tier D:

- Outside feedback on making the coverage analysis rebuildable, dated 2026-12-08, sections 4.7 to 4.9.
