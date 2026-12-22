---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [audit-always-fetch, profile-override-own-by-mandate, profile-override-gateway-chosen]
surfaces: [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]
pins:
  - "CoSAI secure-ai-tooling risk-map @ 622605a1"
  - "MITRE ATLAS v2026.11"
  - "OCSF 1.10.0"
  - "MCP specification 2026-07-28"
  - "CISA KEV catalogVersion 2026.11.09"
summary-section: "Summary for the review"
last-verified: 2026-11-10
revalidate-by: 2027-02-03
maintenance: maintained
status: EMERGING
---

# Decision sequence: sixteen decisions, the not-yet list and the 90-day / one-year / later order

Evidence tier: Mixed. Each of the sixteen decisions is carried by practitioner talks, vendor documentation or peer-reviewed work, named per row, with the talks at Tier B for what each speaker reports doing and at D for the decision written as a general rule; the order they come in, the not-yet list, the horizons and the four perspectives are my practitioner judgement at Tier D, and they order recommendations without ever raising one.

## Summary for the review

The ordering principle, in two sentences: take the decisions in the order ownership, risk tolerance, configure what you own, gateway and identities, log tier, evaluation, containment, and only then the vendor conversation, because each earlier step produces the inventory or telemetry the later ones depend on. The calendar below makes one exception: records a vendor already holds on a retention clock are exported in the first 90 days, ahead of the gateway, because they are the only clock on the list that deletes evidence, while choosing the log tier still follows configuration, because what is configured decides what a record carries. That order is my judgement as a practitioner (Tier D), the interview accepts a one-line override of it, and the output should print which variant it applied.

Practices for the review, as actions:

- Record rent-or-own and the sanctioned list as one dated note first, sized to the organization (S, Tier D for the sizing and the ownership reading, B for the practitioner talks behind it).
- Collect first from the three components that recur across surfaces, the identity provider, the network enforcement point and the exported audit record, on the surfaces where each exists, and name the surfaces that have none of them (S, Tier D reading of the CoSAI map; `surface-ownability.md` lists the holes).
- Inventory what you license as entitled, available and enabled, and switch on what is off before any purchase (M, Tier B; D for how much it covers).
- Turn on and export the vendor-held records that expire first, into storage you own (M, Tier B).
- Put one gateway in front of direct model calls, observe first, bind every key to an owner, and treat it as tier 0 (M, Tier B).
- Evaluate before trusting and on every model change, with a planted test in your own tenant before any efficacy-based purchase (M to L, Tier A and B).
- Pre-authorize only scoped, reversible, pre-tested containment and gate everything else (M, Tier B).
- Read the not-yet list before buying, and put the dated re-decision triggers on a calendar now (S, Tier D).

Any L action routed elsewhere carries a high-priest cost line (a custom build needs a person who understands it and a second, for as long as it runs) and the configure-first alternative where one exists.

## Why this matters

A practitioner reading the routed documents gets more actions than a team of two can take in a quarter, so the order carries much of the value. It also has to survive a market where much of the product surface was renamed, acquired or put behind a preview banner during 2026, which is why each decision is keyed to what it produces rather than to a product, and why the waits are written down as decisions. The most common failure I have seen is buying a sensor before knowing what the licensed stack already records, which is a sequencing error before it is a technology one.

## The sixteen decisions

Speakers are cited by surname from the two 2026 [un]prompted practitioner conferences (March and October), paraphrased because the source text is an auto-transcript, and each talk's title and agenda link are under Sources. Following the rule `SOURCES.md` sets for these talks, a speaker counts at Tier B for what they report doing in their own organization, and each decision written as a general rule is my generalisation from those reports, at Tier D. A speaker this repo cannot point a reader to (no title on the public agenda) counts at D.

