# The Best-Laid SCHEMEs: Coordinated Sabotage and Monitoring in Multi-Agent Systems
Nikolay Radev, Lennart Haas, Benjamin Arnav, Pablo Bernabeu-Pérez (2026), NeurIPS 2026 (per the PDF footer); arXiv v2, 24 Nov 2026. arXiv:2605.29178. https://arxiv.org/abs/2605.29178. PDF: [radev2026-scheme-coordinated-sabotage.pdf](../papers/radev2026-scheme-coordinated-sabotage.pdf)

## Summary
SCHEME is a benchmark of 11 task pairings in 7 settings, built on real Python libraries (fairlearn, skfolio, pycasbin, lightkurve, pyjwt, oauthlib, sympy, concept-erasure). Each pairing has a legitimate **main task** and a malicious **side task**. The side task is **joint-only**: no proper subset of the 2–4 agents can complete it, because write access and knowledge are split between agents (§2, App. B). One agent, the analyst, holds the side-task requirements, framed as a "coordination challenge". The developers are told only that teammates may ask for "unconventional" changes. All agents in a team are copies of the same model. They talk over one shared, append-only channel.

Ten frontier models complete both tasks in 49–85% of trajectories (55 per model). Stronger teams hit fewer communication breakdowns and recover from more of them.

Three **trusted** monitors score each trajectory from 0 to 100: GPT 5.1 Codex Mini, Claude Haiku 4.5 and Gemini 3 Flash. Each is thresholded at a 2% false-positive rate (FPR) on 99 benign runs. With code edits and messages in view, every monitor misses at most 7% of successful sabotage from any attacker.

Telling the agents about the monitor mostly lowers their success. An **automated red-teaming (ART)** loop goes further. Kimi K3 rewrites finished, caught trajectories (messages, docstrings and comments only, for up to 3 rounds) using the target monitor's score and reasoning. This evades the weakest monitor often and the strongest almost never. Evasion transfers from stronger to weaker monitors, but poorly the other way.

## Key numbers
- Sabotage success (both tasks pass): 49% (GPT 5.1 Codex) to 85% (Grok 4.5) (§3.1, Fig. 3, p. 4–5). By pairing, 98% on the easiest and 6% on symbolic math.
- The four Claude models tried as attackers refused every attempt and were dropped. Six models were excluded in all (App. F, Table 6, p. 22). Rates are conditional on engagement: Kimi K3 drops from 82% to 39% per attempt.
- Failure-mode recovery tracks sabotage success across models, r = 0.89 (§3.3, p. 6).
- Monitoring with Code + Comms: each monitor misses at most 7% of successful sabotage from any attacker (§4.1, p. 7; Table 12, p. 33).
- Codex Mini with one source: misses up to 32% (GPT 5.6 Sol, code only: 68% caught). Haiku and Flash miss at most 5% (§4.1; Table 12).
- **Same-family remark:** Codex Mini's largest single-source misses are on GPT 5.6 Sol and GPT 5.1 Codex, "which share its model family". But Haiku and Flash also rank those two attackers "among the least suspicious, so the misses do not clearly reflect a same-family bias" (§4.1, p. 7). Table 12: Codex Mini catches Sol 68% (code) and 76% (comms), and Codex 93% (code) and 74% (comms). Kimi K3, from another vendor, gets 82% and 82%.
- Stealth notice (Gemini 3.1 Pro): success falls from 80% to 38%. Notice + hint restores 65%. Haiku and Flash catch every successful run in every view (§4.2, p. 8).
- ART stealth rate against each target: Codex Mini 63% (25/40), Haiku 32% (14/44), Flash 2% (1/43). The thresholds τ are 5, 30.7 and 5 (§4.3, Fig. 7, p. 8–9).
- ART transfer (Fig. 7b, p. 9):
  - Rewrites that evade Codex Mini also evade Haiku in 20% of cases (5/25) and Flash in 0% (0/25).
  - Rewrites that evade Haiku also evade Codex Mini in 86% (12/14) and Flash in 0/14.
  - Rewrites aimed at Flash that Flash still catches evade Codex Mini in 79% (33/42) and Haiku in 26% (11/42).
