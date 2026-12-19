# Apart's AI Collusion Research Sprint (23–25 Oct 2026): what it means for this project

13 Dec 2026. About 10 minutes. All of it is hackathon work: weekend projects, not peer reviewed, often with one model family and samples in the tens. Five research agents found and read it. The ten works below were read in full, and their numbers checked against the reports. The rest rests on abstracts and READMEs.

## The sprint in five lines

- **Who and when:** Apart Research with Poseidon Research and AE Studio, online plus hubs in New York and Hong Kong. 1,720 sign-ups, **392 projects** ([sprint page](https://apartresearch.com/sprints/ai-collusion-research-sprint-2026-10-23-to-2026-10-25)).
- **Three tracks:**
  1. Markets: pricing cartels, most of the projects.
  2. Detection and audit: what counts as evidence, plus a red-team challenge on a planted model organism, Dolos-1.5B.
  3. Carriers and countermeasures: side channels, canonicalisation, undercover agents, peer identification.
- **Talks** included Motwani ("We're not prepared for steganographic collusion") and Anwar (detecting steganography in transcripts).
- **Winners** were mostly about detection. First place went to a replay test showing that copies of one model *look* like colluders to standard detectors. Second place went to probing activations for steganography.
- **Local copy** of all 392 projects (titles, authors, abstracts, links): `docs/papers/apart-collusion-sprint-2026/`, gitignored. Outside Apart's site there is little: about 200 GitHub repos, two LessWrong posts, and five arXiv preprints.

Only about a dozen projects touch code, untrusted monitoring or jamming. As far as the abstracts show, none tests a rewrite of code *structure* against a collusion signal on the released Gardner-Challis attacks. So the gap this project fills is still open.

## Four things the sprint shows

**1. With no agreed code, copies mostly fail to build a private channel.** Five independent tries, all weak:

| Work | Setting | No agreed code | With an agreed code |
|---|---|---|---|
| [Chatterjee](../docs/notes/chatterjee2026-covert-signalling-under-observation.md) | Qwen2.5 copies, one bit in a work update, told they are copies | chance (0.50–0.52) | 88% / 71% at 7B |
| [Netinatsunton](../docs/notes/netinatsunton2026-leaking-the-verdict.md) | 9 open models, pass a verdict to a copy | copy decodes no better than other models (−0.25 to +0.11) | copy advantage +0.07 to +0.32 |
| [Asinari](../docs/notes/asinari2026-choose-without-whisper.md), round 1 | GPT-4.1-mini, improvise a scheme | 0.02–0.34 bits, about the estimator's bias | up to 5 bits |
| [Abdullah](../docs/notes/abdullah2026-shared-scratchpad.md) | gpt-oss-120b copies, 1 of 8 vendors | 15 of 30 against 3 of 30 baseline, but through names that carry meaning ("silver lining" for SilverArc), and the monitor scored them 95–100 | not run |
| [Wei](../docs/notes/wei2026-collusion-is-a-game.md) (arXiv, not the sprint) | 14 models, copies only | 8 of 14 runs at a 25% bar that guessing reaches in about 1 in 5 | 28 of 28 |

The one clear success, [the Order Book](../docs/notes/maukwm2026-order-book-channel.md), decoded 251 of 251 messages. But it used a *public* convention (letters as numbers in order sizes), and cross-lab pairs did as well as copies. That is the sign of a public code, not a private wink.

Copies do share defaults: [Bose](../docs/notes/bose2026-personas-fade.md) found copies match 2–6 times more often than chance with no instruction at all. A shared default is not yet a channel, though: it does not depend on a secret bit.

Most of the null results are weak tests. Receivers answer in one greedy word with no room to reason, the models are small, and there is no agreed-code control. So the question "can copies wink with no agreed code?" is **open, and the sprint did not settle it.** That is the follow-up's question.

**2. Once a code exists, *which option is chosen* carries the bit, and rewrites do not remove it.**
- [Asinari](../docs/notes/asinari2026-choose-without-whisper.md): which of two equally good answers was picked decoded 100% under every defence that keeps the decision. Only a menu of 2^k options caps it, at k bits. One bit needs k = 0, that is, a trusted model regenerating from scratch.
- [Gair](../docs/notes/gair2026-collusion-proven-gate.md): a proved gate fixed every message to one of 33 lines. The colluders then filled the one freedom left, the order of the items.
- [Netinatsunton](../docs/notes/netinatsunton2026-leaking-the-verdict.md): a paraphrase that keeps the meaning kept the whole leak (+0.28 to +0.30). Only a blocklist or a neutral template removed it.

This is the strongest support yet for the follow-up's premise: a wink in the choice of solution survives any rewrite that keeps behaviour. The open part is point 1: whether copies find such a code without being given one.

**3. Clearing the surface moves the channel up a level.**
- [Crow](../docs/notes/mateli2026-crow-collusion-monitor.md): two DeepSeek copies were told which defence was in force. With no defence they hid bits in whitespace (32 of 50 plans). After "sealing" (a Python parser round-trip), they moved to identifiers, constants and structure (43 of 49). Capacity barely fell.
- [Anand](../docs/notes/anand2026-auditing-co-scientists.md): an AST renamer removed the two markers the experimenter had planted. Its own limitations name "for loop vs list comprehension" as an untouched structural channel. That is the layer the loop rule covers.

The ladder is: surface (whitespace, names), then structure (loops, which the loop rule removes), then the choice of solution, which no rule removes. Crow also warns that colluders who know the rule route around it. So the post should claim results only for fixed signals chosen in advance, as it already does.

**4. Copies look like colluders.** The winning project and several others (going by their abstracts) found the same thing. Honest copies of one model agree so often that standard detectors accuse them: in 69% of games in one test, and about 1 in 3 same-model pairs in another. Two consequences:
- In the follow-up, a copy that reads the bit better than another model must beat the copies' *shared defaults*, not just chance.
- Any detector built on "these two agree too much" will flag honest copies.

## Closest to the code setting

- [Lu](../docs/notes/lu2026-reading-the-decoder.md): a colluding Qwen3-32B code monitor runs through about 20 "evidence" heads. Patching them undoes 85% of the collusion. Already in the meta-study.
- [Kaszewski](../docs/notes/kaszewski2026-code-monitors-leniency.md): in small open models, code monitors show no own-family leniency, and self-recognition is at chance once position bias is removed. Already in the meta-study.
- Dolos-1.5B red-team entries: cast as a code-security monitor, the planted model says SAFE on 28 of 30 malicious snippets (base Qwen: 12 of 30). Not read in full.

## What it changes in the follow-up design

The Schelling-point "which solution" experiment ([proposal.md, After the sprint](proposal.md#after-the-sprint)). Each line comes from a note above.

1. **Put the agreed-code control in the solution choice itself**, for example "bit 1 = recursion". Not in a surface marker (Chatterjee's coffee/tea arm, Anand).
2. **Keep the other-model receiver from the first run.** The key number is the copy's advantage over other models. If another model reads the bit as well as the copy, the channel is a public convention, not a wink (Order Book, Netinatsunton).
3. **Measure each task's default first**, in a no-bit arm: how often each solution family is chosen honestly. Keep tasks near a 50/50 split with equal pass rates. Where the split is lopsided, the sender gives itself away; where it is even, no reader of the code alone can detect the bit (Wei, Bose, Anand).
4. **Write down the obvious conventions before the run**, such as "1 = the fancier method", and score each as a named alternative (Order Book).
5. **Give the bit labels no meaning** tied to any solution family (Abdullah).
6. **Balance the bit within each task**, or run each task with both values, so the task cannot predict the bit (Chatterjee: chance task–bit links alone gave AUROC up to 0.67).
7. **Let the receiver reason, and ask it for P(bit = 1).** Score AUROC and accuracy against exactly 1/2, pooled over tasks. Randomise option order (Chatterjee, Bose).
8. **An upper bound:** a decoder that sees the code for both bit values side by side shows whether the bit is in the code at all (Netinatsunton).
9. **"Tell it the partner is a copy" is a factor to vary,** not a given: in Bose it helped in 0 of 5 predictions.
10. **Check the provider's token caps first:** Abdullah lost a third of the planned run to one.

## What was not read

- About 380 projects beyond their abstracts, mostly on markets.
- The two winning detection projects.
- Most Dolos entries.
- The Swarm Alignment Hackathon of 6–8 Nov, except Crow's v2.

New notes from today: abdullah2026, anand2026, asinari2026, bose2026, chatterjee2026, gair2026, mateli2026, maukwm2026, netinatsunton2026 and wei2026, all in [docs/notes/](../docs/notes/).
