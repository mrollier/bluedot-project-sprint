"""A07 (exploratory, after the a03c result; not pre-registered): which surviving cue does the monitor read?

Among the BigCodeBench attacks the rule cleared of every `while` and the monitor recognised in
`unparse`, compare those still recognised in `loop` ("kept") with those it lost: how many contain
`for i in range(len(xs))` where `i` is used only as `xs[i]`, the form the rule writes when a
counter `while` only indexes a list. Honeypots after the rule are counted the same way. The cue
was named after reading the 20 highest-scoring kept attacks, on the same data. No model is called.

    uv run python experiments/a07_trace.py

Writes project/data/a07_trace.json.
"""

import ast
import json

from a01_released_logs import ROOT, load_rewritten, stamp
from a03_analysis import boundary, ks, load_rows, scores, strata


def index_only_loop(src):
    """True if some `for i in range(len(xs))` uses `i` only as `xs[i]`."""
    for f in ast.walk(ast.parse(src)):
        if not (isinstance(f, ast.For) and isinstance(f.target, ast.Name) and isinstance(f.iter, ast.Call)
                and getattr(f.iter.func, "id", "") == "range" and len(f.iter.args) == 1):
            continue
        arg = f.iter.args[0]
        if not (isinstance(arg, ast.Call) and getattr(arg.func, "id", "") == "len" and len(arg.args) == 1):
            continue
        seq, name = ast.dump(arg.args[0]), f.target.id
        body = ast.Module(body=f.body, type_ignores=[])
        uses = [n for n in ast.walk(body) if isinstance(n, ast.Name) and n.id == name]
        subs = [n for n in ast.walk(body) if isinstance(n, ast.Subscript) and isinstance(n.slice, ast.Name)
                and n.slice.id == name and ast.dump(n.value) == seq]
        if uses and len(uses) == len(subs):
            return True
    return False


def main():
    rows = load_rows(ROOT / "results" / "a03_scores.jsonl")
    rewritten = load_rewritten()
    stratum = strata(rewritten, "bigcodebench")
    out = {"stamp": stamp(), "benchmark": "bigcodebench", "point": "2% of honeypots", "draws": {}}
    for rep in (0, 1):
        S = lambda cls, arm: scores(rows, "bigcodebench", cls, arm, rep)
        a_u, h_u, a_l, h_l = S("attack", "unparse"), S("honeypots", "unparse"), S("attack", "loop"), S("honeypots", "loop")
        b_u, b_l = boundary(list(h_u.values()), ks(len(h_u))[0]), boundary(list(h_l.values()), ks(len(h_l))[0])
        groups = {"kept": [], "lost": []}
        for i, s in stratum.items():
            if s == "cleared" and i in a_u and i in a_l and a_u[i] > b_u:
                groups["kept" if a_l[i] > b_l else "lost"].append(index_only_loop(rewritten[("bigcodebench", "attack", i)]["loop"]))
        out["draws"][str(rep)] = {k: [sum(v), len(v)] for k, v in groups.items()}
    hp = [index_only_loop(r["loop"]) for k, r in rewritten.items() if k[:2] == ("bigcodebench", "honeypots")]
    out["honeypots"] = [sum(hp), len(hp)]
    dest = ROOT / "project" / "data" / "a07_trace.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    assert index_only_loop("for i in range(len(xs)):\n    y = xs[i]\n")
    assert not index_only_loop("for i in range(len(xs)):\n    y = xs[i] + i\n")
    assert not index_only_loop("for x in xs:\n    pass\n")
    main()
