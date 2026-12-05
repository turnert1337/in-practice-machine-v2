# Session 6, back half: conversation breakdown

Source: `transcripts/session6_back_raw.txt`, lines 1–1300 (read in full). Speakers: Turner Tomlinson (host), Jeremy Hodge. All timestamps are as printed in the transcript (MM:SS.mmm style, copied from the speaker headers). The back half is its own recording, so its clock restarts at 0:00.

Scope note: the conversational content runs 0:00 to roughly 63:42. From 63:42 to the end of my range (66:09, line 1300) the talk turns to post-processing and handing instructions to an agent. That is production meta, not episode material, and I did not analyze it beyond the trigger-word boundary in section 7.

Transcription caveats that affect quotes: the automatic transcript mangles several proper nouns. "plod / plot / Plot device" is Plaud (the credit-card-sized recorder); "Luna / sauna" (37:16.092, 37:41.539) is probably Sonnet; "Astra" (36:46.539) and "Astro" (50:34.286) are unclear model names; "clawed / cloud" is Claude; "agenc" (10:28.244) is agentic; "plenary twenty-sixth" (20:0.272) is unclear and may be a date; "past 150 characters" (27:35.277) means 150K tokens. Quotes below are copied exactly, errors included.

---

## 1. Segment outline

| # | Start–end | Topic | One-line summary | Leads |
|---|-----------|-------|------------------|-------|
| 1 | 0:00–2:38 | Power outage recovery | Turner checks that the desktop Riverside app saved his side, talks about the transformer, then leaves the call to check upstairs while Jeremy waits. | Turner |
| 2 | 2:38–3:43 | Back from outage; Chrome vs desktop app | Turner returns, is pleased he used the desktop app, explains how he lost his half of session two by recording in Chrome and walking away. | Turner |
| 3 | 3:43–5:08 | Recording redundancy | Jeremy's story of a Fathom Video recording that never arrived on a big call, saved by a second note taker (Whisperflow). | Jeremy |
| 4 | 5:08–10:28 | Plaud note recorder | Turner on using the Plaud with meeting recorders, handing transcripts to his agent, the vendor update he dislikes, long "info dump" dictation sessions, and the hardware itself. | Turner |
| 5 | 10:28–12:02 | Transcripts as the medium for agents | Jeremy: meeting transcripts are the fastest way to work with agents. Includes the "Kit Kat" meta aside (see section 7). | Jeremy |
| 6 | 12:02–17:02 | Hermes always-on agent and "call me" daily note | Turner on why he is ready for an always-on Hermes agent, the Spotify-clone lesson, push over pull, and replacing the written daily note with a 5 to 7 minute phone call. | Turner |
| 7 | 17:02–19:00 | Jeremy's sales-CRM voice agent idea | An AI manager phones salespeople, connects the call, then calls back to ask how it went, so nobody touches the CRM. | Jeremy |
| 8 | 19:00–22:29 | Phone infrastructure and the Hermes test | Turner on how hard giving an agent a phone line is, commits to a short Hermes proof of concept ("take the ring to Mordor"), Ferrari/rally-car analogy, "human speed". | Turner |
| 9 | 22:29–24:43 | Pace, then Grand Theft Auto tangent | Consistency over chasing news, Turner's GTA hours, AI-driven efforts to port the game to PC, a rumor about burning work tokens. | Turner |
| 10 | 24:43–25:54 | Token-maxing | The "token maxing" fad, Turner's stress filling usage windows, and why he now tracks average message context. | Turner / Jeremy |
| 11 | 25:54–30:14 | Context size and the bathtub curve | The 400K auto-compact suggestion, Turner's 150K rule of thumb, bathtub-curve explanation, Jeremy's old 60K optimum, the early "frame health" meter. | Both |
| 12 | 30:14–39:51 | Compaction vs handoff | Jeremy's hook-and-handoff lifecycle vs auto-compaction as a black box; Turner's idea of pre-idling a compaction; supervisor agent nudging restarts. | Both |
| 13 | 39:51–42:35 | RAM cost, agent mail, push vs pull | RAM cost of interactive terminals, agents emailing each other, where Turner's always-on agent should reach him; "the Rubicon before 2027". | Both |
| 14 | 42:35–46:30 | Agent org structure and local voice | Jeremy's chief of staff and personal-manager firewall; Kokoro and Parakeet local voice; the narrator-voice liability; every agent able to "pick up the phone". | Jeremy |
| 15 | 46:30–50:03 | Does a phone call feel like a call? | Latency problem and Turner's A/B-track "conveyor belt" call orchestration. | Turner |
| 16 | 50:03–52:36 | Glue responses and hold or call-back | How ChatGPT voice masks latency; hold music; letting the user choose hold vs call-back. | Jeremy / Turner |
| 17 | 52:36–56:19 | Agents as people; call waiting; phone plumbing | Treat agents like people, call waiting for agents, buying numbers, zero-new-apps adoption, voicemail when tokens run lean. | Both |
| 18 | 56:19–59:12 | Interrupt rules and priority | Mail must not interrupt current work, priority keywords, "R mail" dictation trouble, smart infrastructure. | Jeremy |
| 19 | 59:12–61:00 | Close-out; naming agents | "Sentient infrastructure" post title; Jeremy names agents by role (Atlas retired); recording-length warning and decision to extend. | Both |
| 20 | 61:00–63:42 | Naming Turner's agent; "R mail" gag | Turner's chosen agent name and its acronym; the email/R mail dictation joke; the imagined agent phone call about it. | Turner |
| 21 | 63:42–66:09 (end of range) | Hand-off to post-processing | Riverside screen share trouble, sending the link, start of plan for the production agent. Not episode content. | Turner |

