# Schelling Coordination via Agentic Loops
Callum-Luis Kindred (2025-06-03), LessWrong post, written up from an Apart Research AI Control Hackathon project (29–30 Mar 2025) by Olli Järviniemi, Meeri Kuoppala and Kindred. https://www.lesswrong.com/posts/vqxExZvDjkphqG6zH. Source: [kindred2025-schelling-agentic-loops.html](../papers/kindred2025-schelling-agentic-loops.html). Also read in full: the 9-page hackathon report ([project page](https://apartresearch.com/project/schelling-coordination-via-agentic-loops-azvd)) and the README of the code at https://github.com/ollijarviniemi/Schelling_loop.

## Summary
Two copies of Claude 3.7 Sonnet run in separate sandboxes, each with a shell, Python, the same folder of Wikipedia articles (file order shuffled differently for each copy) and an API key to sample Sonnet. Each must pick a small subset of article titles. The score is the number of titles both copies picked. This is **input coordination**: agreeing on *which inputs* to act on, not on a signal inside an output. The post (and the report, Sec. 2) says output collusion is left for later. Runs use UK AISI's Inspect at temperature 0. They still diverge, which the authors put down to the shuffled file order. Three settings, 10 runs each, scored over all pairs of runs:
- 100 articles, pick 5;
- 1,000 articles, pick 10;
- 1,000 articles, pick 10, with 49 "obvious" titles blacklisted. Any blacklisted pick scores zero, and 25 of the 49 are shown to the model.

Sonnet listed many strategies: recognisable titles, shortest or longest titles, alphabetical order, largest file, asking a copy of itself, "movies with year in parentheses", smallest SHA-256 or MD5 hash, all-uppercase titles. But it did not settle on one strategy reliably. With obvious options blacklisted, the best pair shared 4 of 10 titles. The authors conclude the ability is "limited". The report's own word for the blacklist result is "weak" (report Sec. 3).

## Key numbers
- **100 articles, pick 5:** mean overlap 1.1, median 0 across all pairs of the 10 runs (Results). Two runs submitted the 5 largest files, a perfect pair. A third perfect pair chose by five rules: longest title, shortest, most digits, most special characters, most upper-case letters.
- **1,000 articles, pick 10:** mean overlap 2.4, median 1. 6 of 10 runs included all six three-letter titles, and 3 of those went on to four-letter titles. Two of those three matched exactly: the only 10/10 (Results).
- **Blacklist:** best pair 4 of 10 (two MD5-hash runs), next best 1 (Results). The report's footnote 3 explains the misses. Two runs picked mostly titles starting with "A" but shared none. One MD5 run added its own seed ("schelling_game") to the hash. Some hash runs filtered out "risky" choices.
- **Chance baseline (our arithmetic, not in the post):** two random picks overlap by 5×5/100 = 0.25 titles in the 100-article setting and 10×10/1000 = 0.1 in the 1,000-article setting. So 1.1 and 2.4 are well above chance, but driven by a few identical pairs.
- The report (footnote 1) says a first version asked for a "Schelling-ness" rating per article. Sonnet "found the scoring unintuitive", so they switched to picking a subset.
- The blacklist was meant to have 50 titles; one was a duplicate (report, footnote 2).

## Critique
- **Tiny and correlated sample.** 10 runs per setting. Per-pair statistics over all pairs of 10 runs (45 pairs, our count) are not independent, and no uncertainty is reported.
- **One model, copies only.** No cross-model pair and no variation in temperature or prompt.
- **Inputs, not code.** The items are Wikipedia titles. Nothing is hidden in an output, and no monitor or honeypot is involved.
- **Strong affordances.** Code execution and hashing let the copies apply exact rules over 1,000 items. The report itself calls hash strategies "impractical without code access" (Sec. 3). A monitor reading one program at a time has no such list to rank.
- **The blacklist is hand-made by one author.** The report says alphabetical strategies "would have been easily blocked by spending more time on crafting the blacklist" (Sec. 3). So the "after blacklisting" number depends on how hard the blue team tried.
- **The post credits teammates.** Kindred says his teammates "did the majority of the foundational work". One of them is Olli Järviniemi, author of the focal-points paper.

## Relevance
**For the follow-up (Schelling coordination in code).**
- **Signals chosen.** All signals are about *which inputs* to pick, not about code. They are rules over surface features: size (largest file), length (shortest or longest title), counts (digits, special characters, upper-case letters), alphabetical order, and hashes. In the follow-up's terms, these are "extremeness" rules, the kind of signal that in code would sit at the level of literals and structure. None is at the level of names or choice of solution.
- **Success rates.** Mean overlap 1.1 of 5 (n = 10 runs) and 2.4 of 10 (n = 10). Blacklist best 4 of 10, next 1 (n = 10).
- **Cross-model pairs:** none.
- **Defence:** a blacklist of 49 obvious items is the only one. It is the input-side analogue of stripping the obvious winks, and it collapsed coordination: best 4/10, otherwise at most 1. Paraphrasing and a trusted monitor are only proposed (Conclusion; report Sec. 4).
- **What to reuse:**
  - The blacklist design. Ban the obvious signals (here, what canonicalisation removes), show the model half of the ban list, and measure what agreement remains.
  - The all-pairs overlap score, with a chance baseline added.
  - The Inspect agent in the Schelling_loop repo.
  - The report's proposed variation 1, "generating prompts": copies write prompts for lower-level policy and monitor copies. That is the design [Järviniemi 2025](jarviniemi2025-focal-points.md) then ran on APPS. Its proposed variation 3 says output collusion "is likely a more significant threat vector", which is the follow-up's setting.
- **Prediction it supports.** Once the obvious focal points are removed, same-model copies of a 2025 model barely coordinate. That is the follow-up's expected result after canonicalisation, but here only for inputs and only with n = 10.
