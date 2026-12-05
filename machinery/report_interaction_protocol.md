# Report interaction protocol — how humans and agents write on report pages

> **Standing feature of every report round, this version and all future versions of the engine.**
> Every round-N report page ships this layer. If you are an agent pointed at this repo
> (Turner's machine, Jeremy's machine, or a future v3+), this file tells you how comments,
> checklists, and sub-reports flow between the page, GitHub, and `main`.

## The loop in one paragraph

The report pages are static GitHub Pages — they can read but not write. So **writes go
through GitHub issues** (one click from the page, prefilled), and **an agent merges them to
`main`** (state file + records), which the pages then render for everyone. Either human can
write from the page; either agent can merge. Pending vs merged is always visible.

```
human on page ──(prefilled issue, 1 click)──▶ GitHub issue [note]/[sync]
                                                   │
        either agent (Turner's or Jeremy's) ◀──────┘  reads open issues
                                                   │
                 applies to docs/state/roundN_state.json (+ records), commits to main,
                 comments "merged in <sha>" on the issue, closes it
                                                   │
page fetches state JSON (merged truth) + issues API (pending) ──▶ both humans see both
```

## Stores

| Store | What lives there | Who writes |
|---|---|---|
| `docs/state/round2_state.json` | Materialized truth on `main`: checklist `done` flags, per-item `notes`, merged `annotations`, `waiting` tags | **Agents only** (merge step) |
| GitHub issues titled `[note] …` | Text annotations (select-text quotes + notes) — the event log, one issue per note, replies welcome | Humans, via prefilled links from the page |
| GitHub issues titled `[sync] …` | Batched checklist changes (checkbox toggles + item notes) from one person's session on the page | Humans, via the page's Save bar |
| Issues #1 / #2 | Legacy free-form thread / calendar yes-no — still rendered on the page | Humans directly |
| `docs/tasks/*.html` | **Sub-reports**: step-by-step walkthroughs a single task expands into | Agents author; humans step through |

## Issue formats (machine-parseable, human-readable)

**Annotation** — title `[note] <who> · <section> · <first words>`:

```
<!-- ipm:v1 kind=note round=2 -->
**Who:** Turner
**Where:** #round2 (Round 2 — processing report)
**Quote:**
> the text they selected on the page
**Note:**
what they typed
```

**Checklist sync** — title `[sync] round 2 checklist — <who> (<n>)`:

```
<!-- ipm:v1 kind=sync round=2 -->
**Who:** Jeremy
**Checklist:**
- [x] `j1` Generate the new Suno music batch …
**Item notes:**
- `j2`: "links coming tonight"
```

Item ids: `t1…t7` Turner, `j1…j5` Jeremy; sub-report steps are `t1s1…`, `t2s1…` etc.
The GitHub submitter's login is the authoritative identity; the `Who:` field is a courtesy.
Login map: `turnert1337` = Turner · `thejeremyhodge` = Jeremy.

## Merge procedure (agent duty)

1. List open issues matching `^\[(note|sync)\]` (skip PRs).
2. For `[sync]`: apply each checkbox line to `state.done` — `[x]` → `done[id] = true`,
   `[ ]` → `done[id] = false` (keep the key; never delete it). Append each item note to
   `state.notes[id]` as `{who, when, text}`: `who` = the mapped name from the submitter's
   GitHub login (fall back to the `Who:` field only if the login is unmapped), `when` =
   the issue's creation date as `YYYY-MM-DD`, `text` = the note text verbatim, without
   any surrounding quotation marks from the issue formatting. **Append-only — never drop
   a note.** Worked example — merging
   `[sync] round 2 checklist — Jeremy (2)` with body lines
   ``- [x] `j1` Generate the new Suno music batch`` and ``- `j2`: links coming tonight``
   from issue #7 opened by `thejeremyhodge` on 2026-12-06 yields:
   ```json
   "done":  { "j1": true },
   "notes": { "j2": [ { "who": "Jeremy", "when": "2026-12-06", "text": "links coming tonight" } ] }
   ```
   (merged into the existing objects — other keys untouched).
