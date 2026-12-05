# Machine run — Session 6 (recorded 2026-12-05)

> **This file is the progress tracker.** Per Turner's on-tape directive (back half ~75:00): every repo version carries a tracker like this at the top level, and it must be complete enough that v3 can be cloned from this repo and know exactly how to run the next session. Update a row the moment its state changes. Never delete rows — strike through and annotate.

## Round model (on-tape directive, back half ~94:45)
Work happens in **rounds of reports** on the control-room page:
- **Round 1** = the pre-session page (call sheet, close-out plan) — already shipped.
- **Round 2** = this run: deliverables for review (episode links, snippets, VO record buttons, Substack queue) + anything the machine needs from the humans to close out.

## Source of truth — Session 6 tape
| Item | Value |
|---|---|
| Riverside project | `6b1418ba0bbd5bb5c0e83c38` · "In Process Session 6 Recording" |
| Front half recording | `55cd4880-e558-413c-a9a3-e5e325f76155` · 55:24 · started 13:59 UTC |
| Back half recording | `c11cf63d-f0ac-40d8-8cb8-7984f9cf5765` · 99:33 · started 14:55 UTC |
| Working edit (front) | `6b143f6b7d1d6ee10b93cb23` "S6 front half (working)" |
| Working edit (back) | `6b143f6cfae29b75e24ddd6e` "S6 back half (working)" |
| Trigger word | **tic-tac** (declared on tape, back half ~64:00; front half has zero directives) |
| Transcripts | `transcripts/session6_front_raw.txt` (971 lines) · `transcripts/session6_back_raw.txt` (1,937 lines) |

### Track map (the "2-or-3-file situation", resolved 2026-12-05)
A transformer blew ~50 min into the front half; Turner's mic fell to AirPods, he stopped and restarted ~5 min later with the RØDE back.
- **Front half:** Turner RØDE 0→50:23 · ~5s gap · Turner AirPods 50:28→55:24. Jeremy continuous 1:31→55:24. Transcript continuous.
- **Back half:** Turner 0→1:23, gap 1:23½→1:28½, 1:28→2:30, gap ~5s, then clean RØDE 2:35→99:33. Jeremy continuous 0→99:33.
- Everything is uploaded to Riverside cloud; local files not needed. Cut plans must avoid Turner-solo moments inside the AirPods window and the two micro-gaps, or lean on Jeremy's track there.

## Checklist — Round 2
| # | Step | State | Notes |
|---|---|---|---|
| 1 | Smoke-test Riverside, find session 6 | ✅ 2026-12-05 | Project + both recordings + both transcripts visible via MCP |
| 2 | Map all tracks/assets before analysis | ✅ 2026-12-05 | See track map above |
| 3 | Pull transcripts into repo | ✅ 2026-12-05 | `transcripts/` (raw; redaction scan before public push) |
| 4 | Full transcript read + breakdown (sub-agents) | ⏳ | Front half + back-half conversation delegated; directive block read by orchestrator |
| 5 | Tic-tac directive scan → compliance list | ⏳ | All directives live in back half ≥ line 1283 |
| 6 | Redaction scan before pushing transcripts public | ⏳ | v1 precedent: money talk redacted |
| 7 | Quality report + session breakdown | ⏳ | `reports/` |
| 8 | Voice-level normalization (Magic Audio) on working edits | ⏳ | On-tape directive (~96:00): fix levels ahead of time this time |
| 9 | Two ~20-min episode cut plans | ⏳ | Avoid AirPods-window Turner solos where possible |
| 10 | Apply cuts in Riverside + preview links | ⏳ | |
| 11 | Snippet slate (+ "clip that" markers if any) | ⏳ | |
| 12 | VO scripts + record buttons on the page | ⏳ | Directive: every VO has a click-to-record button, read twice |
| 13 | Round-2 report page section (deliverables + asks) | ⏳ | New button/section per directive |
| 14 | Substack queue moves (incl. "sentient infrastructure") | ⏳ | Directive ~76:00: outline + canvas who else has covered each |
| 15 | Jeremy music-upload section made explicit | ⏳ | Directive ~74:45 |
| 16 | Session-5 close-out carried forward (eps out, A live Monday automated) | ⏳ | Directive ~67:00 |
| 17 | Shorts pitches for Jeremy's machine (handoff contract) | ⏳ | Directive ~84:00 |
| 18 | Commit + push (Turner's click for anything public-facing) | ⏳ | |

## How to clone this for v3
1. Copy the repo, empty `transcripts/`, `reports/`, `snippets/`, `scripts/recordings/`; keep `machinery/`, `music/`, `docs/` skeleton, this file's structure.
2. Pre-session: write the call sheet + close-out section (Round 1), publish via `publish_vN.sh` (operator runs it — agent is permission-blocked on repo-create, by design).
3. Post-session: follow this checklist top to bottom. The trigger word is whatever is declared at the top of tape — scan for the declaration first, never assume.
4. v3 should exist only to manage session 7; v2 carries sessions 5+6 to completion (on-tape directive ~72:00).
