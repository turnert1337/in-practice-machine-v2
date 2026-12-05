# 06 — Substack queue and RSS research

Researched 2026-12-05. Every URL below appeared in a search result or fetch this session. Summaries are based on search snippets plus a few page fetches, so open the link before relying on a detail.

---

## Substack queue — outlines + prior art

### 1. "Complexity Gradients" (dial information resolution up and down on demand)

**Prior art**

- [Back to Patterns: Semantic Zoom (Augmented Coding Patterns)](https://lexler.github.io/augmented-coding-patterns/patterns/semantic-zoom) — Closest match. Argues generative AI makes text elastic, so you expand, collapse and shift abstraction levels by how you ask. Framed as a coding-workflow pattern.
- [The Two Zoom Levels of Agents (Product Hunt)](https://www.producthunt.com/p/tonkotsu/the-two-zoom-levels-of-agents) — Agent actions should be coarse and observations fine-grained. It is about agent UX, not about your own reading resolution.
- [Driver mode: jumping levels of abstraction with agents (Whatnot Engineering)](https://whatnot.com/engineering/driver-mode-jumping-levels-of-abstraction-with-agents) — Knuth's "jumping levels of abstraction" applied to working with agents. Close on the traversal idea.
- [A knowledge base should support fluid resolution-switching (zby)](https://zby.github.io/commonplace/notes/a-knowledge-base-should-support-fluid-resolution-switching) — Good thinking moves between levels (broad, narrow, back out, deep). Nearly Turner's thesis, applied to knowledge bases.
- [Climbing the Ladder of Abstraction (AI Engineer talk)](https://ai.engineer/talks/climbing-the-ladder-of-abstraction) — Bret Victor-style ladder of abstraction applied to AI. The same object is represented at many levels of detail.
- [Progressive context disclosure (Thoughtworks Radar)](https://www.thoughtworks.com/en-au/radar/techniques/progressive-context-disclosure) — The agent-side mirror: load detail into context only when needed. About the agent's context, not the human's attention.

**Outline**

- Open with the 480p/720p/4K metaphor: you never watch everything at 4K, and video taught us to choose resolution by need.
- Name the gap in the prior art. Semantic zoom, ladders of abstraction and progressive disclosure treat resolution as a tool property or an agent-context trick. Turner's claim is that you traverse the gradient deliberately, as a practice.
- Give a concrete example from the Relay Frame: the session log and tasklist, where one line, then a paragraph, then the raw transcript are three resolutions of the same fact.
- The "descent protocol": when to drop resolution (to trust or verify) and when to climb (to decide). Include the failure mode of staying at 480p, which is confident wrongness.
- Resolution must be addressable. Every low-res summary needs a link down to its high-res source (the citation discipline in the frame). Without that, a summary is a dead end.
- Cost model: higher resolution costs tokens and attention, and the gradient lets you spend them where it pays.
- Tie to management: this is how a human supervises many agents without reading everything.
- Close with a practical test: can you name the next resolution down from what you are looking at right now?

**Verdict: partially covered** — the zoom and abstraction-ladder idea is well written elsewhere, but the "deliberate human traversal as a supervisory practice, with addressable links down" angle is thinner.

---

### 2. "Push versus Pull" (crossing the push-first Rubicon)

**Prior art**

- [Pull-based AI agents wait for you to ask, push-based AI agents act before you even think to (DEV Community)](https://dev.to/jainsanil18/pull-based-ai-agents-wait-for-you-to-ask-push-based-ai-agents-act-before-you-even-think-to-50p5) — Nearly the same framing and title. A short, general piece, light on practitioner detail.
- [Introducing ambient agents (LangChain)](https://blog.langchain.com/introducing-ambient-agents) — Agents triggered by events instead of chat. Defines notify, question and review as the human-in-the-loop modes.
- [UX for Agents, Part 2: Ambient (LangChain)](https://blog.langchain.com/ux-for-agents-part-2-ambient) — The interface side: many background agents and how they interrupt you.
- [What we've learned building proactive agents (LangChain)](https://www.langchain.com/blog/what-weve-learned-building-proactive-agents) — Practitioner lessons from shipping proactive agents (schedule-driven runs, briefs).
- [proactive ai (Big Think)](https://bigthink.com/science-tech/proactive-ai/) — The mainstream version: AI as a resource you consult (pull) versus AI that comes to you.
- [Post-prompting era: proactive AI agents (MindStudio)](https://www.mindstudio.ai/blog/post-prompting-era-proactive-ai-agents) — The move from chat boxes to always-on background agents.

I found no result for "push-first Rubicon" as a phrase. That framing looks original to Turner.

**Outline**

- Open with the Rubicon moment: the first morning an agent tells you something you didn't ask about, and you act on it.
- Concede the prior art. Everyone has said "proactive beats reactive". Then take a different angle: the interesting question is what changes in the human, not the agent.
- Pull is cheap to trust, because you asked and you know the context. Push moves the burden to the agent's judgment about what deserves your attention.
- The inversion of control: your job shifts from querying to triaging. Describe the inbox of agent-originated items and its failure mode (spam, alert fatigue, ignored pushes).
- Pre-conditions for crossing: a structured memory the agent can push from, a priority rubric, and a budget (how many pushes per day).
- Field notes from Turner's own frame: cold-start greeting ("next session starts with"), session-log receipts, the Command Center relaying to sessions. Which of these are push, and which merely look like it?
- The reversibility test: you can step back across the Rubicon (mute, tighten the rubric) only if pushes are logged and tunable.
- Close with a checklist for the one push you should add first.

**Verdict: well-trodden** on the general concept; **open ground** on the practitioner "Rubicon" framing and the triage-burden angle.

---

### 3. "Sentient Infrastructure" (infrastructure that notices, self-reports and participates in its own operation)

**Prior art**

- [Self-driving infrastructure (Vercel)](https://vercel.com/blog/self-driving-infrastructure) — An agent watches deployments and production data, then proposes code changes. A closed loop of "code defines infrastructure, production informs code".
- [Why autonomous infrastructure is the future (CNCF)](https://www.cncf.io/blog/2025/10/17/why-autonomous-infrastructure-is-the-future-from-intent-to-self-operating-systems/) — Self-building, self-governing, self-healing and self-optimizing. The enterprise framing.
- [Autonomous infrastructure: managing complexity in agentic workflows (HashiCorp)](https://www.hashicorp.com/de/blog/autonomous-infrastructure-managing-complexity-in-agentic-workflows) — Deterministic policy plus agents that learn from outcomes.
- [Observability in the agentic era (IBM)](https://www.ibm.com/think/insights/observability-in-the-agentic-era) — Observability for and by agents.
- [Observer and monitoring agents (AWS Prescriptive Guidance)](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-patterns/observer-and-monitoring-agents.html) — Agents that watch other agents and systems and trigger actions.
- [AgentWatch: proactive AWS monitoring with ambient agents (AWS ML Blog)](https://aws.amazon.com/blogs/machine-learning/agentwatch-proactive-aws-monitoring-with-ambient-agents/) — A concrete ambient monitor that produces reports every 15 minutes.

All of these are cloud and DevOps oriented. A search for "sentient infrastructure" returned no direct matches.

**Outline** (exploratory: "what could this be")

- Define it narrowly: infrastructure with three verbs. It notices (detects drift in itself), it reports (says so in plain language, unprompted), and it participates (proposes or makes its own repairs and its own upgrades).
- Contrast with the prior art. Self-healing and self-driving talk about cloud ops. Here the infrastructure is the working scaffold of an agent team: logs, tasklists, skills, indexes, the frame itself.
- Concrete notice-and-report examples already half-built: Frame Doctor at cold start, the capacity meter, the session-log factcheck. These are proto-sentience, all of them self-reports.
- Participation: the frame proposes edits to its own skills (via the customization log), flags a skill that never fires, and retires dead rows.
- A sketch of "what it could be": a heartbeat, a self-model file (what I contain, what is stale), and a standing right to interrupt (this ties back to the push post).
- Guardrails: report-only versus act, the human sign-off the other sources insist on, and an append-only history so every self-change is auditable.
- Why "sentient" is the wrong word and the right provocation: it names the felt experience of using it, a system that seems to know its own state.
- Open questions for readers: what should infrastructure never decide on its own?

**Verdict: partially covered** — autonomy and self-healing infrastructure is well covered in DevOps terms. The agent-team scaffold, "self-reporting working memory" angle is open ground.

---

## Getting into RSS + Apple Podcasts (for Turner)

**Caveat up front.** The pages I could fetch for Apple's artwork spec and the Substack feed URL did not state specifics. The artwork numbers below come from search results, so double-check them in the Apple Podcasts Connect upload screen, which validates for you.

### A. Confirm the RSS feed URL

1. On Substack, go to your dashboard, open the **Podcast** tab, then **Settings**. According to Substack's own help text, the RSS feed URL is at the top of that page ([How to move your podcast to Substack](https://faq.substack.com/p/how-to-move-your-podcast-to-substack)).
2. Copy that URL. The publication-wide feed is generally `https://readlossy.substack.com/feed`. Per a community write-up, it includes both text posts and podcast episodes ([Substack for podcasting: what no one tells you](https://dev.to/johalputt/substack-for-podcasting-what-no-one-tells-you-5fpb)). If the Podcast settings page shows a different, podcast-only URL, use that one, because it avoids the mixed-content problem below. I could not confirm from a primary source which of the two is shown, so check what the settings page actually gives you.
3. Test it before submitting. Paste it into the Apple Podcasts app (Library, the "..." menu, then **Follow a Show by URL**) and confirm the episodes show up. You can also run it through [Apple's feed validation guide](https://podcasters.apple.com/support/validate-your-podcast).

### B. Submit to Apple Podcasts

1. Sign in to [Apple Podcasts Connect](https://podcasters.apple.com/support/5570-get-started-with-apple-podcasts) with an Apple Account. Create one if you don't have it. Use the Apple Account you want to own the show long-term.
2. Choose **Add a show with an RSS feed** and paste the feed URL ([Submit a show, Apple](https://podcasters.apple.com/support/897-submit-a-show)).
3. Apple validates the feed. Any warning must be resolved before you can publish. Fix anything it flags in Substack, then re-validate.
4. Review the show details, confirm content rights, add contact info, and set availability (countries, release date). Then publish.
5. Apple runs technical validation and a review. Apple's page gives no timeframe. A community source says shows appear within 24 to 48 hours ([DEV Community](https://dev.to/johalputt/substack-for-podcasting-what-no-one-tells-you-5fpb)), which I treat as a rough guide only.
6. The show won't appear until at least one episode is published.

**Requirements to have ready** (see [Apple content requirements](https://podcasters.apple.com/support/823-podcast-requirements) and [A Podcaster's Guide to RSS](https://help.apple.com/itc/podcasts_connect/en.lproj/itcb54353390.html)):

- **Artwork:** square JPG or PNG, RGB, at least 1400x1400 and at most 3000x3000, with no alpha channel (from search-result summaries of Apple's rules, for example [SoundCloud's help article](https://help.soundcloud.com/hc/en-us/articles/31405611938459-Ensuring-Podcast-Artwork-Meets-Apple-Podcasts-Requirements)). 3000x3000 is the safe choice. See Apple's [artwork overview](https://podcasters.apple.com/support/artwork-requirements) and [show cover template](https://podcasters.apple.com/support/5514-show-cover-template).
- **Category:** at least one valid category, with exact casing, for example "Society & Culture" (not "society & culture"). Apple lists the valid values in its RSS guide.
- **Episodes:** each needs an enclosure (URL, length, type), a GUID that never changes, and an RFC 2822 date. File names and URLs must be ASCII only.
- **Hosting:** the feed and media must be publicly reachable, with HEAD and byte-range requests supported.

### C. Gotchas for Substack feeds

- **Mixed text and audio posts.** The default `/feed` carries text posts alongside episodes. One community source says it still validates, and I found no primary-source statement that text posts get rejected. Prefer the podcast-specific feed if Substack gives you one, and watch the first Apple listing for oddly empty entries.
- **Unusual validation issues.** One commenter says they had to contact Apple through Podcasts Connect a few times with Substack feeds, which they never had to do with other hosts ([Apple community thread](https://discussions-cn-prz.apple.com/thread/251958903) was among the results; read it before relying on that).
- **Spotify is public feeds only.** Substack notes that Spotify distribution works for public feeds only, so keep the show public ([Substack podcast FAQ](https://on.substack.com/p/podcastfaq)). The show is already on Spotify, so nothing to do there.
- **Feed ownership.** Apple's submission page does not describe an owner-email verification step, so I can't tell you what to expect. If a verification email is requested, it goes to the owner email in the feed, and that email must be one you can read. Check the feed's owner tag in the validation output.
- **Don't change the feed URL later.** If you ever move hosts, use a 301 redirect, as Substack's own migration guide describes. Apple's dashboard shows the feed URL currently on file.
- **File size.** Your note about the over-10 MB MP3 dragged in by hand means the episode media must still end up in the feed enclosure. Check the first episode's enclosure after publishing.

### Sources used

- [Apple: Get started with Apple Podcasts](https://podcasters.apple.com/support/5570-get-started-with-apple-podcasts)
- [Apple: Submit a show](https://podcasters.apple.com/support/897-submit-a-show)
- [Apple: Content requirements](https://podcasters.apple.com/support/823-podcast-requirements)
- [Apple: Validate your podcast RSS feed](https://podcasters.apple.com/support/validate-your-podcast)
- [Apple: A Podcaster's Guide to RSS](https://help.apple.com/itc/podcasts_connect/en.lproj/itcb54353390.html)
- [Substack: How to move your podcast to Substack](https://faq.substack.com/p/how-to-move-your-podcast-to-substack)
- [Substack: Podcast FAQ](https://on.substack.com/p/podcastfaq)
- [DEV Community: Substack for podcasting](https://dev.to/johalputt/substack-for-podcasting-what-no-one-tells-you-5fpb)
