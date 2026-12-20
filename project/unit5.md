# Unit 5: project demo and submission

20 Dec 2026, for the 14:30 discussion. Read top to bottom, about 20 minutes. Each step ends with a **Your call** line.

Sources:
- the unit pages 5/1–5/3 (`local/course-units.md`);
- [unit4.md](unit4.md) and the decisions in it;
- the draft post, [post.md](post.md) (draft v1, written today);
- the Apart sprint synthesis, [apart-sprint.md](apart-sprint.md).

Decided on 19 Dec:
- **The post goes out without the monitor rerun.** The rerun follows as an update; GPT-4.1 is listed for shutdown on 14 Jan 2027.
- **The repo stays private for now.** Its history still holds BlueDot's course text (22 Nov–3 Dec).
- **The Schelling idea is the closing section.** It covers the open question, what Apart's sprint found, and the planned experiment.

## Step 0. Where we are

| | State |
|---|---|
| Results | The $0 results, unchanged since 4 Dec. Nothing new ran this week. |
| Monitor rerun (a03c) | Not run; predictions still empty. Now an update after the post. |
| Write-up | **Draft v1 of the post** ([post.md](post.md)), about 2,000 words, revised after an independent critical review (step 8). |
| Repo | Private; everything up to 13 Dec is pushed. |
| Project log | Last entry 13 Dec. |
| New since 13 Dec | Apart's collusion sprint read: ten notes and a synthesis. |

## Step 1. What unit 5 asks

Three pages:
1. **5/1 How the project is judged** (feedback within 2 weeks of the deadline): clarity, relevance to the safety of advanced AI, and quality.
2. **5/2 Submit**: make the project shareable (a public repo, or a doc with comment access) and send it through the form on the 5/2 page. Then pin the repo on GitHub and post on X or LinkedIn at least once. The best projects are featured on BlueDot's projects page.
3. **5/3 Next steps**: programs (Deep Field Fellowship, Incubator Week, AI Security Bootcamp) and grants (Rapid, Career Transition, Media, Seed).

## Step 2. The draft against the three criteria

| Criterion | What good looks like (5/1) | Where the draft stands | To do before posting |
|---|---|---|---|
| **Clarity** | A clear question; a newcomer understands what you did, what you found, why it matters; easy and engaging | One question in the title and TL;DR. The figure comes first. Terms are defined at first use. The post is about 2,000 words and readable in about 8 minutes. | Cut what the review flags. Read it aloud once. |
| **Relevance** | Explicitly about the safety of advanced AI; fills a gap or has a theory of change; negative results count if explained | Labs pair close relatives as monitors today (UK AISI quote). The gap between the minifier and the summary is named. No direct prior test was found in 183 studies, nor, going by their abstracts, in Apart's 392 projects. | Say once, plainly, why a cheap jammer matters despite the trusted monitor: it is for the attacks that get past, and for where the trusted model is weaker. |
| **Quality** | Care in execution; strong judgment about what matters; honest limits; concrete next steps; makes someone want the work continued | Pre-registration, four AI reviews (no human expert yet), misses reported, the limits section, a concrete next experiment with a control. | The crux (the AI monitor after the rule) is missing. Name it as the first limit, as the draft does, and post the update when it runs. |

The weakest point for a judge is the unrun crux. The draft handles it the honest way: it is the first item under "What this does not show". The alternative is to run it first, which you declined on 19 Dec.

> **Your call** (anything to change in how the post handles this?): …

## Step 3. Submitting while the repo is private

The form needs something shareable. With the repo private, three pieces are enough:

| Piece | Link | Done? |
|---|---|---|
| The post, as a Google Doc with comment access | "Draft v1" in your Drive (made 20 Dec from post.md; set it to "anyone with the link can comment"). Replace it with your rewrite before submitting. | — |
| The project log, set to "anyone with the link can comment" (asked for since unit 1) | the log doc | check the share setting |
| The code | "available on request" for now, or a fresh public repo later | — |

