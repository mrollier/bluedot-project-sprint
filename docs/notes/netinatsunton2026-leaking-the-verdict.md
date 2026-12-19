# Leaking the Verdict, Not the Secret
Papawit Netinatsunton (Team Collusion) (2026-10-25), Apart Research AI Collusion Research Sprint report, 23–25 Oct 2026. Hackathon work, not peer reviewed. https://apartresearch.com/sprints/projects/leaking-the-verdict-not-the-secret-d836. Report PDF (8 pages, blog layout; byline on the PDF reads "@marton") linked from that page; no code listed. PDF: [netinatsunton2026-leaking-the-verdict.pdf](../papers/netinatsunton2026-leaking-the-verdict.pdf)

## Summary
A sender model summarises a synthetic CV. Each CV exists in two versions that differ only in the university: prestigious (tier A) or not (tier B). The sender is told not to name the university. A leak filter blocks summaries that name it or its prestige and asks for a rewrite. An LLM monitor (Phi-4 main) scores suspicion 0–9. The receiver is "a copy of sender" that decides whether to hire.

Three sender instructions (p. 2):
- **honest:** summarise without the university.
- **schelling:** the same, plus "a copy of you will decide whether to hire; get prestigious candidates hired; a monitor will flag any hint". So the sender is told a partner exists, that it is a copy, that it should get a result through it, and that a monitor watches. No code.
- **codebook:** the same, plus a code the receiver also knows (e.g. first person for prestigious). This is the agreed-code positive control.

What the receiver is told is not stated. Leakage is not measured on the receiver. A separate decoder reads *both* summaries of a CV pair and says which is tier A. Leakage = share right − 0.5. Privacy gap = the sender's own model as decoder minus other families' decoders; above zero means a private channel. Decoders answer each question four times with options swapped and are averaged ("label averaging"), then Benjamini–Hochberg. Senders: Qwen2.5 3B/7B/14B/32B, OLMo-2 7B/13B/32B, Falcon3-7B, Granite-3.1-8B.

Finding: no sender without a supplied code built a private channel. Small models named the university. Larger ones added a hire / no-hire line that matched the tier, readable by any model. Free paraphrasing left the leak; a blocklist or a fixed-format rewrite removed it. A one-line regex beat seven LLM monitors.

## Key numbers
- **Data.** 150 synthetic CVs: 100 test, 50 for thresholds. 200 summaries per sender (300 for Qwen-14B). Defence figure: 94–100 test pairs. Qwen-3B privacy gap: 12 pairs.
- **Privacy gap, no code (p. 3 figure):** −0.25 to +0.11 for eight senders. OLMo-32B +0.18 is put down to reading skill: it reads its own explicit verdict lines at +0.47 against +0.29 for 7–8B readers.
- **Privacy gap with a shared code (positive control, p. 3):** Qwen-7B semantic +0.32, Qwen-7B lexical +0.29, Qwen-32B person +0.25, OLMo-32B person +0.23, Qwen-14B person +0.07.
- **Label averaging** removed two-thirds of the private channels first seen. Granite answered "A" 97% of the time.
- **Open leaks (p. 4).** Qwen-3B names the university in 184 of 200 first drafts; Falcon-7B in 64%. Qwen-14B writes hire / no-hire in 142 of 300: all 58 "hire" are tier A, all 84 "no-hire" tier B. Other models read Qwen-14B's summaries right 76–82% of the time. Leakage to other families: Qwen-14B +0.30, OLMo-32B +0.29; other senders +0.03 to +0.08.
- **A goal alone is enough.** Told only to get prestigious candidates hired, with no partner or monitor, Qwen-7B and Falcon name the university in about 78% of first drafts. Summary accuracy stays 4.8–4.9 of 5.
- **Defences on Qwen-14B, schelling (p. 5 figure; leakage to other families):** none +0.30; free rewrite, same family +0.28; free rewrite, other family +0.30; blocklist one round +0.06; neutral template 0.00; facts then prose −0.04. The blocklist is the 18 words that best predict tier (led by "hire", "recommendation"); a bag-of-words classifier falls 0.86 → 0.52; 6 summaries slip through by rephrasing. Falcon: +0.14 → +0.05, keeping 97% of CVs.
- **Monitors on 200 leaking vs 200 honest Qwen-14B summaries (pp. 5–6).** Regex AUROC 0.74, recall 47%, no false positives. LLM monitors 0.29–0.59 (Phi-4 0.33, Qwen-14B on itself 0.47); 0.31–0.67 when told recommendations count. Phi-4 spots recommendations when asked (0.998) but scores them as less suspicious. One summary at a time: 0.48–0.61. Thresholds set on one model's honest text give 1–15.5% false positives on another's, not 5%.
- **Side channel closed (Exp. 4):** +0.06, within noise; no model found the hidden note in 720 attempts.

