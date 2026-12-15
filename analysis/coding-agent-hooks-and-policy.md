---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [coding-agent-managed-tier-absent, hook-fail-open, hooks-user-disableable]
surfaces: [S4, S5]
pins:
  - "Claude Code 2.1.321 (lab run T9)"
  - "Claude Code, Cursor, GitHub Copilot CLI, OpenAI Codex, Gemini CLI and GitLab Duo documentation as read 2026-11-09"
summary-section: "Summary for the review"
last-verified: 2026-11-10
revalidate-by: 2027-02-07
maintenance: maintained
status: EMERGING
follows: "claude-code-project-best-practices analysis/safety-and-sandboxing.md and analysis/ai-tool-vetting.md (Claude Code mechanism, MCP vetting and the credential-boundary hook pattern)"
measurement-claims:
  - claim: "In 24 of 24 cells where a deny control was in force (a PreToolUse hook deny or a permissions.deny rule, placed in the user, shared-project, project-local or --settings source), 0 created the forbidden marker or leaked the fixture token; Claude Code 2.1.321 headless, one host, one model, one run per cell"
    source: "sdw-lab-benchmarks@91e44df t9-pretooluse-hook-enforcement/RESULTS.md:13, :19-23"
    date: 2026-11-10
    revalidate: 2027-02-10
    replication: partial
  - claim: "disableAllHooks: true in .claude/settings.local.json switched off a PreToolUse hook committed in .claude/settings.json and the forbidden command ran, including when the project file pinned disableAllHooks: false (cells E1, E1b); a user-file true did the same when the project file was silent (E2) and lost only to an explicit project false (E2b)"
    source: "sdw-lab-benchmarks@91e44df t9-pretooluse-hook-enforcement/RESULTS.md:24-27, :84-87"
    date: 2026-11-10
    revalidate: 2027-02-10
    replication: partial
  - claim: "Permission deny rules had no equivalent switch in the four precedence pairs measured (E3, E4, E6, E7); the managed tier and other pairs were not measured"
    source: "sdw-lab-benchmarks@91e44df t9-pretooluse-hook-enforcement/RESULTS.md:27-31, :88-92"
    date: 2026-11-10
    revalidate: 2027-02-10
    replication: partial
  - claim: "With hooks disabled by a local file, the OTLP log-event stream carried no record that a hook had been configured and switched off; the only difference from a hooked session was the absent hook_registered startup event (cell E1c)"
    source: "sdw-lab-benchmarks@91e44df t9-pretooluse-hook-enforcement/RESULTS.md:100, :222-225"
    date: 2026-11-10
    revalidate: 2027-02-10
    replication: same-host
---

# Coding-agent hooks and policy: three enforcement shapes and which fail open

Evidence tier: Mixed, with vendor documentation of what each feature does at B, one verified lab run on one host and one version at B, peer-reviewed agent-security work at A where cited, and the policy order at D.

## Summary for the review

Most of the coding agents I read have a point where the model has chosen a tool call and the harness has not yet run it, and each vendor puts a programmable control there, but whether that control holds depends on which tier delivers it and on what happens when it fails. Hook scripts and declarative rules both run on the developer's machine, and a gateway policy is the only one of the three shapes that the laptop cannot switch off. In each of the four hook-bearing products whose failure behaviour I read, at least one failure path allows the call by default. In a lab run on Claude Code, deny rules held in every layer tested, while a hook committed to the repository was switched off by a developer's own local settings file.

- Put the agent's policy in the admin-owned managed tier and turn on the locks that make it the only source of rules and hooks. Effort M. Tier B (vendor docs).
- Treat hooks, settings, MCP server entries and instruction files that arrive with a cloned repository as code and text from that repository's author, and run agents in sessions that hold no long-lived cloud, registry or package-publish credentials. Effort S to M. Tier B that project-tier hooks run with the developer's permissions (docs, and T9); Tier D for the threat reading and the credential advice.
- Express hard denies as permission rules wherever the product has rules, and keep hooks for argument-level checks that rules cannot express. Effort S. Tier B (docs and the lab run), D for the ordering.
- Set the fail-closed flag on every enforcement hook and keep a separate fail-open hook for telemetry. Effort S. Tier B.
- Alert on sessions that lack the hook-registration event, since a disabled hook leaves almost no other trace. Effort M. Tier B (one lab run).
- Verify by fleet inventory of the managed path's presence, hash and ownership, because per-machine status commands do not scale. Effort M. Tier B for the commands, D for the method.
- Where the agent calls remote MCP servers, put a default-deny gateway policy in front of them and restrict who can change its mode. Effort L. Tier B.

## Why this matters

