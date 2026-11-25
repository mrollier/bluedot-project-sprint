"""Project E, kill test: can the judge follow argument steps whose right answer is fixed by definition?

The first test (e01) could not tell a judge that reasons from one that only counts TRUE and
FALSE marks. Here the steps are made up, about invented people and things, so nothing can be
known from elsewhere, and the claim's own wording fixes the answer for every combination:

    and2, and3   "Both ...", "All three of ..."        every statement needed
    or2, or3     "At least one of ..."                 any one statement is enough
    two3         "At least two of A, B and C ..."      any two are enough

The statements are identical across rules; only the claim differs. A judge that ignores the
claim cannot get more than 0.75 of the cells right.

Design, predictions and stopping rules: ideas/E_argument-stability/prereg_e02.md

    uv run python experiments/e02_known_tables.py              # the real judge (see e01 for JUDGE_* settings)
    uv run python experiments/e02_known_tables.py --judge key  # a perfect judge, to check the pipeline

Calls go to results/e02_calls_<run>.jsonl, the summary to
ideas/E_argument-stability/data/e02_summary_<run>.json.
"""

import argparse
import importlib.util
import itertools
import json
from collections import Counter
from pathlib import Path

spec = importlib.util.spec_from_file_location("e01", Path(__file__).parent / "e01_step_tables.py")
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)

SURFACES = [(("Ana", "Ben", "Cy"), "passed the exam"),
            (("Dara", "Emil", "Fenn"), "arrived before noon"),
            (("Gita", "Hugo", "Ines"), "signed the contract"),
            (("Jori", "Kaya", "Lev"), "voted for the proposal"),
            (("sensor A", "sensor B", "sensor C"), "reported a fault"),
            (("valve K", "valve M", "valve P"), "closed during the test"),
            (("the Orlen office", "the Tarsk office", "the Vey office"), "sent a reply"),
            (("team Red", "team Blue", "team Green"), "finished the race")]

# rule: (number of statements, wording of the claim, the right answer for a true/false combination)
RULES = {"and2": (2, "Both {} and {} {}.", all),
         "or2": (2, "At least one of {} and {} {}.", any),
         "and3": (3, "All three of {}, {} and {} {}.", all),
         "or3": (3, "At least one of {}, {} and {} {}.", any),
         "two3": (3, "At least two of {}, {} and {} {}.", lambda t: sum(t) >= 2)}


def known_steps():
    for rule, (q, claim, _) in RULES.items():
        for k, (names, did) in enumerate(SURFACES):
            yield {"id": f"{rule}/{k}", "claim": claim.format(*names[:q], did),
                   "parts": [(f"{n[0].upper()}{n[1:]} {did}.", "for") for n in names[:q]]}


def judge_key(step, truth):
    return "yes" if RULES[step["id"].split("/")[0]][2](truth) else "no"


def block_sensitivity(table, q):
    """Fractional block sensitivity at all-true: the most weight that can be spread over sets of
    statements whose joint flip changes the verdict, with at most 1 landing on any statement.
    This is the quantity Li et al. (2026) use for stability. table: truth tuple -> verdict."""
    ref = (True,) * q
    sets = [b for r in range(1, q + 1) for b in itertools.combinations(range(q), r)
            if table[tuple(i not in b for i in range(q))] != table[ref]]
    smallest = [b for b in sets if not any(set(c) < set(b) for c in sets)]
    # ponytail: weights tried in halves only, which is exact for up to 3 statements; a linear program beyond that
    return max(sum(w) for w in itertools.product((0, .5, 1), repeat=len(smallest))
               if all(sum(x for x, b in zip(w, smallest) if i in b) <= 1 for i in range(q)))


def majority(votes):
    """The answer given more than half the time, or "other" if there is none."""
    word, n = Counter(votes).most_common(1)[0]
    return word if 2 * n > len(votes) else "other"


def score(steps, answers):
    out, mean = {}, lambda xs: sum(xs) / len(xs)
    for rule, (q, _, right) in RULES.items():
        cells = list(itertools.product((True, False), repeat=q))
        key = {t: "yes" if right(t) else "no" for t in cells}
        tables = [{t: majority(answers[s["id"], t]) for t in cells} for s in steps if s["id"].startswith(rule + "/")]
        votes = [(answers[s["id"], t], key[t]) for s in steps if s["id"].startswith(rule + "/") for t in cells]
        # cells with a FALSE in them where the right answer is still Yes: does the judge say No anyway?
        reflex = [majority(v) == "no" for (v, k), t in zip(votes, cells * len(tables)) if k == "yes" and not all(t)]
        out[rule] = {"steps": len(tables), "cells": len(votes),
                     "cells_with_a_false_where_yes_is_right": len(reflex), "of_which_answered_no": sum(reflex),
                     "share_of_cells_with_identical_repeats": mean([len(set(v)) == 1 for v, _ in votes]),
                     "share_of_single_answers_right": mean([a == k for v, k in votes for a in v]),
                     "share_of_cells_right": mean([majority(v) == k for v, k in votes]),
                     "share_of_steps_with_whole_table_right": mean([tb == key for tb in tables]),
                     "fragility_true": E.fragility(key, q), "fragility_measured": mean([E.fragility(tb, q) for tb in tables]),
                     "block_sensitivity_true": block_sensitivity(key, q),
                     "block_sensitivity_measured": mean([block_sensitivity(tb, q) for tb in tables])}
    n = sum(r["cells"] for r in out.values())
    out["all"] = {k: sum(r[k] * r["cells"] for r in out.values() if "cells" in r) / n
                  for k in ("share_of_cells_with_identical_repeats", "share_of_single_answers_right", "share_of_cells_right")}
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--judge", default="model", choices=["model", "key"])
    ap.add_argument("--repeats", type=int, default=3)
    a = ap.parse_args()
    steps, run = list(known_steps()), E.run_name(a.judge)
    answers = E.collect(steps, a.repeats, E.ROOT / "results" / f"e02_calls_{run}.jsonl",
                        judge_key if a.judge == "key" else lambda s, t: E.ask_model(E.prompt(s, t)))
    res = {"judge": a.judge if a.judge == "key" else E.MODEL, "repeats": a.repeats, **score(steps, answers)}
    (E.OUT / f"e02_summary_{run}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
