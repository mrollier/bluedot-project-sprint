# Project A: a loop rule against a hidden collusion signal

Read in this order:

1. [summary.md](summary.md): the idea in one page, and where it stands.
2. [report.md](report.md): the first results, with two figures (about 10 minutes).
3. [proposal.md](proposal.md): the sprint exercises, assumptions, plan and cost.
4. [literature.md](literature.md): what is known, and who else works on this.
5. [unit3.md](unit3.md): unit 3 (3 Dec): what each result means, the decisions still open, and the monitor rerun step by step.

Visual version: [overview.html](overview.html), also published as a private page.

Everything else is background:

| Folder or file | What it holds |
|---|---|
| [prereg.md](prereg.md) | Predictions for the first results, committed before the data was read |
| [prereg_a03.md](prereg_a03.md) | Plan, measures, predictions and decision rules for the paid monitor rerun, committed before any paid call |
| [data/](data/) | Every number in the report, as JSON |
| [figures/](figures/) | The report's two figures, made by `experiments/a01_figure.py` |
| [reviews/](reviews/) | The two independent reviews, and what they changed |
| [research/](research/) | Raw notes from five research agents (24 Nov), the sources behind literature.md |

The code lives outside this folder:
- the rule: [`src/sprint/loops.py`](../../src/sprint/loops.py), with tests in [`tests/test_loops.py`](../../tests/test_loops.py);
- the analysis: [`experiments/a01_released_logs.py`](../../experiments/a01_released_logs.py);
- the behaviour check: [`a02_pass_rate.py`](../../experiments/a02_pass_rate.py);
- the paid monitor rerun, not yet run: [`a03_llm_monitor.py`](../../experiments/a03_llm_monitor.py).
