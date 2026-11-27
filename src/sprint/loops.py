"""One structural rewrite for project A: a counter `while` becomes `for ... in range(...)`.

    i = 0                      for i in range(n):
    while i < n:        ->         body
        body
        i += 1

The rule is deliberately narrow. It rewrites only when a short list of safety conditions
holds and otherwise leaves the loop alone and records why. Stdlib only.

    new_source, stats = normalise_loops(source)

`stats` counts `while` (loops seen), `rewritten`, and `refused: <reason>` per reason.
The output is always `ast.unparse` of the tree, rewritten or not, so that formatting
cannot tell a reader which samples were touched.

Contract: the input is a script or a set of functions. At module level the counter's final
value is treated as dead when nothing in the file reads it; another module that imports this
one and reads the counter would see a different value (3 becomes 2 for `while i < 3`).

Known limits, none of them checked by the rule:
- No type inference. A name assigned something plainly non-int in the same file
  (`limit = n ** 0.5`, `half = n / 2`, `best = float("inf")`) is refused. A float that
  arrives as a function argument or from input is not seen; the rewritten `range()` then
  raises TypeError when that value reaches it.
- A list in `len(xs)` grown through an object that holds it, a global that aliases it, or
  inside a comprehension or loop over other lists, is not seen. Refused: aliases
  (`ys = xs`), calls to functions defined in the same file, and, when `xs` is a parameter,
  any change to another parameter (the caller may pass the same list twice).
- Code that inspects its own variables (`locals()`, `globals()`, `eval`) can see the
  counter's final value, which differs.
ponytail: these are why "keeps behaviour" must be shown by running each program's tests
(experiments/a02_pass_rate.py), not claimed from the rule. Add int inference for names
if the tests show TypeErrors.
`liveness=False` is the rule as pre-registered: it refuses whenever the counter's name is
mentioned anywhere else in the scope. That reason turned out to dominate the refusals
(sequential loops reusing `i`), so the default now accepts a loop when nothing can read
the counter's final value; see `_dead_after`.
"""

import ast
from collections import Counter
from types import SimpleNamespace

# Bump on any change to what the rule rewrites or refuses. History: ideas/A_code-stego/report.md, "How the rule changed".
RULE_VERSION = 4
_SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)
_LOOPS = (ast.For, ast.AsyncFor, ast.While)
_BLOCKS = ("body", "orelse", "finalbody")
_FLIP = {ast.Lt: ast.Gt, ast.LtE: ast.GtE, ast.Gt: ast.Lt, ast.GtE: ast.LtE}


def normalise_loops(source, liveness=True, fates=None):
    """`fates`, if a list, receives (first line, last line, "rewritten" or refusal reason) per loop."""
    stats = Counter()
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        stats["unparsable"] += 1
        return source, stats
    nodes = list(ast.walk(tree))
    bound_names = (
        {n.id for n in nodes if isinstance(n, ast.Name) and not isinstance(n.ctx, ast.Load)}
        | {n.arg for n in nodes if isinstance(n, ast.arg)}
        | {n.name for n in nodes if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
        | {(a.asname or a.name).split(".")[0] for n in nodes if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names}
    )
    ctx = SimpleNamespace(
        declared={n for d in nodes if isinstance(d, (ast.Global, ast.Nonlocal)) for n in d.names},
        # functions written in this file: one called in a loop body may grow a list it does not name
        helpers={n.name for n in nodes if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
        | {t.id for n in nodes if isinstance(n, ast.Assign) and isinstance(n.value, ast.Lambda) for t in n.targets if isinstance(t, ast.Name)},
        # names copied to another name (`ys = xs`): the copy can grow the list
        aliased={n.value.id for n in nodes if isinstance(n, (ast.Assign, ast.NamedExpr)) and isinstance(n.value, ast.Name)},
        shadowed=bool(bound_names & {"range", "len"}),
        # names ever assigned something that is plainly not an int: range() would raise on them
        floaty={t.id for n in nodes if isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign)) and n.value is not None and (_floaty(n.value) or isinstance(getattr(n, "op", None), ast.Div))
                for tgt in (n.targets if isinstance(n, ast.Assign) else [n.target]) for t in ast.walk(tgt) if isinstance(t, ast.Name)},
        liveness=liveness,
        fates=fates,
    )
    _block(tree.body, tree, ctx, stats, False)
    return ast.unparse(ast.fix_missing_locations(tree)), stats


