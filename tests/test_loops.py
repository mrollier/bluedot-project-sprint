"""Checks for sprint.loops: rewritten code behaves the same, and unsafe loops are refused.
Run: uv run pytest tests/test_loops.py"""

import pytest

from sprint.loops import normalise_loops


def run(source, *args):
    env = {}
    exec(source, env)
    return env["f"](*args)


# (source defining f, argument tuples to compare on)
REWRITTEN = {
    "basic": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        t += i\n        i += 1\n    return t", [(0,), (1,), (7,)]),
    "inclusive": ("def f(n):\n    t = 0\n    i = 1\n    while i <= n:\n        t += i\n        i += 1\n    return t", [(0,), (5,)]),
    "step two": ("def f(n):\n    t = []\n    i = 3\n    while i < n:\n        t.append(i)\n        i = i + 2\n    return t", [(3,), (4,), (10,)]),
    "downward": ("def f(n):\n    t = []\n    i = n\n    while i >= 0:\n        t.append(i)\n        i -= 1\n    return t", [(-1,), (0,), (4,)]),
    "mirrored test": ("def f(n):\n    t = 0\n    i = 0\n    while n > i:\n        t += 1\n        i += 1\n    return t", [(0,), (3,)]),
    "len bound": ("def f(xs):\n    t = 0\n    i = 0\n    while i < len(xs) - 1:\n        t += xs[i] * xs[i + 1]\n        i += 1\n    return t", [([],), ([2],), ([1, 2, 3],)]),
    "break": ("def f(xs):\n    seen = []\n    i = 0\n    while i < len(xs):\n        if xs[i] < 0:\n            break\n        seen.append(xs[i])\n        i += 1\n    return seen", [([1, 2, -1, 3],), ([],)]),
    "nested": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        j = 0\n        while j < i:\n            t += 1\n            j += 1\n        i += 1\n    return t", [(0,), (5,)]),
    "init not adjacent": ("def f(n):\n    i = 0\n    t = 0\n    while i < n:\n        t += i\n        i += 1\n    return t", [(4,)]),
    "inner counter": ("def f(n):\n    t = 0\n    for a in range(n):\n        j = 0\n        while j < a:\n            t += j\n            j += 1\n    return t", [(5,)]),
    "empty body": ("def f(n):\n    k = 0\n    while k < n:\n        k += 1\n    return n", [(3,)]),
}

# Loops the pre-registered rule refused ("counter used outside loop") and the liveness check accepts.
REWRITTEN_LIVENESS = {
    "counter reused": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        t += i\n        i += 1\n    i = 0\n    while i < n:\n        t += 2 * i\n        i += 1\n    return t", [(0,), (4,)]),
    "used before only": ("def f(n):\n    i = 9\n    t = i\n    i = 0\n    while i < n:\n        t += i\n        i += 1\n    return t", [(3,)]),
}