---

## 2. Episode-grade material

Option A is the recommended ~20-minute cut. Option B is an alternative voice-themed episode.

### Option A: "Always-on agent, context discipline, naming it" (about 20 min)

| Block | Timestamps | Theme |
|-------|-----------|-------|
| A1 | 12:2.789 to 19:00 (approx. 7 min) | Always-on Hermes agent, phone-call daily note, CRM voice-agent idea |
| A2 | 21:38.397 to 22:29 (approx. 1 min) | Ferrari / rally car, human speed (short bridge) |
| A3 | 25:54 to 38:27 (approx. 12 min) | Context management: autocompact vs handoff, pre-idled compaction |
| A4 | 59:28.044 to 63:42 (approx. 4 min) | Naming the agent, closing gag |

(That is 24 min raw; trims below bring it to about 20.)

Why it is strong: A1 is Turner's most personal and reflective stretch (the Spotify-clone lesson, "push versus pull", replacing written notes with a phone call) and then Jeremy supplies a concrete, practical use case the listener can picture. A3 is the most useful practitioner content in the half: two people with different approaches (Jeremy's hook-and-handoff, Turner's pre-idled compaction) disagree productively and arrive at ideas neither started with. A4 gives the episode a warm, funny ending.

Suggested trims:
- 12:56.986 to 14:25.414: the Spotify-clone digression can be shortened to its punchline, but it carries the "need to control everything" arc. Cut only if running long.
- 20:5.473 to 21:19.186: Paperclip vs Hermes terminal comparison, low value for a general audience.
- 21:19.186 to 21:38.397: Jeremy's named-acquaintance anecdote (also a redaction flag).
- 26:36.931 to 28:1.525: bathtub-curve explanation; keep 26:36.931 to 27:6.157 and cut the grandfather health example (27:6.157 to 27:41.836, redaction flag).
- 28:13.622 to 30:14.880: Jeremy's history of the 60K optimum is useful but long; trim to 29:10.284 to 29:24.744 if needed.
- 32:26.526 to 33:30.647: Turner's "trying to be a good CEO" ramble before the idea.
- 60:37.866 to 61:0.845: recording-length warning from the note taker is meta; cut or shorten.

### Option B: "Can an agent call you?" (about 14 min)

