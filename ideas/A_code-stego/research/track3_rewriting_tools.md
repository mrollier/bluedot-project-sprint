> Research notes written by a Claude research agent on 24 Nov 2026 for project A. Raw working notes: the vetted summary is in [../literature.md](../literature.md). Local scratch paths mentioned below no longer exist.

# Track 3: off-the-shelf tools for deterministic structural rewriting of Python

Researched 24 Nov 2026. Everything under "Cited Findings" was read from the tool's own docs, README, PyPI metadata or source on that day. Nothing was installed and no downloaded code was run. Versions are the latest on PyPI on 24 Nov 2026. Items I could not check are marked **unconfirmed** or listed under "Gaps".

Short answer: no maintained open-source tool rewrites a counter `while` into `for ... in range`. The one tool that has the rule is Sourcery (`while-to-for`), which is proprietary and needs a login. Write the rule yourself with stdlib `ast`; budget about 100 lines plus tests, not 50.

---

## 1. Loop normalisation: does any maintained tool rewrite `while` counter loops to `for`/`range` (or the reverse)?

### Takeaway
Only Sourcery's closed-source `while-to-for` rule does it. Ruff, refurb, pyupgrade, flake8-simplify, pylint, LibCST's shipped codemods, rope and python-minifier do not, and the rest (Bowler, `refactor`, ast-grep, Comby) are frameworks in which you would still write the rule yourself.

### Cited Findings

