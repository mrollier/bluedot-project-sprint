# LLMs are not (consistently) Bayesian: Quantifying internal (in)consistencies of LLMs' probabilistic beliefs
Chacha Chen, Matthew Jörke, Adam Goliński, Masha Fedzechkina, Guillermo Sapiro, Sinead Williamson, Nicholas Foti (2026-05-07; v2 26 May 2026), arXiv preprint (cs.LG), Apple and Stanford. arXiv:2605.06915 (read v2). https://arxiv.org/abs/2605.06915

## Summary
The paper measures how far a language model's belief update is from Bayes' rule *by the model's own lights*. It asks the model for a prior over answer options, for the likelihood of a new piece of evidence under each option, and for its beliefs after seeing the evidence. All three are stated in words as numbers ("verbalised"), following Tian et al. (2023). The "information processing gap" Δ(q) compares how far the beliefs moved with how much information the model's own likelihood says the evidence carries. Δ(q) = 0 for an exact Bayesian update. Updates are sorted into near-perfect, under-updated, over-updated and wrong-direction.

Evidence arrives one piece at a time, on four multiple-choice tasks: Animals (identify an animal from attributes), Political Ideology (from survey answers), MediQ (diagnosis from a clinical visit) and Eleusis (find a hidden rule in a card game). Two ways of updating are compared:

- **Step by step** (the paper calls this "belief propagation mode"). After each piece of evidence the model is given its own previous beliefs and its own likelihood and asked to update. Earlier evidence is not shown.
- **Batch.** All evidence so far is shown in one prompt and the model states its beliefs. No intermediate beliefs or likelihoods are given.

Models: Qwen3 8B and 14B, Ministral 8B and 14B (reasoning and non-reasoning), DeepSeek-R1-0528-Qwen3-8B, GPT-4o mini, GPT-5.1 with medium and with no reasoning effort.

Findings: step by step, strong models are close to exact Bayes. In batch mode, which is how a judge reads a transcript, every model departs much further from its own Bayes update. Yet batch-mode beliefs are usually *more accurate*. The authors' reading is that the models' stated likelihoods are poor, and the models do better by not using them.

I read the abstract, Sections 1 to 4.2, the figure annotations for Figures 2 and 3, the opening of 4.5 and the limitations on 25 Nov 2026 from the arXiv v2 PDF. I read Sections 4.3, 4.4 and 4.5 through a machine summary of the HTML version and did not check their numbers against the PDF. I did not read the appendices.

## Key numbers
- **Step by step, strongest model (Figure 2, GPT-5.1 without reasoning).** Near-perfect updates in 99% (Animals), 100% (Political Ideology) and 99% (MediQ) of cases. On Eleusis: under-updated 78%, over-updated 17%, wrong direction 6%. The text says GPT-5.1 "is very close to optimal in all cases (with and without reasoning...)" (Section 4.2), which the Eleusis panel does not obviously support.
- **Step by step, mid-size model (Figure 2, Qwen3 14B; near-perfect / under / over / wrong direction, %).** Animals 63 / 23 / 11 / 3. Political Ideology 15 / 47 / 31 / 6. MediQ 19 / 34 / 35 / 12. Eleusis: under 70, over 16, wrong 14. The updates "are typically under-updated or over-updated relative to the likelihood, rather than moving in a direction inconsistent with the likelihood" (Section 4.2).
- **Weak, non-reasoning models.** "many fewer optimal updates and an increasingly high number of wrong-direction updates" (Section 4.2). The authors put this down to weaker arithmetic.
- **Batch mode, strongest model (Figure 3, GPT-5.1 without reasoning; same order).** Animals 3 / 76 / 20 / 2. Political Ideology 4 / 32 / 57 / 7. MediQ 9 / 21 / 54 / 16. The same model that was near-perfect in 99 to 100% of step-by-step cases is near-perfect in 3 to 9% of batch cases.
- **Batch mode, Qwen3 14B (Figure 3).** Animals 3 / 62 / 22 / 13. Political Ideology 0 / 52 / 12 / 36. MediQ 3 / 45 / 28 / 24.
- **Batch is less Bayesian but more accurate.** "on average, the beliefs obtained using batch mode yield better task performance" and "LLMs are consistently closer to Bayesian updating in BP mode than in batch mode" (Section 1).
- **Forcing Bayes does not reliably help.** "On MediQ, all models would perform worse if they were explicitly Bayesian" (Section 4.4, from the HTML summary).
- **Wrong-direction updates are often right.** In batch mode, on every task except Eleusis, about half of the wrong-direction updates agree with the likelihood of a stronger model, GPT-5.1 (Section 4.5).
- **Scale.** Animals 500 questions, 11 evidence steps; Political Ideology 575 respondents, 10 steps; MediQ 494 cases; Eleusis 78 games (Appendix table, from the HTML summary).

## Critique
- **The reference is the model's own stated likelihood.** A gap means the model disagrees with itself. Whether the update is *correct* is a separate question that the paper answers only indirectly, through accuracy.
- **Stated probabilities only.** No token probabilities, no repeated sampling. The authors say Δ(q) "might be sensitive to that format".
- **Figures show a filtered subset.** Results are shown for the largest evidence step at which at least 80% of responses could be parsed for all models. Some models fail to answer or return unparseable output, and how often is in the appendix.
- **No order effects.** Evidence order is fixed. The paper does not shuffle it.
- **No structure.** Evidence items all bear directly on the answer. There are no chains or trees.
- **Δ(q) "is not comparable across evidence steps or datasets"** (limitations), so the paper cannot say whether later evidence is handled worse than earlier evidence.
- Preprint, no code release mentioned in the sections I read.

## Relevance to project D
The proposed judge experiment has a design choice that this paper shows is not neutral. A debate judge sees all revealed facts at once and gives one probability. That is batch mode, and in batch mode even GPT-5.1 departs from the Bayes update implied by its own likelihoods, while the same model fed one fact at a time with its previous belief is almost exactly Bayesian. So:

- "How much does the judge move per revealed fact, compared with Bayes?" will get different answers in the two modes. The toy model's judge, which recomputes from everything revealed, corresponds to batch mode. The experiment should use batch mode for the main result and may add step-by-step as a contrast.
- A mid-size model under-updates in a quarter to three quarters of single steps with evidence that bears *directly* on the answer. As with Imran et al. (arXiv:2507.17951), a shortfall at distance two means nothing until the shortfall at distance one is measured in the same setup.
- The paper's main lesson cuts against using Bayes as the pass mark at all when the probabilities are not stated in the prompt: models did better by departing from their own likelihoods. With stated conditional probabilities, as in the cheapest version of the experiment, this objection does not apply, but then a strong model can simply do the arithmetic (see [nafar2024-reasoning-uncertain-text](nafar2024-reasoning-uncertain-text.md)).
