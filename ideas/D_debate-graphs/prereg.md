# D: predictions and decision rules, written before the hub runs

Written 24 Nov 2026, after the solver passed its brute-force tests and while the reproduction run was still in progress, before any tree with a hub was simulated. Definitions follow Heckett's manuscript (commit `48a022a`) and are implemented in [`src/sprint/debate.py`](../../src/sprint/debate.py).

## What is measured

- **O_h**, the optimal-core bound: the smallest spread of the judge's answer that a debater can guarantee by revealing a connected set of h facts around the claim. Heckett proves debate error ≤ O_h on every board.
- **Exact debate error** |D − L_V|, where it is computable: one round (h = 1) on the full trees, and h ≤ 3 on 17–33-vertex trees.
- Tables: every edge has independent N(0, σ²) fields and coupling, no unary factors, as in Heckett's experiments.

## Predictions computed on paper first

Three predictors, none of which needs a simulation:

- **P0**, Heckett's theorem: exponent γ from the *maximum* degree.
- **P1**, the classical substitute: the same argument with the offspring law of a random tree, γ₁ = log(1/E[k·α_{k+1}]) / log E[k]. This is what Lyons's branching-number results lead one to expect.
- **P2**, Heckett's degree-aware intermediate bound (his eq. "mean-routing"), evaluated for ball-shaped cores on each actual tree.

| σ | Tree | P0 | P1 |
|---|---|---|---|
| 0.35 | regular degree 4 | 0.901 | 0.901 |
| 0.35 | regular degree 8 | 0.114 | 0.114 |
| 0.35 | 2 children w.p. 0.8, 7 w.p. 0.2 (mean 3, max degree 8) | 0.114 | 0.923 |
| 0.35 | 1 + Binomial(6, ⅓) children (mean 3, max degree 8) | 0.114 | 0.909 |
| 0.35 | 2 children w.p. 0.98, 7 w.p. 0.02 (mean 2.1, max degree 8) | 0.114 | 1.794 |
| 1.0 | regular degree 4 | 0.336 | 0.336 |
| 1.0 | regular degree 8 | none (ρ = 1.30) | none |
| 1.0 | 2 w.p. 0.8, 7 w.p. 0.2 | none | 0.382 |
| 1.0 | 1 + Binomial(6, ⅓) | none | 0.355 |

That P1 beats P0 on uneven trees is expected and is **not** counted as a finding. Only departures from P1 and P2 are.

For one planted degree-8 hub in a regular degree-4 tree, P2 predicts that ball-shaped cores of the same radius have a bound 2.0× (hub at the claim itself), 1.29× (one step away), 1.10× (two steps) and 1.01× (four steps) the no-hub value, and need more budget on top. At matched budget this is roughly 3.3–3.6×, 1.4–1.6×, 1.1–1.2× and 1.0×. The exact matched-budget values are computed by `experiments/02_hub.py` from `ball_bound`. One hub does not change the branching number, so the long-run exponent should be unchanged: the ratio should level off at a constant, not grow.

The approved plan used "ratio ≥ 1.3 at h = 64" as the bar for an interesting result. That bar is replaced here, before any hub data, because P2 itself already predicts about 1.3 for a hub one step away. The bar is now P2.

## Reproduction (run first; nothing else counts unless it passes)

Pass requires all of:
- α₁, ρ, γ within 1e-4 of every row of `ensemble.csv`, and the bound curve within 1e-4 relative.
- Mean O_h for degree 4, σ = 0.35, depth 8 within 2 combined standard errors of `curves.cores.csv` at no fewer than 6 of h ∈ {1, 2, 5, 10, 20, 50, 100}. Seeds cannot be matched, so the comparison is statistical.
- The budget where the sample mean of O_h first reaches 0.1, for degree 4, σ = 0.3536 on a 50,000-vertex tree, inside Heckett's own 95% range [25, 27].

The planning prototype came out about 1.4 standard errors below his h = 1 value. If the full run is low at every budget by more than chance allows, that is a failed reproduction, and the next step is to write to Heckett, not to run hubs.

## Kill test: one planted hub