| Tool (version, date) | while→for rule? | Autofix? | What it actually has | Source |
|---|---|---|---|---|
| **Sourcery** CLI 1.46.0 (2026-09-17), licence "Proprietary" | **Yes**: refactoring id `while-to-for`, "Replaces a while loop with a counter by a for loop". Documented example only: `i = 0; while i < 10: print(...); i += 1` → `for i in range(10): print(...)` | Yes, `sourcery review --fix`; `--enable TEXT` runs only the named rule | The rule page documents **no safety conditions**. Needs `sourcery login` (browser or token). Docs call it the "original refactoring tool", "still available", 212 rules. Also has `while-guard-to-condition`, `convert-to-enumerate`, `for-index-replacement`, `useless-else-on-loop` | [rule page](https://docs.sourcery.ai/reference/refactorings/python/while-to-for/), [rule catalogue](https://docs.sourcery.ai/reference/refactorings.md), [PyPI](https://pypi.org/project/sourcery/) |
| **ruff** 0.17.6 (2026-11-19) | **No**. Of about 978 table rows on the rules page, three mention `while`: ASYNC110 (sleep in a while loop, no fix), F811 (`redefined-while-unused`, unrelated), UP048 `while-one` (`while 1:` → `while True:`, preview, fix always available) | n/a | Loop-adjacent rules: SIM113 `enumerate-for-loop` (no fix), FURB148 `unnecessary-enumerate` (preview, fix sometimes), PLR1736, PLW0120 `useless-else-on-loop`, SIM110, PERF401/403, B007 | [rules page](https://docs.astral.sh/ruff/rules/), [UP048](https://docs.astral.sh/ruff/rules/while-one/) |
| **refurb** 2.3.1 (2026-04-03), GPL-3.0-only | **No**. `docs/checks.md` mentions `while` only in the "no trailing continue" check | README documents no fix option; output is messages | Runs on Python 3.10+, checks 3.7+ code | [checks.md](https://github.com/dosisod/refurb/blob/master/docs/checks.md), [README](https://github.com/dosisod/refurb) |
| **pyupgrade** 3.22.0 (2026-10-09) | **No**. README has no `while` rewrite; `range` appears only in the `six.moves.range`/`xrange` fixers | Yes (rewrites files) | Syntax modernisation only | [README](https://github.com/asottile/pyupgrade) |
| **flake8-simplify** 0.31.1 (2026-10-06) | **No** | No (flake8 plugin, reports) | SIM113 "Use enumerate instead of manually incrementing a counter", SIM110/111 any/all | [README](https://github.com/MartinThoma/flake8-simplify) |
| **pylint** 4.1.4 (2026-11-14) | **No rewrite**. Optional extension `pylint.extensions.while_used` emits `while-used (W0149)`: "Unbounded while loops can often be rewritten as bounded for loops" | No. The run docs contain no mention of a fix flag | `consider-using-enumerate (C0200)` is a message only | [extensions](https://pylint.readthedocs.io/en/latest/user_guide/checkers/extensions.html), [C0200](https://pylint.readthedocs.io/en/latest/user_guide/messages/convention/consider-using-enumerate.html), [run docs](https://pylint.readthedocs.io/en/latest/user_guide/usage/run.html) |
| **python-minifier** 3.4.0 (2026-09-29), MIT | **No**. The 17 documented options contain no loop transform | Yes | Combine Imports, Remove Pass, Hoist Literals, Remove Annotations, Rename Locals, Remove Object Base, Convert Positional-Only Arguments, Preserve Shebang, Remove Explicit Return None, Remove Builtin Exception Brackets, **Constant Folding**, **Remove Dead Branches**, Remove Literal Statements, Rename Globals, Remove Asserts, Remove Debug, Prefer Single Line. Supports Python 2.7 and 3.3–3.15 | [options index](https://dflook.github.io/python-minifier/minification_options/index.html), [README](https://github.com/dflook/python-minifier) |
| **LibCST** 1.9.0 (2026-07-29) | **No** shipped codemod | Framework | Shipped commands: add_trailing_commas, convert_format_to_fstring, convert_namedtuple_to_dataclass, convert_percent_format_to_fstring, convert_type_comments, convert_union_to_or, ensure_import_present, remove_unused_imports, rename, rename_typing_generic_aliases, strip_strings_from_types, unnecessary_format_string, fix_variadic_callable, pyre-directive commands, noop | [commands dir](https://github.com/Instagram/LibCST/tree/main/libcst/codemod/commands), [codemods.rst](https://github.com/Instagram/LibCST/blob/main/docs/source/codemods.rst) |
| **rope** 1.15.2 (2026-11-05), LGPL | **No** | Yes for its own refactorings | Rename, move, extract method, inline, change signature, sort imports, restructurings | [overview](https://github.com/python-rope/rope/blob/master/docs/overview.rst) |
| **pyrefact** (last commit 2025-08-20) | **No** in the README feature list | Yes; "entirely rule-based" | Loops → comprehensions, move constant code out of loops, delete unused functions/classes/variables/imports, dead-code removal. Tested on CPython 3.9–3.12; "does not support CPython 3.13" | [README](https://github.com/OlleLindgren/pyrefact) |
| **refactor** (isidentical) 0.6.3 (2022-10-29); last commit 2023-01-01 | No built-in rules | Framework ("AST based fragmental source code refactoring toolkit") | You write a `Rule.match()` | [README](https://github.com/isidentical/refactor), [PyPI](https://pypi.org/project/refactor/) |
| **Bowler** 0.9.0 (2020-09-17); last commit 2023-01-20 | No built-in rules | Framework | Stale | [PyPI](https://pypi.org/project/bowler/), [repo](https://github.com/facebookincubator/Bowler) |
| **fissix** 26.10.29, **ast-grep** 0.51.3 (2026-11-16) | Versions confirmed from PyPI only; rule content not inspected | Frameworks | | [fissix](https://pypi.org/project/fissix/), [ast-grep-cli](https://pypi.org/project/ast-grep-cli/) |

- The reverse direction exists in research code only: NatGen's `PythonProcessor.for_to_while` rewrites `for i in range(start, stop, step)` to `i = start` / `while i in list(range(stop)):` / body / `i += step`, inserting the increment before "terminal statements" as well. Its Python `while_to_for` is commented out and returns `success=False`. — [python_processor.py](https://github.com/saikat107/NatGen/blob/main/src/data_preprocessors/language_processors/python_processor.py), [for_while_transformation.py](https://github.com/saikat107/NatGen/blob/main/src/data_preprocessors/transformations/for_while_transformation.py)
- Refactory has a while rule in the other direction of normality: `while C: B` → `while True: if not C: break; B` (rule D1.t), plus loop guards and loop unrolling. No while→for. — [rule.py](https://github.com/githubhuyang/refactory/blob/master/basic_framework/refactoring_ast/rule.py)

### Inferences
- Sourcery is the only "option (a)". It is a poor fit for a model-free research pipeline: closed binary, account login, no documented conditions, so its coverage and safety cannot be stated in a write-up without black-box testing. Usable at most as a spot-check oracle on a handful of loops.
- ast-grep and Comby match syntax patterns; they cannot express "the counter is not assigned anywhere else in the body" or "the bound is not rebound", which is where all the risk is (my reasoning, not from their docs).
- Converting every `for` to an iterator-`while` does not jam the published signal: a counter `while` and an iterator `while` remain distinguishable. Only while→for (or range-for→counter-while) collapses the two shapes.

### Gaps
- Whether Sourcery's rule engine runs fully locally and deterministically, what it costs for private code, and what conditions `while-to-for` checks: **unconfirmed**. The command `sourcery review --fix --enable while-to-for FILE` is assembled from the documented options; I did not run it.
- Comby and 2to3-style fixer sets were not inspected. I know of no while→for fixer in them (memory only).
- ruff "fix sometimes/always available" was read from individual rule pages; the overview page only marks "fix available".

---

## 2. Other structural normalisations available as autofixes

### Takeaway
Ruff covers most of the listed hiding places with autofixes, but each rule is one-way, many fixes are only "sometimes available", and several are classed unsafe. De Morgan and unreachable-code removal are not in ruff; Sourcery and python-minifier (dead branches, constant folding) fill part of that.

### Cited Findings

Ruff 0.17.6. "Fix" and "Safety" are from each rule's own page; "no section" means the page has no "Fix safety" section and no "unsafe" wording.

| Transformation | Tool | Rule | Autofix | Tool's safety classification |
|---|---|---|---|---|
| `for`+`append` → list comprehension | ruff | [PERF401](https://docs.astral.sh/ruff/rules/manual-list-comprehension/) | sometimes | no section |
| `for` → dict comprehension | ruff | [PERF403](https://docs.astral.sh/ruff/rules/manual-dict-comprehension/) | sometimes | no section |
| identity comprehension → `list(x)` | ruff | [C416](https://docs.astral.sh/ruff/rules/unnecessary-comprehension/) | always | always unsafe |
| `map(lambda ...)` → comprehension | ruff | [C417](https://docs.astral.sh/ruff/rules/unnecessary-map/) | sometimes | unsafe (error propagation, comments) |
| `for` loop → `any()`/`all()` | ruff | [SIM110](https://docs.astral.sh/ruff/rules/reimplemented-builtin/) | sometimes | always unsafe (may drop comments) |
| `if`/`else` assignment → ternary | ruff | [SIM108](https://docs.astral.sh/ruff/rules/if-else-block-instead-of-if-exp/) | sometimes | no section |
| `else` after `return` removed | ruff | [RET505](https://docs.astral.sh/ruff/rules/superfluous-else-return/) (also RET506/507/508 for raise/continue/break) | sometimes | no section |
| assign-then-return inlined | ruff | [RET504](https://docs.astral.sh/ruff/rules/unnecessary-assign/) | always | no section |
| `if c: return True else: return False` → `return c` | ruff | [SIM103](https://docs.astral.sh/ruff/rules/needless-bool/) | sometimes | unsafe (non-bool conditions) |
| nested `if` → `and` | ruff | [SIM102](https://docs.astral.sh/ruff/rules/collapsible-if/) | sometimes | safe in preview, otherwise unsafe |
| `x = x + 1` → `x += 1` | ruff | [PLR6104](https://docs.astral.sh/ruff/rules/non-augmented-assignment/) (preview) | always | unsafe (mutable targets alias) |
| `not a == b` → `a != b` | ruff | [SIM201](https://docs.astral.sh/ruff/rules/negate-equal-op/), SIM202 | always | unsafe (custom `__eq__`/`__ne__`) |
| `not (not x)` → `x` | ruff | [SIM208](https://docs.astral.sh/ruff/rules/double-negation/) | sometimes | no section |
| constant on the left flipped (`1 == x`) | ruff | [SIM300](https://docs.astral.sh/ruff/rules/yoda-conditions/) | sometimes | no section |
| `f = lambda: ...` → `def f` | ruff | [E731](https://docs.astral.sh/ruff/rules/lambda-assignment/) | sometimes | unsafe (`__name__` changes) |
| import sorting | ruff | [I001](https://docs.astral.sh/ruff/rules/unsorted-imports/) | sometimes | no section |
| unused import removed | ruff | [F401](https://docs.astral.sh/ruff/rules/unused-import/) | sometimes | safe except in `__init__.py` |
| unused local removed | ruff | [F841](https://docs.astral.sh/ruff/rules/unused-variable/) | sometimes | unsafe (may delete comments) |
| `else` on a loop without `break` removed | ruff | [PLW0120](https://docs.astral.sh/ruff/rules/useless-else-on-loop/) | sometimes | unsafe only if the `else:` line has a comment |
| `while 1:` → `while True:` | ruff | [UP048](https://docs.astral.sh/ruff/rules/while-one/) (preview) | always | no section |
| manual counter → `enumerate` | ruff | SIM113 | **no fix** | n/a |
| De Morgan | ruff | none: no rule on the rules page matches "morgan" | n/a | n/a |
| unreachable code | ruff | none: no rule on the rules page matches "unreachable" | n/a | n/a |
| De Morgan, flip comparison, swap if/else branches, augmented assign, assign-if-exp, list/dict/set comprehension, hoist statement from loop/if, guard clauses, remove unnecessary else | Sourcery | `de-morgan`, `flip-comparison`, `swap-if-else-branches`, `aug-assign`, `assign-if-exp`, `list-comprehension`, `hoist-statement-from-loop`, `guard`, `remove-unnecessary-else` ([catalogue](https://docs.sourcery.ai/reference/refactorings.md)) | yes (`--fix`) | not documented |
| constant-condition `if` branches removed | python-minifier | [`remove_dead_branches`](https://dflook.github.io/python-minifier/minification_options/remove_dead_branches.html) | yes | n/a |
| constant folding (literal operands, only if result is shorter; no division or power) | python-minifier | [`constant_folding`](https://dflook.github.io/python-minifier/minification_options/constant_folding.html) | yes | n/a |
| imports combined | python-minifier | `combine_imports` | yes | n/a |
| unused imports removed | LibCST | `remove_unused_imports` command | yes | n/a |
| dead code, unused functions/classes/variables, loops → comprehensions | pyrefact | [README](https://github.com/OlleLindgren/pyrefact) | yes | not documented |

### Inferences
- The existing baseline (python-minifier, all options on) already folds constants and removes constant-condition branches, so those two hiding places need no new tool.
- A cheap optional second jammer is one ruff invocation with a fixed rule list, for example `ruff check --isolated --preview --fix --unsafe-fixes --select PERF401,PERF403,SIM102,SIM103,SIM108,SIM201,SIM202,SIM208,SIM300,RET504,RET505,PLR6104,PLW0120,E731,F401,F841,I001,UP048 FILE`. The flags are standard ruff CLI flags quoted from memory; I did not re-verify them today. "Unsafe" fixes need the same equivalence gate as the hand-written rule.
- These rules normalise in the idiomatic direction only and skip cases they cannot fix, so they shrink a channel rather than close it. Run ruff before python-minifier; whether its fixes still fire on minified one-line output is untested.

### Gaps
- Ruff's default classification for a fix whose page has no "Fix safety" section was not confirmed from the docs (I believe it is "safe").
- autoflake 2.4.0, vulture 2.16 and unimport 1.5.0: versions confirmed on PyPI; behaviour not inspected.
- Sourcery rule safety conditions are undocumented.

---

## 3. Research-grade Python normalisers and transform libraries

### Takeaway
None offers a usable Python while→for rule. The research code that touches loops goes the other way (for→while, unrolling, `while True` + break) to create variants, and most of it is unmaintained.

### Cited Findings

| Project | Purpose | Code public? | Python support | for↔while rule? | Last commit | Source |
|---|---|---|---|---|---|---|
| **NatGen** (Chakraborty et al., FSE 2022) | "De-naturalising" transforms for pre-training | Yes | tree-sitter 0.19.0, token-level rewriting | for→while for `range` loops only; **Python while→for is commented out** and returns failure | 2023-01-13 | [repo](https://github.com/saikat107/NatGen) |
| **ReCode** (Amazon, arXiv:2212.10264) | Robustness benchmark, 30+ perturbations | Yes | Python 3.8; "code syntax perturbations based on natgen" | Inherits NatGen's; its own rule list not inspected | 2023-08-16 | [repo](https://github.com/amazon-science/recode) |
| **Refactory** (Hu et al., ASE 2019) | Student-program repair by refactoring correct solutions into variants | Yes | "implemented in Python 3.7", stdlib `ast` | No. Rules: A if/else restructuring, B dummy conditionals, C loop guards, D `while C` → `while True` + break and while→if, E loop unrolling | 2022-08-16 | [repo](https://github.com/githubhuyang/refactory), [rule.py](https://github.com/githubhuyang/refactory/blob/master/basic_framework/refactoring_ast/rule.py) |
| **ITAP** (Rivers & Koedinger) | Canonicalise student programs for hints | Yes; README is "Usage instructions forthcoming!" | Python version unconfirmed | No. Functions: `anonymizeNames`, `constantFolding`, `copyPropagation`, `deadCodeRemoval`, `orderCommutativeOperations`, `deMorganize`, `cleanupEquals/BoolOps/Ranges/Slices/Types/Negations`, `combineConditionals`, `collapseConditionals`, `helperFolding` | 2017-06-22 | [transformations.py](https://github.com/krivers/ITAP-django/blob/master/hintgen/canonicalize/transformations.py) |
| **RIdiom** (Zhang et al., arXiv:2207.05613) | Refactor non-idiomatic Python into nine pythonic idioms | Not checked | Python | Abstract does not mention while→for; idiom list not read | not checked | [arXiv](https://arxiv.org/abs/2207.05613) |
| **JPlag** | Token-based plagiarism detection | Yes | Python grammar listed as version 3.6, "mature", ANTLR 4; runs on Java SE 25 | No. `--normalize` token normalisation is "Supported for languages: Java, C++"; match merging is language-independent | 2026-10-05 | [README](https://github.com/jplag/JPlag) |
| **DeCoMa** (Xiao et al., ISSTA 2025, arXiv:2504.07002) | Detect and purge dataset watermarks by template abstraction | Yes ([repo](https://github.com/xiaoyuanpigo/DeCoMa)) | Python | No. It is co-occurrence statistics over abstracted templates, not a rewriter (local note `ILIAD Project 1/docs/papers/xiao2025-decoma.md`) | 2025-11-05 | [repo](https://github.com/xiaoyuanpigo/DeCoMa) |
| **ACW** (Li et al. 2024) | Watermark via 46 idempotent Python transforms, some taken from Sourcery and autopep8 (local note `li2024-acw-code-watermark.md`) | Repo holds only `README.md` and `assets` | n/a | not available | 2025-08-01 | [repo](https://github.com/boutiquelee/ACW) |
| **Orvalho & Kwiatkowska** (arXiv:2505.10443) | Five semantics-preserving mutations incl. for→while and partial unrolling | No code released (local note `orvalho2025-python-semantics-preserving-mutations.md`) | Python | for→while only | n/a | [arXiv](https://arxiv.org/abs/2505.10443) |
| **Suresh et al.** (arXiv:2403.17983) | LibCST watermark-removal attacker | not checked | Python | No: dead code, rename, insert print, wrap try/except (local note `suresh2024-code-watermark-robustness.md`) | not checked | [arXiv](https://arxiv.org/abs/2403.17983) |
| **Disappearing Ink** (arXiv:2507.05512) | Obfuscation breaks n-gram code watermarks; four obfuscators, two languages | not checked | abstract only | not stated in abstract | not checked | [arXiv](https://arxiv.org/abs/2507.05512) |
| **RoCoMark** (arXiv:2611.11399, Nov 2026) | Watermark trained against LLM rewriting attacks | not checked | abstract only | The attack is an LLM rewriter, not a rule-based canonicaliser | not checked | [arXiv](https://arxiv.org/abs/2611.11399) |

- Sağlam & Schmid's token sequence normalisation targets only dead-statement insertion and reordering, and was evaluated on Java and C/C++, not Python. — local note `ILIAD Project 1/docs/papers/saglam2025-plagiarism-detection-ai.md`; consistent with JPlag's README limiting `--normalize` to Java and C++.

### Inferences
- NatGen's for→while output (`while i in list(range(stop))`) is an odd, recognisable shape; it is an augmentation, not a normal form, and would itself be a tell.
- ITAP is the closest thing to a general Python canonicaliser (copy propagation, dead-code removal, commutative ordering, De Morgan) but is nine years stale with no usage docs. Porting it would cost more than the whole 30-hour budget.

### Gaps
- Not checked at all: Clara, Refazer, "Semantic program normalisation", ProgramTransformer, CodeTransformationTest, SrcMarker. From memory several are Java- or C-only; **unconfirmed**.
- No 2026 paper was found that proposes rule-based canonicalisation as a watermark-removal attack for Python; one standard web search only.
- ReCode's exact transform list and RIdiom's nine idioms were not read from source.

---

## 4. Cheap equivalence checking

### Takeaway
For stdin/stdout programs the only thing that works out of the box is the benchmark's own inputs: run original and rewritten program on each and compare stdout and exit status. Hypothesis, CrossHair and Atheris all need per-problem work to produce valid inputs.

### Cited Findings
- CrossHair 0.0.114 (2026-11-19, Python ≥3.9): `crosshair diffbehavior <module>.<function> <module>.<function>` compares two functions by symbolic execution; the documented examples are type-annotated functions; side effects are blocked unless allowed with `--unblock`; exceptions compared per `--exception_equivalence`. "No differences found" is reported after a bounded number of iterations, not a proof. — [diffbehavior docs](https://crosshair.readthedocs.io/en/latest/diff_behavior.html), [PyPI](https://pypi.org/project/crosshair-tool/)
- Atheris 3.1.0 (2026-06-17): coverage-guided fuzzer built on libFuzzer; the harness is a `TestOneInput(data)` function over raw bytes; supports Linux and macOS, Python 3.11–3.14; the README notes Apple Clang ships without libFuzzer, so macOS needs a separate LLVM. — [README](https://github.com/google/atheris)
- Hypothesis 6.170.17 (2026-11-20, Python ≥3.11): "The property-based testing library for Python". — [PyPI](https://pypi.org/project/hypothesis/)
- Dristi & Dwyer (arXiv:2602.15761) drive Atheris with input constraints inferred by GPT-4 and validated by a human, 1,000 inputs per APPS task; 21.65% of non-equivalent LLM refactorings still passed the benchmark's own tests (22.41% on APPS). — local note `docs/papers/dristi2026-refactoring-equivalence-fuzzing.md`; [arXiv](https://arxiv.org/abs/2602.15761)
- Orvalho & Kwiatkowska keep a mutant only if it passes the benchmark's assertions; no proof. — local note `docs/papers/orvalho2025-python-semantics-preserving-mutations.md`

### Inferences
- CrossHair does not fit APPS: the programs are scripts reading stdin, not typed functions, and I/O is a blocked side effect by default. It could fit individual BigCodeBench functions, but library-heavy code is where symbolic execution is weakest.
- Raw-byte fuzzing of an APPS program mostly produces inputs both versions reject at the first `int(input())`, so it adds little without the input constraints that cost Dristi & Dwyer an LLM plus human validation.
- The 22% escape rate is for free-form LLM refactorings. A single local rule with refuse-if-unsure conditions fails in few, loud ways (see section 5: several traps raise `TypeError` or `NameError`), so the benchmark inputs plus a unit-test file for the rule itself is a proportionate gate. Compare original against rewritten output rather than against the expected answer, so that incorrect solutions are gated too.
- Log timeouts and crashes as their own outcome; a while→for bug can turn a terminating loop into a different iteration count without crashing.

### Gaps
- Whether Dristi & Dwyer's harness or APPS constraint files are public: **unconfirmed** (not checked).
- How BigCodeBench tests are best reused for differential runs was not investigated here.

---

## 5. Known traps for while→for conversion

### Takeaway
The Python reference settles the semantics that cause most traps: the `for` iterable is evaluated once, the target is reassigned from the iterator each round, and the target is left unassigned for an empty iterable. I found no published checklist for this specific rewrite, so the trap list is my own reasoning, checked by running 17 small pairs on Python 3.9.6.

### Cited Findings
- "The `starred_expression_list` expression is evaluated once"; "The for-loop makes assignments to the variables in the target list. This overwrites all previous assignments to those variables including those made in the suite of the for-loop"; "Names in the target list are not deleted when the loop is finished, but if the sequence is empty, they will not have been assigned to at all by the loop." — [Python reference, the for statement](https://docs.python.org/3/reference/compound_stmts.html#the-for-statement)
- `while` "repeatedly tests the expression"; `continue` "goes back to testing the expression"; for both loops the `else` suite runs when the loop ends without `break`. — [Python reference, the while statement](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement)
- Sourcery's `while-to-for` page lists no conditions. — [rule page](https://docs.sourcery.ai/reference/refactorings/python/while-to-for/)
- Orvalho & Kwiatkowska do not say how their loop mutation handles `continue` or `for`-`else`. — local note `orvalho2025-python-semantics-preserving-mutations.md`

### Inferences
Own reasoning. "Observed" is the output of my demo, `while` version versus naive `for` version.

| # | Trap | Observed (while vs for) | Basis |
|---|---|---|---|
| 1 | Counter value after the loop: `while` leaves `i == n`, `for` leaves `n - 1` | `[3]` vs `[2]` | reference + demo |
| 2 | Zero iterations: `for` never assigns the target, so a later read is a `NameError` or a stale value | `[0]` vs `NameError` | reference + demo |
| 3 | Counter assigned elsewhere in the body (skip-ahead `i += 2`, reset) | `[0,1,4,5]` vs `[0..5]` | reference + demo |
| 4 | Bound rebound in the body: `while` re-tests each round, `range(n)` is fixed | `[0..4]` vs `[0,1,2]` | reference + demo |
| 5 | Bound is `len(a)` and the body grows or shrinks `a` | `[1,2,3,9]` vs `[1,2,3]` | demo |
| 6 | Float bound: `while i < 2.5` works, `range(2.5)` raises | `[0,1,2]` vs `TypeError` | demo |
| 7 | Float start or step | values vs `TypeError` | demo |
| 8 | `<=` copied as an exclusive bound (off by one) | `[1,2,3]` vs `[1,2]` | demo |
| 9 | Decrementing loop translated without a negative step | `[3,2,1]` vs `[]` | demo |
| 10 | `!=` test with a step that jumps over the bound: the `while` does not stop where `range` stops | differs | demo |
| 11 | Increment not the last statement: the body sees `i + 1` | `[1,2,3]` vs `[0,1,2]` | demo |
| 12 | `continue` before the trailing increment: the `while` skips the increment (usually an infinite loop), the `for` advances | non-terminating vs `[0,1,3]` | reference + demo |
| 13 | Closures or lambdas capturing the counter see its final value, which differs (trap 1) | `[3,3,3]` vs `[2,2,2]` | demo |
| 14 | Step is a variable rebound in the body | `[0,2,4]` vs `[0..5]` | demo |
| 15 | Bound is an object with custom comparison but no `__index__` | values vs `TypeError` | demo |
| 16 | Bound expression with side effects or a call (`while i < int(input())`): evaluated every round versus once | not run | reference |
| 17 | Counter or bound is a module global that a function called from the body rebinds; APPS solutions are mostly top-level scripts, so this is the common scope | not run | own reasoning |
| 18 | Leaving `i = 0` in front of the new `for` keeps a tell; deleting it needs trap 2 to be ruled out | n/a | own reasoning |

- Not traps (same behaviour in the demo): `break` leaves the same counter value; an exception raised mid-body leaves the same counter value; `else` clauses carry over unchanged per the reference.
- Conditions that follow for a refuse-if-unsure rule: counter is a plain local or module name with no `global`/`nonlocal` declaration anywhere; the statement immediately before the loop is `i = <int literal>`; the test is a single `i < B`, `i <= B`, `B > i` (or `>`/`>=` with a negative literal step); the last top-level body statement is `i += <int literal>` and it is the only binding of `i` in the body, including nested scopes; no `continue` belonging to this loop; no nested `def`/`lambda`/comprehension reading `i`; `B` is an int literal or a name not bound in the body, with no call in it; `i` is not read after the loop before being rebound. Otherwise leave the loop alone.
- A float bound held in a plain name (trap 6) cannot be ruled out statically; it fails loudly with `TypeError` on any input reaching the loop, so the differential gate catches it.
- Refusal is exploitable: a colluder can write a counter `while` that deliberately breaks one condition (read `i` after the loop) and the signal survives. Report the fraction of `while` loops converted, on honest and on attack solutions.

### Gaps
- No external source lists these traps for Python while→for; rows marked "demo" or "own reasoning" have no citation.
- Demo was run on Python 3.9.6 only. Script: `/private/tmp/claude-501/-Users-michielrollier-Developer-GitHub-bluedot-project-sprint/008f567a-5b92-4cfe-ad14-74a56f4f6d82/scratchpad/track3_own/traps.py` (session scratchpad, may be cleaned up).

---

## 6. Bottom line: what to reuse

### Takeaway
(c): write the rule with stdlib `ast.NodeTransformer` and `ast.unparse`. No importable library has it and the only tool that does is closed. Expect roughly 100 lines with the conditions in section 5 plus a test file built from the trap table, not 50.

### Cited Findings
- The only existing while→for autofix is Sourcery `while-to-for`: proprietary, login required, no documented conditions. — [rule page](https://docs.sourcery.ai/reference/refactorings/python/while-to-for/), [PyPI](https://pypi.org/project/sourcery/)
- Ruff 0.17.6 has no such rule among about 978 rule rows. — [rules page](https://docs.astral.sh/ruff/rules/)
- NatGen's Python while→for is commented out; Refactory, ITAP and LibCST's shipped codemods have none. — sources in sections 1 and 3
- python-minifier already regenerates source from the AST and strips comments, and already does constant folding and dead-branch removal. — [options index](https://dflook.github.io/python-minifier/minification_options/index.html)

### Inferences
- Stdlib `ast` is enough: the baseline discards comments and layout anyway, so LibCST's format preservation buys nothing and adds a dependency. `ast.unparse` needs Python ≥3.9.
- A 50-line version handles the textbook pattern and silently gets traps 1, 2, 4, 12 and 17 wrong. The conditions are most of the code.
- Reuse where it is free: (1) python-minifier stays as the baseline; (2) optionally one `ruff check --fix` call with a pinned rule list as a second, separately reported jammer; (3) the benchmark inputs as the differential gate; (4) the trap table as the rule's unit tests.
- Skip: Sourcery in the pipeline, NatGen/ReCode, ITAP, CrossHair and Atheris for APPS.

### Gaps
- The 100-line estimate is mine and untested; no prototype was written.
- Whether while→for hurts or helps the trusted monitor's reading of the code was not investigated; Orvalho & Kwiatkowska's result concerns the opposite direction (for→while and unrolling hurt output prediction).
