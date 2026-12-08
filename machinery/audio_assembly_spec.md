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