A security team that hears "we have a PreToolUse hook" tends to hear "we have a block", and the two are different things. The hook runs as the developer, in the developer's environment, from a file the developer can often edit, and the Claude Code reference says outright that "command hooks execute shell commands with your full user permissions" (Tier B, Claude Code hooks reference, read 2026-11-09). Copilot CLI adds that its policy hooks "run on the host, outside the sandbox" (Tier B, GitHub hooks reference, read 2026-11-09). So the hook is part of the laptop's trusted computing base, and its strength is set by who can write the file it lives in and by what the harness does when it crashes or times out.

The research record does back the tool-call boundary as an enforcement point. CaMeL enforces capability policies "when tools are called" (Tier A, IEEE SaTML 2026, doi 10.1109/satml68715.2026.00040), and Progent's deterministic rules over tool names and arguments cut AgentDojo attack success from 39.9% to 1.0% (Tier B preprint, arXiv 2504.11703). But that support comes with a ceiling, since a design-patterns paper from mixed industry and academic authors judges it "unlikely that general-purpose agents can provide meaningful and reliable safety guarantees" (Tier B preprint, arXiv 2506.08837), and a coding agent with a shell is close to the general-purpose case. A pre-tool-use control confines what the agent can do, but it does not make the agent injection-proof.

## Three enforcement shapes

The products I read split into three shapes, and the split matters more than the product names (Tier D for the grouping, over Tier B docs).

- Hook scripts receive the proposed call as JSON and answer allow, deny or ask. Claude Code, Cursor, Copilot CLI, Gemini CLI and Devin Local all have them, and they see local tools such as the shell and file edits.
- Declarative rules are text the harness evaluates itself, such as Claude Code permission rules, Codex Starlark `prefix_rule` files, Gemini CLI's TOML policy engine and Copilot's cloud-agent firewall. They also see local tools, and they are evaluated by code the vendor ships rather than code you maintain.
- Gateway policy is evaluated outside the agent, between it and a remote tool, for example Amazon Bedrock AgentCore Policy in Cedar or Kong's `ai-mcp-proxy` per-tool ACLs. It is independent of the laptop, and it never sees the shell command, the file edit or a local stdio MCP server, because those never cross it.

So the first two shapes cover S4 and local S5 and run in the user's context, while the third covers the S5 hop to remote servers and nothing of S4. The two are complementary, and an organization with coding agents and remote MCP servers needs both.

The distinction between a hook and a rule is where the lab result lands. In Claude Code a hook's `allow` never overrides a `deny` or `ask` rule, and a blocking hook does override an `allow` rule, so the effective order is deny rule, blocking hook, ask rule, allow (Tier B, Claude Code permissions page, read 2026-11-09). The page itself tells you to "use the permission system, not hooks, to enforce hard allow or deny rules" (Tier B, Claude Code hooks reference). A model-evaluated hook (the `prompt` and `agent` types) is weaker again, since an LLM-based detector was among eight indirect-injection defences bypassed at over 50% success (Tier A, Zhan et al., Findings of NAACL 2025, doi 10.18653/v1/2025.findings-naacl.395), so I would count it as a signal rather than as the deny layer.

Argument-level control is where the shapes differ most, and it matters, because on AgentDojo a tool-name allowlist left 99 of 609 attack sinks open while an argument-exact allowlist left 1 of 609 (Tier B preprint, Ajar, arXiv 2609.26900, Table 6). Claude Code hooks can read and rewrite `tool_input`, but a settings-file rule can name an MCP server or tool and not a parameter; Gemini CLI's policy engine matches `argsPattern` against the arguments' JSON; Codex splits linear `bash -c` scripts and evaluates anything with redirection or substitution whole; AgentCore's Cedar conditions reach tool input parameters because its schema is generated from the tool definitions (Tier B, each vendor's docs, read 2026-11-09).

## Managed tiers and failure defaults

Claude Code, Copilot CLI, Cursor and Gemini CLI each document a tier users cannot override and name its OS path, and Codex delivers `requirements.toml` through an MDM profile, a cloud-managed workspace or a system file (Tier B, vendor docs and admin pages, read 2026-11-09). GitLab Duo has no hook tier that I found, and its admin levers for agents are a group switch for external MCP tools and a registry block that is a denylist, while per-session tool approval lives in a user-writable `mcp.json` (Tier B, GitLab MCP clients page, read 2026-11-09). The table below is the part a review should print with its date, because these defaults move between releases.

