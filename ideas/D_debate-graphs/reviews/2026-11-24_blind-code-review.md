# Blind code review of the solver

An independent review by a separate AI agent that did not see the author's conclusions. Archived as received. It ran on 24 Nov, before the results of the hub experiment were looked at, and was not shown any results. It found no bug in the solver. Of its risks: the sign of `slope()` in `experiments/03_families.py` was fixed before that script ran; the others are listed in the report's limits. The reviewer's own reference scripts are in `blind-code-review-scripts/`; their paths point at a temporary folder and would need adjusting to rerun.

## The brief the reviewer was given

> Independent correctness review. You are checking whether a Python solver faithfully implements the definitions in a mathematical manuscript. Be adversarial: assume there is a bug and try to find it. Do NOT edit any files in the repo; do not read anything under ideas/D_debate-graphs/data/ or results/ (experiment outputs — the review must be blind to them). You may write and run throwaway scripts in <scratch>/review/ (create it). Run Python with `cd . && uv run python <script>`. Note: other heavy jobs are using the CPU; keep your tests small (trees <= 15 vertices for brute force).
> 
> Code under review: src/sprint/debate.py (and its tests in tests/test_debate.py, and the experiment scripts experiments/01_reproduce.py, 02_hub.py, 03_families.py which use it).
> 
> Specification: the manuscript at <scratch>/heckett/manuscript.tex (Heckett, "Local Factor Graph Debate"); read sections "Problem formulation", "Cores and oscillation", "Factor-specific debate bounds", "Ensemble bounds" (roughly lines 93–620). Also METHODS.md in the same folder.
> 
> Check specifically, and write your own independent brute-force oracles rather than trusting the existing tests (the existing oracles were written by the same author as the solver, so shared misunderstandings are the risk):
> 1. `logodds`: induced submodel exactly as eq. (model)/(logit): only edges with both endpoints in S, energy convention ½H_u x_u + ½H_v x_v + ½J x_u x_v (eq. contrast), message eq. (message). Derive the message formula yourself from the raw 2x2 table rather than assuming it. Is drawing Hp, Hc, J as three independent N(0,σ²) really equivalent to four iid N(0,σ²) table entries (check the contrasts' variances with the ½ factors in the manuscript's definitions of H and J)?
> 2. `interval` / `_free`: is the claimed min/max over ALL supersets S ⊇ K (including disconnected ones) exactly achieved by the interval recursion? In particular: for a vertex not in K, is "absent (0) or present with extreme child inputs" sufficient — could an interior value of the child input give a more extreme message (monotonicity of r_j in x for both signs of j)? Can the extremes of different children be realised simultaneously?
> 3. `optimal_cores`: is the Pareto pruning (keep inclusion-minimal intervals) lossless for all three outputs O, A, B? Is the budget accounting right (core with k NON-target vertices; cap = h − level[p]; "at most" vs "exactly")? Does it handle vertices deeper than h, trees not in BFS order (the hub trees append vertices at the end: parent[v] < v still holds but levels are not monotone in index), and the numpy fast path `_sum_pruned` identically to the pure-Python path (ties, equal intervals)? Test on random non-BFS-ordered trees with brute force over all connected K, with budgets where the cap binds and where frontiers get large enough to hit the numpy path (you can temporarily lower the threshold by monkeypatching or by calling `_sum_pruned` directly against a naive implementation).
> 4. `game_value`: Max first, alternating, h each, payoff final L_S, target pre-revealed, no connectivity constraint. Check the `radius` restriction argument (ball of radius 2h plus 2h pass moves is exact) with an independent test, including a case where passing is the optimal move.
> 5. `alpha`, `g`, `rho`, `gamma`, `C`: formulas vs. manuscript eqs. (alpha), (rho), theorem thm:upper. Check alpha by an independent method (e.g. Monte Carlo with 2e6 samples, or scipy if available — it may not be installed; do not install anything).
> 6. `gamma_offspring` and `ball_bound`: these are NOT from the manuscript verbatim; they are the reviewer-facing "predictors". ball_bound claims to evaluate eq. (mean-routing)/(mean-recursion) for the routing "all paths inside the ball of radius R" on a given tree. Check m(P) (number of incident NON-gate edges at a state: arrival edge + children inside the routing) and the gate count b_P at the boundary, and the root treatment, against the text around eq. (mean-recursion). Is `alpha(kids+1)` right for interior states and `alpha(1)·kids·g` right for boundary states? Is there an off-by-one in which radius the returned budget h refers to?
> 7. Experiment scripts: any statistical or indexing mistake — e.g. in 02_hub.py `paired_boards` (are tables really shared on shared edges? is the hub vertex really at distance r and of degree 8, for r=0 too?), `ratio_ci`, `p2_matched`; in 03_families.py the bootstrap (resampling trees), the offspring laws, the `slope` function, `depth_check` (is the depth-8 tree really the prefix of the depth-9 one with the same tables?); in 01_reproduce.py the 50,000-vertex truncation (does a BFS-truncated prefix remain a valid tree for the solver, and does it match METHODS.md "breadth-first regular degree-d tree stopped at 50,000 vertices"?).
> 
> Report format (under 500 words): a list of findings, each tagged BUG (wrong results), RISK (could matter, unproven), or OK (checked, with how you checked it). For each BUG give a minimal reproducing input and the correct value. Say explicitly which of the 7 items you could not check and why.

