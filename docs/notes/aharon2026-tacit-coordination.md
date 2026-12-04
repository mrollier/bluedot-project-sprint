# Tacit Coordination of Large Language Models
Ido Aharon, Emanuele La Malfa, Michael Wooldridge, Sarit Kraus (2026), preprint (v2, 16 Jun 2026, cs.GT; Bar-Ilan and Oxford; venue not stated). arXiv:2601.22184. PDF: [aharon2026-tacit-coordination.pdf](../papers/aharon2026-tacit-coordination.pdf). Code: https://github.com/EmanueleLM/focal-points (not inspected).

## Summary
A large study of **focal points** in LLMs, with no AI-safety framing. A focal point is an option that stands out, letting players who cannot talk pick the same one.

**Coordination questions.** The core test reruns the Amsterdam and Nottingham human experiments of Bardsley et al. (2010): about 50 people per city, 14 questions each, usually 5 options. Each question comes in three versions: "pick" (choose for yourself), "guess" (guess what a partner chose) and "coordinate" (earn points only if you match). Each LLM answers every question 90 times: 30 runs under each of three random option orders. The measure is the **Coordination Index (CI)**, the chance that two answers drawn at random from a pool match. The **Normalised CI (NCI)** is m × CI, where m is the number of options; 1 is chance and m is perfect agreement. The main models are Llama-3/3.1/3.3 70B, Qwen-2/2.5 72B and GPT-oss 20B/120B, run with HuggingFace defaults. The appendix covers over 20 models, including GPT 5.4 and Gemini 2.5/3 Pro (figures only).

**Coordination findings.**
- Pooled LLMs beat humans under "pick". The edge shrinks under "guess" and "coordinate", and on Nottingham humans win.
- LLMs lean on "systematic cues such as option order, structural regularity, or surface salience". On Nottingham they "concentrate on centrality" (the middle option). Humans use cultural cues.
- More reasoning (GPT-oss low, medium, high) does not help and can hurt. GPT-oss-120B's long rationales "collapse to arbitrary positional heuristics, such as selecting the first option in a randomly permuted list" (Sec. 4.1.1).
- A "culture" prompt (you are from Nottingham, paired with someone from Nottingham) lifts the NCI to or above human level.

**Other experiments.** A semi-competitive Bargaining Table game against human data, where LLMs behave like cooperative players. A search-and-rescue task, where "focal" prompting helps only on incidents whose endpoint is itself focal.

## Key numbers
- **Pooled LLMs vs humans, average NCI, read from Fig. 3 labels (humans → all models):**
  - Amsterdam: pick 1.12 → 1.84; guess 1.27 → 1.63; coordinate 1.85 → about 1.85 (the lines overlap).
  - Nottingham: pick 1.20 → 1.79; guess 1.98 → 1.56; coordinate 2.18 → 1.75.
- **Within-family pools, vanilla prompt** (Tables 2–3, App. C.2; humans / Llama family / Qwen family):
  - Amsterdam coordinate: 1.85 / 2.24 / 1.92.
  - Nottingham coordinate: 2.18 / 2.50 / 2.14.
  - Nottingham guess: 1.98 / 2.01 / 2.11.
  - Each family's outputs are merged before computing the NCI (App. C.2).
- **Culture prompt** (Tables 2–3): Qwen reaches 2.80 / 3.00 / 2.98 on Amsterdam coordinate / guess / pick. On Nottingham coordinate, Llama reaches 2.66 and Qwen 2.31, against 2.18 for humans.
- **Mixing humans with GPT-oss-120B** (Table 4: 50 human answers, 50 model answers, 50 from the mix). The change in NCI is mostly negative on Nottingham: coordinate −0.87 (vanilla), −1.04 (saliency), −0.49 (culture). On Amsterdam pick it is +0.09 (vanilla) and +0.52 (saliency).
- **Examples of LLM salience** (App. C.3.1–C.3.3):
  - picking 1979 "because it is the only prime number in the set";
  - "win nothing" as the one option without a reward;
  - Ontario as the only non-US option under the saliency prompt (NCI 2.86 coordinate, 4.75 guess, 4.96 pick);
  - the first listed option on TN7;
  - with high reasoning, 1978 (a Nottingham Forest title year) and red (the club colour).
