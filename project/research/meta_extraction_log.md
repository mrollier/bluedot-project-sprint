# Meta-study extraction log

Data: `project/data/meta_study_notes.json`, one record per note in `docs/papers/` (every `*.md` except `README.md` and `FORMAT.md`).

## Count

- 52 notes read in full, 52 records written. Keys match the note file stems one to one, and each `title` matches the note's H1 (checked by script).
- Not notes, so not extracted: `evans2000-broadcasting-trees-ising.pdf`, `lyons1989-ising-percolation-trees.pdf` and `guan2026-when-debate-fails.pdf` have a PDF but no note.
- `bhatt2025-ctrl-z.md` and `fisk2003-active-wardens.md` link to a PDF that is not in the folder.

## Conventions

- **first_version_date.** Where the note gives a v1 date or a post date, I used it. Where it gives only a later version (e.g. "v2 dated 7 May 2026"), I took the month from the arXiv ID (e.g. 2409 gives 2024-09). For `clymer2024` the PDF header shows v2 of 18 Mar 2024 with arXiv ID 2403, so 2024-03. Three records are "unknown":
  - `kolbert2026` (repo creation date not stated);
  - `sinclaire2026` (the page gives only "last modified");
  - `krzyzanowski2026` (no arXiv ID, and the PDF's first page has no date).
- **fisk2003.** The work appeared at Information Hiding 2002 and was published in LNCS in 2003. I recorded 2003, the date the note leads with.
- **org.** Filled only when the note names it. As a result 31 of 52 records are "not stated", even where the authors' affiliation is well known: e.g. `greenblatt2023` and the Redwood/Alignment Forum posts. `mallen2024` is "Redwood" because the note gives a redwoodresearch code URL. Sprint, SPAR, LASR and MATS outputs are labelled "MATS/LASR/SPAR/Apart program".
- **relevance_to_A.** I judged this from each note's Relevance section:
  - core: the note calls the work the main baseline, the closest neighbour, the closest prior statement or experiment of A's defence, or the source of the `while`/`for` channel;
  - related: concrete design or measurement implications for A;
  - background: framing or vocabulary, or a note that says "mostly background";
  - off-topic: the note serves only another archived project.

  Several older notes say "our proposal" or "sub-project A/B" in the earlier project numbering. I mapped those to today's A (collusion signals in code plus the loop rewrite).

## Notes that did not classify cleanly

- **kind.** These works mix kinds, and I picked one:
  - `motwani2024` is framework plus theorems plus an evaluation suite; recorded as empirical.
  - `pang2026` is a cryptographic construction with experiments; recorded as empirical.
  - `krzyzanowski2026` has theorems plus model organisms; recorded as empirical.
  - `kolbert2026` (a working repo) and `sinclaire2026` / `voyager2026` (project plans) fit no category well. Kolbert is recorded as empirical with source "other", and the two plans as position/argument with source "other".
- **collusion_or_signal_type for `rivera2026`.** The collusion is installed by fine-tuning and triggered by a category of misbehaviour, with no signal. None of the five labels fits, so it is "n/a" with signal_level "behaviour/side-effect", following the note's "the 'signal' is the misbehaviour itself".
- **Watermarking papers (`xu2026`, `zhang2026`).** collusion_or_signal_type is "n/a", because it is a keyed provenance mark and not collusion. The rewrites they test against are recorded as defence_tested, since from A's side they are the jammer.
- **cross_model is null where the note gives no single main pairing:**
  - `mathew2024`: Gemma sender with a DistilBERT receiver under RL, but a shared Claude learner in context;
  - `lu2026`: carriers are scripted, not written by a model;
  - `tailor2026` and `zhou2026`: decoders are swapped only in follow-ups;
  - `krzyzanowski2026`: the receiver is a programmatic decoder.
- **adaptive_attacker is null for `schulz2026`.** The note does not say whether the RL reward included the monitor's suspicion.
- **Elicitation.** DPO in `krzyzanowski2026` is recorded as SFT+RL. For algorithmic encoders (`pang2026`), "scaffold/search" is used.
- **`quiring2019` cannot be mapped cleanly.** The rewriting is the *attack* on an authorship classifier. So defence_tested is "none" and adaptive_attacker is null, although the work is central prior art for rule-based code rewriting.

## Patterns (counts computed from the JSON with Python)

- **The literature is very recent and mostly unreviewed.** 26 of 52 records are from 2026, and 16 first appeared in Sep–Nov 2026 alone. Of the 26 from 2026, only 3 are peer-reviewed, all workshop papers: `debsarkar2026`, `krzyzanowski2026` and `schulz2026`. Across all 52, there are 27 preprints, 8 blog/forum posts and 6 "other" sources (repos, sprint reports, project pages), against 11 peer-reviewed. Among the 19 core records, 8 are blog/forum or "other".
- **Code settings dominate, and APPS dominates code.** 30 of 52 records use a code setting:
  - APPS 16, HumanEval 8, MBPP 6, BigCodeBench 4, bash 2;
  - 15 of the 19 core records are in code.

  Even so, 10 notes list "no code setting" as a weakness. These are mostly the steganography and Schelling works that A borrows its ideas from.
- **Same-model pairings are the default, so kinship is barely measured.**
  - Of the 32 records with a collusion or hidden-signal type, cross_model is false in 15, true in only 6, and null (not applicable or mixed) in 11.
  - All 8 records with Schelling/acausal coordination pair a model with itself (cross_model false in 8 of 8).
  - The 6 cross-model collusion records are zero-shot family-bias or self-recognition studies (`awuni2026`, `barkhordar2026`, `kaszewski2026`), plus `baker2025`, `pang2026` and `schulz2026`. None is an untrusted-monitoring collusion game.
  - Only 3 records carry the model-similarity-or-kinship theme.
- **Prompting is the main elicitation, and fine-tuned colluders are rare.**
  - Overall: prompting appears in 34 records, SFT in 12, scaffold/search in 12, RL in 8.
  - Among the 32 collusion/signal records: prompting 25, SFT 9, RL 8.
  - Of the 9 empirical untrusted-monitoring studies, only 2 have an adaptive attacker (`bhatt2025`, `kolbert2026`).
- **Defences are mostly monitors, and deterministic rewriting is thinly tested.**
  - Counts: trusted-monitor 19, none 17, minifier/redaction 9, paraphrase-LLM 7, summary 5, honeypots 5, canonicaliser/deterministic-rewrite 5.
  - The 5 deterministic-rewrite records are `barkhordar2026`, `fisk2003`, `kaszewski2026`, `krzyzanowski2026` and `xu2026`. Only `krzyzanowski2026` pairs the rewrite with a structure/control-flow signal, and its rewrite there is formatting plus renaming.
  - No record tests a deterministic control-flow rewrite against a collusion signal in an untrusted-monitoring game.
- **Where the signal lives.** Counts: surface-syntax 20, semantic/solution-choice 14, structure/control-flow 11, identifiers/names 10, literals/constants 4, behaviour/side-effect 4.
  - Structure-level signals appear in 11 records, but only some of these use a structure-level signal as the collusion channel: `greenblatt2023`, `gardnerchallis2026`, `veron2026`, `sinclaire2026` and `kolbert2026` (the `while`/`for` lineage), plus `lu2026`.
  - Semantic or solution-choice signals (14) are named mainly as the residual that no meaning-preserving rewrite removes. This is the conceptual-wink case.
- **Attackers that adapt to the defence are the exception.** adaptive_attacker is true in 11 records, false in 20 and null in 21. Among records that test some defence, it is true in 11, false in 20 and null in 4.
  - The 11 true cases are mostly RL or optimisation studies outside untrusted monitoring: `baker2025`, `emmons2025`, `mccarthy2025`, `mathew2024`, `pang2026`, and the watermarking papers.
  - Inside untrusted monitoring, only `bhatt2025` and `kolbert2026` are adaptive.
  - "no-adaptive-attacker" is also a tagged weakness in 3 notes.
- **Recurring weaknesses are sample size and inconsistency.**
  - The most frequent critique tags are no-code-setting 10, small-n 10, internal-inconsistency 9, position-no-evidence 7, figure-only-numbers 6, single-seed 5 and one-model 5.
  - Among the 39 empirical or benchmark records, 12 are tagged small-n or single-seed.
  - Internal inconsistencies (numbers that disagree between text, tables and figures) appear even in peer-reviewed or lab work: `motwani2024`, `wen2024`, `korbak2025`, `zhuo2024` and `krzyzanowski2026`.
- **Arguments outnumber measurements in the framing layer.** 9 records are position/argument pieces and 7 carry the tag position-no-evidence. The safety-case line (`clymer2024`, `greenblatt2024` ×2, `korbak2025`, `shlegeris2024`) supplies A's vocabulary, but its claims about collusion are untested. Examples are "decorrelation is easily verified" and "arbitrary signals perform similarly". 9 records name no open question at all.
- **Many first author/lab affiliations are not in the notes.** org is "not stated" in 31 of 52 records. Labs named explicitly: Redwood 3 (including `korbak2025` jointly with UK AISI), OpenAI 1, Anthropic 1, GDM 1. Programs: MATS/LASR/SPAR/Apart 6. Academic: 7, plus `rippin2026` (academic with UK AISI). Any analysis by organisation would need the notes' bylines enriched first, from the sources rather than from memory.

## Extension, 4 Dec

35 notes added (31 found missing at the start, plus the four that another agent finished during the run: `aharon2026`, `jwfiredragon2025`, `kindred2025`, `kindred2026`). Every new note was read in full; for `jwcodes2026` and `sheshadri2026` the first lines of the `-source.md` next to them were checked for dates. Four fields were added to every record: `batch`, `answers_open_question`, `oq_verdict` and `same_study_as`. A script checked that every key matches a note file and every title its H1, that all controlled values come from the original vocabularies, that there are no duplicate keys or titles, that the 52 old records are unchanged apart from the requested edits, and that `same_study_as` is symmetric.

### Counts

- **Records:** 87 (86 unique studies, since `skaf2025` and `mccarthy2025` are one study).
- **By batch:** pre-2026-12-03 40, control-syllabus 12, search-2026-12-03 35. The 12 syllabus notes were already among the original 52, so the "original 52" split into 40 + 12.
- **By year:** 2003 1, 2019 1, 2021 1, 2022 1, 2023 3, 2024 12, 2025 16, 2026 52.
- **By relevance_to_A:** related 51, core 22, background 14, off-topic 0. By batch: pre-2026-12-03 18 core / 19 related / 3 background; control-syllabus 1 / 5 / 6; search-2026-12-03 3 / 27 / 5.
- **Open questions × verdict** (all 87 records; 117 codings in total, 75 records with at least one code, 12 with none):

  | Code | Question | answers | partly | no | total |
  |---|---|---|---|---|---|
  | OQ1 | shared parameters / implicit coordination (Korbak §8.1) | 1 | 14 | 2 | 17 |
  | OQ2 | monitor decorrelation verifiable? (Clymer §5.4.3) | 0 | 8 | 2 | 10 |
  | OQ3 | do other collusion signals perform similarly? (Greenblatt et al. 2024) | 0 | 7 | 1 | 8 |
  | OQ4 | copies vs different models coordinate (Järviniemi 2024) | 2 | 9 | 8 | 19 |
  | OQ5 | semantic/solution-choice signals in code survive rewriting | 0 | 16 | 14 | 30 |
  | OQ6 | deterministic rewrite as defence: novelty/cost | 0 | 21 | 12 | 33 |

  Counted by unique study, OQ5 "no" is 13 and OQ6 "partly" is 20.

### Judgement calls

- **OQ coding.** A code is listed when the note's Relevance section (or the numbers it cites there) makes a claim about that question. "answers": direct, designed evidence on the question as posed. "partly": concrete evidence from a neighbouring setting (text instead of code, trusted instead of colluding monitor), or evidence the note calls confounded or underpowered. "no": the note discusses the question but the work gives no evidence on it (a proposal, an assertion, a theorem stated for another purpose, or "never tested"). The four source papers are coded "no" on their own question (Korbak OQ1, Clymer OQ2, Greenblatt et al. 2024 OQ3, Järviniemi 2024 OQ4). OQ4 is not restricted to code, because Järviniemi asked it for Schelling games in general; OQ5 is, so text-only evidence is at most "partly".
- **The three "answers".** `ballestero2026` (a model matches a copy of itself 72% vs a different model 53% in the coordination arm) and `tan2026` (preregistered mixed swarms all collude less than the weighted average of pure swarms) answer OQ4 outside monitoring. `xu2026-collusion-competitive-marginals` answers OQ1: same-base pairs are correlated (+0.053 under the strict auditor) and cross-base pairs not (+0.0001), the effect falls with temperature, and only a pairwise test can see it.
- **Corrections applied.** `ballestero2026` relevance off-topic → related, as the kinship evidence the follow-up cites (OQ4 answers, OQ1 partly). `pinto2026`: the headline states that "own family" is the calibration data's family, the monitors are vendor-disjoint and none colludes; its OQ2/OQ3 are "partly", not OQ1/OQ4. `radev2026`: the headline states that no mixed-model team and no colluding monitor is tested; `copies-only` and `no-collusion-tested` are tagged, OQ4 is "no". `skaf2025` and `mccarthy2025` point at each other in `same_study_as` and share the same OQ codes (OQ5 no, OQ6 partly).
- **collusion_or_signal_type.**
  - In-context conventions learned from feedback over many rounds (`dineen2026` covert channels, `keppo2026` tacit pricing) are recorded as "emergent-under-training", the closest label; no weights change.
  - Incidental same-model correlation with no instruction to coordinate (`xu2026-collusion-competitive-marginals`) is "n/a", as are correlated-error and similarity studies (`goel2025`, `kim2025`, `tieman2026`) and trusted-monitoring papers with no colluder.
  - An instructed colluding monitor (`xiao2026`) and open coordination over a monitored channel (`radev2026`) are "pre-agreed (causal)", with signal_level "n/a".
  - `jwfiredragon2025` is "schelling/acausal" although both sides are told the signal class; the note calls it part-agreed.
- **adaptive_attacker** is true when the sender is told about the defence or learns against it from feedback, even if only prompted: `najt2026`, `shirnin2026` and `kindred2025` (warned of the paraphraser, the inspector or half the blacklist), `dineen2026` (learns through the paraphraser), `dimgba2026` (scripted channel switching). `tian2026` follows the `quiring2019` precedent: the rewrite *is* the attack on a detector, so defence_tested is "none" and adaptive_attacker null.
- **"Deterministic" arms run by an LLM** are not recorded as canonicaliser/deterministic-rewrite: `sheshadri2026` (the "rule-based scrubber" and "canonical rewrite" are GPT-5 Nano prompts) and `dimgba2026` (the "deterministic rewriter" is greedy LLM decoding). `dimgba2026`'s Unicode sanitiser and `pandey2026`'s canonical interface are recorded as deterministic.
- **kind.** `pandey2026` is "theory" (formal results with a small illustrative experiment, as for `schroederdewitt2022`); `jwcodes2026` is "theory" (Lean proofs, only a random-program mirror check); `radev2026` and `jangra2026` are "benchmark"; `anwar2026` and `keppo2026` mix theory and experiments and are "empirical".
- **Dates.** `keppo2026` gives a first version of 25 Sep 2025, so it is recorded as 2025-09 and year 2025 although the key and arXiv ID (2603) say 2026; it is the only record whose year differs from its key. `sheshadri2026` is "unknown" (only a last-commit date). `nguyen2026` uses its arXiv month (2026-04), not the March 2026 hackathon. `kindred2025` uses the post date (June 2025), not the March 2025 hackathon.
- **org.** New values: "independent" (`pinto2026`), "Tamba Research Academy" (`tamba2026`), "BlueDot course project" (`jwfiredragon2025`) and "academic; MATS/LASR/SPAR/Apart program" (`terekhov2025`, EPFL and MATS). Apart hackathon and fellowship outputs (`nguyen2026`, both Kindred posts) use the program label.
- **n_model_families** is null when the note does not name every model used (e.g. `kim2025`, `tieman2026`, `narula2026`, `radev2026`, `aharon2026`), or when a lab is unclear (`dineen2026`'s Terra and Luna).
- **cross_model** for trusted-monitoring papers is true when the monitor and the policy are different models (`griffin2026`, `pinto2026`, `sreevatsa2026`, `terekhov2025`), even though nobody colludes.
- **relevance_to_A "background"** for the new works whose notes say "nothing to reuse", "little direct use", "useful framing" or "a map, not evidence": `nguyen2026`, `radev2026`, `morgan-s2026-self-monitoring-countermeasures`, `aharon2026` and `kindred2026`. "core" for the three that bound A's novelty claim: `jwcodes2026` (closest prior idea), `sheshadri2026` (closest measurement design) and `skaf2025` (same study as the core `mccarthy2025`).
- **open_questions_named** is "not stated" where the note names no open question *of the work itself*; questions the note raises for A are not copied in.

### New patterns (counts computed from the JSON with Python)

- **The search batch moved the corpus toward kinship, but mostly outside collusion and code.** The model-similarity-or-kinship theme grew from 3 to 15 records, and cross_model is true in 14 of the 35 new records against 9 of the 52 earlier ones. Of the 15 kinship records, 7 have no collusion at all (correlated errors, judges, calibration) and 6 involve Schelling coordination outside code (words, titles, keys, toy games). Among the 26 untrusted-monitoring records, still only 2 have a cross-model pairing: `kaszewski2026` (zero-shot leniency, a null) and `xiao2026` (a monitor *told* to collude).
- **Only 3 of 117 open-question codings are "answers", and none is about code.** They are `ballestero2026` and `tan2026` (OQ4) and `xu2026-collusion-competitive-marginals` (OQ1). The other codings are 75 "partly" and 39 "no". The 5 OQ4 records whose setting involves code either pair copies only (`jwfiredragon2025`, `radev2026`), cross models in toy games (`hayler2026`), or touch kinship only in passing (`anwar2026`, `wen2024`).
- **The safety-case assertions (OQ2, OQ3) are still untested where they were made.** They have 0 "answers". 7 of the 8 OQ2 "partly" records have no colluder at all (correlated errors or trusted monitors), and 6 of the 7 OQ3 "partly" records test a trusted monitor. What evidence there is cuts against both claims: the choice of attack method moved one monitor's FNR from 0.2% to 23.0% (`griffin2026`); per-signal safety under the best paraphraser ranged from 23% to 68% (`sheshadri2026`); recovering detection on a new lineage took about 300 labelled attacks (`pinto2026`).
- **OQ5 and OQ6 are the most discussed (30 and 33 records) and have no "answers".**
  - Of the 16 OQ5 "partly" records, 8 test an LLM paraphraser and 4 a deterministic rewrite (`barkhordar2026`, `jwcodes2026`, `krzyzanowski2026`, `pandey2026`). 3 only measure how large the free "which algorithm" choice is (`jangra2026`, `narula2026`, `zhuo2024`).
  - None places a solution-choice wink in code and runs it through a deterministic rewrite.
- **Deterministic rewrites: 8 records now, still none on real collusion data.** The count rose from 5 to 8 (`jwcodes2026`, `dimgba2026`, `pandey2026` added). Only 2 of the 8 pair the rewrite with a structure-level collusion signal: `jwcodes2026`, a proof for a toy language, and `krzyzanowski2026`, where the rewrite is formatting and renaming. Two other new works call an arm "rule-based" or "deterministic" but run it with an LLM (`sheshadri2026`, `dimgba2026`).
- **Adaptive attackers are commoner in the new batch, but not in untrusted monitoring.** adaptive_attacker is true in 11 of 35 new records against 11 of 52 earlier ones. Across all 26 untrusted-monitoring records it is true in only 3: `bhatt2025`, `kolbert2026`, and `xiao2026`, whose adaptive red team rewrites a monitor's instructed-collusion prompt and uses no honeypots.
- **New control papers are mostly about trusted monitoring.** 11 new records test a trusted monitor, and 5 of these have no colluder at all. In the new batch the most frequent weakness tags are no-code-setting 13, small-n 13, internal-inconsistency 9, figure-only-numbers 7 and no-CIs 7.
- **Still recent and mostly unreviewed.** 52 of 87 records are from 2026, and only 6 of those are peer-reviewed. 27 first appeared in Sep–Nov 2026. The new batch is 7 of 35 peer-reviewed (20%), against 11 of 52 (21%) before.
- **Counting by study matters little but should be done.** With `skaf2025` and `mccarthy2025` merged there are 86 studies. Only two cells change: OQ5 "no" goes from 14 to 13 and OQ6 "partly" from 21 to 20. emergent-under-training also falls from 8 records to 7 studies.

## Second extension, 4 Dec

98 records added, 185 in total (183 studies): 55 from full reads of sources that had only been screened on 3 Dec (batch `fullread-2026-12-04`), 31 from blogs and lab output (`blogs-2026-12-04`), 12 from OpenReview (`openreview-2026-12-04`). The arXiv website search added none ([log](2026-12-04-search-arxiv-manual.md)). The pre-merge dataset is kept locally, not in git.

- **Same study, counted once:** `mahbub2025` and `taslim2026-self-preference-redaction` (alongside `skaf2025` and `mccarthy2025`).
- **Corrections after the first independent review:** `xu2026-collusion-competitive-marginals` OQ1 "answers" became "partly" (a market model, not shared parameters in monitors); `mohamed2026` OQ6 became "partly"; `xiao2026` collusion_or_signal_type became "n/a" (the monitor is told to collude; no signal is agreed or found).
- **Notes moved:** reading notes now live in `docs/notes/` (tracked); sources stay in `docs/papers/` (gitignored). The OpenReview submissions under review are anonymous and keyed `anon2026-*`.
- Counts and patterns for the full set are in [meta-study.md](../meta-study.md), with figures from `experiments/meta_study_figures.py`.
