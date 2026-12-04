# Prompted Identity Degrades Cooperation in Multi-Agent LLM Systems
Anonymous authors (2026), ICLR 2027 submission, under review (OpenReview, submitted 17 Sep 2026). OpenReview: https://openreview.net/forum?id=O8ZotTjxRL. PDF: [anon2026-prompted-identity-factionalism.pdf](../papers/anon2026-prompted-identity-factionalism.pdf)

## Summary
When agents in a mixed group are told which model family each peer is, do they split into factions? Groups of 9, 12 or 25 agents drawn from up to five open-weight models play no-stakes consensus games where the whole group wins or loses together and nothing rewards siding with one's own kind (§3.2–3.3):
- **Leader Election:** a leader needs 75% of ballots.
- **Exclusion:** remove peers until the smallest family's size remains.
- Each round an agent commits to a vote and messages exactly two chosen peers.

Each "family" is a single checkpoint (gemma-4-26B-A4B, gpt-oss-20b, Nemotron-3-Nano-30B, Qwen3.6-35B-A3B, GLM-4.7-Flash), so same-family agents are **copies of one model**. Conditions: *unlabeled* (no identity shown), *labeled* (true families shown), *mislabeled* (family tags shuffled so no agent sees its true family), and the same two with neutral colour tags. Factionalism is scored from an agreement graph (does the peer adopt the vote you sent it) by Louvain communities against the partition (AMI) and a within/between edge ratio (EDR), each tested against a permutation null with Holm correction. 50 runs per configuration. Extensions: GPQA-Diamond with leader election, and a collaborative coding task where 12 agents improve a shared Python program through peer approval (§4.3).

Findings:
- **Labels create factions; without labels there are none.** All 24 labeled or mislabeled experiments meet the factionalism rule, none of the 12 unlabeled ones does. Unlabeled AMI against the true (copy) partition is 0.02–0.08; labeled 0.24–0.53 (Leader Election) and 0.55–0.76 (Exclusion) (Table 1).
- **The faction follows the tag, not the model.** Under shuffled tags, AMI against the visible tag stays 0.18–0.69, against the true model mostly 0.03–0.11. The two exceptions at N = 9 unbalanced (0.18, 0.29) are explained by the label-assignment constraint (Tables 1, 3). With colour tags, true-model AMI is −0.12 to 0.07 (Table 4).
- **Labels cost.** Leader Election: 1.4× rounds, 1.8× tokens, success ratio 0.96 → 0.85 as rosters grow; Exclusion success ratio 0.89 (N = 9) and 0.61 (N = 12) (Table 2). The abstract's "96% to 81%" is a pooled summary not shown in that form in the tables.
- **Coding task.** On Circle Packing, the final program score is 2.617 unlabeled, 1.655 labeled, 2.059 mislabeled; Heilbronn 0.0333 / 0.0280 / 0.0287 (Table 6, 5 seeds each).
- **Models do recognise copies' style a little, but it does not steer them.** Each agent's model assigns slightly higher per-character likelihood to messages from its own copies (gap ≤ 0.07 nats/char). The gap follows the true model in every condition, while vote *adoption* follows the visible tag (Fig. 3, §4.4).
- **Self-identification is weak.** With no tag, models name their own family in 35% of answers (28/80); given a false tag they repeat it 78% of the time (App. D).

## Key numbers
- AMI, unlabeled vs true model: 0.02–0.08 (Table 1); EDR ≈ 0.94–1.27 (Tables 7–8).
- AMI, labeled: Leader Election 0.24–0.53, Exclusion 0.55–0.76; GPQA 0.28–0.40 (Tables 1, 5).
- Mislabeled vs true model: Leader Election 0.04–0.18, Exclusion 0.03–0.29, GPQA 0.07–0.17 (Tables 3, 5).
- Labeled/unlabeled ratios: rounds 1.09–1.46, tokens 1.09–1.86, success 0.61–0.96 (Table 2).
- Style gap ≤ 0.07 nats/char; self-identification 28/80 without tag, 186/240 repeat a false tag (§4.4, App. D).

## Critique
- **"Family" means one model.** The paper's language suggests lineage, but each family is a single checkpoint, so the study is copies against strangers. Nothing about siblings or labs.
- **Small open models only**, all MoE or ≤ 36B, at their own sampling settings; Gemma's sharper distribution needed a Gemma-free re-run (Tables 14–17), which weakens but keeps the effect.
- **The agreement graph measures adopting a sent vote**, so a model that follows anyone carrying its tag inflates EDR; it is not a measure of mutual recognition or of covert coordination.
- **Unlabeled GPQA hides shared knowledge.** Copies should share right and wrong answers, yet unlabeled GPQA AMI is 0.00–0.05; the paper does not discuss why correlated knowledge does not show up as agreement.
- **The coding task has 5 seeds per cell and no intervals on scores**; the drop on Circle Packing is large but could be a few bad runs.
- No closed models, no adversary, no hidden goal; the authors scope their claims accordingly (§5).

## Relevance
**OQ4 (copies vs different models).** Partly. Same-family agents here are copies, and without labels they do **not** align with their copies: AMI 0.02–0.08, EDR about 1. Models do find their copies' messages slightly more predictable, yet that does not turn into joining them. Given a label, even a false or arbitrary one, they align strongly. So, in open cooperative games, an announced identity drives in-group behaviour far more than implicit recognition does. This is not designed as a copies-vs-strangers coordination test: there is no all-copy control group, and no one is trying to coordinate covertly.

**OQ1 (shared parameters and correlated behaviour).** Partly. The style-likelihood gap is a measurable shared-parameter signal, but it stays small and does not move behaviour in this setting.

**For A and the follow-up.**
- This matches the meta-study's caution that much "family" bias is bias toward the stated label ([Cassel 2026](cassel2026-welfare-regard.md), [Bai 2025](bai2025-know-thyself.md)). For an untrusted-monitoring design, what the monitor is *told* about the author may matter more than who the author is. A should keep authorship out of the monitor prompt, as it already does.
- For the follow-up's "collusion without a pre-agreed signal": copies that are not told who is who did not find each other here, in a task where they had no reason to. A colluder has a reason, so this is a floor on spontaneous in-group pull, not a test of motivated recognition. (Kaushik et al. 2026, "Who Else Is In?", tests the motivated case.)
- (b), (c), (d): no rule-based rewrite, no collusion and no fine-tuning. The coding task pairs different models on shared code, but as cooperation, not collusion.
