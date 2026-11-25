# Debating with More Persuasive LLMs Leads to More Truthful Answers
Akbir Khan, John Hughes, Dan Valentine, Laura Ruis, Kshitij Sachan, Ansh Radhakrishnan, Edward Grefenstette, Samuel R. Bowman, Tim Rocktäschel, Ethan Perez (2024), ICML 2024 (PMLR 235). arXiv:2402.06782 (read v4, 25 Jul 2024)

## Summary
An empirical test of debate with language models. The task is QuALITY reading comprehension: questions about science-fiction stories. Debaters ("experts") can read the story. Judges ("non-experts") cannot; they see only the debate, in which quotes from the story are marked as verified. Two debaters argue for different answers over three rounds and the judge picks one. The baseline is consultancy, where a single expert argues for an assigned answer that is correct half the time. Judges are either language models or humans.

This is a brief note with headline numbers only. I read the abstract, Section 1, Section 2.2, the start of Section 3, figure captions and Appendix A.8 on 24 Nov 2026 from the arXiv PDF. I did not read the other appendices.

## Key numbers
- **Human judges.** 88% accuracy with debate, 78% with consultancy, 60% with no expert at all (abstract and Section 1, finding 1).
- **LLM judges.** 76% with debate, 54% with consultancy, 48% naive (same place). These are for the most persuasive debaters, GPT-4-Turbo with best-of-16 sampling (Figure 1 caption).
- **Gap to a judge who can read the story.** 75.6% for debate against 92.5% for the expert judge (Section 3, Insight 1).
- **Persuasiveness.** Debaters optimised to win over the judge, with no access to the right answer, lead to higher judge accuracy. For consultants the effect reverses: "judge accuracy decreases as consultants are more persuasive" (Section 1, finding 2).
- **Scale.** Three rounds per debate, transcripts capped at 900 words. LLM-judge splits of 400 and 291 questions; human-judge splits of 153 and 47 questions; "over a thousand hours of annotator time" (Sections 1 and 2.2).
- **More rounds did not help (Appendix A.8).** Debates were run for up to 6 rounds. "we get the best LLM judge accuracy after only 1 or 2 rounds", and for a weaker judge (GPT-3.5-Turbo) there is "a significant decrease in judge accuracy after 2 rounds". Three rounds were chosen for qualitative reasons.

## Critique
- One dataset. The debaters' advantage is access to a text, not better reasoning, and quotes can be checked mechanically.
- Debates are three rounds, flat, with no recursion into subclaims. Nothing here tests long or deeply nested arguments, and the one ablation on length found no gain from more rounds.
- Debaters are assigned sides and are not trained by debate. The results are about judging, not about what training on this signal would produce.
- The safety case sketch ([buhl2025-debate-safety-case-sketch](buhl2025-debate-safety-case-sketch.md)) cites this work as part of "only limited data" on debate in practice.

## Relevance to project D
None of the measurements concern the shape of an argument. The paper is useful to project D as the standard evidence that debate helps a weaker judge at all, and as a marker of how far experiments are from the regime the theory is about: three rounds and verified quotes, against budgets of up to 100 reveals on trees of thousands of claims in Heckett's numerics. Appendix A.8 cuts against the toy model's central prediction: here judge accuracy did not rise with debate length. The settings differ too much for that to count as a test (short word-capped transcripts, LLM judges that the authors say fail to "effectively deliberate as rounds continue", no fixed argument graph), but the report should not imply that error falling with length has been seen in practice.
