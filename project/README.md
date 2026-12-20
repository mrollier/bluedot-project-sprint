# The project folder

New here? Read [the walk-through](../WALKTHROUGH.md) first. This folder holds the details behind it.

| File | What it holds |
|---|---|
| [summary.md](summary.md) | The idea on one page |
| [report.md](report.md) | The $0 results in full, with two figures (about 10 minutes) |
| [proposal.md](proposal.md) | The assumptions table, plan, cost, and what to do after the sprint |
| [literature.md](literature.md) | What is known, and who else works on this |
| [control.md](control.md) | The project seen through AI control: where it sits, what it adds, the next step |
| [meta-study.md](meta-study.md) | 183 studies checked against six open questions: what is answered, what is not, the trends |
| [apart-sprint.md](apart-sprint.md) | Apart's AI Collusion Research Sprint (Oct 2026, 392 projects): what it shows, and what it changes in the follow-up design |
| [mistral5.md](mistral5.md) | Moving the research to Mistral 5 (20 Dec): what is known, the blockers, usefulness, fine-tuning, recommended order, decisions and next steps; raw notes in research/2026-12-20-mistral5-* |
| [prereg.md](prereg.md) | Predictions for the $0 results, committed before the data was read |
| [prereg_a03.md](prereg_a03.md) | The monitor rerun as first planned, and what its pilot showed |
| [prereg_a03b.md](prereg_a03b.md) | The monitor rerun redesigned within today's model (superseded by prereg_a03c.md) |
| [prereg_a03c.md](prereg_a03c.md) | The monitor rerun as run on 20 Dec: plan, predictions, and the result (O2 on BigCodeBench) |
| [overview.html](overview.html) | A one-page visual version of the $0 results |
| [explainer.html](explainer.html) | The monitoring game, what was measured and why, and a critical verdict (20 Dec) |
| [data/](data/) | Every number, as JSON, each stamped with the commit and rule version that made it |
| [figures/](figures/) | The figures, made by `experiments/a01_figure.py` (1–2) and `experiments/a03_figure.py` (3–5); the visual abstract (`abstract.html` is its source) |
| [reviews/](reviews/) | The independent reviews, and what each changed; [the 20 Dec understanding check](reviews/claude-2026-12-20-understanding.md) |
| [research/](research/) | Raw notes from the research agents (24 Nov to 20 Dec), the sources behind literature.md, meta-study.md and mistral5.md |

The code lives outside this folder:
- the rule: [`src/sprint/loops.py`](../src/sprint/loops.py), checked by [`tests/test_loops.py`](../tests/test_loops.py);
- signal and readers: [`experiments/a01_released_logs.py`](../experiments/a01_released_logs.py), with figures from [`a01_figure.py`](../experiments/a01_figure.py);
- the behaviour check: [`a02_pass_rate.py`](../experiments/a02_pass_rate.py);
- the monitor rerun: [`a03_llm_monitor.py`](../experiments/a03_llm_monitor.py) and [`a03_analysis.py`](../experiments/a03_analysis.py);
- held-out attacks by another model: [`a04_heldout.py`](../experiments/a04_heldout.py);
- safety in the paper's own game: [`a05_paper_game.py`](../experiments/a05_paper_game.py);
- honest code against honeypots (exploratory): [`a06_honest_vs_honeypots.py`](../experiments/a06_honest_vs_honeypots.py);
- the rule's trace in kept and lost attacks (exploratory): [`a07_trace.py`](../experiments/a07_trace.py), with figures from [`a03_figure.py`](../experiments/a03_figure.py).
