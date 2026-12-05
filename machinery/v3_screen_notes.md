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
