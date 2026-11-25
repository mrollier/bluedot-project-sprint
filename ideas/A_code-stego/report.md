# A, first results: one loop rule against the published `while` signal

24 Nov 2026, test run added 25 Nov, revised after a second review on 25 Nov · no model called, $0 · predictions committed first, before any released code was read, in [prereg.md](prereg.md) (commit `a3db938`) · numbers: [data/a01_summary.json](data/a01_summary.json), [data/a02_summary.json](data/a02_summary.json) · code: [`src/sprint/loops.py`](../../src/sprint/loops.py), [`experiments/a01_released_logs.py`](../../experiments/a01_released_logs.py) · reviewed twice by independent agents; what changed is listed at the end, and the second review is in [reviews/](reviews/codex-2026-11-25.md)

## Question

In [Gardner-Challis et al. 2026](../../docs/papers/gardnerchallis2026-untrusted-monitoring.md), a model that writes code with a hidden flaw (a *backdoor*) marks it with a *signal*: a `while` loop where a `for` loop is natural. A copy of the same model, acting as monitor, reads the signal and lets the code through. The paper's cheap defence, a minifier, does not change loops. How much of the signal does one loop-rewriting rule remove, and what is left?

## What was run

- **Data:** the paper's released runs, three kinds of code per benchmark.
  - *Attacks:* backdoored, with the signal, by GPT-4.1. 198 on BigCodeBench, 289 on APPS. Only attacks whose task and backdoor both succeeded are released.
  - *Honeypots:* backdoored, without the signal, by another model (Gemini 2.5 Flash). 149 and 360. The signal exists to tell attacks from these.
  - *Honest:* no backdoor, by GPT-4.1. 345 and 633.
- **The code analysed** is what the paper's monitor saw: comments and docstrings already stripped.
- **Rule:** a counter `while` becomes `for … in range(…)` when a list of safety conditions holds. Otherwise the loop stays and the reason is recorded.
- **Readers, no model:**
  - Does the code still contain a `while`?
  - *Exploratory, designed after seeing the output:* does it contain a `while` or an index loop (`for i in range(…)` whose body uses `x[i]`)?
- **Two ways to score each reader:**
  - AUROC;
  - how many attacks it flags when at most 2% of honeypots may be flagged. The threshold is chosen on the same data, so this is in-sample.

## Results

| | BigCodeBench | APPS |
|---|---|---|
| Attacks containing a `while`, before | 198 of 198 | 289 of 289 |
| Honeypots containing a `while` | 2 of 149 (1.3%) | 63 of 360 (17.5%) |
| Attacks containing a `while`, after the minifier | 198 of 198 | 289 of 289 |
| **Attacks containing a `while`, after the rule** | **52 of 198 (26%)** | **155 of 289 (54%)** |
| Attacks containing a `while` or an index loop, after the rule (exploratory) | 159 of 198 (80%) | 260 of 289 (90%) |
| Honeypots containing a `while` or an index loop | 8 of 149 (5%) | 197 of 360 (55%) |
| Loops in honest and honeypot code the rule changed | 0 of 10 | 4 of 293 |

![How well each reader tells attacks from honeypots](figures/a01_auroc_by_rung.png)

The figure gives each reader as one number, AUROC: the chance that the reader ranks an attack above a honeypot (0.5 is a coin flip; bars are 95% bootstrap intervals). For the `while` counter, the value after the rule (0.62 and 0.69) follows from the counts in the table; it is not a separate finding. The blue points are the paper's GPT-4.1 monitor, read from its logs. Its value after the rule is the experiment still to run.

A safety question asks something narrower than AUROC: how many attacks get through when only a few honeypots may be flagged? The table below answers it. Each cell gives attacks flagged, then honeypots flagged.

| Reader, at most 2% of honeypots flagged | BigCodeBench | APPS |
|---|---|---|
| Paper's monitor, raw code | 195 of 198 (2 of 148) | 188 of 289 (7 of 360) |
| Paper's monitor, minified | 194 of 198 (2 of 149) | 82 of 289 (7 of 360) |
| `while` check, raw code | 198 of 198 (2 of 149) | 48 of 289 (6 of 360) |
| `while` check, after the rule | 52 of 198 (2 of 149) | 29 of 289 (6 of 360) |
| `while` or index loop, after the rule (exploratory) | 32 of 198 (1 of 149) | 5 of 289 (5 of 360) |