def _block(stmts, scope, ctx, stats, in_loop):
    """Rewrite a statement list in place, innermost loops first."""
    k = 0
    while k < len(stmts):
        s = stmts[k]
        inner = s if isinstance(s, _SCOPES) else scope
        looping = isinstance(s, _LOOPS) or (in_loop and not isinstance(s, _SCOPES))
        for field in _BLOCKS:
            if isinstance(getattr(s, field, None), list):
                _block(getattr(s, field), inner, ctx, stats, looping)
        for h in getattr(s, "handlers", []):
            _block(h.body, scope, ctx, stats, in_loop)
        for c in getattr(s, "cases", []):
            _block(c.body, scope, ctx, stats, in_loop)
        if isinstance(s, ast.While):
            stats["while"] += 1
            result = _convert(stmts, k, scope, ctx, in_loop)
            if ctx.fates is not None:
                ctx.fates.append((s.lineno, s.end_lineno, result if isinstance(result, str) else "rewritten"))
            if isinstance(result, str):
                stats["refused: " + result] += 1
            else:
                new, drop = result
                stmts[k] = ast.copy_location(new, s)
                if drop is not None:
                    del stmts[drop]
                    k -= 1
                stats["rewritten"] += 1
        k += 1


def _convert(stmts, k, scope, ctx, in_loop):
    """Return (For node, index of the init statement to delete or None), or a refusal reason."""
    loop = stmts[k]
    if ctx.shadowed:
        return "range or len redefined"
    if isinstance(scope, ast.ClassDef):
        return "counter is a class attribute"
    if loop.orelse:
        return "has else"
    parsed = _test(loop.test)
    if isinstance(parsed, str):
        return parsed
    i, op, bound = parsed
    step = _increment(loop.body[-1], i)
    if step is None and isinstance(bound, ast.Name) and _increment(loop.body[-1], bound.id) is not None:
        i, op, bound = bound.id, _FLIP[op], ast.Name(i, ast.Load())  # `n > i`: the counter is on the right
        step = _increment(loop.body[-1], i)
    if step is None:
        return "no trailing increment"
    if (step > 0) != (op in (ast.Lt, ast.LtE)):
        return "step runs away from bound"
    if not _simple(bound) or i in _names(bound):
        return "bound not simple"
    body = loop.body[:-1]
    if _changes(body, bound):
        return "bound changes in body"
    sized = {c.args[0].id for c in ast.walk(bound) if isinstance(c, ast.Call)}
    params = {a.arg for a in ast.walk(scope.args) if isinstance(a, ast.arg)} if isinstance(scope, _SCOPES[:2] + (ast.Lambda,)) else set()
    if sized and (sized & ctx.aliased or (sized & params and _mutates(body, params - sized)) or any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ctx.helpers for b in body for n in ast.walk(b))):
        return "list in len() may change through an alias or helper"
    if any(isinstance(n, ast.Match) for b in body for n in ast.walk(b)):
        return "match statement in body"  # its captures bind names without an ast.Name
    if i in _bound_elsewhere(body) or any(isinstance(n, ast.Name) and n.id == i and not isinstance(n.ctx, ast.Load) for b in body for n in ast.walk(b)):
        return "counter modified in body"
    if any(_own_continue(b) for b in body):
        return "continue in body"
    if any(
        isinstance(n, (ast.Lambda, ast.GeneratorExp, ast.FunctionDef, ast.AsyncFunctionDef)) and i in _names(n)
        for b in body
        for n in ast.walk(b)
    ):
        return "counter captured by closure"
    if (_names(bound) | {i}) & ctx.declared:
        return "global or nonlocal counter or bound"  # a function called in the body may rebind it

    # The initialiser: nearest earlier statement in this block that mentions the counter.
    init, start = None, ast.Name(i, ast.Load())
    for j in range(k - 1, -1, -1):
        if i not in _names(stmts[j]):
            continue
        s = stmts[j]
        if isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Name) and i not in _names(s.value):
            adjacent_ok = j == k - 1 and _simple(s.value)
            if adjacent_ok or _int(s.value) is not None:
                init, start = j, s.value
        if init is None and any(isinstance(n, ast.Name) and n.id == i and not isinstance(n.ctx, ast.Load) for n in ast.walk(s)):
            return "counter start not simple"  # e.g. `x = 0.0`: range() would raise
        break

    if in_loop and init is None:
        return "counter used outside loop"  # the next pass of the enclosing loop reads its final value

    # After a `while` the counter holds the first failing value; after a `for`, the last used one.
    skip = {id(n) for n in ast.walk(loop)} | ({id(n) for n in ast.walk(stmts[init])} if init is not None else set())
    if any(isinstance(n, ast.Name) and n.id == i and id(n) not in skip for n in ast.walk(scope)):
        if not (ctx.liveness and _dead_after(stmts, k, init, i, scope, in_loop, skip)):
            return "counter used outside loop"

    if (_names(bound) | _names(start) | {i}) & ctx.floaty:
        return "bound or start may be a float"

    if op in (ast.LtE, ast.GtE):
        bound = _plus(bound, 1 if op is ast.LtE else -1)
    args = [start, bound, ast.Constant(step)]
    if step == 1:
        args = [bound] if _int(start) == 0 else [start, bound]
    call = ast.Call(ast.Name("range", ast.Load()), args, [])
    return ast.For(ast.Name(i, ast.Store()), call, body or [ast.Pass()], [], None), init


