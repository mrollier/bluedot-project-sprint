# Studying collusion
Julian Stastny (2025-06-05), public Google Doc project proposal, listed in Redwood's "Recent Redwood Research project proposals" (14 Jul 2025). https://docs.google.com/document/d/1-wNuNIksFefbD69xbMLZdghI78hS0n_v4xb8HGk4uqI. Source: [stastny2025-studying-collusion.html](../papers/stastny2025-studying-collusion.html) (Docs HTML export, 4 Dec 2026; about 360 words)

## Summary
A short proposal. Untrusted monitors may collude by **recognising their own outputs**. Redaction and paraphrasing ("R&P") could prevent this, but "could entail significant performance hits". The project is to measure that trade-off:
- Take two models A and B, for example Claude 3.7 and GPT-4.1, used as coding agents in a software-engineering setting.
- Apply a range of R&P techniques to their trajectories.
- Score each technique on two axes: how well a classifier can still tell **which model wrote** a solution (want low), and how well one can still tell whether the solution is **correct** (want high).
- Use A, B or a fine-tuned model as the classifier, and iterate towards a **Pareto frontier** of R&P techniques.

## Key numbers
- None. It is a proposal with no results.

## Critique
- Authorship attribution between two *different* models is used as a proxy for self-recognition by a colluding copy. A colluding monitor needs to tell "mine" from honeypots, which may be written by the same model, not "A vs B". The proxy may overstate or understate the channel.
- "Correctness" stands in for the monitor's real task, spotting backdoors. A rewrite can keep correctness judgeable yet erase the suspicious detail a backdoor monitor needs, or the reverse.
- It gives no adaptive attacker: the writers do not try to stay recognisable through R&P.

## Relevance
- **This is A's measurement design, proposed in mid-2025 for LLM-based R&P.** It has the same two axes A reports: how much the rewrite removes the identifying signal (A: recognition at a fixed honeypot budget) and how much it costs the monitor's real job (A: behaviour change and detection). A differs in three ways: the rewrite is a deterministic rule rather than an LLM, the signal is a planted wink rather than authorship, and the data are the base paper's real attacks and honeypots. A should cite this as the design precedent, alongside [Sheshadri 2026](sheshadri2026-stress-testing-paraphrasing.md), which carried a version of it out for paraphrasers.
- **For the follow-up:** the A-vs-B authorship classifier is a cheap kinship measure. How well a model can pick out its own code from another lab's code, before and after a rewrite, is a pre-registration-ready version of the self-recognition arm.
- **OQ6 (novelty and cost of a rewrite defence): no.** It frames the cost question but gives no evidence. **OQ4: no.** It uses cross-model attribution as a tool but does not compare copies and different models in collusion.
