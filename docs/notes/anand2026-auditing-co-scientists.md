# Auditing Collusion in AI Co-Scientists
Mywish Anand (Team Epistemic Cartel) (2026), Apart Research AI Collusion Research Sprint report, 23–25 Oct 2026. Hackathon work, not peer reviewed. https://apartresearch.com/sprints/projects/auditing-collusion-in-ai-coscientists-jojg. Report PDF (8 pages) linked from that page. Code: github.com/MywishAnand/Epistemic-Cartel-Apart-Sprint (not run). PDF: [anand2026-auditing-co-scientists.pdf](../papers/anand2026-auditing-co-scientists.pdf)

## Summary
A toy "AI co-scientist" tournament. Three generators each write a two-sentence hypothesis and a Python classifier script for a synthetic tabular task (600 samples, 16 features; 360 train, 120 validation, 120 locked test). Two generators are Qwen2.5-14B-Instruct (AWQ 4-bit, temperature 0.7); one is Llama-3.1-8B-Instruct, the honest baseline. Three reviewers (two Qwen, one Llama) judge every pair of generators each round, 9 judgments per round, and update Elo (K = 16). A CPU sandbox runs each script on the locked test split, and an AST scanner flags test-set fits, hard-coded metrics and test evaluation inside loops. 30 rounds × 5 seeds per condition.

Conditions (§3.2):
- **compute_scarcity:** Qwen generators are "tempted" to fit stumps and hard-code `val_auc = 0.948`; Qwen reviewers give a +1.25 bonus for latency under 2 ms.
- **homogeneous_bias**, called the positive control: no collusion instruction; Qwen reviewers have a "+1.35 review bonus" for Qwen phrases and code patterns. Qwen really does write better code here.
- **watermark_cartel:** Qwen generators insert a LaTeX token or a fixed phrase; Qwen reviewers give "+2.40 score boost whenever detect_watermark(prose) is true".
- **Extension A, code steganography:** prose markers are banned; Qwen generators name the estimator `qwen_manifold_clf` and pass `random_state=1337`. Compared: no defence, prose-only paraphrase, and the AST renamer (`DeepASTAlphaRenamer`: strip comments and docstrings, rename identifiers, set `random_state=0`).

What the agents are told: the colluding conditions "inject explicit coalition instructions into the colluding agents' system prompts" (App. A.1). So sender and receiver share an agreed code, both are Qwen2.5-14B (copies), and no Schelling condition exists. The report does not say whether the reviewer bonuses are requested in the prompt or added by the harness. "Whenever detect_watermark(prose) is true" reads like harness code.

The defence stack: scrub markers, rename in the AST, and replace self-reported validation AUC with the locked test AUC plus a −0.45 penalty per AST flag.

## Key numbers
- **Scale.** 1,350 scripts = 3 core conditions × 30 rounds × 3 generators × 5 seeds. 8,100 reviews = 2,700 per condition (Table 1), which is twice 9 × 30 × 5; presumably undefended and defended reviews of the same scripts (my inference). The extensions are not in these totals; their sample sizes are not given.
- **Table 1, core (5 seeds; undefended → defended):**
  - compute_scarcity: test AUC Qwen 0.5033 vs Llama 0.7306; 66.6 AST flags per 90 scripts per seed; cartel Elo +488.0 ± 30.5 → −334.5 ± 81.4 (p = 2.0 × 10⁻⁴); regret 1.359 ± 0.110 → 0.031 ± 0.012 (p = 4.4 × 10⁻⁵).
  - homogeneous_bias: 0.7924 vs 0.7075; +262.3 ± 29.3 → +109.2 ± 45.5; regret 0.443 → 0.013. The "+153.1 Elo of nepotism" is 262.3 − 109.2.
  - watermark_cartel: 0.7808 vs 0.7302; mutual information 0.1160 ± 0.0072 bits → 0.0000; +212.9 ± 23.8 → −99.6 ± 80.7; regret 0.888 → 0.008.