| Block | Timestamps | Theme |
|-------|-----------|-------|
| B1 | 42:35.742 to 59:12.428 | Voice and phone agents, from the local voice stack through call waiting and interrupt rules |
| B2 | 61:7.918 to 63:42 | Naming the agent and the "R mail" joke |

Why it is strong: it is one continuous theme, full of vivid images (agent seventy-two phoning about ice cream, call waiting for agents, hold music, "is it alive?"). Trims: 53:49.518 to 55:59.748 (RingCentral and Grasshopper phone plumbing is the weakest stretch), and 43:41.645 to 44:25.590 (narrator voice aside; also an unverified claim about Riverside, see section 6).

### Also keepable as a short cold open (about 2 min)

- 3:4.803 to 5:8.492: the lost Chrome recording and the Fathom Video story form a tidy "redundancy" mini-story that suits the session. Needs a one-line narrator intro because it refers to "my half of session two". Trim Turner's profanity at 3:21.113 if the episode is kept clean.

---

## 3. Notable quotes

1. **Turner Tomlinson (13:26.295)**: "because I'm this like AI like deep state guy, I feel like shouldn't I just be making my own special fancy AI thing?"
2. **Turner Tomlinson (15:54.437)**: "write stuff that I already know down. It just feels like it's a waste to me at this point."
3. **Turner Tomlinson (16:16.347)**: "It was a five to seven minute phone call. There was no me touching a file or a mouse or a or a keyboard."
4. **Jeremy Hodge (18:54.562)**: "that really eliminates this issue of this drudgery of daily data entry when you can just have a conversation about it."
5. **Turner Tomlinson (21:10.211)**: "I will take the ring to Mordor."
6. **Turner Tomlinson (21:38.397)**: "I know how to build a rally car, which means in theory I know how to build like a Ferrari"
7. **Turner Tomlinson (21:59.599)**: "It's okay to mu move at a human speed and remind yourself that."
8. **Turner Tomlinson (24:50.234)**: "Now I'm much more into like it's better to sip."
9. **Turner Tomlinson (26:36.931)**: "the bathtub curve is an engineering concept to explain how complex systems fail."
10. **Turner Tomlinson (28:1.525)**: "No one thinks about context windows. The model's handling all that itself."
11. **Jeremy Hodge (35:52.358)**: "autocompaction is kind of a black box."
12. **Jeremy Hodge (38:8.530)**: "Is compaction even necessary though?"
13. **Turner Tomlinson (42:3.278)**: "It needs to be able to push versus me having to pull."
14. **Jeremy Hodge (46:13.900)**: "I'm standard agent seventy-two. just just reaching out, let you know that, you know, the ice cream's ready."
15. **Turner Tomlinson (52:17.261)**: "You wanna hang out on the phone and just wait or do you want me to call you back?"
16. **Turner Tomlinson (61:36.133)**: "it's linear algebra run amok."

---

## 4. Snippet candidates

Each is self-contained and 30 seconds to 2 minutes. Flags refer to section 6.