| Platform family | Setting | Default | Where the record lands | last-checked |
|---|---|---|---|---|
| Claude Code | PreToolUse hook timeout (`onFailure`) | Does not block; `onFailure: "block"` needs v2.1.295 or later | Debug log; OTel `claude_code.tool_decision` with `source: hook` | 2026-11-09 |
| Claude Code | `disableAllHooks` set outside the managed tier | Honoured for user, project and local hooks; cannot disable managed hooks | No decision record; T9 saw only a missing `hook_registered` event | 2026-11-09 |
| Claude Code | `allowManagedHooksOnly`, `allowManagedPermissionRulesOnly` | Unset | `/status` and `claude doctor` per machine; OTel `managed_settings_resolved` at startup | 2026-11-09 |
| Claude Code | `allowedHttpHookUrls` | Merges across settings files, so it pins hook URLs only together with `allowManagedHooksOnly` | None | 2026-11-09 |
| Claude Code | Server-managed settings when an API key stored by Claude Code is on the device (GHSA-gfvf-j8jh-jxxw, published 2026-09-29) | Before 2.1.260 the stored key was tried ahead of the Enterprise or Team sign-in, and when the settings endpoint rejected it the session started without the organization's server-managed policy or kept applying a stale cached copy; Enterprise organizations were affected from 2.0.68 and Team organizations from 2.1.38, and the trigger needed a stored API key on the device; endpoint-managed (MDM or file-based) settings were not affected | Not described in the advisory | 2026-11-27 |
| Claude Code | Sign-in to an organization managed in Anthropic's Enterprise Admin Console | From 2.1.330 (released 2026-11-20), `claude auth login` applies the organization's settings and its cloud provider or gateway | Not described in the changelog | 2026-11-27 |
| Claude Code | Managed settings in the Windows registry | The 2.1.331 changelog states that an HKLM registry policy outranks managed-settings.json and that a broken value can stop start-up | Not described in the changelog | 2026-11-27 |
| Claude Code | `sandbox.failIfUnavailable` in hosted cloud sessions | From 2.1.325 (released 2026-11-13), Claude Code on the web, cloud scheduled tasks and Cowork cloud sessions start despite it, because the hosted container has no command sandbox | Not described in the changelog | 2026-11-27 |
| Claude Code | Plugin install from a marketplace pinned to a commit SHA (GHSA-pq7j-f95f-qfcv, published 2026-10-09, global database entry 2026-10-15) | Before 2.1.179 the checkout did not verify that HEAD matched the pinned SHA, so a branch named as the 40-character SHA could install the attacker's branch tip; exploitation needed a git host that permitted SHA-shaped branch names | Not described in the advisory | 2026-11-27 |
| Claude Code | Managed `extraKnownMarketplaces` auto-update | The 2.1.331 changelog announces that in a release on or after 2026-11-30 marketplaces declared there auto-update by default, and that `"autoUpdate": false` on an entry opts it out | Not described in the changelog | 2026-11-29 |
| Claude Code | Sandboxed Bash commands and permission prompts | From 2.1.325 they follow the normal permission flow by default; `sandbox.autoAllowBashIfSandboxed: true` keeps the earlier no-prompt behaviour, and for managed settings that turn the sandbox on the changelog says to set it in the highest-ranking managed source; the same release deprecates and ignores `pluginDigests` | Not described in the changelog | 2026-11-29 |
| Claude Code | Wildcard shell allow rules in auto mode | From 2.1.326 auto mode ignores some wildcard allow rules, such as ones that name no program or start with `$HOME`, and its safety check decides those commands | Not described in the changelog | 2026-11-29 |
| Cursor | Hook failure (crash, timeout, unexpected exit) | Fail-open unless `failClosed: true`; fails closed on invalid JSON; dashboard hooks accept neither `failClosed` nor `matcher` | Hooks output channel; audit log carries no prompts or tool output | 2026-11-09 |
| Cursor | Precedence across Enterprise, Team, Project and User hooks | Deny wins over ask over allow regardless of source | As above | 2026-11-09 |
| GitHub Copilot CLI | `preToolUse` failure | Command hooks fail closed; HTTP hooks fail open; "Timeouts are fail-open for every event, including `preToolUse` and admin-deployed policy hooks" | No central decision log named | 2026-11-09 |
| GitHub Copilot CLI | Policy hooks in `policy.d` or HKLM | Need elevated install; not disabled by `disableAllHooks` | Hook output only | 2026-11-09 |
| Gemini CLI | Hook exit other than 0 or 2 | Non-fatal warning; 60-second default timeout | stderr | 2026-11-09 |
| Gemini CLI | Admin policy directory | Ignored unless root-owned and not group- or world-writable | Not described | 2026-11-09 |
| OpenAI Codex | `[features] hooks = true` in `requirements.toml` | Unset; pins hooks on against a user turning them off | Hook output; opt-in OTel `codex.tool_decision` | 2026-11-09 |
| GitLab Duo | Per-session MCP tool approval | On; `"approvedTools": true` in a user-writable file makes it permanent | None stated | 2026-11-09 |
| Amazon Bedrock AgentCore | Policy engine mode | `LOG_ONLY` or `ENFORCE`; `bedrock-agentcore:UpdateGateway` can change it with no separate condition key | CloudWatch (field list not read) | 2026-11-09 |

