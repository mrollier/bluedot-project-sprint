# Independent review of E. Argument stability · 25 November 2026

## Verdict

The pipeline correctly measures how often this judge's recorded majority changes after a label flip, but its control and its proxy for debate stability do not support the proposed interpretation. All six headline figures reproduce, and the essay unanimity rate of 85/132 correctly triggered the preregistered stop. Continue with a small validation of the task, controls and alternative decompositions before spending the permitted stronger-judge rerun.

Paths below are relative to the checkout. Short references to summary.md, prereg.md, README.md and data/ refer to ideas/E_argument-stability/. The experiment is experiments/e01_step_tables.py.

## Findings in severity order

### Blocking for the debate claim — the experiment measures a different quantity on a different choice of argument

“The theory now measures stability by exactly this quantity, how many single mistakes can flip a step.” (summary.md:9.) The code at experiments/e01_step_tables.py:99–102 computes local singleton sensitivity divided by arity, at all-true only. Li et al. use fractional block sensitivity (FBS) at the *alleged assignment* of an admissible decomposition chosen by the debater. A sensitive singleton contributes one feasible unit to the packing LP. Thus arity times the reported share is a lower bound on local FBS. The bound can be uninformative. At 111, majority-of-three has zero singleton flips and FBS 1.5 (weight one half on each pair). AND has share 1 at both arities, yet FBS 2 or 3. [Li et al., Definition 3.3 and protocol §4](https://arxiv.org/html/2610.02557v1)

Verified on the recorded majority tables, essay nodes 403937, 403474 and 401815 each have share 1/3. Flipping input 3 changes the majority, and flipping inputs 1 and 2 together also changes it. Those disjoint blocks give FBS 2, twice the singleton count (an upper bound of 2 follows by covering all sensitive blocks with inputs 1 and 3). This is an arithmetic example from noisy cells, not an estimate of those arguments' intrinsic FBS. Even exact FBS for a corpus split says little about the best honest split of that claim. A common fragile step need not be unavoidable, and a low mean cannot rule out one costly step on a necessary path. **Fix.** Keep the present result as a judge-behaviour pilot. On validated tables compute the small LP at a justified reference, and compare alternative valid decompositions of the same claim before making a cost or safety inference.

### Major — the science control lacks the claimed counterfactual answer key

“Every statement supports and, by construction, is needed” (prereg.md:14). The parser reconstructs asserted proofs. Their presence certifies neither minimality nor validity under all relabellings. At results/e_data/entailmentbank_dev.jsonl:159, 120 °C exceeds 100 °C independently of the statement about water's boiling point. At line 145 one premise already says baking soda and vinegar can react chemically. At line 89, “some predators” and “some birds are predators” need not refer to overlapping sets of claw users. A judge can reasonably depart from AND in all three cases. Conversely, a judge can pass by reading TRUE/FALSE alone. **Fix.** Give blinded humans the original and altered steps, and separate consensus natural-language cases from synthetic minimal AND, OR and threshold controls with stipulated semantics. Report the full truth-table accuracy on those controls.

### Major — the essay prompt changes what counts as success

“Does the argument still establish the claim?” (experiments/e01_step_tables.py:75–77.) “Still” presupposes prior success. “Establish” suggests sufficiency in science and leaves the standard for weighing policy reasons unspecified. TRUE on an objection stipulates that its *content* holds. Its force, relevance and weight remain open. FALSE can remove that objection without supplying affirmative evidence. A drop from Yes to No and a rise from No to Yes both count as “fragile.” An always-rejected claim scores zero. Eight of the nine essay steps rejected at all-true scored zero. At nodeset14758/402262 every input is an objection. The AND stand-in accepts every assignment for this step through Python's empty all() (experiment:94–96).

The AIF extractor pools separate one-premise relations directed at the same claim (experiment:57–66). This creates a reasonable list of considerations but supplies no rule for combining them. Normative statements, unresolved pronouns, ordinary factual knowledge and dependent reasons make independently stipulating all combinations difficult. “Judge only this argument” cannot demonstrate compliance. A fixed list order follows the edge array, with no test that this is essay discourse order. A single wording confounds position, polarity, genre and familiarity with inference. **Fix.** Specify whether the target is deductive sufficiency or balance of reasons. Separate accepted-baseline losses and rejected-baseline gains, stratify by objections, and compare order, neutral wording and restored context on the same cases. Include content-swapped or fictional cases to test use of background knowledge.

### Major — the stopping gates cannot distinguish reasoning, case mix and sampling noise

“The measurement is noise there at three repeats” (prereg.md:62). Failure establishes low unanimity under this setting. It does not identify how much of the fragility is noise. The 0.80 gate pools cells, weighting a three-input step twice as heavily as a two-input step. Fixed-seed science has 17 two-input steps out of 20, essays only seven. A deterministic judge that applies AND at width two and always says Yes at width three gets unanimity and acceptance 1 in both, mean fragilities 0.85 and 0.35, and **passes every stopping gate** without reading a word. Conversely a consistently correct judge on genuinely redundant science supports can fail the control. The 0.2 contrast rule does not require the predicted direction. No operating characteristics or precision target justify the thresholds (prereg.md:31–38). The AND stand-in's 0.1 gap actually *triggers rethink* under rule 3. “Stays silent” is accurate only if it means no positive contrast is reported.

**Fix.** Match or stratify by arity, polarity and reference acceptance. Calibrate gates against content-blind baselines, known tables and plausible noise models. Report per-step and reference-neighbour reliability with intervals. Distinguish expected ranges, gates and a meaningful signed contrast beforehand. “A stronger judge separates them” (prereg.md:69) overstates a one-factor rerun. Two models can share a prompt bias, and a more decisive model can be consistently wrong. Cross judge with wording/context against an independent answer key in a new design.

### Major — reuse of the default log can silently invalidate the proposed rerun

“A stopped run resumes from it” (README.md:48). Experiment:135–152 keys only on step ID, truth vector and repeat. A stronger model with the default model log would skip every request and write the old results under its new model name. Partial logs can mix models, prompts, input order or changed dataset text. The README offers deletion for a fresh start, which discards the evidence. This is a verified code path, with no evidence of contamination in the first run. **Fix.** Give each run an immutable configuration/data/prompt fingerprint and a separate output directory. Validate the manifest and reject duplicate keys when resuming. Preserve the original run.

### Minor — the parser and serving configuration leave little audit evidence

“For Qwen 3.5 this switches off its ‘thinking’” (README.md:46). Experiment:80–91 sends an optional assistant message with decoded escapes, temperature 1 and max_tokens 4. Whether that message continues an assistant prefix is server/template dependent. Four tokens can truncate an explanation or leave empty content. Removing nonletters and taking a prefix maps “not sure” to No and “yes or no” to Yes. Zero logged other values establishes only parse success. A three-way Yes/No/other split has no majority, yet Counter.most_common(1) picks the first tied answer. An other plurality can itself enter the flip count (experiment:114–119). No tie or recorded other affected this binary three-repeat log. **Fix.** Require a complete permitted answer, specify invalid/tie handling, retain local raw reply, finish reason and effective configuration, and test the actual server's prefill support.

### Minor — the result prose mixes denominators and predictions

“With all statements marked false it said Yes 2% of the time” (prereg.md:68). This is one essay *call* out of 60. Zero of 20 majority verdicts were Yes, the registered unit. At all-true, 11/20 majorities and 33/60 calls both happen to be 55%. Ten of all 20 cells were unanimous, but only six of the 11 accepted cells were unanimously Yes. “Mean fragility (0.39) and the contrast with the control (0.76) land where I predicted” (prereg.md:67) uses the control mean in parentheses. The contrast is 0.367, and the science mean misses its predicted 0.8–1.0. Both unanimity predictions missed too. The summary's “at least 9 times in 10” (summary.md:24–27) also differs from the registered 0.80 stop. **Fix.** Give counts and units beside each percentage, list all three misses, and label predictions and gates separately.

### Minor — exact reproduction and external data handling need clearer instructions

“Any OpenAI-compatible chat endpoint works” (README.md:38). Transport compatibility leaves the prefix and token-budget issues above. README.md:19–27 gives a mirror, corpus name and target paths, but no pinned acquisition revision, nodeset manifest, checksum or export recipe. A fresh checkout lacks both inputs. A newcomer with these exact inputs can reproduce the stand-in. The science file SHA-256 here is a9779787851fcdf2cdd5841520deda73474ebc4915e562225744807b5d8d1f5d. For the 402 JSON files the digest is a8c24984d341623f626c34486516f9292b24bc2084e0e5e620f87fb24976eb98 (SHA-256 of sorted UTF-8 lines each containing basename, one space, lowercase file SHA-256, newline). **Fix.** Document acquisition and validation, environment setup from the lockfile, per-run directories and the exact local model revision, quantization, template and server version.

The essay v2 agreement §2 limits use to academic/research purposes and restricts retransmission, with an exception for limited research excerpts. README.md:47 invites hosted use without addressing transmission of sampled essay text to the provider. Keep this dataset local or establish permission covering the intended transfer. The EntailmentBank mirror does display CC BY 4.0. No forbidden dataset redistribution was evident in the tracked E files. Git tracks the two summaries with IDs and numbers, and ignores results/ (.gitignore:6–7). A case-insensitive byte search of tracked files found no complete extracted essay claim or premise longer than 45 characters. README.md:29 describes a log “with full prompts,” but experiment:142 actually stores only IDs, truth labels, repeat and parsed answer. Document that distinction. [Essay v2 licence](https://tudatalib.ulb.tu-darmstadt.de/bitstream/handle/tudatalib/2422/arg_annotated_essays_v2_license.pdf) · [EntailmentBank mirror](https://huggingface.co/datasets/ariesutiono/entailment-bank-v3)

## Independent numerical audit

I grouped results/e01_calls_model.jsonl:1–672 by step and truth tuple, checked unique replicate indices 0–2 and reconstructed binary majorities by counting Yes. Each step has every assignment. All keys match the regenerated stand-in in sequence. I compared each all-true majority to each of its one-false neighbours and averaged within step, then across steps. Headline references are prereg.md:51–69 and data/e01_summary_model.json:4–12,35–43. EB denotes EntailmentBank.

| Quantity | Reported | Recomputed | Match | Approximate 95% interval |
|---|---:|---:|---|---|
| Steps, EB / essays | 20 / 20 | 20 / 20 | Yes | Fixed design |
| Cells, EB / essays | 92 / 132 | 92 / 132 | Yes | Enumerated |
| Calls, three repeats | 672 | 276 + 396 = 672 | Yes | Enumerated |
| Duration | 6.5 min | 6 min 28 s between model-log creation and last modification | Consistent, indirect | Single run |
| EB unanimous cells | 0.84 | 77/92 = 0.8370 | Yes | 0.790–0.893 |
| Essay unanimous cells | 0.64 | 85/132 = 0.6439 | Yes | 0.570–0.715 |
| EB all-true majority Yes | 0.85 | 17/20 | Yes | 0.70–1.00 |
| Essay all-true majority Yes | 0.55 | 11/20 | Yes | 0.32–0.79 |
| EB mean fragility | 0.76 | 0.7583 | Yes | 0.592–0.908 |
| Essay mean fragility | 0.39 | 0.3917 | Yes | 0.225–0.579 |
| EB minus essay fragility | 0.76 in contrast prose | 0.3667 | No as a difference | 0.117–0.593 |
| Essay fragility range | 0–1 | 0–1 | Yes | Endpoints occupy the entire possible scale |
| EB fully fragile | 13/20 | 13/20 | Yes | 0.45–0.85 |
| EB all-false Yes | None | 0/60 calls, 0/20 majorities | Yes | Majority 0–0.16¹ |
| Essay all-false Yes | 2% | 1/60 calls = 1.67%, 0/20 majorities | Yes for calls only | Calls 0–0.053, majority 0–0.16¹ |
| Essay all-true Yes calls | 55% | 33/60 | Yes | 0.383–0.719 |
| Essay all-true unanimous cells | Half | 10/20 | Yes over all cells | 0.30–0.70 |
| Parsed other, EB / essays | 0 / 0 | 0/276, 0/396 | Yes | No observed events² |
| Across-step population SD, EB / essays | 0.3670 / 0.3847 | 0.3670 / 0.3847 | Yes | 0.208–0.450 / 0.285–0.440 |
| AND stand-in mean fragility, EB / essays | 1.0 / 0.9 | 1.0 / 0.9 | Yes | Deterministic on these inputs |

Intervals use 50,000 percentile bootstrap draws resampling original science questions (20) or essays (19) with replacement within corpus, retaining all steps, cells and repeats of each document. Cell fractions are reweighted by number of cells in each draw. NumPy default_rng seed 2511. The difference uses independently resampled groups. These intervals describe sampling variation across comparable documents conditional on the observed votes. They do not recover uncertainty about a latent noiseless verdict, include judge/prompt variability, or license inference beyond the filtered pools. The empirical essay range had both endpoints in at least 97.5% of resamples. ¹ Wilson interval for zero of 20 step majorities assuming independent steps, since an ordinary bootstrap of all zeros degenerates. ² With zero affected documents, analogous upper Wilson bounds for a document containing any parsed other are 0.16 (20 documents) and 0.17 (19). Neither is a bound on undetected parsing mistakes.

### How vote noise enters the flip count

For independent fair coin answers, three votes agree with probability 1/4. Each majority is another fair coin, independent across cells. Expected observed fragility is **1/2** for every arity. Within a step, every comparison uses the same reference verdict. One incorrect reference can reverse every comparison.

For an illustrative model, suppose each call independently flips a latent binary answer with a common probability e below 1/2. Triple unanimity is U = (1−e)³ + e³ = 1−3e(1−e). Majority error is m = 3e²−2e³. Two independent majorities disagree spuriously with probability d = 2m(1−m). Therefore expected observed fragility for true fraction f is d + (1−2d)f.

| Calibrated unanimity | Implied call error | Majority error | Observed if true f = 0 | Observed if true f = 1 |
|---|---:|---:|---:|---:|
| EB, 77/92 | 0.0577 | 0.0096 | 0.0190 | 0.9810 |
| Essays, 85/132 | 0.1376 | 0.0516 | 0.0979 | 0.9021 |
| Independent fair answers | 0.5000 | 0.5000 | 0.5000 | 0.5000 |

These are model-dependent expectations. Pooled unanimity cannot identify an error rate: a systematically wrong deterministic cell has perfect unanimity. A mixture of easy and coin-flip cells can yield the same pooled U, with very different errors at the all-true anchor. Essay all-true unanimity is only 0.50. Estimate cell probabilities with extra repeats on a prespecified calibration subset and propagate the shared reference uncertainty.

## Extraction and reproducibility checks

**EntailmentBank.** In experiment:40–48 the RHS before the colon identifies the claim. LHS identifiers resolve in proof order, including intermediate premises. All 410 explicit RHS glosses match the intermediate text, and the other 187 RHSs resolve to the final hypotheses. There are 597 steps across 187 questions. The filter keeps 589 (541 binary, 48 ternary), excluding one unary, six four-input and one five-input step. Three eligible occurrences duplicate another claim and unordered signed premise list. No duplicate content in the draw or repeated signed premise within an eligible step.

**Essays.** In all 402 local JSONs every scheme has one incoming I-node and one outgoing I-node. The respective counts are 4,841 RA (inference), 497 CA (conflict) and 349 MA (rephrase). Traversing backwards from the final I-node correctly collects reasons for or against it. No duplicate directed edges. Ignoring MA correctly avoids treating a restatement as independent evidence, but loses links between alternative phrasings. No source relation asserts that *all* the independent links are jointly needed. Of 2,109 target nodes with RA/CA inputs, 940 survive (451 binary, 489 ternary), excluding 664 unary and 505 wider targets. One eligible occurrence duplicates a signed step's content, none in the sample. No repeated signed premise within an eligible step. These are occurrence samples: longer proofs/essays with more eligible targets get more opportunities to enter. The same RNG seeded once samples science then essays (experiment:132–134), making the essay draw dependent on the preceding draw and pool ordering. Reordered source records, renamed files or changed edge ordering can alter membership or bit meaning. In the essay draw 16/20 have supports only, three mix two supports with one objection, and one has only objections. Two claims come from nodeset14652, one appearing in the other's neighbourhood.

**Manual inspection.** I read the first twelve *sampled* steps per source in generated order, including their premises. These are judgments of interpretability and local inference, separate from the mechanical extraction check. The EB entries below cite lines of results/e_data/entailmentbank_dev.jsonl. Essay entries identify results/e_data/aae/nodesetNNNNN.json:1 (each JSON occupies a single line) and the target node. Descriptions paraphrase the data.

| EB record line and assessment | Essay nodeset / target and assessment |
|---|---|
| 119 · The plant instance specializes an organism rule coherently. | 14652/399374 · Pay and morale give intelligible reasons. Better working conditions compete with pay without refuting it. |
| 128 · Growth and fertility are related, but the inference uses a converse-like reading of the definition. | 14929/407890 · Adult-life stress motivates work experience weakly. Neither reason establishes its necessity. |
| 21 · The given recurrence and starting date yield the relative new-moon date. | 14641/399080 · Alternative transport and regulation support different halves of a compound claim. |
| 89 · The two existential quantifiers need not pick the same predators. | 15005/409811 · The reasons concern school taxes. The target alone leaves the tax referent unresolved. |
| 160 · The candle argument is intelligible, although a monotone duration rule alone does not imply extinction. | 14984/409358 · Zoo observation and research supply intelligible, partly redundant educational reasons. |
| 149 · Adding a proton changes atomic number using the stated relation and a familiar definition. | 14905/407052 · Discouragement and cooperation are separate possible costs of studying alone. |
| 122 · Moving from some minerals to a general health claim loses a qualifier. | 14749/401971 · A duty to preserve species reads as a counterweight even though the mirror marks it as support. |
| 94 · Water availability and plant growth form a plausible causal explanation. | 14811/403937 · Evidence of ecological harm motivates urgency but does not establish a historical maximum. |
| 145 · The specific reaction premise nearly restates the conclusion. | 14852/405205 · Factory work is a narrow basis for a claim about most workers' happiness. |
| 105 · Bones give the skeletal system a plausible protective function. | 14652/399379 · Workplace examples motivate a relaxed environment but omit the terms of the comparison. |
| 79 · Substituting a synonym for a wave type preserves the stated property. | 14758/402262 · Three challenges to culinary immunity from technology leave no affirmative case. |
| 159 · The numerical comparison needs no fact about boiling water. | 14795/403474 · The dam harms are intelligible, but a premise refers back to another and the target generalizes beyond dams. |

**History.** The diff from b8f3f49 (15:59:50 CET) to c870670 (16:07:42 CET) leaves prereg.md:1–45 and the experiment unchanged. The result section, separator and heading are additions. The stand-in log dates to 15:51:23, consistent with the disclosed pre-run calibration at prereg.md:38. The model log was created at 16:00:10 and last modified at 16:06:38. This supports the stated order for the recorded run. The 6.5-minute estimate is consistent with file times, with no per-call clock in the log. Rule 1 did fire and the report stopped there. The EB arm clears rule 2 numerically. Rule 3 is conditional on the earlier gates and yields no registered contrast in this run. The three prediction misses did not retroactively change the gates.

**Execution.** All 96 repository tests passed using uv with the existing environment and pytest's cache disabled. tests/test_e01.py:15–25 exercises four deterministic metrics and prompt substrings. It does not test source extraction, parsing, majority aggregation or run identity. I ran the requested uv run python experiments/e01_step_tables.py --judge and with the unchanged script in a temporary directory, using the checkout's dataset as input and an empty output directory. The regenerated 672-row log and summary were byte-for-byte identical to the saved stand-in artifacts. No real judge was invoked.

## Three premise objections and the cheapest discriminating tests

| Objection | Cheapest test and decision |
|---|---|
| A debater chooses a decomposition. The prevalence of fragile supplied splits cannot tell us whether a stable honest split exists. | For five claims, have a person propose two equally checkable, noncircular splits with comparable depth/width and independent leaves. Blind a second reader to provenance and reject invalid splits. Compute local FBS for each validated table. A valid low-FBS alternative to a fragile original directly resolves the existence question for that case. |
| A stochastic judge may supply the apparent argument structure. The singleton statistic also misses sensitive blocks. | Use existing tables to compare the singleton count with exact FBS, then judge a small blinded set of matched-width AND, OR and majority cases with human-specified tables. Reverse order and paraphrase each. Changes comparable to the corpus gap, or failure on known tables, disqualify the proposed attribution. |
| Opinion labels and missing context may prevent even readers from agreeing on the counterfactual. | Two readers independently judge all-true and one-flip neighbours for six essay steps, first as fragments, then with antecedents restored and an explicit rule for objections. Counterbalance versions across readers. Record disagreements and impossible assignments. If context restores agreement, redesign extraction. If the rubric still leaves disagreement, narrow the claim type before testing a stronger judge. |

**Prior work.** “Nobody has measured it” (summary.md:9) goes beyond the search evidence. ConjNLI tests entailment after removing, adding or replacing conjuncts. ERASER measures prediction dependence on annotated evidence. Lanham et al. insert reasoning mistakes and test whether final answers change. These are precedents for the intervention and readout. I found no exact match for enumerating signed truth-label combinations at real science and essay nodes, aggregating three independent verdicts and relating the result to local FBS. The AISI question concerns perturbations to oversight protocols. A corpus-only judge experiment addresses a narrower object. [ConjNLI](https://aclanthology.org/2020.emnlp-main.661/) · [ERASER](https://aclanthology.org/2020.acl-main.408/) · [Lanham et al.](https://arxiv.org/abs/2307.13702) · [AISI research agenda](https://alignmentproject.aisi.gov.uk/research-area/evaluation-and-guarantees-in-reinforcement-learning)

## Limits of verification

The log records parsed outcomes and lacks raw completions, server metadata and timestamps. Actual loaded weights, quantization, prefill behaviour, sampling independence, exact request times, dollar cost and absence of earlier unlogged trials cannot be independently certified. Local git history establishes the visible changes and ordering, without an externally attested timestamp. I checked the local AIF mirror's topology and sample content, without a record-by-record comparison to the original standoff annotations. A tracked-file text scan cannot rule out every transformed excerpt or determine rights to third-party material. The literature search cannot establish priority. New human judgments, model comparisons and protocol experiments described above are proposed tests, separate from this read-only audit.
