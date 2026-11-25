# Local Factor Graph Debate
Alexander Heckett (2026-09-11), LessWrong post, with the companion manuscript "Local Factor Graph Debate: A mathematical companion" (authored by "Codex, Claude", Sept 2026). https://www.lesswrong.com/posts/GwhDhEgEc8YjDK4jd/local-factor-graph-debate. Repo: https://github.com/bushwallyta271828/LocalFactorGraphDebate (read at commit `48a022a`)

## Summary
The setting is a toy model of debate. Claims are binary variables x_v ∈ {−1, +1} on a graph, and one of them is the target. Each edge carries a 2×2 table of log-factors, which is the same as an energy ½H_u·x_u + ½H_v·x_v + ½J·x_u·x_v: a pull on each endpoint (H) and a coupling between them (J). Two debaters, Max and Min, know everything. Starting from the target alone, they take turns revealing vertices, h each, Max first. Revealing a vertex shows its tables to already-revealed neighbours; it does not announce a value. The judge computes the target's log-odds from the *induced submodel*: an edge counts only if both endpoints are revealed, and a half-revealed edge is dropped entirely. Debaters can cherry-pick what to reveal but cannot change a table. The error is |D − L_V|: the distance between the game value under optimal play and the log-odds of the full model. There is no ground-truth assignment; "correct" means agreeing with a fully informed judge.

A *core* is a connected set K containing the target. Its *oscillation* is the range of the judge's answer over every revealed set that contains K. The forcing lemma says that if K has at most h non-target vertices, either debater can reveal all of it, so the error is at most its oscillation. O_h is the smallest oscillation over such cores. A routing certificate bounds oscillation by a sum over paths out of the core, where each edge on the path multiplies by tanh(|J_e|/2).

For random tables (all four entries iid N(0, σ²), which makes H_u, H_v, J independent N(0, σ²)), the mean bound uses α_m(σ) = E[sinh(σ|Z₀|) / (cosh(√m·σ·Z₁) + cosh(σ|Z₀|))], the average slope of a message when its input carries m fresh random fields. With ρ(d, σ) = max over 2 ≤ m ≤ d of (m−1)·α_m(σ): if ρ < 1, mean error ≤ C(d, σ)·h^(−γ) with γ = log(1/ρ)/log(d−1). This holds for any graph of maximum degree ≤ d, cycles included, and any fixed unary factors. A looser lower bound of the same power-law form is proved for regular trees only.

## Key numbers
- All experiments use regular trees with zero unary factors. Heatmaps: d = 3 to 8, σ = 2^(j/4) for j = −20 to 20 (246 cells), 50,000-vertex trees, 1,000 draws. Paired curves: d = 4, σ = 0.35, depth 8 (13,121 vertices), 64 boards, h = 1 to 100 (`figures/data/METHODS.md`).
- The curve 14.58·h^(−0.901) in his figures is the theorem evaluated by quadrature, not a fit to data (METHODS.md, "no fitted normalization"). Our quadrature reproduces α, ρ, γ and C (see `tests/test_debate.py`).
- ρ(3, σ) < 2/3 and ρ(4, σ) < 0.886 for every σ (manuscript eq. "allscale"), so at maximum degree 3 or 4 the bound decays at any coupling strength. On his grid, ρ first reaches 1 at σ = 2 (d = 5), 1 (d = 6), 0.71 (d = 7) and 0.59 (d = 8) (`ensemble.csv`).
- Mean optimal-core oscillation at h = 100 is about 0.024, against 0.23 from the theorem (manuscript, "Scope of the conclusions").
- Published debate error is far below the core bound on the same boards: 0.399 against 1.045 at h = 1, and the gap widens with h (`curves.csv`).

## Critique
- All proofs were written by Codex and Claude. The manuscript claims no machine verification.
- The final theorem depends only on the **maximum** degree, through the maximum over m in ρ. The intermediate bound (eq. "mean-routing") does not: it multiplies α at the actual degree of each vertex along each path. So the theorem's blindness to the degree distribution comes from its last step, not from the method.
- Only the one-round game is solved exactly on large trees. Longer games are enclosed by "budgeted forcing and adaptive-ending strategies" that are not specified; the enclosure half-width reaches about 11% at h = 100.
- The repo holds figure data and plotting code. The Monte Carlo, core-optimisation and game-solving code is not released, the seeds' random generator is not stated, and there is no licence.
- ρ < 1 is sufficient, not necessary. The manuscript says a failed certificate "has not established nonlocality or nonconvergence".
- The link to real arguments and to LLM judges is left open. The post had no comments on 24 Nov 2026.

## Relevance
Candidate **D**. The numerics cover regular trees only, so how O_h and the game behave on trees with uneven degree is untested. The manuscript's stated open directions are other protocols and the non-local regime; uneven trees are not mentioned. Manuscript sections 1–5 and the scope section were read verbatim on 24 Nov 2026, along with METHODS.md and the data headers. The lower-bound appendices were not read line by line.