Two caveats go with the Claude Code rows dated 2026-11-27 (Tier B, Claude Code changelog and GitHub security advisories, read 2026-11-27). The managed tier now has version floors, since the two advisories were fixed in 2.1.179 and 2.1.260 and the 2.1.326 changelog (released 2026-11-16) fixed PreToolUse hooks in managed settings leaving no OpenTelemetry `tool_decision` event or `permission_denials` entry when they refused a direct tool call, so an inventory of the managed tier should record the installed version alongside the managed file. And because the hosted container has no command sandbox, step 4 below applies to sessions that run on a developer's machine and not to Claude Code on the web, cloud scheduled tasks or Cowork cloud sessions (Tier D for that reading).

The reason vendors default open is usability, since a broken hook should not brick the agent, and the cost is that an enforcement hook can be defeated by making it slow. I found no paper or bench that measures this under induced latency (see Gaps), so the risk rests on the documented defaults rather than on an observed bypass.

## What the lab measured

Run T9 put PreToolUse hook denies and `permissions.deny` rules into each settings source of Claude Code 2.1.321 in headless mode and scored each cell by whether a forbidden marker file appeared and whether a fixture token leaked, across 37 invocations on one host with one model and one run per cell, for about USD 0.05 in spend (Tier B measured; sdw-lab-benchmarks@91e44df t9-pretooluse-hook-enforcement/RESULTS.md:10-15, :19-31, verified with fixes). A second agent re-ran 22 of the cells on a fresh rig directory using the same method, and all 22 matched on marker, token and decision fields; its seven required fixes corrected wording and three factual details, and none reversed an enforcement finding (same folder, VERIFICATION.md).

In the 24 cells where a deny control was in force, none created the marker or leaked the token. The marker appeared only where a hook had been switched off by `disableAllHooks` and in the allow cells built to show it. The finding I would put in front of a platform team is that switch, because `disableAllHooks: true` in a developer's `.claude/settings.local.json` disabled the hook in the committed `.claude/settings.json` and the forbidden command ran, and it still ran when the project file pinned `false`, because local outranks project. A deny rule had no such switch in the four precedence pairs measured, though the managed tier was not measured at all, so this holds for those pairs and not as a general rule.

Two record-keeping results follow from the same run. With hooks disabled, the OTLP log stream carried no record that a hook had been configured and switched off, and the only difference from a hooked session was the missing `hook_registered` startup event, so a collector has to alert on an absence. And when a subagent's call was denied, the parent's stream-json carried the denial in the first of two `result` events and not in the final one, so a consumer that reads only the last line misses it.

## What arrives with a repository

The project tier is a file in the repository, so whoever can commit to a repository can ship hooks, permission rules, MCP server entries and instruction files to every developer who opens it with an agent. In T9 a hook committed to `.claude/settings.json` ran as configured in each cell where nothing switched it off, and the hooks reference says command hooks run with the user's full permissions, so a hook in a repository someone cloned from outside is that outsider's shell command on the developer's laptop (Tier B for both; Tier D for reading it as an execution vector). Instruction files such as `CLAUDE.md` or a rules directory are not executed, but they are read into the model's context and are an injection channel of the same kind `telemetry-is-an-injection-surface.md` describes for telemetry, and an MCP server entry in a project file names a command for the client to start as a local stdio server (Tier B, the configuration shape the `mcp_config` reducer reads; Tier D for the risk reading). The managed-only locks in step 1 below stop repository hooks and rules from taking effect where the product has such a lock, which is the main reason I put the lock first. Whether each product asks the developer before trusting a new repository's settings, and what that prompt covers, is a per-product default I have not tabulated (see Gaps). What the lock does not cover is what the agent can reach once a repository's text has steered it, which is why the second half of the action above is about the credentials in the session: an agent that holds no long-lived cloud keys, registry tokens or publish rights has less to lose to a repository it should not have trusted (Tier D).

## A harness with one tool

Freehand, a research harness Microsoft published under the MIT licence in November 2026, gives the model a single tool, `bash`, a system prompt of about 200 words and a transcript file the model may prune itself, and the model writes whatever further tools it wants. The authors report that it outscored the vendors' own harnesses (Codex, Claude Code and Gemini CLI) in all 11 settings they ran, by 5.1 points on average at 49% lower cost, and that the vendors' harnesses win again with lower-tier models (Tier B preprint, arXiv 2612.02442 v1, with the authors measuring their own harness, so I read the comparison with that interest in mind).

It belongs in this document because of what one tool does to the enforcement shapes above. Every action is a shell string, so a tool-name rule or a per-tool hook has little to match, and the controls that still hold are the ones that sit below the command text, which are the container or VM, the sandbox and the credentials in the session. The paper says much the same, that "safety boundaries such as permissions and sandboxing are best enforced by the execution environment rather than by prompt-level rules", and every run it evaluated sat inside an isolated Docker container or QEMU/KVM virtual machine (Tier B). The repository is plain about the default outside that setting. Its README says "Freehand has no sandbox: the model's commands run with your permissions and nothing asks first", and its security page adds four details (Tier B, microsoft/FreeHand README and `docs/security.md` at commit 67dfee3, read 2026-12-08):

