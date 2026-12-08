# Audio assembly spec — THE standing pipeline for every episode

> Written 2026-12-08 after the 5EA tuning rounds. **Model-agnostic**: whichever agent
> runs this machine (Fable, Opus, GPT, anything) follows this file, not session memory.
> Turner's directive: "future podcast cuts will use this music, this padding I tuned,
> and the refined metadata direction — I hopefully don't have to tell you again."
> If the operator re-tunes anything, update `assembly/locked_settings.json` AND this file.

## The locked sound (do not re-ask; re-tune only on operator request)

| Thing | Value | Source file |
|---|---|---|
| Theme | **Brass Sprint** (energetic jazz combo; Turner's pick, "this one for sure") | `docs/music/candidates/b2_1_brass_sprint.mp3` |
| Bed (looping, seamless) | groove-body loop of the theme | `docs/music/candidates/brass_sprint_bed_v2.mp3` |
| End sting | **drum tag** @ 80% gain, trimmed to 2s | `docs/music/candidates/fl_drumtag.mp3` |
| All settings | `machinery/assembly/locked_settings.json` | gap 0.75s · ramp 6s · leadIn 3s · duckFade 3s · duck 40% · bridge 55% · endPad 1s |
| Loudness | **−16 LUFS integrated, −1.5 dBTP, on every element AND the final master** | loudnorm |

## The structural model (Turner's spec, verbatim intent)

- **Centered ramps:** one global `gap` (voice ↔ content silence) and one global `ramp`
  (every music fade). Each fade is centered on the junction it bridges: it contains the
  gap and bleeds `(ramp−gap)/2` seconds into the audio on BOTH sides.
- **Episode shape:** bed full for `leadIn` → ducks (duckFade) to `duckLevel` under the
  ENTIRE intro VO (bed never stops or restarts — a restarting bed is a defect) → ramp
  out into chapter 1 (dry) → for each bridge: ramp in to `bridgeLevel`, bridge VO rides
  it, ramp out into next chapter → after the last chapter: ramp up to `duckLevel`, outro
  VO on the bed → rise to full for `endPad` (one beat) → **straight into the drum tag →
  end.** No trailing padding after the tag.
- **Bridges are formal:** "that sums up X; next, Y" previous-narrator style, two sentences.

## The pipeline (what 5EA actually ran — repeat it)

1. **Capture VOs** on a local drop-box screen (template: `assembly/templates/vo5ea.html`
   + `server.py` on :8765). **One record button per take, re-record overwrites, NO
   playback** (operator rule). Submit posts files + a done-flag; a background watcher
   wakes the agent.
2. **Whisper fact-check gate (mandatory):** transcribe every take locally
   (openai-whisper, base model, py3.11 venv). Verify (a) the read matches the script,
   (b) the script matches the ACTUAL cut's chapter order — read the cut's aligned
   transcript first, never trust scripts written before the cut existed (5EA's first
   scripts described the wrong episode; caught here), (c) scan for the session trigger
   word — operators issue directives mid-take (5EA: the "tic-tac" take a4_t1 = directive
   D29, not content).
3. **Elements:** export the episode cut from Riverside as MP3; slice full chapters at
   the transcript-mapped boundaries; **loudnorm every chapter and every VO to −16 LUFS**
   (narration vs chapter level mismatch is the #1 flagged defect; normalization is
   ALWAYS the final polishing step — if it must happen in Riverside, it runs last,
   after all other decisions are locked).
4. **Tuning rounds (only when the operator wants changes):** serve the element-check
   panel locally (`assembly/templates/panel.html`): episode-in-miniature, real elements,
   per-value sliders, click-to-seek, one-click submit to the drop-box. Iterate until
   "ship it."
5. **Assemble:** compute the schedule from the locked settings + real durations, mix
   with ffmpeg (bed volume = piecewise expression; clips adelay'd; amix normalize=0;
   final loudnorm), write ID3v2.3 with **CHAP chapters** + title/artist/album.
   Worked example of the mix code: the session transcript around `plan.json`
   (`assembly/example_5a_plan.json` holds 5EA's computed schedule).
6. **Seam QA (mandatory):** whisper-transcribe a window across every seam of the final
   master (open, each bridge, close) and verify order + no collisions. Ship nothing unheard.
7. **Metadata review screen (mandatory before publish):** serve per-episode
   (`assembly/templates/metadata.html`): every platform item with WHERE-it-goes badges,
   content-specific suggested values in editable boxes, per-item annotation, one-click
   lock. Items: title · show · authors · description/show-notes (with chapter timestamps
   — Spotify parses them) · chapters · numbering · slug · publish timing · cover art ·
   explicit · tags. Apply the operator's locked values (re-tag the MP3 if ID3 fields
   changed — `-c copy` remux, no re-mix), then stage the Substack packet.
   Metadata review is usually MULTI-ROUND. Round N+1 screen rules (operator, 2026-12-08):
   items already locked collapse into an "already locked" section at the bottom
   (carrot-collapsed); open items stay on top; always include a freehand reply box.
   **Standing metadata values (locked 2026-12-08, round 1 of 5A):**
   - **Title = gauntlet, every episode.** Never ship the internal E-code as the public
     title. Run the title gauntlet: independent sub-agents generate candidate titles
     from the full episode content (angles: value/how-to, curiosity/bold-claim, playful),
     then cheap persona'd calls role-playing the target audience (devs running agents,
     eng managers, indie hackers, AI-curious PMs, researchers) rank the pool for
     compulsive listening ("I need to know that" / "that will be fun"); Borda-count the
     ballots and put the TOP 3 in front of the operator to choose. Seasoning: strong
     value, how-to energy, no "we", not story-specific — reach across the topic
     (example: "How to Manage an Army of PhD Interns").
   - **Description opener, canonical for ALL episodes, verbatim:** "Jeremy and Turner
     run large teams of AI agents, and every couple weeks, they sit down to trade
     notes. Starting in 2026, they decided to build a machine to convey the highlights
     of those conversations to a weekly podcast. *This is that podcast!*" (italics on
     the last sentence). Then "On this episode:" + the dot-separated highlights, then
     chapters, then links, and **recorded + shipped dates at the very bottom**.
   - **Show name (locked 2026-12-08):** "In Practice with Jeremy & Turner" — RSS
     channel, ID3 album, everywhere. Never bare "In Practice".
   - **Numbering:** E-codes (E05A…) stay internal. Public number = next row of
     `machinery/episode_ledger.md` (the REAL published series — public #1 and #2
     predate this repo). Read the ledger before setting episode metadata; append a
     row at publish. Season 1, type Full, on Substack's episode-metadata panel.
   - **Description links (operator, 5A round 2):** Turner's links = X
     (https://x.com/Pseudo_Turner) + the Substack. Jeremy's links held out until he
     confirms them with Turner (wants: his thryv site, X, LinkedIn).
   - **Authors:** "Jeremy Hodge & Turner Tomlinson". **Explicit:** clean. **Tags:**
     podcast, AI agents, In Practice.
   - **Cover art lives at** `machinery/podcast_assets/in-practice-cover-3000.png`
     (3000×3000 podcast standard; 1400 jpg beside it; ep04 title/outro cards too).
   - **Slug:** derived from the chosen public title, shown to the operator again after
     the title is picked.
8. **Publish = operator's click.** Always. Then verify feed + Spotify and record in
   `publication_calendar.md`.

## Operator-interaction rules baked into every screen

- Focus-shift delivery: after processing, shift the operator's machine to the next-action screen.
- Annotations live on the artifact (always-open box, select-text, playhead stamps) and
  are ferried to state/commits by the agent.
- One-click submit everywhere (local same-origin POST; never a second GitHub tab).
- Screens are kept as historical artifacts (`docs/tasks/*_artifact.html`) with the
  operator's marks merged into `docs/state/*.json`.

## Carry-forward per episode

- 5EB and all future: reuse this spec + locked settings as-is; re-ask NOTHING except
  the content-specific pieces (scripts vs the actual cut, chapter titles, metadata values).
- The metadata item list gets refined by each episode's annotation round — fold refinements
  back into the template and this spec.
- Open asset as of 2026-12-08: **cover art** (no file in repo; flagged on the 5A metadata screen).

## Publication receipt (standing, added after public Ep 3 / 5EA, 2026-12-08)

Step 8 ends with a **receipt page** at `docs/tasks/tNN_publication_receipt_<ep>.html`
(model: the 5EA one): episode + public number, publish timestamp, live links
(Substack post, Spotify episode, RSS), the brief processing receipt (what was done,
by whom), and recommendations for the next episodes. Shareable via GitHub Pages —
this is the link the operator sends Jeremy. Update the episode ledger row with it.

## Streamlining queue — BEFORE 5EB (operator directive, 2026-12-08)

The 5EA publish needed three manual operator touches. Work these before the next cut:
1. **Substack session**: Turner one-time exports the `substack.sid` cookie to the
   macOS keychain (service `substack_sid`, per the access skill path B) → headless
   drafting + audio upload via the internal API; removes the sign-in-code step AND
   the >10 MB drag (the chrome file_upload tool caps at 10 MB — the drag exists only
   because the agent has no session for a direct upload).
2. **Schedule, don't live-click**: Substack's publish flow supports scheduling. Stage
   fully + schedule the Monday slot; the operator's approval becomes a one-click
   confirm on the metadata screen days ahead.
3. Chapters note: Substack re-encodes uploads (34 MB 192k → 23 MB) but **ID3 CHAP
   frames survive** (verified on Ep 3). Keep embedding them.

## Review-delivery rules (operator, issue #7, 2026-12-08)

- **Podcast variants are delivered as an in-page listen**: the cut playable on the
  review screen with a "flag at playhead" button — click captures the timestamp and
  opens a note box. Trim flags ride the same one-click submit as everything else.
- **One screen per round**: listen+flags, VO step link, title pick, description,
  chapter titles, schedule intent, locked canon (collapsed), freehand — one submit.
- **Operator action screens are served from localhost:8765** (template dir), never
  from GitHub Pages: an https Pages page cannot POST to the local drop-box (PNA),
  so its save falls back to the GitHub-issue relay — that fallback is for the
  SHAREABLE copies only. Every report page ends with a hand-off-to-machine button.

## Hardened on 5EB (2026-12-08): the deterministic core

- `machinery/assembly/assemble_episode.py` **is the assembly step now**: give it
  loudnormed `vo_*.wav` + `ch*.wav` + `bed.mp3` + `tag.mp3` in one dir and it
  computes the centered-ramp schedule from the locked settings and renders the
  master + plan.json. Edit the chapter/VO lists at the top for episodes with
  different chapter counts. Full per-step script-vs-judgment map:
  `reports/06_s5eb_processing_log.md` — read it before changing the process.
- **VO recorder is offline-capable by design** (everything localhost) — operators
  can record anywhere and submit without connectivity; the drop-box holds it.
  Recorder auto-switches to the RØDE on plug-in (devicechange listener in the template).
- **Whisper gate addition**: diff VO ad-libs against the DESCRIPTION too — an
  operator outro can promise things ("Jeremy's links in the show notes") the
  metadata holds out. Surface every such promise on the review screen.
