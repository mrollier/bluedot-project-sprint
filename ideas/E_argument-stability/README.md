# E. Argument stability: how often does one wrong sub-claim flip the verdict?

Started 25 November 2026 as a follow-up to [project D](../D_debate-graphs/README.md). Read [summary.md](summary.md) first.

## Files

```
summary.md   the one-page design: question, why it matters, the first test, what is weak about it
prereg.md    predictions and stopping rules, committed before the first run; results are added below them
data/        summaries of each run (no dataset text; see "Data" below)

Status on 25 November 2026: the first test has run once, on a small local model. It was stopped by its own noise rule; the result is at the end of prereg.md.
```

Code: [`experiments/e01_step_tables.py`](../../experiments/e01_step_tables.py) (the experiment) and [`tests/test_e01.py`](../../tests/test_e01.py) (the fragility measure on rules with known answers).

## Data: where it comes from and what may be done with it

None of the datasets is in this repository. The script reads them from `results/e_data/`, which git ignores.

| Dataset | What it is | How to get it | Terms |
|---|---|---|---|
| **EntailmentBank** (development split) | 187 science questions, each with a tree of explanation steps in which every statement is needed | Hugging Face `ariesutiono/entailment-bank-v3`, file `task1_dev.jsonl` → `results/e_data/entailmentbank_dev.jsonl` | Tagged CC BY 4.0 on that page. The official download link refused automated requests on 25 Nov 2026. |
| **Argument Annotated Essays v2** (Stab and Gurevych, TU Darmstadt) | 402 student essays with claims and the statements annotated as supporting or attacking them | The AIFdb mirror, corpus `AAECv2` at http://corpora.aifdb.org/ → one JSON file per essay in `results/e_data/aae/`. Official record: TUdatalib handle `tudatalib/2422` | A custom licence agreement. Research and academic use only. No redistribution: "User shall not publish, retransmit, display, redistribute, reproduce or commercially exploit the Data in any form, except that User may include limited excerpts from the Data in articles, reports and other documents describing User's research." Cite Stab and Gurevych, "Parsing Argumentation Structure in Persuasive Essays", arXiv:1604.07370. |
| **GraphNLI** (Kialo debate trees; not yet obtained) | 1,560 debate threads as of January 2020, with support/attack labels and vote counts per claim | Request form at https://netsys.surrey.ac.uk/datasets/graphnli/ ; a download link arrives by email | Non-profit research or education only; not to be shared beyond the immediate research group; no re-identification of users; cite Agarwal, Joglekar, Young and Sastry (TheWebConf 2022). Submitting the form accepts these terms. |

The essay licence text was read on 25 Nov 2026 from an archived copy, because the official site refused automated requests: http://web.archive.org/web/20240425042117/https://tudatalib.ulb.tu-darmstadt.de/bitstream/handle/tudatalib/2422/arg_annotated_essays_v2_license.pdf?sequence=2&isAllowed=y

Consequences for this project: short excerpts of essays may appear in a write-up; the essay files, and any file that reproduces them at length (including the log of model calls with full prompts), must stay out of the repository.

## Running it

```sh
uv run pytest -q tests/test_e01.py
uv run python experiments/e01_step_tables.py --judge and     # stand-in rule, no model; checks the pipeline
```

With a model. Any OpenAI-compatible chat endpoint works; the defaults point at LM Studio on this machine.

```sh
lms server start && lms load qwen/qwen3.5-9b --yes
JUDGE_PREFILL='<think>\n\n</think>\n\n' uv run python experiments/e01_step_tables.py
lms unload --all && lms server stop
```

- `JUDGE_PREFILL` starts the model's reply for it. For Qwen 3.5 this switches off its "thinking", so it answers Yes or No directly. Without it the reply is empty, because the few allowed tokens are spent on thinking.
- For a hosted model set `JUDGE_URL`, `JUDGE_MODEL` and `JUDGE_KEY` instead, and drop `JUDGE_PREFILL`.
- Every call is appended to `results/e01_calls_<judge>.jsonl`. A stopped run resumes from it. Delete that file to start afresh.
- On the laptop (10 cores, 17 GB memory) the model takes about 6 GB while loaded and answers in about half a second.

## Open question for an expert

In the debate protocol this project is motivated by (Li et al., "How to Have a Sensitive Debate", October 2026), the honest debater chooses how to split a claim and wins if a stable split exists. This project measures how fragile existing, human-written steps are. Is that informative, or does only the existence of a stable split matter? To be put to a teacher from the Iliad course. If only existence matters, the project should change to asking a model to rewrite fragile steps into stable ones and measuring whether that works.
