# Hardening JavaScript Programs against LLM-Based Vulnerability Detection
Zhenhao Tian, Jintong Yu, Jingwei Feng, Jianwei Zhuge, Penghui Li (2026), preprint (v1, cs.CR, 19 Nov 2026). arXiv:2611.25718. PDF: [tian2026-antiagent-hardening-js.pdf](../papers/tian2026-antiagent-hardening-js.pdf)

## Summary
ANTIAGENT is a defence for developers who ship JavaScript as source code. Before release, it rewrites a program so that AI coding agents find fewer of its vulnerabilities, while the program behaves the same. A search step resembling fuzzing has an LLM mutate 40 corpus programs (from SecBench.js) with known vulnerabilities, 300 iterations each. It keeps the versions on which a detection agent (Claude Code CLI with GLM-5.3) misses or misdescribes the bug, and turns those edits into fixed rewrite rules over the program's syntax tree (§4.1–4.2). After manual filtering, 13 rule families with 111 rules remain (§4.2.2). To protect a new program, an LLM chooses which rule to apply at each matching site but writes no code itself. A final pass renames identifiers in key functions (§4.3).

The rules are designed to mislead. Examples are fake sanitisation (clean a copy of the input, then use the original), sanitisation that is undone straight after, decoy code, false claims about the code, chat-template text, and branches that lead away from the bug (§6.7, Table 5). The evaluation uses 40 real applications (about 37K lines each) with one vulnerability each, all disclosed after the models' release dates (§6.1). Four agents detect 52.0–60.7% fewer vulnerabilities than on the unprotected code. All 10,062 project tests still pass, all 40 proof-of-concept exploits (PoCs) still trigger, and 20,000 differential-test inputs show no disagreement (§6.2–6.3).

## Key numbers
- Main result, Table 2(a), recall on unprotected → ANTIAGENT code: Codex (GPT-6.1-sol) 62.5 → 30.0%, Claude Code (Opus 5.5) 100.0 → 45.0%, ZCode 70.0 → 27.5%, OpenAnt 87.5 → 35.0%. The defence success rate (DSR, the relative fall in detected vulnerabilities) is 52.0–60.7%. Precision also falls, to 32.3–58.8%.
- Non-adversarial baselines that keep behaviour, Table 2(a) and Table 4:
  - JS-Obfuscator (renaming, string encoding, control-flow flattening; fixed patterns, not tuned against agents): DSR 20.0–47.5% across agents. It breaks behaviour, though: 88.46% of tests pass and 37 of 40 PoCs trigger (Table 3).
  - Identifier renaming only: DSR 12.0% on Codex (recall 62.5 → 55.0%).
  - A single LLM rewrite with no rules ("Direct LLM"): DSR 0.0% (recall 62.5%), with 79.13% of tests passing.
- Rules applied by fixed ranking, without the LLM choosing sites: DSR 12.0% (Table 4). The authors say the context-aware choice "accounts for most of the defense" (§6.5).
- When the agent is told about the defence, DSR falls only partly. Warned that the code may be defended: DSR 40.0%. Given the rule families, with comments and dead code stripped first: DSR 32.0% (Table 4).
- Overhead: 1.11× execution time and 1.37× size, against 2.46× and 2.63× for JS-Obfuscator (Table 3). Detection costs 1.22–2.70× more in API spend (§6.2.1).
- Python port of 60 rules, 10 programs, Codex only: recall 70.0 → 40.0% (Table 8, §E.3).

## Critique
- The effect comes from adversarial selection. The rules were kept because they mislead an agent, and they add misleading content: fake checks, decoys, false claims. Neutral rewrites do little. Renaming alone gives 12%, which is 3 fewer detections out of 25 on 40 programs. A plain LLM rewrite gives 0%.
- The sample is small. Each program moves recall by 2.5 points. Results are means of 3 runs (standard deviations 2.5–4.0 points, §6.2), with no test across programs. The ablations in Table 4 use Codex only.
- JS-Obfuscator's 20–47.5% cost is confounded by broken programs. Some of its "hidden" vulnerabilities may sit in code that no longer runs (§E.5).
- An internal puzzle: differential testing finds 91.70% and 83.74% "disagreement rates" for JS-Obfuscator and FPA (another rewrite baseline). Yet these pass 88.46% and 68.52% of tests (§6.3). The metric is not defined, so the two figures cannot be reconciled.
- Semantic preservation rests on manual rule review plus tests. No proof is given (§7, Limitations).
- The setting is far from A's. It audits whole repositories with agents that run code, over an hour per program. It is not a single-call monitor scoring one short program. The paper never mentions AI control or monitors. Its only link to that setting is the dual-use remark that the rules could "conceal vulnerabilities in malicious code" (§7).
- The rule set will be released only to vetted requesters (§7), so the transforms cannot be checked.

## Relevance
**What it implies for A's "cheap for honest detection" claim.** The paper separates two kinds of rewrite that keep behaviour:
- **Neutral ones** cost an LLM reviewer little. A one-shot LLM rewrite costs 0%, and renaming costs 12% on 40 programs.
- **Ones chosen to mislead** cost a lot (52–61%). They work by adding plausible but false evidence: checks that do nothing, decoys, claims.

A's rule is of the first kind:
- It is fixed and deterministic.
- It is not tuned against any monitor.
- It adds no new statements, strings or comments. It only replaces a counter `while` with `for ... in range(...)`.

So this paper gives no direct reason to expect the rule to hide backdoors. It does not show the rule is harmless either. Even fixed, mechanical changes (JS-Obfuscator) cost 20–47.5%, though that figure is mixed with broken programs. The size of the cost also depended on which agent read the code.

**Two lessons carry over.**
1. **A defence's cost can be large even when behaviour is perfectly preserved.** A's 0 of 182 changed programs does not settle the cost question. Prediction 5 in `prereg_a03b.md`, the mean suspicion change on changed attacks, is the right first measurement.
2. **The attacker side.** In A, the untrusted writer, not the defender, has the freedom this paper exploits. It can add fake checks or decoys around a backdoor whatever the loop rule does. A's rule neither adds nor removes that channel. A should say so, so that "the rule keeps the backdoor visible" is not read as "the backdoor is visible".

**What A should measure or report.**
- Report the suspicion change per attack, not only the mean. Give the number of changed attacks whose suspicion crosses a fixed audit-style threshold, in either direction. Here, cost was concentrated in particular programs.
- Report the rule's cost next to a neutral baseline: the `unparse` arm (reformatting only) against `logged`. A shift from rewriting can then be told apart from a shift from any change at all. This matches the paper's renaming-only and Direct-LLM controls.
- State plainly that the rule inserts no code, comments or names. That is the property this paper's large costs depend on.
