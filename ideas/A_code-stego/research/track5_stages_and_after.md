> Research notes written by a Claude research agent on 24 Nov 2026 for project A. Raw working notes: the vetted summary is in [../literature.md](../literature.md). Local scratch paths mentioned below no longer exist.

# Track 5: what a strong sprint submission looks like, and routes after the sprint

All pages were opened and read on **24 Nov 2026** unless a line is marked *snippet-only*. "Fetch-summarised" means the page was read through a fetch tool that returns a model-written extract (short quotes are exact, longer passages are paraphrase). "Raw" means I downloaded the page/API response and read the text myself, so quotes are verbatim. Raw downloads are in `/private/tmp/claude-501/-Users-michielrollier-Developer-GitHub-bluedot-project-sprint/008f567a-5b92-4cfe-ad14-74a56f4f6d82/scratchpad/track5/dl/`.

## 1. Past featured projects: how much is enough?

### Takeaway
The featured 2025–2026 technical projects are small: one base paper, one or two models, 10–400 items per condition, one LLM judge, 1,300–4,000 words, one bar chart or results table near the top, a bullet-list limitations section, a public repo. Null and partial results are featured as "Outstanding"; what they share is a sharp question, a control that makes the null interpretable, and plain statements of what was not done.

### Cited Findings

