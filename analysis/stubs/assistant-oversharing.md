---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [grounding-permissions-unreviewed, sensitivity-labels-absent, restricted-search-unset]
surfaces: [S1, S2]
pins:
  - "CoSAI secure-ai-tooling 622605a1"
summary-section: "Summary for the review"
last-verified: 2026-11-10
revalidate-by: 2027-03-19
maintenance: maintained
status: EMERGING
---

# Assistant oversharing (S1, S2): declared gap

Evidence tier: Mixed. What each vendor control does and what its default is comes from the assistant vendor's own admin and governance documentation (B); the control and risk vocabulary comes from the CoSAI risk map (A); the ordering of the three practices is my judgement (D). This repo has no lab result on the family, which is why it is a stub.

## Summary for the review

This document is a stub: its three actions rest on the assistant vendors' own admin and governance pages read on 2026-11-10 (Tier B) and on the CoSAI data controls (Tier A), with no lab result behind them. An enterprise assistant grounded on company content answers from whatever the asking user can already reach, so a permissions mistake that sat unnoticed in a file share becomes something a single prompt can find, and the controls that matter are the ones the assistant vendor documents for the content side rather than anything on the model side. Until this repo has measured how those controls behave, read the vendor's own governance guidance and the CoSAI data controls named below.

- Review permissions on the content the assistant can ground on before or alongside rollout, starting with sites and drives shared with everyone in the organization, anyone with the link, or external users, and use the vendor's oversharing report where the tenant has one. Effort M to L. Tier B.
- Publish a sensitivity label taxonomy and the assistant-side rule that reads it, so labelled items can be kept out of grounded answers. Effort M. Tier B.
- While the permissions review runs, restrict what the assistant can discover on the riskiest sites, using the vendor's documented interim control, and record which sites are restricted and why so the restriction is lifted once they are fixed. Effort S per site. Tier B.

The owner is the collaboration-suite administrator, with data owners holding the permission fixes. What follows names the vendor pages; it does not assume the organization runs either platform.

## Why this matters

Both large suite vendors state the same mechanism in their own words. Microsoft says Copilot "only surfaces organizational data to which individual users have at least view permissions" and tells customers to use the permission models in SharePoint and the other services to get access right (Tier B, Microsoft Learn, "Data, Privacy, and Security for Microsoft Copilot", read 2026-11-10). Google says "Gemini only retrieves relevant content in Workspace that the user has access to" (Tier B, Generative AI in Google Workspace Privacy Hub, read 2026-11-10). So what the assistant adds is less a new exposure than the loss of the obscurity that used to hide an old one, which is why the fix lives in the permissions on the source content. On S1, where AI is embedded in a SaaS product, the same question becomes what content the feature's OAuth grant or connector can reach.

CoSAI names the risk as Sensitive Data Disclosure and notes that agentic systems "may be granted privileged access to a user's email, files" (Tier A, CoSAI risk map `risks.yaml` at `622605a1`). The nearest controls at that commit are Agent Permissions, whose components include RAGContent and Memory and which asks that a system "share only contextually appropriate information", and User Data Management, which covers prompts and logs (Tier A, `controls.yaml` at `622605a1`). Neither prescribes a permissions review of grounding sources, and I read that absence as part of the gap rather than as a reason to skip the practice.

## Vendor controls by signal