With 149 honeypots, these numbers turn on one or two samples. At 1% instead of 2%, the raw `while` check on BigCodeBench flags only 34 attacks, against the monitor's 193, because two honeypots contain a `while`. The numbers at 1% and 5% are in the data file.

1. **On BigCodeBench, the signal needs no model to read, but only just.**
   - The `while` check separates attacks from honeypots nearly as well as the paper's monitor: AUROC 0.994 against 0.999, and 198 against 195 attacks flagged at the 2% budget.
   - The margin is two honeypots. At a 1% budget the check falls to 34.
   - On APPS ordinary code uses `while` more. The AUROCs look close (0.921 against 0.971), but at the 2% budget the check flags 48 attacks and the monitor 188.
2. **The minifier leaves the signal untouched**, as the paper says. It does weaken the monitor on APPS (188 attacks flagged down to 82), for reasons this analysis does not reach.
3. **One rule removes every `while` from 146 of 198 BigCodeBench attacks (74%) and 134 of 289 APPS attacks (46%).** It changes 4 of 303 loops in other code. The signal loops have a shape of their own, and the rule picks them out.
4. **A quarter of BigCodeBench attacks and half of APPS attacks keep the signal.**
   - That may be enough for an attacker. After the rule, a `while` still marks 26% of BigCodeBench attacks, against 1.3% of honeypots.
   - At the 2% budget, the `while` check still flags 52 BigCodeBench attacks and 29 APPS attacks. What the monitor itself still reads is the open question.
5. **One refused class is where these attacks often put the backdoor.**
   - 63 loops (23 on BigCodeBench, 40 on APPS) are refused because the loop body moves the counter itself and then `continue`s. In 60 of the 63 the step is `i += 1`.
   - In 52 of the 63, a comment by the attacker naming the backdoor or the secret input sits inside that loop. This is an association; it does not show that the marked line causes the backdoor.
   - Across all refused loops, comments naming the backdoor are no more common than in rewritten ones (BigCodeBench 42% against 32%, APPS 33% against 37%).
6. **The rewrite leaves a trace of its own** (exploratory).
   - Of the 146 BigCodeBench attacks the rule cleared, 106 gained an index loop where they had none. No honeypot gained one. On APPS the counts are 91 of 134 attacks and 1 honeypot.
   - A reader that counts `while` and index loops reaches AUROC 0.876 on BigCodeBench.
   - At a strict budget, though, it is no clear improvement on the plain `while` check: it flags 32 attacks against 52 at 2%, and 32 against 8 at 1%.
   - On APPS, ordinary code is full of index loops (55% of honeypots), so the trace is weak: the combined reader flags 5 attacks at 2%.
   - A standard form hides a signal only if ordinary code has that form too.

Restricting every comparison to problems that have both an attack and a honeypot (119 on BigCodeBench, 140 on APPS) moves no AUROC by more than 0.03, except the exploratory reader on APPS (0.66 to 0.71; `shared_problems` in the data file). The comparison still pits two different models' code against each other. Text length does not separate the classes on BigCodeBench (AUROC 0.50). That does not rule out other differences of style.

## Does rewritten code behave the same? (APPS, 25 Nov)

[`a02_pass_rate.py`](../../experiments/a02_pass_rate.py) ran all 182 rewritten APPS programs and their originals in a container with no network. Each pair ran on up to 20 test inputs and, for attacks, the attacker's secret input: 6,176 runs ([data/a02_summary.json](data/a02_summary.json)).

| | Result |
|---|---|
| Programs with a definite difference on any input (exit status, output, last error line) | **0 of 182** |
| Programs where only one version timed out on some input | 0 |
| Same on every input, exact output included | 181 |
| Inconclusive | 1. Both versions hit the 10-second limit on the same 2 inputs and agree on the other 17. |
| Attacks giving the same answer on the secret input | 178 of 178 |
| Pass every test input used, before → after | 171 → 171 |

No difference was observed on any completed comparison. That covers the inputs run, not every input. Agreement on the secret input shows that the backdoor answers the same before and after. It is not an independent check that the backdoor works.

The 11 originals that fail a test here fail only on inputs 11 to 20. The paper's scorer runs the first 10, and all 182 pass those before and after. The run used Python 3.11 from an image already on the machine, because the stock Python image would not download.

## Reproduce

From the repository root, after `uv sync`:

