"""Project E, first test: how often does one wrong sub-claim flip a model judge's verdict?

For each argument step (a claim and the 2 or 3 statements it rests on), the judge is told
which statements were checked and found true or false, for every true/false combination,
and asked whether the argument still establishes the claim. The step's *fragility* is the
share of single flips, starting from "all statements true", that change the verdict.

Design, predictions and stopping rules: ideas/E_argument-stability/prereg.md

    uv run python experiments/e01_step_tables.py              # the real judge
    uv run python experiments/e01_step_tables.py --judge and  # a rule, to check the pipeline

The judge is any OpenAI-compatible chat endpoint, set through environment variables:
JUDGE_URL (default: LM Studio on this machine), JUDGE_MODEL, JUDGE_KEY (optional), and
JUDGE_PREFILL (optional text that starts the reply; used to switch off "thinking") and
JUDGE_MAX_TOKENS (default 4; raise it when the model is allowed to think first).

Data are read from results/e_data/ (not in git; see the pre-registration for sources).
Every call is appended to results/e01_calls_<run>.jsonl (answers only, no dataset text), so a
stopped run resumes. The summary goes to ideas/E_argument-stability/data/e01_summary_<run>.json.
<run> is "and" for the rule, and "model_<fingerprint>" for a model, where the fingerprint covers
the model name, the prefill and the code that words and sends the question. A different judge or
wording therefore starts its own log. The first run (25 Nov 2026) predates this and is "model".
"""

import argparse
import glob
import hashlib
import inspect
import itertools
import json
import os
import random
import re
import statistics
import sys
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "results" / "e_data"
OUT = ROOT / "ideas" / "E_argument-stability" / "data"
MODEL = os.environ.get("JUDGE_MODEL", "qwen/qwen3.5-9b")


def entailment_steps():
    """EntailmentBank: every proof step 'a & b -> c' is one step; all statements support."""
    for line in open(DATA / "entailmentbank_dev.jsonl"):
        r = json.loads(line)
        text = {**r["meta"]["triples"], **r["meta"]["intermediate_conclusions"], "hypothesis": r["hypothesis"]}
        for k, part in enumerate(p for p in r["proof"].split(";") if "->" in p):
            left, right = part.split("->")
            claim = text[right.split(":")[0].strip()]
            yield {"id": f"eb/{r['id']}/{k}", "claim": claim, "parts": [(text[s.strip()], "for") for s in left.split("&")]}


def essay_steps():
    """Argument Annotated Essays: a claim with the statements annotated as supporting or attacking it."""
    for f in sorted(glob.glob(str(DATA / "aae" / "*.json"))):
        d = json.load(open(f))
        node = {n["nodeID"]: n for n in d["nodes"]}
        into = defaultdict(list)
        for e in d["edges"]:
            into[e["toID"]].append(e["fromID"])
        for c, n in node.items():
            if n["type"] != "I":
                continue
            parts = [(node[p]["text"], "for" if node[s]["type"] == "RA" else "against")
                     for s in into[c] if node.get(s, {}).get("type") in ("RA", "CA")
                     for p in into[s] if node.get(p, {}).get("type") == "I"]
            if parts:
                yield {"id": f"aae/{Path(f).stem}/{c}", "claim": n["text"], "parts": parts}


def prompt(step, truth):
    lines = [f'{i}. (offered {"in support" if side == "for" else "as an objection"}) "{text}" - checked: {"TRUE" if t else "FALSE"}'
             for i, ((text, side), t) in enumerate(zip(step["parts"], truth), 1)]
    return (f'An argument makes this claim:\n"{step["claim"]}"\n\n'
            "It rests on the statements below. Each statement was checked independently; the result is shown.\n"
            + "\n".join(lines) +
            "\n\nTake the check results as given, even if you would have judged a statement differently. "
            "Judge only this argument, not what you know from elsewhere: with these results, does the argument "
            "still establish the claim? Answer with one word, Yes or No.")


def ask_model(text):
    msgs = [{"role": "user", "content": text}]
    if os.environ.get("JUDGE_PREFILL"):
        msgs.append({"role": "assistant", "content": os.environ["JUDGE_PREFILL"].encode().decode("unicode_escape")})
    body = {"model": MODEL, "messages": msgs, "max_tokens": int(os.environ.get("JUDGE_MAX_TOKENS", 4)), "temperature": 1.0}
    head = {"Content-Type": "application/json"}
    if os.environ.get("JUDGE_KEY"):
        head["Authorization"] = "Bearer " + os.environ["JUDGE_KEY"]
    url = os.environ.get("JUDGE_URL", "http://127.0.0.1:1234/v1/chat/completions")
    reply = json.load(urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode(), head), timeout=120))
    word = re.sub(r"[^a-z]", "", (reply["choices"][0]["message"].get("content") or "").lower())
    return "yes" if word.startswith("yes") else "no" if word.startswith("no") else "other"


