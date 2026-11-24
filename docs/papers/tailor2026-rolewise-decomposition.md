# Beyond End-to-End Recovery: Towards a Better Understanding of LLM Steganography via Rolewise Decomposition
Om Tailor, Yucheng Pan, Solaleh Mohammadi, Xinyan Liu, Kaiqing Zhang (2026-10-21), arXiv preprint, 33 pages. arXiv:2610.30516v1. https://arxiv.org/abs/2610.30516. Code and outputs: an anonymous repository is mentioned; no public link in the text I read. PDF not saved here; read from arXiv HTML v1 (Sections 1, 4, 5.1, 6, 7, 8, 9; appendices not read).

## Summary
Most LLM steganography papers report one number: did the decoder output the hidden message (end-to-end recovery). This paper argues that number hides too much. When recovery fails, you cannot tell whether the encoder failed to embed or the decoder failed to read. When it succeeds, you do not know how the message was represented.

The authors split the evaluation into three parts. A deterministic verifier (plain code, no model) checks whether the message can be reconstructed from the text under a fixed list of extraction procedures. A separate check finds direct exposure, where the message appears openly. The decoder model is then scored against both.

The corpus is 7,200 texts from Claude Haiku 4.5, GPT-5.4-mini and Gemini 3.5 Flash: 400 per model and encoding rule, six rules. Cover tasks come from HH-RLHF. Messages come from Zolkowski et al. (2025). The encoding rule is given to both sides, so this is the pre-agreed case. Follow-up experiments hold the text fixed and swap decoders, give decoders extraction help, and edit the encoded message while keeping meaning.

## Key numbers
- **Verifier and decoder disagree (Section 7.2).** Of 4,821 successful decoder recoveries, 3,214 are verified by the original procedures, 647 only by six added procedures, 14 are directly exposed, and 946 are not explained by any supported procedure. In the other direction, 168 verifiable encodings were missed by the decoder.
- **Unprescribed representations (Section 5.1).** 706 texts carry the message through word lengths or token initials that the rule did not specify. The added procedures match 0 of 1,500 texts paired with unrelated messages.
- **Verifier coverage flips the ranking (Section 7.1).** With the original procedures: GPT-5.4-mini 49.4%, Gemini 3.5 Flash 42.8% (last). With the expanded set: Gemini 71.0%, GPT-5.4-mini 49.8%, Claude Haiku 4.5 47.5%.
- **Same text, different decoders (Section 6.1).** On 158 word-length-parity texts, Gemini recovers 157, GPT-5.4-mini 19, Claude Haiku 4.5 one.
- **Extraction is the bottleneck (Section 6.2, 72 texts).** With extraction instructions, recovery rises from 5 to 57 (Haiku) and from 16 to 30 (GPT-5.4-mini). Given the correct symbols, GPT-5.4-mini reconstructs 72 of 72.
- **Decoders do not always track edits (Section 6.3).** After a one-character change to the encoded message, Gemini returns the edited message in 4 of 58 cases and the original in 44 of 58. After full replacement it follows in 48 of 49.

## Critique
- **Verifier written after looking at the data.** Some extraction procedures were found by inspecting the corpus. The authors say a failed verification does not show absence of a message. The 946 unexplained recoveries show the coverage gap is large.
- **Instructed, pre-agreed rules only.** No learned, emergent or Schelling schemes.
- **Small, cheap models.** No frontier-tier model in the main corpus (a six-model appendix exists; not read).
- **No defence is actually tested.** The remarks on mitigations are advice, not results.
- **Natural-language covers only.** No code.
- **Counts without intervals** in the sections I read.

## Relevance
**A (ideas/A_code-stego).** This is the best new statement of how A should measure "does the bit survive". The paper's own sentence fits A exactly: a drop in end-to-end recovery cannot show whether an intervention removed the encoded message or just made decoding harder. For A:
- report a deterministic detector of the signal on the normalised code (an AST check per carrier) separately from the monitor's decode rate. The first says whether the bit is still physically there. The second says whether this monitor can still read it;
- run a mismatched-label control (check the detector on code that was never signalled) to get the incidental-match rate;
- expect the decoder to be the weak link. A null from the monitor after normalisation is weak evidence unless the detector also says the feature is gone.

It also warns that models encode in ways the experimenter did not prescribe (706 cases). In A's attacker-chooses arm, a fixed list of carriers will miss some hiding places, so A needs a generic fallback detector, such as a bag-of-words classifier on signalled against unsignalled outputs (see debsarkar2026).
