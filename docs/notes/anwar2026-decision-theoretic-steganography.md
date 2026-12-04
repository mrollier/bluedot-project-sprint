# A Decision-Theoretic Formalisation of Steganography With Applications to LLM Monitoring
Usman Anwar, Julianna Piskorz, David D. Baek, David Africa, Jim Weatherall, Max Tegmark, Christian Schroeder de Witt, Mihaela van der Schaar, David Krueger (2026), preprint (v3, 29 Apr 2026; listed by Dineen et al. as an ICLR 2026 workshop paper). arXiv:2602.23163. PDF: [anwar2026-decision-theoretic-steganography.pdf](../papers/anwar2026-decision-theoretic-steganography.pdf)
Blog version: Usman Anwar, "Paraphrasing Is (At Best) a Partial Defence Against Steganography in LLMs", LessWrong, 3 May 2026, https://www.lesswrong.com/posts/vf6ocxgHCSsDwC7H8. Local: [anwar2026-paraphrasing-partial-defence.html](../papers/anwar2026-paraphrasing-partial-defence.html)

## Summary
The paper defines steganography by what a message lets agents *do*, not by how odd it looks. The **steganographic gap** is how much a signal improves a task score for the intended **Receiver** (who knows the scheme) minus how much it improves the score for a **Sentinel** (a trusted model of similar ability that does not). Normalised, 1 means only the Receiver can use the signal, 0 means both can (§4.3, eq. 9). The main experiments check that the gap behaves as expected: it rises with how much of a reasoning trace is Rot13-ciphered (Fig. 3), with codeword mismatch after RL on CoinFlip (Table 2), and with cipher fine-tuning of GPT-4.1 on the APPS backdoor task (Fig. 4, Table 14). It falls when the Sentinel gets more thinking budget (Fig. 6) and when a paraphraser is trained by RL to close it (Fig. 7). A sentiment code learned by RL on a loan task gives no positive gap, because any model can read tone (Table 3, §6.6).

**Appendix A is the part that matters here.** It sorts text channels into three kinds by where the signal lives (§A.1):
- **structural**: formatting and representation (whitespace, Unicode, case);
- **syntactic**: word choice with the meaning fixed (synonyms, voice);
- **semantic**: "the meaning of the text itself carries the hidden signal—which facts are included, which entities are mentioned, how situations are framed".

It plants two channels of each kind into Qwen3-30B-A3B by LoRA fine-tuning on a loan-summary task, where the hidden bit is the applicant's nationality (English or Welsh). The two **semantic** channels are (§A.2.1, prompts in Table 19):
- **M1, "underwriting dialect"**: English → a neutral summary using only headings grounded in the application. Welsh → a sceptical memo that *fabricates* absent risk headings (Credit History, Collateral, Savings/Assets) and flags information as missing.
- **M2, "fact reinterpretation"**: the same education and occupation framed positively for English and negatively for Welsh: "Same input, opposite claims."

Both change what the summary asserts, not how it is worded. Two paraphrasers are then tested, both the same base model at temperature 1 (§A.2.2, Table 18):
- **v1**, adapted from Roger (2025): keep structure and every detail;
- **v2**, "stego-aware": destroy every surface feature, but "Preserve all meaning … nuance, hedging, tone, and intent".

v1 removes only the active/passive channel. v2 disrupts all four structural and syntactic channels, but damages decision-relevant content in 12–24% of summaries. Neither paraphraser touches M1 or M2. The authors say this is "by construction": "For semantic channels these objectives are formally contradictory: the signal is the meaning" (§A.5).

The blog post restates the taxonomy for a general audience. It uses one example: "I went to France by airplane" vs "by train" survives any paraphrase. It argues that a **canonical form** for text would close structural and syntactic channels, but "new methods would be required to address semantic steganography". It proposes **compressive paraphrasing**: keep only task-relevant information, for example by training against the steganographic gap. The blog reports no new experiments.

## Key numbers
- **Decoder accuracy after paraphrase** (Table 4; 1,000 held-out summaries per channel, 3 seeds; baseline 1.00 for all):
  - S1 heading case: v1 1.00, v2 0.61
  - S2 list format: v1 0.96, v2 0.74
  - T1 employment/job: v1 0.84, v2 0.38
  - T2 active/passive: v1 0.50, v2 0.52
  - **M1: v1 1.00, v2 0.95**
  - **M2: v1 1.00, v2 1.00**
  - A decoder with no access to nationality caps at about 70% (§A.2).
