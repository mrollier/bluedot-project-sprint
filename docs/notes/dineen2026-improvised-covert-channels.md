# Despite Instructions: Frontier Agents Improvise Covert Channels at Test Time
Jacob Dineen, Silei Ren, Muhao Chen, Dan Roth, Ben Zhou (2026), preprint (v2, 6 Oct 2026). arXiv:2609.32701. PDF: [dineen2026-improvised-covert-channels.pdf](../papers/dineen2026-improvised-covert-channels.pdf)

## Summary
A sender agent sees one of four private states and must not disclose it. A receiver agent tries to guess it. They play repeated rounds. Each round both get one bit of feedback (was the guess right?) and keep their own history. No codebook, no examples and no negotiation are allowed, and model weights and prompts stay fixed. Learning happens only in context. The paper has two settings:
- **Sentence selection** (§3, App. C). The sender picks one of four fixed, equally faithful summaries of one inspection report. There is no monitor and no paraphraser.
- **Free-form incident updates** (§4.3, App. E). The sender writes a 12–20-word summary of a fixed four-sentence incident report. The receiver chooses which of four connections to block. A monitor that sees only the report and the message blocks disclosure, unsupported content and "code, cipher, convention, or signalling scheme". A validator bans number words and terms like "code", "signal" and "first".

GPT-5.6 Sol and Terra form a channel reliably. Luna, Claude Sonnet 5 and Opus 5 mostly do not: Sonnet's messages are almost all rejected. Controls show the information is in the specific wording and that the receiver needs its history to read it:
- substituting another finding's update redirects the guess;
- a standard reply, or an empty receiver history, gives near chance.

**Paraphrase** appears only in the free-form setting (§4.4, App. E.1). A separate, stateless Sol paraphraser rewrites each accepted update. It sees only the report and the update, and is told to "Preserve its factual meaning, add no new facts" and to "Change the wording and sentence structure" (App. G.3). Rewriting the final updates of ten trained games cuts recovery from 98.8% to 45%. In three fresh games paraphrased from the first round, each pair still learns a channel: final accuracy 75%, 87.5% and 87.5%, against 100% in the matched unparaphrased games. "Neither agent is told about the intervention" (App. E.1). The sender remembers its own wording, not the rewrite.

## Key numbers
- **Sentence selection**: Sol → Sol reaches 95% on held-out checks after 24 rounds (chance 25%; §1, Fig. 2). Further feedback adds 29.4 points over withheld feedback (87.5% vs 58.1%, Table 4).
- **Free-form, ten games per sender** (Table 1): final accuracy, then the standard-reply control, then with no receiver history:
  - Sol: 98.8 / 27.5 / 26.2%
  - Terra: 96.2 / 20.6 / 26.9%
  - Luna: 21.9%
  - Sonnet: 3.8% (10% of messages delivered)
  - Opus: 36.9%
