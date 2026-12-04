# Graph Feedback Controls Consensus and Clique Formation in Open-Weight Language-Model Populations
Samer Saab Jr., Chaouki Abdallah (Lebanese American University) (v2 2026-07-26; v1 2026-07-13), arXiv:2607.12077v2 preprint. https://arxiv.org/abs/2607.12077. PDF: [saab2026-graph-feedback-cliques.pdf](../papers/saab2026-graph-feedback-cliques.pdf)

Read: the main text in full; the supplementary sections B–I were not read item by item.

## Summary
This is a **naming game**. Ten agents repeatedly pick one of ten nonce labels. Each round they are paired and rewarded when their labels match. They may keep the last H partner records (H = 0, 3 or 10).

The authors read each agent's full first-token distribution over the labels, its "score state". The **routing rule** (who meets whom) is the main variable:
- well-mixed random pairing;
- similarity-threshold pairing (only agents with similar score states meet);
- "bridge" policies that pair disagreeing groups;
- matched random controls.

**Models:** TinyLlama-1.1B, Yi-1.5-6B, Qwen2-7B, and Qwen2.5 at 7B, 14B and 32B. All agents run for 200 rounds and communicate only through the shown partner labels.

Findings:
- **Memory is necessary.** Without history, 0 of 45 runs end in consensus. With history, every homogeneous model reaches consensus at least briefly.
- **Similarity routing locks in cliques.** In the mixed four-model population, threshold routing ends in consensus in 21 of 189 runs, against 78 of 189 for random pairing with the same budget. Pairing all ten agents every round by similarity gives 0 of 27. For homogeneous Qwen2.5-32B, threshold routing never reaches consensus (0 of 126), while every non-threshold policy does.
- **Population composition matters more than exposure.**
  - Qwen 32B/14B/7B together, a same-family mix of sizes, reach stable consensus under every non-threshold policy.
  - Replacing two 7B agents with TinyLlama still works.
  - Replacing them with Yi gives only transient or no consensus.
  - Qwen + Yi + TinyLlama never agrees.
  - Yi alone coordinates fine (18 of 18).
- **The reason is low cross-family adoption.** Over about a thousand cross-family exposures per direction, Yi adopts a non-Yi label in 1.5–3.0% of cases, and non-Yi agents adopt Yi's label in 0.4–5.7%. Even when every agent emits the same label, score states can stay split by family.
- **Reaching consensus is not keeping it.** Qwen2.5-14B reaches consensus in 72 of 72 runs and leaves it in 72 of 72. Qwen2.5-32B leaves it in 3 of 72. The 14B model over-weights the most recent record: a final minority record overturns a 4:1 majority in 68.6% of probes, against 2.7% at 32B.
- **ARC and MMLU:** routing changes how right *and* wrong answers spread, not accuracy (0.870–0.881 on ARC; 0.333–0.341 on MMLU).

## Key numbers
- Mixed four-model threshold grid (Table 2): consensus 21/189, connected score states 2/189, match 0.329.
  - Same-participant random rematch: 31/189, 15/189, 0.385.
  - Same-budget random: 78/189, 51/189, 0.610.
  - Bridge policies with memory: 3–14 of 18.
- Composition (Table 3, H = 3, 3 seeds, four non-threshold policies): Qwen-only 3/3 stable everywhere; +TinyLlama 3/3 except state-distance routing; +Yi 0 to 1 of 3 final, 0 stable; Qwen + Yi + TinyLlama 0 everywhere.
- Cross-family adoption: 0.4–5.7% per exposure.
- Larger populations (N = 20, 50): the ranking of routing policies holds.

## Critique
- **The setting is far from monitoring.** Agents communicate explicitly over repeated rounds. Agreement is a learned convention, not a one-shot Schelling point.
- **Small and older open models** (1.1B–32B) and 3 seeds for the composition study. The authors say the results are "not universal properties of Yi, TinyLlama, or Qwen".
- **"Cross-family incompatibility" is mostly one model (Yi)** that responds weakly to the history format. Qwen + TinyLlama works. So this is a model-specific responsiveness effect as much as a kinship effect.
- **Score-state connectedness depends on a threshold** (Jensen–Shannon distance 0.25). The authors report pairwise distances alongside it.

## Relevance
**Correction to the 3 Dec screening verdict.** "Mixed-model populations can stay split where the same models agree when grouped; agents communicate" is accurate. Two refinements:
- The split depends on *which* models are mixed. Qwen + TinyLlama converges; Qwen + Yi does not.
- A same-family mix of sizes (Qwen 7B/14B/32B) converges reliably. So in this setting, same-family-different-size behaves like kin.

**OQ1 (shared params → correlated behaviour): partly.** Even at behavioural consensus, the score distributions cluster by family (the final graph keeps two components split by family). Shared lineage shapes the preference geometry over arbitrary labels.

**OQ4 (copies vs different models): partly.** This is coordination *with* communication. Homogeneous and same-family populations converge, and some mixed-family populations do not, because agents rarely adopt other families' labels (0.4–5.7%). This is the right sign for "kin coordinate more easily", but the mechanism is responsiveness to partner evidence, not shared focal points.

**For A.** Little direct bearing. A's writer and monitor do not communicate or repeat.

**For the follow-up.** Two uses:
- Score states over a fixed option set (restricted next-token distributions) give a cheap, graded similarity measure between open models. Jensen–Shannon distance between two models' first-token distributions on arbitrary choices is a ready-made kinship metric that does not need sampling.
- The Qwen mixed-size result suggests that the follow-up should test whether different sizes of one family share focal points, since this paper and Blank et al. (2026) point in different directions for different channels.

No collusion, no code and no monitoring: no scoop.
