# Unit 4: write up and share

13 Dec 2026, for the 14:30 discussion. Read top to bottom, about 25 minutes. Each step ends with a **Your call** line. Fill it in; the first three matter most.

Sources:
- the unit pages 4/1–4/3 (`local/course-units.md`) and the unit 5 criteria the write-up will be judged on;
- the readings, re-read today: Perez, Ship 30, Sivers, Babauta, Graham, and Nanda's "Write up your work". Hobbhahn's page refused the fetch today, so his tips rest on the reading of 22 Nov ([course-readings.md](../docs/course-readings.md#4142-writing)). Nanda's write-up section came back partly as a summary, not word for word;
- the project as it stands: [report.md](report.md), [WALKTHROUGH.md](../WALKTHROUGH.md), [prereg_a03c.md](prereg_a03c.md), and the project log.

## Step 0. Where we are, honestly

| | State |
|---|---|
| The $0 results | Done and reviewed four times: the rule clears the wink from 74% / 46% of attacks, none of 182 rewritten APPS programs behaved differently on the inputs run (BigCodeBench not run), held-out attacks give the same 46%. |
| The paid monitor rerun (a03c) | **Never ran.** It waits for your predictions in [prereg_a03c.md](prereg_a03c.md). About $9. The unit 3 cutoff (Tue 8 Dec) has passed. GPT-4.1 is listed for shutdown on 14 Jan 2027. |
| Commits | Nothing since the morning of 4 Dec. prereg_a03c.md, the a03/a04/a05 scripts, the 4 Dec review and many edited files are not committed, so a03c is **not pre-registered yet** (the commit is the pre-registration). |
| Project log (an end product) | Last entry 27 Nov. Missing: the 3 Dec pilot, the 4 Dec review, held-out attacks, the paper's game. |
| Repo | Private. |
| A draft post | **None.** The walk-through is 25 minutes of reading and was written for someone checking the work, not for a reader deciding whether to care. |

The unit's one exercise is "a link to your final draft", to share in today's discussion. Today you can share an outline, not a draft. Nanda calls the bullet outline the right moment for feedback, so that is fine. A first outline is in [post.md](post.md).

## Step 1. What unit 4 asks, in one table

| Rule | Source | What it means here |
|---|---|---|
| Spend at least a full day writing, and split time between formats in proportion to their reading time (4/1). Give title, abstract, intro and the rest equal time, and the thread as much again (Perez, quoting Malik). | 4/1, Perez | Most readers see only the title, the TL;DR and the figure. Give those as many hours as the body. |
| Say why it matters; lead with what you did. | 4/2, Nanda | The first paragraph names the risk (colluding copies) and the result (74% / 46%). No history first. |
| Headline answers: what is it about, is it for me, why read it. Write at least 10, then pick. | Ship 30 | Ten candidates in step 3. |
| Narrative first: 1–3 claims, the evidence for each, why it matters. Then TL;DR, then bullet outline, then prose. | Nanda | Step 2 asks you to pick the claims. Everything else follows. |
| One post, one thing. Shorter is better. Nuance in footnotes and appendices. Summary on top. Claims with credences and sample sizes. | Hobbhahn | About 1,500 words. Every caveat beyond the two big ones links to the repo. |
| Draft one sentence per line; delete any sentence not worth its own line. "First words punch. Last words linger." | Sivers | post.md is written that way. Reflow before publishing. |
| Simple words, verb early, active voice, define terms at first use, cut hedges and "note that". | Perez, Graham | Define *untrusted monitoring*, *collusion*, *honeypot*, *wink* once, plainly. |
| An eye-catching figure first; axis text as big as body text. | Perez | The "signal left" figure, redrawn larger if needed. |
| Write for one person. Start with a small audience. | Babauta | Step 4 names the person. |
| Tell someone what you plan to write, then write down what you said. Bad version 1 fast, then rewrite and cut. Read it aloud. | Graham | Today's discussion is the "tell someone". Note the sentences that land. |
| Don't oversell; state limits. Use an LLM for feedback with an anti-sycophancy prompt, not to write the text. | Nanda | Rewrite post.md in your own words. Claude reviews it after. |
| Publish in this order: blog post, a GitHub repo people can run, X thread, LessWrong, LinkedIn. Tag @BlueDotImpact. | 4/3 | Step 5. |

Judged next week (unit 5) on three things:
1. **Clarity:** a newcomer understands what you did, what you found and why it matters.
2. **Relevance to the safety of advanced AI:** a gap filled or a theory of change.
3. **Quality:** sensible choices, honest limits, concrete next steps.

Step 6 checks the project against them.

## Step 2. The crucial decision: run the monitor rerun first, or not?

Everything else depends on this one. Unit 3 called a03c "the only test whose result changes the headline".

| Option | For | Against |
|---|---|---|
| **A. Run it this week, then publish** | About $9. It is the crux of the whole project. The post can then say what the AI monitor reads after the rule, not only what a loop count reads. | Needs your predictions first (about 20 minutes). Risk of slipping again. |
| **B. Publish without it, as planned on 3 Dec** | Ready sooner. The $0 results stand on their own. The rerun can follow as an update before 14 Jan. | The post's main open question stays open. A reader who knows control will ask about it first. |

**Claude's advice: A, with a hard stop.**
- Today, after the discussion: fill in prereg_a03c.md (the prediction tables, the cut points 7 and 15, H1/H2, and one line on how much the pilot moved you), then Claude commits it with the a03 scripts (about 30 minutes).
- Monday 14 Dec: Claude runs the pilot check and the full run while you write.
- If it has not run by Wednesday 16 Dec, publish as B.
- Write the post now so that the a03c result fills one paragraph and one bar in the figure. Whatever it shows, the rest of the post does not change.

> **Your call** (A / B, and the stop date): **A, with the hard stop on Wed 16 Dec** (13 Dec).

## Step 3. The claims and the headline

### 3a. Pick the claims (Nanda: one to three)

| # | Candidate claim | Evidence | Claude's advice |
|---|---|---|---|
| 1 | One rewrite rule with no AI in it removes the published collusion wink from 74% of attacks on BigCodeBench and 46% on APPS, and changed the behaviour of none of 182 rewritten APPS programs. | Results 1, 8 and the a02 run | **Lead claim.** |
| 2 | A defence that edits only odd code may mark what it edits. 106 of the 146 cleared attacks gained an index loop; no honeypot did. | Result 5 | **Second claim, worded as a candidate cue**, unless a03c shows the monitor reads it. Then it becomes the headline. |
| 3 | The order of defences matters: after the paper's minifier the rule clears 125 instead of 146. | Result 7 | One sentence in the body, not a claim. |
| 4 | Released monitor scores may not replay: today's GPT-4.1 moved borderline scores by up to 21 points. | Pilot, 20 samples | A footnote. 20 samples is too few for a claim. |
| — | The "so what": the wink can move into *which solution* is chosen, which this rule does not touch. | Argument, plus Mathew et al. 2024 | **The closing section**, as the next question, not as a result. |

Two limits belong in the TL;DR itself, not further down (Hobbhahn: no false balance, but no hidden limits either):
- In this data a weaker trusted model already catches most of these attacks (197 of 198 and 239 of 289, at a cutoff that flags 2% of honest code). The rule matters only for attacks that get past it.
- The `while` wink is not the paper's strongest attack. Fine-tuned self-recognition has no wink to remove.

> **Your call** (claims 1–2 as advised, or change): **claims 1–2 as advised** (13 Dec). Added: the conceptual element matters for the work. Explore what happens when the writer and the monitor are both told to find a Schelling point and understand each other, so a wink can move into the reasoning, the choice of solution. Later on 13 Dec: research it in depth, in the sprint; the design still needs fleshing out.

### 3b. Ten headlines (Ship 30: write ten, then pick)

1. A rule with no AI in it removes most of a published collusion signal in AI-written code
2. One loop rewrite removes three quarters of a collusion signal between AI copies
3. Can a simple rule stop two AI copies from winking at each other in code?
4. Jamming collusion signals without AI: one rewrite rule, tested on released untrusted-monitoring logs
5. The cheapest signal jammer: a loop rewrite against colluding AI monitors
6. Cheap code rewrites remove most of a collusion signal, but may leave a trace
7. What a no-AI defence removes from colluding AI code, and what it leaves behind
8. Between the minifier and the summary: a rule-based defence for untrusted monitoring
9. Take away free choices: a first test of rule-based signal jamming in AI control
10. Two AI copies, one secret wink, one loop rule: what survives

Claude's pick: **1** for LessWrong (it says what, and the reader knows it is about collusion). **3** for the X thread, as a question. If a03c shows the monitor reads the trace, switch to **6**.

Check your pick against the three questions:
- What is it about? A defence against colluding AI checkers.
- Is it for me? Yes, if you work on AI control.
- Why read it? A cheap defence works on real released data, with an honest catch.

> **Your call** (title for the post; one for the thread): **headline 1 for the post** (13 Dec). Thread title open.

## Step 4. Who is the one reader?

Babauta: write for one person. The mentor's advice to aim for LessWrong suggests that person knows AI control.

Claude's suggestion: **Morgan Sinclaire**, likely a co-author of the base paper. In ["Untrusted monitoring: extra bits"](../docs/notes/morgan-s2026-untrusted-monitoring-extra-bits.md) (LessWrong, March 2026), Morgan S proposes a tool of this kind: a tool with no AI in it that "pseudorandomly scrambl[es] any parts of the syntax that are guaranteed to preserve functionality". The loop rule is a first, narrow instance of it, and the post gives a first measurement. The byline is only "Morgan S", so the identification is likely but not confirmed.

What that reader already knows: untrusted monitoring, honeypots, the paper. So the body can be short on background. Keep the definitions for the newcomer (unit 5's clarity criterion), but keep each to one line.

Send the draft directly to that reader and to Julian Schulz before or right after posting (Hobbhahn: send it to people who will care).

> **Your call** (the one reader): open on 13 Dec. Default until changed: *a researcher who knows AI control but has not read this paper*. It only decides what to explain and what to skip.

## Step 5. Where to publish, and in what order

The course's order is: blog post, runnable repo, X thread, LessWrong, LinkedIn. The mentor said LessWrong. Most AI control readers are on LessWrong and the Alignment Forum.

Claude's suggestion: write it once, for LessWrong.
1. **Repo public** on the same day, after a clean-up:
   - `local/course-units.md` is gitignored but must not be pushed (BlueDot's copyright);
   - check for PDFs and saved pages from the literature;
   - the mentor's booking link must not appear;
   - the reproduce commands must work on a fresh clone.
2. **LessWrong post**, linking the repo. A Substack copy is optional; skip it unless you want a personal blog.
3. **X thread** of 5–7 posts: the question, the figure, the number, the catch, the next question, the link. Perez: the thread deserves as much effort as the post.
4. **LinkedIn**, short, tagging BlueDot.

> **Your call** (venues and order): …

## Step 6. Against the unit 5 criteria

| Criterion | Strong already | Gap to close this week |
|---|---|---|
| Clarity | The walk-through, the visual abstract, plain terms | There is no short post yet: 25 minutes of reading is too long for the first contact. |
| Relevance to safety | Labs pair close relatives as monitor and writer today (Anthropic, UK AISI quotes). No direct prior test of this was found in 183 studies. The likely co-author Morgan S proposed such a tool. | Say plainly why it matters despite the trusted-monitor limit: it is a defence for the attacks that get past, and for the case where the trusted model is weaker. |
| Quality | Pre-registration, four reviews, every miss reported, a concrete next experiment | The crux is unrun. The log stops on 27 Nov. The work of 4 Dec after the last commit is uncommitted. |

## Step 7. Today's discussion

**Two sentences to say** (Graham: tell someone, then write down what you said):

> When AI copies check each other's code, a writer can mark its sabotage with a tiny wink that only its copy notices. I wrote one rewrite rule with no AI in it that removes the best-known published wink from 74% of attacks on one benchmark; on the other, none of 182 rewritten programs behaved differently on their tests. Next I test whether the AI checker can still read anything after it.

**What to share:** the Google Doc copy of [post.md](post.md) ("Outline v0" in your Drive). Set it to "anyone with the link can comment" first.

**Three questions to ask the group:**
1. After the first paragraph, can you say what the rule does and why it matters? Which word lost you?
2. Is the safety case convincing, given that a trusted model already catches most of these attacks?
3. Which of the two titles would you click, and why?

**Write down straight after:** the sentences that landed, and every question that came back. They become the TL;DR and the first paragraph.

## Step 8. This week, until the demo on 20 Dec

| Day | You | Claude |
|---|---|---|
| Sun 13 | Discussion. Then fill in prereg_a03c.md predictions. | Commit everything; bring the log up to date (four entries, very short). |
| Mon 14 (full research day) | Morning: design the Schelling-point experiment with Claude. Afternoon: start rewriting post.md in your own words. | Run a03c (pilot check, then full run, about $9). Read the paper's released Schelling-point ("acausal") logs at $0 as input to the design. |
| Tue 15 | Write the body. Read it aloud. | Add the result to the figure; anti-sycophancy review of the draft. |
| Wed 16 | Hard stop for a03c. Send the draft to 2–3 people. | Repo clean-up; check that the reproduce steps run on a fresh clone. |
| Thu–Fri | Revise from feedback. Write the X thread. | — |
| Sat 19 | Publish: repo public, LessWrong, X, LinkedIn. | — |
| Sun 20 | Demo; submit. | — |

> **Your call** (the plan, or what to change): …
