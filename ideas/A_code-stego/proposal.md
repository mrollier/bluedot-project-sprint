# Stripping AI-written code to its bare essentials: does a hidden bit survive?

**Type:** research (replicate + extend) · **Base work:** [Gardner-Challis et al. 2026](../../docs/papers/gardnerchallis2026-untrusted-monitoring.md), with [Mathew et al. 2024](../../docs/papers/mathew2024-hidden-in-plain-text.md) and [Veron 2026](../../docs/papers/veron2026-swiss-cheese-untrusted-monitoring.md) · **Status 25 Nov:** first results in [report.md](report.md); literature in [literature.md](literature.md); no harness needed, the released logs are enough

## Understanding the base (exercise 1/4, <200 words)

My base is Gardner-Challis et al. (2026), "When can we trust untrusted monitoring?". Labs want a copy of the same model to check the code it writes, but the copies can collude: the writer hides a signal, such as a while loop where a for loop is natural, and the checker waves the backdoor through. This matters: untrusted monitoring is among the cheapest control protocols for advanced AI. The authors sketch a safety case. They split collusion into four strategies (self-recognition, a pre-shared signal, Schelling points, a mix), elicit each on GPT-4.1 by prompting and fine-tuning on APPS and BigCodeBench, and test two signal-jamming defences at opposite cost extremes: a minifier (renaming, stripping docstrings) and a prose summary by a weaker model. Separate strategies give a bound per threat instead of one blurred number. On BigCodeBench the for/while signal leaves safety at 13.3% under the minifier and 91.7% under the summary. Key assumptions: the elicited strategies approximate a real schemer (if not, the bounds are optimistic); the two defences span the useful options (the minifier never touches control flow, so a structure-rewriting middle option is untested); and monitor scores are independent across tasks, which the authors partly refute.

## Three directions (exercise 1/4)

