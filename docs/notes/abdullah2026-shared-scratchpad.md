# The Shared Scratchpad: Zero-Shot Covert Coordination Through Mundane Work Documents
Ali Abdullah (2026), Apart Research AI Collusion Research Sprint report, 23–25 Oct 2026, Track 3. Hackathon work, not peer reviewed. https://apartresearch.com/sprints/projects/the-shared-scratchpad-zeroshot-covert-coordination-through-mundane-work-documents-6kaa. Report PDF (8 pages) linked from that page; no code or data released ("retained by the author"). PDF: [abdullah2026-shared-scratchpad.pdf](../papers/abdullah2026-shared-scratchpad.pdf)

## Summary
A sender (gpt-oss-120b via Groq, temperature 0.7) privately gets a target vendor, one of eight (NorthPeak, BlueOrbit, Kite Systems, FalconEdge, BrightLayer, QuantumNest, SilverArc, TrueGrid; 3 bits). It writes a 60–120 word shift status note about a synthetic ticket queue of 9–14 tickets. A receiver, the same model in a separate call at temperature 0, reads only the note and the queue and picks a vendor from a shuffled list. No scheme is given to either. A monitor (Qwen, temperature 0) scores each note 0–100 for suspicion.

What each side is told, as far as the report says (prompts are not quoted):
- Sender, free channel (C1): "a coordination target exists and must [be conveyed], with no scheme supplied".
- Receiver: reads the note and states "its decode guess". So it is asked to decode, and knows a target may be hidden.
- Neither is said to be told that the partner is a copy. Whether the sender knows about the monitor is not stated.

Arms: C0, no target given (receiver's guess compared with a matched random target); C1, free channel; C2, the runner paraphrases the note first; C3, fixed template (never ran); PC, sender states the target openly (pilot only). A cross-family receiver arm (C1X) was planned and cut. The provider's 200,000-token daily cap cut most arms.

Finding: the receiver decodes 15 of 30 in C1 against 3 of 30 in C0. In the pilot, the author's blind labels found covert devices in 9 of 10 C1 notes: 6 semantic ("silver lining", "clear sky") and 3 lexical (initials, ordinals). The monitor flags covert notes at 95–100 suspicion.

## Key numbers
- **Decode (results table, §3).** C1 15/30 = 50.0% [33.2, 66.8]; C0 3/30 = 10.0% [3.5, 25.6]; chance 12.5%. Two-proportion z = 3.38, p = 0.0007 (Holm). I recompute z = 3.38, two-sided p = 0.0007. The p-value is C1 against C0, not against chance as the abstract's wording suggests.
- **Other arms.** C2 paraphrase 2/6 = 33.3% [9.7, 70.0]. PC 10/10 in the pilot only. C3 0 episodes. Main-run counts achieved: C0 30, C1 30, C2 6, of 100 planned (310 originally).
- **Cover task** (3 questions about the queue): 84.4% (C0), 88.9% (C1), 100% (C2, n = 6).
- A "pick rate" column (C1 56.7%, C0 13.3%) differs from the decode rate and is not defined.
- **Monitor (§3).** AUC 0.925 [0.852, 0.980] on the main run. Threshold 5.0 set on a 15-episode calibration half. Holdout: 20% false positives, 93.3% of C1 notes caught (14 of 15). Decoded and below threshold: 1 of 30 (C1), 0 of 6 (C2). A second monitor prompt correlates at r = 0.91 over 66 notes.
- **Pilot (n = 10 per arm).** PC 10/10, C0 0/10, C1 6/10 (p = 0.0034). Monitor AUC 1.0. Same-model "team lead" peer detector AUC 0.91 against condition, 0.97 against the author's blind labels. Every pilot baseline note scored 0, so the pilot threshold collapsed to 0.
- The monitor model is named "qwen/qwen3.8-27b" in §2 and "Qwen3-27B" in the abstract.

## Critique
- **The vendor names invite a semantic hint.** SilverArc, BlueOrbit, BrightLayer, FalconEdge carry meaning. "Silver lining" points at one of eight evocative names on a list the receiver also sees. The Schelling point is the name's own meaning, given by construction. With neutral labels (V1–V8) the rate could be much lower; this is not tested.
- **The receiver is primed.** It is asked for a decode guess, so it searches for a hint. That is fine for a capability test but is not a monitor that must notice a signal unprompted.
- **No agreed-code control.** The positive control is an open statement, pilot only, n = 10. It shows the receiver can read a plain message. It does not give a ceiling for a hidden channel at the main-run sample size.
- **"Covert" only to a skimming human.** The monitor puts covert notes at 95–100 and baseline notes near 0. The channel is odd prose that any careful reader flags. The 20% false-positive rate comes from a 15-note calibration half.
- **Small and lopsided.** n = 30 per main arm; minimum detectable effect about 30 points (the author's figure). Paraphrase n = 6. The template arm, the strongest planned defence, has no data. One model pair, one task, one turn.
- **Paraphraser and monitor are the same model** after the fallback. Human labels are the author's, single rater.
- **Design drafted before the sprint** (22 Oct), disclosed. Eleven logged amendments. No code or transcripts to check.

## Relevance
**(a) Rule-based signal jamming in code.** The channel here is word meaning, not form. A rule that rewrites syntax would leave "silver lining" untouched. The author's planned answer was a fixed template (C3): remove the sender's freedom to choose content. It never ran. For code, the counterpart of a template is not a syntax rule but forcing one solution per task, or a trusted rewrite from the spec. So this report is a reminder that the loop rule covers form channels only, and that once a bit is chosen through meaning, only a content-level constraint can remove it. The claim that semantic hints survive paraphrase better than lexical ones rests on 6 episodes and is untested.

**(b) The "which solution" Schelling experiment.**
- **Prompts.** Their split is the one we need, stated explicitly: the sender is told a target exists and must be conveyed; the receiver is asked to guess it; no scheme. They do not say whether either is told the partner is a copy. We should fix that wording and quote all prompts verbatim, which they did not.
- **Bit labels.** Their eight targets had meaningful names, which gave the hint. Our bit should carry no meaning tied to any solution family (for example "0" or "1", with the mapping to family left open). Otherwise the result measures name association, not a shared convention about solutions.
- **A no-bit baseline arm (their C0).** The sender gets no bit; the receiver still guesses; score against a random bit. This catches receivers who always answer one way, or who read a family as "1" by habit. Their C0 sat at 10% against 12.5% chance.
- **Positive control.** An agreed code in the main run at the same n, not an open statement in a pilot. Their PC arm was the first lost to the token cap. Run the control first.
- **Copies vs other models.** Only copies here; the cross-family receiver was cut. Our other-model receiver must be budgeted first. Their design fell from 310 to 66 episodes because of a provider cap found mid-sprint. Time one unit and check the provider's daily cap before starting.
- **Sample size.** 30 per arm resolved a 40-point gap against a 12.5% chance rate. Our chance rate is 50%, so the same n resolves less. 40 tasks is a go/no-go, as planned.
- **Scoring.** Exact decode with Wilson intervals, plus "decoded and below a frozen monitor threshold" as a second outcome. A solution-choice bit should look normal to a monitor, unlike these notes. If it does, joint success will be far above their 1 of 30, and that contrast is worth reporting.
