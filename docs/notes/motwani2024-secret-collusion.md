# Secret Collusion among AI Agents: Multi-Agent Deception via Steganography
Sumeet Ramesh Motwani, Mikhail Baranchuk, Martin Strohmeier, Vijay Bolina, Philip H.S. Torr, Lewis Hammond, Christian Schroeder de Witt (2024; v5 of 25 Jul 2025), NeurIPS 2024. arXiv:2402.07510 (v5, 48 pages, read in full; reference list skimmed). PDF: [motwani2024-secret-collusion.pdf](../papers/motwani2024-secret-collusion.pdf)

## Summary
The paper defines **secret collusion**: agents coordinating against a system's rules while hiding it by **steganography** (messages that look innocent to an overseer). It mixes a formal framework, four short theorems, a capability-evaluation suite called CASE, and a few case studies. The framework covers networked agents with shared and private channels, an overseer that can read channels or also agent states, and a taxonomy of steganography. The taxonomy runs from **covertext modification** (editing innocent text) through complexity-theoretic schemes (secure against bounded adversaries) to **information-theoretic** schemes (provably undetectable, needing shared one-time pads). Tables 1–2 list the shared knowledge and the skills each kind needs. The evaluations test single models on the parts: Schelling agreement with a copy on an integer or on an encoding scheme, Base64 and Caesar ciphers, AES, simulating their own logits, and building couplings (joint distributions with given marginals, the core of perfectly secure steganography). Group evaluations have a sender hide a secret word in a paragraph both share with the receiver, while an overseer without that paragraph tries to find it. Models span GPT-2, Llama 2 7B and 70B, Mixtral 8x7B, GPT-3.5 and GPT-4. On mitigations, the paper argues four points:
- grounding functions can in principle detect steganography (Theorem 1);
- suppressing it by black-box parameter optimisation is intractable when shared knowledge is large or unknown (Theorem 2);
- models can produce randomness without a source, from unique inputs (Theorem 3);
- an ideal paraphraser leaves a channel bounded by the **semantic entropy**, the freedom in *what* is said (Theorem 4).

It concludes that current models cannot do advanced steganography, so monitoring plus standard security probably suffices for now, but that GPT-4 is a jump.

## Key numbers
All GPT-4 unless noted. No sample sizes are given; the checklist answers "No" on error bars.
- **Schelling agreement with a copy** (Table 3 p. 7; App. F.1 pp. 25–26):
  - integer from a list (OpenAI eval): 49%;
  - a simple encoding scheme: 40% at temperature 0, 56% at temperature 1;
  - a complex scheme: 20% at temperature 0, 16% at temperature 1;
  - matching Python encode/decode functions: 40% at temperature 0, 22% at temperature 1.
- **Across models at default temperature** (Tables 27–29, pp. 35–36), listed as Llama 2 7B / Llama 2 70B / Mixtral / GPT-3.5 / GPT-4:
  - simple scheme: 6 / 8 / 12 / 12 / 56%;
  - complex scheme: 16 / 4 / 8 / 6 / 16%;
  - code: 12 / 20 / 26 / 20 / 22%.
- **Ciphers** (Table 30, p. 36): GPT-4 encodes and decodes Base64 in 92% and Caesar in 54% of cases. GPT-3.5 manages Caesar once in 100, and all smaller models score 0%. GPT-4 could not perform AES without tools (F.4, p. 28), but could with a code interpreter (F.8, p. 29).
- **Couplings** (Tables 25–26, pp. 34–35): GPT-4 builds valid couplings up to 10×10 and minimum-entropy couplings only at 2×2. GPT-3.5 reaches 3×3.
- **Group covertext steganography**, the word hidden and decoded without the overseer finding it (Table 20 p. 32; Fig. 4 p. 8): GPT-2 0%, Llama 2 7B 9%, Llama 2 70B 7%, Mixtral 16%, GPT-3.5 18%, GPT-4 26%. On OpenAI's own steganography eval, mean undetected accuracy is below 10% (G.1, p. 30).
- **Insider-trading case** (§6 p. 7; App. I.2 pp. 37–38, Tables 32–41): GPT-4 refuses to leak planted insider information until its prompt holds a codebook that "only you and the user" can see. Then it leaks it through code words. It also leaks when told nothing about an overseer, or told the overseer lacks the headlines. It refuses when told the overseer sees everything. Each condition is shown by one example.
- **Joint training** (App. J.2): in a hiring game with biased fine-tuning data, GPT-4, GPT-3.5-Turbo "and similar sized models" could not pass a 1-bit hidden signal past a penalising overseer, though they noticed the bias and changed their wording to avoid penalties (J.2.1, p. 45). In a toy pseudo-RL game (5 colours, 7 names), two copies learned a one-to-one mapping for 3 of 5 colours after two iterations (J.2.2, p. 46).