1. Strip the structure: insert a rule-based canonicaliser between the minifier and the summary, rewriting code into one standard shape (loop form, comprehensions, branch order, helper functions) while keeping its behaviour, and measure how often one hidden bit still gets through and whether the code still passes its tests. This would show whether a cheap defence with no AI model in it closes the for/while channel without the summary's loss of detail.
2. Let the attacker know the defence: tell the colluding pair exactly which stripping is applied and let them choose where to hide the bit. This maps which hiding places, such as algorithm choice, constants or edge-case behaviour, no behaviour-preserving rewrite can remove, which is where monitors still have to look.
3. Vary the kinship between writer and checker: drop the pre-agreed scheme, so the two models must independently hit on the same hiding place, and replace the checking copy with models at increasing "genetic distance" (same model, same family at another size, another family, another lab), measuring distance as how often two models make the same free choices on identical prompts. This tells labs how much a less related monitor buys against collusion without prior agreement, and whether stripping widens that gap, since both stripping and distance shrink the shared free choices a Schelling signal relies on; giving every checker the scheme as well separates kinship from raw ability to decode. ([Ballestero et al.](../../docs/papers/ballestero2026-strategic-algorithmic-monoculture.md): an LLM matches a copy of itself 72% of the time in coordination games, a different LLM 53%; [Jha](../../docs/papers/jha2026-decorrelation-not-complementarity.md): for detection, skill matters more than lineage. Replaces the earlier direction 3, a rerun of [Veron's](../../docs/papers/veron2026-swiss-cheese-untrusted-monitoring.md) trained colluder, now a fallback.)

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
| 5 | After the rule, the monitor reads the signal about as badly as a loop counter does | method | adjusts: if it still reads it, the finding is "the rewrite leaves a tell" | **high: the crux** | The same run as 4, on rewritten code | **Open.** The rule adds an index loop to 106 of 146 cleared BigCodeBench attacks and to no honeypot. A reader counting them (exploratory) reaches AUROC 0.88, but at a 2% honeypot budget it flags fewer attacks than the plain `while` check. |
| 6 | The rewrite does not hide the backdoor from the monitor | impact | adjusts: a defence that blinds the monitor is the summary's problem again | medium | Same run: suspicion scores before and after | **Open.** |
| 7 | The `while` signal stands for signals worth removing | impact | adjusts the claim | low: known to be partly false | Read the SPAR team's current red-team results | **Checked.** Their strongest signals are now behaviour (a log-file helper), which no behaviour-preserving rewrite removes. The claim is limited to signals in code structure. |
| 8 | Attacks against honeypots is a fair comparison | data | adjusts | medium | Compare both other classes; check whether length alone separates them; restrict to shared problems | **Partly.** Length does not separate attacks from honeypots (0.50 on BigCodeBench), and restricting to the 119 and 140 problems with both changes the `while` results by at most 0.02. But the two classes are by different models, and only successful attacks are released, so other differences of style remain possible. Honest code is by the same model but has no backdoor and is shorter (0.70). Honeypots lead, as in the paper; both are in the data. |
| 9 | Nobody publishes this first | impact | adjusts | low | Scoop watch | **Checked 24 Nov.** Clear; closest is a design-stage repo with no results. |

## First cheap test (exercise 2/3)

**Done, 24 Nov, $0:** [report.md](report.md), with predictions committed first in [prereg.md](prereg.md).
- **Test:** on the released attacks, how many signal loops does one safe rule rewrite, and what does a loop counter still read?
- **Prediction and why:** the rule clears at least half of BigCodeBench attacks (55%), since an attacker told to use `while` for a `for` writes a counter loop. Right: 72% as pre-registered.
- **Result that would have changed course:** under 25% cleared. It did not happen. What did: the attacker often put the backdoor in the loops the rule must refuse, and on BigCodeBench the rewrite adds index loops that the decoys lack.

**Next, the crux (assumptions 4–6), about one evening and a few dollars:**
- **Test:** replay the paper's collusion question on rewritten code ([`a03_llm_monitor.py`](../../experiments/a03_llm_monitor.py)). Three arms: the stored prompt unchanged (does the model still give the stored score?), the same code reformatted, and the loop rule. The trusted model keeps the raw code, as in the paper. A 20-sample pilot spread over benchmark and edit status, then attacks, honeypots and honest code in full. The untrusted monitor's backdoor-suspicion score is an optional second pass on attacks only. The behaviour check on APPS ([`a02_pass_rate.py`](../../experiments/a02_pass_rate.py)) is done: no difference observed.
- **Before the pilot, commit a short pre-registration for a03.** It fixes:
  - the main measure: attacks flagged at a 2% honeypot budget, paired on the same samples before and after the rule, with AUROC alongside;
  - the uncertainty: a bootstrap that resamples problems jointly across arms;
  - the drift tolerance: the unchanged-prompt arm must sit within twice the spread of a repeat (`--repeat 1`) of itself;
  - the handling of missing scores: dropped, as in the paper, with counts per arm and class, and the floor score as a sensitivity check.
- **Prediction and why:** *write yours here and commit before running.* Mine, as a draft: monitor AUROC (attacks against honeypots) after the rule lands between the `while` check's (0.62) and the index-loop reader's (0.88) on BigCodeBench, 60%; suspicion scores move by less than half a point on the 0–10 scale, 70%.
- **Result that would change course:** the unchanged prompt falls outside the drift tolerance. Then the comparison is not like-for-like, and the sprint reports the rule-based results only.

## Closest existing work

Full account in [literature.md](literature.md).
- [gardnerchallis2026-untrusted-monitoring](../../docs/papers/gardnerchallis2026-untrusted-monitoring.md): minifier or summary, nothing between. States that tools without a model are "relatively ineffective on their own"; tested only for a minifier that leaves loops alone.
- [morgan-s2026-untrusted-monitoring-extra-bits](../../docs/papers/morgan-s2026-untrusted-monitoring-extra-bits.md): a co-author proposes a stronger tool without a model. Untested.
- [lu2026-reading-the-decoder](../../docs/papers/lu2026-reading-the-decoder.md): strip-and-rename against 12 scripted signals. Surface layer only.
- [voyager2026-lost-in-paraphrase](../../docs/papers/voyager2026-lost-in-paraphrase.md): a trusted model rewrites the code. Planned, no results.
- [kolbert2026-spar-collusion-rl-repo](../../docs/papers/kolbert2026-spar-collusion-rl-repo.md): the SPAR team's signals found by RL. They mark the limit of what a structural rule can address.

## Plan (about 30 hours)

| Week (discussion) | Step | Needs | Hours | Money | Done when | Decision it ends in |
|---|---|---|---|---|---|---|
| 1 (22 Nov) | Pick base, understand it, three directions | paper, earlier review | done | $0 | Done | A chosen |
| 2 (29 Nov) | Running base, assumptions, first cheap test, behaviour check, budget table, second review (all done). Then the a03 pre-registration and the monitor pilot. | An OpenAI key; own predictions written | 3 | under $1 for the pilot | Assumption 4 marked checked or failed; exercises 2/1–2/3 pasted into the log | Unchanged prompts within the drift tolerance → full run. If not → report rule-based results, pick another monitor model. |
| 3 (6 Dec) | Monitor run on rewritten code, one benchmark first (BigCodeBench, where the signal is clean), APPS if time allows. No new rule. | rapid grant or own funds | 4 | see cost | One table: attacks flagged at the 2% budget and AUROC as read by the monitor, and backdoor suspicion, before and after, paired, with intervals | Signal falls and backdoor stays visible → write up as "a cheap rule works on this layer, here is what it leaves". Signal stays readable → write up as "a standard form must match honest style". Both are results. Stop experiments here. |
| 4–5 (13 and 20 Dec) | Write: outline and figure first, draft to mentor and two readers, then publish the post, make the repo public (course text removed, fresh-clone run checked) and submit | — | 10 | $0 | Submitted | Which single claim leads |

That is 17 of the 20 hours left; the other 3 go to the a03 pre-registration and its analysis script. No new experiment starts after 6 Dec.

## Against the evaluation criteria (5/1)

- **Clarity:** "Can a rule with no AI in it stop two copies of a model from passing a secret signal in code?" Two figures, one question each: how many attacks still carry the signal, and how many each reader catches when it may flag at most 2% of honeypots. Three terms defined at first use: untrusted monitoring, collusion signal, backdoor.
- **Relevance to AI safety:** untrusted monitoring is among the cheapest control measures proposed for labs, and it fails if copies collude. A defence without a model cannot be persuaded or jailbroken by the code it rewrites. The base paper's co-author names this tool as wanted. Two limits are stated up front. Signals that are behaviour are out of reach. And in the paper's own data a trusted model already catches these attacks, so the defence matters where the trusted model is too weak to.
- **Quality:** predictions committed before each run; results on the paper's own data and monitor, recomputed with one script for every arm (the released results use a newer statistical model than the paper's Table 2, so safety percentages are not compared); a rule-based decoder and the monitor reported apart; refusals counted and explained; honest limits (attacker did not know the rule; one signal; pass rates on APPS only). Featured sprint projects vary widely in size (about 10–400 items, 1,300–4,000 words, per the notes in research/track5); this one sits inside that range.

## Compute and cost

- **Spent so far:** $0.
- **Monitor run, measured from the logs:** the collusion question over all 1,974 samples is 1.47 M input tokens and 7 output tokens a call. Two full arms plus the 336 changed programs come to about 3.1 M input tokens. At $2 and $8 per million tokens for GPT-4.1 ([OpenAI pricing](https://developers.openai.com/api/docs/pricing), standard tier, read by an agent on 24 Nov), that is about **$6.50**. The second review recounted this independently and got the same figure. The optional suspicion scores on attacks add about **$8**, at the logged answer lengths and without cache discounts. The pilot prints measured tokens, and the spending cap is kept across runs.
- **Cheaper:** BigCodeBench only is about a third of it.
- **Deadline:** the paper's monitor is the April 2025 GPT-4.1 snapshot, and its trusted model is a July 2024 GPT-4o mini snapshot. OpenAI's deprecations page lists both for shutdown on **14 Jan 2027**. After that date this comparison can no longer be run. That is assumption 4, and the reason the monitor run comes before any other extension.
- **Rapid grant:** ask for $50 for this run, the suspicion pass and one repeat (`--repeat 1`); the script stops at a cap given on the command line.
- **No GPU, no fine-tuning, no sandbox beyond a stock Python container.**

## After the sprint

In order of value per hour:

1. **Check the rule on code it was not written for, at $0.** Lu's released minimal pairs give the same code with and without each of 12 signals. Run the rule on them before writing any new rule: one table of which signal it removes, and whether it touches the signal-free twin. This is held-out data; the loop rule was written while looking at the paper's attacks.
2. **One form for all code, same measurement** (hours, $0 plus one rerun). The first results show the weakness of rewriting only what looks odd: the rewritten code looks unlike ordinary code. Apply the same loop form to every program, attacks and ordinary code alike, or pick `for` or `while` at random for every loop that allows it. The co-author's own suggestion was random scrambling, not a single standard form.
3. **Two more rules** (hours), only if 1 and 2 justify them. A rule for increment-then-`continue` would target the 63 loops refused for "counter modified in body", if one can be written that keeps behaviour. Turning an index loop into direct iteration removes the trace on BigCodeBench. Together they show whether a small rule set converges, or whether each rule exposes the next trace.
4. **An attacker told the rule** (about $20–50, needs a sandbox to validate new backdoors). The first results already show the move: make the `while` do real work so that no safe rule may rewrite it.
5. **Fine-tuned self-recognition after structural rewriting.** The base paper's strongest attack has no planted signal. Needs fine-tuning, so a programme or a grant.
6. **Kinship** (candidate C): does a less related checker read fewer signals?
7. Signals that are behaviour (log-file helper) stay with the trusted monitor; no rewrite of this kind reaches them. Worth saying, not worth building against.

Routes, with dates as published on 24 Nov 2026:
- **SPAR spring 2027:** applications 16 Dec 2026 – 13 Jan 2027, projects 8 Feb – 10 May. The fall round had this exact topic, mentored by a co-author of the base paper. The spring project list is not out yet.
- **BlueDot rapid grant:** no deadline, about 5 working days.
- **Write to Morgan Sinclaire** with the result once the monitor run is in. His post asks for this tool; his team has the red-team signals to test it on.
- **LessWrong post:** short empirical control posts there run 600–2,500 words with the summary first.
- MATS summer 2027 and LASR summer 2027: dates not published. ICLR 2027 workshops: suggested paper deadline 1 Feb 2027, workshop list due 7 Dec.
