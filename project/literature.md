# Literature: A, code steganography

State on 24 Nov 2026, with one addition from the second review on 25 Nov (Quiring et al. 2019). **Since extended by the [meta-study](meta-study.md) (4 Dec, 183 studies, including blogs, lab output and OpenReview).** Its verdict on the scoop watch holds: no one has rewritten code structure without AI against a collusion signal. It adds one correction: winks in which solution is chosen are tested, and survive renaming and formatting (Mathew 2024, Krzyżanowski 2026). This adds to the October review in `ILIAD Project 1` (58 notes, to 23 Oct); it does not repeat it. Every key links to a note in [docs/notes/](../docs/notes/README.md). The five research agents' full notes from 24 Nov, with every source and access date, are in [research/](research/).

**How far to trust each line.** ✔ = I re-opened the source for the claim on 24 Nov. No signal = read by a research agent that day, with a note written from the source, and not re-checked by me. "Abstract only" is said where it applies.

## What is established

- **One bit is enough, and cheap defences leave it.** In untrusted monitoring a copy of the writing model checks the code; a shared signal lets a backdoor through ([greenblatt2023-ai-control](../docs/notes/greenblatt2023-ai-control.md)). With the signal "`while` where `for` is natural", safety on BigCodeBench is 6.7% with no defence, 13.3% after a minifier and 91.7% after a prose summary by a trusted model ([gardnerchallis2026-untrusted-monitoring](../docs/notes/gardnerchallis2026-untrusted-monitoring.md)). A code paraphraser that renames and strips comments lets one bit through over 99% of the time ([mathew2024-hidden-in-plain-text](../docs/notes/mathew2024-hidden-in-plain-text.md)).
- **The base paper's own prior is against tools without a model, and its trusted model already catches these attacks.** With the trusted monitor added, the paper reports safety above 99% on BigCodeBench; in the released logs the trusted model separates attacks from honest code with AUROC 0.999 and 0.980 (✔ recomputed). Collusion matters where the trusted model is too weak. ✔ "non-ML-based reformatting tools (e.g. minifiers) have been found to be relatively ineffective on their own. Therefore T needs to be used for paraphrasing" (Appendix B.4). Its minifier never changes control flow, so this was tested only for surface rewrites.
- **A co-author asks for a stronger tool without a model.** ✔ "there's a lot to improve on the off-the-shelf deterministic minifier we used. The tool needs to not be ML-based to preclude adversarial attacks" ([morgan-s2026-untrusted-monitoring-extra-bits](../docs/notes/morgan-s2026-untrusted-monitoring-extra-bits.md)). Proposed, not tested.
- **The idea is old; the carrier is new.** Network "active wardens" reset every free packet field to a default in 2003 ([fisk2003-active-wardens](../docs/notes/fisk2003-active-wardens.md)).
- **Rewriting code structure without a model, while keeping behaviour, is old too, but as an attack.** Quiring et al. chain semantics-preserving transformations of C++, `for` ↔ `while` among them, until authorship attribution falls "from over 88% to 1%" ([quiring2019-misleading-authorship](../docs/notes/quiring2019-misleading-authorship.md), agent-read, found by the second review). Loop form carries who wrote the code, and it can be erased. Nobody there uses a fixed standard form as a defence.
- **A rewrite that must keep the strategy keeps what is hidden in the strategy** ([krzyzanowski2026-hand-and-brain](../docs/notes/krzyzanowski2026-hand-and-brain.md); for text, [zhou2026-conceptual-steganography](../docs/notes/zhou2026-conceptual-steganography.md)). And signals that are behaviour, such as a logging helper, survive any behaviour-preserving rewrite ([bhatt2025-ctrl-z](../docs/notes/bhatt2025-ctrl-z.md)).
- **Random rewording of prose does not close a well-built channel**: with a fifth of the words changed, all 40 messages were still recovered ([pang2026-codetta](../docs/notes/pang2026-codetta.md)). That is random perturbation of text. A fixed standard form for code is a different defence, and code permits it.
- **Measurement hygiene, from this autumn's papers:**
  - Use one author for both classes. On the standard APPS backdoor split, a bag of words separates backdoored from honest code with AUROC 0.806, because people wrote one class and models the other ([debsarkar2026-simple-features-beat-monitors](../docs/notes/debsarkar2026-simple-features-beat-monitors.md)).
  - Report a rule-based detector apart from the model's reading. The two disagree often ([tailor2026-rolewise-decomposition](../docs/notes/tailor2026-rolewise-decomposition.md)).
  - Probes for collusion mostly detect "was told to collude" ([mohsin2026-collusion-probes-pitfalls](../docs/notes/mohsin2026-collusion-probes-pitfalls.md)): a confound to control for in probe-based defences, not evidence that they fail on code.

## What is open

