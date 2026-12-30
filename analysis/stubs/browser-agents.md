---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [browser-agent-unscoped, browser-agent-record-absent]
surfaces: [S3]
pins:
  - "Chrome Enterprise (Gemini in Chrome), Claude in Chrome and Comet admin documentation as read 2026-11-29"
summary-section: "Summary for the review"
last-verified: 2026-11-29
maintenance: frozen
status: EMERGING
---

# AI agents that act in the browser (S3): declared gap

Evidence tier: Mixed, B for what three vendors' admin pages document their scoping controls do, D for the reading that none of those pages describes an action record and for every judgement about what to do meanwhile.

## Summary for the review

Frozen reference: not revalidated since 2026-11-29. This document is outside the maintained core (`analysis/revalidation-and-pins.md`, "Maintained and frozen documents"), so the weekly review does not re-check it; read its defaults and pins as of that date and check any you act on against the current source.

This document is a stub: it rests on three vendors' admin documentation and on nothing this repo has measured. A browser agent acts with the user's own signed-in sessions, so identity logs show the user, and none of the three admin pages read for this stub says that the agent's actions are logged or exported. The nearest standards-body list is the OWASP Top 10 for Agentic Applications already pinned in `revalidation-and-pins.md`, which this stub has not mapped to browser agents.

1. Decide per browser agent whether it is allowed, and scope it by site allowlist or blocklist from the admin tier. Effort S. Tier B (vendor admin documentation).
2. Pin the agent to the organization's sign-in where the product has such a setting, so a personal account cannot be used on a managed browser. Effort S. Tier B (one vendor documents it).
3. Treat per-site overrides as inventory items, since one product documents that a per-domain setting overrides the global one. Effort S. Tier B.
4. Until a vendor documents an action log, take whatever evidence the browser-management or secure-web-gateway layer already gives, and record in the review that the browser agent's action record is "not available", not "clean". Effort S. Tier D.

## Why this matters

The consumer reading in [surface-ownability.md](../surface-ownability.md) gives the organization little to own on S3, and the browser surface routed only to shadow-AI inventory and tenant-restriction rows before this stub. An agent that clicks, navigates and fills forms inside a signed-in browser reaches whatever the user can reach, with the user's cookies, and the systems it touches see the user; one of the three products also documents that, with the user's permission, its agent can use Google Password Manager to sign in to sites (Tier B, Chrome Enterprise help, read 2026-11-29). A review that says nothing here would be read as a clean result.

## What three admin pages document

All three were read on 2026-11-29 at the publisher, and each row is what the page says, with no inference from silence beyond the last column (Tier B for the controls).

| Platform family | Setting | Default | Where the record lands | last-checked |
|---|---|---|---|---|
| Chrome Enterprise, Gemini in Chrome auto browse | Policies `GeminiActOnWebSettings`, `GeminiActOnWebAllowedForURLs`, `GeminiActOnWebBlockedForURLs` | Off by default for managed users; `GeminiActOnWebSettings` can enable it for the Workspace editions the page lists | No statement on this page about logging or export of the agent's actions | 2026-11-29 |
| Claude in Chrome, Team and Enterprise plans | Organization enable toggle; site allowlist and blocklist; Chrome enterprise policy `forceLoginOrgUUID` limiting which organization the extension can be used with | On by default for Team plans, and for Enterprise plans unless an owner has disabled it; off until an owner turns it on in organizations that have enabled HIPAA | No statement on this page about an admin audit log or export of the agent's actions; the page says the side panel runs as a Cowork session (on Enterprise plans once an owner has enabled that) and that side-panel sessions are saved to the user's history | 2026-11-29 |
| Comet Assistant, enterprise | Global browser-control permission and an "Always Allow" option that lets the assistant act without confirming; per-domain Browser Control, Read Only or No Access, which the page says "override the global assistant permissions" | Not recorded on the page | No statement on this page about a record of assistant actions; the separate Comet Telemetry page lists seventeen fields about the user, device, browser, extension count and policy count, and no assistant actions | 2026-11-29 |

The override in the third row cuts both ways, which is why action 3 treats per-domain entries as inventory: the page says that with the assistant disabled globally, a domain set to Browser Control or Read Only still lets it control or read that domain. A user's own session history, where one product keeps it, is the user's record and not an export the organization holds.

## What this does not mean

It does not mean these products keep no record of agent actions. It means the admin page named in each row does not describe one, and a vendor may document an audit log on another page that this stub has not read, including an organization-level activity or compliance feed for its assistant, such as the ones [telemetry-by-surface.md](../telemetry-by-surface.md) lists, which were not read for browser actions. It also does not mean a site allowlist is a record: scoping says where the agent may act and nothing about what it did there.

