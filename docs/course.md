# Course structure

Source: the logged-in course pages at [bluedot.org/courses/technical-ai-safety-project](https://bluedot.org/courses/technical-ai-safety-project), read 22 Nov 2026. Exercises are paraphrased closely; answers go in the BlueDot exercise boxes.

## Schedule (my cohort)

Discussions on Sundays, 14:30–15:30, one per section. Prepare the section before its discussion.

| Date | Section | Prepare |
|---|---|---|
| Sun 22 Nov | 1. Pick your project | units 1/1–1/5: pick a base work, understand it, three directions |
| Sun 29 Nov | 2. Test your ideas | units 2/1–2/3: get it running, assumptions, first cheap test |
| Sun 6 Dec | 3. Update and iterate | unit 3/1: act on results, pivot or write up |
| Sun 13 Dec | 4. Write up and share your work | units 4/1–4/3: bring a link to the final draft |
| Sun 20 Dec | 5. Project demo | units 5/1–5/3: submit |

Feedback on the submission comes within 2 weeks of the deadline.

## How the sprint works (1/2)

- About 30 hours in total. The aim is a first guided "rep" of research judgment, not something groundbreaking. You build on other people's work; novelty is not expected.
- Rhythm of narrowing and widening. Unit 1 narrows to one paper, codebase or idea. Units 2–3 widen to many things to test, then narrow to the ones that matter, with cheap tests. Each test–reflect–update loop is one rep; do as many as you can. Unit 4 writes it up; unit 5 shares it.
- Mentor: book a 30-minute call 1–2 times a week. Send an agenda or a prioritised list of questions beforehand.
- **End products:**
  1. A project log kept up to date throughout: reasoning, what evidence changed your mind, predictions against actual results. Kept as a Google Doc set to "anyone with the link can comment" ([template](https://docs.google.com/document/d/1EG3l0-M9nJ1Mu7jLaCemnU1PL1rCmo8F89gvX-xSf1s/edit?tab=t.0)).
  2. A public write-up: why I chose this, what I tried and found, what I'd recommend pursuing next and why.
  3. A GitHub repository with code that others can run, replicate or extend.
- Exercise: write a promise statement (when and where you will work) and block the time in your calendar.

## 1. Pick your project (discussion 22 Nov)

**1/1 You can make AI systems safer** (10m). Past projects: a deception eval in UK AISI's Inspect, a reproduction of METR's reward-hacking findings, fixes to TransformerLens issues ([more](https://blog.bluedot.org/s/projects)). Readings by Li-Lian Ang (2025).

**1/2 Getting started** (30m). See "How the sprint works" above. Readings: [Jurgens, research meetings](https://medium.com/@jurgens_24580/reflections-on-strategies-for-successful-meetings-with-undergraduate-researchers-ae22306ecd8d), [Chua et al., empirical research slides](https://www.lesswrong.com/posts/i3b9uQfjJjJkwZF4f/tips-on-empirical-research-slides). Optional: [Laine, a model of research skill](https://www.nosetgauge.com/p/a-model-of-research-skill), [Olah, research taste](https://colah.github.io/notes/taste/), [Carlini 2026](https://nicholas.carlini.com/writing/2026/how-to-win-a-best-paper-award.html), [Nanda, research taste](https://www.lesswrong.com/posts/Ldrss6o3tiKT6NdMm/my-research-process-understanding-and-cultivating-research).

**1/3 Project ideas** (25m). Before the first discussion, choose a paper, codebase or project idea to build on. Come ready to say why it matters for AI safety and how you'd extend it.

- Two project types: **research** (replicate a finding and add a simple extension) or **engineering** (code that makes AI safety work easier: tooling, open issues). Engineering needs no ML upskilling.
- Heuristics: follow your curiosity; simple is fine; someone's done it before is good, follow and extend; a paper needs available code and data; a repo needs open issues you can start on immediately.
- Suggested projects:
  - **Contribute to [Inspect Evals](https://github.com/UKGovernmentBEIS/inspect_evals)** ([issues](https://github.com/UKGovernmentBEIS/inspect_evals/issues), [contributor guide](https://github.com/UKGovernmentBEIS/inspect_evals/blob/main/CONTRIBUTING.md)): implement a paper's benchmark in Inspect, port from lm-eval-harness, add provider support; build tools (eval-specific scanners, cost estimators, scanner validation); write tutorials and docs. Suggested by the AI Safety Engineering Task Force.
  - **Grok's "MechaHitler" incident as [emergent misalignment](https://arxiv.org/abs/2502.17424) in the wild?** Scrape the "politically incorrect facts" tweets, fine-tune a model on them, probe for broader misalignment. Extensions: [subliminal learning](https://arxiv.org/pdf/2507.14805), other personas from tweet-length beliefs, why the "MechaHitler" self-conception. Suggested by FAR AI.
  - **Side-effects of RLVR.** Do [OLMo 3 Think](https://huggingface.co/allenai/Olmo-3-32B-Think) RLVR checkpoints show the instrumental-convergence trend of [He et al. 2025](https://arxiv.org/abs/2502.12206v1) on [InstrumentalEval](https://github.com/yf-he/InstrumentalEval)? How do those dynamics compare with [MATH](https://huggingface.co/datasets/allenai/RLVR-MATH) capability? What changes outside the training domain? Suggested by FAR AI.
  - **Beneficial capability evals**: benchmarks for things we want models to do; an eval is most of the way to an RL environment ([how to start](https://blog.bluedot.org/p/give-ai-companies-something-to-aim)). With Adam Jones (Anthropic).
  - **Replicate and extend Anthropic's [alignment-faking](https://www.anthropic.com/research/alignment-faking) demo** ([how to start](https://alignment.anthropic.com/2024/how-to-alignment-faking/), [improved classifiers and open models](https://www.lesswrong.com/posts/Fr4QsQT52RFKHvCAH/alignment-faking-revisited-improved-classifiers-and-open), [why some models fake alignment](https://www.lesswrong.com/posts/ghESoA8mo3fv9Yx3E/why-do-some-language-models-fake-alignment-while-others-don)).
- Readings: [The software engineer's guide to a first AI safety contribution in <1 week](https://blog.bluedot.org/p/swe-ai-safety-project-guide) (more ideas), [Shallow review of technical AI safety 2025](https://shallowreview.ai/overview).
- Optional sources of open questions: [Open Phil TAIS RFP areas](https://www.openphilanthropy.org/tais-rfp-research-areas/), [Redwood project proposals](https://blog.redwoodresearch.org/p/recent-redwood-research-project-proposals), [UK AISI alignment agenda](https://www.alignmentforum.org/posts/tbnw7LbNApvxNLAg8/uk-aisi-s-alignment-team-research-agenda), [Casper et al., open problems in RLHF](https://arxiv.org/pdf/2307.15217.pdf), [Hobbhahn, AGI safety products](https://mariushobbhahn.substack.com/p/the-case-for-agi-safety-products), [a Google Doc list](https://docs.google.com/document/d/10XkZpUabt4fEK8BUtd8Jz26-M8ARQ6c5iJCbefaUtQI/view), [Stephen Casper](https://stephencasper.com/), [SSRN 5705186](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5705186).

**1/4 Scope it down** (1h 30m). Exercises:
1. *Understanding your base* (<200 words): what problem the work solves and why it matters for AI safety; what approach the authors took and why over alternatives; the key assumptions, and what changes if one is wrong.
2. *Generate directions*: the top 3 directions for extending it, one sentence each on why it could be useful. Peers will test whether the explanation holds up.

**1/5 Get funding** (20m). [Rapid grant form](https://airtable.com/appMVNtdBtvtJvu5E/pag9G3oF4DYAyassX/form). Reply within 5 working days. Typical: $50–100 for initial experiments, then up to $500 after a strong proof of concept; apply separately for each stage. Funds compute, paywalled resources, hosting; not your time, equipment or general subscriptions. Apply after the first discussion, once you can say how it relates to AI safety, name initial experiments and estimate their cost. Meanwhile use free Colab. [Other funders](https://www.aisafety.com/funding).

## 2. Test your ideas (discussion 29 Nov)

**2/1 Get it working.** Replicate the finding or get the code running once. No optimising, no hundreds of runs. Log where you got stuck and what could be improved. Stuck >30 minutes: ask the facilitator or community. Tools: Claude Code or Cline; compute from [RunPod](https://www.runpod.io/) or [Hyperbolic](https://www.hyperbolic.ai/); open models via [OpenRouter](https://openrouter.ai/); fine-tuning via [Together](https://docs.together.ai/docs/fine-tuning-quickstart) or [OpenAI](https://platform.openai.com/docs/api-reference/fine-tuning/create); libraries [Inspect](https://inspect.aisi.org.uk/), [ControlArena](https://github.com/UKGovernmentBEIS/control-arena), [safety-tooling](https://github.com/safety-research/safety-tooling), [TransformerLens](https://transformerlensorg.github.io/TransformerLens/). Readings: [Hughes & Perez, empirical research workflows](https://www.lesswrong.com/posts/6P8GYb4AjtPXx6LLB/tips-and-code-for-empirical-research-workflows), [How to build anything extremely quickly](https://learnhowtolearn.org/how-to-build-extremely-quickly/). Exercise: *project summary* in 3–5 sentences (what and why), pasted into the group's discussion doc.

**2/2 Figure out what needs to be true** (30m). Exercise: list at least five assumptions in the log, about the existing work (robust? known issues?), the data (available, good, measures what I think?), the method (tried before? works at my scale? tests what I think?), tools and resources (compute, time, library support, run time), and the impact (who would care if it worked?).

**2/3 Deciding what to test first** (30m). Rate each assumption by how much it matters (kills the direction or just adjusts it?) and how uncertain it is. Cruxes are high-stakes and uncertain: test them first, as cheaply as possible. Do not test something easy instead of something important: would the result change what you do next? Ladder: quick checks (minutes: ask an LLM, read, ask someone), cheap experiments (hours: small run, subset, prototype), serious runs (days: proper controls, full data). **Predict before you test**, then explain the gap ([example](https://turntrout.com/predictions-for-shard-theory-mechanistic-interpretability)). Reading: [Steinhardt, research as a stochastic decision process](https://cs.stanford.edu/~jsteinhardt/ResearchasaStochasticDecisionProcess.html). Exercise: *your first cheap test*: what you test, what you expect and why, what result would make you change course.

## 3. Update and iterate (discussion 6 Dec)

**3/1 Using your results.** Confirms: narrow, escalate, or move to the next assumption. Surprises: widen; was the assumption or the test wrong? Inconclusive: one slightly more expensive test, then move on. Dead end: pivot if there is time for another loop, otherwise write up; a well-explained negative result is a contribution. Reading: [Graham, Writing, briefly](https://paulgraham.com/writing44.html). Exercise: for each test, run more rounds, conclude it is less interesting, or reframe.

## 4. Write up and share your work (discussion 13 Dec)

**4/1 Prioritise writing and sharing.** At least one full day of writing. Split time between the blog post and the X/LinkedIn post in proportion to how much reading time each will get.

**4/2 How to write well.** Say why it matters; lead with what you did; keep it simple; start with a headline (what, for whom, why read); bullet the core points before polishing prose; get feedback constantly; start early. Readings: [Hobbhahn, better blog posts](https://forum.effectivealtruism.org/posts/mMs7eo8AosNBF4v6s/how-to-write-better-blog-posts), [headlines](https://www.ship30for30.com/post/how-to-write-headlines-readers-cant-help-but-click), [one sentence per line](https://sive.rs/1s).

**4/3 How to share your work.** Publish in this order: blog post (Substack), GitHub repo people can easily run, X thread, LessWrong post, LinkedIn post. Tag @BlueDotImpact. Exercise: link to the final draft, shared at the discussion for feedback before publishing.

## 5. Project demo (discussion 20 Dec)

**5/1 Evaluation criteria.**
1. *Clarity and presentation*: a clear question or goal; a newcomer can understand what you did, what you found and why it matters; easy and engaging to read.
2. *Relevance to AI safety*: explicitly connected to the safety of advanced AI, not AI in general; best if it fills a gap in existing work or has a clear theory of change. Negative results count if you say what they tell us.
3. *Project quality*: care in execution (clean implementation, sensible choices, clear reasoning). Novelty not needed. Strong judgment about what matters, honest limitations, concrete next steps.

**5/2 Submit your project.** Make it shareable (public repo, doc with comment access) and submit via the form on the unit page. Pin the repo on GitHub and post on X or LinkedIn. The best projects are featured on [BlueDot's projects page](https://blog.bluedot.org/s/projects).

**5/3 Next steps.** Deep Field Fellowship, Incubator Week, AI Security Bootcamp, and Rapid, Career Transition, Media and Seed grants ([programs](https://bluedot.org/programs), [grants](https://bluedot.org/grants)).