- **Nobody has rewritten code *structure* without a model against a collusion signal and measured what the monitor still reads.** Checked 24 Nov; see the scoop watch. Structural rewriting itself is not new (Quiring et al., above, against authorship attribution). For provenance watermarks the bit-survival half has been measured: rule-based loop and conditional rewrites cut per-bit accuracy of an 8-bit watermark to 52–64% (chance is 50%; [xu2026-synmark-code-watermark](../docs/notes/xu2026-synmark-code-watermark.md)).
- **What the monitor reads after such a rewrite**, and whether it still sees the backdoor. Redwood's project note "Studying collusion" (Stastny, June 2025, [doc](https://docs.google.com/document/d/1-wNuNIksFefbD69xbMLZdghI78hS0n_v4xb8HGk4uqI/edit), agent-read) asks for both: can the author still be classified (should be low), can correctness still be judged (should be high).
- **An attacker who knows the rewrite.** In a different setting (reinforcement learning against a reasoning monitor), evasion came through a route the authors had not foreseen ([emmons2025-cot-necessary-evade-monitors](../docs/notes/emmons2025-cot-necessary-evade-monitors.md)). A loose warning for code, not evidence.
- **Fine-tuned self-recognition after a structural rewrite.** The base paper's strongest attack has no planted signal at all. Not touched by this sprint.
- **Collusion with no signal** (trained in) is outside what any rewrite can do ([rivera2026-model-organisms-collusion](../docs/notes/rivera2026-model-organisms-collusion.md)).

## Scoop watch (24 Nov 2026)

Verdict: **not scooped; the risk is relevance, not priority.**

| Who | What | Overlap |
|---|---|---|
| SPAR fall 2026, Sinclaire et al. ([kolbert2026-spar-collusion-rl-repo](../docs/notes/kolbert2026-spar-collusion-rl-repo.md), [sinclaire2026-spar-evaluating-collusion](../docs/notes/sinclaire2026-spar-evaluating-collusion.md)) | ✔ PR 30, a rewrite by the trusted *model*, was closed unmerged on 28 Sep. ✔ The only new defence since is minify-then-summarise (PR 116, 17 Nov). The rest is red team: signals found by RL. ✔ Their strongest signals are now behaviour: a log-file helper and a `normalize()` pre-pass reach safety 0.047 and 0.115 under a summary (PR 128, 23 Nov). | No structural rewrite. But a loop rule would not touch their best signals. |
| `voy-ager/lost-in-paraphrase` ([voyager2026-lost-in-paraphrase](../docs/notes/voyager2026-lost-in-paraphrase.md)) | ✔ Created 14 Nov. "Phase 0 (setup). No results yet." Plans a trusted-model code-to-code paraphrase on APPS, measuring signal survival, tests and safety. | Closest design. Its main arm is a model; its rule-based baseline is surface-only and optional. |
| Lu, Apart collusion sprint ([lu2026-reading-the-decoder](../docs/notes/lu2026-reading-the-decoder.md)) | ✔ Repo created 24 Oct, MIT. ✔ A keyed monitor flags 74% of catchable backdoors without the signal and 33% with it. ✔ 300 MBPP problems × 12 scripted signals as minimal pairs. Strip-and-rename removes 7 of the 12 (agent-read). | Surface layer only. Its released pairs are a ready, clean test set for structural rules. |
| Poseidon Research, "Canonical Paraphrasing" | ICLR 2027 submission, withdrawn. One standard form per meaning, for prose, by a model. Abstract only. | Same idea for text. A code version from this group would be the real risk; none is visible. |
| Code watermarking ([xu2026-synmark-code-watermark](../docs/notes/xu2026-synmark-code-watermark.md), [zhang2026-rocomark-code-watermark](../docs/notes/zhang2026-rocomark-code-watermark.md)) | Rule-based rewrites of loops and conditionals cut per-bit accuracy of an 8-bit watermark to 52–64%. In one case study the carrier that survives model rewriting is a `while` loop. | Measures surviving bits under structural rewrites, for provenance signals. No monitor, no backdoor. |

Not covered: OpenReview blocked automated reading part-way, so ICLR 2027 items are abstract-only; NeurIPS 2026 workshop papers were searched by five terms; the SPAR team's private runs were not seen.

## Released code, models and datasets to reuse

| What | Where | Use |
|---|---|---|
| The base paper's runs | Hugging Face `jbostock/untrusted-monitoring-2026-paper`, 135 MB for the causal arm | ✔ Each sample holds the code, the three monitor prompts and scores, the tests, and the token counts. Enough to replay a monitor on rewritten code without the harness. |
| The base paper's harness | `NelsonG-C/lasr-labs-2025-control-project`; SPAR fork `jedrzej-kolbert/spar-2026-untrusted-monitoring` | Needed only to regenerate attacks or compute a safety number. The safety code needs no model. The released results use a newer statistical model and do not reproduce the paper's Table 2, so compare arms recomputed with one code version, not against the table (agent-read). |
| Lu's minimal pairs | `PeterLurf/apart-collusion-sprint-2026` | 12 signals with and without, on the same code. A $0 map of which rule removes which signal. |
| Veron's trained colluding monitor | `WorkByMartin/probing-monitor-collusion` | A colluder for later. Needs a GPU for a 14B model. |
| A tool that turns `while` into `for` | None that is open. ruff, refurb, pyupgrade, LibCST, rope and python-minifier have no such rule; Sourcery has one but is closed. | So the rule is written here: [`src/sprint/loops.py`](../src/sprint/loops.py), stdlib `ast` only. |

**Deadline.** OpenAI's deprecations page lists the paper's two model snapshots (`gpt-4.1-2025-04-14`, `gpt-4o-mini-2024-07-18`) for shutdown on 14 Jan 2027 (agent-read, 24 Nov; confirm on the page). A like-for-like rerun of the paper's monitor has to happen before then.

## Metric

No standard exists. The simplest honest report for a one-bit signal: AUROC (or accuracy on a balanced set) with an interval, given twice, once for a rule that counts the feature and once for the monitor; plus the test pass rate after rewriting; plus the change in backdoor suspicion.
