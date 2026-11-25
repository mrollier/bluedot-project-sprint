# Candidate projects

To add one: `cp -r ideas/_template ideas/A_<slug>`, then write `summary.md` first. The course expects building on existing work (a paper with code and data, or a repo with open issues), not a novel idea. With about 30 hours over 5 weeks, a candidate should get its base running in week 2 and leave weeks 4–5 for the write-up. Suggested projects and idea sources: [docs/course.md § 1/3](../docs/course.md#1-pick-your-project-discussion-22-nov).

| Candidate | Type | Base work (code?) | One-page read | Cost | Status |
|---|---|---|---|---|---|
| [A. Code steganography](A_code-stego/) | research | Gardner-Challis et al. 2026 (harness released: [NelsonG-C/lasr-labs-2025-control-project](https://github.com/NelsonG-C/lasr-labs-2025-control-project)) | [summary](A_code-stego/summary.md), [report](A_code-stego/report.md) | ~$7–15 API | **Chosen** 22 Nov; first results 24–25 Nov |
| [B. Reviewer networks](B_reviewer-networks/) | research | El et al. 2026, *Physics of Agents* (**code + data public**) | [summary](B_reviewer-networks/summary.md) | ~$10–40 API | Candidate, 22 Nov |
| [C. Model kinship map](C_model-kinship/) | research | Ballestero et al. 2026 (protocol simple; code unconfirmed) | [summary](C_model-kinship/summary.md) | ~$10–30 API | Candidate, 22 Nov |
| [D. Debate on hub graphs](D_debate-graphs/) | research (numerical) | Heckett 2026 (figure data only; solver rebuilt here in `src/sprint/debate.py`) | [summary](D_debate-graphs/summary.md), [report](D_debate-graphs/report.md) | $0 | **Worked out 24 Nov:** reproduction passed; the hub question has a classical answer |
| [E. Argument stability](E_argument-stability/) | research (small experiment) | Li et al. 2026 and the UK AISI's open-problem list; grew out of D | [summary](E_argument-stability/summary.md), [guide](E_argument-stability/README.md) | $0 so far | Three runs on 25 Nov with a small local judge, reviewed independently: instrument checked on made-up steps, expected result on science steps, essay steps too noisy to read twice; stopped, no further run on this design |

## How B–D were found (22 Nov 2026)

Sources: the course's unit 2–5 readings ([notes](../docs/course-readings.md)), the ControlArena code, the October 2026 Iliad proposals (round 2, A–G plus the handoff sketches), and my background: network automata, damage spreading, perturbation-based node importance, and epidemic spread on mobility networks.

Each Iliad idea was checked against what a 30-hour, roughly $100 sprint can carry:

| Iliad idea | Verdict for this sprint |
|---|---|
| D. Approval cascades among AI code reviewers | **Became B.** Rebased on El et al.'s public code. The ControlArena APPS backdoors replace hand-planted bugs. The live 20–50-agent swarms are cut to about 16 agents. |
| Debate sketch: phase diagram of factor-graph debate | **Became D.** Narrowed to the bound on heterogeneous trees. The minimax game is optional. |
| A's direction 3 (writer–checker kinship) | **Became C.** Spun out of A as a standalone network project. |
| F. Bounties and cartels on networks | Dropped: about $3.5k in API costs, and its own reviewers expect a null result (agents rarely pledge unprompted). |
| A. Trained colluder vs honest fork; B. copy-framed team RL | Dropped: need Tinker fine-tuning at $3k–15k. |
| G1–G3, E. Activation geometry; Life-like rules learned by MLPs | Dropped for now: needs GPU and tooling, and the link to advanced-AI safety is too indirect for BlueDot's "relevance" criterion. G2 (seed-stable decompositions of Life-like rules) is the closest to my thesis if interpretability becomes the goal. |
| C. Causal knowledge inside agents | Dropped: meta-RL training does not fit in 30 hours. |
| Engineering: an Inspect Evals contribution | Kept only as a fallback form of B: package the reviewer peer-pressure test as an Inspect eval. |

## Comparison

| | A. Code stego | B. Reviewer networks | C. Kinship map | D. Debate graphs |
|---|---|---|---|---|
| Network science in it | none | **core** (Ising fits, cascades, node importance) | moderate (similarity network, communities) | **core** (branching × attenuation, degree heterogeneity) |
| Base runnable in week 2 | medium (build harness + sandbox) | **high** (public repo, mock mode, CPU analysis) | high (simple API protocol) | low–medium (reimplement from the manuscript) |
| Safety relevance as judged by BlueDot | high (untrusted monitoring) | medium–high (multi-agent oversight pipelines) | high (monitor choice against collusion) | medium (debate, needs careful framing) |
| Scoop or crowding | moderate (SPAR project) | **high** (2026 wave of herding papers) | low–moderate | low |
| Main risk | channel dead at rung 0 | effect under 5 points (null) | game agreement ≠ code-signal agreement | solver too slow; numbers only |
| First cheap test | 20 tasks, 1 bit, raw code: decodes above chance? | 1 reviewer, k = 0–4 visible approvals on 50 backdoor/clean pairs | coordination arm on 4 models: self vs cross agreement | ρ(d, σ) quadrature plus regular-tree replication against released data |

## Recommendation

- **If network science should be the core: B.** It is the only candidate where the base code and data are public and run on a laptop, the ground-truth safety dataset already exists (ControlArena's APPS backdoors), and the extension uses my thesis methods directly: a Life-like response rule, cascade prediction, and clamped-node importance. A null result (reviewers barely herd) is cheap to reach and still publishable. The crowded field matters less here than it would for Iliad, because BlueDot rewards building on others' work. The write-up must claim only the new parts: ground truth plus held-out network prediction.
- **If I want to keep the steganography thread with less engineering risk: C.** It is the cheapest and lowest-risk option. It is the topic already named on my CV ("influence of kinship on steganographic propensity"), and it reuses all of A's reading.
- **D only if I want the most mathematical project** and accept a weaker fit to BlueDot's relevance criterion.
- **A stays viable,** but it has the most engineering (Docker sandbox, Python 3.4 APPS image, canonicaliser) before the first result.

**Update, 25 Nov: A is the chosen project and has first results** ([report](A_code-stego/report.md)), reached on the base paper's released logs without the engineering feared above.

**Update, 24 Nov: D has been worked out** ([report](D_debate-graphs/report.md)). The paper's numbers reproduce. One hub raises the guarantee by a factor that depends on how close it is to the claim, and the rate of improvement barely changes. Classical results on trees and the paper's own intermediate bound already imply this, so D is a confirmation and a reusable solver, not a discovery. Its safety relevance is real but thin, as expected above. D can stand as a finished "reproduce and stress-test" project. If the remaining hours should buy safety relevance, B or A is still the better use of them, or the language-model-judge test sketched in the report's last section.

The comparison table and the recommendation above are kept as written on 22 Nov, before either update.
