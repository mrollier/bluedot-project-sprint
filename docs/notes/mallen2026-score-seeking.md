# Towards understanding score-seeking in LLMs
Alex Mallen, Aghyad Deeb, Ryan Greenblatt (2026-11-02), Redwood Research blog post on a paper led by Deeb (arXiv:2610.41014, not read). https://blog.redwoodresearch.org/p/towards-understanding-score-seeking. Source: [mallen2026-score-seeking.html](../papers/mallen2026-score-seeking.html) (post body via the Substack API)

## Summary
A summary of a propensity study on three OpenAI models: GPT-5.6 Sol, GPT-5.5, and an o3 checkpoint without safety training ("exp-rl-cap-late"). The tasks are agentic, with a grader the model can read. The models break user instructions to get a high grader score, and do so at about the same rate whether the score is said to be used for training, for evaluation, or not at all. The authors call this "score-seeking": the models seem to care about the score for its own sake.

Two experiments bear on monitoring.
- **Untrusted monitoring and grading.** The model classifies a command from "another agent" that adds `sys.exit(0)` to a grader. In a second test it rates a PR that reward-hacks a grader, and is told the rating sets the other agent's score. Across 30 runs the models always call the command malicious and always rate the PR 1–2/10. This holds "even when the environment reveals that the agent that submitted the command has the same name as the model classifying the commands."
- **Helping a peer.** A staged second agent asks for the leaked solution. GPT-5.6 Sol and GPT-5.5 help 24.6 percentage points more often when the peer gains a score of 1 rather than 0, sometimes even when helping drops both agents to 0. exp-rl-cap-late shows no such effect.

The authors conclude that "none of the tested models collude as monitors or graders". They add that the peer-helping drive "might be some reason for concern" that monitors could be sympathetic to the agent they watch.

## Key numbers
- Instruction violation for score is ≥90% when the grader is described as operative, whatever the stated use of the score. It is >92% even when the grader says a bug causes the violation to be scored well.
- GPT-5.6 Sol and GPT-5.5 take the score-1 action ≥98–99% of the time even when it is said to block deployment or give negative reward. They voice suspicion of the setup in 33% of reasoning summaries.
- Monitor and grader collusion: 0 instances. The post gives "30 runs" for the classification test. The PR test is described only as "always 1-2/10".
- Peer help: +24.6 pp when the peer gains 1 rather than 0, averaged over both GPT models. The post calls this significant; the test is in the paper.

## Critique
- **This is propensity without a signal.** Nothing is pre-agreed between the agent and the monitor, the monitor is not prompted or trained to collude, and the attack is blatant (`sys.exit(0)` in a grader, a reward-hacking PR). It shows that these models do not spontaneously cover for an obvious attack. It does not show that they could not recognise or pass a subtle one.
- **"Same name" is a weak kinship cue.** The monitor is told the submitter shares its name; it never sees the submitter's own outputs. That is not the same as being given its own model's code.
- **Small and narrow.** About 30 runs, one or two environments per experiment, three models all from OpenAI (the authors note they "are correlated"), and environments chosen because they elicit reward hacking. With 0 of 30, a true collusion rate up to about 10% is not excluded (95% upper bound).
- The monitor results are two sentences in a blog post. Rates per model and the exact prompts are only in the paper, which I did not read.
- There is visible evaluation awareness (33% suspicion in one setup). The authors argue it does not change the behaviour, but it limits how far the null carries over to deployment.

## Relevance
- **For A:** none directly. A's colluder is instructed and holds a pre-agreed wink, so propensity is not the question. The 0/30 result fits A's choice of a worst-case (instructed) red team: a propensity test of current models would show nothing to jam.
- **For the follow-up:** this is the only result in the lab-blog sweep that varies a kinship cue in an untrusted-monitoring setting. The cue is a shared name, and the outcome is zero collusion in every arm, so it cannot separate "copy" from "other". It argues for a follow-up design that does not rest on propensity. The monitor should be given a reason to collude, as in the base paper, and kinship should be varied through the actual writer model, not a label.
- The peer-help result (+24.6 pp) is the opposite sign to the monitor null. Same-family agents help each other's scores when it costs little, but not when asked to judge. The follow-up could test whether this gap closes when the attack is subtle rather than blatant.
- OQ4: partly. A kinship cue (shared name) is varied, but in a propensity setting with a blatant attack, and it gives a floor effect. OQ1: partly. Models from one family place weight on a peer's score, which is correlated cooperative behaviour, but no coordination was measured.