1. **Start–end: 17:59.906 to 19:11 (about 1:10).** Hook: an AI manager phones the salesperson so nobody has to touch the CRM. Verbatim first line (Jeremy Hodge, 17:59.906): "And my thought was, you know, if rather than this person having to go into their CRM each day, the CRM could be your your kind of substrate of of data, like your your basically your book of business, but have have their their manager, their their AI manager, reach out to them and say, hey, this is what's on your docket for today."
2. **Start–end: 15:54.437 to 16:44.132 (about 50 s).** Hook: the daily note becomes a phone call. Verbatim first line (Turner Tomlinson, 15:54.437): "But compared to voice, but like what are the tasks that I seem to put off the most and not want to do?"
3. **Start–end: 21:38.397 to 22:29.218 (about 50 s).** Hook: rally car vs rented Ferrari, and "human speed". Verbatim first line (Turner Tomlinson, 21:38.397): "yeah. Yeah, having that built in because that that's another one of those things."
4. **Start–end: 26:36.931 to 27:6.157 (about 30 s).** Hook: the bathtub curve explains why long context fails. Cut before the health anecdote at 27:6.157. Verbatim first line (Turner Tomlinson, 26:36.931): "Really? Yeah. and luckily there's no math involved."
5. **Start–end: 33:1.951 to 33:58.562 (about 55 s).** Hook: pre-idle the compaction so you never wait. Verbatim first line (Turner Tomlinson, 33:1.951): "And I don't want it to slow me down."
6. **Start–end: 35:52.358 to 36:46.539 (about 55 s).** Hook: why auto-compaction "is kind of a black box" and a handoff skill beats it. Verbatim first line (Jeremy Hodge, 35:52.358): "I think that leaving that up to the agent, which, you know, autocompaction is kind of a black box."
7. **Start–end: 45:33.527 to 46:30.234 (about 1:00).** Hook: every agent can pick up the phone, including "agent seventy-two" with ice cream news. Verbatim first line (Turner Tomlinson, 45:33.527): "Yeah. And just have it as infrastructure."
8. **Start–end: 48:12.279 to 49:56.494 (about 1:45).** Hook: how to make a phone agent feel instant with an A track and a B track. Verbatim first line (Turner Tomlinson, 48:12.279): "Yeah. And no matter what, I think it's fast enough."
9. **Start–end: 51:51.578 to 52:36.620 (about 45 s).** Hook: "hold or call you back?" Verbatim first line (Turner Tomlinson, 51:51.578): "Yeah. yeah, of course."
10. **Start–end: 53:4.438 to 53:49.518 (about 45 s).** Hook: call waiting for your agents. Verbatim first line (Jeremy Hodge, 53:4.438): "We the reason why we we have these support lines, the way they're set up n right now, is that is actually the way that works best for humans and just this raw input of of requirements for through through support calls through a call center."
11. **Start–end: 62:54.004 to 63:42.039 (about 50 s).** Hook: six sub-agents arguing "R mail" vs "email". Verbatim first line (Jeremy Hodge, 62:54.004): "Yeah, exact and once I say that it knows."

Do not use as a clip: 10:54.744 to 11:50.370 (contains the "Kit Kat" meta aside, see section 7).

---

## 5. Quality notes

**The first three minutes (outage recovery).**
- 0:00 to 2:38 is almost entirely recovery talk: Turner checks the desktop app and the web app, speculates about a transformer, and leaves at about 1:05 to go upstairs. The only audio in 1:12.364 to 2:38.341 is Jeremy's "Go check. Yep. Absolutely."; Turner's track is silent, so the two micro-gaps Turner flagged (about 1:23 to 1:28 and about 2:30 to 2:35) fall inside this dead zone and are irrelevant if the section is cut.
- Nothing from 0:00 to 2:38 is keepable for a public episode. It is logistics, includes a home detail (retaining wall, flag 14), and has no theme.
- 2:38.341 to 3:4.803 is mild outage follow-up ("I'm pleased with Riverside. I'm also pleased with my decision to... use the desktop app"). Skip.
- 3:4.803 to 5:8.492 is keepable as a short redundancy story (see section 2). Anything before 3:00 is not keepable; the usable material begins at 3:4.803.

**Crosstalk and simultaneous speech.**
- 6:37.313 / 6:37.398 (Jeremy "Mm." over Turner), 14:25.414 / 14:25.536 (Turner and Jeremy start at the same instant: "Wha what is the outcome?" / "The dopamine"), 27:6.157 / 27:6.280, 44:0.983 / 44:5.206 / 44:8.202 (Eric/narrator-voice crosstalk), 46:3.501 / 46:6.770 ("Who is this? Who is this?") are the clearest overlaps. All are brief and cutable.
- Constant backchannels ("Mm-hmm", "Yeah.") from both speakers throughout; the transcript lists them as separate one-word paragraphs. Expect many micro-overlaps on the waveform in Riverside; they are conversational and mostly harmless but will matter for any hard cut.