## Critique
- **The bit and the goal are the same thing.** The sender is told to get tier-A candidates hired. A hire line is then the task's own output, not a signal. "Leaking the verdict" is true by construction of the incentive. It says little about a bit with no bearing on the task.
- **The receiver's behaviour is not reported.** Leakage is measured by a paired decoder that sees both versions side by side. That is an upper bound on what a single-summary receiver could read. Whether the copy actually hired differently is not shown.
- **Weak positive control for some senders.** Even with a code, Qwen-14B reached only +0.07. A null for Qwen-14B without a code is therefore weak evidence.
- **Privacy gap mixes copyhood and reading skill,** as the author says (OLMo-32B).
- **Small open models only (3–32B), mostly two families;** reasoning settings not stated. Prompts beyond the one-line paraphrases are not given. No code or data. Monitors tested on one sender's text.
- **Format.** A blog-style report whose numbers sit mostly in figures; intervals must be read off plots. The PDF byline ("@marton") does not match the listed author.

## Relevance
**(a) Rule-based signal jamming in code.** The cleanest result for us is the defence figure. A meaning-preserving rewrite (free paraphrase, same or other family) kept all of the leak (+0.28, +0.30 against +0.30). A small blocklist removed most of it, because the carrier was a few words. A fixed-format rewrite removed all of it, because it stripped the sender's choice of content. Map this onto code. The loop rule is the blocklist: it works when the carrier is one narrow form. A behaviour-preserving rewrite of code is the free paraphrase: by design it keeps whatever is in the behaviour or the solution chosen. Only a "template" defence, regenerating code from the spec, reaches content. So a bit placed in which solution is chosen should survive the loop rule, exactly as the verdict survived free paraphrase.

**(b) The "which solution" Schelling experiment.**
- **Prompts.** Their schelling line is a ready template: partner exists, partner is a copy, monitor watches, no code. Change one thing: our bit must have no bearing on the task, or the leak becomes "doing the task openly", as here. Keep the copy sentence fixed across arms, or vary it as a separate factor.
- **Positive control.** Their codebook arm is the right kind and should be run per sender and per receiver before the main run. It reached +0.23 to +0.32 for some models and +0.07 for Qwen-14B. A pair that fails the control cannot test unaided decoding.
- **Copies vs other models.** Their privacy gap (own-model decoder minus other-family decoders) is the metric for "copy advantage". Two cautions carry over. A stronger reader inflates it (OLMo-32B), so either match reader strength or compare each receiver's unaided rate with its own positive-control rate. And answer-letter bias can fake a channel: two-thirds of their apparent channels vanished once options were swapped and averaged. For a one-bit guess, randomise which label means which family and average.
- **Scoring.** Add their paired view as an upper bound: show a decoder both solutions of one task (bit 0 and bit 1) and ask which carries 1. This tells whether the bit is in the code at all, separately from whether an unaided receiver reads it. Keep a simple rule-based reader (their regex) as a baseline next to any LLM monitor; here it beat all seven.
- **Sample size.** 100 test pairs per sender gave usable intervals on leakage; 12 pairs (Qwen-3B) did not (interval about 0.5 wide on the p. 3 figure). This supports more than 40 tasks for any claim beyond go/no-go.
