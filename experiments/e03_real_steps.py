"""Project E, third run: the first test's question on real steps, with the faults of the first test removed.

What changed from e01 (see ideas/E_argument-stability/prereg_e03.md for the reasons):
- equal numbers of two- and three-statement steps from each collection;
- essay steps with supports only (no objections), and no step that e01 already used;
- every cell asked in both statement orders, three times each, so six answers per cell;
- stability reported as fractional block sensitivity, for accepted and rejected steps apart.

    uv run python experiments/e03_real_steps.py              # the real judge (see e01 for JUDGE_* settings)
    uv run python experiments/e03_real_steps.py --judge and  # a rule, to check the pipeline

Calls go to results/e03_calls_<run>.jsonl, the summary (identifiers and numbers only, no dataset
text) to ideas/E_argument-stability/data/e03_summary_<run>.json.
"""

import argparse
import importlib.util
import itertools
import json
import random
from collections import Counter
from pathlib import Path

spec = importlib.util.spec_from_file_location("e02", Path(__file__).parent / "e02_known_tables.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)
E = K.E


def sample(n):
    """n steps per collection and per number of statements, each drawn with its own fixed seed."""
    eb, essays = list(E.entailment_steps()), list(E.essay_steps())
    rng = random.Random(0)  # replays e01's draw, to leave its steps out
    used = {s["id"] for pool in (eb, essays) for s in rng.sample([x for x in pool if len(x["parts"]) in (2, 3)], 20)}
    pools = {"eb": eb, "aae": [s for s in essays if all(side == "for" for _, side in s["parts"])]}
    return [s for name, pool in pools.items() for q in (2, 3)
            for s in random.Random(f"{name}{q}").sample(
                sorted((x for x in pool if len(x["parts"]) == q and x["id"] not in used), key=lambda x: x["id"]), n)]


def both_orders(steps):
    for s in steps:
        yield {**s, "id": s["id"] + "#fwd"}
        yield {**s, "id": s["id"] + "#rev", "parts": s["parts"][::-1]}


def score(steps, answers):
    """answers: (step id + '#fwd' or '#rev', truth tuple in that order) -> list of verdicts."""
    mean = lambda xs: sum(xs) / len(xs) if xs else None
    rows = []
    for s in steps:
        q = len(s["parts"])
        cells = list(itertools.product((True, False), repeat=q))
        fwd = {t: answers[s["id"] + "#fwd", t] for t in cells}
        rev = {t: answers[s["id"] + "#rev", t[::-1]] for t in cells}
        table = {t: K.majority(fwd[t] + rev[t]) for t in cells}   # an even split has no majority and counts as "other"
        ref = (True,) * q
        rows.append({"id": s["id"], "statements": q, "accepted": table[ref] == "yes",
                     "yes_at_all_true": (fwd[ref] + rev[ref]).count("yes"), "answers_per_cell": len(fwd[ref] + rev[ref]),
                     "clear_cells": mean([max(Counter(fwd[t] + rev[t]).values()) >= len(fwd[t] + rev[t]) - 1 for t in cells]),
                     "cells_where_orders_agree": mean([K.majority(fwd[t]) == K.majority(rev[t]) for t in cells]),
                     "cells_without_majority": sum(v == "other" for v in table.values()),
                     "fragility": E.fragility(table, q), "block_sensitivity": K.block_sensitivity(table, q)})
    out = {}
    for name in ("eb", "aae"):
        for q in (2, 3, None):
            mine = [r for r in rows if r["id"].startswith(name) and q in (None, r["statements"])]
            if not mine:
                continue
            cells = lambda r: 2 ** r["statements"]
            acc, rej = [r for r in mine if r["accepted"]], [r for r in mine if not r["accepted"]]
            out[name + (f"_{q}_statements" if q else "_all")] = {
                "steps": len(mine), "accepted": len(acc),
                "share_of_clear_cells": sum(r["clear_cells"] * cells(r) for r in mine) / sum(map(cells, mine)),
                "share_of_cells_where_orders_agree": sum(r["cells_where_orders_agree"] * cells(r) for r in mine) / sum(map(cells, mine)),
                "accepted_block_sensitivity_mean": mean([r["block_sensitivity"] for r in acc]),
                "accepted_block_sensitivity_counts": dict(sorted(Counter(str(r["block_sensitivity"]) for r in acc).items())),
                "accepted_fragility_mean": mean([r["fragility"] for r in acc]),
                "rejected_block_sensitivity_mean": mean([r["block_sensitivity"] for r in rej])}
    out["per_step"] = rows
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--judge", default="model", choices=["model", "and"])
    ap.add_argument("--steps", type=int, default=10)
    ap.add_argument("--repeats", type=int, default=3)
    a = ap.parse_args()
    steps, run = sample(a.steps), E.run_name(a.judge)
    answers = E.collect(list(both_orders(steps)), a.repeats, E.ROOT / "results" / f"e03_calls_{run}.jsonl",
                        E.rule_and if a.judge == "and" else lambda s, t: E.ask_model(E.prompt(s, t)))
    res = {"judge": a.judge if a.judge == "and" else E.MODEL, "repeats_per_order": a.repeats, **score(steps, answers)}
    (E.OUT / f"e03_summary_{run}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "per_step"}, indent=1))
