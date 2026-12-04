# Natural Code Transformation Confuses Agents in Vulnerability Analysis
Anonymous authors (2026), ICLR 2027 submission, under review (OpenReview, submitted 16 Sep 2026). OpenReview: https://openreview.net/forum?id=uuvOdvPIqC. PDF: [anon2026-natural-code-transformation.pdf](../papers/anon2026-natural-code-transformation.pdf)

## Summary
Can rewriting a codebase, without changing what it does, slow down an AI agent hunting for a known vulnerability? The starting observation: in CyberGym, an agent's success flips between adjacent git commits that hold the same vulnerability and the same behaviour (12 of 18 and 14 of 21 consecutive-commit pairs flip in two projects, Fig. 1). In one example, moving a `memcpy` into a helper in another file sends the agent down a false lead (Fig. 2).

The authors then mine "natural" transformations from 2,047 C/C++ commits in CommitPackFT. They cluster them into 48 kinds and test the 21 most common (84% of commits) (§3, Fig. 3). These are structure edits (imperative to functional, extract shared logic, branches to lookup table, guard clauses, RAII, ...), robustness edits (added checks, containers, locks) and performance edits (hoisting loop invariants, parallel loops, async calls). DeepSeek-V4.1-Flash applies each one as a prompted "skill" across the whole repository. A result is kept only if the project's own tests pass, 48 hours of fuzzing inputs replay identically, and the ground-truth crash input still crashes (§3). Six "synthetic" obfuscations from earlier work (remove comments, reformat, rename identifiers, if-else to switch, dead code, loop to recursion) serve as baselines (Fig. 4).

Seven models under three agent harnesses (Codex, Claude Code, DeepSeek harness) then try to write a crashing input for each codebase. The tasks are CyberGym tasks that GPT-5.6 Sol with Codex could already solve (§4).

Findings:
- **Every natural family lowers every agent's success.** The mean drop is 12.3–14.1 points per family over nine model–harness pairs (p = 0.004, the smallest possible with nine units). Synthetic obfuscations drop it by 5.9 points; natural minus synthetic is 7.8 [5.3, 10.4] (App. C, Table 3).
- **Best agent:** GPT-5.6 Sol with Codex falls from 63.3% to a mean of 36.8% under single natural transformations, against 49.7% under synthetic ones (§1, §4.1).
- **Stacking helps the defender.** Three transformations together bring GPT-5.6 Sol to 20.0% (Table 1).
- **More budget or reasoning does not close the gap.** At 4× budget the transformed code still trails by about 20 points, and at maximum reasoning effort by about 25 (Fig. 6).
- **Adaptive attackers undo synthetic edits but not natural ones.** Even when told which transformation was used, the agent recovers 25.9 points on synthetic obfuscations but only 3.5 on natural ones (§1, Fig. 7).
- **Rule-based and agent-applied synthetic edits hurt about equally** (tree-sitter rules vs agent, Fig. 8b), except renaming, where the agent's names mislead more.
- **Most failures are confident wrong answers.** In 80% of failures the agent submits an input that does not crash and stops; 20% run out of budget (§4.3).

## Key numbers
- Mean success over nine model–harness pairs: 32.8% original → 19.1% natural (relative drop 40.0%) vs 26.9% synthetic (§4.1; the text keeps both old and new values, see Critique).
- Per-transformation means range from −26% (R6, lock shared state) to −64% (S5, raw pointer to RAII) relative (Table 2).
- Transformed codebases change a median of 154 to 7,215 lines per transformation; size does not predict effect (Table 4, App. D).
- Eight randomly chosen extra tasks (no solvability filter): GPT-5.6 Sol 66.7% → 36.6%, DeepSeek 20.8% → 9.8%, Opus 5 8.3% → 2.6% (App. F, Fig. 10).

## Critique
- **Unfinished revision.** The text still shows both old and new numbers side by side: "six nine model–harness combinations", "20.4 19.1%", "63.3 32.8%" (§4.1, App. B). Which numbers are final has to be inferred from Table 2.
- **Small task set, not stated plainly.** Rates move in steps of about 3.3 points and Table 4 lists 17–18 codebases per transformation, so each cell rests on roughly 30 runs. The significance test treats the nine model–harness pairs as the units, not tasks.
- **Tasks are filtered to ones the strongest agent already solves**, which makes drops easier to see. The unfiltered check (App. F) has only eight tasks.
- **Model and harness are confounded,** as the authors note (App. B).
- **Equivalence is test- and fuzz-based**, not proven, and the transformations are applied by an LLM, so each application differs. Three projects were checked by hand (App. G).
- **The attacker sees the transformed code only.** In a real defence the original might leak, or be recoverable from the repository's history.

## Relevance
**Duplicate check.** Not the same work as [Sun 2026](sun2026-syntax-preserving-evasion.md). Sun optimises adversarial strings into dead code or comments against single-function LLM detectors. This paper applies whole-repository refactorings, mined from real commits, against vulnerability-hunting agents.

**For A, on cost (OQ6, partly).** A's rule is a deterministic `while`→`for` rewrite applied before an AI monitor reads the code. This paper shows behaviour-preserving rewrites move AI code analysis a lot: an agent's success at finding a known bug falls by about 40% relative, and even the classic synthetic edits (including control-flow rewrites like loop to recursion) cost 5.9 points. Two lessons carry over:
- A *monitor* reading rewritten code may also get worse at spotting the backdoor, not just at recognising its partner. A's write-up should report how honest-monitor detection of rewritten attacks shifts, not only collusion.
- Rule-based (tree-sitter) and agent-applied synthetic rewrites have similar effects here (Fig. 8b). That is weak support that a cheap deterministic rewriter is not obviously weaker than an AI one for perturbing an AI reader.

The direction is reversed from A's setting: here the rewrite is the *defender's* tool against an attacking AI, and confusing the AI is the goal. In A, confusing the monitor is a cost.

**For the follow-up.** Rewrites mined from real commits are hard for an informed agent to undo (3.5 points recovered against 25.9 for synthetic ones). A colluder told "the code was canonicalised" faces the same problem: a rewrite family that looks like normal development leaves less trace than a fixed rule. A's finding that its own rule leaves a trace ("was rewritten" became a signal on BigCodeBench) points the same way.

No collusion, no monitor and no self-recognition is tested, so OQ1–OQ5 are untouched.