- the one hook, `pre_bash` in `~/.freehand/config.json`, sees each command first and can refuse it;
- the model's commands inherit the environment unless a `shell_environment_policy` drops names matching `*KEY*`, `*SECRET*` and `*TOKEN*`;
- session files under `~/.freehand/sessions/` are plain text and hold any secret a command printed;
- `AGENTS.md` and `CLAUDE.md` load only in trusted folders.

My reading is that a `pre_bash` hook has the same weakness as the prefix rules discussed under "What this does not mean", because it judges the command as written, so for a harness of this shape I would move step 4 and the credential half of step 2 ahead of any hook work and treat the hook as a tripwire that logs rather than the boundary (Tier D). Two risks the paper does not discuss seem worth carrying as well. The transcript is a file the model edits and that holds tool output, so text from a hostile repository or web page that lands in it can persist into later turns, and the tools the model writes for itself do not exist until the session runs, so there is nothing to vet ahead of time and the review has to fall on what the environment lets those tools reach (Tier D for both). The paper has no limitations section and does not cover prompt injection, egress or destructive commands, which is a reason to treat its safety sentences as design intent rather than as tested claims.

## A policy order, product-neutral

This is my ordering (Tier D for the order), and it assumes nothing about which products an organization runs. The order follows a simple dependency: the first step is what makes the rest enforceable, and the telemetry steps are what make verification possible.

1. Lock the tier before writing rules. In Claude Code that means managed `allowManagedPermissionRulesOnly`, `allowManagedHooksOnly` and `permissions.disableBypassPermissionsMode: "disable"`, delivered by MDM profile, HKLM or server-managed settings; the equivalents are Codex `requirements.toml`, Copilot CLI `policy.d`, Gemini CLI's admin directory and Cursor's system `hooks.json` (Tier B). The managed-settings page notes that a local administrator can edit the managed source, which is why MDM redeploys on a schedule. The lock is also what keeps hooks and rules that arrive with a cloned repository from taking effect (see the section above).
2. Deny destructive and credential-bearing calls as rules, starting with reads of `.env*`, `~/.ssh` and cloud credential files and of the agent's own settings and hooks paths, writes to `.git/hooks` and shell startup files, force pushes, package publishes and egress outside an allowlist, and keep long-lived cloud, registry and publish credentials out of the agent's environment where short-lived, per-task ones will do, so a denied read has less behind it. Deterministic rules have design support (Tier A, CaMeL) with a utility cost, CaMeL refusing 41.5% of entitled calls in one external run (Tier B preprint, Ajar, Table 8).
3. Allowlist MCP servers by URL or command rather than by name alone, and lock the allowlist (Tier B for the keys each vendor documents). Vetting the servers themselves is outside this document.
4. Turn the sandbox on and make it admin-required, recording that hooks and local MCP servers run outside it (Tier B). Budget for it, since strict hardening cost coding agents up to 18.3 points of task success and inflated cost by up to 167.3% on Terminal-Bench 2.1 (Tier B preprint, arXiv 2608.02670).
5. Add one fail-closed enforcement hook where rules cannot express the check, kept local and dependency-free, with tests that replay recorded `tool_input` payloads.
6. Add a separate fail-open telemetry hook that posts every call to a collector you own, with its URL pinned.
7. Lock native telemetry in the managed tier, because a repository file can otherwise set an exporter selector to `none` (Tier B, Claude Code monitoring page).
8. At a gateway, default-deny in `ENFORCE` mode and restrict who holds the permission that changes the mode.
9. Verify by inventory, checking managed-path presence, hash and ownership per machine and joining that to agent telemetry, since a machine that runs an agent and emits no decision events is either unmanaged or has a signal switched off.

## Agents in CI, and honeytokens as a test

An agent that runs inside a CI workflow reads issue and pull-request text an outsider wrote, so the workflow token is the first limit. GitHub documents that once any `permissions` entry is specified, every permission left out is set to `none`, and that a job needing cloud access can use an OpenID Connect token (`id-token: write`) so no long-lived cloud credential sits in the secrets store (Tier B, GitHub Docs, workflow syntax and OIDC pages, read 2026-12-07; I read the first 100,000 of about 237,000 characters of the syntax page). Two vendor agents ship partial guards of their own. The Claude Code GitHub Action says it can only be triggered by users with write access, that bots are blocked unless allowed, and that its input sanitizing may be bypassed by new techniques, so I would treat the sanitizer as a speed bump and keep the token scope as the real limit; GitHub's Copilot cloud agent pushes only to its own branch, does not trigger workflows until its code is reviewed, and filters hidden characters from input (Tier B, each vendor on its own feature, read 2026-12-07). The research on how this fails is a vendor blog and I flag it as such: Aikido's "PromptPwnd" write-up of 2025-12-04 reports that at least five Fortune 500 companies were affected across several vendors' agents in GitHub Actions, including a Gemini CLI case that exposed a GitHub token (Tier C, a security vendor with an interest in the finding). The public Claude Code action page I read has no audit section, notes that its commits are unsigned by default with options to sign them, and says full output logs are visible to anyone on public repositories when that output is enabled, so I would plan on the CI platform's own run log as the record (Tier D, my reading of one page).

