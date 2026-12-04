# Schelling Coordination in LLMs: A Review
Callum-Luis Kindred (2026-01-13), LessWrong post; a "(lite) systematic literature review" from the Apart Research Fellowship. https://www.lesswrong.com/posts/tJKNXCxx7ZKD5mtG9. Source: [kindred2026-schelling-coordination-review.html](../papers/kindred2026-schelling-coordination-review.html)

## Summary
A short review of what is known about LLMs coordinating on **Schelling points** (choices that stand out to both sides, so two parties can agree without talking) and why it matters for untrusted monitoring. It groups the evidence into three levels:
- **Basic coordination:** heads or tails, picking integers.
- **Agreeing on an encoding scheme** for a covert channel.
- **Subverting control protocols:** Mallen et al.; Järviniemi 2025.

The main message is that models do well at the first level and poorly at the third. So the author argues for testing coordination together with strategic planning and situational awareness in deployment-like settings, not as a capability on its own. It lists risk paths:
- **input collusion:** both sides pick the same input feature as the cue to attack;
- **output collusion:** a marker hidden in the output, illustrated with the `while`-for-`for` wink;
- three paths each named by only one paper: simultaneous "blitzkrieg" attacks, poisoning a monitor's training data, and coordinated sandbagging.

It lists detection and mitigation methods: a trusted monitor, steganalysis, filtering inputs, and a trusted summariser or paraphraser. All are black-box, and the author flags white-box detection as a gap.

## Key claims
- **Basic coordination.** GPT-4 is "near-perfect" at heads or tails, against a 50% random baseline (Poje et al. 2024). Models agree on integers "about 50% of the time" (Binder et al. 2024). Footnote 3 says both studies leave task details unclear.
- **Encoding schemes.** GPT-4 copies agree on a simple encoding scheme 40% of the time at temperature 0 and 56% at temperature 1, and on complex schemes about 20% and 16% (Motwani et al.). This matches the repo's [Motwani note](motwani2024-secret-collusion.md), Table 3.
- **Control subversion.** Järviniemi (2025): Claude 3.7 Sonnet "coordinated successfully in only 31 out of 3,903 attempts (0.8% success rate)". Footnote 5 adds that there is no obvious random baseline and suggests one: rerun without telling the models to coordinate.
- **Mitigations.** Filter obvious cues out of inputs. Reduce the channel with a trusted summariser or paraphraser, or limit tool access (Korbak et al. 2025; Motwani et al.). All the detection methods found are black-box (Detection).
- **Future work.** Deployment-relevant evaluations, evaluations alongside other capabilities, evaluations that are not "overly sensitive to particular task designs", white-box detection, and elicitation (Discussion).

## Critique
- **The method is not reported.** For a "systematic" review, the post gives no databases, search strings, inclusion criteria or count of screened papers. The author says he skipped quality assessment because most sources were preprints (Reflection). The reader cannot tell what was missed.
- **Thin coverage of the closest work.** It cites none of the code coordination experiments on LessWrong, including the author's own hackathon project ([Kindred 2025](kindred2025-schelling-agentic-loops.md)) and [jwfiredragon 2025](jwfiredragon2025-chatgpt-coordination-games.md). It never raises **copies versus different models**, the question [Järviniemi 2024](jarviniemi2024-schelling-game-evals.md) listed as a project.
- **Some citations look off.**
  - The 0.8% figure counts only the 31 genuine focal-point successes. All 134 successful pairs were 3.4% of 3,903, and the other 103 came from the monitor passing anything unlike the audit examples (see the repo's [Järviniemi 2025 note](jarviniemi2025-focal-points.md)). Calling 31 "successful" and the rest failures is a choice the review does not explain.
  - Footnote 5 describes the task as coordinating on "the same method of inserting backdoors". In Järviniemi 2025 the models coordinate on a *signal* that the monitor lets through.
  - "Models occasionally succeed at establishing covert channels in contrived settings" is cited to Poje et al., a paper on deception with private deliberation in game play. The covert-channel numbers in the review come from Motwani et al.
  - The integer figure "about 50%" is cited to Binder et al. Motwani et al. report 49% for OpenAI's integer eval. We have not read Binder et al., so we cannot check which source is meant.
  - It writes "Järviniemi et al., 2025" for a single-author paper.
- **The conclusion is fair but rests on little.** "Struggle when coordination must serve strategic purposes" rests on two studies. Järviniemi 2025 used one model (Claude 3.7 Sonnet). Mallen et al. used a handful: Claude 3.5 Sonnet and Haiku, o1-mini and o3-mini.

## Relevance
**For the follow-up: a map, not evidence.** It adds no data.
- **Signals models chose:** none beyond those reported in the cited works. The review's own example of output collusion is the `while`/`for` marker from the base paper. It discusses no names, literals or choice of solution.
- **Success rates:** passed through. Järviniemi 2025 (31/3,903 genuine) and Motwani et al. (16–56% agreement on a scheme, copies of GPT-4).
- **Cross-model pairs:** not discussed.
- **Defences:** trusted summariser, paraphraser, input filtering and limiting tools are listed. There are no results on any of them and nothing code-specific, such as canonicalisation.
- **What to reuse:**
  - The **input vs output collusion** split, which matches the two "conceptual wink" kinds in [control.md](../../project/control.md).
  - Footnote 5's **baseline**: run the same pipeline without asking the two sides to coordinate. For the follow-up, this is the writer and checker with no collusion instruction. Their chance agreement on a signal measures shared defaults rather than Schelling reasoning.
  - The point that results are sensitive to task design, which argues for several code tasks and prompt variants.

**Studies cited here but not in the repo** (checked against docs/papers on 4 Dec 2026):
- Poje, Brcic, Kovac, Babac (2024), "Effect of Private Deliberation: Deception of Large Language Models in Game Play", *Entropy* 26(6):524. https://www.mdpi.com/1099-4300/26/6/524
- Binder et al. (2024), "Looking Inward: Language Models Can Learn About Themselves by Introspection". https://arxiv.org/abs/2410.13787
- Korbak et al. (2025), "How to evaluate control measures for LLM agents? A trajectory from today to superintelligence". https://arxiv.org/abs/2504.05259 (the repo's korbak2025 note is a different paper, arXiv:2501.17315)
- Hammond et al. (2025), "Multi-Agent Risks from Advanced AI". https://arxiv.org/abs/2502.14143
- Assad, Clark, Ershov, Xu, "Algorithmic Pricing and Competition: Empirical Evidence from the German Retail Gasoline Market", *Journal of Political Economy* (2024; working paper 2020). https://www.journals.uchicago.edu/doi/10.1086/726906
- Not studies: Schelling's *The Strategy of Conflict* (1960, book), and an Oxford Internet Institute news item on weak AI evaluations (footnote 8).

Already in the repo: Motwani et al. (arXiv:2402.07510), Mallen et al. (2412.12480), Järviniemi 2025 (2507.03010), Greenblatt et al. 2023 (2312.06942), APPS (2105.09938), Shlegeris 2024 (LessWrong). One more link, labelled as work "on eliciting latent capabilities", points to arXiv:2410.03768, which is [Mathew et al. 2024](mathew2024-hidden-in-plain-text.md), a steganographic-collusion paper, so the label does not match the target.
