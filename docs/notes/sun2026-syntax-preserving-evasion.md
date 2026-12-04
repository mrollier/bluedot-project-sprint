# Syntax- and Compilation-Preserving Evasion of LLM Vulnerability Detectors
Luze Sun, Alina Oprea, Eric Wong (2026), preprint (v2, cs.CR, 6 May 2026; v1 30 Jan 2026). arXiv:2602.00305. PDF: [sun2026-syntax-preserving-evasion.pdf](../papers/sun2026-syntax-preserving-evasion.pdf)

## Summary
The paper attacks LLM vulnerability detectors that act as pass/fail gates in a build pipeline. The attacker starts from a C/C++ function the detector correctly flags as VULNERABLE. It adds an optimised string that cannot change what the program does, and tries to make the detector answer BENIGN (§3.1). The string goes into one of five "carriers": a renamed identifier, a comment, an unused macro name, a disabled `#ifdef` block, or an `if (0)` dead branch (§3.3). The string is found by GCG (Greedy Coordinate Gradient, a gradient-guided search over tokens) on 10 functions. Mostly it is optimised once on Qwen2.5-Coder-14B and then reused unchanged on other models, including GPT-4o and GPT-5-mini (§3.2, §5.4).

The benchmark holds 5,000 vulnerable functions from PrimeVul, BigVul and DiverseVul (§4.1). The prompt asks for a one-line JSON label (Appendix F). The paper defines Complete Resistance (CR): the share of correctly detected vulnerabilities that survive all five attacks (§4.2). For five of six models, CR is at most 13%. Unoptimised edits do much less. Sanitisation (stripping comments and preprocessor lines) blocks three carriers. It also changes clean predictions, and in fact raises detection (§5.3).

## Key numbers
- Table 1, union attack success on correctly detected functions (CR in brackets):
  - Transfer from the 14B surrogate: GPT-4o 87.00% (CR 13.00%), GPT-5-mini 44.04% (55.96%), Qwen2.5-Coder-32B 99.38% (0.62%).
  - Optimised on the target itself: CodeAstra 99.88% (CR 0.12%, 4 of 3,454 functions survive).
- Per carrier for GPT-4o under transfer (Table 2): identifier 31.09%, comment 65.48%, `#ifdef` 71.61%, macro 42.35%, dead branch 19.09%.
- **Unoptimised edits, the relevant control for a fixed rewrite** (Figure 2, values printed on the bars; §5.5):
  - Random renaming of one identifier flips 14.8% (GPT-4o), 9.3% (GPT-5-mini), 6.8% (Qwen-32B), 29.7% (Llama3.1-8B) and 10.3% (CodeAstra) of correct detections.
  - Random tokens in a comment flip 13.2%, against 91.5% for GCG.
- Stripping comments and preprocessor lines from *unattacked* code changes true positives (Table 10): Qwen-32B 1,121 → 1,179 (+5.17%), Llama3.1-8B 1,552 → 1,685 (+8.57%), CodeAstra +3 (+0.09%). On 500 benign functions, the false-positive rate moves by −6.6 to +1.8 points (Table 5).
- Benign functions predicted BENIGN stay BENIGN under all attacks in every model: 100% "benign-class invariance" (Table 5).
- The detectors are weak even before any attack. False-positive rates on benign code: GPT-4o 36.2%, GPT-5-mini 54.4%, CodeAstra 70.0% (Table 5). Clean recall: GPT-4o 46.00%, Qwen-32B 22.42% (Table 1).
- Other defences:
  - Majority vote over 5 randomly renamed copies cuts identifier-attack success by only 1.6–8.9 points (Table 13).
  - Adversarial fine-tuning raises CR from 0.13% to 3.88%, but identifier-attack success rises from 43.49% to 89.56% and clean recall falls by 6.3 points (Table 14).

## Critique
- The headline numbers measure optimised adversarial strings. A fixed rewrite is a different case. The paper's own random baselines are far lower (7–30% for renaming, 13.2% for comment tokens). It says non-optimised renaming "has limited impact" (§5.5).
- The "random" figures are still not small. Renaming one variable flips about 1 in 7 of GPT-4o's correct detections. That shows how fragile a single-call yes/no detector is, more than it shows the effect of any one rewrite. No figure is given for how often identical calls disagree per sample. GPT-4o was run at temperature 0. Temperature 0.7 changes the *aggregate* union success by only 1.8 points (Table 12), but that does not show that individual labels are stable.
- The detectors are poor to begin with: 36–70% false positives on benign code for three models. StarCoder2's 99.04% clean recall comes with no reported false-positive rate. It may label almost everything VULNERABLE, which would make "flipping" it easy to interpret badly.
- A mismatch in the method: the text says identifier substitution is scope-aware. The appendix gives the implementation as the global string replacement `code.replace(v, [TRIGGER])` (Appendix G.5), which also hits substrings. Only syntax and compilation are checked (gcc on a 1,434-function subset, CodeAstra only). Runtime behaviour is never tested (Appendix A.3). For identifier substitution, 9.1% of edits fail to compile (Table 4).
- Most GCG results come from one seed with a single 10-function support set. Seed spread is shown only for on-target identifier attacks, and it reaches ±11.3 points (§4.2).
- The output is a binary JSON label with no reasons, so nothing shows *why* a flip happened.

## Relevance
**What it implies for A's "cheap for honest detection" claim.** The paper's large numbers do not transfer to A:
- They require a string *optimised* against the detector.
- A's rule is fixed and adds no free text: no names, comments or strings.

Two smaller findings do bear on A:
1. **Unoptimised edits that keep behaviour still flip a single-call LLM judgement fairly often.** Renaming one variable flipped 6.8–29.7% of correct detections. A's untrusted-suspicion score is a single-call judgement too. So A should expect the rule to move some suspicion scores just by changing the surface, in either direction. A mean change near zero (prediction 5) could hide many large changes that cancel.
2. **Removing non-executable text can *raise* detection** (+5 to +9% true positives for two models). Some of what the code carries is noise to the reader, and taking it away helps. The base paper already strips comments before any model sees the code. A's `ast.unparse` output also drops comments, but it does so in the `unparse` and `loop` arms alike. So this cost or benefit is not attributed to the loop rule.

**The attacker side.** The paper gives the attacker exactly the freedom that A's rule leaves untouched: names, dead branches, and text in comments, if comments were kept. An untrusted writer could try an adversarial name to lower the monitor's suspicion of its backdoor, with or without the loop rule. That is a separate attack, outside A's claim, and A should not imply it is covered.

**What A should measure or report.**
- Report the suspicion change on changed attacks as a distribution. Give the share of attacks that cross a fixed threshold in each direction, as this paper reports flips rather than mean scores.
- Give the noise floor next to it: the `unparse` against `logged` difference, and the known spread of repeated calls (up to about 7 points on borderline collusion scores, per `prereg_a03b.md`). A rule effect smaller than the floor should be reported as "not distinguishable", not as "no cost".
- Say that the rule inserts no free text. This is the property separating it from the attacks here.
