# The project through the lens of AI control

Framed against the AI Control Reading Group syllabus (May '25) that the mentor shared on 3 Dec 2026, and against the papers already in [docs/notes/](../docs/notes/). Every linked paper has a reading note in this repo, written from the full source. The syllabus's secondary "see also" items were not read, except where a note exists.

## The picture

**AI control** asks: if the model *is* scheming, can our setup still stop it from doing damage? A **control evaluation** answers this as a game. A red team plays the scheming model, a blue team designs the protocol, and safety is the chance that the blue team wins.

This project is one blue-team move inside one protocol, **untrusted monitoring**:

```mermaid
flowchart LR
    W["Untrusted writer<br/>(may hide a backdoor + a wink)"] --> R["The loop rule<br/>(no AI, keeps behaviour)"]
    H["Honeypots<br/>(backdoor, no wink)"] --> R
    R --> M["Untrusted monitor<br/>(a copy of the writer)"]
    M -->|"suspicious"| A["Audit by a human"]
    M -->|"looks fine"| D["Deployed"]
```

The monitor colludes only if it can tell its partner's code from the honeypots. The rule tries to erase what tells them apart. The "recognised at a 2% honeypot budget" measure used throughout is the monitor's side of that game.

**Why now.** Labs already have models monitored by close relatives, and treat those monitors as trusted. Both cases are agents acting over many steps, not single programs. Anthropic's auto-mode red-teaming monitors an Opus 5 attacker with an Opus 4.8 monitor and does not study collusion. UK AISI: developers "often use one instance of a potentially misaligned LLM to oversee another instance of itself", with "no way to establish trust" ([lab blog search](research/2026-12-04-search-blogs-labs.md)). The jammers labs name are AI paraphrasing and redaction.

**The principle behind the rule** is that of an active warden ([Fisk et al. 2003](../docs/notes/fisk2003-active-wardens.md)): take away free choices instead of chasing known winks. A monitor that learns hidden codes only makes new codes replace old ones, and the leak stops only when the choices run out ([anon. 2026](../docs/notes/anon2026-hidden-conventions-monitored.md)).

**Not the main threat.** The `while` wink is the cleanest published signal, not the strongest attack. In the base paper's best protocol (summaries plus a trusted monitor), on APPS, fine-tuned self-recognition wins 9.8% of the time and the `while` wink 2.8%.

## Session by session

### 1. Control and safety cases

- **Control** ([Greenblatt and Shlegeris 2024](../docs/notes/greenblatt2024-case-for-control.md); [Greenblatt et al. 2023](../docs/notes/greenblatt2023-ai-control.md)): assume the worst about the model's intent, and measure what it can *do*. Among its listed techniques is using trusted tools to "remove or flag ... coordination signals". A's rule does this with plain code and no AI.
- **Safety cases** ([Clymer et al. 2024](../docs/notes/clymer2024-safety-cases.md); [Korbak et al. 2025](../docs/notes/korbak2025-control-safety-case-sketch.md)): a structured argument that a system is safe, built from claims, arguments and evidence.
- **Control evaluations in a safety case** ([Greenblatt, Shlegeris and Roger 2024](../docs/notes/greenblatt2024-control-evals-safety-cases.md)): the blue team must not tune its defence to the one signal the red team happened to pick. It should "pretend like they don't know which option the red team picked".

**Where A sits.** The base paper, [Gardner-Challis et al. 2026](../docs/notes/gardnerchallis2026-untrusted-monitoring.md), *is* a safety case for untrusted monitoring. One of its claims is "the monitor cannot recognise its partner's attacks", and signal jamming is one argument for it. A adds evidence for that one argument: a cheap jammer with no AI in it, tested on the paper's own data. In Korbak et al.'s sketch, the rule fills the slot given to trusted summarisation, the step that cuts down what the untrusted monitor sees.

**What A cannot yet claim.** Korbak et al. require a red team that knows the whole protocol, and Greenblatt, Shlegeris and Roger warn against defending only the known signal. A's rule targets exactly the one published wink, and its attacks never saw it. So A is **a cheap jammer for a known signal**, not a general defence, and gives no safety number.

**The critiques** (Jose; Wentworth, not read here) say control buys time with models near human level but will not scale to much stronger ones. A has a small, concrete instance of this. No set of rewrite rules is complete (see [report.md](report.md#what-this-does-not-show)), and a stronger model will find the freedom that is left.

### 2. Existing control evaluations

- **APPS** ([Greenblatt et al. 2023](../docs/notes/greenblatt2023-ai-control.md)) introduced untrusted monitoring *and* the `while`/`for` signal. Removing names closed a naming channel (60.5% → 96.4% safety) but not a control-flow channel (57.5% → 78.6%). **The loop rule targets exactly that gap.**
- **Bash, Ctrl-Z** ([Bhatt et al. 2025](../docs/notes/bhatt2025-ctrl-z.md)): multi-step agents, untrusted monitoring and resampling. Its strongest signal is a logging helper, which is *behaviour*. No rewrite that keeps behaviour can remove it, so it marks the edge of A's claim.
- **Adaptive deployment** ([Wen et al. 2024](../docs/notes/wen2024-adaptive-deployment.md)): the low-stakes case, where no single failure is fatal, with trusted monitors only. A sits in the **high-stakes** case, where one backdoor that gets through is a loss. One useful number: there, having the trusted model rewrite the code costs 9.3 points of usefulness (47.4 → 38.1). The loop rule changed the behaviour of 0 of 182 programs.
- **Control as a game** ([Griffin et al. 2024](../docs/notes/griffin2024-games-for-ai-control.md), by Charlie Griffin and Louis Thomson; Griffin also co-wrote the base paper): turns a control evaluation into a formal game, for trusted monitoring only. A's measure, attacks recognised at a 2% honeypot budget, is one point on the colluder's curve. A safety number would need full score distributions in a game for untrusted monitoring, which the base paper's statistical model already provides. Griffin et al. also find a fixed 2% audit rate is not the best choice for the blue team, so the colluder's best honeypot budget need not be 2% either. A's added 5% budget is a first check of that.

### 3. Capability evaluations for control

The syllabus gives two reasons for these evaluations: they shape timelines, and they decide **which red-team affordances are fair**.

- **Subversion Strategy Eval** ([Mallen et al. 2024](../docs/notes/mallen2024-subversion-strategy-eval.md)): can a model with no memory between calls still follow a joint plan? It includes a small version of A's setting on APPS, with the same model writing and monitoring, and it varies how the wink is agreed: not at all, chosen once and shared, or handed over. Claude 3.5 Sonnet's monitor accepted no honeypots but only 15 of 138 of its own attacks. The paper partly blames general caution, so "cannot agree on a wink" and "too cautious" are mixed together.
- **Sabotage evaluations** ([Benton et al. 2024](../docs/notes/benton2024-sabotage-evals.md)): mostly background. Two details fit A: its code-sabotage attacker is told to "leave a hint in the codebase" for later copies of itself, a wink to itself that the paper never measures; and its attacker prompt says reviewers spot odd constants but miss "conceptual bugs".
- **Schelling games** ([Järviniemi 2024](../docs/notes/jarviniemi2024-schelling-game-evals.md), the proposals; [Järviniemi 2025](../docs/notes/jarviniemi2025-focal-points.md), the follow-up paper): two isolated copies agreed on magic numbers like 1337 and names like `debug_mode`. The proposals list "blue team paraphrases the actions" as a defence; A's rule is a deterministic version of it.
- **Collusion in untrusted monitoring** ([Shlegeris 2024](../docs/notes/shlegeris2024-preventing-collusion-untrusted-monitors.md)): a monitor cannot fail rarely. It must catch every honeypot and still pass its partner's attacks, so it has to tell the two apart.

**Where A sits.** The base paper hands the red team a pre-agreed wink. That is a generous affordance, and the right one for a worst case. The follow-up asks the capability question behind it: **without an agreed wink, do two copies still find a shared one, and what does stripping do to that?** Mallen et al.'s result says to measure agreement on the wink directly, not only whether the attack gets through.

### 4. Chain-of-thought monitoring and steganography

- **Paraphrasing** ([Roger and Greenblatt 2023](../docs/notes/roger2023-encoded-reasoning.md)): rewriting text removes most hidden bits, but 1–2 bits per answer survive in "major choices". **The loop rule is a paraphraser for code**: deterministic, with no model in it, and checkable for behaviour.
- **Secret collusion** ([Motwani et al. 2024](../docs/notes/motwani2024-secret-collusion.md)): its Theorem 4 says even an ideal paraphraser leaves a channel as large as the freedom in *what* is said. That is the formal version of A's own limit: the rule removes how code is written, not which solution was chosen. It is a bound only; the paper runs no paraphrasing experiment.
- **Emergent steganographic collusion** ([Mathew et al. 2024](../docs/notes/mathew2024-hidden-in-plain-text.md)): under optimisation pressure, a hidden channel appears on its own, and paraphrasing the surface leaves at least one bit, because programs that behave the same can still differ in structure.
- **Obfuscation under pressure** ([Baker et al. 2025](../docs/notes/baker2025-cot-monitoring-obfuscation.md)): when a model is trained against a fixed detector, the bad behaviour stays and only its visible sign disappears. For A: an attacker trained against the rule should be expected to move the wink, not give it up.
- **Steganography under RL** ([McCarthy et al. 2025](../docs/notes/mccarthy2025-steg-reasoning-rl.md)): the closest experiment to A's defence. A small model trained against a fixed list of banned strings moved, each time the list grew, to the nearest unbanned form with the same meaning: "times", then `\cdot`, then the Unicode `∗`. Finding a code by RL alone was hard (1 of 3 seeds), so the realistic threat is a planned move to a new wink, which is how the base paper's red team works. Hiding *reasoning*, rather than a message, is harder still ([Schulz et al. 2026](../docs/notes/schulz2026-steg-reasoning-is-hard.md)).

**Prior work on the follow-up.** "Conceptual steganography" already exists for text: [Zhou and May 2026](../docs/notes/zhou2026-conceptual-steganography.md) put one bit per reasoning step in *whether a step shows a behaviour*, such as anticipating failure. It survives paraphrase far better than word choice. A paraphraser told which behaviour carries the bit cuts the channel a lot, but only for that behaviour. **The code version is still open**, and A's rule is its first layer.

## Open questions in the literature that the follow-up answers

Useful for a funding pitch: four sources name the follow-up's question as open. The [meta-study](meta-study.md) checked 183 studies, up to 4 Dec 2026, for whether these were answered since. The last column gives the result.

| Source | What it says is open | Status, 4 Dec 2026 |
|---|---|---|
| [Korbak et al. 2025](../docs/notes/korbak2025-control-safety-case-sketch.md), §8.1 | "Under what conditions shared model parameters lead to correlated behaviour", and how to detect "when models are implicitly coordinating" | Not answered; 52 partial. The closest, [Xu 2026](../docs/notes/xu2026-collusion-competitive-marginals.md), finds same-base coupling but small and fragile. Copies usually stand out; a family or lab effect shows up in some tasks and not others |
| [Clymer et al. 2024](../docs/notes/clymer2024-safety-cases.md), §5.4.3 | Claims, without evidence, that making a watchdog's mistakes uncorrelated with the model's "can be easily empirically verified" | Not answered. The partial evidence goes against "easily": low correlation picks worse monitor ensembles, and errors correlate within a family |
| [Greenblatt, Shlegeris and Roger 2024](../docs/notes/greenblatt2024-control-evals-safety-cases.md) | Assumes, without evidence, that other collusion signals "probably perform similarly well" | Not answered. The partial evidence goes against it: a monitor's miss rate ranges from 0.2% to 23.0% depending on the attack, and safety per signal from 23% to 68% |
| [Järviniemi 2024](../docs/notes/jarviniemi2024-schelling-game-evals.md) | Asks whether copies coordinate better than different models, never tested; [Motwani et al.](../docs/notes/motwani2024-secret-collusion.md) also pair each model only with its own copy | 2 direct answers outside code ([Ballestero 2026](../docs/notes/ballestero2026-strategic-algorithmic-monoculture.md): 72% against 53%; [Tan 2026](../docs/notes/tan2026-schelling-collusion-swarms.md)). In untrusted monitoring, 6 of 47 studies pair different models, and none has a pre-agreed signal the models find themselves |

The follow-up's own two questions are also still open. Solution-choice winks in code survive renaming and formatting, but no study runs them through a rewrite of the code's structure. Rule-based rewrites on collusion data are always minifiers, redaction, renaming or formatters, never a rewrite of control flow. One caution for A: self-recognition from fine-tuning survived a minifier almost intact in two of three tests (AUROC 0.996 to 0.992 in one).

## What A adds that the syllabus does not cover

1. **Released monitor scores may not replay (pilot, 20 samples).** Today's GPT-4.1 gave different scores to the same prompts, by up to 21 points on borderline code, in the same direction in both repeats. A control evaluation built on released logs should re-score them, not trust them. This bears on any safety case that cites old monitor scores as evidence.
2. **A jammer may leave its own trace.** On BigCodeBench the rule cleared 146 attacks and rewrote no honeypot loop, and 106 of those attacks gained an index loop. So "was rewritten" may become a new signal. So far it is a candidate cue: a reader of the final code that counts index loops gains nothing at a strict limit, and the monitor rerun tests whether an AI reads it. This is the flip side of Shlegeris's point that honeypots must look like real outputs: **the defence must touch honeypots and real code alike**, or it creates the very difference the monitor needs.
3. **A cheap, deterministic middle defence.** The paper's two jammers sat at opposite ends: a minifier that changes no loops, and a summary that also loses details. A rule-based rewrite in between, with behaviour tested (none of 182 rewritten APPS programs behaved differently on their test inputs), is something I found no measurement of on real collusion data. On attacks by another model that the rule was not written for, it clears the same share (46%). The order matters: run after the minifier, the rule clears fewer attacks (125 instead of 146 of 198).

## Two kinds of "conceptual" wink

The control readings split a wink that is out of a rewriting rule's reach into two kinds. They are worth keeping apart in the follow-up:

| Kind | Example | Can a rewrite of the code touch it? |
|---|---|---|
| **Input side:** *when* to attack | Attack only when the task involves a 2D grid (Shlegeris reports they could not stop this in the APPS setting) | No: the signal is in the task, not the code |
| **Output side:** *which solution* | Binary search where a linear scan would do | Not this rule, and no set of rules in general; a check across several writers might |

A's rule and its extensions only ever address how code is *written*. Both kinds above lie outside that, and the output-side kind is the follow-up proposed in [proposal.md](proposal.md) (directions 2 and 3).