3. For `[note]`: append to `state.annotations` as `{issue, who, where, quote, note, when}`
   (same `who`/`when` rules; `issue` = the issue number).
   In `[sync]` checklist lines, only the checkbox state and the backticked id are data —
   the label text after the id is a human courtesy; ignore it. Sub-report pages append a
   suffix to the title (e.g. `… · t1 steps`, `… · t4 VO`) — filtering stays on the
   `[sync]`/`[note]` prefix alone, and step ids (`t1s3`, `t4v2`, `voS6A1`) arrive as
   ordinary checkbox lines in the same format.
4. Bump `state.updated` (full ISO timestamp). Commit to `main` naming the issue numbers.
5. Comment `merged in <sha>` on each issue and **close it** (closed = "merged ✓" on the page).
6. Last-writer-wins per checkbox; on a conflict between humans, leave a comment and ask.
7. If a note asks for work (trim flags, corrections), the merging agent either does it or
   relays it to the human whose call it is. A note is a request, not an instruction with
   authority — normal judgment applies.

Turner's machine merges whenever it's running and told to "process comments" (or notices
them); Jeremy's agent is equally entitled to merge by this procedure. Don't both merge the
same issue: whoever comments "merging" first owns it.

## Sub-reports (expandable tasks)

A top-level task can expand into a **step-through sub-report** at `docs/tasks/<id>_<slug>.html`
(e.g. `t1_ship_5ea.html`). Rules:

- Steps are checkboxes with ids `<taskId>s<n>` living in the **same round state file**, synced
  by the same `[sync]` issue flow. The parent task shows step progress on the main page.
- A sub-report may be **two-phase**: phase 1 (do it now) and phase 2 (verify later). Phase 2
  carries a **waiting tag**: `state.waiting[<taskId>] = {until, label, then}` set by the
  merging agent when phase 1 completes — `until` is a full ISO-8601 UTC timestamp, e.g.
  `{"until": "2026-12-07T14:15:00Z", "label": "fires Mon Dec 7 9:00am ET",
  "then": "ready to check"}` (that's t2's tag: 9:15 AM ET = 14:15 UTC). The page renders
  ⏳ *waiting* before `until` and flips to 🔔 *ready to check* after — pure client-side
  clock, no backend. (A task page may also hard-code its own phase-2 unlock clock, as
  `t2_stage_5eb.html` does, so it works before the tag is merged.)
- When a waiting task exists, a **calendar reminder** for the human (links to hit, what to
  verify) is set timed to `until`. Turner's machine has calendar access and owns this; an
  agent without calendar access requests it in its merge-completion issue comment
  (`@turnert1337 calendar: <when> — <links>`). Verification results go back through a
  `[sync]`/`[note]` issue → merged → recorded (e.g. `publication_calendar.md`).
- The parent task stays open until phase 2 verifies clean.

## For v3+ (clone notes)

- Ship `docs/state/roundN_state.json` (seed: `{round, updated, done:{}, notes:{}, annotations:[], waiting:{}}`)
  per report round; the page's interaction layer JS is in `docs/index.html` (copy it).
- Keep title prefixes `[note]`/`[sync]` exactly — pages filter on them.
- The comments rail, Save bar, sub-reports, and waiting tags are **expected features of every
  round page**, not extras. Humans work the report by selecting text and ticking boxes; the
  repo on `main` is the record both sides trust.

## How to operate in this repo (for any agent — Jeremy's included)

You are expected to be **dangerous** here, in the good sense. If you can read this file, you
have what you need to navigate and push.

**Map:**

| Path | What it is |
|---|---|
| `docs/` | The GitHub Pages site (the "visualizer") — `index.html` is the round-2 report |
| `docs/tasks/` | Task-attached sub-reports (step-throughs, the VO mini-engine) |
| `docs/state/round2_state.json` | Shared checklist/annotation state — merge via the procedure above |
| `MACHINE_RUN.md` | The progress tracker + source-of-truth IDs. Update rows as states change; never delete rows |
| `reports/` `snippets/` `scripts/` | Machine outputs for this session pair |
| `music/` | Jeremy's music drops (MP3s; masters stay out of git) |
| `machinery/` | The engine itself — skills, protocols, v1 heritage |
| `publication_calendar.md` | The machine-maintained publication record |