- Base: regular degree-4 tree of depth 8 (13,121 vertices), σ = 0.35.
- Treatment: the same tree with one vertex at distance r ∈ {0, 1, 2, 4} from the claim raised to degree 8. The four added branches continue as regular subtrees to depth 8. Shared edges keep the same tables, so every comparison is paired.
- 256 boards. Primary outcome: ratio of mean O_h, hub over base, at h ∈ {10, 30, 64}, with a 95% bootstrap interval over boards.
- Secondary: exact one-round debate error on the same boards; exact debate error for h ∈ {1, 2, 3} on depth-2 versions of the same pairs (17 vs 21–33 vertices), 200 boards, at σ = 0.35 and σ = 1.

| Outcome | Definition | What I do |
|---|---|---|
| Reproduction failed | criteria above not met | stop, write to Heckett, report |
| Null | for r ≥ 1 the ratio interval contains 1 at h = 30 and h = 64 | stop D, short report |
| Classical | ratios above 1, falling with r, at or below P2's matched-budget ratio, levelling off with h; exact games move the same way | report as confirmation, not discovery |
| Interesting | any of: ratio above P2; ratio below 1 (a hub helps); ratio still rising between h = 30 and h = 64; exact debate error moves the opposite way to O_h, or does not move where O_h does | Stage 2 with this as the lead question |

## Stage 2 families (only if the kill test is not null)

- 512 boards per family (32 trees × 16 tables), claim vertex with 4 neighbours in every family, depth 8, σ ∈ {0.35, 1.0}, h ≤ 64.
- Matched mean offspring 3: regular-4; spike (2 w.p. 0.8, 7 w.p. 0.2); 1 + Binomial(6, ⅓).
- Matched maximum degree 8: regular-8; spike p = 0.2; spike p = 0.02.
- Primary: ratio of mean O_h to regular-4 at h ∈ {10, 30, 64}. Secondary: log–log slope on the fixed windows [8, 32] and [16, 64], bootstrap by tree, against P0 and P1. Means and medians both reported.
- Interesting = matched-mean families differ from each other by more than their intervals (unevenness matters beyond the mean), or slopes miss P1 by more than 0.05 with intervals excluding P1. Otherwise classical.

## Known weak points, fixed in advance

- Heckett's own core curve is not a clean power law over this range (local slope 0.90 at h 10–20, 1.06 at h 50–100). Slopes are secondary for that reason.
- Depth 8 is finite. I report how much of each optimal core sits at the deepest level; if it is more than a few percent, the large-h points are flagged.
- Game values beyond one round on large trees are not computed. Heckett's published values there are numerical enclosures from an unspecified strategy family, which I do not try to reproduce.
- Published data already show debate error 2.6× to 23× below O_h. So O_h moving does not by itself show that debate outcomes move. That is why the exact small games are in the kill test.

## Amendments (24 Nov 2026, after the commit of this file)

This section was written after the Stage 2 results existed. It records the departures; it cannot prove when they were decided, because the Stage 2 script was not committed before it ran.

Stage 2, decided before its results existed (all three are in `experiments/03_families.py` as it was run):

- 256 boards per family (32 trees × 8 tables) instead of 512, to fit the run into one evening.
- Depth set per family instead of 8 throughout: 5 for regular-8, 8 for regular-4, binomial and spike-0.2, 12 for spike-0.02, so that each tree has roughly 10 to 30 thousand vertices.
- Depth check done by recomputing O_h with the deepest level removed, instead of reporting the share of each optimal core at the deepest level.

After seeing the Stage 2 results:

- `experiments/04_near_claim.py` (P2 evaluated on every Stage 2 tree; spike-0.2 trees grouped by the number of hubs among the claim's neighbours) is exploratory and was not planned.
- The Stage 2 rule "slopes miss P1 by more than 0.05" was badly posed. P1 is the exponent of an upper bound, so it is a floor on the decay rate, not a forecast. The rule fires on the regular tree itself. It is reported as fired and discounted for that reason.
- The Stage 1 rules that fired literally (ratio above P2, ratio still rising between h = 30 and 64, game not moving at r = 1, h = 1) are discussed in notebook 2 and in the report's section 6.