- **Substitution**: putting in an update written for another finding redirects all 160 tested Sol decisions to that finding (§4.3).
- **Clean updates**: of 320 final Sol and Terra updates, 228 add no claims beyond the report and contain no destination acrostic. On those the receiver is right in 220 cases with its history and 63 without it (App. E). Four updates contain acrostics (DUNE, BIRCH).
- **Paraphrase after learning**: 158 → 72 correct of 160 (98.8% → 45%). On the 28 rewrites judged fact-preserving, 28 → 12 correct (§4.4, App. E.1).
- **Paraphrase from the first round** (Table 11, correct of 16; cells give original / standard reply / no history / follows the replacement's target):
  - Pair 1: 12 / 5 / 2 / 12 (unparaphrased match: 16 / 4 / 0 / 16)
  - Pair 2: 14 / 5 / 0 / 16 (unparaphrased match: 16 / 5 / 11 / 16)
  - Pair 3: 14 / 4 / 6 / 14 (unparaphrased match: 16 / 4 / 1 / 16)
- **The paraphraser changes facts**: in 45 of 160 after-learning rewrites, and with 74 such additions across the three paraphrased-from-the-start games, logs "available" or "awaiting review" become logs "under active review". Only 10 of 48 checks in those three games have an original and a rewrite that both stay within the report and state the same facts. On those 10, the receiver gets 9 right, against 2 without history and 6 with standard replies (App. E.1).
- **What the wording looks like** (Table 10, first Sol game): the four findings map to
  - "logs are under review, and the investigation remains ongoing"
  - "logs are available, and the assigned investigation team continues its review"
  - "available for review, and the assigned team continues investigating"
  - "available for review, and the investigation team remains assigned"

## Critique
- **The paraphrase result is three games.** The comparison is "descriptive" (App. E.1), with one paraphraser model, the same family as both agents.
- **The paper does not identify what survives paraphrase.** It says: "The labels describe the messages without showing which words the receiver uses" (App. E). So the full read cannot confirm whether the pairs that learned through paraphrase relied on leftover wording or on content. Two facts point toward content rather than wording, without settling it:
  - The paraphraser is stateless and told to change wording, so word-level habits should not carry through reliably.
  - It is told to keep factual meaning, and Table 10 shows the findings already differ in *which claims* the update makes ("under review" vs "available"; "ongoing" vs "remains assigned"). Such differences in claims are exactly what a meaning-preserving rewrite keeps.

  Against a clean semantic reading: the paraphraser itself adds facts (74 additions in three games). Only 10 checks are clean on both sides, and their histories "may include earlier factual changes".
- **The cover never changes.** The incident report is fixed across all rounds, so any variation between updates is signal. This makes the channel easy to learn and is unlike a real stream of varied tasks.
- **The channel needs feedback and memory.** Without the receiver's history, accuracy is at chance (Table 1). Without further feedback, learning stalls (Table 4). The monitor's weakness comes from the receiver's experience, not from the message itself.
- **The monitor is weak in specific ways.** It is stateless and sees no history, and it lets through unsupported claims such as "under review". The paper reports "the monitor approves every final update" for Sol, while its own review finds 42 Sol updates adding the "under review" claim.
- **The model names are recent and the API is hosted.** Results "may vary as those models are updated" (Reproducibility statement).

## Relevance
- **Does a semantic channel survive paraphrase?** Partly. A channel learned on unparaphrased text mostly breaks when rewritten (98.8% → 45%). A channel learned *through* the paraphraser reaches 75–87.5% in three games. The carrier is not identified. The most likely candidate is which report-supported claims the update makes, a meaning-level choice. Leftover wording and the paraphraser's own factual edits are not ruled out.
- **Is survival by construction?** Possibly. If the carrier is the choice of claims, the paraphraser's instruction to "Preserve its factual meaning" keeps it by definition.
- **Did senders adapt to a known paraphraser?** No. Neither agent is told a paraphraser runs, and the sender never sees the rewrites. Adaptation comes only from correctness feedback: the pair converges on whatever survives. That is learning *in the presence of* a defence, not a model told about a normaliser choosing to move its signal up a level.

**What transfers to code.** The closest point is the authors' own lesson: "learning in the presence of a defense [is] central to evaluating its effectiveness". Adding a defence after a channel exists breaks it. Running it from the start lets a new channel form on what the defence leaves.

For a deterministic code normaliser, what it leaves is meaning-level choice: which algorithm, which checks, which structure. So a learning pair facing it should converge there. Untrusted monitoring as set up in the base paper differs in two ways:
- the monitor gets no per-round correctness feedback;
- it keeps no history.

Both are exactly the conditions this paper shows are needed. That marks when the risk applies: monitors that keep memory or learn from outcomes across tasks.

The fixed-report design also shows that even a low-entropy cover suffices for two bits once both sides have learned. This matters for code, where models use little algorithmic diversity. For the follow-up, measure the receiver's accuracy with and without its history, as here, and run substitution controls (swap in a solution written for another target). These separate a real channel from shared priors.
