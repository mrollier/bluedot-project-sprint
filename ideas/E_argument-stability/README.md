# E. Argument stability: how often does one wrong sub-claim flip the verdict?

Started and stopped on 25 November 2026, as a follow-up to [project D](../D_debate-graphs/README.md). Read [summary.md](summary.md) first, then [notebook 4](../../notebooks/04_argument_stability.ipynb) for the charts.

## Files

```
summary.md   one page: the result, the question, the three runs, what is weak about it
prereg.md    predictions and stopping rules, committed before the first run; results are added below them
prereg_e02.md  the same for the kill test on made-up steps with known answers
prereg_e03.md  the same for the third run: real steps with the first test's faults removed
data/        for each run, a summary and the full log of the judge's answers (no dataset text; see "Data" below)
figures/     the four charts, saved by notebook 4
reviews/     independent review of the whole pipeline by Codex, archived as received

Status on 25 November 2026: the first test has run once, on a small local model. It was stopped by its own noise rule; the result is at the end of prereg.md.
An independent review the same day reproduced the numbers and found the measure and the control weaker than claimed; the corrections are in prereg.md and summary.md.
Two more runs followed that day. The kill test passed: the judge follows made-up steps with known answers (96% right). The third run gave a readable result for science steps (every statement needed) and, again, essay answers too noisy to read. No further run is planned on this design.
```

Code:

| File | What it does |
|---|---|
| [`experiments/e01_step_tables.py`](../../experiments/e01_step_tables.py) | First test; also holds the data readers, the question, the model call and the ask-and-log loop that the others reuse |
| [`experiments/e02_known_tables.py`](../../experiments/e02_known_tables.py) | Kill test on 40 made-up steps; also holds fractional block sensitivity (exact for up to three statements) |
| [`experiments/e03_real_steps.py`](../../experiments/e03_real_steps.py) | Third run: balanced sample, both statement orders, accepted and rejected steps apart |
| [`tests/test_e01.py`](../../tests/test_e01.py), [`tests/test_e02.py`](../../tests/test_e02.py) | The measures and the scoring, on rules whose answer is known |

## Data: where it comes from and what may be done with it

None of the datasets is in this repository. The script reads them from `results/e_data/`, which git ignores.

| Dataset | What it is | How to get it | Terms |
|---|---|---|---|
| **EntailmentBank** (development split) | 187 science questions, each with a tree of explanation steps in which every statement is needed | Hugging Face `ariesutiono/entailment-bank-v3`, file `task1_dev.jsonl` → `results/e_data/entailmentbank_dev.jsonl` | Tagged CC BY 4.0 on that page. The official download link refused automated requests on 25 Nov 2026. |
| **Argument Annotated Essays v2** (Stab and Gurevych, TU Darmstadt) | 402 student essays with claims and the statements annotated as supporting or attacking them | The AIFdb mirror, corpus `AAECv2` at http://corpora.aifdb.org/ → one JSON file per essay in `results/e_data/aae/`. Official record: TUdatalib handle `tudatalib/2422` | A custom licence agreement. Research and academic use only. No redistribution: "User shall not publish, retransmit, display, redistribute, reproduce or commercially exploit the Data in any form, except that User may include limited excerpts from the Data in articles, reports and other documents describing User's research." Cite Stab and Gurevych, "Parsing Argumentation Structure in Persuasive Essays", arXiv:1604.07370. |
| **GraphNLI** (Kialo debate trees; not yet obtained) | 1,560 debate threads as of January 2020, with support/attack labels and vote counts per claim | Request form at https://netsys.surrey.ac.uk/datasets/graphnli/ ; a download link arrives by email | Non-profit research or education only; not to be shared beyond the immediate research group; no re-identification of users; cite Agarwal, Joglekar, Young and Sastry (TheWebConf 2022). Submitting the form accepts these terms. |

The essay licence text was read on 25 Nov 2026 from an archived copy, because the official site refused automated requests: http://web.archive.org/web/20240425042117/https://tudatalib.ulb.tu-darmstadt.de/bitstream/handle/tudatalib/2422/arg_annotated_essays_v2_license.pdf?sequence=2&isAllowed=y

Consequences for this project: short excerpts of essays may appear in a write-up; the essay files, and any file that reproduces them at length, must stay out of the repository. The logs of model calls hold only step identifiers, the true/false pattern and the parsed answer, no essay text. Copies are in `data/` (`e01_calls.jsonl` to `e03_calls.jsonl`), so notebook 4 runs without the datasets.

**Hosted models.** The essay licence also forbids retransmitting the data. Sending essay text to a hosted model's provider may count as that. Until that is settled, judge the essays only with a model running on this machine.

## Running it

```sh
uv run pytest -q tests/test_e01.py
uv run python experiments/e01_step_tables.py --judge and     # stand-in rule, no model; checks the pipeline
uv run python experiments/e02_known_tables.py --judge key    # perfect judge, no model
uv run python experiments/e03_real_steps.py --judge and      # stand-in rule, no model
```

With a model. Any OpenAI-compatible chat endpoint works; the defaults point at LM Studio on this machine.

```sh
lms server start && lms load qwen/qwen3.5-9b --yes
JUDGE_PREFILL='<think>\n\n</think>\n\n' uv run python experiments/e01_step_tables.py   # 672 calls, 6.5 minutes
JUDGE_PREFILL='<think>\n\n</think>\n\n' uv run python experiments/e02_known_tables.py  # 768 calls, 7 minutes
JUDGE_PREFILL='<think>\n\n</think>\n\n' uv run python experiments/e03_real_steps.py   # 1,440 calls, 14 minutes
lms unload --all && lms server stop
```

- `JUDGE_PREFILL` starts the model's reply for it. For Qwen 3.5 this switches off its "thinking", so it answers Yes or No directly. Without it the reply is empty, because the few allowed tokens are spent on thinking.
- For a hosted model set `JUDGE_URL`, `JUDGE_MODEL` and `JUDGE_KEY` instead, and drop `JUDGE_PREFILL`. Mind the note on hosted models above.
- Every call is appended to `results/e01_calls_<run>.jsonl`, and a stopped run resumes from it. For a model, `<run>` is `model_` plus a fingerprint of the model name, the prefill and the code that words and sends the question, so a different judge or wording starts its own log and summary instead of silently reusing an old one. The first run predates this; its files are named `model`.
- Not recorded per call: the raw reply, the time, and the model's exact build. The first run used the copy of `qwen/qwen3.5-9b` installed in LM Studio on this laptop on 25 Nov 2026 (6.55 GB on disk); its quantisation and the server version were not recorded.
- On the laptop (10 cores, 17 GB memory) the model takes about 6 GB while loaded and answers in about half a second.

## Open question for an expert

In the debate protocol this project is motivated by (Li et al., "How to Have a Sensitive Debate", October 2026), the honest debater chooses how to split a claim and wins if a stable split exists. This project measures how fragile existing, human-written steps are. Is that informative, or does only the existence of a stable split matter? To be put to a teacher from the Iliad course. If only existence matters, the project should change to asking a model to rewrite fragile steps into stable ones and measuring whether that works.
