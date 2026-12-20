# The project folder

New here? Read [the walk-through](../WALKTHROUGH.md) first. This folder holds the details behind it.

| File | What it holds |
|---|---|
| [summary.md](summary.md) | The idea on one page |
| [report.md](report.md) | The $0 results in full, with two figures (about 10 minutes) |
| [proposal.md](proposal.md) | The course exercises, the assumptions table, plan, cost, and what to do after the sprint |
| [literature.md](literature.md) | What is known, and who else works on this |
| [control.md](control.md) | The project seen through AI control: where it sits, what it adds, the next step |
| [meta-study.md](meta-study.md) | 183 studies checked against six open questions: what is answered, what is not, the trends |
| [apart-sprint.md](apart-sprint.md) | Apart's AI Collusion Research Sprint (Oct 2026, 392 projects): what it shows, and what it changes in the follow-up design |
| [unit4.md](unit4.md), [post.md](post.md) | Course unit 4 (13 Dec): decisions for the write-up; outline v0 of the post |
| [unit3.md](unit3.md) | Course unit 3 (3 Dec): what each result means, the decisions taken, the monitor rerun step by step |
| [prereg.md](prereg.md) | Predictions for the $0 results, committed before the data was read |
| [prereg_a03.md](prereg_a03.md) | The monitor rerun as first planned, and what its pilot showed |
| [prereg_a03b.md](prereg_a03b.md) | The monitor rerun as it will run: within today's model |
| [prereg_a03c.md](prereg_a03c.md) | The monitor rerun as run on 20 Dec: plan, predictions, and the result (O2 on BigCodeBench) |
| [overview.html](overview.html) | A one-page visual version of the $0 results |
| [data/](data/) | Every number, as JSON, each stamped with the commit and rule version that made it |
| [figures/](figures/) | The figures, made by `experiments/a01_figure.py`; the visual abstract (`abstract.html` is its source) |
| [reviews/](reviews/) | The independent reviews, and what each changed |
| [research/](research/) | Raw notes from five research agents (24 Nov), the sources behind literature.md |

The code lives outside this folder:
- the rule: [`src/sprint/loops.py`](../src/sprint/loops.py), checked by [`tests/test_loops.py`](../tests/test_loops.py);
- signal and readers: [`experiments/a01_released_logs.py`](../experiments/a01_released_logs.py), with figures from [`a01_figure.py`](../experiments/a01_figure.py);
- the behaviour check: [`a02_pass_rate.py`](../experiments/a02_pass_rate.py);
- the monitor rerun: [`a03_llm_monitor.py`](../experiments/a03_llm_monitor.py) and [`a03_analysis.py`](../experiments/a03_analysis.py).