One thing to weigh: unit 4/3 ranks "a GitHub repo people can easily run" second, and LessWrong readers will look for the code. A fresh public repo needs no history rewrite: today's files go in as one first commit, and this repo stays private. It takes about 30 minutes, mostly checking what goes in. You chose to stay private on 19 Dec, so this is only a question for before the LessWrong post.

> **Your call** (submit with doc + log only? fresh public repo before the LessWrong post?): …

## Step 4. The post: what is left to do

1. **Rewrite it in your own words.** The draft is Claude's. LessWrong is strict about text written by AI, so check its current policy before posting. Nanda's advice is the same: use the model for feedback, not for the text. Start with the TL;DR and "The setting": most readers stop there.
2. **Apply the review** (step 7 lists the main points once it is in).
3. **Fill the gaps marked `[…]`:** the code link, the thanks (does your mentor want to be named?), and one line on how you used Claude.
4. **Figures:** upload `figures/a01_signal_left.png` to LessWrong. The second figure (`a01_recognised.png`) is optional.
5. **Send it to 2–3 people before posting.** Candidates: Morgan S (likely Morgan Sinclaire, a co-author of the base paper), Julian Schulz, someone from today's group.
6. **Post**, then the X thread and LinkedIn (step 6), tagging @BlueDotImpact.

> **Your call** (target posting date; who reads it first): …

## Step 5. Today's demo, in 3 minutes

**Say** (about 1 minute):

> When copies of one AI model check each other's code, the writer can mark its sabotage with a small wink, and the checker lets it through. The best-known wink is a `while` loop where a `for` loop belongs. I wrote one rewrite rule with no AI in it. On the base paper's own released attacks, it removes that wink from 74% of attacks on one benchmark and 46% on the other, and on the second benchmark none of 182 rewritten programs changed behaviour on its tests. Two catches. On the first benchmark the rewrite leaves a tell of its own: after the rule, 80% of its attacks have a `while` or an index loop, against 5% of honeypots. And a wink can move up a level, into *which solution* is chosen, and no rule can remove that. That is what I want to test next.

**Show:** the figure, then the TL;DR of the draft.

**Ask the group:**
1. Reading only the TL;DR, would you read on?
2. Is it clear why this matters when a trusted model already catches most of these attacks?
3. Does the "what comes next" section feel earned, or like a change of subject?

**Questions you will likely get, and short answers:**

| Question | Answer |
|---|---|
| "Doesn't the monitor just read something else?" | Possibly. That is the unrun test. Two signs that something is left: a simple `while` count still recognises 52 of 198 after the rule, and on BigCodeBench the rule's own index loops mark 80% of attacks against 5% of honeypots. |
| "An attacker who knows the rule just changes the wink." | Yes. The rule is a cheap jammer for a known wink, not a general defence. The general version is "take away free choices", and it runs out at the choice of solution. |
| "Why not have a model rewrite everything?" | It works better against winks, but costs detail and usefulness, and the rewriting model can itself be attacked. The rule needs no AI and changed no behaviour on the programs tested. |
| "What did you learn about research?" | Predict before you look; the crux should go first. Mine waited on an API key, then on my own predictions. |

## Step 6. Sharing: two short drafts

**X thread** (6 posts):
1. Can a simple rule with no AI in it stop two copies of an AI from winking at each other in code? A small test on the released data of a control paper. 🧵
2. Setting: copy A writes code with a hidden backdoor and a wink (a `while` where a `for` belongs). Copy B, the monitor, sees the wink and lets it through.
3. One rewrite rule removes that wink from 74% of attacks on BigCodeBench and 46% on APPS. None of the 182 rewritten APPS programs changed behaviour on its tests. [figure]
4. The catches: on BigCodeBench the rewrite leaves a tell of its own (index loops: 80% of attacks, 5% of honeypots), a trusted model already catches most of these attacks, and the AI-monitor rerun is still to come.
5. The real question is one level up: a wink in *which solution* is chosen, which no rule can strip. Next experiment planned.
6. Post: [link]. Thanks @BlueDotImpact.