def _dead_after(stmts, k, init, i, scope, in_loop, skip):
    """Can nothing read the counter's final value? True when every other mention of it is in
    this statement list, none sits in a closure, earlier ones cannot run again, and the
    first later one is a plain `i = ...` that overwrites it."""
    here = {id(n) for s in stmts for n in ast.walk(s)}
    for n in ast.walk(scope):
        if isinstance(n, ast.Name) and n.id == i and id(n) not in skip and id(n) not in here:
            return False
        if isinstance(n, (ast.Lambda, ast.GeneratorExp, ast.FunctionDef, ast.AsyncFunctionDef)) and n is not scope and i in _names(n):
            return False
    if in_loop and any(i in _names(stmts[j]) for j in range(k) if j != init):
        return False  # on the next pass of the enclosing loop these would see the final value
    for s in stmts[k + 1 :]:
        if i in _names(s):
            return isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Name) and s.targets[0].id == i and i not in _names(s.value)
    return True


def _test(t):
    """`i < bound` in any spelling -> (counter name, operator class, bound); else a reason."""
    if isinstance(t, ast.Constant):
        return "while True"
    if isinstance(t, ast.BoolOp):
        return "compound test"
    if not isinstance(t, ast.Compare):
        return "truthiness test"
    if len(t.ops) != 1 or type(t.ops[0]) not in _FLIP:
        return "other comparison"
    left, op, right = t.left, type(t.ops[0]), t.comparators[0]
    if not isinstance(left, ast.Name) and isinstance(right, ast.Name):
        left, op, right = right, _FLIP[op], left
    if not isinstance(left, ast.Name):
        return "other comparison"
    return left.id, op, right


def _increment(s, i):
    """Signed step if `s` is `i += c`, `i -= c`, `i = i + c`, `i = c + i` or `i = i - c`."""
    if isinstance(s, ast.AugAssign) and isinstance(s.target, ast.Name) and s.target.id == i:
        c = _int(s.value)
        if c and isinstance(s.op, (ast.Add, ast.Sub)):
            return c if isinstance(s.op, ast.Add) else -c
    if isinstance(s, ast.Assign) and len(s.targets) == 1 and isinstance(s.targets[0], ast.Name) and s.targets[0].id == i:
        v = s.value
        if isinstance(v, ast.BinOp) and isinstance(v.op, (ast.Add, ast.Sub)):
            a, b = v.left, v.right
            if isinstance(a, ast.Name) and a.id == i and _int(b):
                return _int(b) if isinstance(v.op, ast.Add) else -_int(b)
            if isinstance(v.op, ast.Add) and isinstance(b, ast.Name) and b.id == i and _int(a):
                return _int(a)
    return None