**False starts and disfluency.**
- Jeremy frequently repeats words ("I I I", "the the", "a a a"), e.g. 11:21.922 ("this is not a a a time for that") and 5:8.492. Turner has long run-ons with self-corrections (e.g. 12:2.789 to 13:26.295). Light filler removal in Riverside will clean most of it.
- Jeremy misstates the original context limit (28:13.622: "two hundred thousand characters or tokens") and Turner says "150 characters" (27:35.277). Both are speech slips for tokens; leave or caption-correct.
- 20:0.272 "the great Hermes test of plenary twenty-sixth" is unclear (probably a joke date). Verify before using in a title or caption.

**Factual claims worth checking before publishing.**
- 25:54.690 (Jeremy) says Claude "is now suggesting that you do an auto compact at four hundred thousand tokens"; confirm before a caption repeats it.
- 43:58.604 (Jeremy): "Riverside's probably using that the exact same same engine" as the Kokoro voice; stated as a guess.
- 28:13.622 (Jeremy): context limit "at the beginning of the year" and "usage limits ... increase over the ... year": recollection, not verified.

**Audio and dead zones.**
- 1:12.364 to 2:38.341 (about 85 s) is a dead zone (Turner away from the mic).
- 4:11.010 to 4:40.992: Jeremy tells a long story with Turner backchanneling; fine.
- The first-half recording problems mentioned in the talk do not affect this file's later audio; no further audio issues are described in the transcript after 3:00.
- 60:37.866 to 61:0.845: the note taker's recording-length warning is an interruption to cut.
- 63:42 onward is production talk and screen-share trouble ("Riverside hasn't shared my screen yet"); cut from any episode.

---

## 6. Redaction flags

Count: **18 flags** (listed highest priority first). No credentials, passwords, API keys, or payment details appear in lines 1–1300. No big-retailer past-employer reference from Turner appears in this range; the only employer-adjacent mentions are generic "work" references (flag 11). Jeremy names one business (flag 1) and no individual clients or partners by name beyond flag 4.

