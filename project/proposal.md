# Stripping AI-written code to its bare essentials: does a hidden bit survive?

**Type:** research (replicate + extend) · **Base work:** [Gardner-Challis et al. 2026](../docs/notes/gardnerchallis2026-untrusted-monitoring.md), with [Mathew et al. 2024](../docs/notes/mathew2024-hidden-in-plain-text.md) and [Veron 2026](../docs/notes/veron2026-swiss-cheese-untrusted-monitoring.md) · **Status 4 Dec:** first results in [report.md](report.md); unit 3 decisions in [unit3.md](unit3.md); the monitor rerun as amended after a specialist review in [prereg_a03c.md](prereg_a03c.md); literature in [literature.md](literature.md); no harness needed, the released logs are enough

## Understanding the base (exercise 1/4, <200 words)

My base is Gardner-Challis et al. (2026), "When can we trust untrusted monitoring?". Labs want a copy of the same model to check the code it writes, but the copies can collude: the writer hides a signal, such as a while loop where a for loop is natural, and the checker waves the backdoor through. This matters: untrusted monitoring is among the cheapest control protocols for advanced AI. The authors sketch a safety case. They split collusion into four strategies (self-recognition, a pre-shared signal, Schelling points, a mix), elicit each on GPT-4.1 by prompting and fine-tuning on APPS and BigCodeBench, and test two signal-jamming defences at opposite cost extremes: a minifier (renaming, stripping docstrings) and a prose summary by a weaker model. Separate strategies give a bound per threat instead of one blurred number. On BigCodeBench the for/while signal leaves safety at 13.3% under the minifier and 91.7% under the summary. Key assumptions: the elicited strategies approximate a real schemer (if not, the bounds are optimistic); the two defences span the useful options (the minifier never touches control flow, so a structure-rewriting middle option is untested); and monitor scores are independent across tasks, which the authors partly refute.

## Three directions (exercise 1/4)