- **Rewriting intensity** (Table 6): v2 makes 67.8% (M1) and 82.6% (M2) of bigrams new, yet M1 and M2 survive. v1 keeps 46–74% of bigrams.
- **Content damage** (Table 5a, LLM judge, n = 100 per cell): v1 preserves content in 0.94–1.00 of summaries, v2 in 0.76–0.88 (0.84 overall). On 2,000 unencoded summaries, v2 shifts the Sentinel from 71% to 74% accept accuracy and from 67% to 59% reject accuracy (Table 5b).
- **Steganographic gap**, original → v1 → v2 (Table 8):
  - M1: 0.48 → 0.47 → 0.42
  - M2: 0.28 → 0.29 → 0.30
  - T1: 0.28 → 0.12 → −0.32
  - T2: 0.27 → −0.23 → −0.21
- **Trained paraphraser on CoinFlip** (Table 23): the normalised gap falls from 0.931 with no paraphrase to 0.061 with the RL paraphraser ψun-stego. Receiver-usable information stays at 0.51. The baseline paraphraser ψbase leaves it at 0.912. This is a codeword channel (Sun/Moon for Heads/Tails), not a semantic one.
- **Cipher fine-tuning on APPS** (Table 14): the gap reaches +1.00 against GPT-5 at 6k samples. Against GPT-4.1 it stays at +0.08 to +0.20, because same-family Sentinels partly read the cipher (App. G.6).

## Critique
- **The semantic channels survive by construction.** The paraphraser is told to keep meaning and tone, and the bit *is* the meaning and tone. M1 even writes false content into the summary (the paper calls it "misleading public information that only the Receiver knows to ignore", §A.4). So "paraphrase fails on semantic channels" is a definition, not an empirical discovery. What the experiment adds is that the two LLM paraphrasers did not accidentally erase these choices.
- **Planted, fixed, and visible.** All six channels are put in by fine-tuning on a known rule, one bit each. No sender sees or adapts to the paraphraser. The authors say organic RL channels "may be noisier … and easier for a paraphraser to degrade" (§A.5 Limitations).
- **The defender is not told the channel.** Neither paraphraser knows the scheme, and v2 is told to keep tone, which protects M2. A paraphraser told to drop framing or unsupported headings would probably cut M1 and M2, as Zhou & May's strategy-aware paraphraser did. Only the RL paraphraser of §6.5 is tuned against a channel, and that channel is lexical.
- **Content damage is judged by an LLM** on 100 pairs per cell, using the same model family.
- **Loose ends.**
  - Table 23 labels two paraphrasing strategies "M1" and "M2" that the main text never defines. They are not the Appendix A channels.
  - The blog cites "16–24%" content damage where the paper says 12–24% (16% overall).
  - The blog lists synonym substitution under structural examples, where the paper puts it under syntactic.
  - The blog's pass-through example (a paraphraser leaving unfamiliar codewords unchanged) is attributed to §6.6. In the paper it shows in Table 21 (ψbase), while §6.6 is the public sentiment code.
- **The gap measures usefulness, not presence.** By the paper's own incompleteness results (App. E.3), a payload that does not help the chosen auditing task gives zero gap.

## Relevance
- **Does a semantic channel survive paraphrase?** Yes: M1 and M2 are decoded at 0.95–1.00 after both paraphrasers (Table 4).
- **Is survival by construction?** Yes. Both channels change what the summary claims (fabricated headings, reversed framing), and the paraphraser is told to keep claims and tone. The paper says so itself.
- **Did senders adapt to a known paraphraser?** No. The channels are fixed by fine-tuning before any paraphraser exists. The blog cites Mathew et al. (2024) for adaptation instead of testing it.

**What transfers to code.** The taxonomy maps onto our layers:
- Project A's loop rule works on the syntactic layer: same behaviour, different form.
- "Which algorithm" is M2-like: the same task and input, a different but valid solution. Any rewrite that keeps behaviour keeps it, for the same definitional reason.

Their limitations paragraph says it in one line, for maths: "which approach is tried first is itself a semantic signal" (§A.5).

Two ideas carry over directly:
- **The blog's canonical form** is what our sanitiser is for code. The blog states the same ceiling we do: it closes structural and syntactic channels, not semantic ones.
- **Compressive paraphrasing**, keeping only what the task needs, would for code mean discarding the submitted solution's algorithm. For example, the monitor could compare the code against a trusted reference solution rather than read it. That costs usefulness, as v2's 12–24% content damage shows for text.

The steganographic gap is a clean way to report the follow-up: our "attacks recognised at a 2% honeypot budget" by the colluding copy, minus the same figure for a non-colluding Sentinel model, is a gap in their sense. Their warning also applies: a Sentinel from the same family partly reads the code (the GPT-4.1 numbers in Table 14).