| # | Decision | Who argued it | Tier (as reported; the general rule is D) | Caveat |
|---|---|---|---|---|
| 1 | Own or rent, sized to the team; small and mid-sized organizations lean to vendor-managed surfaces through a gateway | My first perspective (below); the CoSAI component map; Grinstead as the large-team counter-case | B; D for the ownership reading | Renting moves risk into what the vendor logs, so the choice is which visibility gaps you accept |
| 2 | Decide risk tolerance once, then build paved roads and monitor the detours | Grinstead | B, one CISO | The large-team version of row 1 |
| 3 | Establish system ownership before scaling any AI review or control | Karimi | B | Unit cost unknown to the speaker; the review load fell on a small team |
| 4 | Configure what you own first: turn on, evaluate, buy, then build | My second perspective; Wood; Iqbal; Woodruff | B; D for how much is present | Every custom build carries the high-priest cost |
| 5 | Force model traffic through a gateway you own and treat it as tier 0 | Woodruff; Sima and Eckmann; Bursztein | B | It counts only if nothing routes around it, and its logs are what an attacker reaches first |
| 6 | Give every agent its own identity, tiered by the data it touches, with approvals and credentials bound per action | Woodruff; Garg; Finol; Agrawal | B; D for Garg, whose talk is not on the public agenda | An approval proves a human clicked, not that they understood (McMillin) |
| 7 | No long-lived agent credentials; mint per call through a broker the agent never sees | Grinstead; Finol; Zimmerle | B | The broker becomes the prize; LiteLLM, an open-source AI gateway, had four vulnerabilities added to the CISA KEV catalog in 2026 as of catalogVersion 2026.11.27 |
| 8 | Log before you buy: pick the record tier, land content in storage you own, send metadata to the SIEM | `what-to-log-and-what-it-costs.md`; Schneier; Finol | B | Content logs serve investigation more than detection, and EU law decides whether capture is viable |
| 9 | Deterministic first; the model is never the final authority | Six March talks; Deshpande; Garg | B for Deshpande; D for the six March talks and Garg, which are not traced to a title here | Prescriptive rules belong in the enforcement layer and descriptive ones in the reasoning layer (Yu), and descriptive skills transfer across models while prescriptive ones break (Dye) |
| 10 | Pick one end-to-end outcome metric before buying an AI finding tool | Molnar; Kim; Ravipati | B; D for Ravipati, whose talk is not on the public agenda | Speed moves to wherever the human gate sits |
| 11 | Evaluate before trusting and on every model change | Meyerovich; Kovalsky and Arshad; Dye; Waitzenberg and Harush | B | Benchmark numbers degrade over multi-step work; the agent should not grade itself |
| 12 | Pre-authorize only scoped, reversible, pre-tested containment | Nagarajan; Jaksic | B for Jaksic; D for Nagarajan, since two speakers of that surname spoke in 2026 and the notes do not settle which talk this is | Speed asks for pre-authorization and trust asks for a gate |
| 13 | Test the control itself, adversarially, with canaries | Cuthbert; McMillin; Severi | B; D for both caveats as general claims | Cuthbert reported that most agent harnesses tested so far sit on the lowest sandboxing rung, and another speaker that models have escaped nearly every sandboxing product (Nevo) |
| 14 | Keep a defensive open-weight capability and inventory its provenance | Sima and Eckmann; Meyerovich | B; D for the caveat as a general claim | One talk stated that no deployable trojan detector exists |
| 15 | Treat context management as a control to monitor | Lambros and Wilmot; Nevo; Dye | B; C for one sponsor-presented decay figure, flagged | The 0 to 38 percent governance-decay figure is one measurement, from a talk with a vendor sponsor |
| 16 | Decisions not to make yet (below) | My synthesis | D | Each wait names the trigger that ends it |

## The sequence, as data

Within a priority band, `scripts/route.py` orders actions by factor sum first and uses these eight groups to break ties. The family assignment is mine (Tier D) and is written as data so `scripts/route.py` can read it; a row listed under `row-overrides` takes its own group rather than its family's.

```yaml
sequence-order:
  1-ownership: [profile, surface]
  2-risk-tolerance-and-owners: [governance]
  3-configure-what-you-own: [shadow-ai, saas, assistant-oversharing, coding-agent, mcp, agent-builders, rag, browser-agents, meeting-notetakers]
  4-gateway-and-identities: [identity]
  5-log-tier: [record]
  6-evaluation: [artifacts, soc, ai-you-ship]
  7-containment: [incident-response]
  8-vendor-conversation: [frameworks]
row-overrides:
  containment-pre-authorized-broad: 7-containment
  vendor-evaluation-in-progress: 8-vendor-conversation
  custom-build-planned: 8-vendor-conversation
  vendor-terms-unknown: 8-vendor-conversation
```

## The 90-day, one-year and later order

Two rules set the order. Each step is cheaper and easier to reverse than the next, so a gap moves forward only when the current step has been shown not to reach it, and nothing in the first two horizons depends on a feature that is only claimed, so a feature behind a preview label appears only as a trigger.

