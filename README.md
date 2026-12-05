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
| `transcripts/` | Raw session transcripts |
| `machinery/` | The machine internals carried from v1 (session-4 lineage) |

## Collaboration

Jeremy has collaborator access; both agents read the issues. Annotations on the call sheet = comments on issue #1. Edits to `docs/` publish via Pages on merge to `main`. Publish of anything public stays Turner's click.