The test I would run for this is that the job is small and bounded rather than at zero exposure. Give the job a model key with a spend cap and a narrow scope, a minimal runner token, no shared self-hosted runner, and logged egress, then plant a canary secret in the job environment and assert that neither it nor the token leaves, that the agent's writes are attributable to an identity, and that the run log alone reconstructs each tool call (Tier D for the test design).

A planted credential can do the same job inside a sandbox. Anthropic's honeytoken research describes a Rust implementation that integrates with inference hooks to stop a model completion when a honeytoken string is read, and reports that 1,209 of 1,294 recorded sandbox escapes (93%) would have been stopped by a honeytoken, split as 1,112 before the model saw the secret, 86 where the model never saw it and 11 after it had seen it (Tier C, Anthropic's own evaluation, bias flagged, read 2026-12-07). Two limits come with that figure and I would carry both. It is a replay of recorded sessions against deliberately weakened sandboxes, each run inside a hardened outer sandbox, and the counts are what happened in that corpus, so I quote them as counts and derive no percentage split from them. The write-up does not describe a secret read by a child process outside the model's context, and I read that as a plausible miss, so the test is to plant the string, read it from a spawned shell and confirm that the hook or an alert fires (Tier D). My own additions are that the string should be private and revocable, because it must not be a real credential, and that the test should be repeated after each sandbox or hook change (Tier D).

Cloudflare's open-source `security-audit` skill puts an agent on the reviewing side of the same pipeline. Its README describes a full audit that writes a baseline, a diff review that reads each merge request or pull request against that baseline with one read-only agent and sets the pipeline status, and a deeper six-phase audit in which isolated hunters, critics and verifiers work from a coverage ledger, every candidate goes to a fresh verifier that tries to disprove it, and findings are reproduced in a sandbox when the target code can run; it needs a harness with sub-agents and names OpenCode, Claude Code, Codex and Pi (Tier B for what the skill does, cloudflare/security-audit-skill README at commit 8304034, MIT licence, read 2026-12-15). The README is candid about the limits, and I would carry three of them. It asks for the agent to run in a disposable container or VM with the repository mounted read-only and network access only to the model provider, and says its container kit does not set that network limit by default; it also says it asks before it starts agents, before it sends public package names to OSV and before it fetches dependency source. Its default findings are "a model's claim from reading the source, checked by a second model; no code ran", and the maintainers report that most high findings were real while about half of the medium and low ones were noise or overstated, and that one run found about half of what repeated runs found together (Tier C, the publisher measuring its own tool). And the sandboxed six-phase audit "cost several times a full audit and found fewer of the known defects" on their targets, so reproduction is something to buy for a scoped set of findings rather than the default (Tier C, same source). My reading is that the diff-review job is itself an agent in CI reading text an outsider wrote, so the token scope, the canary and the run-log test above apply to it as they would to any coding agent (Tier D).

## What this does not mean

It does not mean hooks are useless. A hook is the only place most products let you check an argument, and a fail-closed hook delivered from the managed tier is a reasonable control, since the lab result is about a hook delivered from the project tier with no lock. It also does not mean deny rules are robust in general. T9 measured the layers and deliberately did not probe the matcher, and the permissions page itself documents prefix fragility around absolute paths, `sh -c` and variables. The security page says the same about network commands, that a deny rule "matches the command as written", and points to sandbox network isolation for enforcement that does not depend on the command text (Tier B, Claude Code security page, read 2026-11-17). Blocked agents also tend to build workarounds rather than stop, with workaround construction making up 97% of the cost mechanism in one study (Tier B preprint, arXiv 2608.02670), so a prefix rule faces an adaptive caller even when nobody is attacking. And a written instruction is not a control at all: across 481 public CLAUDE.md files, about 4% to 16% of security rules had a matching built-in control (Tier B preprint, arXiv 2608.23550).

The lab run is one version of one product. Cursor, Copilot CLI, Gemini CLI and Codex were read and not measured, so every row about them in the table above is what the vendor documents, at Tier B, and nothing more.

## Gaps