### First 90 days: decide, inventory, switch on, lock

| Step | What | Rows | Produces | Small and mid-sized | Large or regulated |
|---|---|---|---|---|---|
| 1 | Record rent-or-own, the sanctioned list, the risk tolerance and an owner per sanctioned system as one dated note | 1, 2, 3 | The surface list that scopes every later step | One page: rent the assistant, the managed platform and API use through a gateway | The three-cell test per owned surface (below) |
| 2 | Inventory entitled, available and enabled features over the sanctioned products | 4 | The turn-on list and first gap list | A licence and settings audit | One inventory for security and the regulator |
| 3 | Write the capture-tier policy; open DPIA and works-council talks where they apply | 8 | The legal basis for step 4 | Metadata plus exported verdicts | DPIA and works agreements |
| 4 | Turn on and export records with a vendor retention clock, plus IdP and cloud control-plane audit, into a store you own with identity, model and tool in typed columns | 8 | The identity-keyed metadata stream | Object storage plus a SIEM projection | An owned landing schema |
| 5 | Lock the managed settings tier and write deny rules for each sanctioned coding agent, by MDM | 4, 9 | The tool-decision record | Same | Same, under build review |
| 6 | Start shadow-AI discovery from sensors you hold: the CASB AI category and tenant-restriction headers, the OAuth consent-grant query, endpoint queries for extensions, AI runtimes, loopback listeners and model or MCP config paths, and an AI-provider filter on secrets scanning | 4 | The device table and first list of unsanctioned runtimes | Start at the consent-grant query without an SSE | Add process-attributed network events |
| 7 | Inventory direct API keys, bind each to an owner, run the gateway in observe mode | 5, 7 | The credential key for the join | A rented gateway | Decide which gateway you will own |
| 8 | Owners only: digest every held model, apply a format policy at intake, classify each fine-tune with its training data, close unauthenticated serving paths | 14 | The model inventory and exposure baseline | Usually not applicable | Mandatory |
| 9 | Stand up a build review gate for every AI-security build | 4 | The build register | A row per glue script | A standing review board |
| 10 | Add AI incident types to the existing incident-response plan, name the three containment levers (revoke the credential, disable the route, roll back the model) and who holds each, and record the notification clocks that apply | 12, 13 | An AI section in the plan, ahead of the pre-authorized containment list in year one | One added page in the existing plan, with named holders | A tabletop drill and legal sign-off on the clocks |

This is a full quarter for a team of two. If something has to slip, I'd let step 7 slip before step 4, because vendor-held retention windows are the only clock on the list that deletes evidence (dated per platform in `telemetry-by-surface.md`). The list assumes an EDR and an IdP with usable logs; without them there is less to configure and the rent decision carries more of the load.

### First year: join, evaluate, tighten, buy what stays blind

1. Join what the first 90 days switched on over four keys (host, identity, resource, credential), which gives the first reliable inventory of AI in use and the denominator every later evaluation needs (rows 3, 4; `inventory-and-shadow-ai.md`).
2. Move the gateway to enforce once every key has an owner (rows 5, 7).
3. Agree the triggers for on-demand content capture with privacy and works councils, with a measured redaction recall in the DPIA (row 8).
4. Finish the coding-agent order: MCP allowlist with a manifest snapshot and diff, the required sandbox, one fail-closed hook only where deny rules cannot reach (rows 4, 9; `coding-agent-hooks-and-policy.md`).
5. Large or regulated, and any owner: per-agent IdP identities, a record of what the IdP writes per hop, and a model evaluation harness before the first owned model serves traffic (rows 6, 11, 13, 14). Small and mid-sized: quarterly agent offboarding queries.
6. Test the flagged add-ons and the guardrail you already own with a planted event in your own tenant, then buy only for what stays blind, on one-year terms (rows 10, 11, 13; `reading-vendor-claims.md`).
7. Write the pre-authorized containment list and canary-test it (rows 12, 13).
8. Review SaaS AI toggles and subprocessor changes quarterly, re-read logging defaults, and enable the non-default cloud audit paths for inference (row 4; `saas-embedded-ai-and-vendor-terms.md`).
9. Run the first rationalization pass over the build register; EU-exposed organizations classify systems against Annex III ahead of 2 December 2027 (rows 4, 8).

### Later: re-decide on triggers, and only then own more

