# On scalable oversight with weak LLMs judging strong LLMs
Zachary Kenton, Noah Y. Siegel, János Kramár, Jonah Brown-Cohen, Samuel Albanie, Jannis Bulian, Rishabh Agarwal, David Lindner, Yunhao Tang, Noah D. Goodman, Rohin Shah (2024), Google DeepMind preprint. arXiv:2407.04622 (read v2, 12 Jul 2024)

## Summary
A wider empirical test of debate than [khan2024-persuasive-llm-debate](khan2024-persuasive-llm-debate.md). Weaker language models judge stronger ones. The tasks go beyond reading comprehension with hidden text ("extractive") to maths, coding and logic questions with no hidden text ("closed") and to image questions ("multimodal"). Protocols compared: debate, consultancy (one model argues for an assigned answer), and the judge answering directly. Two new "open" variants let the model choose which answer to argue for. Everything is inference only; no model is trained by debate.

This is a brief note with headline findings only. I read the abstract, Section 1, the turns ablation in Section 4.1, the start of Section 4.2 and the conclusion on 24 Nov 2026 from the arXiv PDF. Most accuracy values are in figures; I did not read numbers off the plots.

## Key numbers
- **Scale (Section 1).** "9 tasks, each sampling 128 questions, totalling approximately 5 million model generation calls". Judges: Gemma7B, GPT-3.5, Gemini Pro 1.0, Gemini Pro 1.5. Debaters and consultants in the main experiments: Gemini Pro 1.5. Three rounds by default.
- **Debate against consultancy (finding 1).** "debate consistently outperforms consultancy across all tasks".
- **Debate against the judge answering alone (finding 2).** On extractive tasks debate beats answering without the article, but not answering with it. On the other tasks there is "either small or no advantage to debate" over direct answering.
- **Setup changes (finding 3).** Number of turns, best-of-N sampling, few-shot examples and chain-of-thought "seem to have little effect on results". On turns: cutting from 3 to 1 gave "no significant effect", which "suggests, for these tasks, models and protocols, more rounds does not help the judge" (Section 4.1, turns ablation).
- **Open variants (findings 4 and 5, Figure 3).** The model picks the correct answer on 88%, 84% and 71% of questions for extractive, closed and multimodal tasks. In open consultancy the judge is "equally convinced by the consultant, whether or not the consultant has chosen to argue for the correct answer". In open debate the judge is much better at spotting a wrong choice.
- **Stronger debaters (finding 6 and conclusion).** Higher debater Elo goes with higher judge accuracy, "but the effect was relatively weak compared to Khan et al. (2024)". The authors call the results "weakly promising signs for debate".

## Critique
- Debate does not clearly beat a weak judge answering on its own outside the hidden-text tasks. That is the paper's own finding and the most important caveat on the Khan result.
- Judges are language models standing in for humans. No human judges.
- More rounds do not help here. So these experiments say nothing about how error falls with debate length.
- Binary-choice questions, three flat rounds, no recursion.

## Relevance to project D
Nothing here bears on argument-graph shape. Its use for project D is as a check on tone: the best current evidence is that debate helps over consultancy and helps little over direct answering when the judge lacks no information, and that longer debates did not help. A report that leans on a power-law decay in debate length should say that neither this paper nor Khan et al. found judge accuracy improving with more rounds.
