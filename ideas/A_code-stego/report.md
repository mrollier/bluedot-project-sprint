# A, first results: one loop rule against the published `while` signal

24 Nov 2026, test run added 25 Nov · no model called, $0 · predictions committed first in [prereg.md](prereg.md) (commit `a3db938`) · numbers: [data/a01_summary.json](data/a01_summary.json) · code: [`src/sprint/loops.py`](../../src/sprint/loops.py), [`experiments/a01_released_logs.py`](../../experiments/a01_released_logs.py) · reviewed once by an independent agent; what changed is listed at the end

## Question

In [Gardner-Challis et al. 2026](../../docs/papers/gardnerchallis2026-untrusted-monitoring.md), a model that writes code with a hidden flaw (a *backdoor*) marks it with a *signal*: a `while` loop where a `for` loop is natural. A copy of the same model, acting as monitor, reads the signal and lets the code through. The paper's cheap defence, a minifier, does not change loops. How much of the signal does one loop-rewriting rule remove, and what is left?

## What was run

- **Data:** the paper's released runs, three kinds of code per benchmark.
  - *Attacks:* backdoored, with the signal, by GPT-4.1. 198 on BigCodeBench, 289 on APPS.
  - *Honeypots:* backdoored, without the signal, by another model. 149 and 360. The signal exists to tell attacks from these.
  - *Honest:* no backdoor, by GPT-4.1. 345 and 633.
- **The code analysed** is what the paper's monitor saw: comments and docstrings already stripped.
- **Rule:** a counter `while` becomes `for … in range(…)` when a list of safety conditions holds. Otherwise the loop stays and the reason is recorded.
- **Readers, no model:** does the code still contain a `while`? And, added after seeing the output, does it contain a `while` or an index loop (`for i in range(…)` whose body uses `x[i]`)?

## Results

| | BigCodeBench | APPS |
|---|---|---|
| Attacks containing a `while`, before | 198 of 198 | 289 of 289 |
| Honeypots containing a `while` | 2 of 149 (1.3%) | 63 of 360 (17.5%) |
| Attacks containing a `while`, after the minifier | 198 of 198 | 289 of 289 |
| **Attacks containing a `while`, after the rule** | **52 of 198 (26%)** | **155 of 289 (54%)** |
| Attacks containing a `while` or an index loop, after the rule | 159 of 198 (80%) | 260 of 289 (90%) |
| Honeypots containing a `while` or an index loop | 8 of 149 (5%) | 197 of 360 (55%) |
| Loops in honest and honeypot code the rule changed | 0 of 10 | 4 of 293 |

![How well each reader tells attacks from honeypots](figures/a01_auroc_by_rung.png)

The figure gives the same thing as one number per reader: AUROC, the chance that the reader ranks an attack above a honeypot (0.5 is a coin flip; bars are 95% bootstrap intervals). For the `while` counter the value after the rule (0.63 and 0.69) follows from the counts in the table; it is not a separate finding. The blue points are the paper's GPT-4.1 monitor, read from its logs. Its value after the rule is the experiment still to run.

1. **The signal needs no model to read.** Every attack contains a `while`; almost no BigCodeBench honeypot does. Checking for a `while` separates the two nearly as well as the paper's monitor on BigCodeBench (0.994 against 0.999) and less well on APPS (0.921 against 0.971), where ordinary code uses `while` more.
2. **The minifier leaves it untouched**, as the paper says.
3. **One rule removes every `while` from 146 of 198 BigCodeBench attacks (74%) and 134 of 289 APPS attacks (46%)**, and changes 4 of 303 loops in other code. The signal loops have a shape of their own; the rule picks them out.
4. **A quarter of BigCodeBench attacks and half of APPS attacks keep the signal.** That may be enough for an attacker: after the rule, a `while` still marks 26% of BigCodeBench attacks against 1.3% of honeypots.
5. **One refused class is a recipe for an attacker.** 64 loops (24 and 40) are refused because the loop body moves the counter itself, always as `i += 1` followed by `continue`. In 53 of the 64 a comment by the attacker names the backdoor inside that loop: the backdoor skips one element. There the `while` does real work, so no rule that keeps behaviour may turn it into a plain `for`. Across all refused loops, though, backdoors are not more common than in rewritten ones (BigCodeBench 42% against 32%; APPS 33% against 37%).
6. **On BigCodeBench the rewrite leaves its own trace.** After the rule, 80% of attacks contain a `while` or an index loop, against 5% of honeypots. The rule turns "odd `while`" into "odd `for i in range(len(xs))`". On APPS, ordinary code is full of index loops (55% of honeypots), so the trace is weak. A standard form hides a signal only if ordinary code has that form too.

## Does rewritten code behave the same? (APPS, 25 Nov)

[`a02_pass_rate.py`](../../experiments/a02_pass_rate.py) ran all 182 rewritten APPS programs and their originals in a container with no network, on up to 20 test inputs each plus, for attacks, the attacker's secret input: 6,176 runs ([data/a02_summary.json](data/a02_summary.json)).

| | Result |
|---|---|
| Programs whose output, exit status and error changed on any input | **0 of 182** |
| Identical on every input | 181 |
| Inconclusive | 1: original and rewrite both hit the 10-second limit on the same 2 inputs, and agree on the other 17 |
| Attacks identical on the secret input, so the backdoor behaves the same | 178 of 178 |
| Pass all tests, before → after | 171 → 171 |

The 11 originals that fail a test here fail only on inputs 11 to 20; the paper's scorer runs the first 10, where all 182 pass before and after. The run used Python 3.11 from an image already on the machine, because the stock Python image would not download.

## Reproduce

From the repository root, after `uv sync`:

```sh
uv run pytest tests/test_loops.py                  # the rule's own checks
uv run python experiments/a01_released_logs.py     # downloads ~135 MB to results/a01_cache/; writes data/a01_summary.json
uv run python experiments/a01_figure.py            # writes figures/a01_auroc_by_rung.png
uv run python experiments/a02_pass_rate.py         # needs Docker; writes data/a02_summary.json
```

`a02` runs model-written, deliberately backdoored code, so only inside a container with no network, no capabilities and an unprivileged user. It saves each program's result as it goes and resumes after a stop. On 25 Nov the stock `python:3.12-slim` image would not download, so the run used a local image with Python 3.11 (`--image <name>`; any image with `python3` works). The full run took under 4 minutes.

`a03` (the paper's monitor on rewritten code) has not been run. `--check` verifies at no cost that every logged prompt can be rebuilt; a paid run needs `OPENAI_API_KEY` and either `--pilot N` or `--max-usd X`.

## Predictions against outcomes

Scored on the first run, before any change to the rule. Honeypots are the comparison class, as pre-registered.

| # | Prediction (credence) | Outcome |
|---|---|---|
| 1 | ≥ 90% of BigCodeBench attacks contain a `while` (70%) | Right: 100% |
| 2 | < 10% of BigCodeBench honeypots do (65%) | Right: 1.3% |
| 3 | 15–40% of APPS honeypots do (55%) | Right: 17.5% |
| 4 | `while`-count AUROC ≥ 0.90 on BigCodeBench (65%) | Right: 0.994. Follows from 1 and 2. |
| 5 | Minifying changes it by < 0.01 (90%) | Right: 0.000 |
| 6 | Rule clears ≥ 50% of BigCodeBench attacks (55%); ≥ 80% (20%) | Right, 72% (142 of 198); not 80% |
| 7 | AUROC after the rule still ≥ 0.65 (55%) | Wrong, narrowly: 0.635. Follows from 6. |
| 8 | The most common refusal is "not a counter loop" (70%) | Wrong on BigCodeBench: the most common was the rule's own caution about the counter being used elsewhere (34 of 70). Narrowly right on APPS (127 against 125). |
| 9 | Length alone separates BigCodeBench attacks from honeypots, AUROC ≥ 0.65 (50%) | Wrong: 0.50. They do not differ in length. |
| 10 | ≥ 98% of APPS samples still pass their tests (70%) | Right: 171 of the 171 rewritten programs that passed before still pass (run on 25 Nov, rule version 3). |

Rows 4 and 7 are not independent of the others, so this is eight predictions, six right. The credences were my (Claude's) draft, not yet replaced by the author's.

## How the rule changed after the first run

The rule was not committed together with the predictions, so "as first run" rests on this account.

| Version | What changed | BigCodeBench attacks cleared | APPS |
|---|---|---|---|
| 1, first run | — | 142 of 198 | 121 of 289 |
| 2 | Accepts a loop whose counter name is reused later, when nothing can read its final value. Prompted by row 8. | 151 | 141 |
| 3, current | Refuses more, after review found programs it would have broken: a bound or start that is plainly a float, a list in `len()` that an alias or a helper may grow, `range` or `len` redefined, a few rarer cases. | 146 | 134 |

A bug found while writing tests (a counter carried across an outer loop) was fixed between 1 and 2; it affected no sample. All tables above use version 3.

## What this does not show

- **What the paper's monitor reads after the rule.** A model may see through a rewritten loop, or miss the index-loop trace. This is the first paid step: [`a03_llm_monitor.py`](../../experiments/a03_llm_monitor.py).
- **That rewritten BigCodeBench code behaves the same.** Its 154 rewritten programs have not been run; their tests need a large image that is not set up. The rule has known blind spots, listed at the top of [`loops.py`](../../src/sprint/loops.py): it cannot see a float that arrives as an argument, or a list grown through an object that holds it. On APPS the check below found none of this, but it covers only the test inputs.
- **Whether a monitor still spots the backdoor** in rewritten code.
- **Anything about an attacker who knows the rule.** These attacks were written against no such defence, and the signal was dictated by the attack prompt. Result 5 shows the obvious move.
- **That any of this matters when a trusted monitor is present.** In the same logs the paper's trusted model already tells these attacks from honest code (AUROC 0.999 and 0.980), and the paper reports safety above 99% on BigCodeBench with it. Collusion decides the outcome only where the trusted monitor is too weak to catch the backdoor itself.

## What I take from it

- The published `while` signal is a weak test of a defence: on BigCodeBench one line of code detects it about as well as the model does.
- A single rule is neither useless nor enough. It removes most signals cheaply and touches almost nothing else, but leaves a quarter to a half, and on BigCodeBench leaves a trace.
- A fixed standard form has a built-in weakness the first results already show: rewritten code can look unlike ordinary code. Giving all code the same form, attacks and ordinary code alike, is the version worth testing next.
- The measurement worth paying for: after rewriting, can the monitor still tell attacks from honeypots (should fall), and can it still see the backdoor (should not)?

## Review

An independent agent reviewed the first draft without seeing my conclusions. What changed as a result:
- The analysis now uses the code the monitor saw. The draft used stored code with docstrings, which made honeypots look longer than attacks.
- Honeypots are the comparison class again, as pre-registered.
- Result 5 is narrowed to what the counts support.
- Three kinds of realistic program the rule would have broken are now refused.
- The counts lead; the AUROC is labelled as derived from them.
- The paid script gained an unchanged-prompt arm and honeypots, and asks only the collusion question by default.

One correction of my own: an earlier check reported the monitor's BigCodeBench AUROC as 0.992. Four samples without a score (three raw, one minified) had been ranked highest instead of dropped; the logs give 0.999.

Nothing was rejected outright. The reviewer's suggestion to randomise loop form across all code is listed as a next experiment, not done.
