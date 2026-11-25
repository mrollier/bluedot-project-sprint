"""Project E: the fragility measure, checked on rules whose answer is known."""
import importlib.util
import itertools
from pathlib import Path

spec = importlib.util.spec_from_file_location("e01", Path(__file__).parent.parent / "experiments" / "e01_step_tables.py")
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)


def table(rule, q):
    return {t: rule(t) for t in itertools.product((True, False), repeat=q)}


def test_fragility_of_known_rules():
    assert E.fragility(table(lambda t: "yes" if all(t) else "no", 3), 3) == 1.0   # every premise needed
    assert E.fragility(table(lambda t: "yes" if any(t) else "no", 3), 3) == 0.0   # any one support is enough
    assert E.fragility(table(lambda t: "yes" if sum(t) >= 2 else "no", 3), 3) == 0.0  # two of three: one flip is survived
    assert E.fragility(table(lambda t: "yes" if t[0] else "no", 2), 2) == 0.5     # only the first statement matters


def test_prompt_marks_each_statement():
    step = {"claim": "C", "parts": [("a", "for"), ("b", "against")]}
    p = E.prompt(step, (True, False))
    assert '"a" - checked: TRUE' in p and '"b" - checked: FALSE' in p and "as an objection" in p