## The reviewer's report

## Independent review of `src/sprint/debate.py` and experiments 01–03

No BUG found. Every solver function matched an independently written oracle to about 1e-13. Three RISKs sit in the experiment scripts. Results and data folders were not read.

**1. `logodds` — OK.** I re-derived the message from the raw 2-state sum and it matches eq. (message). On 45 random trees (n = 9–13, σ ∈ {0.35, 1, 3}) I drew four iid table entries, formed the contrasts by the manuscript formulas, and summed raw tables over all assignments for every S; max deviation 1.6e-13. The contrast covariance from 4e5 tables is σ²·I to 3 decimals, so three independent N(0,σ²) draws are equivalent.

**2. `interval` / `_free` — OK.** Checked against min/max over all supersets, disconnected ones included, for every connected K on the same 45 trees (1.6e-13). r_j is monotone in x with the sign of j (checked numerically against sinh j/(cosh x+cosh j)), so endpoints suffice. Children's extremes are simultaneously realisable because subtrees are disjoint.

**3. `optimal_cores` — OK.**
- O, A, B match brute force over all connected K ("at most k") on those trees, with h from 0 to n+1 (cap binding, deeper than h, h beyond tree size), `level` passed and omitted.
- They also match an independent core enumeration on 45–206-vertex trees including hub trees (non-monotone levels), to 2e-15.
- `_prune` and `_sum_pruned` equal a naive Pareto filter on 3000 cases with integer ties and duplicates.
- A numpy-only variant, a Python-only variant and the default agree exactly. On regular(4,8) at h=64 the default made about 370k numpy-branch calls and differed from Python-only by 0.0.

**4. `game_value` — OK.** My own minimax on raw-table log-odds matches the full and radius-restricted versions on 80 boards (h=1 with radius 2, h=2 with radius 4), max 9e-16. Passing was strictly optimal for Max on 5 of the 40 h=1 boards. Radius 1 at h=1 does differ, so the test has teeth.

**5. Constants — OK.** `alpha` agrees with 2e6-sample Monte Carlo within 1 SE and with a fine trapezoid to 6e-7, for σ from 0.031 to 32 and m from 1 to 8, and approaches (2/π)arctan(1/√m). `g` matches the Monte Carlo mean reach. `rho`, `gamma`, `C` recomputed by hand give 0.9013297 and 14.57957.

**6. Predictors — OK.**
- `ball_bound` equals my per-gate path-product enumeration of eq. (mean-routing) on 20 random trees (4e-16) and the closed form d·g·q·α₁(qα_d)^(R−1) on regular-4.
- h is the ball size minus 1, so no off-by-one.
- The prereg hub ratios reproduce: 2.0, 1.29, 1.10, 1.01 at equal radius, and matched-budget values within the stated ranges.
- `gamma_offspring` matches a hand calculation.

**7. Experiment scripts.**
- OK: the hub is at level r with degree 8 for r = 0, 1, 2, 4, all other degrees ≤ 4, and shared edges carry identical tables.
- OK: the `depth_check` depth-8 tree is the exact prefix of the depth-9 one.
- OK: empirical offspring laws match, and `ratio_ci` and the tree-level bootstrap index correctly.
- RISK (negligible): the 50,000-vertex tree in 01 fills the last shell left-packed (first 3,545 of 26,244 level-9 parents). METHODS says Heckett selects final-shell vertices uniformly. A proxy with the shell at depth 6 moved mean O_h by under 0.06%.
- RISK: `slope()` in 03 returns d log O / d log h, which is negative (−0.9 for h^−0.9), while P0 and P1 are +γ. Any "slope vs P1" comparison downstream must flip the sign.
- RISK (minor): `ours_first_h = argmax(mean <= 0.1)` in 01 silently returns 0 if the mean never crosses by h=32.
- Note: tables in 03 `work` and `depth_check` and in 02 `small` use the same seed for both σ, so the σ = 0.35 and σ = 1.0 results are scaled copies, not independent samples.

**Not checked.**
- The CSV row indexing in 01 (`pub[h-1]`, `rows("curves.csv")[0]`, `cell["h_upper"]`), because it needs `results/heckett`, which was off-limits.
- A full 50,000-vertex board, because of CPU load.
- Anything downstream of the JSON outputs.

Scripts are t1–t5 in `<scratch>/review/`.