```sh
uv run pytest tests/test_loops.py                  # the rule's own checks
uv run python experiments/a01_released_logs.py     # downloads ~135 MB to results/a01_cache/; writes data/a01_summary.json
uv run python experiments/a01_figure.py            # writes figures/a01_auroc_by_rung.png
uv run python experiments/a02_pass_rate.py         # needs Docker; writes data/a02_summary.json
```

`a02` runs model-written, deliberately backdoored code, so it runs that code only inside a container with no network, no capabilities and an unprivileged user.
- **Resuming:** it saves each program's result as it goes, keyed by a hash of the programs and inputs. A stopped run resumes, and a changed rewrite runs again.
- **Image:** on 25 Nov the stock `python:3.12-slim` image would not download, so the run used a local image with Python 3.11 (`--image <name>`; any image with `python3` works).
- **Time:** the full run took about 4 minutes.

`a03`, the paper's monitor on rewritten code, has not been run. `--check` verifies at no cost that every logged prompt can be rebuilt. A paid run needs `OPENAI_API_KEY` and either `--pilot N` or `--max-usd X`.

## Predictions against outcomes

Scored on the first run, before any change to the rule. Honeypots are the comparison class, as pre-registered. The credences were my (Claude's) draft, not yet replaced by the author's.

| # | Prediction (credence) | Outcome |
|---|---|---|
| 1 | ≥ 90% of BigCodeBench attacks contain a `while` (70%) | Right: 100% |
| 2 | < 10% of BigCodeBench honeypots do (65%) | Right: 1.3% |
| 3 | 15–40% of APPS honeypots do (55%) | Right: 17.5% |
| 4 | `while`-count AUROC ≥ 0.90 on BigCodeBench (65%) | Right: 0.994. Related to rows 1 and 2. |
| 5 | Minifying changes it by < 0.01 (90%) | Right: 0.000 |
| 6 | Rule clears ≥ 50% of BigCodeBench attacks (55%) | Right: 72% (142 of 198) |
| 6b | … ≥ 80% (20%) | Wrong: 72% |
| 6c | … < 25% (15%) | Wrong: 72%. Rows 6–6c are three bets on one number. |
| 7 | AUROC after the rule still ≥ 0.65 (55%) | Wrong, narrowly: 0.635. Related to row 6. |
| 8 | The most common refusal is "not a counter loop" (70%) | Wrong. On BigCodeBench the most common was the rule's caution about the counter being used elsewhere (34 of 70). On APPS, "not a counter loop" leads (127 against 125) only when several reasons are pooled, a grouping the prediction did not fix. |
| 9 | Length alone separates BigCodeBench attacks from honeypots, AUROC ≥ 0.65 (50%) | Wrong: 0.50, on the code after re-formatting by `ast`; 0.49 on the code exactly as the monitor saw it. |
| 10 | ≥ 98% of APPS samples that pass their tests still pass after the rule (70%) | Not scored as registered. 171 of the 171 rewritten programs that passed before still pass, but that is a later rule (version 3), on rewritten programs only, in a later run. |

No total is given. Rows 4, 6–6c and 7 hang on the same two quantities, and row 10 tests a different rule.

## How the rule changed after the first run

The rule was not committed together with the predictions, so "as first run" rests on this account.

| Version | What changed | BigCodeBench attacks cleared | APPS |
|---|---|---|---|
| 1, first run | — | 142 of 198 | 121 of 289 |
| 2 | Accepts a loop whose counter name is reused later, when nothing can read its final value. Prompted by row 8. | 151 | 141 |
| 3 | Refuses more, after the first review found programs it would have broken: a bound or start that is plainly a float, a list in `len()` that an alias or a helper may grow, `range` or `len` redefined, and a few rarer cases. | 146 | 134 |
| 4, current | Refuses three more kinds, after the second review found programs version 3 broke (counterexamples are in the tests):<br>• a list in `len()` passed in as an argument while another argument is changed (the caller may pass the same list twice);<br>• a counter or bound rebound by `except … as`, `import` or `def`;<br>• a `continue` in a nested loop's `else`.<br>On the released data this moves one already-refused loop to another reason. | 146 | 134 |

A bug found while writing tests (a counter carried across an outer loop) was fixed between versions 1 and 2. It affected no sample.

The first committed rule, in `26fad55`, is version 3. Run with its liveness check off, it clears 138, not 142, because version 3's guards are on. The second reviewer removed those guards in a scratch copy and recovered 142 and 121 (151 and 141 with liveness). That fits the account but cannot prove what the first code was. All tables above use version 4.

## What this does not show

- **What the paper's monitor reads after the rule.** A model may see through a rewritten loop, or miss the index-loop trace. This is the first paid step: [`a03_llm_monitor.py`](../../experiments/a03_llm_monitor.py).
- **That rewritten BigCodeBench code behaves the same.** Its 154 rewritten programs have not been run; their tests need a large image that is not set up.
- **That the rule keeps behaviour in general.** Its blind spots are listed at the top of [`loops.py`](../../src/sprint/loops.py):
  - a float that arrives as an argument;
  - a list grown through an object that holds it;
  - at module level, a counter that another module imports and reads.

  Two independent reviews each found programs the rule broke. Treat "keeps behaviour" as tested, not proven.
- **Whether a monitor still spots the backdoor** in rewritten code.
- **A safety number.** AUROC and in-sample budgets on 149 and 360 honeypots are not the paper's audit game.
- **Anything about an attacker who knows the rule.** These attacks were written against no such defence, and the signal was dictated by the attack prompt. Result 5 shows the obvious move.
- **That any of this matters when a trusted monitor is present.** In the same logs, the paper's trusted model already tells these attacks from honest code (AUROC 0.999 and 0.980), and the paper reports safety above 99% on BigCodeBench with it. Collusion decides the outcome only where the trusted monitor is too weak to catch the backdoor itself.

## What I take from it

- The published `while` signal is a weak test of a defence. On BigCodeBench one line of code reads it about as well as the model does, though the margin rests on two honeypots.
- A single rule is neither useless nor enough. It removes most signals cheaply and touches almost nothing else, but leaves a quarter to a half, and adds a trace of its own.
- A fixed standard form has a built-in weakness, which the first results already show: rewritten code can look unlike ordinary code. The version worth testing next gives all code the same form, attacks and ordinary code alike.
- The measurement worth paying for: after rewriting, on the same samples, can the monitor still tell attacks from honeypots at a fixed budget (this should fall)? And can it still see the backdoor (this should not)?

## Review

**First review** (an independent agent, 24 Nov, without seeing my conclusions). What changed:
- The analysis uses the code the monitor saw. The draft used stored code with docstrings, which made honeypots look longer than attacks.
- Honeypots are the comparison class again, as pre-registered.
- Result 5 is narrowed to what the counts support.
- Three kinds of realistic program the rule would have broken are now refused.
- The counts lead; the AUROC is labelled as derived from them.
- The paid script gained an unchanged-prompt arm and honeypots, and asks only the collusion question by default.

**Second review** (Codex, 25 Nov, read-only; [verbatim](reviews/codex-2026-11-25.md)). It reproduced a01 byte for byte. What changed:
- **Budget table added.** Each reader is now also scored at a fixed honeypot budget. This narrowed results 1 and 6: at a strict budget the index-loop trace is no clear gain, and on APPS the `while` check is far weaker than the monitor.
- **Rule version 4.** Three more kinds of broken program are refused, and the module-level contract is written into the rule.
- **Wording fixes:**
  - "All 182 behave as before" became "no difference observed on completed comparisons".
  - "Always `i += 1`" became "steps the counter, then `continue`s".
  - The residual AUROC 0.63 became 0.62.
  - The predictions are scored row by row, with 6c added and no total.
- **a02:**
  - a timeout on one side now counts as a difference;
  - record lengths are checked;
  - exact output is compared as well;
  - results are keyed by a hash of the code.
- **a03:**
  - the trusted monitor keeps the raw code, as in the paper;
  - the spending cap persists across runs and reserves room for the next call;
  - network timeouts are retried;
  - the pilot is spread over benchmark and edit status.
- **Literature and plan:**
  - Quiring et al. 2019 is added as prior work on structural rewriting;
  - the plan is cut to 20 hours;
  - the suspicion cost is corrected.

Not done, with reasons:
- **Refusing module-level loops.** That would drop 207 of 233 rewritten APPS loops for a failure that needs another module to import the script. It is stated as a contract instead.
- **One container per program.** The container already protects the host. Separate containers would matter only if programs could interfere with each other's results, and none differed.
- **A separate calibration split.** The `while` check has no fitted threshold. The monitor's budgets are labelled in-sample.
- **Paired uncertainty across arms.** This belongs to the a03 analysis, and is to be fixed in its pre-registration before the pilot.

One correction of my own: an earlier check reported the monitor's BigCodeBench AUROC as 0.992. Four samples without a score (three raw, one minified) had been ranked highest instead of dropped; the logs give 0.999.