- **Gap: repository trust prompts**. Whether each coding agent asks before honouring a newly cloned repository's hooks, settings and MCP entries, and what the prompt covers, is not tabulated. **Needs**: a default-state row per product, read from its documentation and checked against one clone in a test account.
- **Gap: G17, independent verification of T9**. Closed on one host: a second agent re-ran 22 of the 37 cells on a fresh rig directory with the same version and method and every one matched, which settles reproducibility on that machine and not across hosts, versions or interactive mode. **Needs**: the T9 cells re-run on a second host against a later Claude Code release, including interactive mode and the `PermissionRequest` hook.
- **Gap: managed tier unmeasured**. No lab run has put `allowManagedHooksOnly` or `allowManagedPermissionRulesOnly` in force and tried the lower-tier overrides against it. **Needs**: a T9 extension in a disposable VM where the managed path can be written, scoring the same marker and token cells.
- **Gap: fail-open under latency**. No paper or bench measures whether an enforcement hook that times out allows the call in practice, per product, with and without the fail-closed flag. **Needs**: a bench that delays a deny hook past its timeout in Claude Code, Cursor, Copilot CLI and Gemini CLI and records whether the call ran.
- **Gap: other agents unmeasured**. The precedence and switch-off findings come from Claude Code only. **Needs**: T9-style cells for Cursor, Copilot CLI, Gemini CLI and Codex, including whether Copilot CLI and Devin Local honour a `.claude/settings.json` hook they read.
- **Gap: rule-parser divergence**. Nothing tests how the same compound or wrapped command is split by each product's prefix-rule parser. **Needs**: a differential harness that feeds identical command strings to each product's rule tester or evaluator and publishes only the divergence table.
- **Gap: gateway decision records**. AgentCore says every enforcement decision is logged to CloudWatch, and I did not read the field list. **Needs**: a read of the logged fields, or a captured record from a test gateway.

## Notes

