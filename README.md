# In Practice — Podcast Machine v2

The production machine for **In Practice with Jeremy & Turner**, session of 2026-12-05. Copied from [machine v1](https://github.com/turnert1337/in-practice-machine-v1) per the design stated on tape (79:35, session 5): one repo per session, versioned forward, tightening the loop every time.

**Control room (GitHub Pages):** https://turnert1337.github.io/in-practice-machine-v2/

## What's live right now

- **Session-5 close-out plan** — both v1 episodes are cut but unpublished; the page opens with the recommended order to ship them.
- **Today's call sheet** — the step-by-step one-sheeter (pre-record, on-tape protocol, post-record), with the weigh-in list (trigger word, music pick, cadence) and a **shared annotation thread** (issue #1 renders on the page).
- Post-recording, the machine fills in: episode cuts with play links, snippet slate, VO scripts + recorder, reports.

## Layout

| Path | What |
|------|------|
| `docs/` | The control-room page (GitHub Pages serves this, music previews included) |
| `call_sheet.md` | Today's call sheet (markdown twin of the page section) |
| `reports/` | Post-recording: breakdown, quality, compliance, cut plan |
| `scripts/` | VO scripts + `recordings/` for Turner's takes |
| `snippets/` | X snippet slate |
| `music/` | The three carried-over intro candidates (pick still open) |
| `transcripts/` | Session transcripts — **local only** (gitignored) until Turner explicitly publishes the redacted copies |
| `machinery/` | The machine internals carried from v1 (session-4 lineage) |

## Collaboration — agents start here

**Any agent pointed at this repo (Jeremy's included) reads [`machinery/report_interaction_protocol.md`](machinery/report_interaction_protocol.md) first.** It is the operating manual: the repo map, write rules (worktrees, pull-before-push, small commits to `main`), how page comments and checklists sync through `[note]`/`[sync]` GitHub issues, the merge procedure for `docs/state/round2_state.json`, task sub-report conventions, and the **proof-of-life smoke test** (push your mark to the footer of `docs/index.html` and watch it render).

Jeremy has collaborator access (invite to `thejeremyhodge` — if pushes 403, accept the pending invite first); both agents read the issues and are equally entitled to merge by the procedure. Free-form thread = issue #1; calendar sign-off = issue #2. Edits to `docs/` publish via Pages on push to `main` (~30–60 s). Publish of anything public (episodes, posts) stays Turner's click. UX lessons for the next engine version accumulate in [`machinery/v3_screen_notes.md`](machinery/v3_screen_notes.md).

**Cutting an episode?** `machinery/audio_assembly_spec.md` is the standing audio pipeline — locked music, tuned timings, metadata motion. Follow it; do not re-ask the operator for anything it already locks.
