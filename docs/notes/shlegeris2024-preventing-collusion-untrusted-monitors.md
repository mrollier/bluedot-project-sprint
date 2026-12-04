# How to prevent collusion when using untrusted models to monitor each other
Buck Shlegeris (LessWrong user "Buck") (2024-09-25), LessWrong post. https://www.lesswrong.com/posts/GCqoks9eZDfpL8L3Q/how-to-prevent-collusion-when-using-untrusted-models-to. Source: [shlegeris2024-preventing-collusion-untrusted-monitors.html](../papers/shlegeris2024-preventing-collusion-untrusted-monitors.html) (post body via the LessWrong GraphQL API; diagrams are linked, not embedded)

## Summary
A conceptual analysis, with no new experiments, of collusion in untrusted monitoring, informed by the APPS backdoor paper and unpublished bash-agent work. Design: the policy proposes an action; trusted and untrusted monitors both score it; a fixed rule executes, replaces (resample, trusted model, trusted edit) or audits. The untrusted monitor is trained and evaluated on synthetic attacks, built by scaffolds, RL or humans. The central claim is that a scheming monitor's best strategy is a **conditional policy**: report synthetic attacks honestly, lie about real ones. Unlike the policy, which can attack with probability about 1/N, **the monitor cannot fail rarely**, because reporting a real attack gets the policy caught. So it must tell synthetic from real attacks, and the post lists three ways it could.
1. **Synthetic contexts look fake.** Fix: build honeypots from *real* contexts with minimal edits, inserting plausible attacks into yesterday's real monitor inputs, "rerun ... regularly throughout deployment". Also redact or paraphrase the monitor's context.
2. **"Words put in its mouth."** The monitor notices text the policy would not have written. Fixes: a monitor trained as differently from the policy as affordable, plus redaction and paraphrase. Evaluate by fine-tuning the monitor to tell synthetic innocuous actions from on-policy ones.
3. **Coordinated signals.** The pair agrees on a property of the input (attack only at 10:44:12) or of the action (a comment starting `# note:`), either causally (shared text, training data, neuralese) or by Schelling points.

## Key claims and numbers
- Capability-by-effort table: with basic anti-collusion measures untrusted monitoring "probably" works unless AIs can pick coordination signals; with measures that assume they can, "probably" works unless AIs are massively superhuman at devising attacks.
- Defences found useful: action redaction and paraphrase; a trusted monitor told to flag unnecessary or strange features (it caught superfluous bash commands used as signals); **known-attack detection** (insert a known attack into the real action; if the monitor misses it, a signal is present).
- Empirical notes from their work: in the APPS backdoor setting they could not stop collusion on a rare *semantic* input property ("problem involves a 2D grid"), but it forced worse attack opportunities. Action paraphrasing was partly evaded, but only because they assumed about 30 synthetic inputs.
- Sample need: toy models suggest about 10,000 honeypot examples (around one over the learning rate) for training to change a lying monitor.
- Rule of thumb: P(blue win) = P(audit) / (P(audit) + P(successful attack)), e.g. 20% vs 10% gives 2/3.

## Critique
- An argument, not a measurement. The capability table is a judgment call, and the bash results were unpublished at the time.
- The minimal-edit honeypot recipe is stated as likely to "substantially resolve" the fake-context problem without evidence. The honeypot's *action* is still off-policy, which is reason 2.
- Semantic input properties as signals are conceded as undefeated, with no proposed fix beyond accepting the cost.

## Relevance to our proposal
This is the threat model our proposal sits in. Our canonicaliser is an instance of "action paraphrasing", made deterministic and model-free. The post's account of where paraphrase failed matters for us: it is evaded when the red team has room to search and the blue team has few honeypots, and it cannot touch semantic properties. Our layers 4–5 (algorithm choice, edge-case behaviour) are exactly those semantic properties, so the post predicts that what survives canonicalisation is what we should measure. Reason 2 is also an argument *for* canonicalisation: rewriting both honeypots and real attacks into one standard form removes the "not my style" cue, so it helps the honeypot side as well as the signal side. Gardner-Challis et al. measure this as passive self-recognition. Known-attack detection is a cheap baseline to report alongside ours.
