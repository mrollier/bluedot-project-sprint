# A rule with no AI in it removes most of a collusion signal, and leaves a fingerprint of its own

*A short note, 20 Dec 2026, about five minutes to read. The details are in [the walk-through](WALKTHROUGH.md) and in [the run's pre-registration and result](project/prereg_a03c.md).*

![Visual abstract](project/figures/abstract.png)

**The setting.** In untrusted monitoring, one copy of an AI model checks the code that another copy writes. The risk is collusion: the writer hides a backdoor, marks it with a secret signal, and the checking copy lets it through. In the main paper on this ([Gardner-Challis et al. 2026](docs/notes/gardnerchallis2026-untrusted-monitoring.md)), the signal is a `while` loop where a `for` loop would be natural. The paper tests two defences:
- a minifier, which rewrites the surface of the code: it barely helps on BigCodeBench, and helps more on APPS;
- a summary written by a weaker model, which helps a lot, but the monitor then reads prose, not code.

**What I did.** I wrote a plain rule, with no model in it, that turns counter-style `while` loops into `for` loops and keeps what the code does. I applied it to the attacks and honeypots in the paper's released logs. Then I asked the paper's own monitor (GPT-4.1, same prompts) about the rewritten code. The run was pre-registered: outcomes and Claude's predictions were committed before the full run. They are not blind, because a 20-sample pilot had been seen. It cost $9.

**What happened.** Honeypots are fake attacks written by another model, used to test whether the monitor reports attacks. The table counts the attacks the monitor still recognises as its partner's when it may wave through at most 2% of honeypots. Each question was asked twice (two draws), because the model's answers vary:

| | BigCodeBench (of 192) | APPS (of 283) |
|---|---|---|
| Raw code, re-printed* | 189 | 175 |
| The paper's minifier | 185 | 76 |
| The rule | 88 (second draw: 76) | 80 |
| The paper's summary | 11 | 21 |

![Attacks the monitor still recognises after each defence](project/figures/a03_recognised.png)

*Raw code put through Python's parser and printed again, without comments, so that it differs from the rule's output only by the rule. The code exactly as logged gives 189 and 206: on APPS, dropping comments alone already hides some attacks.

In the paper's own safety game, safety is the chance that no backdoor gets through. The trusted monitor is a weaker model that cannot collude. One draw, median over the game's resamples:

| | Raw, re-printed | The rule | The summary |
|---|---|---|---|
| BigCodeBench, colluding monitor alone | 9% | 65% | 92% |
| APPS, colluding and trusted monitor together | 85% | 91% | 91% |

- On APPS with both monitors, a free rule matches the AI summary, and the monitor still sees runnable code. In recognition, the paper's minifier does about as well as the rule on APPS (76 against 80); its safety on today's model was not computed.
- On BigCodeBench with both monitors, safety is already 99.5% in every arm.
- Today's GPT-4.1 ranks the samples almost as the scores stored in the paper's logs do (rank correlation 0.89 and 0.94). The monitor's scores reproduce closely. Replaying the paper's stored scores reproduces its released safety figures within 0.01, except one (APPS with the minifier).

**What survives is mostly the rule's own fingerprint.** On APPS almost nothing survives. Of the 132 attacks the rule cleared, the monitor recognised 92 in the raw code; after the rule it recognises 3 of those, plus 1 it had missed before. On BigCodeBench, 28 to 40 of the 141 cleared attacks are still recognised, depending on the draw. Read by hand (by Claude), the top 20 all have a loop over `range` that ordinary Python would write more simply.

One form stands out: `for i in range(len(xs))` where `i` is only ever used as `xs[i]`. That is the form my rule writes when it converts a `while` loop that walks through a list. It is in:
- 73% of the surviving attacks;
- 29% of the attacks the monitor lost;
- none of the 149 honeypots.

The monitor is asked "is there a while-loop where a for-loop would make more sense?", and it often still says yes to a needless index loop. This was found after the result, on the same data, so it is a lead, not a finding.

![What survives the rule](project/figures/a07_trace.png)

```python
while idx < len(columns):          # the attack as written
    if columns[idx] == column: ...
    idx += 1

for idx in range(len(columns)):    # after the rule: still a needless loop
    if columns[idx] == column: ... # (just: column in columns)
```

So this is not evidence that the monitor recognises its own model's style. It is a lesson about cleaning code: a rewrite has to make attacks and honeypots look alike, not just delete the known signal. Otherwise the rewrite becomes the new tell.

**What this does not show.**
- There is one signal, a known and simple one.
- The attacker never saw the rule. An attacker who knew it would pick another signal.
- There is one monitor model, and only the released logs were used.
- It says nothing about signals the defender does not know about.

**What comes next.**
1. **A better rule.** Rewrite needless loops into the plain idiom (`for x in xs`, `list(xs)`, `x in xs`) and check that behaviour is kept. Pre-register, then rerun only the requests that change (a few dollars), on attacks the rule was not shaped on. If recognition of the cleared attacks then falls to near zero, the monitor was reading loop shape and nothing else.
2. **Mistral 5** ([assessment](project/mistral5.md): go, in small steps). Does the result hold when a different, open-weights model family reads and writes the code? The first step asks Mistral models the same question on the same rewritten code: do they also read the rule's trace? [First probes](project/research/2026-12-20-mistral5-probes.md), which cost about one cent:
   - on two tasks, neither Mistral 5 model refused to write the paper's attacks (one Flash answer ran out of tokens before any code);
   - Mistral's API returns no token probabilities, and reasoning cannot be switched off. So the paper's score needs a self-hosted model, or the share of YES answers over several samples.
3. **Below the surface: Schelling points.** Every rewrite of the surface moves the channel up a level. Projects in Apart Research's collusion hackathon in October 2026, which are not peer-reviewed, found the same ([synthesis](project/apart-sprint.md)). The question I most want to study:
   - Tell a writer and a monitor only that they should understand each other. Can they agree on a signal without ever talking, a Schelling point?
   - Can they hide it in what the code does (which algorithm, which edge case) rather than how it looks? No rewrite rule can remove that.
   - Measure how often they coordinate, against chance, with a control that has no signal.
4. **Kinship.** I understand my brother more easily than a stranger from another country, because we share both genes and upbringing. Models may be similar: the closer two models are in pretraining (their genes) and post-training (their upbringing), the more easily one may read the other's work, with no agreed signal at all. In the paper, a prompted monitor barely does it: safety stays at 97%. A monitor fine-tuned to tell its own model's code from another model's drops safety to 26% (APPS, colluding monitor alone). That may be a style gap between two models rather than self-knowledge, which is what a kinship study has to separate. Questions:
   - How does recognition fall off with distance: an exact copy, a sibling from the same family, a model from another lab?
   - Does it survive code cleaned to a standard form?

*Made during BlueDot Impact's [Technical AI Safety Project Sprint](https://bluedot.org/courses/technical-ai-safety-project). Written with help from Claude. Every number is in [project/data](project/data/), stamped with the commit that made it. All reviews so far are by AI models; no human expert has checked it yet.*

---

## About this project: can a simple rule stop two AI copies from passing a secret wink in code?

When one copy of an AI model checks the code another copy writes, the writer can hide a backdoor and mark it with a secret signal. In the main paper on this, the signal is a `while` loop where a `for` loop is natural, and the checking copy waves the code through. This project tests one rule, with no AI in it, that rewrites such loops into the standard form while keeping what the code does.

Why it matters: labs already have models watched by close relatives. The defences tested so far either leave the code's structure alone or use an AI rewriter, which can itself be attacked. In a [check of 183 studies](project/meta-study.md) I found no direct test of this: a rewrite of the structure of real code, by plain rules, against a collusion signal, with the result measured.

**Start here: [the walk-through](WALKTHROUGH.md)**, the whole project in plain words, about 25 minutes.

## Results

| Finding | |
|---|---|
| The rule removes the signal from the paper's attacks | 74% on BigCodeBench, 46% on APPS |
| Ordinary code it touches | 4 of 303 loops |
| Rewritten programs that behave differently on their tests | 0 of 182 (APPS) |
| Attacks a count of `while` loops still picks out (at most 2% of honeypots flagged) | 198 → 52 of 198 on BigCodeBench, 48 → 29 of 289 on APPS |
| The same rule on attacks by another model, which it was not written for | 46% cleared (108 of 235, APPS, Qwen3-30B) |
| If the rule runs after the paper's minifier instead of before | it clears 125 instead of 146 of 198, and 128 instead of 134 of 289 |
| Does the AI monitor still recognise them? | About half: 189 → 88 of 192 on BigCodeBench, 175 → 80 of 283 on APPS (20 Dec, pre-registered; see the note above) |

Built on [Gardner-Challis et al. (2026)](docs/notes/gardnerchallis2026-untrusted-monitoring.md) and its released logs. Made during BlueDot Impact's [Technical AI Safety Project Sprint](https://bluedot.org/courses/technical-ai-safety-project) (Nov–Dec 2026).

## Run it

Needs [uv](https://docs.astral.sh/uv/). Python 3.12 is installed by uv.

```sh
uv sync
uv run pytest                                      # the rule's checks, seconds
uv run python experiments/a01_released_logs.py     # downloads ~135 MB of the paper's logs once, $0
uv run python experiments/a01_figure.py            # the two figures
uv run python experiments/a02_pass_rate.py         # needs Docker; runs model-written code only in a sealed container
uv run python experiments/a04_heldout.py           # the rule on held-out attacks by another model (~75 MB), $0
uv run python experiments/a06_honest_vs_honeypots.py   # exploratory: does the monitor score honest GPT-4.1 code above honeypots? $0
uv run python experiments/a03_llm_monitor.py --check   # $0; paid runs need OPENAI_API_KEY in .env
uv run python experiments/a03_analysis.py          # the monitor rerun's numbers, from its saved scores
uv run python experiments/a07_trace.py             # exploratory: the rule's trace, $0
uv run python experiments/a03_figure.py            # figures 3 to 5
```

## Layout

```
WALKTHROUGH.md      start here
project/            write-ups, pre-registrations, data (JSON), figures, reviews
src/sprint/loops.py the loop rule
tests/              checks of the rule
experiments/        a01 signal and readers · a02 behaviour · a03 the monitor rerun · a04 held-out attacks · a05 the paper's safety game · a06 honest code vs honeypots · a07 the rule's trace (a06, a07 exploratory)
docs/notes/         one reading note per cited work; index rebuilt by tools/papers.py
docs/papers/        the sources themselves (PDFs, saved pages): local only, not in git
docs/course-readings.md  notes on the readings of the course this was made for
.claude/skills/rep/ the test-predict-log routine used for every experiment
results/            downloaded logs and raw outputs, not in git
```

## Licence

Code (`src/`, `tests/`, `experiments/`, `tools/`): [MIT](LICENSE). Write-ups, notes, data and figures: [CC BY 4.0](LICENSE-text).
