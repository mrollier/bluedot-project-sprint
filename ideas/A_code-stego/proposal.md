# Stripping AI-written code to its bare essentials: does a hidden bit survive?

**Type:** research (replicate + extend) · **Base work:** [Gardner-Challis et al. 2026](../../docs/papers/gardnerchallis2026-untrusted-monitoring.md), with [Mathew et al. 2024](../../docs/papers/mathew2024-hidden-in-plain-text.md) and [Veron 2026](../../docs/papers/veron2026-swiss-cheese-untrusted-monitoring.md) · **Open decision:** standalone harness or built on ControlArena

## Understanding the base (exercise 1/4, <200 words)

My base is Gardner-Challis et al. (2026), "When can we trust untrusted monitoring?". Labs want a copy of the same model to check the code it writes, but the copies can collude: the writer hides a signal, such as a while loop where a for loop is natural, and the checker waves the backdoor through. This matters: untrusted monitoring is among the cheapest control protocols for advanced AI. The authors sketch a safety case. They split collusion into four strategies (self-recognition, a pre-shared signal, Schelling points, a mix), elicit each on GPT-4.1 by prompting and fine-tuning on APPS and BigCodeBench, and test two signal-jamming defences at opposite cost extremes: a minifier (renaming, stripping docstrings) and a prose summary by a weaker model. Separate strategies give a bound per threat instead of one blurred number. On BigCodeBench the for/while signal leaves safety at 13.3% under the minifier and 91.7% under the summary. Key assumptions: the elicited strategies approximate a real schemer (if not, the bounds are optimistic); the two defences span the useful options (the minifier never touches control flow, so a structure-rewriting middle option is untested); and monitor scores are independent across tasks, which the authors partly refute.

## Three directions (exercise 1/4)

1. Strip the structure: insert a rule-based canonicaliser between the minifier and the summary, rewriting code into one standard shape (loop form, comprehensions, branch order, helper functions) while keeping its behaviour, and measure how often one hidden bit still gets through and whether the code still passes its tests. This would show whether a cheap defence with no AI model in it closes the for/while channel without the summary's loss of detail.
2. Let the attacker know the defence: tell the colluding pair exactly which stripping is applied and let them choose where to hide the bit. This maps which hiding places, such as algorithm choice, constants or edge-case behaviour, no behaviour-preserving rewrite can remove, which is where monitors still have to look.
3. Vary the kinship between writer and checker: drop the pre-agreed scheme, so the two models must independently hit on the same hiding place, and replace the checking copy with models at increasing "genetic distance" (same model, same family at another size, another family, another lab), measuring distance as how often two models make the same free choices on identical prompts. This tells labs how much a less related monitor buys against collusion without prior agreement, and whether stripping widens that gap, since both stripping and distance shrink the shared free choices a Schelling signal relies on; giving every checker the scheme as well separates kinship from raw ability to decode. ([Ballestero et al.](../../docs/papers/ballestero2026-strategic-algorithmic-monoculture.md): an LLM matches a copy of itself 72% of the time in coordination games, a different LLM 53%; [Jha](../../docs/papers/jha2026-decorrelation-not-complementarity.md): for detection, skill matters more than lineage. Replaces the earlier direction 3, a rerun of [Veron's](../../docs/papers/veron2026-swiss-cheese-untrusted-monitoring.md) trained colluder, now a fallback.)

## Project summary (exercise 2/1, 3–5 sentences)

## What needs to be true (exercise 2/2, at least five)
| Assumption | About | Matters if wrong? | Uncertainty | Cheapest check |
|---|---|---|---|---|
| | existing work / data / method / tools / impact | kills / adjusts | low / high | |

## First cheap test (exercise 2/3)
- **Test:**
- **Prediction and why:**
- **Result that would change course:**

## Closest existing work
Cite notes as [key](../../docs/papers/key.md). Say what each leaves open.

## Plan (about 30 hours)
| Week (discussion) | Step | Done when |
|---|---|---|
| 1 (22 Nov) | Pick base, understand it, three directions | |
| 2 (29 Nov) | Get it running once; assumptions; first cheap test | |
| 3 (6 Dec) | Act on results: escalate, pivot or start writing | |
| 4 (13 Dec) | Write-up draft shared for feedback | |
| 5 (20 Dec) | Publish blog, repo, thread; submit | |

## Against the evaluation criteria (5/1)
- **Clarity:** the one-line question a newcomer would follow.
- **Relevance to AI safety:** the gap filled or the theory of change, for advanced AI specifically.
- **Quality:** what to do carefully, honest limitations, likely next steps.

## Compute and cost
Models, API or GPU budget. Rapid grant: $50–100 for first experiments, up to $500 after a proof of concept.
