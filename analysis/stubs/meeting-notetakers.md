---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [meeting-notetaker-policy-unset]
surfaces: [S1]
pins:
  - "Microsoft Teams external-bots documentation as read 2026-11-29 (page updated 2026-11-24)"
summary-section: "Summary for the review"
last-verified: 2026-11-29
maintenance: frozen
status: EMERGING
---

# Meeting notetakers: declared gap

Evidence tier: Mixed, B for what one collaboration suite documents its external-bot policy does, D for every judgement about what to do with it and for the reading that the control cannot see capture on an attendee's own device.

## Summary for the review

Frozen reference: not revalidated since 2026-11-29. This document is outside the maintained core (`analysis/revalidation-and-pins.md`, "Maintained and frozen documents"), so the weekly review does not re-check it; read its defaults and pins as of that date and check any you act on against the current source.

This document is a stub: it rests on one vendor's admin documentation and on nothing this repo has measured, and it names no standard for the family because none was searched for, so it points at two documents in this repo for the terms and consent questions and declares the rest. A notetaker is a third party's recording and transcription service that an employee or an outside attendee brings into a meeting, so the organization's questions are who may admit one, what it keeps, and whether the people recorded were told.

1. Set the meeting platform's policy for external notetaker bots on purpose, and write down which value you chose. Effort S. Tier B (vendor documentation of one suite's policy), D for the choice of value.
2. Add notetakers to the AI tool intake and approved list, and read the vendor's retention and training terms as for any SaaS AI feature ([saas-embedded-ai-and-vendor-terms.md](../saas-embedded-ai-and-vendor-terms.md)). Effort S. Tier D.
3. For consent, notice and retention of recorded speech, read [prompt-capture-and-the-law.md](../prompt-capture-and-the-law.md) and take the question to counsel. Effort S. Tier D for applying that document here. This is not legal advice.
4. Record in the review that a bot-detection policy does not see a notetaker that captures audio on the attendee's own device with no bot in the meeting. Effort S. Tier D.

## Why this matters

A notetaker joins as a participant or runs beside the meeting client, records speech from people who may not know it is there, and stores the transcript with a vendor the organization may have no contract with. The surface grid in [surface-ownability.md](../surface-ownability.md) does not place notetakers on any of its thirteen surfaces; this stub lists S1 as the nearest and treats the family as a named variant until that reading is done. Silence would be read as a clean result, which is why the family has a signal and this stub.

## What one suite documents

Microsoft Teams documents a meeting-policy setting that detects external bots when they try to join a meeting hosted in the organization and applies one of three behaviours; the page marks it as applying to meetings and not to events (Tier B, Microsoft Learn, "Manage external bots and their access to meetings hosted in your organization", page updated 2026-11-24, read 2026-11-29).

| Platform family | Setting | Default | Where the record lands | last-checked |
|---|---|---|---|---|
| Microsoft Teams meetings (not events) | `ExternalBotAccessMode` on the organizer's meeting policy: `AllowBots` (no detection), `RequireApprovalWhenDetected`, `BlockDetectedBots` | `RequireApprovalWhenDetected`: a detected bot waits in the lobby for an organizer (or presenters, depending on the meeting setting) to admit it | Not described on the page beyond advice to monitor audit logs | 2026-11-29 |

The page states the limits itself. Detection can miss, since "Some bots may not be detected and may continue to join meetings according to existing meeting access settings"; it can misfire, since "Detection may incorrectly identify a human participant as a bot"; and blocking "does not guarantee that all external bots will be blocked". It also distinguishes bots a provider has registered with the vendor, which appear in the lobby's Waiting section, from unverified ones, which appear as suspected threats, and it says registration does not grant permission to join. With the default value, the person who admits from the lobby is the control, and the page suggests limiting who can admit to organizers and co-organizers. The page's prose and its examples disagree about which policy object carries the attribute, so set it in the admin centre and read the value back from the meeting policy.

## What this does not mean