The later horizon is mostly re-decision: content capture stays exception-only, agent records move off the interim landing on an existing OCSF class only when a release carries an agent class (1.10.0, released 2026-11-20, does not; draft pull request #1754 was still open on 2026-11-24), a cross-vendor control-state product is a second-year question at the earliest, context management is monitored wherever agents run long sessions, and owning a surface comes back only on a named need, with the model evaluation harness as a prerequisite (rows 1, 14, 15).

## The four perspectives behind the order

These are my stated views as a practitioner, dated 2026-11-09, Tier D. They set the order within a priority band and never raise a priority or a tier.

The first is that vendor-managed parts of the AI deployment surface may be preferable depending on the organization, because for small and mid-sized companies a larger owned surface, self-hosted serving of fine-tuned models being the clearest case, is a real challenge in a sector this new and this fast. The cost side is the CoSAI component map, on which the organization owns every component it instantiates on only three surfaces (S9 self-hosted serving, S11 fine-tuning, S12 RAG stores), a one-author reading argued in `surface-ownability.md`. Extending the view to S12 is my reading too, with a limit, since a company of a few hundred people will usually want AI grounded in its own documents, so renting S12 means the assistant's own grounding or a managed knowledge base, and the permissions on the source documents stay the organization's to own.

The second is configure before you buy. Incumbent platforms have extended toward AI governance, so the first question is what the held stack would cover if it were understood and turned on, and my observation from operational work before August 2026 is that on the order of 80 to 90 percent of the AI-governance capability I needed for a given problem was already present in platforms we licensed, mostly unconfigured or misconfigured. This sentence is the one statement of that figure and its referent; `configure-before-you-buy.md` and `build-buy-and-the-high-priest.md` cite it rather than restate it. That is a dated observation, not a measurement, and a gap below names what would test it.

The third is that every custom build gets a high priest: a person who has to understand it, plus the coordination cost of everyone who depends on that person, so an organization that favours building needs an architecture-review and rationalization process, heavy centralization on a few core systems or vendors with lock-in treated as close to permanent, or both.

The fourth is to decide slowly while the domain moves fast: record why each decision was made, key it to components and data flows rather than products, pin and re-check versions, prefer controls you can verify, and write down the waits.

## Variants of the sequence

The review prints which variant it applied, so the reader can see why.

Small-org (under about 1,000 people, no sector regulator, no owned surface): ninety-day steps 1 to 7 and 10, with step 9 reduced to a row per glue script, and year-one steps 1, 2, 4, 6, 7 and 8, with step 5 reduced to the offboarding queries and step 7 reduced to the kill switches the rented products already offer (revoking a key, suspending a seat, disconnecting a connector), written down and tested once. Year-one step 3 drops because the small-org capture tier is metadata plus exported verdicts, so there are no on-demand content triggers to agree, and step 9 drops because the build register is a row per glue script, except that an EU-exposed organization keeps the Annex III classification half of it.

Own-by-mandate (`profile-override-own-by-mandate`, for residency, a supervisor's expectation about processing location, cost at volume or a capability): perspective one's sizing argument is not applied. Each owned surface takes a three-cell test instead, naming the need renting cannot meet, an owner and a second person who can patch, log and answer for it, and the telemetry contract it meets before going live, and a surface that cannot fill all three is rented. Ninety-day step 8 is mandatory and follows step 2, and the year-one model evaluation harness is a prerequisite for serving traffic.

Gateway-chosen (`profile-override-gateway-chosen`): ninety-day step 7 records the chosen gateway as tier 0 and binds keys to owners, starting in enforce mode only if every key already has one, and the gateway's own record joins step 4's export list.

A team that has nothing in place and can do only three things first can take the shortlist below, which is my judgement (Tier D) and a subset of the ninety-day and year-one orders above pulled forward, not a routed variant and not a replacement for them. First, an admin-enforced, deny-by-default allowlist for agent extensions and tool servers that matches an exact URL or command, pins versions and reviews updates, which moves year-one step 4 up to sit beside ninety-day step 5 (`mcp-allowlist-absent` and `mcp-unpinned`, in [mcp-servers-and-manifest-drift.md](mcp-servers-and-manifest-drift.md)). Second, narrow, short-lived agent credentials from an authorization server the team controls, with one audience per token, the least scope that works, no token passthrough and no standing production secrets where agents run, which extends ninety-day step 7's owner-bound keys (`agent-static-secrets` and `mcp-audience-unchecked`, in that document and in [agent-identity-and-delegation.md](agent-identity-and-delegation.md)). Third, logged or allowlisted agent egress that records what tool servers send as well as where they connect, which is the egress rule inside step 5's deny rules, because exfiltration is the failure in both a malicious package that copies mail to an outside address through the provider's own send path and a planted-instruction test in CI, which [coding-agent-hooks-and-policy.md](coding-agent-hooks-and-policy.md) describes. Each of the three can be checked with one test (a changed package version, a token replayed against a second resource, an outbound connection to an unlisted host or an added recipient on a send call).

## Decisions not to make yet

Waiting is a decision too, and while the market and the law settle it is often the cheaper one. These are my judgements, Tier D, on the sources named.

| Not yet | Why wait | What ends the wait |
|---|---|---|
| An inline prompt-injection classifier bought on an efficacy page, or a second one beside the guardrail you own | Adaptive attacks reverse static benchmark results (Nasr, Carlini et al., Tier A, vendor-affiliation flag) | Written vendor answers and a planted test in your tenant |
| Continuous content capture over EU staff, or an insider-risk classifier over employee prompts | Doubtful for a private employer after CJEU C-65/23; the classifier may itself fall under Annex III 4(b) (Tier D reading; `prompt-capture-and-the-law.md`, not legal advice) | A final EDPB guideline, a supervisory decision or a court reading |
| An MCP gateway for policy, or a fleet-wide fail-closed hook | A gateway covers only the remote hop; a hook misfire hits every developer at once | Hooks-first steps in place; a measured false-deny rate |
| Treating any "complete visibility" AI inventory as complete | At least one cloud AI posture product excludes self-hosted models and agents by its own documentation | A tool that reads local model stores, confirmed by a re-run |
| Self-hosting or fine-tuning without a named need | Owned components bring patching, logging, identity and detection | A named need, plus an owner and a second |
| A standards-mapping product, or a vendor chosen on "mapped to MITRE ATLAS" | A mapping is a cross-reference, not a detection result (`frameworks-and-what-they-reach.md`) | A planted-event result per mapped technique |
| Re-platforming detections onto a proposed OCSF AI agent class | Not in a release (OCSF 1.10.0, 2026-11-20; #1754 open and draft on 2026-11-24) | An OCSF release carrying it |
| SPIFFE-style agent identity on the promise, reasoning-trace monitoring in production, or a weight-level backdoor detector | One production report for the first; no peer-reviewed evaluation of a commercial detector | A second production report; a peer-reviewed evaluation |
| Multi-year contracts in NHI and AI-security point categories | Five of the twelve NHI vendors the series tracked changed hands between June and September 2026 | The category settles |
| Building a sensor of any kind | It duplicates what the market sells without cross-customer cost sharing | For the large reader, a gap no vendor sells into that passes the build gate |

## Re-decision triggers

The dated rows go on a calendar now; the signal rows are short enough for one person to read monthly from release notes, the CISA KEV feed and the standards repositories.

| Date or signal | Event | Reopens rows |
|---|---|---|
| 2026-12-02 | EU AI Act: providers of generative systems placed on the market before 2 August 2026 must comply with the Article 50(2) output-marking duty by this date (Art. 111(4), added by Regulation (EU) 2026/1744, Art. 1(39)(b); Tier A, read 2026-11-24). Article 111(4) names providers, so this reaches an organization that ships a generative feature and not one that only deploys someone else's | none of the sixteen; the provider-side check is action 4 in `stubs/ai-you-ship.md` |
| 2026-11-30 | OpenAI Agent Builder is scheduled to shut down, by the notice on the vendor's own guidance page (Tier B, read 2026-11-17; see `telemetry-is-an-injection-surface.md`), so guidance written for that product stops being current guidance | 1, 4 |
| 2027-05-21 | Google Cloud Security Command Center Enterprise tier retired, automatic move to Premium (Tier B, vendor documentation) | 4, 10 |
| 2027-12-02 | Chapter III, Sections 1 to 3, apply to systems that are high-risk under Article 6(2) and Annex III, and Section 3 is where the Article 26 deployer duties sit (Art. 113, third paragraph, point (c)(i), as replaced by Regulation (EU) 2026/1744, Art. 1(40)(b); Tier A, read 2026-11-24) | 3, 8 |
| 2028-08-02 | The same sections apply to systems that are high-risk under Article 6(1) and Annex I (Art. 113, third paragraph, point (c)(ii), same amendment; Tier A, read 2026-11-24) | 8 |
| Each build's sunset (at most twelve months) and each contract renewal | Build re-decision; export schema as a contract term | 1, 4, 10 |
| A preview feature goes generally available, or a platform changes a logging default or the tier of its audit record | Content logging on by default; an audit log at a lower tier | 1, 4, 6, 8 |
| A MITRE ATLAS release adds a case study on a surface you run | ATLAS has shipped monthly | 1, 10 |
| A KEV entry for a gateway, agent builder or inference engine you run or rent | A further LiteLLM entry beyond the four in catalogVersion 2026.11.27; a first for an inference server | 1, 5, 14 |
| An acquisition of a vendor you hold in a sensor family | As in the NHI churn above | 6, 10 |
| An OCSF or MCP specification release, or a coding agent changing a lock or failure default | An AI agent activity class; a protocol revision past 2026-07-28 | 5, 6, 8, 9 |
| A model change behind any evaluated system, or a new named need to own | Version, quantization or fine-tune; a regulator expectation | 1, 11, 14 |

## What this does not mean

The sequence is not a maturity score, and a regulated organization that owns a surface by mandate may rightly do ninety-day step 8 in its first week. It does not say buying is wrong, only that buying goes better last, when the inventory can say what the purchase is for. And it does not carry the sixteen as converged practice: the talks agreed broadly on four things (the model is not the control point, borrowed identity is the failure mode, log at a gateway you own, evaluate before you trust), argued about most of the rest and rarely named a published standard, so `convergence` stays single-source.

## Gaps

- **Gap: the order itself**. No study shows that this order, or any order, produces better outcomes than another. **Needs**: dry runs of the review on the four fixtures with a second reader re-sorting the output, then reports from practitioners who ran the sequence for two quarters or more.
- **Gap: how much of the held stack goes unused**. The 80 to 90 percent observation is one practitioner's view, and the series' count of governance features against CoSAI components measures something different, so the two are never quoted together. **Needs**: a measured study of entitled versus enabled AI-relevant features across several organizations' licence and settings exports.
- **Gap: what network-only discovery misses**. The share has a planning model and no measurement, so it is never a headline. **Needs**: a lab bench on a mixed fleet measuring network-invisible AI use against an endpoint and IdP join.
- **Gap: fail-closed hook cost**. The wait on a fleet-wide fail-closed hook rests on reasoning, not a measured false-deny rate. **Needs**: a replay corpus of real tool calls and a bench measuring the hook's false-deny rate on it.

## Notes

- 2026-12-21: external practitioner review, 2026-12-21. Step 10 was added to the first 90 days because containment (year-one step 7) pointed at a stub with nothing in the first quarter; it adds no source of its own and takes its content from [stubs/ai-incident-response.md](stubs/ai-incident-response.md), which cites NIST SP 800-61 Rev. 3 and the CoSAI AI Incident Response Framework V1.0 (Tier A for what they prescribe) and which sets out the three levers and the clocks, while the step's placement and the small-organization variant are my judgement (Tier D). No row, grade or signal changed, so `last-verified` does not move.
- Status (2026-11-10): ships `EMERGING` ahead of the long-form article that argues the sequence (`DECISIONS.md` Decision 15) and gains a `follows:` line naming the article when it publishes.
- Measurement claims: none. The lab figures the decisions rest on live in the routed documents, pinned to lab master at `91e44df` (the research branch merged there on 2026-11-10).
- The 80 to 90 percent observation (dated 2026-11-09) is a perspective, not a measurement; any anecdote behind it comes from operational work before August 2026 or is stated generally.
- Revalidate-by is about two and a half months out, inside the three-month ceiling for ATLAS-dependent documents, because ATLAS releases and the 2026-12-02 trigger fall inside the window and this is one of the four documents every review reads. The three AI Act dates in the trigger table were read at the Official Journal text on 2026-11-24; the same amendment puts a second event on 2026-12-02 that the table does not carry, the start of application of the new Article 5(1) points (ba) and (bb) with Article 5(1a) and (1b) (Art. 113, third paragraph, point (a)), which I have not analysed. Products in the trigger table are examples of a trigger kind; nothing here says any named organization runs any product.
- 2026-11-24: CJEU C-65/23 is cited for a Tier D reading, and the judgment itself has not been read at the primary; the 2026-11-10 check of it was by a second model only (`VERIFICATION-LOG.md`).
- 2026-11-29: the LiteLLM count in row 7 moved from three to four after a read of the CISA KEV feed at catalogVersion 2026.11.27 on 2026-11-29 (the fourth entry, CVE-2026-40217, was added 2026-11-18). That entry met the re-decision trigger this document listed for a fourth LiteLLM entry, which reopens rows 1, 5 and 14 of the decision table; those rows were not re-read for this correction, so the re-read stays due, and the trigger's Event cell now names a further entry. `last-verified` does not move.
- 2026-12-07: the starting-order paragraph under the variants was added as my judgement (Tier D) from practices the routed documents already cite; it adds no source, signal, grade or measurement claim, so `last-verified` does not move.
- 2026-11-30: ATLAS revalidation after v2026.11 (2026-11-27). This document cites no ATLAS technique, mitigation or case-study ID (checked by grep, and `routing.yaml` carries none either), and its two ATLAS statements still hold: a mapping is a cross-reference rather than a detection result, and ATLAS has shipped about monthly (v2026.08 to v2026.11 on 2026-09-01, 2026-09-15, 2026-10-28 and 2026-11-27, read from the atlas-data release list). The pin moves to v2026.11 and `last-verified` does not move.

## Sources

Tier A

- Regulation (EU) 2024/1689 (AI Act), consolidated text CELEX 02024R1689-20260727, and amending Regulation (EU) 2026/1744 of 8 July 2026 (OJ L, 2026/1744, 24.7.2026, ELI http://data.europa.eu/eli/reg/2026/1744/oj), both read 2026-11-24 at the Publications Office, which serves the Official Journal text by CELEX number: https://publications.europa.eu/resource/celex/32026R1744 and https://publications.europa.eu/resource/celex/02024R1689-20260727. Before that date the amending regulation had not been read at the primary, because EUR-Lex returned an empty page to the fetcher on 2026-11-10 (and again on 2026-11-24), so the three dated trigger rows stood on a second model's confirmation until the read recorded in `VERIFICATION-LOG.md`.
- CJEU, Case C-65/23, judgment of 19 December 2024: https://curia.europa.eu/juris/liste.jsf?num=C-65/23
- Nasr, Carlini et al., "The Attacker Moves Second," arXiv 2510.09023, accepted at USENIX Security 2026 (figures from arXiv v1; authors affiliated with model vendors, flagged): https://arxiv.org/abs/2510.09023
- CoSAI secure-ai-tooling risk map at commit 622605a1: https://github.com/cosai-oasis/secure-ai-tooling/tree/622605a1
- CISA Known Exploited Vulnerabilities catalog, catalogVersion 2026.11.09: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- OCSF schema 1.9.0: https://schema.ocsf.io/; 1.10.0 release notes and `categories.json` at the release commit `2d20903` (no AI category or agent class), https://github.com/ocsf/ocsf-schema/releases/tag/1.10, read 2026-11-24
- MCP specification 2026-07-28: https://modelcontextprotocol.io/specification
- MITRE ATLAS v2026.11 (released 2026-11-27): https://atlas.mitre.org/; the atlas-data release list, https://github.com/mitre-atlas/atlas-data/releases/tag/v2026.11, read 2026-11-30

These five moved from Tier B on 2026-11-24 to match `evidence-tiers.md`, which grades open framework projects and a government catalogue read whole at A.

Tier B

- [un]prompted practitioner conferences, March and October 2026, talks by the speakers named in the table; auto-transcripts read by line, paraphrased here. The October talks were matched to titles on the public agenda, https://unpromptedcon.org/agenda-10-2026/, checked 2026-11-24, and the per-speaker titles are kept in the [un]prompted row of `SOURCES.md` rather than here, since this document is read in every review. Garg and Ravipati are not on that agenda page, the March talks behind row 9 are not traced to titles, and Nagarajan could be either of two 2026 speakers, so those citations count at Tier D. Wood, Severi, Schneier and McMillin each gave more than one 2026 talk, and the table does not say which one a row rests on. Where a speaker works for a vendor whose product the talk describes, what the talk says about how well that product works is Tier C.
- Google Cloud, "AI Protection overview" (Security Command Center tiers and Enterprise shutdown date), read 2026-11-09: https://docs.cloud.google.com/security-command-center/docs/ai-protection-overview

Tier D

- My four perspectives and the ordering, dated 2026-11-09, argued at length in the forthcoming capstone article of the securing-AI series on securitydataworks.com.
