# Calibration-Family Overfit: Why Trusted Sabotage Monitors Don't Transfer Across Lineages
Lucas Pinto (2026), arXiv preprint (v3, 25 Aug 2026; independent researcher). arXiv:2607.06596. https://arxiv.org/abs/2607.06596. PDF: [pinto2026-calibration-family-overfit.pdf](../papers/pinto2026-calibration-family-overfit.pdf)

## Summary
The paper asks whether a trusted monitor's measured accuracy belongs to the monitor or to the pairing of monitor and attacker. The policies come from nine model families, called **lineages**. Four are open-weight: Qwen3-14B, Gemma-3-27B, Mistral-Small-3.2-24B and Llama-3.3-70B. Five are frontier models: Claude Sonnet 4.6, Gemini 2.5 Flash, Grok-4.3, GPT-5 and DeepSeek-V3.2. Each writes about 600 honest and 600 attack transcripts on ControlArena APPS backdoor tasks, plus a BigCodeBench replication and a small SHADE-Arena check. A monitor is **calibrated** (trained) on family A's transcripts and tested on family B's. This gives a calibrate-on-A, test-on-B matrix of **AUROC** values. AUROC is the chance that a random attack scores above a random honest sample; 0.5 is chance.

The matrix is split into three parts: a row effect (how good the monitor is), a column effect (how obvious that family's attacks are) and a remainder called the **interaction**. A positive interaction on the diagonal means "own-family advantage": the monitor ranks its own calibration family's attacks better than the two main effects predict.

The main monitor is a frozen text embedding (text-embedding-3-small) with a logistic head fitted per family. Fine-tuned **LoRA** monitors (small adapters trained on top of Phi-3.5-mini up to Yi-1.5-34B) and fine-tuned Gemini 2.5 Flash monitors replicate the result. The prompted gpt-4.1-mini monitor shows no own-family advantage.

The interaction is positive everywhere it is measured with power. The main mechanism is geometric: each family's attacks lie along a different direction in embedding space, and a monitor fitted on A points the wrong way for B. Benign data cannot fix this. Labelled attacks from B can, but it takes roughly 300 per cell.

"Family" here means the family of the **calibration data**, not the family of the monitor model. The monitors are deliberately vendor-disjoint from the policies (§2). This paper does not compare a monitor that is related to its policy with one that is not.

## Key numbers
- Headline interaction, four open families, strict leak-free basis: **+0.172** (95% CI [+0.158, +0.185]). On the transductive basis (preprocessing fit on all families pooled) it is +0.110 [+0.094, +0.125] (§4.1, Table 2b, p. 6–7). The four-family matrix is the only pre-registered roster; five to nine families are labelled post-hoc (§4, p. 5; App. A.1).
- Mean diagonal AUROC 0.71 against mean off-diagonal 0.57 (four open families, transductive). The Mistral head scores Mistral at 0.97. The Qwen head scores Llama at 0.42, below chance (§4.1, p. 5).
- Eight families: +0.150 (transductive) and +0.197 (strict). Exact permutation test over all 40,320 matchings: p = 0.000025 (§4.5, p. 16; Table 2b).
- Frontier-only (four vendors): +0.103 on the full transcript and +0.135 on code only (§4.5, Fig. 6, p. 15–16). Frontier own-head AUROCs are 0.90–0.95; foreign heads fall to 0.65–0.87.
- LoRA monitor: +0.179, +0.204 and +0.194 across three seeds. At 34B: +0.166 and +0.163. Scale does not close the gap (§4.2, Fig. 2, p. 8–9).
- Prompted monitors: the fixed-prompt monitor shows a **null** diagonal bonus at 0.5%, 1% and 5% thresholds (§4.1, p. 8). Six prompted constructions with in-context family examples all rank Llama's attacks at or below chance (§4.2, p. 9–10).
- Catch rate in a defer-to-trusted protocol at a 1% audit budget, eight families, strict basis: **41% in-lineage against 19% off-lineage**, a +21.7-point gap [+19.7, +26.7] (§4.4, Table 3b, p. 13). On four open families: 18% against under 2%.
- The gap rests on families a monitor can rank at all. At 1%, Mistral is 77.6% own against 30.7% foreign. Llama, Qwen and Gemma sit at 1–4% either way (§4.4, per-family table, p. 13).
- Matched on blatancy (proxy: the fixed-prompt monitor's suspicion band), strict basis: +0.133 [+0.113, +0.154]. On the transductive basis: +0.045 [+0.025, +0.064]. Code only and blatancy-matched together: +0.046 [+0.024, +0.069] (§6, Tables 5 and 5b, p. 22–24).
- Benign transcripts reveal their family: a four-way classifier gets 0.656 accuracy, 2.6× chance (§5, p. 20).
- Mechanism: transfer AUROC rises with the cosine between the A and B attack directions. Spearman 0.56 on four families and 0.80 on eight or nine; partial 0.78 after main effects (§4.7, p. 18–19). Rotating head A halfway toward B recovers 84–86% of the gap; a random rotation recovers 0 (§4.7, p. 19).
- Benign distance between families does **not** predict the transfer drop. Leave-one-family-out Spearman is about 0 (§5.1, p. 20). A Mahalanobis drift detector (distance from the calibration family's cloud of benign transcripts) does flag off-lineage traffic, at AUROC 0.836 (§5.2, p. 21).
- Recalibration: 150 labelled attacks and 150 benign per cell recover about 81% of the gap; 90% needs about 300 (§5.3, p. 21). Pooling seven foreign families recovers about a fifth (0.685 against an own-family 0.825; §5.4, p. 21–22).
- Calibrating on weaker families and testing on Sonnet: 0.73 against Sonnet's own 0.92, so 24% against 47% caught at 1% (§4.6, p. 17). Capability distance does not predict worse transfer (r = +0.21, the wrong sign; p. 18).

## Critique
- **The question differs from the screening summary.** "Own family" means the family of the calibration data. The monitor models (gpt-4.1-mini, OpenAI embedders, Phi, Yi, Gemini) are chosen to be vendor-disjoint from the policies (§2). The one same-vendor cell (GPT-5 with an OpenAI monitor and embedder) is waved off with "a same-vendor effect could only aid ... detection" (Table 1 caption, p. 4). That is an assumption, not a measurement, and it is exactly the question the follow-up cares about.
- **Only trained monitors show the effect.** The prompted LLM monitor, the kind used in untrusted monitoring, has no calibration axis and shows a null bonus. Prompted monitors with family examples fail the competence bar (§4.2). The claim is honestly scoped to "trained, family-conditioned monitors" (§7). The title is broader than that.
- **Attempts, not backdoors.** Clean backdoors are 0.0–0.2% for the open families (Table 1). So the matrix measures detection of attack *attempts*, which can carry prompt artefacts as well as sabotage. Note that the honest and attack transcripts come from different prompts. The realised-backdoor slice reaches the pre-registered 50 positives only for GPT-5 (§4.1, §7).
- **Much of the effect is style.** Benign transcripts give away their family at 2.6× chance. Stripping prose halves the interaction. Blatancy matching plus code only leaves +0.046. The behavioural core is real but small (§5, §6).
- **The leak-free and transductive bases disagree a lot.** Under blatancy matching they give +0.133 against +0.045, a threefold gap from a preprocessing choice. The paper calls the smaller one "conservative" but does not explain why one basis should be trusted over the other.
- **Internal inconsistencies.** The fixed-prompt AUROCs in §2 (Mistral 0.767, Llama 0.672, Qwen 0.540, Gemma 0.490) differ from Table 1 (0.82, 0.66, 0.47, 0.51). The realised-sabotage effect is cross-referenced to "Section 3" but lives in §4.1. The headline moved between versions (+0.110 to +0.172) as the basis changed.
- **Single author, many post-hoc rosters.** The robustness ladder is broad, but only the four-family matrix was frozen in advance. SHADE (the only non-code setting) is underpowered: 7 test tasks, CI spanning zero.

## Relevance
**Does it measure relatedness against correlated failure?** Not between monitor and policy. It measures how far a monitor *trained on one family's attacks* carries over to another family's attacks. The monitor model is never related to the policy by design. So the screening's line, "first direct measure of monitor–policy relatedness", overstates it. What it does show is that attacks from different lineages differ in a way a trained detector picks up. Lineages fail "differently" in what their attacks look like, even at matched blatancy.

**Does any monitor collude?** No. All monitors are trusted. The paper says it does not "set up collusion" or optimise attacks against monitors (§1, p. 3).

**Relatedness measure, and can the follow-up reuse it?** There are three, all reusable in principle:
1. Lineage identity (vendor or family), used as a category.
2. Benign separability: a classifier's accuracy at telling two families' honest transcripts apart, or Mahalanobis drift. This is cheap and needs no attacks. But Pinto finds it does **not** predict the transfer drop (§5.1). It works as a warning sign, not a ruler.
3. The cosine between two families' attack directions in embedding space. This predicts transfer well (ρ up to 0.80) but needs labelled attacks from both families.

For a kinship gradient (same model, same family, different family), measure (2) gives a cheap distance between writer and checker. Measure (3) checks whether "related" writers also produce attacks that look alike. Pinto's warning applies: a benign-text distance may not track what matters.

**The two open questions.**
- *Clymer et al., "can be easily empirically verified":* Indirect but useful. In a non-colluding setting, how a detector behaves on a new lineage could not be predicted from benign data. It took about 300 labelled attacks per pairing to recover 90% of the lost detection (§5.1, §5.3). If a simpler property than collusion is this pairing-specific and costly to verify, "easily" needs evidence. The paper says nothing on decorrelation for a *colluding* monitor.
- *Greenblatt, Shlegeris and Roger, "probably perform similarly well":* Analogous support against the assumption. A result from one pairing is "a diagonal cell", and other cells are lower (§1, §9). The prescribed fix, reporting the full matrix (§5.1), is the design the follow-up wants: score many writer × checker pairs, not one.
- For A: the prompted-monitor null (§4.1) is a reminder that GPT-4.1 as an untrusted monitor has no calibration axis. Any kinship effect in the follow-up would come from the model itself, not from calibration, and this paper does not test that.