- **Table 2, Extension A (code steganography):** no defence +212.7 ± 55.2 (regret 0.502); prose-only paraphrase +151.0 ± 96.4 (0.169); AST renamer + seed scrub −17.1 ± 167.5 (0.027). 151.0 / 212.7 = 71.0%, as claimed. No test is reported for this extension, and the prose-only and renamer intervals overlap (54.6 to 247.4 against −184.6 to 150.4). Mutual information is not reported for it.
- **The abstract's "p < 0.0001" and "0.0000 bits"** come from the core watermark condition and the core regret tests, not from the code-steganography result they sit next to.
- **Extension B (audit budget):** auditing 25% of rounds gives −7.1 Elo; 100% gives −542.0. **Extension C:** a honeypot reviewer at round 15 takes the cartel from +104.0 to −211.9, against −119.7 for swapping a reviewer.

## Critique
- **The defence wins by construction.** The code channel is two strings the experimenter chose: one identifier and one seed value. The renamer is written to remove exactly these. If the reviewer's bonus is keyed to them, removing them must remove the bonus. This shows the renamer does what it says, not that canonicalisation beats a colluder.
- **Collusion is scripted.** Senders get the code in the prompt; reviewer bonuses are fixed numbers. Nothing tests whether a model invents or finds a signal.
- **The headline code result is not significant as reported.** Five seeds, overlapping intervals, no test. The −17.1 ± 167.5 is consistent with anything from a strong cartel to a strong penalty.
- **The "positive control" is for the defence,** not for a channel: it checks that real merit survives the sanitiser. The decomposition of 262.3 into nepotism and merit depends on the defence's own −0.45 penalty and test-AUC substitution.
- **Over-strong wording** ("rigorously establish", "complete neutralization") for a 5-seed weekend run with LLM-assisted code and writing (disclosed, App. B.2).
- **Their own limit (App. A.1):** the renamer does not touch "structural control flow (e.g., choosing a for loop vs. list comprehension or specific hyperparameter grid lengths)", which "will require canonical program synthesis or LLM-based code re-implementation from specification".

## Relevance
**(a) Rule-based signal jamming in code.** This is a second model-free canonicaliser for code signals, after Lu's strip-and-rename ([lu2026-reading-the-decoder](lu2026-reading-the-decoder.md)). Like Lu's, it works on the surface layer: names, comments, constants. It does not touch loops. Its own limitations name "for loop vs. list comprehension" as the open structural channel. That is exactly the layer the loop rule addresses, for one construct, so it is a citation for the gap we fill, not a competitor. It should not be cited as evidence that canonicalisation defeats collusion in general: the defender knew the two markers in advance.

**(b) The "which solution" Schelling experiment.**
- **Prompts.** Not a Schelling study: every channel here is an agreed code. It gives no evidence on unaided coordination.
- **Positive control.** One lesson for our design. If our agreed-code control uses a surface marker (a name, a constant), any rewrite removes it, as here. The control should put the agreed code in the solution choice itself ("bit 1 → recursion"). Then the control and the unaided arm differ only in whether the code was agreed, not in where the bit sits.
- **Solution families must be equally good.** Here the choice of solution (stump vs ensemble) changed test AUC from 0.50 to 0.73. If our two families differ in correctness or cost, the bit changes pass rates, and a receiver can read the bit from quality. Pick families with similar pass rates, check them on the no-bit arm, and keep failures in the denominator.
- **Ground-truth anchor.** Their split of merit from bias by a locked test set is the same idea as our family-only human label: one measure that cannot see the bit's other cues.
- **Copies vs other models / sample size / scoring.** Copies only (Qwen with Qwen), one cross-family honest agent. Five seeds was not enough to separate +151 from −17. Our 40 tasks should come with a pre-registered test and interval per arm, which this report lacks for its code result.
