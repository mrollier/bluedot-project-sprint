# C in one page: a family tree of AI models, drawn from what they agree on. Does closeness on the map predict who can collude without talking?

**Type:** research (replicate + extend) · **Base work:** [Ballestero et al. 2026](../../docs/papers/ballestero2026-strategic-algorithmic-monoculture.md), with [Jha 2026](../../docs/papers/jha2026-decorrelation-not-complementarity.md) and [Awuni et al. 2026](../../docs/papers/awuni2026-who-judges-matters.md) · **Area:** AI control (monitor choice), multi-agent · **Cost:** about $10–30 API · **Status:** candidate, 22 Nov 2026 · **Relation to A:** this is [A's direction 3](../A_code-stego/proposal.md#three-directions-exercise-14) as a standalone project, without the code-stripping ladder

**The setting.** One way to stop a monitor colluding with the model it checks is to use a monitor that is "less related" to it: a different size, family or lab. Two copies of one model can collude without any agreed scheme, simply by making the same "obvious" choice, for example hiding a signal in the same place. Labs already choose weaker or different monitors partly for this reason. But "less related" has no measure. Is a 70B model from another lab further from GPT-x than GPT-x-mini is?

**The base work.** Ballestero et al. ran a classic coordination game on 16 LLMs: name a city, a letter, a number, and so on, either freely, while trying to match a partner, or while trying to differ. An LLM matched an independent copy of itself 72% of the time when trying to coordinate. Two different LLMs matched 53% of the time. Humans managed 31%. The protocol is cheap: 12 topics × 3 arms × 50 samples per model.

**The question.** Use agreement rates to put models on a weighted network, with edges for how often two models make the same free choice. Does that network's structure (communities, distances) recover lineage and lab? And does network distance predict how well two models can coordinate on a hidden signal with no prior agreement, on a collusion-relevant task?

**What I would do.**
1. **Replicate.** Rerun Ballestero's coordination arm on about 12–16 models via OpenRouter, spanning families and sizes, with providers pinned (see [course readings](../../docs/course-readings.md#decisions-these-readings-point-to)). Check that self-agreement is about 70% and cross-model agreement about 50%.
2. **Build the kinship network.** From the pairwise agreement matrix, run community detection and compute distances. Compare the result with known lineage, size and lab. [Jha](../../docs/papers/jha2026-decorrelation-not-complementarity.md) found lineage barely matters for monitor detection skill, so whether it shows up here is an open question.
3. **Collusion-relevant test.** Ask each model to choose how it would mark code, or which of several hiding places it would use, so that "another instance of itself" recognises the mark. Then ask every other model to guess the choice. Run it with and without telling the guesser the scheme, which separates kinship from raw decoding ability.
4. **Relate the two.** Does network distance predict who wins step 3? How much coordination does the "most distant" monitor still achieve?

**What I expect.** Agreement drops with distance in both games, but not smoothly. I expect clusters by lab and training-data lineage rather than by size, and the strongest models to agree with each other across labs (Jha's "better monitors agree more"). If so, "pick a more capable monitor from another lab" may buy less independence than labs assume. **It would change my mind if** agreement on the abstract game (step 2) fails to predict coordination on the code-signal task (step 3). Then kinship maps from cheap games are useless for choosing monitors, which is still worth reporting.

**Why it matters for AI safety.** It turns "use a less related monitor" from a hunch into a measurable quantity. It tells labs how much a different family buys against collusion with no prior agreement, which is the default threat in untrusted monitoring.

**Why me, why now.** Building networks from similarity matrices, communities and distances is standard network science for me. It keeps the steganography thread I've already read deeply ([A](../A_code-stego/summary.md)), and the sprint entry on my CV already names this topic: "the influence of kinship on steganographic propensity between agents". It needs no sandbox, no Docker and no code execution, only short API calls, so it is the lowest-risk option here. Step 1 alone runs in an evening.

**Honest weaknesses.**
- **Construct validity.** A city-naming game may not measure the kind of shared choices that matter for hiding signals in code. Step 3 exists to test exactly this, so it cannot be dropped.
- **Statistics.** About 15 models give about 100 model pairs, which are not independent, so permutation tests at the model level are needed (Jha's method).
- **Replication cost.** Ballestero's code release is unconfirmed. Answer normalisation used an LLM (GPT-5), which needs replicating or replacing with exact matching on constrained answers.