| Signal | Platform family | Control | Default | Where the record lands | last-checked |
|---|---|---|---|---|---|
| grounding-permissions-unreviewed | Microsoft 365 | Purview DSPM for AI default data risk assessment: weekly, top 100 SharePoint sites by usage, results after a four-day first delay, 200,000 items per location; documented on the classic page, which Microsoft says a new DSPM replaces | runs with no activation | DSPM for AI, Data risk assessments; export to Excel, CSV, JSON or TSV | 2026-11-10 |
| grounding-permissions-unreviewed | Google Workspace | Gemini app access to Workspace apps (Calendar, Docs, Drive, Gmail, Keep, Tasks, Classroom); changes take up to 24 hours and need conversation history on | on (Classroom only for Education tenants) | Gemini for Workspace log events (named on Google's log events page; the setting page names no log) | 2026-11-10 |
| sensitivity-labels-absent | Microsoft 365 | DLP policy, location Microsoft 365 Copilot and Copilot Chat, condition sensitivity labels; the item still appears in citations; updates take up to four hours | no policy until created | Purview DLP alerts | 2026-11-10 |
| sensitivity-labels-absent | Microsoft 365 | Encrypting sensitivity labels; Copilot returns data from an item only when the user holds the EXTRACT usage right | no labels published until created | label metadata on the item | 2026-11-10 |
| sensitivity-labels-absent | Google Workspace | DLP for Gemini rule on Drive content (conditions include classification labels; actions Block data access or Audit only) | no rule until created | rule event logged (log name not stated on the page) | 2026-11-10 |
| restricted-search-unset | Microsoft 365 | Restricted Content Discovery, per site; changes discoverability, not permissions; not supported for OneDrive; sites over 500,000 items can take more than a week | off per site; needs a Copilot licence and SharePoint Advanced Management | Purview audit (enable, disable, justification) | 2026-11-10 |
| restricted-search-unset | Microsoft 365 | Restricted SharePoint Search, an allow list of up to 100 sites; retiring, with new enablement blocked from 2026-07-31 | off | none named | 2026-11-10 |
| restricted-search-unset | Google Workspace | No direct scope-restriction equivalent found in the 2026-11-10 read; see the 2026-12-30 note below on Workspace Studio (`control-gemini-sources-for-ws-flows`) | not applicable | not applicable | 2026-11-10 |

Two points from the vendor text change how a review should read these rows. Microsoft documents both interim controls as temporary and says neither changes permissions, so a user who already has access keeps it and an open document can still be summarised (Tier B, Restricted Content Discovery page, read 2026-11-10). And because Restricted SharePoint Search can no longer be newly enabled, a "No" on `restricted-search-unset` in a Microsoft tenant now points at Restricted Content Discovery and the licence it needs.

A permissions mistake is not the only way grounded retrieval exposes data. EchoLeak, CVE-2025-32711, was an AI command injection in Microsoft 365 Copilot that NVD scores 9.3 under Microsoft's CVSS 3.1 vector and 7.5 under NVD's own (published 2025-06-11, Tier A for the record), and the academic write-up describes one crafted email chaining a classifier bypass, reference-style Markdown that evaded link redaction, auto-fetched images and an allowed Teams proxy to reach exfiltration without user action (Tier B as a preprint, arXiv 2509.10540, submitted 2025-09-06, both read 2026-12-07). That is the case for treating the assistant as an egress path as well as a reader, which a permissions cleanup does not address. The delay figure in the Restricted Content Discovery row is also narrower than it reads: Microsoft says that on sites over 500,000 items an update "could take more than a week" to be reflected in search and Copilot, which describes the setting taking effect and says nothing about how long a corrected permission takes to show up in answers, so I would not borrow it as a propagation time. To get that number, measure permission propagation in a non-production tenant (change a permission, then record how long the assistant takes to stop citing or start citing the item), and label any production window as my estimate (Tier D) rather than reusing the Microsoft figure. For the default oversharing report, sites outside the top 100 need an assessment of their own, and I would pair that with the canary tests this family's gap names, at the level of asserting which planted item an assistant returns to a low-privilege user and which it does not (Tier D).

Microsoft 365 Copilot and Microsoft Purview settings rows, with licence and the record each produces, are in `analysis/configure-before-you-buy.md` under "Product settings as read 2026-12-20" (Decision 12); Google Workspace rows are not yet written.

## What this does not mean

It does not mean the assistant leaks data a user could not otherwise open, since both vendors document grounding as bounded by the user's own access. It does not mean a restriction or a label rule is a security boundary either, which Microsoft says plainly of its search restriction, so the end state is corrected permissions rather than a growing restricted list. The oversharing report finds what Microsoft says it finds within its documented scope of the top 100 sites; how much oversharing it misses in a given tenant is a question of efficacy that the vendor page does not answer and this repo has not measured.

## Gaps

- **Gap: assistant oversharing controls, measured**. No public, re-runnable measurement shows whether these controls keep planted content out of grounded answers, and the repo has no lab run on the family. **Needs**: an sdw-lab-benchmarks run in a Microsoft 365 developer tenant and a Google Workspace trial tenant that plants an overshared file, a labelled file and a file on a restricted site, then records for a set of prompts whether each assistant returns, cites or omits each item under each control state, with the propagation delay timed; plus a read of the connector permission documentation for the standalone enterprise assistants, which this stub does not cover.

## Notes

- Convergence stays `single-source` because no published standard at the pinned commit prescribes a grounding-source permissions review; the CoSAI controls are adjacent, not prescriptive.
- No `measurement-claims` rows, because the family has no lab result; the vendor defaults above are dated table rows, not re-runnable claims.
- 2026-12-07: the paragraph on EchoLeak, the propagation-time caveat and the measurement approach was added from the NVD record, arXiv 2509.10540 and the Restricted Content Discovery and DSPM pages, each read on that date; it adds no signal or grade, so `last-verified` does not move.
- 2026-12-30: DR-10 verification note (pins, Summary and `last-verified` unchanged). Beyond EchoLeak (`CVE-2025-32711`, already cited above; NVD scores Microsoft CNA v3.1 9.3 and NVD v3.1 7.5), verified 2025 and 2026 disclosures show connector-exfiltration and impersonation patterns across assistants: ServiceNow `CVE-2025-12420` ("BodySnatcher", Tier A MITRE CVE API, pub 2026-01-12, CNA v4.0 9.3 Critical; fixed in Now Assist AI Agents 5.1.18 and 5.2.19 and Virtual Agent API 3.15.2 and 4.0.4); Salesforce Agentforce ForcedLeak (September 2025, Noma Labs, no CVE assigned, Web-to-Lead indirect prompt injection exfiltrating CRM data via an expired allowlisted domain, mitigated server-side via HITL and Trusted URL changes); Atlassian Rovo zero-click bypass disclosed by PromptArmor and analyzed by CSA (August 2026, disabling the org "Web search" toggle left `URLReadTool` active; separate Varonis `RovoBlast` `rovoChatPrompt` flaw fixed server-side July 2026); and Microsoft Copilot Personal (Web) CoSnitch (`CVE-2026-24301`, Tier A MITRE CVE API, pub 2026-08-18, CNA v3.1 8.8 High; affects consumer Copilot Web, not Microsoft 365 Copilot Enterprise).
- 2026-12-30: DR-19 verification note (pins, Summary and `last-verified` unchanged). Primary vendor docs checked 2026-12-30 (Tier B) record audit schemas, retention splits, and permission-sync gaps: Microsoft Purview `audit-copilot` (`ms.date 2026-08-26`, `RecordType: 261`, `AccessedResources`, `Action`, `PolicyDetails`, `Status`, `XPIADetected`, `JailbreakDetected`, 180-day default retention per `audit-log-retention-policies`, `VIEW` plus `EXTRACT` required for encrypted items); Google Workspace Drive `item content accessed` (on by default since 2024-06-10), `Agent info` across Notebook (`2026-12-09`), `data_classification`, and Vault logs, and Workspace Studio (`control-gemini-sources-for-ws-flows`), where both `Allow Workspace and flow search` and `Allow Google web search` ship checked by default until disabled per OU or group; Glean explicitly documents no real-time permission sync, fail-open internal tenant-wide visibility on unresolvable groups in Frontify/Bloomfire, 400-day non-PII / 30-day PII / 270-day `scio-<projectid>-*` retention buckets, and `CHAT_CITATIONS` in the GCE Logs Data Dictionary without document body text; Slack AI checks permissions at request time, enforces a 2-year Enterprise Audit Log cap effective 2026-04-30, keeps 90-day search exports, logs `acting_agent: Slackbot`, and notes opt-out excludes future Slackbot releases; and Atlassian Rovo documents user-scoped Confluence/Jira trimming (the 2026-05-06 Teamwork Graph blog covers CLI audit logs, not general Rovo retrieval event schemas).
- 2026-12-31: DR-55 verification note (pins, Summary and `last-verified` unchanged). Additional Tier B vendor documentation checks: (1) Microsoft Purview Agent 365 (`ms.date 2026-05-01`) documents that newly created content does not inherit sensitivity labels or encryption from source items; (2) Google Workspace Updates (`2026-09-03`) states Gemini Notebook user data (notebooks, sources, chat histories) is stored globally without data regionalization and BigQuery export defaults off; (3) Slack Help Center `28244420881555` confirms unchecking "Always allow access to new AI features" does not block future Slackbot releases; (4) Atlassian Guard audit log retention post-`2026-10-01` is 365 days with Guard and 180 days without, and Rovo Studio caps selected-group agent creation at 10 groups; (5) `microsoft-365-copilot-privacy` `ms.date` refreshed to `2026-12-09`. Additional MITRE CVE API-verified 2026 Microsoft Copilot CVEs (Tier A; 0 in CISA KEV `2026.12.31`): `CVE-2026-50517` (M365 Copilot CWE-502 deserialization RCE, v3.1 `9.9`), `CVE-2026-118743` (Microsoft Copilot CWE-918 SSRF EoP, v3.1 `9.6`), `CVE-2026-80098` (Copilot Studio CWE-347, v3.1 `9.3`), `CVE-2026-59118` (Copilot Cowork CWE-285, v3.1 `9.3`), `CVE-2026-21520` (Copilot Studio CWE-77, v3.1 `7.5`), `CVE-2026-42824` (M365 Copilot CWE-77, v3.1 `6.5`), `CVE-2026-55145` (Outlook Copilot CWE-77, v3.1 `6.3`), `CVE-2026-55946` (Microsoft Copilot CWE-77, v3.1 `6.1`), and `CVE-2026-24299` (M365 Copilot CWE-77, v3.1 `5.3`); distinct non-enterprise targets include `CVE-2026-24301` (Copilot Web, `8.8`), `CVE-2026-41090` (Copilot for iOS, `9.3`), and `CVE-2026-48561` (Edge Copilot Android/iOS, `9.6`).
- `revalidate-by` is about four months out because one row is a control Microsoft is retiring, with new enablement already blocked, the DSPM row is documented on a classic page that Microsoft says a new DSPM replaces, and vendor defaults move on release cycles.

## Sources

Tier A
- CoSAI, secure-ai-tooling `risk-map/yaml/controls.yaml` and `risks.yaml` at commit `622605a1`, https://github.com/cosai-oasis/secure-ai-tooling (controlAgentPluginPermissions, controlUserDataManagement, riskSensitiveDataDisclosure).

- NIST NVD, CVE-2025-32711, https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2025-32711, read 2026-12-07.
- MITRE CVE API records (DR-55 batch, 2026-12-31): `CVE-2026-50517`, `CVE-2026-118743`, `CVE-2026-80098`, `CVE-2026-59118`, `CVE-2026-21520`, `CVE-2026-42824`, `CVE-2026-55145`, `CVE-2026-55946`, `CVE-2026-24299`, `CVE-2026-24301`, `CVE-2026-41090`, `CVE-2026-48561`, https://cveawg.mitre.org/api/cve/<CVE-ID> (0 in CISA KEV `2026.12.31`).


Tier B, preprint

- Reddy and Gujral, "EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System", arXiv 2509.10540, https://arxiv.org/abs/2509.10540, a preprint read at the abstract on 2026-12-07.

Tier B (vendor documentation of what a feature does; all read 2026-11-10)
- Microsoft Learn, "Data, Privacy, and Security for Microsoft Copilot", https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy
- Microsoft Learn, "Restrict discovery of SharePoint sites and content", https://learn.microsoft.com/en-us/sharepoint/restricted-content-discovery
- Microsoft Learn, "Restricted SharePoint Search", https://learn.microsoft.com/en-us/sharepoint/restricted-sharepoint-search
- Microsoft Learn, "Microsoft Purview DSPM for AI (classic)", https://learn.microsoft.com/en-us/purview/dspm-for-ai
- Microsoft Learn, "Microsoft Purview DLP for Microsoft 365 Copilot and Cowork", https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about
- Microsoft Learn, "Learn about sensitivity labels", https://learn.microsoft.com/en-us/purview/sensitivity-labels
- Google Workspace Admin Help, "Generative AI in Google Workspace Privacy Hub", https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub
- Google Workspace Admin Help, "Control Gemini App access to Workspace services", https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/turn-google-apps-in-gemini-on-or-off
- Google Workspace Admin Help, "About DLP for Gemini", https://knowledge.workspace.google.com/admin/security/about-dlp-for-gemini
- Google Workspace Admin Help, "Gemini for Workspace log events", https://knowledge.workspace.google.com/admin/reports/gemini-for-workspace-log-events