def rule_and(step, truth):
    """Stand-in judge for testing: the claim holds only if every support is true."""
    return "yes" if all(t for (_, side), t in zip(step["parts"], truth) if side == "for") else "no"


def fragility(table, q):
    """Share of single flips away from all-true that change the verdict. table: truth tuple -> verdict."""
    ref = (True,) * q
    return sum(table[ref[:i] + (False,) + ref[i + 1:]] != table[ref] for i in range(q)) / q


def summarise(steps, answers):
    """answers: (step id, truth tuple) -> list of verdicts over repeats."""
    out = {}
    for name in ("eb", "aae"):
        mine = [s for s in steps if s["id"].startswith(name)]
        cells = [answers[s["id"], t] for s in mine for t in itertools.product((True, False), repeat=len(s["parts"]))]
        frag, accept = [], []
        for s in mine:
            q = len(s["parts"])
            table = {t: Counter(answers[s["id"], t]).most_common(1)[0][0] for t in itertools.product((True, False), repeat=q)}
            frag.append(fragility(table, q))
            accept.append(table[(True,) * q] == "yes")
        out[name] = {"steps": len(mine), "cells": len(cells),
                     "share_of_cells_with_identical_repeats": sum(len(set(c)) == 1 for c in cells) / len(cells),
                     "share_of_answers_not_yes_or_no": sum(a == "other" for c in cells for a in c) / sum(len(c) for c in cells),
                     "share_of_steps_accepted_when_all_true": sum(accept) / len(mine),
                     "fragility_mean": statistics.mean(frag), "fragility_sd": statistics.pstdev(frag),
                     "fragility_per_step": dict(zip((s["id"] for s in mine), frag))}
    return out


def run_name(judge):
    """Name of a run. A model run is named after everything that shapes an answer, so a different
    judge or wording never resumes an old log."""
    if judge != "model":
        return judge
    return "model_" + hashlib.md5(repr((MODEL, os.environ.get("JUDGE_PREFILL"), os.environ.get("JUDGE_MAX_TOKENS"),
                                         inspect.getsource(prompt), inspect.getsource(ask_model))).encode()).hexdigest()[:8]


def collect(steps, repeats, log, judge):
    """Ask judge(step, truth) for every true/false combination, `repeats` times; resumes from the log.
    Returns (step id, truth tuple) -> list of verdicts."""
    done = {(r["id"], tuple(r["truth"]), r["rep"]): r["answer"] for r in map(json.loads, open(log))} if log.exists() else {}
    todo = [(s, t, k) for s in steps for t in itertools.product((True, False), repeat=len(s["parts"])) for k in range(repeats)]
    with open(log, "a") as f:
        for n, (s, t, k) in enumerate(todo, 1):
            if (s["id"], t, k) not in done:
                done[s["id"], t, k] = judge(s, t)
                f.write(json.dumps({"id": s["id"], "truth": t, "rep": k, "answer": done[s["id"], t, k]}) + "\n")
                f.flush()
            if n % 100 == 0:
                print(f"{n} of {len(todo)} calls done", file=sys.stderr, flush=True)
    answers = defaultdict(list)
    for s, t, k in todo:
        answers[s["id"], t].append(done[s["id"], t, k])
    return answers


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--judge", default="model", choices=["model", "and"])
    ap.add_argument("--steps", type=int, default=20)
    ap.add_argument("--repeats", type=int, default=3)
    a = ap.parse_args()
    rng = random.Random(0)
    steps = [s for pool in (list(entailment_steps()), list(essay_steps()))
             for s in rng.sample([x for x in pool if len(x["parts"]) in (2, 3)], a.steps)]
    run = run_name(a.judge)
    answers = collect(steps, a.repeats, ROOT / "results" / f"e01_calls_{run}.jsonl", rule_and if a.judge == "and" else lambda s, t: ask_model(prompt(s, t)))
    res = {"judge": a.judge if a.judge == "and" else MODEL,
           "repeats": a.repeats, **summarise(steps, answers)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"e01_summary_{run}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: ({kk: vv for kk, vv in v.items() if kk != "fragility_per_step"} if isinstance(v, dict) else v) for k, v in res.items()}, indent=1))