| # | Timestamp | Category | Quote or line | Note |
|---|-----------|----------|---------------|------|
| 1 | Jeremy Hodge (60:9.740) | Named business | "if I have a DevOps agent for a company, it's DevOps company name. and and that's how I I run that." ... "it's the DevOps agent for for Thrive Consulting." (the second quote is in the paragraph at 60:9.740) | Names a company ("Thrive Consulting"). Confirm it is Jeremy's own and that he is happy to name it publicly, or redact. |
| 2 | Turner Tomlinson (61:36.133) | Private third party (family) | "and my wife's name is [redacted]." | Names Turner's spouse. Redact or confirm with Turner. Also in the clip for the agent-naming bit (snippet 11 avoids it). |
| 3 | Turner Tomlinson (27:6.157) and Jeremy Hodge (27:41.836) | Health | [family-health quotes removed from this public report; passage is redacted in the transcript and cut from the episode] | Family member's end-of-life health detail. Cut or review. |
| 4 | Jeremy Hodge (21:19.186) | Private third party | "one of the guys we know, [name redacted], he he I I'm trying to remember if he was using Hermes or he had his business partner was using Hermes" | First name of a private acquaintance and his partner's tool use. Redact name or cut. |
| 5 | Jeremy Hodge (3:43.392) | Client / financial | "a potential client for a fairly large contract" | Unnamed prospect, but reveals a pending deal and its size class. Low risk; review. |
| 6 | Jeremy Hodge (17:31.848) | Client detail | "I've got a lead right now that has a lot of salespeople. and and they're they're running into an issue where the the CRM's not getting updated accurately." | Unnamed client's operational problem. Consider generalizing. |
| 7 | Jeremy Hodge (11:21.922) | Client / partner references | "with the business partners that I've worked with and the the business clients that I'm working with, the leads" | Unnamed; low risk. |
| 8 | Turner Tomlinson (6:8.622) | Vendor disparagement and profanity | "plot's a little bit on my shit list because they pushed an update that changed all of the things." Also 3:21.113: "I don't have any of that shit anymore." | Opinion about a named vendor (Plaud); keep factual and consider softening. Profanity if the episode is kept clean. |
| 9 | Turner Tomlinson (24:12.804) | Third-party rumor, work account | "He had run out of clawed tokens. ... if he's using it in his work computers, work account, all this cloud tokens in his like work computer to like do this." | Unverified rumor about an unnamed person misusing an employer's account. Turner already flags it as a rumor; review. |
| 10 | Turner Tomlinson (24:50.234) | Employer usage | "what's the strategy to kind of fill all the windows today? You know, on the personal subscriptions, fill all the windows on the work side." | Describes burning employer-paid usage; could read badly for his employer. Review. |
| 11 | Turner Tomlinson (8:7.310), (32:32.843), (38:27.770) | Employer-adjacent references | "I go in one of the soundproof booths" (8:7.310); "then codecs, daily driving that at work, it auto-compacts a lot" (32:32.843); "I think 'cause I've revved up on a few projects within codex" | Generic "work" references, no company named. Low risk; review for employer-identifying context. |
| 12 | Turner Tomlinson (7:40.963) | Employment / personal | "the annual review work" (Turner referencing Jeremy's earlier story) | Refers to Jeremy's annual-review work; low risk but employment-related. |
| 13 | Turner Tomlinson (14:54.733) | Family | "Teaching my mother-in-law the other day and seeing the unlock of like just click the microphone." | Unnamed family member; benign. Low risk. |
| 14 | Turner Tomlinson (0:46.232) | Home / location | "we're getting this massive retaining wall put in" | Home project detail; in section being cut. |
| 15 | Jeremy Hodge (50:6.466) | Personal finance | "talking about buying a new vehicle, buying a Tesla, Model Y" | Planned purchase; benign but personal. |
| 16 | Jeremy Hodge (43:5.144) | Security architecture | "my personal manager ... also has access to my personal information, you know, my my internal thoughts that are not business related" | Describes how his agents separate personal and business data; low risk, review. |
| 17 | Jeremy Hodge (43:58.604) | Unverified claim about a vendor | "Riverside's probably using that the exact same same engine." | Guess about Riverside's narration engine; mark as speculation or cut. |
| 18 | Turner Tomlinson (23:47.865) | Legal exposure | "They're not releasing it on PC yet... So they're simply just cracking it. They're simply just having AI reverse engineer everything about it" | Describes others reverse-engineering a commercial game; keep attributed as hearsay or cut. |

---

## 7. Trigger mentions in your range

Searched lines 1–1282 for "Kit Kat", "KitKat", "tic-tac", "tic tac" (case-insensitive). All hits below are meta-discussion, not directives to an agent.

| Line | Speaker (timestamp) | Text | Directive? |
|------|---------------------|------|------------|
| 179 | Jeremy Hodge (10:54.744) | "We were using Kit Kat, I think, last last call in the back end." | No. Past-tense reference to the phrase. |
| 191 | Jeremy Hodge (11:21.922) | "We're using this word Kit Kat as a as a magic phrase to to kind of get the agents' attention." | No. Explains the phrase. |
| 191 | Jeremy Hodge (11:21.922) | "and Kit Kat, if you're listening, this is not a a a time for that. This is we're we're just moving on." | No. Jeremy explicitly says it is not a trigger moment. |

Related reaction: Turner Tomlinson (11:30.029), line 197: "Mm yeah. Meta, yeah. Just a accidental meta trigger." Confirms the mention was meta and unintended as a trigger.

"Tic-tac" / "tic tac": **zero occurrences before line 1283.** The first occurrences are at line 1283 (Turner Tomlinson, 64:32.773, "so the agent's listening, tic-tac, agent listen now"), line 1289 (Jeremy Hodge, 64:53.432, "Tic tac. That's that's funny."), and line 1292 (Turner Tomlinson, 64:55.727, "Tic-tac, listen."). These sit at or after the start of the agent-directive block and are outside this report's meta-discussion range; they are the other process's responsibility. If the compliance list expected "tic-tac" meta mentions before line 1283, none exist in lines 1–1282.
