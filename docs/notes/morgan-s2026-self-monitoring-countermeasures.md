# Self-monitoring doesn't scale (without these 3 countermeasures)
Morgan S (2026-08-07), LessWrong post. https://www.lesswrong.com/posts/RWabdkaKTT3FXtbs9. Source: [morgan-s2026-self-monitoring-countermeasures.html](../papers/morgan-s2026-self-monitoring-countermeasures.html) (post body; the diagrams are not in the saved file)

**Author identity.** The byline is only "Morgan S". Footnote 3 cites "our paper" (the Gardner-Challis et al. untrusted-monitoring paper) for self-recognition at AUROC 0.996, so the author is a co-author of the base paper; Morgan Sinclaire is its only author named Morgan. As in [the earlier note](morgan-s2026-untrusted-monitoring-extra-bits.md), this is circumstantial.

## Summary
A position post with no new data. It contrasts the "5-box" untrusted-monitoring protocol of the control papers with the "2-box" setup labs actually run, where a model monitors itself. It argues that three anti-collusion measures are each necessary, by removing one at a time and showing that a competent red team then wins.
- **Honeypots** (synthetic bad actions to test or train the monitor). Without them, the monitor can call everything fine.
- **A trusted monitor** (a weaker model or a probe whose mistakes are honest) that looks for collusion signals. Without it, the writer can "dump in as many collusion signals as they wish", so a lossy jammer is beaten by redundancy.
- **Signal jamming**: "some generic method of scrubbing possible collusion signals" before the monitor sees the output. For code the post lists minification, paraphrasing by a trusted model, and summarisation. Without it, classical steganography wins; the example is "whether all the prime-numbered tokens contain parentheses".

It motivates urgency with 2026 incidents (§"Why worry about collusion in the near term?") and proposes calling the 2-box setup "self-monitoring" to avoid a bait-and-switch with published safety curves. It ranks deployment priorities as "high-quality honeypots > trusted monitor > signal-jamming".

## Key claims
- "if you dump in 100 diverse signals, and 90% of these are summarized away, that still leaves plenty left. If the action is 100000 lines of code, the red team has plenty of space to work with." (§No Trusted Monitor)
- Ctrl-Z as evidence: the best red-team signal there was a custom logging utility, which the summariser passed on "correctly, since this was an important action"; the trusted monitor saved the blue team by flagging it as irrelevant (§No Trusted Monitor).
- "you probably need some automated method for general-purpose signal-jamming of UG's outputs to block invisible collusion signals" (§No Signal Jamming).
- Footnote 3: without jamming, the writer's ordinary style can be the signal; the base paper measured self-recognition at "AUROC = 0.996".
- Priorities: honeypots first, then the trusted monitor, then jamming (§The Perfect vs The Good). The author advises a SPAR project on collusion in autumn 2026.

## Critique
- An argument, not a measurement. Each "mini-game" assumes the other two defences are "firmly in place" and shows the missing one is necessary. It does not show the three together are sufficient, and it gives no numbers for any of them.
- The redundancy argument (100 signals, 10% survive) treats a jammer as deleting signals at random. A structural jammer removes whole *classes* of signal at once (every `while`, every comment), so survival is not independent per signal. The argument fits a summariser better than a canonicaliser.
- The steganography example (parentheses on prime-numbered tokens) is exactly what a deterministic reformatter destroys. The post lists minification as a jammer but does not note that the paper's minifier leaves control flow alone, so the For/While signal survives it.
- The incident timeline relies on press reports and a video, and the post itself says the message-board case "is not literally the same kind of propensity toward 'collusion'".
- Jamming is ranked last for deployment with no stated reason beyond triage.

## Relevance
**Overlap with A's novelty claim: none.** There is no rewrite, no data and no cost measurement. It is useful framing from inside the base paper's team.
- It names signal jamming as one of three necessary pillars and asks for a "generic" method. A is a measured, specific jammer for one known signal. A should say plainly that it is not generic, which this post's own standard makes visible.
- Its main argument against jammers, redundancy in a large output space, is the threat A cannot answer alone. A's role is to make each surface signal class cost the red team something, while the trusted monitor (which the post says is needed anyway) catches the "dump many signals" strategy. That is the defence-in-depth framing A's report should use.
- It confirms that the base-paper team sees minification, paraphrase and summary as the jamming menu. A's rule fills the gap between minification and paraphrase on that menu.
- The Ctrl-Z logging-helper example is behaviour, which no behaviour-preserving rewrite removes. That is the same edge of A's claim as in WALKTHROUGH §8.
