# v3 screen notes — operator UX lessons the next engine version inherits

> Standing rule (Turner, 2026-12-05): *"whatever we do, pepper in those meta-things to make
> sure v3 has a better screen for when you need to reach for X motion."* When the operator
> touches a workflow and corrects it, the lesson lands here, dated. v3 reads this file
> before building any operator-facing screen.

## 2026-12-05 — from the round-2 / VO tooling session

- **VO recording screen** (now `docs/tasks/t4_vo_takes.html` — copy this screen for v3):
  - All VOs on ONE page, their own report, attached to the VO task — not inline on the
    main report. Turner: "all VOs should be on one page, their own report, attached to
    that task."
  - A slim **flow strip per take** showing at a glance where the VO lands:
    `[section on X] [♪ sting] [THIS VO] [section on Y]`, and for intros
    `[♪ intro music] [THIS INTRO VO] [first section, on: …]`. The operator can't
    calibrate delivery without seeing position + neighboring topics.
  - **Two record buttons — take 1, take 2** — not one button with "read it twice."
    Assembly line: if a button exists, do the thing, repeat/next, move on. The machine
    picks between takes or splices the best of both.
- **Bridges are formal transitions**: music sting = audible end-of-chapter, then a
  narrated "that sums up X; next, Y" bridge (previous-narrator style). Lean, two
  sentences. Chapters are formalized for the platforms (ID3 + show-notes timestamps).
- **Task rows expand into step-through sub-reports** (`docs/tasks/tN_*.html`) with their
  own checkable steps, synced through the same state file.
- **Two-phase tasks carry waiting tags**: ⏳ until the real-world date, auto-flip to
  🔔 ready-to-check (pure client-side clock), paired with a calendar reminder holding
  the exact links to check.
- **Every deliverable report ends with a validation motion**: a "things to validate"
  table naming who verifies what (machine / operator / either).
- **Shared writes with zero backend**: prefilled GitHub issues (`[note]`/`[sync]`) +
  agent merge to `docs/state/roundN_state.json` on main. See
  `machinery/report_interaction_protocol.md`.
- **Close-out receipt is a formal motion**: every version report ends with a session
  receipt — tokens (measured, not estimated), sub-agent count, which models ran which
  motions, external-action counts. Template: v2's `reports/07_s6_session_receipt.md`.
  Opened on day one, kept current, finalized at close-out.

## 2026-12-07 — delivery + capture patterns (music-pick session)

- **Focus-shift delivery (standing, Turner):** after the machine finishes a processing
  pass, the hand-back is not a chat message alone — the machine *shifts focus on the
  operator's machine to the screen where the next human action happens* (AppleScript /
  browser focus). Chat text carries the status; the screen carries the action.
- **Local drop-box capture screen:** when the machine needs a file from the operator
  (a VO take), serve a localhost page with the script + two-take recorder + one submit
  button that POSTs to a local server; a background watcher wakes the agent the moment
  the file lands. No cloud roundtrip, no lost browser-tab blobs.
- **Audition with the real thing:** music candidates are only judgeable inside a mockup
  of actual use — theme opens full, ducks under the operator's own recorded VO. Raw
  track + in-context mockup, side by side, per candidate.
- **De-voice before re-generate:** when the complaint is a vocal, stem-separate the
  existing track first (demucs; vocal-stem mean volume identifies which track carried
  the voice) — cheaper than regenerating, and it answers "which one did you mean."
- **Annotations live on the artifact (standing, Turner, issue #4):** operator notes are
  hoovered up into the page they were made on — rendered inline on the exact card/row
  they annotate, not pooled at the bottom. GitHub issues / commits are the ferry and the
  durable store; the page is the display. Merge loop must be fast enough that a note
  shows up on the next deploy after it's filed.
- **Timing/padding editor pattern (2026-12-07):** when the operator needs to tune
  continuous values (fades, duck levels, padding), ship a one-off Web Audio editor:
  the whole episode as a playable skeleton (real music + real VO, placeholder chapters),
  one slider per value grouped by section, a visual timeline where music height = level,
  save → prefilled issue with the settings JSON the machine applies to the real cut.
  Hearing + seeing + dragging beats describing numbers in chat.
- **Every tool screen carries the annotation layer (2026-12-07, Turner):** the note box
  is always open (never gated behind using the tool first), select-any-text → annotate,
  and during playback a stamp button pins the playhead timestamp into the note. Saved
  annotations merge to state and render back on the same screen — each tool is its own
  historical visual artifact with the operator's marks on it.
- **VO recorder is one button (2026-12-07, Turner):** press record; press again to re-record
  over it; NO playback affordance — "either I nailed it or I didn't." Two-take buttons and
  players are retired.
- **Whisper fact-check gate (standing):** every captured VO take gets transcribed locally
  before selection; the machine verifies the read matches the script AND the actual cut's
  chapter order, and scans for the trigger word (operators issue tic-tac instructions
  mid-take — those takes carry directives, not content).
- **Tuning panels get click-to-seek:** click the timeline to audition from that exact spot.
- **One-click submit (2026-12-07, Turner):** operator tuning screens are served from the
  local drop-box server (same origin), so submit is a single button that POSTs straight
  to the machine's watch folder — no GitHub tab, no second click. The repo still gets the
  round's page pushed as an artifact; the machine ferries the submitted JSON into state.
- **Centered-ramp transition model (Turner's spec, round 3):** one global voice↔content
  gap, one global music ramp; every fade is centered on the junction it bridges —
  it contains the gap and bleeds (ramp−gap)/2 into the audio on both sides.
- **Loudness normalization is ALWAYS the final polishing step (2026-12-07, Turner):**
  narration VOs and chapter content must sit at the same integrated loudness (−16 LUFS
  podcast spec) — normalize every element before mixing, and re-verify on the final
  master; if it must happen in Riverside (Magic Audio / normalize-on-export), it runs
  last, after all other decisions are locked.
- **Metadata review screen (2026-12-08, Turner — standing for every episode):** before
  publish, serve a per-episode screen listing every platform-required metadata item with
  WHERE it lands (badges: ID3 / Substack field / RSS), a content-specific suggested value
  in an editable box (edit = operator's lock), and a per-item annotation box; one-click
  submit locks the set. Open items (e.g. missing cover art) are badged OPEN, never buried.
