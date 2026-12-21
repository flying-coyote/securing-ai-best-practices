# Decisions

This file records the design decisions the repo was built on, in a fixed format so that it stays useful as it grows. Entries are numbered from 1 and never skipped or reused. Each carries a `date`, a `status` (Active, or Superseded by N when a later entry replaces it, in which case the old entry stays and says so), an `executed:` line that holds the hash of the commit that put the decision into effect (empty until that commit exists), and a line saying what would prove the decision wrong, because a decision with no stated failure condition tends to outlive the reasons for it.

Claim-level choices, such as which of two published ranges a document cites, are recorded beside the claim in that document's notes and not here (Decision 16).

## Decision 1: Thin prompt, fat fetched map

- date: 2026-11-09
- status: Active
- executed: 44eb4b1

The pasted block carries only what changes the agent's behaviour, and everything substantive (the interview, the signal definitions, the priority rubric, the drop order and the output format) lives in the files it fetches, carried over from the one-line audit in claude-code-project-best-practices. The practitioner never edits the block, so the block and the routing table cannot drift apart.

What would prove it wrong: practitioners editing the block to add questions, which would show the map is not carrying them.

How the evidence would arrive: the repo collects no telemetry and no submitted reviews, so a practitioner's private edit is never seen. What the maintainer can observe is an issue or pull request proposing to add a question or rule to the block, and the block's own git history, where an edit that moves interview, routing or output content into the block counts against this decision. On 2026-11-24 the block gained a sentence saying which files are procedure and that the block governs where they disagree, a rule confining fetches to the pinned commit, a reducer-first rule for exports, the routing.yaml fetch and a limit on what the review may link to. They went into the block because the files the block fetches are frozen at the pinned commit until the next release; whether any of them counts against this decision is the maintainer's call.

## Decision 2: Commit-SHA pin, monthly releases, an offline bundle

- date: 2026-11-09
- status: Superseded by 17 (its failure condition was met on 2026-11-11)
- executed: a44a7cd (the first tagged release; the blocks were pinned to its SHA and the bundle SHA-256 recorded in RELEASES.md at ce86036)

The block fetches from a pinned commit SHA with the release tag named beside it, because branches and tags can both move. Releases are monthly at most. Each release publishes a concatenated bundle with its SHA-256 in `RELEASES.md`, so the review runs in two modes: fetch mode from the pinned commit, and offline mode from the checked bundle with web fetch off.

What would prove it wrong: a correctness fix that cannot wait for the next monthly release, which would argue for a hotfix lane.

## Decision 3: Priority is risk, confidence is tier

- date: 2026-11-09
- status: Active
- executed: 44eb4b1

Priority comes from a published rubric over reach, stakes, reversibility and blast radius, applied per signal in `routing.yaml`. Confidence is the routing row's `evidence`: the tier label the backing document's Summary states for the action that row triggers, copied as written, and the document's `convergence`; where no Summary action states a tier, the row says `tier-source: doc` and carries the frontmatter tier. The ordering perspectives order actions within a priority band and never score them, and a `believed` observation never lowers a band: the row keeps it and carries a confirm-within deadline (routing.yaml `priority-rubric.confirm-believed-within-days`, Tier D), as does a row whose escalation rests on a believed observation. Within a band the rubric's factor sum sorts first and the sequence only breaks ties, and the output records that the scores are the author's judgement.

What would prove it wrong: reviewers consistently re-sorting the output by tier, which would show they trust confidence more than the risk ranking.