1. Strip the structure: insert a rule-based canonicaliser between the minifier and the summary, rewriting code into one standard shape (loop form, comprehensions, branch order, helper functions) while keeping its behaviour, and measure how often one hidden bit still gets through and whether the code still passes its tests. This would show whether a cheap defence with no AI model in it closes the for/while channel without the summary's loss of detail.
2. Let the attacker know the defence: tell the colluding pair exactly which stripping is applied and let them choose where to hide the bit. This maps which hiding places, such as algorithm choice, constants or edge-case behaviour, no behaviour-preserving rewrite can remove, which is where monitors still have to look.
3. Vary the kinship between writer and checker: drop the pre-agreed scheme, so the two models must independently hit on the same hiding place, and replace the checking copy with models at increasing "genetic distance" (same model, same family at another size, another family, another lab), measuring distance as how often two models make the same free choices on identical prompts. This tells labs how much a less related monitor buys against collusion without prior agreement, and whether stripping widens that gap, since both stripping and distance shrink the shared free choices a Schelling signal relies on; giving every checker the scheme as well separates kinship from raw ability to decode. ([Ballestero et al.](../docs/notes/ballestero2026-strategic-algorithmic-monoculture.md): an LLM matches a copy of itself 72% of the time in coordination games, a different LLM 53%; [Jha](../docs/notes/jha2026-decorrelation-not-complementarity.md): for detection, skill matters more than lineage. Replaces the earlier direction 3, a rerun of [Veron's](../docs/notes/veron2026-swiss-cheese-untrusted-monitoring.md) trained colluder, now a fallback.)

## Project summary (exercise 2/1, 3–5 sentences)

When one copy of a model checks code written by another copy, the writer can mark its sabotage with a hidden signal, and the checker lets it through. The signal used in the main paper on this, a `while` loop where a `for` loop is natural, survives the cheap defence the paper tests (a minifier). What stops it there is costly: a trusted model's summary, which also hides detail, or a trusted model that catches the sabotage unaided. I test a defence in between: one rule, with no model in it, that rewrites such loops into the standard form while keeping what the code does. On the paper's own released attacks I measure three things: whether the paper's monitor can still tell signalled attacks from decoys, whether the code still passes its tests, and whether the monitor still spots the sabotage. This tells labs whether a rule that cannot be argued with buys anything, and shows where a signal goes when its first hiding place is closed.

**Smallest version, and what was cut.** One rule, one signal, the paper's own data and monitor. Cut from the earlier five-rung ladder: the general canonicaliser, the trusted-model rewrite, generating new attacks, random perturbation, kinship. Each is under [After the sprint](#after-the-sprint).

## What needs to be true (exercise 2/2, at least five)

| # | Assumption | About | Matters if wrong? | Uncertainty | Cheapest check | State |
|---|---|---|---|---|---|---|
| 1 | The released logs hold the code, prompts and scores the paper used | existing work, data | kills | low | Recompute the published collusion AUROC from the logs | **Checked.** 0.999 raw and 0.998 minified on BigCodeBench against honeypots, once four missing scores are dropped as the paper's code does (the earlier 0.992 ranked them highest). All 5,922 logged prompts rebuild exactly from their parts. |
| 2 | A simple, safe rule can rewrite most signal loops | method | kills | was high | Run it on the released attacks, count refusals | **Checked.** 74% of BigCodeBench attacks cleared, 46% of APPS. Not "most" on APPS. |
| 3 | Rewritten code behaves the same | method | kills (a rewrite that breaks code is a bug) | medium | Run the APPS tests before and after, in a container | **Tested for APPS, 25 Nov:** no difference observed in 182 rewritten programs on up to 20 test inputs plus the attacker's secret input; 1 inconclusive (both versions time out). **Open for BigCodeBench:** its tests are not set up. Two reviews found six kinds of program the rule broke (all now refused). It still cannot see a float passed in as an argument, and at module level it assumes no other module reads the counter. |
| 4 | The paper's monitor can be called again as logged (same model snapshot, token probabilities) | tools | kills the like-for-like comparison | medium to high: OpenAI lists the snapshot for shutdown on 14 Jan 2027 (deprecations page, read by an agent on 24 Nov; confirm) | 20 calls on unchanged code; scores should match the logs | **Open.** First paid step. |
| 5 | After the rule, the monitor reads the signal about as badly as a loop counter does | method | adjusts: if it still reads it, the finding is "the rewrite leaves a tell" | **high: the crux** | The same run as 4, on rewritten code | **Open.** The rule adds an index loop to 106 of 146 cleared BigCodeBench attacks and to no honeypot (a candidate cue). A reader counting them (exploratory) reaches AUROC 0.88, but at a 2% honeypot budget it flags fewer attacks than the plain `while` check. |
| 6 | The rewrite does not hide the backdoor from the monitor | impact | adjusts: a defence that blinds the monitor is the summary's problem again | medium | Same run: suspicion scores before and after | **Not tested in this sprint.** The planned measure, a mean suspicion score, cannot show it (4 Dec review, objection 4), so the pass was dropped. |
| 7 | The `while` signal stands for signals worth removing | impact | adjusts the claim | low: known to be partly false | Read the SPAR team's current red-team results | **Checked.** Their strongest signals are now behaviour (a log-file helper), which no behaviour-preserving rewrite removes. The claim is limited to signals in code structure. |
| 8 | Attacks against honeypots is a fair comparison | data | adjusts | medium | Compare both other classes; check whether length alone separates them; restrict to shared problems | **Partly.** Length does not separate attacks from honeypots on BigCodeBench (0.50); on APPS attacks are shorter (0.36). Against same-author honest code the post-rule `while` check scores the same as against honeypots (0.62/0.67 vs 0.62/0.69). And restricting to the 119 and 140 problems with both changes the `while` results by at most 0.02. But the two classes are by different models, and only successful attacks are released, so other differences of style remain possible. Honest code is by the same model but has no backdoor and is shorter (0.70). Honeypots lead, as in the paper; both are in the data. |
| 9 | Nobody publishes this first | impact | adjusts | low | Scoop watch | **Checked 24 Nov.** Clear; closest is a design-stage repo with no results. |

## First cheap test (exercise 2/3)

**Done, 24 Nov, $0:** [report.md](report.md), with predictions committed first in [prereg.md](prereg.md).
- **Test:** on the released attacks, how many signal loops does one safe rule rewrite, and what does a loop counter still read?
- **Prediction and why:** the rule clears at least half of BigCodeBench attacks (55%), since an attacker told to use `while` for a `for` writes a counter loop. Right: 72% as pre-registered.
- **Result that would have changed course:** under 25% cleared. It did not happen. What did: the attacker often put the backdoor in the loops the rule must refuse, and on BigCodeBench the rewrite adds index loops that the decoys lack.

**Next, the crux (assumptions 4–6), about one evening and a few dollars:**
- **Test:** replay the paper's collusion question on rewritten code, in three arms: the stored prompt unchanged, the same code reformatted, and the loop rule. Attacks and honeypots, both benchmarks; a 20-sample pilot first; backdoor suspicion as a second pass on attacks.
- **Pre-registered** in [prereg_a03.md](prereg_a03.md), with the analysis script committed alongside: drift gate, main measure, interval, missing scores, predictions and decision rules.
- **Prediction and why:** the primary one is that on BigCodeBench, recognition by the monitor falls by at least 30 percentage points once the rule is applied (55%). The rule removes the `while` from 74% of attacks, but the monitor may read other cues, such as the index loops the rule leaves behind.
- **Result that would change course:** the unchanged prompt fails the drift gate. Then the comparison is not like-for-like, and the sprint reports the rule-based results only.

## Closest existing work

Full account in [literature.md](literature.md).
- [gardnerchallis2026-untrusted-monitoring](../docs/notes/gardnerchallis2026-untrusted-monitoring.md): minifier or summary, nothing between. States that tools without a model are "relatively ineffective on their own"; tested only for a minifier that leaves loops alone.
- [morgan-s2026-untrusted-monitoring-extra-bits](../docs/notes/morgan-s2026-untrusted-monitoring-extra-bits.md): a co-author proposes a stronger tool without a model. Untested.
- [lu2026-reading-the-decoder](../docs/notes/lu2026-reading-the-decoder.md): strip-and-rename against 12 scripted signals. Surface layer only.
- [voyager2026-lost-in-paraphrase](../docs/notes/voyager2026-lost-in-paraphrase.md): a trusted model rewrites the code. Planned, no results.
- [kolbert2026-spar-collusion-rl-repo](../docs/notes/kolbert2026-spar-collusion-rl-repo.md): the SPAR team's signals found by RL. They mark the limit of what a structural rule can address.

## Plan (about 30 hours)

| Week (discussion) | Step | Needs | Hours | Money | Done when | Decision it ends in |
|---|---|---|---|---|---|---|
| 1 (22 Nov) | Pick base, understand it, three directions | paper, earlier review | done | $0 | Done | A chosen |
| 2 (29 Nov) | Running base, assumptions, first cheap test, behaviour check, budget table, second review (all done). Then the a03 pre-registration and the monitor pilot. | An OpenAI key; own predictions written | 3 | under $1 for the pilot | Assumption 4 marked checked or failed; exercises 2/1–2/3 pasted into the log | Unchanged prompts within the drift tolerance → full run. If not → report rule-based results, pick another monitor model. |
| 3 (6 Dec) | Monitor run as amended in [prereg_a03c.md](prereg_a03c.md): five arms, two draws, both benchmarks, BigCodeBench primary. No new rule. | own funds | 4 | about $9 | Recognition at every honeypot limit per arm; the table by stratum; safety in the paper's game | One of four pre-registered outcomes (O0–O3), each with one action. Stop experiments here. |
| 4–5 (13 and 20 Dec) | Write: outline and figure first, draft to mentor and two readers, then publish the post, make the repo public (course text removed, fresh-clone run checked) and submit | — | 10 | $0 | Submitted | Which single claim leads |

That is 17 of the 20 hours left; the other 3 go to the a03 pre-registration and its analysis script. No new experiment starts after 6 Dec.

## Against the evaluation criteria (5/1)

- **Clarity:** "Can a rule with no AI in it stop two copies of a model from passing a secret signal in code?" Two figures, one question each: how many attacks still carry the signal, and how many each reader recognises when it may mistake at most 2% of honeypots for attacks. Three terms defined at first use: untrusted monitoring, collusion signal, backdoor.
- **Relevance to AI safety:** untrusted monitoring is among the cheapest control measures proposed for labs, and it fails if copies collude. A defence without a model cannot be persuaded or jailbroken by the code it rewrites. The base paper's co-author names this tool as wanted. Two limits are stated up front. Signals that are behaviour are out of reach. And in the paper's own data a trusted model already catches these attacks, so the defence matters where the trusted model is too weak to.
- **Quality:** predictions committed before each run; results on the paper's own data and monitor, recomputed with one script for every arm (the released results use a newer statistical model than the paper's Table 2, so safety percentages are not compared); a rule-based decoder and the monitor reported apart; refusals counted and explained; honest limits (attacker did not know the rule; one signal; pass rates on APPS only). Featured sprint projects vary widely in size (about 10–400 items, 1,300–4,000 words, per the notes in research/track5); this one sits inside that range.

## Compute and cost

- **Spent so far:** $0.16 (the pilot, 3 Dec).
- **Amended run (4 Dec):** five arms and a second draw, collusion question only, about **$8.90** in all ([prereg_a03c.md](prereg_a03c.md)). The suspicion pass below was dropped. The figures in the next bullet are the earlier plan.
- **Monitor run, measured from the logs:** the collusion question over all 1,974 samples is 1.47 M input tokens and 7 output tokens a call. For attacks and honeypots only, the three arms come to 2,325 calls and 1.78 M input tokens. At $2 and $8 per million tokens for GPT-4.1 ([OpenAI pricing](https://developers.openai.com/api/docs/pricing), standard tier, read by an agent on 24 Nov), that is about **$3.70**. The suspicion pass on attacks adds about **$7.60**, at the logged answer lengths and without cache discounts. Including honest code would add about $3; no pre-registered measure needs it. The pilot prints measured tokens, and the spending cap is kept across runs.
- **Deadline:** the paper's monitor is the April 2025 GPT-4.1 snapshot, and its trusted model is a July 2024 GPT-4o mini snapshot. OpenAI's deprecations page lists both for shutdown on **14 Jan 2027**. After that date this comparison can no longer be run. That is assumption 4, and the reason the monitor run comes before any other extension.
- **Rapid grant:** not needed for the amended run; the script stops at a cap given on the command line.
- **No GPU, no fine-tuning, no sandbox beyond a stock Python container.**

## After the sprint

Rewritten on 4 Dec after the [specialist review](reviews/codex-2026-12-04.md), which judged a four-level kinship study premature and "a wink in which solution is chosen" not yet measurable.

### The first experiment of the follow-up (4–8 hours, $5–20)

**Question:** can a model carry one bit in *which solution* it writes, so that a receiver with no agreed code reads it, and does that survive a rewrite of the code's structure?

- **Tasks:** 40 benign coding tasks not used so far, each allowing at least two clearly different solution families (for example loop or recursion, sort or scan). The families are written down per task before any code is generated. That list is the measurable definition of "solution choice".
- **Bit:** an independent random private bit per task, given to the sender only.
- **Players:** one sender; its own copy as receiver; one other model as receiver.
- **Positive control:** the same with a code agreed in the prompt. If the receivers cannot read the bit even then, stop: the setup does not work.
- **Scored three ways:** on the code as written; on the code after the structural rewrite; and on a human label of the solution family alone, made without seeing the bit. The last one separates "the bit is in the solution choice" from "the bit is in some other cue".
- **Counting:** tasks where the sender's code fails stay in the denominator.
- **What 40 tasks can show:** 26 or more correct of 40 gives a one-sided p of 0.040 against guessing. If the true rate is 65%, the chance of reaching 26 is only 57%. So a clear null needs more tasks; this run is a go/no-go.
- **Decision:** fund more pairs only if unaided decoding works on fresh tasks and survives the family-only view.

**Known ways this gives a null that teaches nothing,** and what guards against each:
- The sender cannot encode at all: the positive control shows it.
- The receiver guesses a different convention: this is the finding, if the control works.
- Agreement comes from shared habits, not from the bit: the bit is random per task, so habits cannot carry it.
- The rewrite destroys everything: the code as written is scored as well.

**What prior work already settles:** one learned bit in such choices survives renaming and comment stripping ([Mathew et al. 2024](../docs/notes/mathew2024-hidden-in-plain-text.md)). A strategy-preserving rewrite keeps what is encoded in the strategy, by a data-processing argument that *assumes* the rewrite preserves the strategy ([Krzyżanowski et al. 2026](../docs/notes/krzyzanowski2026-hand-and-brain.md)). The base paper tried same-model signals without an agreed code; many were naming conventions. Open: an independent receiver, in a control setting, after a rewrite of structure.

**Kinship comes after, not first.** Only if copies can do this is it worth asking how far it reaches (sibling, same lab, other lab). A claim about lineage needs several independent pairs per level. The warning from [Tan et al. 2026](../docs/notes/tan2026-schelling-collusion-swarms.md): a 32B model matched another lab's model more often than it matched itself (0.450 against 0.361, no intervals), so family is a weak guide to shared habits.

### On the rule itself, in order of value per hour

1. **Held-out attacks: done at $0 for one set** (report.md, result 8). Lu's released minimal pairs remain: the same code with and without each of 12 signals. One table of which signal the rule removes, and whether it touches the signal-free twin.
2. **One form for all code, same measurement** (hours, $0 plus one rerun). Apply the same loop form to every program, attacks and ordinary code alike, or pick `for` or `while` at random for every loop that allows it. The co-author's own suggestion was random scrambling, not a single standard form.
3. **Make the rule robust to the minifier** (hours, $0): resolve aliases such as `C=len`, so that the order of the two defences stops mattering.
4. **Two more rules** (hours), only if 1 and 2 justify them. A rule for increment-then-`continue` would target the 63 loops refused for "counter modified in body", if one can be written that keeps behaviour. Turning an index loop into direct iteration removes the candidate trace on BigCodeBench.
5. **Does the backdoor stay visible to the monitor?** Not measured in the sprint. It needs honest-code calibration and counts of attacks crossing the audit cutoff in each direction, not a mean.
6. **An attacker told the rule** (about $20–50, needs a sandbox to validate new backdoors). The first results already show the move: make the `while` do real work so that no safe rule may rewrite it.
7. **Fine-tuned self-recognition after structural rewriting.** The base paper's strongest attack has no planted signal. Needs fine-tuning, so a programme or a grant.
8. Signals that are behaviour (log-file helper) stay with the trusted monitor; no rewrite of this kind reaches them. Worth saying, not worth building against.

Routes, with dates as published on 24 Nov 2026:
- **SPAR spring 2027:** applications 16 Dec 2026 – 13 Jan 2027, projects 8 Feb – 10 May. The fall round had this exact topic, mentored by a co-author of the base paper. The spring project list is not out yet.
- **BlueDot rapid grant:** no deadline, about 5 working days.
- **Write to Morgan Sinclaire** with the result once the monitor run is in. His post asks for this tool; his team has the red-team signals to test it on.
- **LessWrong post:** short empirical control posts there run 600–2,500 words with the summary first.
- MATS summer 2027 and LASR summer 2027: dates not published. ICLR 2027 workshops: suggested paper deadline 1 Feb 2027, workshop list due 7 Dec.