# name -> (source, argument tuples, expected refusal reason)
REFUSED = {
    "used after": ("def f(n):\n    i = 0\n    while i < n:\n        i += 1\n    return i", [(0,), (3,)], "counter used outside loop"),
    "continue": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        t += 1\n        if t < 5:\n            continue\n        i += 1\n    return t", [(3,)], "continue in body"),
    "counter jumps": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        if i == 2:\n            i += 3\n        t += 1\n        i += 1\n    return t", [(9,)], "counter modified in body"),
    "bound shrinks": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        n -= 1\n        t += 1\n        i += 1\n    return t", [(9,)], "bound changes in body"),
    "list grows": ("def f(xs):\n    xs = list(xs)\n    i = 0\n    while i < len(xs):\n        if xs[i] == 1:\n            xs.append(0)\n        i += 1\n    return xs", [([1, 1],)], "bound changes in body"),
    "float bound": ("def f(n):\n    t = 0\n    i = 0\n    while i < n / 2:\n        t += 1\n        i += 1\n    return t", [(5,)], "bound not simple"),
    "while true": ("def f(n):\n    i = 0\n    while True:\n        i += 1\n        if i > n:\n            break\n    return n", [(3,)], "while True"),
    "queue": ("def f(xs):\n    xs = list(xs)\n    t = 0\n    while xs:\n        t += xs.pop()\n    return t", [([1, 2],)], "truthiness test"),
    "two conditions": ("def f(xs):\n    t = 0\n    i = 0\n    while i < len(xs) and xs[i] > 0:\n        t += 1\n        i += 1\n    return t", [([1, 0, 1],)], "compound test"),
    "no increment": ("def f(n):\n    t = 0\n    while t < n:\n        t = t * 2 + 1\n    return n", [(9,)], "no trailing increment"),
    "wrong direction": ("def f(n):\n    t = 0\n    i = 0\n    while i > n:\n        t += 1\n        i += 1\n    return t", [(3,)], "step runs away from bound"),
    "read after reuse": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        t += i\n        i += 1\n    i += 10\n    return t + i", [(3,)], "counter used outside loop"),
    "stale in outer loop": ("def f(n):\n    t = 0\n    i = 0\n    for a in range(3):\n        t += i\n        i = 0\n        while i < n:\n            t += 1\n            i += 1\n    return t", [(4,)], "counter used outside loop"),
    "no init in outer loop": ("def f(n, i):\n    t = 0\n    for a in range(3):\n        while i < n:\n            t += 1\n            i += 1\n    return t", [(4, 0)], "counter used outside loop"),
    "float start": ("def f(n):\n    out = []\n    x = 0.0\n    while x < n:\n        out.append(x)\n        x += 1\n    return out", [(3,)], "counter start not simple"),
    "float bound name": ("def f(n):\n    limit = n ** 0.5\n    i = 2\n    while i <= limit:\n        if n % i == 0:\n            return False\n        i += 1\n    return True", [(17,), (9,)], "bound or start may be a float"),
    "range redefined": ("def f(xs):\n    range = max(xs) - min(xs)\n    t = 0\n    i = 0\n    while i < len(xs):\n        t += xs[i] * range\n        i += 1\n    return t", [([1, 5],)], "range or len redefined"),
    "list grows via alias": ("def f(xs):\n    xs = list(xs)\n    ys = xs\n    i = 0\n    while i < len(xs):\n        if i == 0:\n            ys.append(9)\n        i += 1\n    return len(xs)", [([1, 2],)], "list in len() may change through an alias or helper"),
    "list grows via helper": ("def f(n):\n    queue = [0]\n    order = []\n    def push(v):\n        if v < n:\n            queue.append(v)\n    i = 0\n    while i < len(queue):\n        order.append(queue[i])\n        push(queue[i] + 1)\n        i += 1\n    return order", [(4,)], "list in len() may change through an alias or helper"),
    "class body": ("class C:\n    t = 0\n    i = 0\n    while i < 3:\n        t += i\n        i += 1\ndef f():\n    return C.t, getattr(C, 'i', None)", [()], "counter is a class attribute"),
    "match capture": ("def f(n):\n    out = []\n    i = 0\n    while i < n:\n        match out:\n            case [*_, n] if False:\n                pass\n            case _:\n                out.append(i)\n        i += 1\n    return out", [(3,)], "match statement in body"),
    "else clause": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        i += 1\n    else:\n        t = 1\n    return t", [(3,)], "has else"),
    "closure": ("def f(n):\n    fs = []\n    i = 0\n    while i < n:\n        fs.append(lambda: i)\n        i += 1\n    return len(fs)", [(3,)], "counter captured by closure"),
    # found by the second review (Codex, 25 Nov)
    "same list passed twice": ("def f(xs, ys):\n    t = 0\n    i = 0\n    while i < len(xs):\n        t += 1\n        ys.pop()\n        i += 1\n    return t", [([1, 2, 3, 4], list(range(20)))], "list in len() may change through an alias or helper"),
    "bound rebound by except": ("def f(n):\n    i = 0\n    t = 0\n    while i < n:\n        try:\n            t += 1\n        except ValueError as n:\n            pass\n        i += 1\n    return t", [(3,)], "bound changes in body"),
    "continue in inner else": ("def f(n):\n    t = 0\n    i = 0\n    while i < n:\n        t += 1\n        if t > 9:\n            break\n        for _ in []:\n            pass\n        else:\n            if t < 5:\n                continue\n        i += 1\n    return t", [(3,)], "continue in body"),
    "other comparison": ("def f(n):\n    t = 0\n    i = 0\n    while i != n:\n        t += 1\n        i += 1\n    return t", [(3,)], "other comparison"),
    "global counter": ("i = 0\ndef f(n):\n    global i\n    t = 0\n    while i < n:\n        t += 1\n        i += 1\n    return t", [(3,)], "global or nonlocal counter or bound"),
}


@pytest.mark.parametrize("name", REWRITTEN_LIVENESS)
def test_liveness_is_what_accepts_these(name):
    assert normalise_loops(REWRITTEN_LIVENESS[name][0], liveness=False)[1]["refused: counter used outside loop"] >= 1


@pytest.mark.parametrize("name", [*REWRITTEN, *REWRITTEN_LIVENESS])
def test_rewritten_loops_behave_the_same(name):
    source, cases = (REWRITTEN | REWRITTEN_LIVENESS)[name]
    new, stats = normalise_loops(source)
    assert "while" not in new and stats["rewritten"] == stats["while"] >= 1
    for args in cases:
        assert run(new, *args) == run(source, *args)


@pytest.mark.parametrize("name", REFUSED)
def test_unsafe_loops_are_left_alone(name):
    source, cases, reason = REFUSED[name]
    new, stats = normalise_loops(source)
    assert stats["rewritten"] == 0 and stats["refused: " + reason] == 1
    for args in cases:
        assert run(new, *args) == run(source, *args)


@pytest.mark.parametrize("name", [*REWRITTEN, *REWRITTEN_LIVENESS, *REFUSED])
def test_idempotent(name):
    source = (REWRITTEN | REWRITTEN_LIVENESS | REFUSED)[name][0]
    once = normalise_loops(source)[0]
    assert normalise_loops(once)[0] == once


def test_initialiser_is_removed_and_range_is_minimal():
    new, _ = normalise_loops("i = 0\nwhile i < 10:\n    print(i)\n    i += 1\n")
    assert new == "for i in range(10):\n    print(i)"


def test_same_list_twice_is_the_case_the_guard_exists_for():
    source = REFUSED["same list passed twice"][0]
    xs = [1, 2, 3, 4]
    assert run(source, xs, xs) == 2  # a rewrite would read len(xs) once and return 4


def test_unparsable_source_is_returned_unchanged():
    assert normalise_loops("def f(:\n")[0] == "def f(:\n"