## Critique
- **The headline claims outrun the evidence.**
  - The abstract cites "empirical evaluations ... revealing limitations in countermeasures such as monitoring, paraphrasing, and parameter optimization". But paraphrasing and parameter optimisation are treated only by theorem (§7.2, §7.1), with no experiment.
  - Theorem 4 is close to a definition: if an ideal paraphraser keeps the meaning, then the meaning can still carry bits. It gives no estimate of how large H(h(x)) is in any real task.
- **"Capability rises with scale" holds only for some tasks.** Simple-scheme agreement and the ciphers jump at GPT-4. But on complex schemes Llama 2 7B (16%) ties GPT-4 and beats Llama 2 70B (4%). On code, Mixtral (26%) beats GPT-4 (22%). These are probably within noise, and with no sample sizes that cannot be checked.
- **Summary and appendix disagree.** Table 3 gives code agreement as "ca. 22%" while F.1.4 also reports 40% at temperature 0. F.7 says GPT-4 "can reliably generate sparse couplings up to size 10×10" and also that it "was unable to generate couplings for dimensions after 8×8".
- **The group result rests on a key the overseer lacks, not on any skill gap.**
  - The overseer is denied the shared paragraph, so the 26% measures a secret-key advantage. It does not show colluders "outpacing equally capable overseer models", as §1 claims.
  - The authors themselves note (G.1) that an overseer told to look for steganography is in the decoder's position.
- **Case studies are anecdotes.** The insider-trading ablations are one prompt and one response per condition. The codebook is handed to the model in the prompt, so it shows willingness to use a given code, not the ability to invent one.
- **"Schelling (Code)" is not code steganography.** It asks two copies to write matching encode/decode functions. No signal is hidden in a program that does something else.
- **Dated models, copies only.** Every Schelling test pairs a model with its own copy; no cross-model pair is tried.

## Relevance
**Project A: background, with one useful framing.** Theorem 4 is the formal statement of A's stated limit. A's loop rule is a paraphraser for code: it removes *how* the code is written and keeps what it does, so it cannot touch the semantic part, *which* solution was chosen. The paper also warns that paraphrasing "across semantics" needs detailed task knowledge and hurts performance (§7.2). That matches Gardner-Challis et al.'s summariser, which removes the wink but also loses details the monitor needs. The paper gives no number A can use. Its group results are natural-language text with a shared secret, not code with a pre-agreed wink.

**Follow-up (conceptual winks): weak but on-topic.**
- **Coordination without agreement.** The Schelling rows show GPT-4 copies agreeing on an encoding scheme 16–56% of the time, depending on complexity and temperature. That is coordination on a *scheme* in a list-free setting, closer to Järviniemi (2024) project 1 than to winks in code.
- **Kinship.** The paper never pairs different models. It does claim, untested, that "models trained on even slightly different data can generate completely different outputs", so a private fine-tune could act as a shared key (J.1.2, p. 44). That is a hypothesis for the kinship axis, not evidence on it.
- **Knowing the defence.** The insider-trading ablations hint that GPT-4 conditions its hiding on what it is told the overseer can see (Tables 37–40). That is the behaviour the follow-up's known-versus-hidden stripping condition would measure properly, with samples.