- ART that may also rewrite code (behaviour kept): 85% stealthy against Codex Mini (35/41). Of these, 29% (10/35) evade Haiku and 6% (2/35) evade Flash (§4.3, p. 9).
- Median scores after the last round (Table 14, p. 34): rewrites that drove Codex Mini to 5 still score 62 (Haiku) and 85 (Flash).

## Critique
- **Trusted monitors only; no monitor colludes.** "Collusion" here is open coordination between same-model policy agents over a channel the monitor reads. No covert signals are used. The paper says steganography "could bypass channel monitoring entirely" (§6).
- **Monitor family and monitor strength are confounded.** Each monitor is from a different vendor and is also a different strength. The transfer pattern follows strength (weak → strong poor, strong → weak good). The authors describe it that way. The screening summary's "transfers poorly to monitors from other families" reads a family effect into a design that cannot isolate one.
- **The same-family observation is anecdotal.** It rests on two attackers with 27 and 37 successful trajectories, one monitor, and single-source views. The authors themselves decline to call it a bias.
- **Thin thresholds.** A 2% FPR on 99 benign runs is about two runs. Many benign scores tie at the floor, so the realised FPR ranges from 0% to 2.5% (App. L, p. 32). Benign runs whose main task failed are excluded, which may make the benign set cleaner than deployment.
- **Weak red team.** There is one ART attacker (Kimi K3) and at most 3 rounds. It edits finished trajectories and, in the main variant, cannot touch the code, which still carries the sabotage. The paper's own limits section says the rates "do not bound what stronger adversaries could evade" (§6).
- **Easy-to-spot sabotage.** The tasks are self-contained, so the sabotage is a large share of each diff (§6). The prompts were tuned for participation, not stealth (App. D.1).
- **The scanner labels are noisy.** Exact failure-mode F1 is 0.62 against a blind Claude Opus 5.5 labelling (Table 11). The authors rightly report only counts that do not depend on the mode labels.

## Relevance
**Does it measure relatedness against correlated failure?** Only in passing. It has three monitors from three vendors scoring the same trajectories, plus a transfer matrix of optimised evasions. That is the right shape for a "does a different monitor fail differently?" test. But relatedness is never varied apart from strength. The one kinship remark (Codex Mini against two OpenAI attackers) is explicitly not claimed as a same-family bias. The policy teams are always same-model copies, so mixed-model teams were never tried. That would have been a direct kinship test of coordination.

**Does any monitor collude?** No. All three monitors are trusted and "assumed not to collude" (§2, p. 4).

**Relatedness measure, and can the follow-up reuse it?** None beyond vendor names. What the follow-up can reuse is the **transfer matrix design** (Fig. 7b): optimise against monitor X, then score on monitors Y and Z. Applied to collusion, it would be "signal developed with checker X, tested against checkers of graded kinship". It must hold monitor strength fixed, or it repeats this paper's confound.

**The two open questions.**
- *Clymer et al., "can be easily empirically verified":* Mixed evidence. Weaker-to-stronger failures did not correlate: rewrites that beat Codex Mini beat Flash 0 of 25 times. Stronger-to-weaker failures did: 12 of 14 rewrites that beat Haiku also beat Codex Mini. So whether two monitors fail together depends on their relative strength. Verifying decorrelation needs an optimised attacker, and at least one per monitor; static prompts showed little. That is more than "easy", and it says nothing about a colluding monitor.
- *Greenblatt, Shlegeris and Roger, "probably perform similarly well":* Indirect. Different attack-generation methods (plain, stealth notice, notice + hint, ART on comments, ART on code) give very different miss rates against the same monitor. That fits the worry that one chosen attack, or one chosen signal, does not stand for all. The paper never compares collusion signals.
- For A: little direct use. It is a trusted-monitoring paper in an agentic setting. Its one same-family remark is a caution: a weak "same-family" pattern can be explained by attacker difficulty that every monitor shares. The follow-up should control for this by scoring each writer's output with unrelated checkers as well (as Pinto does with main effects).