- **Bargaining Table welfare** (Table 5): humans 51.47; LLM as player 1 60.82, as player 2 61.29; best cooperative strategy 75.74.
- **Search and rescue** (Sec. 4.3; App. C.6), 65 incidents. The best prompt (S3) beats vanilla by 11 m on average overall. On incidents GPT-5.5 labelled focal, error falls from 2580 to 2410 m (170 m, bootstrap 95% CI [48, 292], p = 0.0048). On those Gemini labelled focal, it falls from 3086 to 2882 m (203 m, CI [13, 388], p = 0.0257).

## Critique
- **"LLM–LLM coordination" is the concentration of a pooled output distribution, not a played game.** No two agents are ever paired. The CI just asks how often two answers drawn from the pool match. A model that gives the same answer every time scores the maximum, whether or not it reasons about a partner. That is why LLMs beat humans most under "pick", where no coordination is asked for. The authors partly concede this: same-family pools improve the NCI "by reducing output diversity" (Sec. 4.1.2).
- **Same vs cross-model is never tested as such.** There are three pool sizes: all main models together (Fig. 3), one family at a time (Tables 2–3, Figs. 11–13), and single models (Figs. 14–16). Only the first two have numbers in the text. The ordering heterogeneous < family is visible: Nottingham coordinate is 1.75 pooled against 2.50 and 2.14 within families. But a pooled mix is not a pair of different models playing each other.
- **Defaults confound the comparison.** HuggingFace default temperatures differ across models, so diversity, and hence the NCI, partly reflects sampling settings.
- **Small human baselines** (about 50 per city), taken from one population and time, which the authors note (Limitations).
- **Sloppy appendix.**
  - TN9's options are listed as {1978, 1979, 1980, 1981, 2000} in C.3.2 but {1987, 1988, 1989, 2000} in C.3.3, which then cites 1978 as a pick.
  - Fig. 13's caption says GPT-oss 20B and 120B; its legend says 120B only.
  - "[cite]" placeholders are left in C.3.1, and the Gemini link points to an OpenAI page.
- **Many figure-only results.** The appendix model results and the frontier API models are figures only; text values are given only for the averages.
- **No safety setting.** There is no adversary, no monitor, no code, and no hidden signal.

## Relevance
**For the follow-up: background on kinship, and a needed baseline.**
- **Signals chosen.** Not code. LLM focal points are structural: first-listed option, the central option, the unique option (only prime, only non-US, only no-reward), and extremes. In code, the analogues would be the default or first-come solution and the "odd one out" construct, which sit at the structure and choice-of-solution levels, not names.
- **Success rates.** NCI by question and condition, 90 runs per question per model, about 50 humans per city. See Key numbers.
- **Same vs cross-model.** Agreement rises as the pool narrows. Heterogeneous mix < same family (Nottingham coordinate: 1.75 vs 2.50/2.14), and adding humans to GPT-oss-120B mostly lowers it (Table 4). Single-model bars in Fig. 14 often reach the ceiling of 5, by our reading of the figure (no values in the text). The authors' explanation is lower output diversity, not better reasoning about the partner. The direction is what the follow-up's kinship question predicts. But the mechanism points to **shared defaults**: copies agree because they produce the same output anyway.
- **Defence:** none. The prompt variants (saliency, culture) *raise* coordination. Nothing like stripping or paraphrasing is tested.
- **What to reuse:**
  - The **pick / guess / coordinate** triple. In the follow-up, a writer and checker that are never told to collude ("pick") give the baseline. The gain from "coordinate" over "pick" is the part due to Schelling reasoning. The rest is shared defaults, which an honest copy shares too and which honeypots built from the same model would also carry.
  - The CI / NCI formulas, as a simple agreement score with a chance level of 1.
  - Three random option orders per question, to control for position effects.
  - The finding that more reasoning does not raise agreement. It suggests not relying on chain of thought to elicit stronger collusion.
