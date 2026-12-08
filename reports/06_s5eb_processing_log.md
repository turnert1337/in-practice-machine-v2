# 5EB processing log — the repeatable run (2026-12-08)

> Operator directive: record all of this so the repo learns the process, it's
> repeatable, and we can make **nuanced decisions about what to harden into
> deterministic scripts**. Each step below is marked **[SCRIPT]** (deterministic,
> code exists) or **[JUDGMENT]** (model decision required) with a hardening note.

## The run, in order (wall clock: cut → staged master in under 3 hours, VOs recorded in a car)

| # | Step | Kind | What happened on 5EB | Harden? |
|---|---|---|---|---|
| 1 | Find the cut | [JUDGMENT] | Edit id lived in the v1 repo's cut plan (`6b032e2bca1a5b351b79ddaa`, 24:27) | Episode ledger now carries edit ids forward — becomes [SCRIPT] lookup |
| 2 | Fire the MP3 export | [SCRIPT] | `exports_create_export` quality=MP3; rendered in <2 min | Already deterministic |
| 3 | Verify chapter boundaries | [JUDGMENT] | Cut-plan window sums matched duration exactly (chapter-level cut) → transcript reads at predicted seams confirmed 725.0s / 1027.0s | Keep judgment: boundaries NEED transcript eyes; the check itself could script (read ±15s around each predicted seam, assert subject change) |
| 4 | Scripts vs the actual cut | [JUDGMENT] | v1 scripts B-1..B-4 held up against the real cut (they were written for this cut plan) — verified before showing the operator | Whisper gate (step 7) is the enforcement; never skip |
| 5 | Export download | [JUDGMENT, ugly] | API gives s3Key only; preview page → native download → copy the Chrome temp file | Riverside gives no URL; the real fix is upstream. Keep the recipe in the spec |
| 6 | Slice + loudnorm chapters | [SCRIPT] | 3 parallel ffmpeg jobs, −16 LUFS | Deterministic; fold into assemble script's pre-step |
| 7 | VO capture | operator | One-button recorder, **fully offline** (page+mic+submit all localhost) — Turner recorded in his car on hotspot-less wifi, submitted offline, drop-box held it | Recorder template now auto-switches to the RØDE on plug-in (devicechange listener) |
| 8 | Whisper gate | [SCRIPT+JUDGMENT] | base model transcribed all 4; PASS. Judgment part: reading the ad-libs against the cut (all matched); caught that the outro **promises Jeremy's show-notes links** which are still unconfirmed → surfaced to operator | Transcription is script; the content comparison stays judgment |
| 9 | Assembly | [SCRIPT] | `machinery/assembly/assemble_episode.py` — locked settings in, VO+chapter wavs in, master out (26:52) with centered ramps, bed duck, drum tag, final loudnorm. One KeyError fixed on first run; now clean | **This is the big one hardened this run** — next episode is `python3 assemble_episode.py` |
| 10 | Seam QA | [SCRIPT+JUDGMENT] | whisper on 5 seam windows; order + collision check | Window extraction scripts; the listen-read stays judgment |
| 11 | Tag + cover | [SCRIPT] | ffmetadata CHAP + 3000px cover, `-c copy` remux | Deterministic; re-tag on title change is 2s |
| 12 | Review round | operator | One screen: assembled-master player with ⚑ flag-at-playhead, title gauntlet top-3, desc with real injected times, chapter titles, 6 PM schedule intent | Template: `machinery/assembly/templates/review_round.html` |
| 13 | Title gauntlet | [SCRIPT-ish] | 3 generators → 16 pool → 5 personas → Borda. "How to Trust AI Agents: Measure, Don't Coach" 30/40, all five ballots | Procedure is fixed (spec step 7); generation stays model work by nature |
| 14 | Stage + schedule | operator+agent | Pending round-3 lock: machine stages draft (Ep 4 · S1 · Full), Turner drags MP3 + sets 6:00 PM CT schedule (his mechanics test) | Substack session keychain export kills the drag + sign-in (streamlining queue) |

## Decisions this run that future agents inherit
- **The master, not the raw cut, is what the operator reviews** when assembly already ran — flags land on what will actually ship.
- **Jeremy-links pattern**: operator ad-libs can create promises the metadata hasn't locked (outro promised Jeremy's links). The whisper gate must diff VO content against the description, not just the scripts.
- **Watchers die at the 2h cap** — re-arm with an on-disk-first check; the drop-box flag file makes gaps lossless. One combined watcher per screen set, not one per file.
- **Pages copies can't one-click** (https→localhost PNA): operator action screens serve from localhost; Pages is share/archive.

## Numbers
Master 26:52 (1612.07s) · chapters 0:00 / 0:55 / 13:23 / 18:48 / 26:09 · VOs 51.2/21.9/21.2/39.4s (all −16 LUFS) · file 38.8 MB 192k · staged at `exports_local/s5eb_final.mp3`.