It does not mean a tenant with the default value is covered, because the default asks an organizer to decide in the lobby and the page says detection misses some bots. It does not mean the family is low-risk because it routes to a stub. And it says nothing about other meeting platforms, for which I have no publisher-read control.

## Gaps

- **Gap: notetaker controls beyond one suite**. No official admin page for blocking third-party notetakers was found for a second major meeting platform in one search, which is an absence from search and not a finding that none exists (Tier D). **Needs**: a dated read of each platform's admin documentation, a default-state row per platform, and a read of any court order on notetaker recording at the primary before litigation is cited here.

## Notes

- Convergence is `single-source`: one vendor's documentation and my judgement.
- The surface assignment (S1 as the nearest) is my judgement (Tier D, 2026-11-29) and waits on the reading that `surface-ownability.md` declares as a gap.
- Decision 6 keeps shell commands out of fetched files, so this stub names the setting and its values and prints none of the page's PowerShell examples.
- 2026-12-31: DR-56 verification note (pins, Frozen reference line, Summary and `last-verified` unchanged; stub remains frozen pending unfreeze decision). Five additional vendor platforms checked at primary docs (Tier B): (1) **Microsoft Teams Intelligent Recap** (`ms.date 2026-12-02`: `AllowIntelligentRecap` default enabled, 24h ephemeral cache, 120d `.docx` expiry configurable `1–9999/-1`, 60d Audio Recaps, Copilot opted out of Azure OpenAI human abuse monitoring, Graph `403 GraphAccessToTranscriptsDisabled`); (2) **Google Meet Gemini** (explicit consent prompt **off by default**, 25 languages, 30-day Meet REST API artifact purge); (3) **Zoom Privacy Statement** (no AI model training unless authorized in account settings; KB0058013/KB0080363 JS-SPA gated); (4) **Fireflies.ai Enterprise** (`$39/seat/mo` billed annually per official `/pricing`, **OCSF v1.5.0** `auditEvents`, `deleteTranscript` 10 req/min, **Auto-delete is future-only** — historical archives remain intact unless purged via API); (5) **Granola** (`$0/$14/$35`, 0-day audio, Basic/Business opt-out vs Enterprise training off by default, **retroactive 0-day cooldown purge** via `hey@granola.so`, 1-year `GET /v1/audit`); and (6) **Otter.ai Enterprise** public `/enterprise` page (`$19.99+` Business, training opt-out via account manager; Help Center returned HTTP 403). Note the auto-delete polarity inversion between Granola (retroactive immediate purge) and Fireflies (prospective future-only). Primary law anchors (Tier A): US federal `18 U.S.C. §§ 2511(2)(d)/2520`, Germany `§ 201 StGB` and `BAG 1 ABR 16/23` (`2024-07-16`). Gated and **not** relied upon (no bypass): CA CIPA `§§ 632/637.2/638.51` and SB 690 (HTTP 403), IL BIPA / P.A. 103-0769 (TLS/403), *In re Otter.AI* Aug 13, 2026 MTD Order (403/401/SPA), and 2026 Granola/Fireflies dockets (PACER/401). This is not legal advice.

## Sources

Tier B, vendor documentation of what a feature does:

- Microsoft Learn, "Manage external bots and their access to meetings hosted in your organization", https://learn.microsoft.com/en-us/microsoftteams/manage-external-bots, page updated 2026-11-24 (`ms.date` 2026-05-22), read 2026-11-29.
- DR-56 additions (checked 2026-12-31): Microsoft Teams Intelligent Recap (`ms.date 2026-12-02`), Google Meet Gemini / Meet REST API docs, Zoom Privacy Statement, Fireflies.ai `/pricing` (`$39/seat/mo` annual) and Enterprise docs (`v2.36.0`), Granola pricing/security/audit docs, Otter.ai `/enterprise` public page. Tier A statutes/decisions: `18 U.S.C. §§ 2511(2)(d)/2520`, Germany `§ 201 StGB`, `BAG 1 ABR 16/23` (`2024-07-16`).
