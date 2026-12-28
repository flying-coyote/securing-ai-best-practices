---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [ai-tool-intake-absent, incumbent-inventory-absent]
surfaces: [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]
pins:
  - "CoSAI secure-ai-tooling 622605a1"
  - "CISA AA23-278A 2023-10-05"
  - "CISA BOD 25-01 2024-12-17"
summary-section: "Summary for the review"
last-verified: 2026-11-10
revalidate-by: 2027-05-08
maintenance: maintained
status: EMERGING
---

# Configure before you buy: entitled, available, enabled, and the five-state audit

Evidence tier: Mixed. Tier A for the peer-reviewed work on configuration error, ineffective deployment and alarm quality; Tier B for agency guidance (NSA and CISA, CISA BOD 25-01, CIS) and for vendor documentation of what a feature does and its default; Tier C, bias flagged, for every vendor-published study of configuration debt or unused licences; Tier D for the five-state scoring rule, the decision order and the 80 to 90 percent configure-first view, which is the author's practitioner judgement and is not measured anywhere.

## Summary for the review

Before an organization buys anything for AI security, it should find out what it already pays for that would see its AI use if someone turned it on, scoped it, exported it and gave it an owner, because the public record says the normal state of an owned control is default and unconfigured, and a new product bought into that habit tends to join it.

- Build a per-platform-family list of the AI governance features the organization is entitled to, which are available at its licence tier (GA or preview, with the date read), and which are enabled in its own tenant, read from the licence portal and the admin console rather than from memory. Effort M. Tier B for the agency precedent; Tier D for the three-column shape.
- Audit each enabled feature through five states (enabled, scoped, exported, alerted, owned) and grade it at the highest state where every earlier state is a yes. Effort M. Tier A for why scope and alert tuning fail on their own; Tier B for ownership, whose sources report operators' perceived causes and were read through a summary and an abstract; Tier D for the scoring rule.
- Turn on now the audit and metadata records the AI platforms ship switched off, and export each record to a store the organization owns before the vendor's retention window closes. Effort S per feature. Tier B (vendor documentation; see the default-state table, as of 2026-11-09).
- Leave the content channels (prompt and response text) off until the capture-tier decision in [prompt-capture-and-the-law.md](prompt-capture-and-the-law.md) is made, then turn on only the tier it allows. Effort M. Tier D for the gate; not legal advice.
- For a small or mid-sized organization, aim for enabled, scoped and exported with a named owner who reviews it quarterly, keep "alerted" for the few records that matter most, and record "accepted" as a disposition when a gap is a deliberate choice, which lets such a feature grade as documented with the acceptance printed. Effort S. Tier D.
- Decide in the order turn on, evaluate, buy, build, and before any build past the thin layer require one of two preconditions: a review body that can decline it, or a core platform the organization has already accepted long-term lock-in to. Effort S to decide. Tier D.
- Make the AI tool intake path run this check, so a request for a new tool first asks whether an owned feature already reaches the need. Effort S. Tier D.

## Why this matters

The question "what should we buy for AI security" has a prior question that many teams skip, which is what the platforms they already license now do for AI. Over 2025 and 2026 the suites, identity providers, clouds, endpoint agents, code platforms and SSE products shipped AI-specific features such as AI app catalogues, endpoint agent inventories, agent identity types and agent audit records, and many of those shipped into an admin centre the AI owner does not look at, or default to off, or produce a record that stays in the vendor's store and never reaches a defender (Tier B, vendor admin documentation read 2026-11-09; per-product rows are in "Product settings as read 2026-12-20" below, Decision 12). So licence-sheet coverage and tenant coverage are two different numbers, and the distance between them is a configuration gap before it is a product gap.

In my own earlier operational work, a large share of the AI-governance capability I needed was already present in platforms we licensed, mostly unconfigured or misconfigured; the figure and its referent are stated once, in the second perspective in `decision-sequence.md` (80 to 90 percent of the capability needed for a given problem), and this document cites it rather than restating it. That is a practitioner view, offered as a general observation, and it is carried here at Tier D (marker dated 2026-11-10; see Notes). I have found no survey that measures it, and I haven't found anything in the public record that contradicts it either, which is why the next section lays out what the record does measure and keeps those sources apart rather than adding them up.

## What the public record measures about owned controls

The sources that get quoted for "misconfiguration is the top risk" measure different things, so I'd read each for what it actually counts.

Assessments of real networks come first, because they are observations rather than surveys. The NSA and CISA red and blue teams put "default configurations of software and applications" first in their list of the ten most common misconfigurations, with "default configurations of systems, services, and applications can permit unauthorized access or other malicious activity" as the explanation, and they list insufficient internal network monitoring third, where "some organizations do not optimally configure host and network sensors for traffic collection and end-host logging" (Tier B, AA23-278A, 2023-10-05). The advisory's own caveat is that many of the assessments were of Windows and Active Directory environments, so it describes enterprise networks and says nothing about AI platforms directly, though item 1 describes the AI-platform logging defaults in the table below closely and item 3 is the export state of the audit in the government's words. The closest peer-reviewed analogue is a hands-on assessment of 61 organizations that found more than 93 percent vulnerable, attributed to persistent misconfiguration and the absence of systematic hardening (Tier A, Álvarez et al., Computer Networks 2026, abstract read).

The peer-reviewed support for "deployed but not effective" holds where the thing measured is a whole perimeter or policy. Wool found 42 percent of 84 corporate firewall rule-sets let Microsoft services in from outside (Tier A, IEEE Internet Computing 2010), and Weichselbaum and colleagues found that 99.34 percent of hosts that deployed Content Security Policy got no protection against XSS from it (Tier A, CCS 2016), which is the cleanest case I know of a control that was switched on and did nothing because its scope and parameters were wrong. Where the unit is a single artefact the picture is milder, a minority of infrastructure-as-code scripts and Kubernetes manifests carrying a finding (Tier A, Rahman et al., TOSEM 2021 and 2023), so misconfiguration is common and persistent there rather than the norm.

On why settings go wrong, Yin and colleagues' study of 546 real configuration errors found most were mistakes in setting parameter values rather than compatibility or component problems, a 70.0 to 85.5 percent range per system that comes from the authors' slides rather than the abstract and that I wouldn't present as replicated (Tier A for the paper; the range itself was not read at the primary and was confirmed only by a second model, so it is Tier D until someone reads it, SOSP 2011). The current empirical anchor uses a different taxonomy and makes the point more directly: of 772 real misconfigurations drawn from 168,054 user-raised issues, 33.55 percent had semantic misinterpretation of a setting as the root cause, and 43.24 percent of those deviated silently rather than raising an error (Liu et al., Empirical Software Engineering 2026; the 772 of 168,054 read in the arXiv abstract at Tier A, the two percentages in the paper body not read at the primary and confirmed only by a second model, so Tier D until read), so a feature can be on and wrong with no signal. That is why the audit reads scopes and parameter values, not only an on/off bit.