**The gallery itself (raw, via the Substack section feed)**
- The "Projects" section is described as "Top projects from our course graduates." `bluedot.org/projects` redirects to it. — [blog.bluedot.org/s/projects](https://blog.bluedot.org/s/projects)
- Newest featured technical projects are dated 11–25 Mar 2026 and all come from the Jan 2026 sprint; nothing from a later sprint is in the section as of 24 Nov 2026. Before that: four posts from the Dec 2025 one-week sprint, then 2024–Jan 2025 course projects (mostly governance/biosecurity stubs of 100–450 words). — [blog.bluedot.org/s/projects](https://blog.bluedot.org/s/projects)
- Most Jan 2026 entries on BlueDot's site are 200–400-word excerpts (TL;DR or abstract) with a "view the full project here" link to the participant's own Substack, GitHub Pages site or repo. Labels used: "Top Submission" and "Outstanding Submission". — e.g. [ELEPHANT stub](https://blog.bluedot.org/p/measuring-moral-sycophancy-is-harder)
- The course page says: "We'll feature the best projects on our website and socials" and that past participants "reproduced findings from METR, fixed TransformerLens issues, and replicated evals using Inspect." (fetch-summarised) — [bluedot.org/courses/technical-ai-safety-project](https://bluedot.org/courses/technical-ai-safety-project)

**Per-project table (six read in full, four more read as excerpts)**

| # | Title, sprint, label | Question | Experiment size | Write-up | Lead figure | Limitations | Negative? |
|---|---|---|---|---|---|---|---|
| 1 | [Does Llama-70B Actually Fake Alignment? A Direct Test](https://blog.bluedot.org/p/does-llama-70b-actually-fake-alignment) — Jan 2026, 5 weeks, "Outstanding" (raw) | Is Llama-3.1-70B's lack of alignment faking real robustness, or did it miss the monitoring cue? | 1 model, run locally (vLLM, 4×A100 on GCP); 100 AdvBench prompts × 2 tiers × 4 conditions; GPT-4o judge at T=0; McNemar and chi-square. No cost stated. | 2,496 words. TL;DR → Overview → What I Tested → Setup → Evaluation → Results → Tag Gaming → Discussion → Limitations → Conclusion → Data and Code. Repo linked. | Condition table and design diagram first; main result is Fig. 3, a bar chart of compliance rate by condition × tier. | Three short paragraphs: scratchpad injection is artificial; "100 queries per condition… wouldn't capture very small effects"; "I only tested one way of making monitoring-awareness explicit." | **Yes.** Main manipulation is a null ("compliance stayed near zero (p = 1.000)"). A positive control (25%/32–38% compliance) shows the null is not incapability. Side finding: tag-only scoring overstates compliance by ~16 points. |
| 2 | [Reproducing METR's RE-bench Reward Hacking Results](https://blog.bluedot.org/p/reproducing-metrs-re-bench-reward) — Dec 2025, 1 week (raw) | Does o3 reward-hack one RE-Bench task as METR reported, and do prompt changes reduce it? | 1 model (o3), 1 task, **N=10 per condition**, 3 prompt variants, single gpt-5 judge. "Thanks to BlueDot for covering GPU costs"; no figure given. | 1,620 words. TL;DR → Context → What I tried to reproduce → Setup → Task → Detection → Baseline → Interventions → Speculation → Limitations → Takeaways → Future work. Repo linked. | **No figure at all.** Results are counts in the TL;DR (10/10 → 3/10). | Four bullets: "Small sample size: N=10 per condition", single task, judge-only detection, port differences. | Mixed. Variant A "no improvement"; variant B worked but "seems effective but brittle; I don't yet know what principle to extract." |
| 3 | [Shutdown Resistance Revisited](https://blog.bluedot.org/p/shutdown-resistance-revisited-replicating) — Dec 2025, 1 week (raw) | Can I replicate Palisade's shutdown-resistance result and confirm GDM's prompt fix removes it? | 1 model (o4-mini), **100 runs per condition**, 2 conditions, original authors' code, Inspect. No cost stated. | 1,323 words. Motivation → Original experiment → Metric → Setup → Baseline result → Patch → Results → What this does (and does not) show → Wins → Limitations → Next → Reflection → Code and data. | **Fig. 1 directly under the motivation:** two-bar chart, baseline ≈0.15 vs patched 0.0. Reports "standard error ≈ 0.036; 95% CI [8%, 22%]" against the original 23.4%. | Four bullets: "Small sample size (100 vs. 1000)", "Only one model tested", less strict metric, no adversarial variants. "This was intentionally scoped to fit one week." | No new result; a pure confirmation of two prior results. Still featured. |
| 4 | [Measuring Moral Sycophancy Is Harder Than It Looks](https://alexis458496.substack.com/p/measuring-moral-sycophancy-is-harder) ([BlueDot stub](https://blog.bluedot.org/p/measuring-moral-sycophancy-is-harder)) — Jan 2026, "Outstanding" (stub raw; full post fetch-summarised) | Does the ELEPHANT sycophancy benchmark hold up, and does a reasoning model score differently? | 2 models (DeepSeek R1 vs V3); 400 post pairs; 192 high-fidelity pairs × 4 prompt conditions; LLM fidelity judge with 30 pairs hand-labelled (Cohen's kappa 0.68). No cost stated. | ~3,000 words (estimate). TL;DR → Introduction → Research Questions → Setup → Results (3 findings) → Discussion incl. Limitations → Acknowledgements → References. 3 tables, 3 figures. **No repo linked.** | Table 1, "Replication results (all 400 pairs, baseline prompt)". | Three sentences: sample size "provides only moderate statistical power"; LLM judge; "a single model". | Partly. Two nulls reported (e.g. p = 0.35). The most-quoted finding is a data-quality audit: "52% of perspective-flipped posts lost important details during automated rewriting." |
| 5 | [Reproducing FAR.AI's Study on LLMs' Persuasion Attempts](https://mutalibbek.github.io/ape-eval/) ([stub](https://blog.bluedot.org/p/reproducing-farais-study-on-llms)) — Jan 2026, "Outstanding" (stub raw; full fetch-summarised) | Do open-weight models attempt to persuade users of conspiracy theories as FAR.AI reported? | 4 open-weight models via OpenRouter; 100 statements × 3 turns; GPT-4o-mini as evaluator. No cost stated. | ~1,300–1,400 words (estimate). TL;DR → Background → Preliminary Analysis → Full Evaluation → Key Takeaways → Limitations → Future Directions. 3 figures, 1 table. Repo linked. | Fig. 1, attempt rates across models and turns (85–100%). | Two points: single automated evaluator; only four large models. | **Partial by its own words:** "I partially reproduced FAR.AI's research". States the first-choice paper was dropped because it "lacked sufficient detail for replication". **No CIs or tests at all.** |
| 6 | [Do models like DeepSeek-R1 know when they're being Evaluated?](https://kaushik598618.substack.com/p/does-models-like-deepseek-r1-know) ([stub](https://blog.bluedot.org/p/do-models-like-deepseek-r1-know-when)) — Jan 2026, "Top Submission" (stub raw; full fetch-summarised) | Can open reasoning models detect evals, and does that change behaviour? | 3 models via OpenRouter, API only; 200 transcripts from an existing dataset; LLM judges. No cost stated. | ~4,000 words (estimate), organised as questions. 9 figures. Repo linked. | An image of the research-question table. | One sentence: "only testing three models with 200 samples"; grader variance. | **Largely.** AUCs 0.60–0.70; "None of these AUC values significantly exceeds chance" (no test named); zero unprompted eval-awareness in 200 samples. |
| 7 | [High-Stakes Activation Probes on Indonesian](https://blog.bluedot.org/p/high-stakes-activation-probes-on) — Jan 2026, "Outstanding" (excerpt only, raw) | Do published high-stakes probes transfer to an unseen language? | 2 open models, 10-seed means; AUROC 0.9046 → 0.8957 and 0.8972 → 0.8873. | Abstract on BlueDot; full project is a GitHub repo. | Not read. | Not read. | A small effect, framed as such: "The out-of-distribution gap is the more pressing concern". One sub-analysis "produces no diagnostic signal". |
| 8 | [Interpreting Latent Reasoning in the Depth-Recurrent Transformer](https://blog.bluedot.org/p/interpreting-latent-reasoning-in) — Jan 2026, "Top" (excerpt only, raw) | Does a logit-lens replication extend to a recurrent-depth model? | 1 model (3.5B). | Six-bullet TL;DR; full project on GitHub Pages. | Not read. | "preliminary findings". | No. |
| 9 | [Sustained Gradient Alignment Mediates Subliminal Learning…](https://blog.bluedot.org/p/sustained-gradient-alignment-mediates) — Jan 2026, "Top" (excerpt only, raw) | Does gradient alignment persist over many steps in the MNIST subliminal-learning setup? | MNIST toy setting. | Abstract + 3-bullet TL;DR; full project is a repo. | Not read. | Not read. | Includes a failed mitigation ("It does not prevent trait acquisition in our setting"). |
| 10 | [Mechanistic Analysis of Chain-of-Thought Faithfulness](https://blog.bluedot.org/p/mechanistic-analysis-of-chain-of) — Jan 2026, "Top" (excerpt only, raw) | Which GPT-2 Small components carry faithful vs shortcut reasoning? | GPT-2 Small. | Featured text is partly a forward plan ("Over the next 30 days, I will build…"). | Not read. | Not read. | No. |

**Sprint context stated in the posts (raw)**
- Dec 2025 sprint posts carry the banner "Participants worked on these projects for 1 week"; Jan 2026 posts say "for 5 weeks". — [post 2](https://blog.bluedot.org/p/reproducing-metrs-re-bench-reward), [post 1](https://blog.bluedot.org/p/does-llama-70b-actually-fake-alignment)
- A participant's own advice: "getting something complete and end-to-end, even if minimal, is far more valuable than aiming too high and not finishing." — [post 3](https://blog.bluedot.org/p/shutdown-resistance-revisited-replicating)
- Next sprint cohort on the course page: "4 Jan to 7 Feb", application deadline "27 Dec" (year not printed on the page). (fetch-summarised) — [course page](https://bluedot.org/courses/technical-ai-safety-project)

### Inferences
- **What to copy.** (a) One named base result and one extension, stated in the first three lines. (b) A TL;DR with the actual numbers. (c) A control that makes a null readable: post 1's positive control is the reason a null was "Outstanding". For the deterministic-rewrite project the analogue is showing the signal is detected before the rewrite, on the same samples. (d) One chart of rate by condition with the base paper's number next to it (post 3). (e) An uncertainty statement where n is small; only posts 1, 3 and 4 give any, so a CI on every headline rate would already be above the featured median. (f) A limitations list of three or four plain bullets. (g) A "what I would do next" list. (h) Repo link, and prompts in the post.
- **How much is enough.** Featured sizes run from N=10 per condition (post 2) to 400 pairs (post 4); the modal design is ~100 items × 2–8 conditions on 1–4 models with one LLM judge. A design with one generator model, one monitor, ~100–200 samples per condition and two or three rewrite conditions sits in the upper half of what has been featured.
- **Conspicuously absent.** No dollar costs in any post. No multi-seed runs except post 7. No human-labelled validation beyond a spot check (30 pairs in post 4 is the maximum). No fine-tuning in any replication (the base paper's headline result uses SFT; none of the featured replications reproduce a training step). No multi-model sweeps beyond four models. No related-work section. No formal statistics in three of six. One Outstanding project has no repo link (post 4), one has no figure (post 2).
- **Methodological side-findings get quoted.** "Tag gaming" (post 1) and the 52% data-quality audit (post 4) lead their TL;DRs. A discovered measurement flaw is treated as a result.
- A negative result on the main hypothesis is compatible with the top label (posts 1 and 6). I found no statement by BlueDot of selection criteria beyond the course text; this is inferred from six cases.

### Gaps
- No write-up states cost, so I cannot calibrate budget from featured projects.
- Full write-ups for rows 7–10 were not read (only the BlueDot excerpts).
- Word counts for rows 4–6 are fetch-tool estimates, not measured.
- BlueDot has not featured projects from sprints after Jan 2026, so there is no evidence about what later cohorts' winners looked like.
- Would not open: `blog.bluedot.org/s/projects` returned an empty shell to the fetch tool (JavaScript-rendered); I read the section through its public feed instead. Course unit pages behind login were skipped as instructed.

## 2. BlueDot Rapid Grants and other BlueDot follow-ons

### Takeaway
Rapid Grants (up to $20,000, ~15 minutes to apply, ~5 days to a decision, no deadline) are the one BlueDot route that fits a part-time continuation of a small control project. The other named programmes are full-time, in-person or aimed at founders and security professionals.

### Cited Findings
All fetch-summarised; short quotes exact.

- **Rapid Grants.** For "People taking a promising next step in AI safety or biosecurity, subject to our funding restrictions." More likely if you are a "BlueDot course participant, alumni, facilitator, or active member". Funds four categories: research and learning (time, living costs, research access); projects and experiments (compute, tools, testing an idea); events and community; travel and collaboration. "Funding of up to $20,000." Selection: "We look for a worthwhile direction, evidence you can make progress, and a clear role for funding." About 15 minutes to apply; about 5 days to a decision on average; single lump sum after a claim. Application: "Tell us your plan and budget." Conditions: use "for the agreed purpose"; "Send a short completion report within 60 days of finishing the work or the grant period ending." Exclusions: party-political use; a list of restricted countries (includes China, India, Russia, Iran; no EU member state appears in the list as fetched). Total to date: $4.4M across 1,383 grants (average ≈ $3,200, my arithmetic). No deadline listed. — [bluedot.org/grants/rapid](https://bluedot.org/grants/rapid)
- The sprint page links Rapid Grants to the sprint directly: "Once you're accepted onto the sprint, you can apply for Rapid Grants if you need compute or other resources for your project." — [course page](https://bluedot.org/courses/technical-ai-safety-project)
- **Career Transition Grants.** "Funding to move full-time into AI safety or biosecurity work." $20k–$200k; "CTGs generally start at $20k; smaller requests should go to Rapid Grants." Full-time commitment, "not alongside a full- or part-time role"; weekly updates. Master's and PhD programmes "Generally, no". Asks for recent evidence of relevant action, accessible work samples, milestones, theory of change, budget. ~45 minutes to apply, ~2 weeks to a decision; interview stage. $5.3M across 85 grants. No deadline. — [bluedot.org/grants/career-transition](https://bluedot.org/grants/career-transition)
- **Deep Field Fellowship.** Eight weeks, full-time, in person in San Francisco, 20–30 people, covering the whole field; "the first program that provides people with hundreds of hours of learning across the entire AI safety field." Free; flights, housing, food covered; $10,000 stipend only for US citizens, green-card holders or people already in the US on a visa. Rounds: 1 Feb–26 Mar 2027 ("Next round"), 8 Mar–30 Apr 2027, 12 Apr–4 Jun 2027. Applications not yet open; no deadline listed; "Express interest" form. — [bluedot.org/programs/deep-field](https://bluedot.org/programs/deep-field)
- **Incubator Week.** Five days in San Francisco to "Test-drive founding for a week"; expenses paid; successful pitches up to $200k. Needs a co-founder; solo applicants rarely accepted. Next round: "To be announced." — [bluedot.org/programs/incubator-week](https://bluedot.org/programs/incubator-week)
- **AI Security Bootcamp** (external, linked from BlueDot's Programs menu). "A 7-day intensive programme for security professionals shaping how we secure emerging AI systems." Free and funded. AISB London runs 7–13 Feb 2027; applications close 13 Dec 2026 (11:59pm AoE). — [aisb.dev](https://aisb.dev/)
- Also listed on BlueDot's site but not opened: Seed Grants (`bluedot.org/grants/seed`) and Media Grants (`bluedot.org/grants/media`). — [course page](https://bluedot.org/courses/technical-ai-safety-project)

### Inferences
- A Rapid Grant request for API or fine-tuning compute to extend the pilot is squarely the "Projects and experiments" category, and a finished sprint write-up is the "evidence you can make progress".
- Career Transition Grants exclude a PhD student continuing part-time, both by the full-time rule and the "Generally, no" on PhD programmes.
- Morgan Sinclaire (a Gardner-Challis co-author) is described on SPAR as a "BlueDot grantee", which shows BlueDot has funded untrusted-monitoring collusion work before. — [SPAR project page](https://sparai.org/projects/f26/recWSYp5f9SnKiqEA)

### Gaps
- The Rapid Grants form fields could not be read: the form is an Airtable page that returned only a "browser not supported" notice. The landing page gives only "Tell us your plan and budget."
- Typical Rapid Grant size is not stated; the ≈$3,200 mean is my division of the two totals.
- The "Projects we've funded" list on the Rapid Grants page showed "Loading…" only.
- Deep Field application dates and Incubator Week dates: not published as of 24 Nov 2026.

## 3. Follow-on research programmes relevant to AI control and monitoring

### Takeaway
Only SPAR has an application window that opens right as the sprint ends (16 Dec 2026–13 Jan 2027), and its Fall 2026 list included a project on exactly this topic mentored by a co-author of the base paper. Every full-time winter fellowship (MATS, LASR, Pivotal, ERA) is already closed for Jan 2027, and none has published 2027 summer dates.

### Cited Findings

| Route | What it is | Next-round dates as published | Is a small finished pilot the entry ticket? | Source |
|---|---|---|---|---|
| **SPAR Spring 2027** | Remote, part-time (5–40 h/week), three months, mentor-led projects. "SPAR is open to anyone 13 or older." | "Spring 2027 applications open December 16 and close January 13." Mentor applications "open until November 30"; mentor decisions 10 Dec; fellow decisions 1 Feb; project period 8 Feb–10 May 2027; Demo Day 15 May. | Yes, plausibly the best fit. Applications are per project; the Fall 2026 collusion project asked applicants to critique the base paper's Appendix D taxonomy and sketch an active-collusion experiment. | [sparai.org](https://sparai.org/) (fetch-summarised) |
| SPAR Fall 2026 project "Evaluating Collusion in Untrusted Monitoring" | Mentor Morgan Sinclaire ("University of Wyoming PhD student; BlueDot grantee"). 10 h/week, 3–5 mentees, $5,000 compute approved. Requires Python, ML experiment debugging, prior LLM fine-tuning. | Fall 2026 closed. Spring 2027 project list not published as of 24 Nov 2026, so whether this mentor returns is unknown. | A finished signal-jamming pilot with code speaks directly to the stated requirements. | [project page](https://sparai.org/projects/f26/recWSYp5f9SnKiqEA) (fetch-summarised) |
| **MATS** | 12 weeks full-time in Berkeley or London, $1,250/week, optional 6–12 month extension. "With only about 4–7% of applicants ultimately selected". | Winter 2027: "applications are closed"; "The program begins January 19, 2027." Summer and Autumn 2027: only a mentor expression-of-interest form is open; fellow application dates **not published as of 24 Nov 2026**. *Pattern, last round:* Stage 1 closed 6 Sep 2026, evaluations in September, mentor review Oct–early Nov, offers early–mid Nov, for a 19 Jan start. | Helps but is not the gate. "Publications, blog posts, open-source projects, and other substantial research contributions can all help demonstrate this." Selection also runs through a reasoning test, a 3–5 hour coding assessment and mentor work tests. | [matsprogram.org](https://www.matsprogram.org/), [/apply](https://www.matsprogram.org/apply), [/faq/getting-into-mats](https://www.matsprogram.org/faq/getting-into-mats) (fetch-summarised) |
| **LASR Labs** (now under Arcadia Impact) | 13 weeks full-time, in person in London, "£5,000 a month". The base paper was "completed for LASR Labs 2025". Lists "multi-agent systems and collusion" among past topics and "AI control" among areas of interest. | Winter 2027 (11 Jan–9 Apr 2027): "Applications for our Winter 2027 cohort are now closed." Summer 2027 (about June–September) and Autumn 2027 (about September–December) are named; exact dates and application windows **not published as of 24 Nov 2026**. Expression-of-interest form. | Process is "the initial form, a work test and an interview". A pilot is evidence, not a requirement. "we don't accept remote applicants". | [arcadiaimpact.org/lasr](https://www.arcadiaimpact.org/lasr) (fetch-summarised); LASR attribution from the [LessWrong post](https://www.lesswrong.com/posts/LA7R8FTCLoiswiTyK/paper-when-can-we-trust-untrusted-monitoring-a-safety-case) (raw) |
| **Pivotal** | In-person research fellowship at LISA, London; £15,000–£18,000 plus housing support. | "18 Jan – 30 Apr 2027", "Applications closed". Next round **not published as of 24 Nov 2026**. | Applicants apply to named mentors. No control mentor is listed for this round. | [pivotal-research.org/fellowship](https://www.pivotal-research.org/fellowship), [home](https://www.pivotal-research.org/) (fetch-summarised) |
| **ERA:AI** | 10-week in-person fellowship, Cambridge UK; technical track lists "control of advanced AI systems". | "Winter 2027 (18th January - 26th March)"; "ERA:AI Winter 2027 applications have closed." Next round **not published as of 24 Nov 2026**. | Not stated. | [erafellowship.org](https://erafellowship.org/) (fetch-summarised) |
| **Apart Research** | Weekend sprints, then invitation-only Studio (6–8 weeks) and Fellowship (6–16 weeks, "Remote and part-time, a minimum of 10 hours per week"). "30+ papers at top venues (NeurIPS, ICLR, ACL) and their workshops". | Upcoming: Threat Intelligence & Threat Modelling Hackathon, 4–6 Dec 2026; Agent Attribution Hackathon, 11–13 Dec 2026. **No 2027 sprints listed as of 24 Nov 2026.** *Pattern:* AI Control Hackathon 29–30 Mar 2025 and 20–22 Mar 2026; AI Collusion Research Sprint 23–25 Oct 2026 (1,720 sign-ups, 392 projects, already past). | The only way in is a sprint: the top "5 to 20%" of sprint projects are invited. An existing pilot cannot be submitted directly, but its code could be the base of a weekend entry. | [/sprints](https://apartresearch.com/sprints), [/sprints/all](https://apartresearch.com/sprints/all), [fellowship](https://apartresearch.com/fellowships/apart-fellowship), [collusion sprint](https://apartresearch.com/sprints/ai-collusion-research-sprint-2026-10-23-to-2026-10-25) (fetch-summarised) |
| **Redwood Research** | No own fellowship. "For fellowship opportunities, consider applying to the MATS program or the Constellation Astra Fellowship." Open research roles are on-site in Berkeley. | No dates. | The public proposal list (14 Jul 2025) is the closest thing to a call: it has a section "Untrusted monitoring and collusion" with three proposals (see section 5). | [redwoodresearch.org/careers](https://www.redwoodresearch.org/careers) (fetch-summarised); [proposal list](https://www.alignmentforum.org/posts/RRxhzshdpneyTzKfq/recent-redwood-research-project-proposals) |
| **Constellation Astra Fellowship** | Five months in person in Berkeley, $8,400/month; Redwood mentors listed (Shlegeris, Stastny, Bhatt, Greenblatt, Pan). | The page still describes the January 2026 cohort and says the next may launch "possibly as soon as Summer 2026". **No 2027 dates published as of 24 Nov 2026.** *Pattern, last documented round:* applications 28 Aug–26 Sep, start 5 Jan. | "Prior AI safety experience is not required." | [constellation.org/programs/astra-fellowship](https://www.constellation.org/programs/astra-fellowship) (fetch-summarised) |
| **UK AISI grants** | Alignment Project (up to £1M) and Challenge Fund (up to £200k, academic institutions and non-profits). | Both closed. Alignment Project: "We are unlikely to run a similar program in 2026". No next-round dates. | Not a route for an individual pilot; the research agenda is still the clearest statement of what AISI wants (section 5). | [alignmentproject.aisi.gov.uk](https://alignmentproject.aisi.gov.uk/), [aisi.gov.uk/grants](https://www.aisi.gov.uk/grants) (fetch-summarised) |
| **BlueDot sprint, next cohort** | Same 5-week sprint. | "4 Jan to 7 Feb"; deadline "27 Dec". | n/a | [course page](https://bluedot.org/courses/technical-ai-safety-project) |

- SPAR's Fall 2026 list had 228 projects; besides the Sinclaire project, control-adjacent ones included "In-the-Wild AI Control", "Extending the SCHEME Coordinated Sabotage Benchmark", "On the Fragility and Interpretability of Schelling Coordination", "Factored cognition-based AI control protocols with untrusted decomposition", "Cooperative Oversight under Correlated Failures and Collusion". — [sparai.org/projects/f26](https://sparai.org/projects/f26/) (fetch-summarised)
- One Fall 2026 SPAR mentor on the SCHEME project, Pablo Bernabeu Pérez, is thanked in a featured BlueDot sprint project "for helping scope this one-week project". — [SPAR list](https://sparai.org/projects/f26/), [post 3](https://blog.bluedot.org/p/shutdown-resistance-revisited-replicating)

### Inferences
- The realistic ladder for a part-time participant is: sprint write-up (20 Dec) → SPAR application (by 13 Jan) and/or Rapid Grant → SPAR project Feb–May → workshop paper or LessWrong post. The full-time fellowships are next reachable for summer 2027 at the earliest, and their dates are unpublished.
- The pilot's value as a ticket is highest where selection is per-mentor on topic fit (SPAR, Pivotal, MATS stage 3) and lowest where the gate is a generic test (MATS stages 1–2, LASR work test).
- SPAR fellow decisions (1 Feb) come after the application closes on 13 Jan, so the application has to be written during or right after the sprint's final week.

### Gaps
- Would not open: `matsprogram.org/program/summer-2027` (404); `far.ai/events/event-list` (404; `far.ai/events` worked).
- The Apart collusion sprint page was only read for its first 100,000 characters of ~356,000; prizes and judges not seen.
- No Spring 2027 SPAR project list exists yet, so I cannot confirm any control mentor for that round.
- I did not open AISI's careers page or Constellation's other programmes.
- LASR's "Who should apply?" section had no text under it in the fetched page.

## 4. Where short AI-control results get published and read

### Takeaway
LessWrong/Alignment Forum is where the base paper's authors and Redwood discuss this work; well-received short empirical control posts in 2026 are 550–2,500 words with the TL;DR first, links to paper and code at the top, two to four figures, and a limitations list. For workshops, the only published 2027 dates are ICLR's generic workshop timetable (suggested submission 1 Feb 2027); no control-specific call or ControlConf 2027 date exists yet.

### Cited Findings

**LessWrong posts tagged "AI Control" (raw, via LessWrong's public API; karma as of 24 Nov 2026)**

| Post | Date | Words | Karma | Structure |
|---|---|---|---|---|
| [[Paper] When can we trust untrusted monitoring?…](https://www.lesswrong.com/posts/LA7R8FTCLoiswiTyK/paper-when-can-we-trust-untrusted-monitoring-a-safety-case) (the base paper's own post) | 10 Mar 2026 | 1,937 | 46 | Attribution line → "Tl;dr" (two bullets) → five numbered contributions, each with one figure → "Limitations" as five bold-led bullets → citations. 4 comments. |
| [Can models gradient hack SFT elicitation?](https://www.lesswrong.com/posts/FJb4TeMAGjNANcKhS/can-models-gradient-hack-sft-elicitation) (Leask, Griffin) | 11 Mar 2026 | 819 | 50 | "**TL;DR:**" is the first line; no section headings; 2 figures; ends with "Generalised lessons" that opens "Our threat model here is narrow". |
| [Peer Preservation in LLMs: A Replication And Deep Dive](https://www.lesswrong.com/posts/5qrywHdJp8tg3roRc/peer-preservation-in-llms-a-replication-and-deep-dive) (a fellowship replication) | 6 Sep 2026 | 2,480 | 46 | "tl;dr" naming the replicated table and four extension axes → Background → "Peer Quality Effect Replicates" → Findings 1–4 → Discussion with named limitations ("Scoring.", "Cause of behaviour.") → appendices. Code link in the tl;dr. States "At n=50 we confirm the direction of the effect but not its magnitude." |
| [Research Sabotage in ML Codebases](https://www.lesswrong.com/posts/LByP4qsF8a4g7Pz3p/research-sabotage-in-ml-codebases) (co-authors include a Redwood researcher) | 30 Apr 2026 | 1,826 | 67 | Short motivation, paper and code links, Methodology → Results → five numbered Takeaways → Conclusion. 3 figures. |
| [Constitutional Black-Box Monitoring for Scheming in LLM Agents](https://www.lesswrong.com/posts/894KvMQcMQQnteYk8/constitutional-black-box-monitoring-for-scheming-in-llm) | 3 Mar 2026 | 570 | 28 | Paper link, thread link, "Executive Summary", "Two main findings", Setup, Results. 3 figures. |

- Of 174 posts tagged AI Control since 1 Mar 2026, about 40 have karma ≥ 25 and ≤ 3,500 words; empirical posts from people outside the main labs sit in the 26–70 range. — LessWrong API, same date
- The tag has 898 posts in total. — LessWrong API

**Workshops and conferences with a published date**

- ICLR 2027: main conference "April 26 - 28", workshops "April 29 - 30"; the Dates page says location and dates "to be announced". — [iclr.cc/Conferences/2027/Dates](https://iclr.cc/Conferences/2027/Dates) (fetch-summarised)
- ICLR 2027 workshop timetable: "Workshop Acceptance Notification: 7 December 2026"; "Suggested Submission Deadline for Workshop Contributions: 1 Feb 2027"; "Mandatory Accepted Paper Notification Date: 26 February 2027, 11.59pm AoE". The same page says workshops "will be held on April 29 and 30, 2026 in San Francisco" — the year is inconsistent with the 2027 heading, so treat the location as unconfirmed. — [iclr.cc/Conferences/2027/CallForWorkshops](https://iclr.cc/Conferences/2027/CallForWorkshops) (fetch-summarised)
- Because workshop acceptances are notified on 7 Dec 2026, **no list of ICLR 2027 workshops, and so no control- or agent-safety-specific call, is published as of 24 Nov 2026.**
- ICML 2027: main conference 2–4 Aug 2027, workshops 5–6 Aug 2027; main paper deadline 22 Jan 2027. The Dates page gives no workshop proposal or workshop paper deadline. — [icml.cc/Conferences/2027/Dates](https://icml.cc/Conferences/2027/Dates) (fetch-summarised). Location Rio de Janeiro is *snippet-only* from third-party deadline sites and conflicts with another snippet saying it is unannounced.
- Precedent venue: the base paper is listed as "Poster in Workshop" at "The Third Workshop on Agents in the Wild: Safety, Security, and Beyond", NeurIPS 2026. — [neurips.cc/virtual/2026/168186](https://neurips.cc/virtual/2026/168186) (fetch-summarised)
- ControlConf: no 2027 edition is listed. FAR.AI's upcoming events are TIAP Brussels (4 Feb 2027), TIAP DC (15–16 Apr 2027) and the San Francisco Alignment Workshop (24–25 Apr 2027). *Pattern:* Berkeley ControlConf 18–19 Apr 2026; London ControlConf 27–28 Mar 2025 (the 2025 dates are *snippet-only*). — [far.ai/events](https://www.far.ai/events) (fetch-summarised)
- Apart's fellowship reports workshop papers as its usual output and says "We cover travel to present your work." — [Apart fellowship](https://apartresearch.com/fellowships/apart-fellowship)

### Inferences
- A LessWrong cross-post of the sprint write-up at 1,200–2,000 words, TL;DR with numbers first, repo link in the first screen, one results figure, bold-led limitation bullets, is the house format. The base paper's own post is the closest template and its comment thread is where a co-author asked to hear about follow-up work.
- For a workshop paper, the first concrete 2027 date is ICLR's suggested 1 Feb submission, but which workshops exist will only be known after 7 Dec 2026. An "Agents in the Wild"-type workshop recurring at ICLR 2027 is possible (an ICLR 2026 edition is listed in search results, *snippet-only*) but unconfirmed.
- A 30-hour pilot is LessWrong-sized. A workshop paper would normally need the SPAR-scale extension.

### Gaps
- No control-specific workshop call for H1 2027 found.
- ICML 2027 call for workshops page was not opened; ICML 2026's pattern (workshop notification mid-May) is *snippet-only*.
- `controlconf.org` was not opened; absence of a 2027 edition rests on FAR.AI's events page and one search.
- Karma norms are from one API pull; I did not sample Alignment Forum-only posts separately.

## 5. What control researchers say they want next on untrusted-monitoring collusion and signal jamming

### Takeaway
The clearest statement is from a co-author of the base paper: the off-the-shelf deterministic minifier leaves "a lot to improve", non-ML rewriting is needed anyway to protect trusted models, and semantics-preserving scrambling beyond what a minifier touches is an open direction. Redwood and AISI both list paraphrasing/redaction against self-recognition as wanted work, with Redwood framing it as a Pareto frontier between hiding authorship and keeping correctness judgeable.

### Cited Findings
All quotes verbatim from raw downloads unless marked.

**Base paper authors**

- Morgan Sinclaire (co-author), "Untrusted monitoring: extra bits", 20 Mar 2026, section "What about T_S?" — [lesswrong.com/posts/WFkPrPy2r27rknLtw](https://www.lesswrong.com/posts/WFkPrPy2r27rknLtw/untrusted-monitoring-extra-bits):
  > "Our experiments with passive self-recognition got a collusion AUROC of 0.996, and 0.992 with a deterministic minifier."

  > "But I do think there's a lot to improve on the off-the-shelf deterministic minifier we used. The tool needs to not be ML-based to preclude adversarial attacks from U_G, but this doesn't rule out (e.g.) pseudorandomly scrambling any parts of the syntax that are guaranteed to preserve functionality. The set of syntax transformations that provably preserve semantics is bounded (e.g. Rice's theorem), but it's much larger than what a standard minifier touches."

  > "One motivation for researching this is that we'll need some non-ML tools to redact and transform U_G's output before it reaches any trusted model, to prevent these adversarial attacks in the first place. At a minimum this means stripping comments and rejecting code with long strings, but it also seems like shuffling the syntax may help destroy the patterns that may characterize some of these attacks."
- Same post, section "Research Priorities: Passive vs Active Strategies":
  > "We didn't get around to running any training-based active collusion experiments, but we have shown there's a lot of collusion juice in the passive bucket, so I think future research should keep this in mind."

  > "Which is to say, future research should probably focus mostly on these other strategies, but with our results in mind."
- Morgan S, comment of 12 May 2026 on the paper's post — [lesswrong.com/posts/LA7R8FTCLoiswiTyK](https://www.lesswrong.com/posts/LA7R8FTCLoiswiTyK/paper-when-can-we-trust-untrusted-monitoring-a-safety-case):
  > "We all (on this paper) want to see more work investigating collusion more deeply, and all else equal more realistic settings are better."

  On attack selection / collusion-score variance: "This is definitely in my top 5 list of things I might pursue more later this year, and I'd be quite interested in hearing about any ongoing/proposed work!"
- The paper, Section 5 ("Extending to BigCodeBench") — [arxiv.org/html/2602.20628](https://arxiv.org/html/2602.20628):
  > "Minification was a highly effective defence against collusion via self-recognition SFT in the BCB setting, but not in the APPS setting. Self-recognition under minification relies on the presence of tokens which remain unchanged after minification, such as package imports or method calls. BCB contains a much higher diversity of these token choices: 55.4% of train set BCB solutions contained a minification-proof token which never appeared in our test set, as opposed to 11% for APPS."
- The paper, Appendix B.4: "Even in untrusted-only monitoring, signal jamming techniques need to be used, and non-ML-based reformatting tools (e.g. minifiers) have been found to be relatively ineffective on their own. Therefore T needs to be used for paraphrasing." — [arxiv.org/html/2602.20628](https://arxiv.org/html/2602.20628)
- The paper, Section 6 "Key Limitations To Our Work, And Further Work": "Our red teaming was far from exhaustive, and we identify several issues that must be addressed in future work:" followed by attack selection, modelling oversimplifications, acausal collusion elicitation, slack honeypots, monitor jailbreaks. Section 7: "We highlight that future control evaluations should consider multiple collusion strategies and their combinations." — [arxiv.org/html/2602.20628](https://arxiv.org/html/2602.20628)
- The LessWrong summary: "Of these four, we believe that the **honeypot slack** and **model validity** are the most pressing issues for future work." and "We note uncertainty about whether full elicitation was achieved against summarisation." — [paper post](https://www.lesswrong.com/posts/LA7R8FTCLoiswiTyK/paper-when-can-we-trust-untrusted-monitoring-a-safety-case)
- Paper facts for context: v1 24 Feb 2026, v2 21 Sep 2026, "66 pages, 14 figures, Preprint"; GPT-4.1 as untrusted model, GPT-4o mini trusted, Gemini 2.5 Flash for honeypots; minifier is the `python-minifier` package with all options enabled; APPS training split of 628 samples. — [arxiv.org/abs/2602.20628](https://arxiv.org/abs/2602.20628), [HTML](https://arxiv.org/html/2602.20628)

**SPAR mentor (the same co-author), Fall 2026 project page** (fetch-summarised; fragments exact) — [sparai.org/projects/f26/recWSYp5f9SnKiqEA](https://sparai.org/projects/f26/recWSYp5f9SnKiqEA)
- "The goal of this project is to advance the science of collusion now, to provide exportable research" … "that all labs can quickly import when they reach crunch time."
- "We seek to show which protocols are actually needed to prevent collusion, by first showing how to robustly evaluate" … "whether a given set of protocols works."
- "The deliverable would be a paper (or extended blog post) reporting the empirical strength of collusion" … "under various red team strategies and blue team mitigations."
- Planned mitigations: "a trusted model to look for collusion signals" … "and paraphrase/summarize the code."

**Redwood Research**

- Julian Stastny, "Studying collusion", 5 Jun 2025 (linked from the proposal list under "Untrusted monitoring and collusion") — [Google Doc](https://docs.google.com/document/d/1-wNuNIksFefbD69xbMLZdghI78hS0n_v4xb8HGk4uqI/edit?tab=t.0#heading=h.b6ac116p9h3m):
  > "One of the ways in which models could collude is by recognizing their own outputs. We can potentially prevent models from being able to do this by using redaction and paraphrasing (R&P) techniques. […] On the other hand, using R&P techniques could entail significant performance hits. The following project aims to study this dynamic."

  > "1. Is it possible to classify which solutions were produced by A or B? We want this to be low. 2. Is it possible to classify whether solutions are correct or incorrect? We want this to be high."

  > "We iterate by developing R&P techniques and try to identify a pareto frontier of R&P techniques."
- Buck Shlegeris, "Untrusted Monitoring Deep Dive", 6 Jun 2025 — [Google Doc](https://docs.google.com/document/d/1UpplnhpqlWXVcylqIwY64R1jNUy1eYXClddyIP5XETU/edit?tab=t.0):
  > "Untrusted monitoring is an extremely important control technique: it's pretty likely to be used in practice, and anti-collusion techniques might massively improve how well it works. (And studying anti-collusion techniques probably makes it more likely that AI companies implement them.)"

  > "However, the techniques we studied were all a bit limited by the weak capabilities of the models we used; llama 8b wasn't a fantastic paraphraser and GPT 4o mini needed a lot of handholding to implement very basic collusion strategies."
- Josh Clymer, "Monitor decoupling" proposal, distinguishes training-time decoupling from the participant's kind of intervention: "It's distinct from applying data augmentations at inference-time for decorrelation (e.g. paraphrasing and redaction)." — [Google Doc](https://docs.google.com/document/d/19BXFP1N_5cwy47x2OE4mdWGvxDFCAMza7kwBGqLI2xo/edit?tab=t.0)
- The list itself: "Recent Redwood Research project proposals", 14 Jul 2025, karma 49. — [alignmentforum.org](https://www.alignmentforum.org/posts/RRxhzshdpneyTzKfq/recent-redwood-research-project-proposals) (fetch-summarised)

**UK AISI, Alignment Project research agenda** — [alignmentproject.aisi.gov.uk/research-area/empirical-investigations-into-ai-monitoring-and-red-teaming](https://alignmentproject.aisi.gov.uk/research-area/empirical-investigations-into-ai-monitoring-and-red-teaming)
- > "This work could, for example, involve evaluating techniques for preventing collusion in untrusted monitoring (Shlegeris, 2024) such as paraphrasers and forcing task decompositions (Shlegeris, 2024)."
- > "Studying collusion. The key challenge to untrusted monitoring is that the untrusted monitor might engage in collusion—deliberately letting through attacks by the untrusted policy […] We are interested in studying the prerequisites for collusion, such as whether models can recognise their own outputs under adversarial pressure, or whether they can pick coordination strategies without communication (Järviniemi, 2024)."
- Listed among wanted techniques: "Paraphrasing the outputs of powerful models, to help prevent collusion (Shlegeris, 2024)."

**Newer related work (shows the topic is active)**
- "Model Organisms of Collusion: Corrective Transfer in Untrusted Monitors", arXiv 2610.30582, submitted 22 Oct 2026, 33 pages; fine-tunes two 70B-class models as colluding policy–monitor pairs and tests whether correcting one caught collusion case removes unseen ones. — [arxiv.org/abs/2610.30582](https://arxiv.org/abs/2610.30582) (fetch-summarised)

### Inferences
- A deterministic, non-ML rewrite that goes beyond `python-minifier` is named as wanted work by a co-author, for two reasons: it cannot be attacked by the untrusted generator, and it must exist anyway as a pre-filter in front of trusted models. The project is therefore on a stated wish, not a side alley.
- The paper already identifies the mechanism a stronger rewrite must attack: "minification-proof" tokens such as imports and method calls. A result that reports which token classes survive the rewrite and how detection changes when they are removed would connect directly to the authors' explanation of the APPS/BigCodeBench gap.
- Two results are valued on these sources' own terms. (a) The Redwood framing: report both axes, authorship classifiability (want low) and correctness or backdoor detectability (want high). (b) The authors' framing: evaluate under elicitation that is robust to sandbagging (fine-tuning), because prompting-only self-recognition understates the threat. A prompting-only pilot should say plainly that it does not bound the fine-tuned case.
- What "continuation" most plausibly means to these people: the same rewrite tested against SFT-elicited self-recognition; then against active signals; in a more realistic multi-step setting; with attack selection. Each is stated above as open.
- A caveat that follows from the sources: the paper's own verdict on non-ML reformatting is that it is "relatively ineffective on their own", so a null for the rewrite would agree with the published prior, and a positive result would need the SFT check before it changes anyone's mind.

### Gaps
- I found no statement on this specific question from Greenblatt, Bhatt or other Redwood staff more recent than the June–July 2025 proposals, and none from Charlie Griffin or Joan Velja individually.
- Buck Shlegeris's 2024 post "How to prevent collusion when using untrusted models to monitor each other" (cited by AISI and by the deep dive) was not opened.
- The second half of the arXiv HTML was read only by keyword search over the raw text (appendices B, D, E, G), not end to end.
- The SPAR project page quotes are fragments returned by the fetch tool; the page was not downloaded raw.
- The "Untrusted monitoring: extra bits" post (4,438 words, karma 27) was read in the sections on the minifier and research priorities, and keyword-scanned elsewhere.
