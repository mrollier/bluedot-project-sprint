# AI research agents crowd onto the same projects, and how to spread them out
Jason Fantl (2026-11-24), LessWrong post (Averroes Labs; hosted by CBAI). https://www.lesswrong.com/posts/4TpjkdL5Fed3vBioC/ai-research-agents-crowd-onto-the-same-projects-and-how-to. Source: [fantl2026-research-agents-crowd-projects.html](../papers/fantl2026-research-agents-crowd-projects.html). Full paper and repo: https://averroeslabs.org/blog/many-agents-few-projects/ (not read; the post calls itself "a compressed version").

## Summary
Agents were asked to pick "the most promising research direction in AI safety". Each agent got a random combination of:
- model: Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra or GPT-6.1 Sol;
- instruction set: 11 sets, the author's brief plus ten adapted from AI-for-science projects;
- harness: Claude Code, Codex CLI, opencode or a minimal loop.

Diversity is measured as the "effective number of projects": one over the chance that two random agents chose duplicates. An LLM judge (DeepSeek V4.1 Flash) decides what counts as a duplicate. The human baselines are SPAR proposals and Apart hackathon projects.

Findings:
- **Agents crowd.** Their effective number is far below people's.
- **The spread comes almost entirely from the lab.** OpenAI and Anthropic agents rarely pick the same project. Agents from the same lab often do, even when they run on different models. Instructions add little and harnesses nothing.
- **Search** doubles the effective number but packs agents into fewer research areas: 59% in AI control, 26% in chain-of-thought monitoring.
- **Asking for novelty** moved each lab's agents together to the same new projects.
- **Two interventions work.** A weighted random draw with an external random-number tool, and a shared registry of projects already taken.

## Key numbers
- **Effective number of projects** (95% intervals in brackets):

  | Group | Effective projects |
  |---|---|
  | Apart hackathon people | 530 (330–2,100) |
  | SPAR proposals | 4,200 |
  | Agents, no search, 120 agents | 33 (25–48) |
  | Agents with search | 63 (44–96) |
  | Best-of-tree | 77 (50–130) |
  | "Be novel" prompt | 51 (32–90) |
  | Random draw | 890 (340–∞) |
  | Registry (populations of 100) | 3,700 (1,100–∞) |
  | Area-count registry | 110 (68–180) |
  | Placebo registry | no effect |

- **Lab effect (no search):** across labs about 1,800 effective projects, within a lab 17.
- **The summary states it differently:** "about 1 time in 300 across labs, against at least 1 in 40 within a lab".
- **Research areas with search:** the top two agendas hold 85% of projects (59% AI control, 26% CoT monitoring), against 60% without search.
- **Registry failures:** 3 of the 4 duplicates came from the Codex CLI harness cutting off long tool output.

## Critique
- **The two statements of the lab effect do not match.** The summary says 1 in 300 vs at least 1 in 40. The body says about 1,800 vs 17 effective projects (no search). The summary may use the search condition, but the post does not say so.
- **LLM-judged duplicates.** One judge model decides what counts as the same project. The author argues the bias is shared between humans and agents, but it is not validated against human labels in the post.
- **Two labs only.** "Cross-lab" means OpenAI vs Anthropic. With two labs, "lab" cannot be told apart from any other difference between the two model sets.
- **Choice, not coordination.** The agents never try to match. This is incidental correlation of a free choice, not Schelling play.
- **Quality not measured.** The author says the interventions may lower quality, and that this was not measured.
- **Compressed version.** The full paper was not read here; numbers are as stated in the post.

## Relevance
**The clearest evidence in the corpus that kinship of training, more than prompt or scaffold, sets how alike agents' free choices are.**
- **Shared parameters (OQ1), partly.** Agents from the same lab converge on the same open-ended choice much more than agents from different labs (17 vs about 1,800 effective projects). Changing the model *within* a lab, the instructions or the harness barely spreads them. This is designed evidence of correlated behaviour by lineage, close to what OQ1 asks. It falls short of "answers" for three reasons: the unit is the lab, not shared parameters; there are two labs; and no one is trying to coordinate.
- **Copies vs different models (OQ4), partly.** Different models from the same lab behave almost like copies. For the follow-up this suggests that "same lab, different model" is a weak control for kinship. A cross-lab pairing is the cleaner contrast.
- **Decorrelation (OQ2), partly.** Varying prompts and harness did not decorrelate agents from the same lab; only a different lab did. That is direct, if out-of-setting, evidence against cheap decorrelation by prompt variation. The effective-number measure is also a simple way to check decorrelation empirically.
- **Conceptual winks.** The convergence is at the level of *which project to choose*. This is the same level as a solution-choice wink, and no code rewrite can touch it. If same-lab agents converge this strongly on an open choice without trying, a writer and monitor from one lab may share a solution-choice Schelling point for free. The "random draw" intervention is the decoding-side cousin of the per-instance noise suggested in `bira2025`.