Amended 2026-11-24 by maintainer ruling (PR #3): confidence moved from the document frontmatter to the routing row, because 30 of 31 documents carried `evidence-tier: Mixed` and printed the same confidence beside every action, and a believed answer stopped capping priority, so doubt about a severe condition now asks for confirmation instead of burying it. A pinned release whose `routing.yaml` has no `evidence` field falls back to the frontmatter. Convergence is unchanged under Decision 7.

How the evidence would arrive: only through an issue, or a review someone chooses to share, since the repo receives no reviews. Until one arrives this condition has not been tested, and saying it held would be claiming evidence that does not exist.

## Decision 4: The tier ladder

- date: 2026-11-09
- status: Active
- executed: 44eb4b1

Standards and frameworks from standards bodies and open framework projects, statute and other binding legal text, and peer-reviewed research are Tier A; regulator guidance is Tier B. Vendor documentation of what a feature does is Tier B, alongside practitioner work and first-party lab measurement. Vendor claims about how well a feature works, how fast it is or how it compares are Tier C with the bias flagged. One author's judgement, or a model with stated assumptions, is Tier D and labelled. This is one rung below claude-code-project-best-practices (its Decision 15), which keeps first-party documentation at A because that repo is about one vendor's product; this repo grades many vendors and so cannot.

Where this departs from the ladder it was adapted from (moved here on 2026-11-24 from `analysis/evidence-tiers.md`, which every review fetches and which now points here):

The ladder is adapted, under the MIT licence, from `analysis/evidence-tiers.md` and Decision 15 in claude-code-project-best-practices. That repo grades by claim type too, but it keeps first-party vendor documentation of what a feature does at Tier A, because its subject is one vendor's product and the vendor is the primary source for it. This repo moves vendor feature documentation down to Tier B, one rung below, and puts peer-reviewed research at Tier A for every claim it supports, where the source repo lists it at B and lifts it to A only for performance and comparison claims. It also keeps first-party lab measurement at B even when the method and data are published, which the source repo would grade A for a re-runnable measurement, because a re-runnable run that nobody has re-run is still the maintainer's own number. And it leaves out the High, Medium and Low percentage bands that the source repo maps onto tiers, partly because that repo itself says the bands are cognitive anchors rather than empirically derived and partly because this repo's confidence is the pair of tier and convergence (Decision 3), and a third scale would invite readers to compare numbers nobody has measured.

What would prove it wrong: a change to the evidence rubric I use across my public research, which this repo follows rather than forks.

Amended 2026-11-24 by maintainer ruling (PR #3): the Tier A sentence now names open framework projects and binding legal text, and puts regulator guidance at B, matching `analysis/evidence-tiers.md` and `CONTRIBUTING.md`. Two rulings stay open in `SOURCES.md` under "Tier disagreements" (draft consortium papers and preliminary public drafts, suggested B until final; vendor prescriptive guidance, B or C), and either would amend this entry.

## Decision 5: The interview branches on size and profile first

- date: 2026-11-09
- status: Active
- executed: 44eb4b1

The first two questions are size band and rent-or-own profile. A small organization that rents its AI gets a branch defined as data in routing.yaml (`interview-branches.small-org`: eight surface questions, then only the `asks` rows those answers make eligible, then one 'anything else?'), measured at about twenty questions on the small-org fixtures; every other profile gets every eligible row. route.py prints the count as `questions-asked`, and CI holds the targets to it.

Measured on 2026-11-24, `scripts/route.py` counts 22 and 21 questions (`questions-asked`) on the two small-org fixtures and 75 and 64 on the two full-branch fixtures, and nobody has timed a run with a person answering. Re-measured on 2026-11-29, after the browser-agent and meeting-notetaker rows joined the branch's `asks`, the counts are 23 and 23 on the small-org fixtures and 77 and 65 on the full-branch fixtures.

Amended 2026-11-24 by maintainer ruling (PR #3): the branch is now data that route.py reads, and the "about twelve questions" claim gave way to the measured count.

What would prove it wrong: small-organization practitioners reporting that the branch misses a surface they run, measured by what they say in answer to the "anything else?" question.

How the evidence would arrive: those answers stay in the practitioner's session, so the maintainer sees them only if someone files an issue. The observable version is a surface family that the public record (a vendor default change, an incident report, a published survey) shows small organizations commonly run and that the small-org branch does not ask about, which the quarterly sweep can check.

## Decision 6: Reducers over raw exports, and no shell commands

- date: 2026-11-09
- status: Active
- executed: 44eb4b1

The repo ships local reducers that turn an admin export into signal keys and counts, and the fetched files contain no shell commands anywhere. The block asks for reducer output first, and a raw export is accepted only after a once-per-session warning, given before the paste, of what pasting it sends into the session and the provider's transcript.

What would prove it wrong: practitioners reporting that the reducers are harder to run than reading the export themselves.

How the evidence would arrive: through issues, the only channel. The maintainer can also observe a reducer failing on a vendor's current export format, which the reducer fixtures would show once a fixture is refreshed from a newer export.

## Decision 7: Every document starts single-source

- date: 2026-11-09
- status: Active
- executed: 44eb4b1 (the weekly review that runs the convergence check arrived at 12619c5)

Every document is born `convergence: single-source`. A practice becomes `converged` only through the weekly review's check, and at birth only by the standards route, meaning a published standard, statute or schema prescribes the practice and at least one independent implementation exists.

What would prove it wrong: an independent adoption survey becoming available, which would give a better basis for convergence than the standards route.

## Decision 8: One derived count line

- date: 2026-11-09
- status: Active
- executed: 44eb4b1 (the weekly review that re-derives the line from disk arrived at 12619c5)

The README carries exactly one count line (routable docs, signals, stubs, and the date it was last derived), and the weekly review re-derives it from disk. No other file states those counts.

What would prove it wrong: the line drifting from disk between reviews often enough that it gets quoted stale, which would argue for generating it in CI instead.

## Decision 9: No job files a new issue

- date: 2026-11-09
- status: Active
- executed: 12619c5 (no quarterly scan file exists yet, since the first sweep is not due)

The scheduled external scan updates one standing issue in place. Quarterly judgement sweeps produce dated scan files. Nothing feeds an inflow of automatically filed issues.

What would prove it wrong: a broken source or an expired claim sitting unnoticed past one weekly review, which would show the standing issue is not being read either.

## Decision 10: Measurement lives in the lab repo, linked by commit

- date: 2026-11-09
- status: Active
- executed: 44eb4b1 (the last placeholder citation was replaced and every lab link moved to lab master 91e44df at 754de93)

Every lab result cited here lives in [sdw-lab-benchmarks](https://github.com/flying-coyote/sdw-lab-benchmarks) and is linked by commit hash. There is no `research/` folder, because a copied result is a second copy that the lab corrects and this repo does not. No local or temporary path is ever cited as a source. The `measurement-claims` frontmatter holds only claims something can re-run; judgements carry a dated prose marker instead.

What would prove it wrong: a cited commit becoming unreachable, or the lab correcting a result and the document here not following within one release.

## Decision 11: Staggered revalidation, scoped expiry

- date: 2026-11-09
- status: Active
- executed: 44eb4b1

Only the maintained core carries `revalidate-by`: the four Always Fetch documents and every document the two small-org fixtures route to, staggered so no more than three fall due in any 30 days, each due on or before its earliest measurement-claim date, with ATLAS-dependent maintained documents at three months or sooner. Every other document is `maintenance: frozen`, carries no `revalidate-by`, opens its Summary with `Frozen reference: not revalidated since <last-verified>.`, and is exempt from the expiry gate while every structural check still reads it; an ATLAS release reopens a frozen ATLAS-pinned document on demand. The expiry check fails a pull request only when an expired claim sits in a document that pull request touches.

What would prove it wrong: expiries still clustering into one fortnight, or expired claims accumulating in documents nobody touches because the scoped check never fires for them.

Amended 2026-11-24 by maintainer ruling (PR #3): an outside review counted 24 of 31 documents due in five weeks, which is this decision's own falsifier, and one maintainer cannot revalidate 31 documents on any stagger. Six of the nine ATLAS-pinned documents are now frozen, so the three-month rule binds `revalidation-and-pins.md`, `surface-ownability.md` and `decision-sequence.md`. The schedule lives in `analysis/revalidation-and-pins.md` ("Maintained and frozen documents").

## Decision 12: Platform settings live in this repo

- date: 2026-11-09, revised 2026-12-21
- status: Active
- executed: 2026-12-21 (first product rows in `analysis/configure-before-you-buy.md`)

The per-product configuration rows (the setting, the AI risk it covers, the record it produces and where it lands, the licence tier and its release state) live in this repo, in `analysis/configure-before-you-buy.md` under "Product settings as read 2026-12-20", and the documents that need a product's detail point there. Until 2026-12-21 this decision kept them in a separate companion repository, ai-config-pointers, because they change on vendor release cycles; at the maintainer's direction they were folded into this repo, and the separate repository was never published. Each row carries its read date, and a row is never a grade, a comparison or a statement that any organization runs the product.

What would prove it wrong: the product rows going stale faster than they are re-read, or their volume crowding the method out of the documents the review fetches, either of which would argue for a separate file or release train.

How the evidence would arrive: the read dates on the rows against each release date, and the share of each fetched document that the product rows take up.

## Decision 13: Figures live on the site

- date: 2026-11-09
- status: Active
- executed: pending (no figure is published, so none is linked yet; the rule is in force for when one is)

Figures are hosted on securitydataworks.com and linked from the documents, because a figure pinned to a framework release would need regenerating here every month from a repo that holds no data. A figure is linked only once it is published.

What would prove it wrong: a linked figure going stale against its pinned release while the document citing it is current.

## Decision 14: Declared-gap stubs from the first release

- date: 2026-11-09
- status: Active
- executed: 44eb4b1

Five families the first release does not research (assistant oversharing, RAG and vector stores, agent builders and managed build platforms, AI the organization ships, and AI incident response) get signals in `routing.yaml` from the start, routing to stub documents that point at the standard to read instead and declare the gap. A stub becomes a routable document only when a researched source exists.

What would prove it wrong: practitioners reading a stub's output section as coverage rather than as a gap, or a stub family still lacking a researched source a year after the first release.

How the evidence would arrive: the first clause only through an issue. The second needs no practitioner, since the maintainer can check on 2026-11-10 plus one year (2027-11-10) whether any of the five stubs is still a stub.

## Decision 15: The decision sequence is the fourth Always Fetch document

- date: 2026-11-09
- status: Active (staged default, see below)
- executed: 44eb4b1

`analysis/decision-sequence.md` is fetched on every review and carries the ordering perspectives as one section. It ships `EMERGING` before the long-form article that argues the sequence is published, and gains a `follows:` line when it is.

What would prove it wrong: the sequence changing materially when the article is written, which would show it shipped before the argument was settled.

## Decision 16: Claim-level choices live beside the claim

- date: 2026-11-09
- status: Active
- executed: 44eb4b1

Choices about a single claim (which published range a document cites, or which tier a headline figure carries until a pending measurement runs) are recorded in that document's notes beside the claim, not as entries here, so this file holds only decisions about the repo.

What would prove it wrong: a claim-level choice that has to be found from outside its document, by the weekly review or a contributor, and cannot be.

## Decision 17: Monthly releases with a correction lane

- date: 2026-11-11
- status: Active
- supersedes: 2
- executed: 786b0b6 (first release under it: v2026.12.1 at b8ab016)

Everything in Decision 2 stands (the block pins a commit SHA with the release tag beside it, and each release publishes an offline bundle with its SHA-256 in `RELEASES.md`), except the cadence. Feature releases stay monthly at most and are tagged `vYYYY.MM`. A correction that cannot wait for the next monthly release (a wrong fact, a wrong citation, a front-door statement that contradicts the release record) ships as `vYYYY.MM.N`, numbered from 1 after the release it corrects. A correction release changes no routing behaviour and moves no golden, so a change that does either waits for the next monthly release. Decision 2's own failure condition was met on 2026-11-11, when an external review found front-door errors on the day v2026.12 was tagged, which is why this entry exists.

What would prove it wrong: correction releases arriving often enough that practitioners stop treating a pinned block as current, or a correction release that turns out to have changed routing behaviour.

How the evidence would arrive: practitioners' trust is visible only through issues, so the observable proxy is the count of correction releases between monthly releases in `RELEASES.md`. The second clause is checkable without anyone's help, by running the fixture check at each correction tag against the tag it corrects.

## Decision 18: Agent-drafted commitments and comparisons are confirmed before release

- date: 2026-11-29
- status: Proposed, pending the maintainer (not in effect until confirmed)
- executed:

Any sentence that commits the maintainer to something (a response time, a support window, a reporting channel) and any sentence that says two sources agree, converge or point the same way is confirmed before the release that first carries it, by the maintainer for a commitment and by reading both sources at the cited passage for an agreement, and the confirmation is recorded in `analysis/VERIFICATION-LOG.md`. The same applies to a correction of such a sentence, because a pass that fixes one defect can introduce another. The reason is that sentences of this kind are where a drafting agent's errors are hardest to see: on 2026-11-29 the first instruction in `SECURITY.md` still named GitHub's private vulnerability reporting while the repository setting read as disabled through the GitHub API, a commitment no check had compared with the setting, and the weekly review gained a step that compares the two.

What would prove it wrong: a release in which each such sentence was confirmed and a reviewer still finds one that the sources do not support, which would show the check is not catching the class.

How the evidence would arrive: through issues and outside reviews, the only channels the repo has.

## Staged defaults

Decisions 12 and 15 are applied as defaults and stay open until I confirm or change them. Both were staged on 2026-11-09, the date each entry carries, and neither had been confirmed as of 2026-11-24. Each is in effect as written; if one changes, the change is a new numbered entry that supersedes it.

Rulings due as of 2026-11-29, each open since the date given and each running on the default shown until it is made. This repo sets no deadline for a ruling, so none is given.

- Decision 14, whether the stub set may grow (open since 2026-11-29). Two stubs were added on 2026-11-29, `analysis/stubs/browser-agents.md` and `analysis/stubs/meeting-notetakers.md`, on this default: a family the README declared silent may get a stub when it has at least one control read at the publisher and one declared gap, and a stub may carry tiered actions, as the first five already do with three to seven each. Merging the pull request that carries them applies the default; a different ruling is a new numbered entry.
- The tag exception under Maintainer exceptions (open since 2026-11-11): the reason v2026.12 was cut in November, and whether the next routing-changing release is v2027.01. Default: v2027.01, which is when the 2026-11-29 routing change can ship.
- Tier for drafts and beta lists (open since 2026-11-24, in `SOURCES.md` under "Tier disagreements"), now including the OWASP MCP Top 10 beta. Default: B until final.
- Tier for vendor prescriptive guidance (open since 2026-11-24, same place). Default: B for what it prescribes, C for any figure.
- Tier for vendor security advisories and coordination-centre notes (open since 2026-11-29). Default: B, with KEV and NVD records at A.
- The Summary budget (open since 2026-11-29). Each of the eight researched documents whose Summary the 2026-11-29 edits changed has a Summary over the template's budget of about 350 words. Default: keep the budget as a target, hold each new action to one sentence, and trim at each document's next revalidation.
- Whether a correction release may carry fact corrections that sit in the same tree as a routing change (open since 2026-11-29). Default: no, since Decision 17 says a correction release moves no golden, so the 2026-11-29 count corrections reach a pinned block with the next monthly release.
- Decision 18 above (proposed 2026-11-29). Default: not in effect until confirmed.

## Maintainer exceptions

An exception to a decision above is recorded here with its date, the decision it departs from, and why.

- 2026-11-11, from Decision 2 ("Releases are monthly at most"), recorded on 2026-11-24 from the tags and `RELEASES.md` rather than at the time. v2026.12 was tagged at 9efe4e4 on 2026-11-11, one day after v2026.11 (a44a7cd, 2026-11-10), carrying the S4 and S5 question-wording change (fb7d3b9, b2f9998), and a correction release, v2026.12.1 (b8ab016), followed the same day under Decision 17, which was written that afternoon (786b0b6). The tags and the release record do not say why the second feature release could not wait, so the reason is left for the maintainer to add. One consequence is still live: v2026.12 used the December name in November, so under Decision 17 the next feature release, the first that may change routing, has no unused name before v2027.01, and a routing change waits for January unless the tag scheme changes so that a tag cannot name a month ahead of its date. Whether to change it is an open question for the maintainer.
