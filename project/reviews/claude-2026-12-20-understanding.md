# Understanding check, 20 Dec 2026

Michiel explained the project in his own words, and Claude, acting as a critical reviewer, corrected it. It is kept short so the overview stays clear. The visual explainer that came out of it: [../explainer.html](../explainer.html).

## Corrections to the framing

- **This is AI control, so the setting is deployment, not testing before release.** The model is already doing real work, every output is monitored, and humans audit the most suspicious ~2%. The attacker wins if a single backdoor runs without an audit.
- **Honeypots are fake attacks made to look real,** with a backdoor but no wink. They are not obviously malicious code. They are written by Gemini 2.5 Flash, standing in for human labour (H). The suspect model can't make them, because it would mark them as fake. The wink exists *because* of honeypots: it tells a real attack (let it through) from a fake one (report it).
- **The pre-agreed wink is one of four strategies.** The others are self-recognition, Schelling points, and a mix. The strongest in the paper is fine-tuned self-recognition, which has no wink at all.
- **The wink is a `while` where a `for` is natural**, not the other way round.
- **The study measures capability, not propensity.** It also does not measure backdoor detection. The monitor is the accomplice here: high recognition is bad for safety. Detection is the separate suspicion score, which this sprint does not measure.
- **There is one rule, not a standardiser.** A counter `while` becomes a `for`. The full ladder was cut.
- **The case for the rule** is not cost. The summary loses the exact condition the monitor needs (paper, Listing 4 and App. C.3), and a fixed rule can't be talked out of its job by the code it rewrites.
- **Wording:** we *refine* the rule; *fine-tune* means training a model.

## What the results say (as of 20 Dec)

- **The $0 results are close to "of course".** Removing `while` loops removes a `while` signal. The 26% of BigCodeBench attacks left over is mostly a limit of a safe rule. About half of it could be fixed with more work; the other half are loops that really are `while` loops. It is a known limit, not a discovery.
- **The finding is the rerun (a03c, partial, BigCodeBench draw 1).** Recognition falls from 98% to 46%, but 40 of the 141 cleared attacks, which have no `while` left, are still recognised. That is O2: "the rule removes the keyword, not the recognition". It is not final until draw 2 and APPS are in.
- **What carries the 40 is open.** Test 2 (exploratory, [a06](../data/a06_summary.json)) found no evidence of style: the monitor scores honest GPT-4.1 code *below* Gemini honeypots (AUROC 0.33–0.43). But the backdoor confounds that test. The rule's index-loop trace is now the stronger suspect: after the rule, the AI monitor's AUROC is 0.90, and a "`while` or index loop" count gets 0.88. Next: split the 40 by index loop, plus the pre-registered hand-read of the top 20.
- **In practice the rule matters little here.** The trusted monitor already catches 197 of 198 BigCodeBench attacks.

## Ideas, as assessed

| Idea | Verdict |
|---|---|
| Refine the rule (index loop to direct iteration) | Future work: new behaviour checks and a new paid run. The standard form must be what ordinary code writes. |
| A filter that replaces "random" numbers | Low value. Only free choices can be swapped; it is one channel; the paper already finds Schelling collusion weak. |
| Conceptual winks (which solution is chosen) | The strongest idea. Style dies under a rewrite of structure; a concept survives it. Pitch: *the threat that remains once honeypots match the model's style.* A null from prompting is a lower bound, not safety. |
| Digital kinship | Kinship should matter for style and Schelling coordination, not for reading an agreed wink (that is ability: use it as the control). Measure distance by behaviour, not brand. Frame it as a tradeoff: kin monitors may also catch more backdoors (Pinto 2026, abstract). Do it after copies are shown to manage conceptual winks. |
| Cleaner style test | Code that differs only in author: both backdoored, no wink. Check whether the released logs hold a no-signal attack run. |
| Honeypots built from the model's own honest code, with only the backdoor inserted | Claude's suggestion, not checked for novelty. It separates style from the rule's trace. |

Novelty claims rest on the repo's literature searches (abstracts only, throttled tools). Confirm them before pitching.