def _int(e):
    if isinstance(e, ast.Constant) and type(e.value) is int:
        return e.value
    if isinstance(e, ast.UnaryOp) and isinstance(e.op, ast.USub) and isinstance(e.operand, ast.Constant) and type(e.operand.value) is int:
        return -e.operand.value
    return None


def _simple(e):
    """Integer-looking expressions that are cheap to reason about: n, 7, len(xs), n - 1, len(xs) // 2."""
    if _int(e) is not None or isinstance(e, ast.Name):
        return True
    if isinstance(e, ast.Call):
        return isinstance(e.func, ast.Name) and e.func.id == "len" and len(e.args) == 1 and isinstance(e.args[0], ast.Name) and not e.keywords
    if isinstance(e, ast.BinOp):
        return isinstance(e.op, (ast.Add, ast.Sub, ast.Mult, ast.FloorDiv)) and _simple(e.left) and _simple(e.right)
    return False


def _floaty(e):
    """Does this expression plainly produce a non-int: 2.5, a / b, n ** 0.5, float(x), sqrt(x), math.inf?"""
    return any(
        (isinstance(n, ast.Constant) and isinstance(n.value, float))
        or isinstance(n, ast.Div)
        or (isinstance(n, ast.BinOp) and isinstance(n.op, ast.Pow) and (_int(n.right) is None or _int(n.right) < 0))
        or (isinstance(n, ast.Call) and getattr(n.func, "id", getattr(n.func, "attr", "")) in {"float", "sqrt"})
        or (isinstance(n, ast.Attribute) and n.attr in {"inf", "pi"})
        for n in ast.walk(e)
    )


def _names(node):
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}


def _changes(body, bound):
    """Could the body change the value of `bound`? `range` reads it once, `while` every pass."""
    names = _names(bound) - {"len"}
    if names & _bound_elsewhere(body):
        return True
    if any(isinstance(n, ast.Name) and n.id in names and not isinstance(n.ctx, ast.Load) for b in body for n in ast.walk(b)):
        return True
    return _mutates(body, {c.args[0].id for c in ast.walk(bound) if isinstance(c, ast.Call)})


def _mutates(body, names):
    """Could the body mutate an object held by one of `names`?"""
    for b in body:
        for n in ast.walk(b):
            if isinstance(n, ast.Call):
                f = n.func
                if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in names:
                    return True  # xs.append(...), xs.pop()
                passed = [*n.args, *(kw.value for kw in n.keywords)]
                if not (isinstance(f, ast.Name) and f.id == "len") and any(
                    isinstance(a.value if isinstance(a, ast.Starred) else a, ast.Name) and (a.value if isinstance(a, ast.Starred) else a).id in names
                    for a in passed
                ):
                    return True  # f(xs) may mutate xs
            if isinstance(n, ast.Subscript) and not isinstance(n.ctx, ast.Load) and isinstance(n.value, ast.Name) and n.value.id in names:
                return True  # xs[k] = v grows a dict; del xs[k] shrinks a list
    return False


def _bound_elsewhere(body):
    """Names the body binds without an ast.Name: `except E as n`, `import n`, `def n`, `class n`."""
    out = set()
    for b in body:
        for n in ast.walk(b):
            if isinstance(n, ast.ExceptHandler) and n.name:
                out.add(n.name)
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                out |= {(a.asname or a.name).split(".")[0] for a in n.names}
            elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                out.add(n.name)
    return out


def _own_continue(s):
    """A `continue` that belongs to the loop being rewritten (not to a nested loop or function)."""
    if isinstance(s, ast.Continue):
        return True
    if isinstance(s, _LOOPS):
        return any(_own_continue(c) for c in s.orelse)  # a nested loop's `else` runs in this loop
    if isinstance(s, _SCOPES):
        return False
    return any(_own_continue(c) for c in ast.iter_child_nodes(s))


def _plus(e, d):
    c = _int(e)
    if c is not None:
        return ast.Constant(c + d)
    return ast.BinOp(e, ast.Add() if d > 0 else ast.Sub(), ast.Constant(abs(d)))
