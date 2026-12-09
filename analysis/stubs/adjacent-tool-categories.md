---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [coverage-view-absent]
surfaces: []
pins:
  - "Vendor documentation for eleven adjacent tool categories as read 2026-12-08"
summary-section: "Summary for the review"
last-verified: 2026-12-08
maintenance: frozen
status: EMERGING
---

# Adjacent tool categories: what else teams run that sees AI use (declared gap)

Evidence tier: Mixed. Tier B for what each feature does, read at the vendor's own documentation on 2026-12-08; Tier D for where each category belongs in the grid, which is the author's judgement after one adversarial review. Nothing here is graded against the 42 components.

## Summary for the review

Frozen reference: not revalidated since 2026-12-08. This document is outside the maintained core (`analysis/revalidation-and-pins.md`, "Maintained and frozen documents"), so the weekly review does not re-check it.

This document is a stub: the fourteen categories in `analysis/incumbent-tool-coverage.md` leave out tools many teams already run that now carry AI visibility or control features, so an organization filling in its own rows (`analysis/coverage-model.md`) will meet tools the grid does not name. Eleven such categories were proposed by one research pass (ten) and a follow-up read (one), checked at the vendors' documentation and then argued against by an adversarial pass. The outcome is that none of the eleven becomes a fifteenth graded category; seven fold into an existing category as a deployment condition, and four are better recorded in the organization's own rows than in the reference grid.

- When an organization holds one of the seven folded tools, record it as a row under the existing category named below and note the condition, since grading it separately would count the same visibility twice. Effort S. Tier D.
- Record SaaS admin consoles and source-control platform policy as configuration-review rows, and LLM observability and SaaS-management discovery as telemetry sources, because each covers only the vendor's own AI, the organization's own applications, or the apps its connected signals can see. Effort S. Tier D.
- Grading any of the eleven against the components waits on the same method the fourteen used. Effort M. Tier D.

## Why this matters

A team asked "what sees AI use here" answers with the tools it already pays for, and several of the eleven (DNS filtering, an NGFW, a repository manager, an APM agent) are more widely deployed than the AI-specific products in the grid. Leaving them out understates what a team holds; adding them as separate graded categories overstates it, because most are a layer or a licence tier of a category already graded.

## Where each category lands

| Proposed category | Feature confirmed at the vendor (2026-12-08) | Limit the vendor's page states | Lands as |
|---|---|---|---|
| Protective DNS | Cloudflare Gateway: an Artificial Intelligence domain category usable in DNS and HTTP policies. Infoblox Threat Defense: application filters that tell consumer from enterprise versions of some generative AI apps (release note 2024-11-22). Cisco Umbrella: a Generative AI application category "introduced to tackle usage discovery and prevention", selectable as a Real-Time DLP destination among 38 application categories | Domain-level only; Infoblox's consumer/enterprise split is under Threat Defense Advanced; Umbrella's inbound scanning of AI responses is "currently only available for ChatGPT (both chatbot and API)" | Folded into SSE, CASB and SWG |
| NGFW with application identification | Palo Alto: App-IDs for GenAI apps tagged Sanctioned, Tolerated or Unsanctioned and blocked by policy rule. FortiGate 8.0.3: a Generative AI application-control category using deep packet inspection | Palo Alto needs Strata Logging Service plus AI Access Security or a CASB licence; prompt content needs TLS inspection | Folded into SSE, CASB and SWG |
| SSPM | Netskope: Copilot onboarding inventories Graph connectors and Copilot Studio agents. Palo Alto SaaS Security: Copilot onboarding | Palo Alto's page says it "does not support scans for Microsoft 365 Copilot"; values are entered by hand. Configuration data only | Folded into SSE, CASB and SWG |
| ITDR for agent identities | Entra ID Protection: risky-agent detections and Conditional Access blocking of risky agents. Okta Identity Threat Protection: continuous session risk evaluation and Universal Logout | Entra covers only agents with Entra Agent ID identities, says detections are offline at present and that a Microsoft Agent 365 licence will be required | Folded into IAM, IGA and PAM |
| Data catalogue and lakehouse governance | Databricks: Unity Catalog functions exposed as MCP tools under Unity Catalog permissions. Snowflake: the `CORTEX_USER` database role gates Cortex AI functions. Purview: Copilot honours the EXTRACT and VIEW usage rights | Databricks MCP is Public Preview; `CORTEX_USER` is granted to PUBLIC by default; Purview audit captures search activity, not prompt text | Folded into CNAPP, CSPM and DSPM |
| SAST with AI features | SonarQube 2025.6: admins mark projects "AI Code Assured" for dedicated quality gates. Checkmarx: an LLM risks scanner over source and binary model artifacts. Semgrep: hybrid static and LLM detection of authorization flaws | Sonar's marking is manual, not detection of AI-written code; Semgrep's AI detection runs on full scans only and is non-deterministic | Folded into SCA and SBOM |
| Artifact repositories proxying Hugging Face | JFrog Artifactory, Sonatype Nexus and Cloudsmith each proxy and cache Hugging Face models | Only downloads that go through the proxy are seen; none of the three pages shows blocking of a malicious model | Folded into SCA and SBOM |
| SaaS-native admin consoles | Microsoft 365 admin center: enable, disable, assign, block or remove agents. Google Workspace: Gemini features on or off per organizational unit or group. Atlassian: Rovo on or off per app | Each covers only its own vendor's AI; Google lists Enterprise and Education editions | Configuration-review rows |
| Source-control and CI/CD platform policy | GitHub: an enterprise and organization policy deciding whether MCP servers run in Copilot clients. GitLab: Duo on or off by instance, group and project. JetBrains IDE Services: profiles decide whether AI Enterprise is available | GitHub's custom MCP registry is public preview and can be bypassed by editing config files; GitLab says Duo is on by default | Configuration-review rows |
| LLM observability in APM | Datadog LLM Observability: agent and tool-call traces, sensitive-data scanning and prompt-injection evaluations. Dynatrace: OpenTelemetry GenAI semantic conventions | First-party applications only; observability does not block; Dynatrace is retiring its evaluations tab | Telemetry source |
| SaaS management and spend discovery | Zluri: discovers applications from SSO providers, finance transactions, browser agents, MDM, desktop agents and direct integrations; the browser agent identifies SaaS web apps from the URLs and titles of open tabs. Torii (product page, Tier C): says its discovery covers IdP and SSO, finance and expense data, and a browser extension | Zluri: "Zluri does not add applications discovered from transactions or contracts alone to the application inventory"; the finance source is "disabled by default"; the browser agent "does not read browser cookies, history, or webpage content". Torii's page lists "OAuth grants" as a signal without saying how it works. Neither page says how AI apps are told apart from other SaaS | Telemetry source |

