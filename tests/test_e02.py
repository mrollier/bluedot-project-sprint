"""Project E kill test: the block-sensitivity measure and the scoring, on rules whose answer is known."""
import importlib.util
import itertools
from pathlib import Path

spec = importlib.util.spec_from_file_location("e02", Path(__file__).parent.parent / "experiments" / "e02_known_tables.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)


def table(rule, q):
    return {t: rule(t) for t in itertools.product((True, False), repeat=q)}


def test_block_sensitivity_on_known_rules():
    assert K.block_sensitivity(table(all, 2), 2) == 2
    assert K.block_sensitivity(table(all, 3), 3) == 3
    assert K.block_sensitivity(table(any, 3), 3) == 1               # only flipping everything changes the verdict
    assert K.block_sensitivity(table(lambda t: sum(t) >= 2, 3), 3) == 1.5   # no single flip matters, every pair does
    assert K.block_sensitivity(table(lambda t: True, 3), 3) == 0
    assert K.block_sensitivity(table(lambda t: t[2] and (t[0] or t[1]), 3), 3) == 2  # one decisive statement, one decisive pair


def test_majority_needs_more_than_half():
    assert K.majority(["yes", "yes", "no"]) == "yes"
    assert K.majority(["yes", "no", "other"]) == "other"


def test_perfect_judge_scores_perfectly_and_blind_judge_does_not():
    steps = list(K.known_steps())
    assert len(steps) == 40
    ask = lambda judge: {(s["id"], t): [judge(s, t)] for s in steps for t in itertools.product((True, False), repeat=len(s["parts"]))}
    perfect = K.score(steps, ask(K.judge_key))
    assert perfect["all"]["share_of_cells_right"] == 1 and perfect["two3"]["block_sensitivity_measured"] == 1.5
    # the best judge that sees only the TRUE/FALSE marks: all-true yes, all-false no, otherwise "at least half true"
    blind = K.score(steps, ask(lambda s, t: "yes" if 2 * sum(t) > len(t) else "no"))
    assert blind["all"]["share_of_cells_right"] <= 0.75


def test_e03_scoring_joins_both_orders():
    spec3 = importlib.util.spec_from_file_location("e03", Path(__file__).parent.parent / "experiments" / "e03_real_steps.py")
    R = importlib.util.module_from_spec(spec3)
    spec3.loader.exec_module(R)
    step = {"id": "eb/x", "claim": "c", "parts": [("a", "for"), ("b", "for"), ("c", "for")]}
    # a judge for which only the statement "a" matters, whichever position it is shown in
    answers = {(s["id"], t): ["yes" if t[[p[0] for p in s["parts"]].index("a")] else "no"] * 3
               for s in R.both_orders([step]) for t in itertools.product((True, False), repeat=3)}
    row = R.score([step], answers)["per_step"][0]
    assert row["accepted"] and row["block_sensitivity"] == 1 and row["fragility"] == 1 / 3
    assert row["clear_cells"] == 1 and row["cells_where_orders_agree"] == 1
