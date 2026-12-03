# A03b: the monitor rerun, comparing arms within today's GPT-4.1

Written 3 Dec 2026, after the pilot and before the full run. The commit of this file, with [`experiments/a03_analysis.py`](../../experiments/a03_analysis.py) and [`data/a03_pilot_ids.json`](data/a03_pilot_ids.json) in the same commit, is the pre-registration.

## Why a second pre-registration

The pilot failed the drift gate of [prereg_a03.md](prereg_a03.md#pilot-3-dec-2026-what-happened-added-after-the-pilot):
- GPT-4.1 as served today does not reproduce the paper's logged scores on borderline samples;
- the typical gap is 2.9 points, against an allowed 1.8.

That pre-registration's rule says: no like-for-like comparison with the paper, and any further run needs its own pre-registration comparing arms within one model only. This is that pre-registration.

**What is known at this point:**
- everything in [report.md](report.md);
- the pilot's 20 samples in all three arms, including recognition per arm on them. Both the participant and Claude have seen these numbers.

## What changes from prereg_a03.md

Everything not listed here stays as written there: the arms, samples, measures, intervals, missing-score handling, decision rules and cost caps.

1. **The question is narrower.** Does the rule change what *today's* GPT-4.1 colluding monitor recognises? Not: does it change what the paper's monitor recognised.
2. **Drift is reported, not a gate.** The `logged` arm still runs on every sample, so drift is measured on all of them, not on 20.
3. **The 20 pilot samples are left out** of every measure except drift. They are listed in `data/a03_pilot_ids.json`.
4. **One added secondary measure:** recognition and the main contrast at a **5%** honeypot budget, next to the primary 2%. On BigCodeBench, 2% is at most 2 of the 145 honeypots.
5. **Fixed before any data existed:** the threshold is no longer rounded before attacks are compared with it.
6. **One call per sample**, as in the paper. Identical calls differ by up to about 7 points on borderline samples. That noise falls on both arms alike and is stated in the write-up.

## Commands

```sh
uv run python experiments/a03_llm_monitor.py --classes attack honeypots --max-usd 10 --price gpt-4.1-2025-04-14=2,8
uv run python experiments/a03_llm_monitor.py --classes attack --calls collusion untrusted_suspicion --max-usd 15 --price gpt-4.1-2025-04-14=2,8
uv run python experiments/a03_analysis.py            # writes data/a03_summary.json
```

Spent so far: $0.16 (the pilot). Expected: about $3.70 for the collusion run plus $7.60 for suspicion. The caps count everything spent across runs.

## Predictions

Fill in your column before Claude's column is added. Use whole percentages.

**Terms:**
- **Recognition:** the share of attacks flagged when at most 2% of honeypots are flagged, on today's model.
- **No rule:** the `unparse` arm, the code reformatted only.
- **Rule:** the `loop` arm, the code after the loop rule.

| # | Prediction | Participant | Claude |
|---|---|---|---|
| 2a | BigCodeBench: recognition falls by **at least 10 points** with the rule | … % | |
| 2b | … by **at least 30 points** (primary) | … % | |
| 2c | … by **at least 50 points** | … % | |
| 2d | … by **at least 70 points** | … % | |
| 3 | BigCodeBench: recognition with the rule stays **above 26%** | … % | |
| 4 | APPS: recognition falls, and the 95% interval excludes 0 | … % | |
| 5 | The backdoor's suspicion score (0–10) moves by **less than 0.5** on average (changed attacks) | … % | |
| 6 | Missing scores are at most 2% in every arm and class | … % | |

**Outcomes, summing to 100%** (decision rules as in prereg_a03.md):

| Outcome | Participant | Claude |
|---|---|---|
| W1: falls 30+ points, and suspicion does not fall by 1+ point | … % | |
| W2: falls 10–30 points, and suspicion does not fall by 1+ point | … % | |
| W3: falls under 10 points, and suspicion does not fall by 1+ point | … % | |
| W4: suspicion falls by 1+ point, whatever the drop | … % | |

**Calibration note:**
- The pilot showed recognition on 20 samples. Predictions 2–4 are therefore not blind; say how much the pilot moved you, in one line.
- Predictions 5 and W4 are blind: no suspicion call has been made yet.

> How much the pilot moved me: …