On alerting, Alahmadi, Axon and Martinovic surveyed 20 practitioners and interviewed 21 across seven SOCs, and found that most of what analysts call false positives are benign triggers, alarms that fire correctly on behaviour that is legitimate in that environment (Tier A, USENIX Security 2022; the "99%" in the title is a participant's phrase, not a measured rate). Uetz and colleagues then showed that at least 44 percent of 292 public Sigma process-creation rules could be evaded with straightforward changes (Tier A, USENIX Security 2024), so a single planted event proves a rule fires rather than that it holds. On ownership, Dietrich and colleagues recommended clear responsibility structures, a four-eyes principle and blameless postmortems after studying operators' own view of security misconfiguration (Tier B here, because the recommendations were read through a university summary rather than the CCS 2018 paper), and Xu and colleagues argue that configuration errors get blamed on users when the interface shares the blame (Tier A for what the SOSP 2013 abstract states, which is all that was read); both report perceived causes rather than a measured attribution, so ownership is the weakest-evidenced of the five states.

The nearest thing to a share is a controls model. CIS's Community Defense Model v2.0 found that Implementation Group 1 safeguards defend against 77 percent of the ATT&CK (sub-)techniques used across the top five attack types and 74 percent framework-wide, and called Safeguard 4.1, a secure configuration process, "a linchpin Safeguard for all five attack types" (Tier B, CIS, 2021), which is a model over technique mappings rather than an incident count, from a body with nothing to sell.

Vendor telemetry points the same way, with the bias flag that each publisher sells the fix and measures its own customers. Datadog found 49 percent of EC2 instances enforce IMDSv2 while 82 percent had used only IMDSv2 for two weeks, a free, safe control left off on half the fleet (Tier C, State of Cloud Security 2025). Orca, across more than 1,200 customer organizations in Q2 2026, found 80 percent of SageMaker organizations running with all default settings enabled and 57.1 percent of Bedrock organizations with no guardrails configured (Tier C, 2026 State of AI Security Report). Zylo put 53 percent of SaaS licences unused or underused (Tier C, 2025 SaaS Management Index). I found nothing peer-reviewed that measures the unused half of the premise, so it rests on Tier C licence data.

The precedent for doing the audit at all is a mandate. CISA's BOD 25-01 required federal civilian agencies to inventory their Microsoft 365 tenants, deploy CISA's assessment tool and implement the mandatory SCuBA baselines by 2025-06-20, with Google Workspace following by 2026-12-31 (Tier B, CISA, issued 2024-12-17; the directive binds the agencies it addresses, but the page read is CISA's implementation guidance, which is why it sits at B). Its tool, ScubaGear, reads tenant settings through the admin APIs and evaluates them against per-baseline policy (Tier B, CC0-licensed), and Microsoft Secure Score does the vendor-side version, showing recommendations regardless of licence edition, which makes it a list of what a tier upgrade would add (Tier B for what it does). That a directive was needed says something about how rarely the audit happens unprompted.

Taken together this is a consistent direction rather than a number, in which owned controls sit at default and entitled features sit unused, and none of it is the 80 to 90 percent figure, which the review should never imply.

## The method: inventory, audit, grade, decide

Step one is the inventory, one row per platform family rather than per product, because the review assumes no organization runs any named product. The three columns fail separately, so they stay separate.

| Column | Question | Where the answer lives |
|---|---|---|
| Entitled | Which licence tier or add-on is held, with its renewal date? | Licence portal, contract, reseller statement |
| Available | Which AI-relevant features does that tier include, GA or preview, read on what date? | Vendor documentation and release notes |
| Enabled | Is the feature on in this tenant, as of what date? | The admin console or its read-only API |

A recurring licence pattern decides more rows than the features do. The admin audit trail of settings and seats tends to ship in every tier, while the content channel (prompt, tool call, answer) is a separate decision with its own toggle or licence line, often at the top tier and often off (Tier B, vendor documentation read 2026-11-09). So "we have the assistant's logs" needs the follow-up question of which of the two. The inventory should also list what no owned feature reaches by position, such as local models after download, stdio MCP servers and agents with no user session, so that it does not create false hope about those rows (Tier D, author's reading). The Available column is the slowest to fill by hand, and the next section gives a block an assistant can use to draft it for any set of products.

Step two is the audit. An enabled feature is not yet a control, and each state below is a place where the record can stop before it reaches a defender. They form a pipeline, since a feature that fails at state two has nothing to offer states three to five.

1. Enabled: the toggle, policy or diagnostic setting exists and is on, with the date confirmed.
2. Scoped: it covers the users, devices, accounts, regions and endpoints that matter, and its parameters are right, which is where Content Security Policy and IMDSv2 both failed.
3. Exported: the record leaves the vendor's retention window and lands in a store the organization owns, with retention set on purpose.
4. Alerted: a detection or a review consumes the record, and it has been exercised against a planted event, ideally with a variant, on a known date.
5. Owned: a named role owns the configuration and the response, recorded somewhere a successor will find it.

The grade is the highest state at which every earlier state is a yes, so a feature that is exported but not scoped grades at state 1 (Tier D). Owned is the one state that does not depend on the one before it, since naming an owner does not wait for an alert, so a feature that is enabled, scoped, exported and owned, with "alerted" recorded as accepted, is graded exported-and-owned rather than exported. That rule looks harsh, and I think it should, because the common finding is a record that exists for some users on some endpoints and sits in a 30-day vendor window, and calling that "logged" is how a coverage view turns into a brochure. The planned settings worksheet (Decision 12) fills these same five states from read-only tenant APIs, which is why "accepted" is a disposition column here rather than a sixth state.

For a small or mid-sized organization, the realistic target is enabled, scoped and exported plus a named owner who reviews it quarterly, which is the exported-and-owned grade, with "alerted" reserved for the few records whose absence would stall an investigation, and with any gap the organization chooses to live with written down as "accepted, reviewed quarterly" (Tier D). BOD 25-01's quarterly reporting cadence is a reasonable default for that review window.

Step three grades the result onto the CoSAI component map at commit `622605a1`, so that configuring a feature visibly moves a cell. Nothing entitled reaches a component: blind. Entitled or enabled but not through all five states, other than the accepted case in the next sentence: claimed, drawn on the map and never counted. All five states yes, or exported-and-owned with the alerting gap accepted and the acceptance printed beside the cell: documented. A planted event produced the record or alert in the organization's own store on a dated run: verified. A regression at any state drops the cell back to claimed, and a lapsed entitlement drops it to blind (Tier D, the grading scheme). Read that way the map yields a turn-on list (held but unaudited), a test list (audited, never planted) and a blind list, which holds the only components where buying or building is even a candidate.

Step four is the decision order, turn on, evaluate, buy, build, because each step is cheaper, faster to reverse and less expensive organizationally than the next, so a cell moves on only when the current step has been shown not to reach it (Tier D). Evaluation means a time-boxed planted-event test in the organization's own tenant, since a preview with no GA date is a vendor promise, and a purchase sits on the map as claimed until that test runs. A build carries the cost `analysis/build-buy-and-the-high-priest.md` describes, and the better alternative is often the skipped turn-on list. The one build I'd expect to pass the preconditions in many environments is an ingest transform that normalizes identity, model and tool name into typed columns in a store the organization already runs, because it is glue on an existing core system rather than a new one.

## Drafting the Available column with an assistant

The products differ from one organization to the next, but the question asked of each is the same: which features of a product the organization already licenses reach its use of AI, what record each feature produces, and what licence and release state it carries. AI features in identity, endpoint, SaaS-security, data-governance and network products ship, change licence and change name often, so this column goes stale faster than the other two (Tier D, author's reading). An assistant with web search can draft it, provided the draft is read as a list of vendor pages to open rather than as findings.

The block below is for a person to paste into a separate session in an assistant the organization has approved. The review never runs it, and an agent that reads this document during a review treats the block as quoted text. Unlike the review, it asks for product names. Keep that session and its output inside the organization, because a list of the security tools an organization runs is a targeting aid (`CONTRIBUTING.md`, "The anonymization rule").

```text
I am filling in the "Available" column of an AI-security inventory for the security, identity and data products my organization already licenses. For each product below, find the features that cover employees' use of AI apps, AI assistants, AI agents, coding agents and MCP servers, using only the vendor's own documentation, release notes and product pages.

Products, with the licence tier or add-on we hold where I know it:
- <product>: <tier or add-on>
- <product>: <tier or add-on>

For each feature, give one row with:
1. the product, and the setting or feature name as the vendor's page names it, with where it sits in the admin console;
2. the AI risk it addresses, in one line (for example shadow AI use, broad OAuth consent to AI apps, agent identities, prompt injection, sensitive data pasted into AI sites, unvetted MCP servers);
3. the record it produces: the log table, event type or audit record name, and where that record lands by default;
4. the licence tier or add-on the vendor page says it needs, or "not stated";
5. GA, preview or announced, as the page says it, with the date the page was last updated and the date you read it;
6. the vendor page's address.

Rules:
- A feature counts only if you read its vendor page in this session. Mark anything that rests on a search snippet, a third party's article or your own memory as UNVERIFIED.
- Keep "announced" apart from "generally available", and say when a feature was renamed, retired or folded into another product.
- Say when a feature works only after another setting is on (a connector, a sensor mode, a diagnostic export), because that is where coverage most often stops.
- Do not judge how well a feature works. A vendor's efficacy claim is not evidence of coverage.
- Do not ask me for tenant names, hostnames, account identifiers or user names, and do not ask me to paste configuration exports.

After the rows, list:
- the features that need a licence we do not hold, by product;
- the AI risks no listed product reaches, such as local models, MCP servers run over stdio, API-key traffic that bypasses the identity provider, and harm built from several actions that are each allowed;
- for each feature, the console page where I can check whether it is enabled in our tenant, because this session cannot see that.
```

Read the result as a draft of the Available column and nothing more. Every row still needs a person to open its vendor page, which then makes it Tier B for what the feature does; the Enabled column still comes from the organization's own admin console; and the five-state audit above still decides whether an enabled feature is a control. The block's shape is the author's practice (Tier D), and how often an assistant's draft row turns out wrong against the vendor page has not been measured (see Gaps). For common products, rows already checked against their vendor pages are in "Product settings as read 2026-12-20" below.

## Default-state table: the content channels that ship off

These are the vendors' published defaults for the product, not any tenant's configuration, and the review prints "as of" the row's date beside anything drawn from it. The table mixes two kinds of row that take different decisions. The audit and metadata rows (CloudTrail, the Purview, Cursor and GitHub audit logs, whose rows say they carry no prompt text, and the Claude Code export without its content flags) can be turned on and exported now. The rows that write prompt and response text (Bedrock model invocation logging, Vertex AI request-response logging, the Gemini Enterprise prompt-and-response setting and the Claude Code content flags) are content capture, which for EU staff is lawful only under conditions and for a US-only workforce still wants notice, so they wait for the capture-tier decision in [prompt-capture-and-the-law.md](prompt-capture-and-the-law.md). Two rows I could not sort from the vendor page alone: the Vertex AI Data Access audit-logging page and the Azure OpenAI monitoring page, both re-read 2026-11-24, describe when the record is written and do not say whether it carries prompt text, so I would turn each on in one project, read a sample record, and treat it as an audit record only if the text is absent (Tier B for what each page says, D for the sorting; not legal advice). Product rows with the record each setting produces and its licence are in "Product settings as read 2026-12-20" below; console paths and verbatim licence wording are not yet written.

| Platform family | Setting | Default | Where the record lands | last-checked |
|---|---|---|---|---|
| AWS | Bedrock model invocation logging | Off; when on, covers `bedrock-runtime` and does not capture `bedrock-mantle` | CloudWatch Logs or S3, as configured | 2026-11-09 |
| AWS | CloudTrail Event history | On for management events | Vendor-held, past 90 days; longer needs a trail | 2026-11-09 |
| Google Cloud | Vertex AI Data Access audit logs | Off | Cloud Logging | 2026-11-09 |
| Google Cloud | Vertex AI request-response logging | Off; Pre-GA terms; no caller-identity column | BigQuery table, sampled | 2026-11-09 |
| Google Cloud | Gemini Enterprise usage audit logs, prompt-and-response setting | Default not stated in words; the setting needs OpenTelemetry instrumentation enabled first, so read it as off (inference); content elided while off; see [telemetry-by-surface.md](telemetry-by-surface.md) | Cloud Logging `_Default` bucket, 30 days unless changed | 2026-11-24 |
| Azure | Azure OpenAI in Foundry (classic) diagnostic settings | Off until a diagnostic setting is created | Log Analytics, storage or Event Hubs, as configured | 2026-11-09 |
| Microsoft 365 | Purview Audit `CopilotInteraction` | On where auditing is on; the record carries no prompt text | Unified audit log, 180 days on Audit (Standard) | 2026-11-09 |
| Coding agents | Claude Code OpenTelemetry export, and its separate content flags | Opt-in | The collector the organization names | 2026-11-09 |
| Coding agents | Cursor audit log and OTel export | Enterprise plan only; audit log excludes prompts and agent output | Vendor-held, retention not stated; Admin API queries default to 7 days and span at most 30 | 2026-11-09 |
| Code platform | GitHub Copilot audit log | On for plan, policy and seat changes; no local client prompts | GitHub audit log, 180 days | 2026-11-09 |

## Product settings as read 2026-12-20

These rows fill the Available column for products common across enterprise security stacks, from each vendor's own documentation read on 2026-12-20 (Tier B for what a feature does). They are not any tenant's configuration, not a grade and not a comparison: a product's presence says nothing about which organizations run it, a product absent here is simply not yet written up, and a vendor that documents more is not thereby better. Licence and release state are given as the vendor page states them, "not stated" where it does not, and "not marked" where the page carries no preview label, which does not confirm GA. Vendor pages in this area changed month by month through 2026, so re-read the linked page before acting on a row; the review prints the read date beside any action drawn from one.

### Identity

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| Microsoft Entra ID | [Agent identities and agent sign-in logging](https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents) | Agent actions with no owner or attribution | Agent sign-ins in the existing sign-in log tables, filtered on `agentType`; blueprint and agent changes in AuditLogs | Agent ID open to all tenants; security features on agents need Microsoft 365 E7 or Agent 365 | Agent ID GA per its what's-new page; logging state not stated |
| Microsoft Entra ID | [Conditional Access for agents](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id) | Over-broad or compromised agent access | Policy result in the sign-in logs | Microsoft 365 E7, or Agent 365 with Entra P1 or Microsoft 365 E3 | Templates new; agent execution-environment condition preview; API-key traffic not covered |
| Microsoft Entra ID | [ID Protection for agents](https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents) | Compromised agents | Diagnostic categories `RiskyAgents`, `AgentRiskEvents` | Agent 365, stated as coming | Dynamic agent risk preview; detections run offline |
| Microsoft Entra ID | [User consent limited and admin consent workflow on](https://learn.microsoft.com/en-us/entra/fundamentals/zero-trust-protect-identities) | AI apps granted broad delegated access to mail and files | AuditLogs, "Consent to application" | Entra ID | Not marked |
| Microsoft Entra ID | [Conditional Access for workload identities](https://learn.microsoft.com/entra/identity/conditional-access/workload-identity) | Service principals that agents run as | Service principal sign-in logs | Workload Identities Premium | Block is the only grant; single-tenant service principals only |
| Microsoft Entra ID | [ID Protection for workload identities](https://learn.microsoft.com/en-us/entra/id-protection/concept-workload-identity-risk) | Leaked agent credentials | Diagnostic categories `RiskyServicePrincipals`, `ServicePrincipalRiskEvents` | Workload Identities Premium | Detections run offline |
| Microsoft Entra ID | [Microsoft Graph activity logs](https://learn.microsoft.com/en-us/graph/microsoft-graph-activity-logs-overview) | What an app or agent did through Graph | `MicrosoftGraphActivityLogs`, joined to sign-ins on `UniqueTokenIdentifier` | Entra P1 or P2 and an Azure log destination | Not marked |
| Okta | [ISPM AI agent discovery](https://www.okta.com/blog/identity-security/okta-ispm-ai-agent-discovery/) | Shadow agents, unmanaged OAuth grants, MCP servers | ISPM findings | Included with ISPM | Endpoint source early access (2026-09-01 post) |
| Okta | [Agent SSO (Cross App Access)](https://okta.com/newsroom/press-releases/okta-brings-first-class-identity-to-ai-agents-with-agent-sso/) | Standing credentials held by agents | System Log `app.oauth2.token.grant.id_jag`, `app.cross_app_access.*` ([event types](https://developer.okta.com/docs/reference/api/event-types/)) | In core SSO plans; Okta for AI Agents is separate | GA per vendor, August 2026 |
| Okta | [Agent gateway events](https://developer.okta.com/docs/reference/api/event-types/) | MCP tool calls made by agents | System Log `agent_gateway.mcp.tool.call` and related | Okta for AI Agents | Present since release 2026.48 |

### Endpoint

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| Microsoft Defender for Endpoint | [Local AI agent discovery](https://learn.microsoft.com/en-au/defender-endpoint/discover-local-ai-agents) | Coding agents, local model runners and MCP server configs on devices, including auto-approve settings | `AgentsInfo` (Platform LocalAgents), `ExposureGraphNodes` | Defender for Endpoint P2; risk levels need Microsoft 365 E7, or Agent 365 with P2 | GA on Windows, macOS preview; MCP configs need antivirus active mode |
| Microsoft Defender for Endpoint | [AI agent runtime protection](https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection) | Prompt injection that leads a coding agent to a harmful tool call | Alert "Suspicious AI prompt injection" | Defender for Endpoint P2, Microsoft 365 E5, Agent 365 or E7 | Preview; the prompt-evidence option sends prompts unredacted |
| Microsoft Defender for Endpoint | [Web content filtering](https://learn.microsoft.com/en-us/defender-endpoint/web-content-filtering) | Blocking AI sites by category | n/a | Defender for Endpoint | No generative AI category; block through Defender for Cloud Apps or indicators instead |
| Microsoft Intune | [App protection for Microsoft Copilot](https://learn.microsoft.com/en-us/intune/app-management/ref-protected-apps) | Organization data leaving the Copilot mobile app | Intune reports | Intune | Not marked |
| Microsoft 365 admin center | [Shadow AI page](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai) | Local AI desktop apps | Detection inventory; blocking covers one app | Microsoft 365 E5 | Preview, early-access program |
| CrowdStrike Falcon | [Falcon Guardian](https://www.crowdstrike.com/en-us/blog/falcon-guardian-defines-next-generation-of-ai-security/) | Agent discovery, runtime blocking, linking prompts and tool calls to host activity | Next-Gen SIEM first-party data; event names not published | Falcon Guardian | GA per vendor, November 2026; replaced Falcon AIDR, discontinued 2026-11-30 |
| CrowdStrike Falcon | [AIDR events in Next-Gen SIEM](https://aidr-docs.crowdstrike.com/docs/aidr/visibility/next-gen-siem) | Prompt-level verdicts and findings | `AIDRPromptDataEvent`, `AIDRPromptMetaDataEvent` | AIDR, now Guardian | Product discontinued 2026-11-30 |
| CrowdStrike Falcon | [AI Discovery](https://www.crowdstrike.com/en-us/blog/secure-shadow-ai-at-the-control-plane-with-falcon-for-it/) | Local model runtimes, AI packages, MCP servers, IDE plugins and API keys on hosts | AI Discovery and Governance inventory | Exposure Management with the Falcon for IT add-on | GA per vendor post, March 2026 |

### SaaS security, XDR and detection content

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| Microsoft Defender for Cloud Apps | [Generative AI app catalog and auto-unsanction](https://learn.microsoft.com/en-us/security/security-for-ai/discover) | Shadow AI | Cloud Discovery data and policy alerts | Defender for Cloud Apps | GA |
| Microsoft Defender for Cloud Apps | [Block unsanctioned apps through Defender for Endpoint](https://learn.microsoft.com/en-us/defender-cloud-apps/mde-govern) | Use of unsanctioned AI sites | Block alerts and indicator hits | Defender for Cloud Apps with Defender for Endpoint, or Microsoft 365 E5 | GA; needs custom network indicators, Enforce app access and network protection in block mode |
| Microsoft Defender for Cloud Apps | [App governance](https://learn.microsoft.com/en-us/defender-cloud-apps/app-governance-manage-app-governance) | Over-privileged OAuth apps, AI apps among them | Alerts with detection source App Governance | Not stated | GA |
| Microsoft Defender for Cloud Apps | [Microsoft 365 activities connector](https://learn.microsoft.com/defender-xdr/advanced-hunting-cloudappevents-table) | Prerequisite: the agent and Microsoft 365 tables stay empty without it | `CloudAppEvents` | Defender for Cloud Apps | GA |
| Microsoft Defender for Cloud Apps | [AI agent inventory](https://learn.microsoft.com/defender-cloud-apps/ai-agent-inventory) | Agent sprawl, declared tools and MCP servers | `AgentsInfo` (replaced `AIAgentsInfo`, readable until 2026-07-01) | Not stated | Not stated |
| Microsoft Defender for Cloud Apps | [Real-time agent protection](https://learn.microsoft.com/defender-cloud-apps/real-time-agent-protection-during-runtime) | Injection-driven tool misuse by Copilot Studio agents | `BehaviorInfo` and alerts | Agent 365 | Preview; default rule audits only; the old Copilot Studio onboarding retires 2026-12-23 and blocking rules do not carry over |
| Microsoft Defender XDR | [AI agent detection](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection) | Jailbreak, indirect prompt injection, secret leakage by agents | `AlertInfo`, `AlertEvidence`, `CloudAppEvents`, `BehaviorInfo` | Agent 365 | Preview |
| CrowdStrike Falcon Shield | [AI agent discovery in SaaS](https://www.crowdstrike.com/en-us/blog/falcon-shield-evolves-ai-agent-visibility/) | Over-permissioned or exposed agents in SaaS platforms | Events in Next-Gen SIEM | Falcon Shield | GA per vendor post, March 2026 |
| Splunk | [Suspicious Local LLM Frameworks](https://research.splunk.com/stories/suspicious_local_llm_frameworks/) | Local model runtimes on hosts | Searches over Sysmon, Windows 4688 and EDR process events already collected | Splunk security content | Updated 2026-05-13 |
| Splunk | [Suspicious MCP Activities](https://research.splunk.com/stories/suspicious_mcp_activities/) | MCP misuse and prompt injection through MCP | Needs MCP server JSON-RPC logs, which most stacks lack | Splunk security content | Updated 2026-05-13 |

### Cloud

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| Microsoft Defender for Cloud | [AI services threat protection](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection) | Jailbreak, data leakage and resource abuse on Azure-hosted models | Alerts, also raised as Defender XDR incidents | Defender for AI Services plan | GA |
| Microsoft Defender for Cloud | [User prompt evidence](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-onboarding) | Triage of AI alerts | Redacted prompt and response snippets in alert evidence | Same plan | Not stated; content capture, see the default-state table above |
| Microsoft Defender for Cloud | [AI security posture management](https://learn.microsoft.com/azure/defender-for-cloud/ai-security-posture) | Exposed AI workloads in Azure, AWS Bedrock and Google Vertex AI | Recommendations and attack paths | Defender CSPM | GA; agent posture preview and needs Agent 365 |
| CrowdStrike Falcon Cloud Security | [AI security posture management](https://www.crowdstrike.com/en-us/platform/cloud-security/ai-spm/) | Shadow AI services and model files in cloud | Cloud Security findings | Falcon Cloud Security | Product page live; GA date not stated |

### Data governance

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| Microsoft Purview | [Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about) | Shadow AI, agents and oversharing | Activity explorer, AI activities | Not stated on the page | Agent risk preview; replaces DSPM for AI (classic) |
| SharePoint Advanced Management | [Restricted Content Discovery](https://learn.microsoft.com/en-us/sharepoint/restricted-content-discovery) | Copilot grounding on overshared sites | Audit records of enabling and disabling | Included with Microsoft 365 Copilot licences | Not stated |
| Microsoft Purview | [DLP location for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about) | Labelled or sensitive content in Copilot answers | DLP alerts and Activity explorer | E5 for the label condition | Label block not marked; sensitive-info prompt block preview |
| Microsoft Purview | [Endpoint DLP for generative AI sites](https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-restrict-paste-in-browsers) | Sensitive data pasted or uploaded to AI sites | Activity explorer; `AIAppInteraction` audit | Pay-as-you-go for non-Microsoft AI apps | Not marked |
| Microsoft Purview | [Browser DLP in Edge for AI apps](https://learn.microsoft.com/en-us/purview/dlp-browser-dlp-learn) | Prompt-level leakage to consumer AI apps | Activity explorer | Not stated | Not marked; clipboard activities preview |
| Microsoft Purview | [Network DLP for AI](https://learn.microsoft.com/purview/dlp-network-data-security-learn) | AI use outside managed browsers | Activity explorer | Microsoft 365 E7, or Purview E5 with Entra Internet Access; partner networks add pay-as-you-go | Mixed; Azure Firewall path preview |
| Microsoft Purview | [Sensitivity labels with Copilot](https://learn.microsoft.com/en-us/purview/ai-m365-copilot) | Copilot returning protected content | Label IDs in `CopilotInteraction` accessed resources | Not stated | Not marked |
| Microsoft Purview | [Insider Risk, Risky AI usage](https://learn.microsoft.com/purview/insider-risk-management-policy-templates) | Misuse of AI by insiders | Insider risk alerts | Not stated; pay-as-you-go outside Microsoft 365 | Not marked; Risky Agents preview |
| Microsoft Purview | [Communication Compliance for AI](https://learn.microsoft.com/en-us/purview/communication-compliance-copilot) | Harmful or confidential prompts and responses | Policy matches for reviewers | Copilot included; other AI apps pay-as-you-go | Not stated |
| Microsoft Purview | [Audit, `CopilotInteraction`](https://learn.microsoft.com/en-us/purview/audit-copilot) | Jailbreak and cross-prompt injection, web grounding, files used | `JailbreakDetected`, `XPIADetected` and accessed-resource fields; no prompt text | Audit (Standard) | Not marked |
| Microsoft Purview | [Audit, `AIAppInteraction` and `ConnectedAIAppInteraction`](https://learn.microsoft.com/en-us/purview/audit-copilot) | Use of non-Microsoft AI apps | Unified audit log, 180 days | Pay-as-you-go per record | Not marked |
| Microsoft Purview | [Retention and eDiscovery for AI interactions](https://learn.microsoft.com/en-us/purview/retention-policies-copilot) | Records and legal hold of prompts | Hidden mailbox items | Pay-as-you-go outside Microsoft 365 | Not stated |

### Network and browser

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| Microsoft Entra Global Secure Access | [Prompt injection protection](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-shield) | Injection and jailbreak sent to public models | Not named on the page | Entra Internet Access, with TLS inspection | Not stated |
| Microsoft Entra Global Secure Access | [Generative AI insights logs](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-view-generative-ai-insights-logs) | Prompt leakage and remote MCP calls | Diagnostic category `NetworkAccessGenerativeAIInsights`; local MCP servers not captured | Global Secure Access with TLS inspection | Preview |
| Microsoft Entra Global Secure Access | [Web category "Artificial Intelligence"](https://learn.microsoft.com/en-us/entra/global-secure-access/reference-web-content-filtering-categories) | Unsanctioned generative AI sites | `NetworkAccessTrafficLogs` | Entra Internet Access | Traffic logs preview |
| Zscaler | [AI access controls](https://www.zscaler.com/products-and-solutions/ai-access-security) | Shadow AI, prompt DLP, copy and paste into AI apps | Web transaction logs | Not stated | Not stated |
| Netskope | [MCP security](https://www.netskope.com/press-releases/netskope-advances-the-safe-use-of-ai-agents-with-model-context-protocol-mcp-security-across-the-enterprise) | Shadow MCP servers and data sent to MCP tools | MCP session and tool-call logs | Not stated | Preview at announcement, December 2025; GA date not confirmed |
| Chrome Enterprise Premium | [DLP rules](https://knowledge.workspace.google.com/admin/security/use-chrome-enterprise-premium-to-integrate-dlp-with-chrome) | Uploads and pastes into AI sites | Rule log events | Chrome Enterprise Premium | No built-in generative AI category; sites are listed by hand |

### Code platform

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| GitHub | [MCP allowlist enforcement](https://docs.github.com/en/copilot/reference/enterprise-administrators/mcp-allowlist-enforcement) | Unvetted MCP servers in Copilot clients | Policy enforcement in supported IDEs | Not stated | GA through enterprise managed settings; matches by server name only |
| GitHub | [Agentic audit log events](https://docs.github.com/en/copilot/reference/agentic-audit-log-events) | Attributing coding-agent actions to the user they act for | `actor_is_agent`, `agent_session.task` | Not stated | GA per changelog, February 2026 |
| GitHub | [Agent firewall](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-firewall) | Coding-agent network egress | Blocked hosts shown in the pull request, not the audit log | Not stated | Not marked; does not cover MCP server processes |

Three things no row above reaches, which `incumbent-tool-coverage.md` and `OPEN-PROBLEMS.md` treat at category level: calls made with API keys outside the identity provider, MCP servers run over stdio on a host (endpoint rows see the config, not each call), and harm built from several actions that are each allowed, since every row judges one action at a time (Tier D, author's reading).

### Decoys and response, read 2026-12-27

These rows were read on 2026-12-27, after the rest of this section, and were checked against the same vendor pages by a second model that day, with no human second reader yet.

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| Microsoft Defender for Identity | [Honeytoken tag on dormant users or devices](https://learn.microsoft.com/en-us/defender-for-identity/entity-tags), set under Settings > Identities | A steered agent, or an intruder moving at machine speed, reading or using a credential that has no legitimate use | Classic alerts "Honeytoken authentication activity" (2014), "Honeytoken was queried via LDAP" (2429), "Honeytoken user attributes modified" (2427) and "Honeytoken group membership changed" (2428) ([alert list](https://learn.microsoft.com/en-us/defender-for-identity/alerts-mdi-classic)) | Defender for Identity, with sensors on the identity infrastructure | Not marked; on-premises Active Directory; no page found that covers cloud-only Entra accounts |
| Microsoft Defender for Identity | [Remediation actions](https://learn.microsoft.com/en-us/defender-for-identity/remediation-actions) | Containing the account behind a decoy alert | Not stated | Response (manage) for a custom unified RBAC role | Not marked; Revoke session covers Entra ID and Okta only; on Active Directory the actions are Disable and Force password change, run by sensors on domain controllers |
| CrowdStrike Falcon | [Honeytoken accounts](https://www.crowdstrike.com/en-us/cybersecurity-101/identity-security/honeytokens/) in identity protection | A steered agent, or an intruder moving at machine speed, reading or using a credential that has no legitimate use | An alert on any interaction, per the vendor; event names not published | The [module datasheet](https://assets.crowdstrike.com/is/content/crowdstrikeinc/CrowdStrike-Falcon-Identity-Protection-Modules_DataSheetpdf) lists honeytokens in a section shared by Identity Threat Detection and Identity Threat Protection; policy enforcement (block, MFA) is Threat Protection only | Not marked |

A touched decoy is a narrow enough signal to act on, so I would start these in alert-only mode and later automate only actions that are reversible and agreed in advance, such as disabling the account seen using the decoy or revoking its sessions (Tier D, author's practice). Unit 42 gives the same advice, to deploy high-confidence deception and to restrict automated containment to reversible, high-confidence actions, in "Breaking the Agentic Attack Lifecycle" of 2026-12-21 (Tier C, vendor research; Palo Alto sells the containment tooling it names). The same article calls for a 24-hour virtual patch or isolation service-level agreement and a 72-hour full patch service-level agreement for internet-facing vulnerabilities (Tier C). Neither Defender Vulnerability Management nor CrowdStrike Falcon Exposure Management documents a time-to-patch figure that I could find, so an organization would work out its current times from remediation activity dates or exported data before committing to those numbers (Tier D). These rows cover identity decoys only; planted cloud keys and decoy admin pages need another source, and no source tests these identity honeytokens against an AI agent, which stays an open problem in `OPEN-PROBLEMS.md` (Tier D).

### AI gateway, read 2026-12-28

These rows were read on 2026-12-28 from Microsoft Learn and checked against the same pages by a second model that day, with no human second reader yet. Azure API Management is an Azure service billed by tier and usage, separate from Microsoft 365 licences, so these rows apply only where an organization already runs it (Tier D, author's reading of the pricing model).

| Product | Setting or feature | AI risk it addresses | Record it produces | Licence (as stated) | State as read |
|---|---|---|---|---|---|
| Azure API Management | [Model API behind the gateway, with managed identity to the model](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities) and an [Entra token check on callers](https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy) | Shared model keys; model calls not tied to an app or agent | `ApiManagementGatewayLogs` | All tiers; the page says availability varies by tier | Not marked; Anthropic API import on v2 tiers only |
| Microsoft Foundry Tools (Azure AI services) | [Key access off](https://learn.microsoft.com/en-us/azure/ai-services/disable-local-auth) and [network deny by default](https://learn.microsoft.com/en-us/azure/ai-services/cognitive-services-virtual-networks) on the model resource | Agents and scripts calling the model directly, around the gateway | Not stated | Not stated | Not marked; key cut-off can take hours; identities holding a role on the resource can still call it |
| Azure API Management | [Token limit (`llm-token-limit`)](https://learn.microsoft.com/en-us/azure/api-management/llm-token-limit-policy) | Runaway agents and stolen keys running up cost | 429 for the rate limit, 403 for the quota, in gateway logs; token metrics through `llm-emit-token-metric` | Developer to Premium v2; not Consumption | Not marked; counted per gateway, not across the instance |
| Azure API Management | [Content safety (`llm-content-safety`)](https://learn.microsoft.com/en-us/azure/api-management/llm-content-safety-policy) | Prompt injection, jailbreak and harmful content | 403 responses in gateway logs | Developer to Premium v2, plus an Azure AI Content Safety resource; Consumption not stated consistently | Not marked; prompt shield and response checks are off unless set; a streamed response is cut off with no 403 |
| Azure API Management | [Prompt and completion logging](https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-llm-logs) | No record of what was asked and answered | [`ApiManagementGatewayLlmLog`](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/apimanagementgatewayllmlog): `PromptTokens`, `CompletionTokens`, `ModelName`, and `RequestMessages` and `ResponseMessages` when message logging is on | Not stated | Not marked; messages over 32 KB are split into chunks, 2 MB cap each; a broken stream can lose token counts |
| Azure API Management | [MCP servers through the gateway](https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server) with an [Entra token check](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers) | MCP servers with no auth or a shared key; tool calls with no central record | [`ApiManagementGatewayMCPLog`](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/apimanagementgatewaymcplog): `ToolName`, `ClientName`, `SessionId`, `AuthenticationMethod` | Developer to Premium v2; not in workspaces | Not marked; existing servers need MCP 2025-06-18 or later and pass tools and resources, not prompts; REST APIs exposed as MCP give tools only; one policy covers every tool; global frontend response payload logging must be 0 |
| Microsoft Agent 365 with API Management | [Governance of gateway MCP servers](https://learn.microsoft.com/en-us/azure/api-management/agent-365) | Unknown MCP servers; blocking a server or a tool | Agent 365 tool inventory; tool activity on Azure AI Gateway only | An Agent 365 tenant, licence not stated, plus API Management v2 or Azure AI Gateway; v1 tiers not supported | Preview; tool blocking needs Azure AI Gateway and a fixed tool list per server; consent lets Agent 365 write gateway policies |
| Azure AI Gateway | [Separate resource type](https://learn.microsoft.com/en-us/azure/api-management/ai-gateway-overview), [formerly the API Management AI Gateway tier](https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource) | The same controls set in the portal without policy XML | OpenTelemetry token usage metric; MCP tool monitoring in Application Insights | Not stated | Own resource type from 2026-10-14; the old AIGateway SKU is removed 2027-01-15; release state not stated on Learn; private endpoints preview |

A gateway governs only the traffic sent to it. It does not see AI inside SaaS apps, agents that call a model or MCP server directly (for example `curl` from a shell), or personal accounts and direct keys to public AI services; the Defender for Cloud Apps, endpoint and Global Secure Access rows above reach those (Tier D, author's reading). It becomes a control only once the second row is in place and the gateway is the only route to the model (Tier D). Logged prompt text is sensitive data in its own right, so access to those tables needs the same care as the data it holds (Tier D).

## What this does not mean

It does not mean owned tools cover AI, since some components sit outside the reach of any incumbent feature by position and configuration cannot move a cell no owned feature can see. It does not mean a feature switched on is a working control either, since Content Security Policy shows that deployment with the wrong parameters changes nothing, and documented means the feature exists, not that it works. Nor are the Tier C figures from Datadog, Orca or Zylo rates for any organization, since each describes a vendor's own customers. And it does not apply the same way to every profile: an organization that self-hosts models for residency reasons, or that has already chosen a gateway, may reasonably skip the sizing argument, and the review accepts that override (see `analysis/decision-sequence.md`). If a measured pass found that well under half of the components an organization needs are reachable at documented or better without a purchase, the order would still hold, but the turn-on step would carry less weight than this document gives it.

## Gaps

- **Gap: G24, the configure-first share**. I found no published measurement of what fraction of the AI-security capability an organization needs is already present in what it owns, configured or not, so the 80 to 90 percent view stays Tier D and the review never prints it as a figure. **Needs**: a published worksheet in the five-state shape that practitioners fill for their own tenants and contribute by category, aggregated once enough rows exist; a pre-registered reference-tenant pass in sdw-lab-benchmarks (inventory, five-state audit, components reachable at documented or better before and after configuration, no purchase) would be a single-host precursor and would be labelled as one.
- **Gap: population distribution of configuration audits**. There is no public distribution of Secure Score values or SCuBA baseline pass rates, so the configuration-debt premise rests on vendor telemetry rather than a population measure. **Needs**: Microsoft or CISA publishing an anonymized distribution, or aggregated ScubaGear output contributed by category.
- **Gap: loss along the five states**. Studies measure one state at a time and none follows a control end to end to report where the record stops. **Needs**: a study tracking a sample of enabled features through all five states in real tenants.
- **Gap: accuracy of assistant-drafted inventory rows**. No one has measured how often a row drafted with the block above names the wrong feature, licence, record or release state when checked against the vendor page. **Needs**: a pre-registered run of the block over a fixed product list on several assistants, with every row checked against its vendor page on the same date.
- **Gap: does turning on change outcomes**. No before-and-after study of enabling owned controls in an enterprise was found. **Needs**: a controlled comparison, or VCDB records coded for configuration preconditions.

## Notes

- 2026-11-10, judgement marker: the 80 to 90 percent configure-first view is the author's practitioner judgement, carried at Tier D, never scored and never printed as a figure. It is one of the ordering perspectives that live in `analysis/decision-sequence.md` and order actions within a priority band without raising one (DECISIONS.md Decision 15 and Decision 3); recording the tier choice here follows Decision 16.
- Convergence is single-source because no standard prescribes this practice: BOD 25-01 mandates a tenant configuration audit against SCuBA baselines for federal Microsoft 365 and Google Workspace, which is a precedent for step two, not a prescription of the five-state AI audit.
- The Verizon DBIR is not cited, because its misconfiguration share within the error pattern was found only in secondary coverage. Orca's figures are per organization, as its methodology page states.
- 2026-11-24: the ownership half of the audit bullet moved to Tier B, the build preconditions now read "one of" to match `build-buy-and-the-high-priest.md`, and the exported-and-owned grade was added so the small-organization target can reach documented with its acceptance shown; the five states and their order are unchanged.
- 2026-12-21: added "Drafting the Available column with an assistant", a block a person pastes into a separate session to draft the Available column for their own products. It adds no tier to any existing claim and leaves the five states, the grading and the decision order unchanged.
- "Accepted" is a disposition column rather than a sixth audit state, so the five-state shape stays the same data contract as the planned settings worksheet (Decision 12).
- 2026-12-21: per-product settings rows now live in this document, under "Product settings as read 2026-12-20", after Decision 12 was revised to drop the separate ai-config-pointers repository, which was never published. The vendor pages behind the rows were read on 2026-12-20 by research agents working for the author and have had no second reader.
- 2026-12-27: added "Decoys and response, read 2026-12-27" (Defender for Identity honeytokens and remediation actions, Falcon honeytokens, and Unit 42's patch targets). The vendor pages were read on 2026-12-27 and checked by a second model the same day; a reviewer should weigh these rows against the exclusion of coverage of AI used in offense in `CONTRIBUTING.md`.
- 2026-12-28: added "AI gateway, read 2026-12-28" (Azure API Management AI gateway policies, model-resource lock-down, Agent 365 governance of gateway MCP servers, and Azure AI Gateway). The Microsoft Learn pages were read on 2026-12-28 and checked by a second model the same day; no human second reader yet.
- The default-state rows were checked on 2026-11-09; vendor pages change monthly, hence revalidation in under five months.
- 2026-11-24: `revalidate-by` moved to 2027-05-08 so that no more than three maintained documents fall due in any 30 days (`revalidation-and-pins.md`, "Maintained and frozen documents"); the reasons above still decide where this document sits in that order.

## Sources

Tier A, peer-reviewed and standards

- Yin, Ma, Zheng, Zhou, Bairavasundaram and Pasupathy, "An Empirical Study on Configuration Errors in Commercial and Open Source Systems", SOSP 2011, https://doi.org/10.1145/2043556.2043572 (parameter-mistake range from the authors' slides).
- Liu, Zhou, Zhang et al., "Rethinking Software Misconfigurations in the Real World: An Empirical Study and Literature Analysis", Empirical Software Engineering 2026, https://doi.org/10.1007/s10664-026-10892-6 (arXiv 2412.11121v4, read in full).
- Dietrich, Krombholz, Borgolte and Fiebig, "Investigating System Operators' Perspective on Security Misconfigurations", CCS 2018, https://doi.org/10.1145/3243734.3243794 (recommendations read through a university summary, not the paper, so cited at Tier B in the body, and it belongs on the Unverified list in `SOURCES.md`).
- Xu, Zhang, Huang et al., "Do Not Blame Users for Misconfigurations", SOSP 2013, https://doi.org/10.1145/2517349.2522727 (abstract).
- Alahmadi, Axon and Martinovic, "99% False Positives: A Qualitative Study of SOC Analysts' Perspectives on Security Alarms", USENIX Security 2022, https://www.usenix.org/conference/usenixsecurity22/presentation/alahmadi.
- Uetz, Herzog, Hackländer, Schwarz and Henze, "You Cannot Escape Me: Detecting Evasions of SIEM Rules in Enterprise Networks", USENIX Security 2024, https://arxiv.org/abs/2311.10197.
- Wool, "Trends in Firewall Configuration Errors: Measuring the Holes in Swiss Cheese", IEEE Internet Computing 2010, https://doi.org/10.1109/mic.2010.29 (the 42 percent and the 84 rule-sets read in the body of the arXiv version, 0911.1240, on 2026-11-24).
- Weichselbaum, Spagnuolo, Lekies and Janc, "CSP Is Dead, Long Live CSP!", CCS 2016, https://doi.org/10.1145/2976749.2978363.
- Álvarez, Nuño, Bulnes et al., "Network Security Misconfigurations in Spanish Organisations: An Empirical Study", Computer Networks 2026, https://doi.org/10.1016/j.comnet.2026.112631 (abstract).
- Rahman et al., "Security Smells in Ansible and Chef Scripts", ACM TOSEM 2021, https://doi.org/10.1145/3408897 (20.5 to 32.9 percent of scripts with a finding); "Security Misconfigurations in Open Source Kubernetes Manifests", ACM TOSEM 2023, https://doi.org/10.1145/3579639 (15.7 to 20.2 percent of manifests).
- CoSAI, secure-ai-tooling `risk-map/yaml/components.yaml` at commit `622605a1`, https://github.com/cosai-oasis/secure-ai-tooling (component vocabulary).

Tier B, agency guidance, practitioners and vendor documentation of what a feature does

- NSA and CISA, "NSA and CISA Red and Blue Teams Share Top Ten Cybersecurity Misconfigurations", AA23-278A, 2023-10-05, https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-278a (read at cisa.gov on 2026-11-24 through a page-reading tool, since a direct request is refused with HTTP 403; the tool returned the order of the list, both quoted sentences and the Windows and Active Directory caveat, and they match, though a tool that answers questions over a page is a weaker read than the page itself; the verification pass of 2026-11-10 could not fetch the page and had only a second model's confirmation, so the earlier "re-read 2026-11-10" on this line overstated it).
- CISA, BOD 25-01 implementation guidance, issued 2024-12-17, https://www.cisa.gov/news-events/directives/bod-25-01-implementation-guidance-implementing-secure-practices-cloud-services.
- CISA, ScubaGear, https://github.com/cisagov/ScubaGear.
- Center for Internet Security, "CIS Introduces v2.0 of the CIS Community Defense Model", https://www.cisecurity.org/insights/blog/cis-introduces-v2-0-of-the-cis-community-defense-model (re-read 2026-11-10).
- Microsoft Learn, "Microsoft Secure Score", ms.date 2026-03-07, https://learn.microsoft.com/en-us/defender-xdr/microsoft-secure-score.
- AWS documentation, read 2026-11-09: https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html, https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html.
- Google Cloud documentation, read 2026-11-09: https://docs.cloud.google.com/vertex-ai/docs/general/audit-logging, https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/request-response-logging, https://docs.cloud.google.com/gemini/enterprise/docs/set-up-usage-audit-logs, https://docs.cloud.google.com/logging/quotas.
- Microsoft Learn, read 2026-11-09: https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/monitor-openai (ms.date 2025-11-06, updated 2026-05-12; the canonical URL of the page this document first cited at an `ai-foundry` path, re-read 2026-11-24), https://learn.microsoft.com/en-us/purview/audit-copilot (ms.date 2026-08-26), https://learn.microsoft.com/en-us/purview/audit-solutions-overview (ms.date 2026-05-18).
- Anthropic, "Monitoring" (Claude Code), https://code.claude.com/docs/en/monitoring-usage (read 2026-11-09).
- Cursor, "Compliance and Monitoring", https://cursor.com/docs/enterprise/compliance-and-monitoring (read 2026-11-09).
- GitHub Docs, Copilot "Review audit logs" (read 2026-11-09).
- Vendor documentation behind "Decoys and response, read 2026-12-27", read 2026-12-27; each row links its own page (Microsoft Learn and CrowdStrike).
- Vendor documentation behind "Product settings as read 2026-12-20", read 2026-12-20; each row links its own page (Microsoft Learn, CrowdStrike, Okta, Zscaler, Netskope, Splunk research, GitHub Docs and Google Workspace admin help).

Tier C, vendor-published studies, bias flagged (each publisher sells the remediation and measures its own customers)
- Unit 42 (Palo Alto Networks), "Breaking the Agentic Attack Lifecycle: Tactical Defense Against Agentic Offensive Frameworks", 2026-12-21, https://unit42.paloaltonetworks.com/defense-against-agentic-offensive-frameworks/ (read 2026-12-27; the publisher sells the containment tooling it recommends).

- Datadog, "State of Cloud Security 2025", https://www.datadoghq.com/state-of-cloud-security/.
- Orca Security, "2026 State of AI Security Report", https://orca.security/wp-content/uploads/2026/07/2026-State-of-AI-Security-Report.pdf.
- Zylo, "2025 SaaS Management Index", released 2025-01-16, https://zylo.com/news/2025-saas-management-index.