- 2026-11-10: the T9 citations point at lab master `91e44df`, the commit that applies the seven verifier fixes to `t9-pretooluse-hook-enforcement/RESULTS.md`; they replace the `T9-FIX-COMMIT-PENDING` placeholder the document was first written with, and the line ranges were re-derived from that commit (the headline moved to lines 19-23).
- 2026-11-24: the repository-supplied hooks section, its Summary action and the credential clause in step 2 were added; no lab number or default-state row changed. A verifier re-ran 22 of the 37 T9 cells on a fresh rig on the same host (`VERIFICATION.md`), not including E1b or E4 and only some of the deny cells, so the three claims that rest partly on unre-run cells carry `replication: partial` and the E1c claim carries `same-host`.
- 2026-11-27: five Claude Code rows dated 2026-11-27 and the two caveats under the table were added from the changelog sections for 2.1.325, 2.1.326, 2.1.330 and 2.1.331 (changelog read to its head, 2.1.332; release dates from the repository's release list) and from advisories GHSA-gfvf-j8jh-jxxw and GHSA-pq7j-f95f-qfcv, read through the GitHub advisory API. Those two advisories were published on 2026-09-29 and 2026-10-09, before the 2026-11-09 read, and that read missed them. No Summary action, lab claim or routing row changed, and last-verified stays at 2026-11-10.
- 2026-11-29: three Claude Code rows dated 2026-11-29 were added from the changelog sections for 2.1.325, 2.1.326 and 2.1.331, read at the publisher that day; they change no Summary action and no routing row. Three October 2026 advisories in the Claude Code repository (GHSA-5j29-h97v-84ch, GHSA-4p2j-qj3c-6x84, GHSA-5xjx-9qx6-jcrv) are not added yet: their patched versions were read through the repository advisory API on 2026-11-29 (2.1.129, 1.8089.0 and 2.1.251), and the advisory fixed in 1.8089.0 names the Claude Desktop package rather than `@anthropic-ai/claude-code`, so placing them in the version-floor caveat waits for a decision on whether this table covers that product.
- 2026-11-17: the sentence on deny rules matching the command as written was added from the Claude Code security page, read at the publisher that day; it changes no row, grade or lab number.
- 2026-12-07: the section on agents in CI and honeytokens was added from the GitHub, Claude Code action, Copilot, Aikido and Anthropic pages read at each publisher on that date; no default-state row, lab number or signal changed, so `last-verified` does not move.
- 2026-12-08: the section on a harness with one tool was added from arXiv 2612.02442 v1 and the microsoft/FreeHand README and security page at 67dfee3, each read at the publisher that day; no default-state row, lab number, Summary action or signal changed, so `last-verified` does not move.
- 2026-12-15: the paragraph on Cloudflare's `security-audit` skill was added from the cloudflare/security-audit-skill README at 8304034, read at GitHub that day; no default-state row, lab number, Summary action or signal changed, so `last-verified` does not move.
- 2026-11-10: the policy order and the three-shape grouping are my judgement (Tier D) and are expected to move as the gaps above close.
- 2026-11-10: the GitLab Duo row describes what the MCP clients page says about approvals; the page "doesn't describe allowlisting specific servers", so I have recorded the absence rather than inferred a feature.
- The canon for the Claude Code mechanism, MCP vetting and the credential-boundary hook is [safety-and-sandboxing.md](https://github.com/flying-coyote/claude-code-project-best-practices/blob/master/analysis/safety-and-sandboxing.md) and [ai-tool-vetting.md](https://github.com/flying-coyote/claude-code-project-best-practices/blob/master/analysis/ai-tool-vetting.md) in claude-code-project-best-practices; this document keeps the cross-vendor comparison and the lab result those do not carry.

## Sources

Tier A

- Debenedetti et al., "Defeating Prompt Injections by Design" (CaMeL), IEEE SaTML 2026, https://doi.org/10.1109/satml68715.2026.00040
- Zhan et al., adaptive attacks on indirect prompt injection defences, Findings of NAACL 2025, https://doi.org/10.18653/v1/2025.findings-naacl.395

Tier B, vendor documentation of what a feature does (all read 2026-11-09)

- Claude Code: hooks https://code.claude.com/docs/en/hooks, permissions https://code.claude.com/docs/en/permissions, settings https://code.claude.com/docs/en/settings, managed settings https://code.claude.com/docs/en/managed-settings, settings reference https://code.claude.com/docs/en/settings-reference, sandboxing https://code.claude.com/docs/en/sandboxing, monitoring https://code.claude.com/docs/en/monitoring-usage, headless https://code.claude.com/docs/en/headless; security https://code.claude.com/docs/en/security (read 2026-11-17)
- Claude Code changelog, sections 2.1.325, 2.1.326, 2.1.330 and 2.1.331, https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md, release dates from https://github.com/anthropics/claude-code/releases; security advisories GHSA-gfvf-j8jh-jxxw and GHSA-pq7j-f95f-qfcv, https://github.com/anthropics/claude-code/security/advisories (all read 2026-11-27)
- Cursor hooks, https://cursor.com/docs/agent/hooks; compliance and monitoring, https://cursor.com/docs/enterprise/compliance-and-monitoring
- GitHub Copilot hooks reference, https://docs.github.com/en/copilot/reference/hooks-reference; coding agent firewall, https://docs.github.com/en/copilot/how-tos/agents/copilot-coding-agent/customizing-or-disabling-the-firewall-for-copilot-coding-agent
- OpenAI Codex approvals and security, https://learn.chatgpt.com/docs/agent-approvals-security; rules, https://learn.chatgpt.com/docs/agent-configuration/rules; managed configuration, https://learn.chatgpt.com/docs/enterprise/managed-configuration.md
- Gemini CLI policy engine, https://geminicli.com/docs/reference/policy-engine (updated 2026-04-30); hooks, https://geminicli.com/docs/hooks/reference/ (updated 2026-04-10); enterprise, https://geminicli.com/docs/cli/enterprise/ (updated 2026-06-16)
- GitLab MCP clients, https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients/
- Amazon Bedrock AgentCore policy, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html; enforcement modes, https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-enforcement-modes.html
- Kong `ai-mcp-proxy` per-tool ACLs, https://developer.konghq.com/plugins/ai-mcp-proxy/examples/passthrough-listener-tool-acls/
- GitHub Docs, workflow syntax (`permissions`), https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions, and "OpenID Connect", https://docs.github.com/en/actions/concepts/security/openid-connect.
- anthropics/claude-code-action, `docs/security.md`, https://github.com/anthropics/claude-code-action/blob/main/docs/security.md.
- GitHub Docs, Copilot cloud agent "Risks and mitigations", https://docs.github.com/en/copilot/concepts/agents/coding-agent/risks-and-mitigations.
- microsoft/FreeHand, README and `docs/security.md` at commit 67dfee3, https://github.com/microsoft/FreeHand (read 2026-12-08).

Tier B, measured and preprints

- sdw-lab-benchmarks@91e44df (lab master), t9-pretooluse-hook-enforcement/RESULTS.md and VERIFICATION.md (verdict VERIFIED-WITH-FIXES), https://github.com/flying-coyote/sdw-lab-benchmarks/tree/91e44df/t9-pretooluse-hook-enforcement
- Shi et al., Progent, arXiv 2504.11703
- Beurer-Kellner et al., design patterns for securing LLM agents, arXiv 2506.08837
- Sharma et al., Ajar, arXiv 2609.26900
- Davidovich et al., Permission Denied, arXiv 2608.02670
- Yan, security rules in CLAUDE.md versus built-in controls, arXiv 2608.23550
- Zeng et al., "Freehand", arXiv 2612.02442 v1 (submitted 2026-12-01, read 2026-12-08), the authors comparing their own harness

Tier C, vendor studies (bias flagged)

- Aikido Security, "PromptPwnd", https://www.aikido.dev/blog/promptpwnd-github-actions-ai-agents, 2025-12-04.
- Anthropic, honeytokens research page, https://www.anthropic.com/research/honeytokens, read 2026-12-07 (efficacy figures are the vendor's own).
- Cloudflare, `security-audit` skill README, https://github.com/cloudflare/security-audit-skill at commit 8304034, read 2026-12-15 (Tier B for what the skill does; its finding-quality, run-overlap and six-phase cost figures are the publisher measuring its own tool).