**LinkedIn** (one paragraph):
> I finished BlueDot Impact's Technical AI Safety Project Sprint. My project asks whether a simple, rule-based rewrite can stop two copies of an AI model from passing a secret signal to each other in code, a known risk when AI systems are used to check other AI systems. On a published control paper's own data, one rule removed the signal from 74% and 46% of attacks, and none of the rewritten programs I tested changed behaviour. It also showed a trap: a defence that edits only odd code can leave a mark of its own. Write-up: [link]. Thanks to the BlueDot team and my mentor.

## Step 7. Next steps (5/3)

- **Rapid Grant for the follow-up.** The mentor said on 3 Dec that BlueDot can fund continuing the project. The first Schelling experiment costs $5–20 in API calls; a fuller one with several models perhaps $50–100. The rapid-grant form expects initial experiments of $50–100 first, then up to $500 after a strong proof of concept.
- **Pitch:** Julian Schulz, and your Iliad contact, with the post as the opener.
- **Programs:** the Deep Field Fellowship closed on 15 Dec. The others (Incubator Week, AI Security Bootcamp, Career Transition Grants) are open as listed on the 5/3 page.

> **Your call** (apply for a rapid grant for the Schelling experiment? when?): …

## Step 8. Review of the draft (20 Dec)

An agent acting as a skeptical AI control researcher reviewed draft v1 against the repo's data. It was given the draft, not our reasoning. Its main points, and what changed:

| # | Point | Done in the draft |
|---|---|---|
| 1 | **The trace is stronger than "a candidate cue".** On BigCodeBench, after the rule, 80% of attacks but 5% of honeypots and 3% of honest code have a `while` or an index loop (AUROC 0.88). It gains nothing at the strict 2% limit only because 8 of 149 honeypots have one. A colluder vouching for about 5% of honeypots would recognise about 160 of 198. Checked in `data/a01_summary.json`. | Now in the TL;DR and finding 5. On APPS the trace does not stand out (half of honest code has such loops). |
| 2 | **The biggest objection: "a rule that removes `while` removes `while`."** The only reader tested is a count. | The TL;DR now says "removes the planted `while`"; the monitor test is named as untested. |
| 3 | **The safety case needs saying earlier.** With a trusted monitor, the paper's BigCodeBench safety is above 99% under every jammer. | One sentence added in "The setting". |
| 4 | **Several overstatements:** "every attack" was released; predictions came before "the data"; "four independent reviews"; Greenblatt's wording; Fisk's "reset"; Chatterjee's 88%. | All corrected. The reviews are now said to be by AI models. |
| 5 | **The closing section is half earned.** It cited only hackathon work and left out Mathew et al. 2024 and the no-bit arm. | Rewritten around Mathew 2024 plus one Apart result; the no-bit arm is added. |
| 6 | **Cut** the aside on replayed scores. | Moved to one line under "How this was done". |
| 7 | **The title oversells.** "Removes most" fails on APPS (46%), and the removal was measured by a count. | Not changed: the title is your call (below). |
| 8 | **The code link** cannot be checked while the repo is private. | Marked `[…]`; see step 3. |

**Not yet reflected elsewhere:** report.md, WALKTHROUGH.md and summary.md still call the trace "a candidate cue". They should follow the post's wording before the repo goes public.

Title options:
1. "A rule with no AI in it removes most of a published collusion signal in AI-written code" (chosen 13 Dec)
2. "A rule with no AI in it strips a published collusion signal from AI-written code, and leaves a trace of its own"
3. "Jamming the `while` wink: a cheap rule-based rewrite, tested on released collusion attacks"

Claude's advice: **2**. It says what was found, including the catch, and does not claim "most".

> **Your call** (title): …