AppOmni and CrowdStrike were read only on marketing pages, which are Tier C, and Torii's discovery signals are from its marketing pages for the same reason.

## What this does not mean

A folded category does not raise the grade of the category it joins. The fourteen grades rest on the documentation read on 2026-11-09 and 2026-11-10, and a fold only says where to record a tool and which condition to note. The table also says nothing about how well any feature works, which is Tier C wherever a vendor says it.

## Gaps

- **Gap: the eleven are not graded against the components**. **Needs**: the per-component read the fourteen had, starting with protective DNS and the NGFW because they are the most widely deployed.
- **Gap: AI governance and model-risk platforms were proposed as a missing category and not read**. **Needs**: the category read at a vendor's documentation before it is placed.
- **Out of scope: AI red-teaming and continuous adversarial testing**. It tests a system and does not see use, so it sits outside this grid.

## Sources

Tier B, for what each feature does (vendor documentation read 2026-12-08; listed in `SOURCES.md` under vendor and open-source tool documentation):

- Cloudflare One domain categories; Infoblox Threat Defense release notes; Palo Alto Networks AI Access Security (tag GenAI apps) and SaaS Security SSPM (onboard Microsoft 365 Copilot); Fortinet FortiGate 8.0.3 administration guide, AI protection; Netskope, onboard Microsoft Copilot; Microsoft Entra ID Protection risky agents, Microsoft 365 admin center agent management, Purview considerations for Microsoft 365 Copilot; Okta Identity Threat Protection FAQ; Cisco Umbrella generative AI DLP and content control articles; Zluri help center application discovery and browser agents; Databricks Unity Catalog functions as MCP tools; Snowflake database roles; SonarQube Server 2025.6 AI Code Assurance; Checkmarx LLM risks scanner; Semgrep AI-powered detection; JFrog, Sonatype and Cloudsmith Hugging Face repositories; Google Workspace Gemini access; Atlassian Rovo access; GitHub Copilot MCP management; GitLab Duo on and off; JetBrains IDE Services AI Enterprise; Datadog LLM Observability; Dynatrace AI observability.

Tier C, bias flagged: AppOmni agent inventory and CrowdStrike ITDR product pages, and the Torii SaaS management product page (marketing).

Tier D:

- The fold and placement decisions, the author's judgement after one research pass and one adversarial pass by a general-purpose model on 2026-12-08, neither of which is a citation.
