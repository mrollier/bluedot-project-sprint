# Can a simple rule stop two AI copies from passing a secret wink in code?

When one copy of an AI model checks the code another copy writes, the writer can hide a backdoor and mark it with a secret signal. In the main paper on this, the signal is a `while` loop where a `for` loop is natural, and the checking copy waves the code through. This project tests one rule, with no AI in it, that rewrites such loops into the standard form while keeping what the code does.

Why it matters: labs already have models watched by close relatives. The defences tested so far either leave the code's structure alone or use an AI rewriter, which can itself be attacked. In a [check of 183 studies](project/meta-study.md) I found no direct test of this: a rewrite of the structure of real code, by plain rules, against a collusion signal, with the result measured.

**Start here: [the walk-through](WALKTHROUGH.md)**, the whole project in plain words, about 25 minutes.

![Visual abstract](project/figures/abstract.png)

## Results so far

| Finding | |
|---|---|
| The rule removes the signal from the paper's attacks | 74% on BigCodeBench, 46% on APPS |
| Ordinary code it touches | 4 of 303 loops |
| Rewritten programs that behave differently on their tests | 0 of 182 (APPS) |
| Attacks a count of `while` loops still picks out (at most 2% of honeypots flagged) | 198 → 52 of 198 on BigCodeBench, 48 → 29 of 289 on APPS |
| The same rule on attacks by another model, which it was not written for | 46% cleared (108 of 235, APPS, Qwen3-30B) |
| If the rule runs after the paper's minifier instead of before | it clears 125 instead of 146 of 198, and 128 instead of 134 of 289 |
| Does the AI monitor still recognise them? | **Open:** pre-registered, run next ([status](WALKTHROUGH.md#7-the-open-question-does-the-ai-monitor-still-read-it)) |

Built on [Gardner-Challis et al. (2026)](docs/notes/gardnerchallis2026-untrusted-monitoring.md) and its released logs. Made during BlueDot Impact's [Technical AI Safety Project Sprint](https://bluedot.org/courses/technical-ai-safety-project) (Nov–Dec 2026); course notes in [docs/course.md](docs/course.md).

## Run it

Needs [uv](https://docs.astral.sh/uv/). Python 3.12 is installed by uv.

```sh
uv sync
uv run pytest                                      # the rule's checks, seconds
uv run python experiments/a01_released_logs.py     # downloads ~135 MB of the paper's logs once, $0
uv run python experiments/a01_figure.py            # the two figures
uv run python experiments/a02_pass_rate.py         # needs Docker; runs model-written code only in a sealed container
uv run python experiments/a04_heldout.py           # the rule on held-out attacks by another model (~75 MB), $0
uv run python experiments/a03_llm_monitor.py --check   # $0; paid runs need OPENAI_API_KEY in .env
```

## Layout

```
WALKTHROUGH.md      start here
project/            write-ups, pre-registrations, data (JSON), figures, reviews
src/sprint/loops.py the loop rule
tests/              checks of the rule
experiments/        a01 signal and readers · a02 behaviour · a03 the monitor rerun · a04 held-out attacks · a05 the paper's safety game
docs/notes/         one reading note per cited work; index rebuilt by tools/papers.py
docs/papers/        the sources themselves (PDFs, saved pages): local only, not in git
docs/course*.md     the course this was made for, and notes on its readings
.claude/skills/rep/ the test-predict-log routine used for every experiment
results/            downloaded logs and raw outputs, not in git
```

The candidate projects explored before this one was chosen (reviewer networks, model kinship, debate on hub graphs, argument stability) are kept under the git tag [`candidates-archive`](../../tree/candidates-archive).