## Gaps

- **Gap: browser-agent action record**. No vendor admin page read documents a log of what the browser agent did. **Needs**: a dated read of each vendor's audit documentation, and one lab run that drives a browser agent through three actions and looks for them in the browser-management and identity logs.

## Notes

- Convergence is `single-source`. The three pages agree that site scoping exists and none was read against the others for equivalence, so the table lists them and claims no common design.
- Any vendor statement about telling human sessions from agent sessions, or about how well a product resists prompt injection, is a vendor efficacy claim (Tier C, bias flagged) and is not used here.
- The choice to record "not available" where no action log is documented is my judgement (Tier D, 2026-11-29).
- Each page was read as full page text on 2026-11-29, and each was checked for any mention of logging, auditing or exporting the agent's actions before its last column was written.
- 2026-12-30: pointer note from primary verification (frozen stub; no `last-verified`, Summary, table or Gap changed): OpenAI ChatGPT Atlas sunset on 2026-08-09; `claude.com` Compliance API docs now include `claude_in_chrome` beta local session transcripts (`read:compliance_user_data`, Enterprise; standard Audit Log CSV/console exports and full browser activity logs/images remain excluded); Perplexity `comet_agent_action` is gated to `>= 50` Enterprise Pro or `>= 1` Max seats (webhook-only `url`/`action_params`); Microsoft Learn documents `EdgeEntraCopilotPageContext`; `CVE-2025-9611` (Playwright MCP `< 0.0.40`, CVSS v4.0 `7.2`, DNS rebinding) is verified in MITRE CVE API; and Roesner & Kohlbrenner (ICLR 2026 Agents in the Wild) tested 7 agentic browsers against Same-Origin Policy assumptions.
- 2026-12-30: DR-21 addendum (frozen stub; no `last-verified`, Summary, table or Gap changed): OpenAI also retired Operator and Agent Mode into unified Chat & Work plus a cloud browser (2026-12-14). Active frameworks checked 2026-12-30: `microsoft/playwright-mcp` `v0.0.88` (2026-12-17, Apache-2.0), `browser-use` `1.0.12` (2026-12-08, MIT), and `browserbase/stagehand` `4.5.0` (2026-12-16, MIT); `facebookresearch/wasp` is archived (last pushed 2026-04-13). Additional MITRE-verified CVEs (Tier A): `CVE-2025-47241` (`browser-use < 0.1.45`, CVSS v3.1 `4.0`), `CVE-2026-54309` (`@n8n/mcp-browser < 2.25.7 / 2.26.2`, CVSS v4.0 `8.8`), `CVE-2026-136441` (Bytebase DBHub MCP, CVSS v3.0 `9.8`), `CVE-2026-129995` (`mcp-ssh-manager < 3.8.5`, CWE-78, CVSS v3.1 `8.8`), `CVE-2026-125271` (`awslabs.aws-api-mcp-server < 1.5.1`, CVSS v3.1 `7.8` / v4.0 `8.5`), and `CVE-2025-31259` (macOS full-screen screenshot capture, CVSS v3.1 `7.8`). OS controls checked (Tier B): macOS 15.4+ `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY` (notify-only), Windows 11 `WindowsAI` CSP (`AgentConsentDuration` 720-hour default, `WDA_EXCLUDEFROMCAPTURE`). Benchmarks: WASP (`arXiv:2504.18575v3`), BrowserART (`arXiv:2410.13886v2`, ICLR 2025), OSWorld (`arXiv:2404.07972v2`), OSWorld 2.0 (`arXiv:2606.29537v2`), and StepJack (`arXiv:2608.06477v2`).

## Sources

Tier B, vendor documentation of what a feature does (all read 2026-11-29):

- Google, Chrome Enterprise and Education Help, "Gemini in Chrome", https://support.google.com/chrome/a/answer/16291696 (no date on the page)
- Anthropic, "Claude in Chrome admin controls", https://support.claude.com/en/articles/13065128-claude-in-chrome-admin-controls
- Perplexity, "Managing Comet Assistant permissions", https://www.perplexity.ai/help-center/en/articles/13531023-managing-comet-assistant-permissions (last modified 2026-09-07 per the page)
- Perplexity, "Comet Telemetry", https://www.perplexity.ai/help-center/en/articles/13617928-comet-telemetry (last modified 2026-09-14 per the page)