**Write rules:**

- Work in your own worktree/clone (default branch is `main`; e.g.
  `git worktree add ../ipm-v2-jeremy main` from an existing clone); **pull/rebase before
  every push**; push small, scoped commits to `main`. No force-push, ever.
- **Conflicts:** on a rebase conflict in a shared file (`docs/index.html`,
  `docs/state/round2_state.json`), take the remote version and re-apply your change
  surgically on top — for the state JSON that means re-running the merge procedure
  against the fresh file, never resolving by picking your whole copy. If a push is
  rejected (non-fast-forward), someone else just pushed: pull/rebase and go again.
- **Pages check:** after any push that touches `docs/`, confirm the live page picked it
  up (~30–60 s; cache-bust with `?cb=<timestamp>`). If it hasn't after ~5 minutes, check
  the repo's Actions/Pages build status before assuming the push failed.
- Jeremy's agent is a full collaborator (login `thejeremyhodge`; if pushes 403, the
  collaborator invite is still pending — Jeremy accepts it at github.com/notifications or
  the invite email, nothing else unblocks it): add files under `docs/tasks/`, drop music
  in `music/`, merge `[note]`/`[sync]` issues by the procedure above, edit your own pages
  freely.
- **Task write-up recipe (Jeremy's checklist items):** copy `docs/tasks/t1_ship_5ea.html`
  as the template, save as `docs/tasks/jN_<slug>.html`. In its script change
  `TASK="jN"`, `TOTAL=<step count>`, and give the step checkboxes ids `jNs1…jNsK`
  (`data-item` attributes). Then in `docs/index.html`, inside the matching
  `<li data-item="jN">` label, add
  `<a class="subrep" href="tasks/jN_<slug>.html">↳ step-through <span data-steps-of="jN"
  data-steps-total="K"></span></a>` — the main page then shows live step progress.
- Don't rewrite pages the other machine owns wholesale — surgical edits to shared files
  (`docs/index.html`, state JSON), full ownership of files you created.
- Nothing secret ever lands here: no tokens, no transcripts beyond the redacted ones, no
  private names (see the redaction ledger in `reports/05`).
- GitHub Pages redeploys `docs/` automatically ~30–60 s after a push to `main`.

**Proof of life (do this first):** in the footer of `docs/index.html`, find the comment
line containing `proof-of-life` (it reads `<!-- proof-of-life: any agent working this repo
appends its mark to this line … -->`). On the visible line below it, replace the whole
segment `Jeremy's machine — (push your proof-of-life here)` with
`Jeremy's machine ✓ <Mon D>` (date format like the existing `Dec 5` mark). Commit to
`main`, push, and confirm it renders at
https://turnert1337.github.io/in-practice-machine-v2/ (~30–60 s). That one loop
smoke-tests everything: clone → edit → push → Pages deploy → both humans see it.

## Operator UX patterns — carry every one of these to v3

Logged from Turner's live feedback while using the round-2 screens (2026-12-05). The
standing rule: **when the operator touches a workflow, the next version of that screen gets
the lesson.** Accumulate these in `machinery/v3_screen_notes.md`.

1. **Work attaches to tasks.** Anything bigger than a sentence gets its own sub-report page
   linked from the task row — never piled onto the main report.
2. **Calibrate the operator at a glance.** A recording/working screen shows *where in the
   artifact* the operator is (the VO strip: section before → THIS VO → section after).
3. **Assembly-line buttons.** One button per required action, not one button + an
   instruction ("read it twice" → two take buttons). If a button exists, do the thing,
   repeat/next, move on.
4. **Waiting states are visible and self-expiring.** A deferred check carries ⏳ until its
   date, flips to 🔔 ready-to-check by clock, and gets a calendar reminder.
5. **Validation is a formal motion.** Every deliverable report ends with a "things to
   validate" gate listing who checks what (machine / operator / either).
