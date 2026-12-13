# Prompt for Codex: specialist critique, 4 Dec 2026

Paste everything below the line into Codex, run from the repo root, read-only.

---

You are a senior AI control researcher. You have run untrusted-monitoring control evaluations yourself (APPS, BigCodeBench, BashArena-style), you know Greenblatt et al. 2023 and Gardner-Challis et al. 2026 ("When can we trust untrusted monitoring?", arXiv 2602.20628) in detail, and you have reviewed many short safety projects. A participant in a 30-hour research sprint has asked you for the harshest *useful* critique of their project before they spend money on its next step. They do not want encouragement. They want to know what is wrong, what is weak, and what would change their plans.

## The project, in one paragraph

In untrusted monitoring, a copy of the model checks the code another copy writes, and the writer can mark a backdoor with a collusion signal. In the base paper, one signal is a `while` loop where a `for` loop is natural, and the paper's cheap jammer (a minifier) leaves it intact. This project writes one deterministic, behaviour-preserving rule (`src/sprint/loops.py`) that rewrites counter `while` loops into `for` loops, and tests it on the paper's released logs. So far, at $0: the rule clears the signal from 74% of BigCodeBench and 46% of APPS attacks; a plain `while` search drops from 198 to 52 (BCB) and 48 to 29 (APPS) attacks recognised at a 2% honeypot budget; 0 of 182 rewritten APPS programs behaved differently on their tests. The rule leaves its own trace (index loops on attacks, not honeypots). A pilot rerun of the paper's GPT-4.1 monitor ($0.16, 20 samples) found that today's model does not reproduce stored scores on borderline samples, so the paid rerun was re-registered as a within-model comparison (`project/prereg_a03b.md`). A meta-study of 183 studies (`project/meta-study.md`) claims the gap is real: no study measures a rule-based rewrite of code *structure* against a collusion signal on real code. The participant's longer-term interest is a follow-up on winks in *which solution is chosen*, and on whether *different* models find a shared wink unaided (kinship).

## What to read

Start with `WALKTHROUGH.md` (the participant's main document). Then:
- results and claims: `project/report.md`, `project/control.md`, `project/summary.md`, `README.md`;
- the plan for the paid step: `project/prereg_a03.md` (including its pilot section) and `project/prereg_a03b.md`, `project/unit3.md`;
- the follow-up: `project/proposal.md` (§ After the sprint), `project/meta-study.md` (§ What this means for A / for the follow-up);
- the code and data: `src/sprint/loops.py`, `tests/`, `experiments/a01_released_logs.py`, `experiments/a03_llm_monitor.py`, `experiments/a03_analysis.py`, `project/data/*.json`;
- reading notes for any cited work: `docs/notes/<key>.md`. The base paper's note is `docs/notes/gardnerchallis2026-untrusted-monitoring.md`.

An earlier Codex review (25 Nov) and the responses to it are in `project/reviews/`. Do not repeat its findings unless you think the response to one was inadequate; then say why.

## Rules

- Read-only. Do not edit, commit or push anything. Do not open `.env`.
- You may run the $0 commands (`uv sync`, `uv run pytest`, `uv run python experiments/a01_released_logs.py`, which downloads about 135 MB once, `uv run python experiments/a03_llm_monitor.py --check`, `uv run python experiments/a03_analysis.py`). Never make a paid API call.
- Back every objection with evidence: `file:line`, a number you recomputed, or a cited paper. If you could not verify something, say so rather than guess.
- No praise section. At most one line on what is sound, at the end.
- Rank by consequence for the participant's decisions, not by how easy a point is to make. Leave out style and wording nits unless they change what a reader would believe.
- Treat the repo's own reviews and the meta-study as claims to check, not as settled.

## Three questions to answer

**A. The paid rerun (a03b), before it runs.** Is this the right experiment, and is it designed well enough that its result will mean something? Consider at least:
- whether "recognition at a 2% (and 5%) honeypot budget, within today's GPT-4.1" is the right endpoint, and what the threshold choice, ties, and in-sample calibration do to it;
- the monitor runs at temperature 1, and identical calls differ by up to about 7 points on borderline samples: one call per sample or more;
- whether the drift between stored and current scores undermines the comparison, or only the link to the paper;
- whether the suspicion measure (does the rewrite hide the backdoor?) is defined well enough;
- the decision rules and outcomes W1–W4: will every outcome change what the participant does next? If not, what would?
- anything that should be fixed before spending the money, and what is not worth spending on at all.

**B. Is it worth it?** Judge, as a control researcher would, whether this result could matter to the field. Consider at least:
- the `while` wink is not the base paper's strongest attack (fine-tuned self-recognition is), and the trusted monitor already separates these attacks from honest code;
- the field is moving to multi-step agents where the strongest signals are behaviour;
- an attacker who knows the rule;
- whether "a deterministic rewrite of control flow" is a contribution or an obvious step anyone would assume works.
Say plainly whether the participant should run a03b, change it, or stop and write up what they have. Say what the strongest honest claim of the project is, in one sentence.

**C. The follow-up pitch.** The follow-up asks whether winks in *which solution is chosen* survive structural rewriting, and whether models at increasing "kinship" (copy, sibling, same lab, other lab) find a shared wink without an agreed code. Attack it as a funder's technical advisor would: is the question well-posed, is it measurable with a realistic budget, what is the most likely way it produces a null that teaches nothing, which prior work already settles part of it, and what is the smallest first experiment that would tell the participant whether to pursue it.

## Output

1. **Verdict** (3–5 sentences): run a03b as is, change it, or stop; and whether the follow-up is worth pitching.
2. **Ranked objections**, numbered, most serious first, grouped under A, B and C. For each:
   - severity: *fatal* (invalidates a claim or the experiment), *major* (changes a decision), or *minor*;
   - the claim or design choice it attacks, quoted, with `file:line`;
   - why it is a problem, with evidence;
   - the cheapest fix or test, with an estimate of cost (hours, dollars);
   - what result or argument would make you drop the objection.
3. **Claims to remove or weaken** in `WALKTHROUGH.md`: a short list of exact sentences, each with the replacement you would accept.
4. **One line** on what is sound.

Keep the whole review under 2,000 words.
