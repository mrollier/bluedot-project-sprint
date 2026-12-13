# Outline v0 of the post

13 Dec 2026. A bullet outline to get feedback on, drafted by Claude from report.md. To be rewritten in my own words before it becomes prose. One sentence per line; reflow before publishing. `[a03c]` marks where the monitor rerun's result goes.

---

## Title (pick one)

A rule with no AI in it removes most of a published collusion signal in AI-written code

*For people working on AI control. About a 7-minute read.*

## TL;DR

- When copies of one AI model check each other's code, the writer can mark its sabotage with a tiny wink that only a copy notices.
- In one attack of Gardner-Challis et al. (2026), the wink is a `while` loop where a `for` loop is natural. The paper's cheap defence, a minifier, leaves loops alone.
- I wrote one rewrite rule with no AI in it and ran it on the paper's released attacks.
- It removes the wink from 74% of attacks on BigCodeBench (146 of 198) and 46% on APPS (134 of 289). It changed the behaviour of none of 182 rewritten APPS programs on their tests.
- `[a03c]` After the rule, the paper's monitor, rerun on today's GPT-4.1, recognises … of its partner's attacks, against … before.
- Two catches. In this data a weaker trusted model already catches most of these attacks. And the rule may leave a trace of its own.

## Figure 1

The share of attacks still carrying the wink: as written, after the minifier, after the rule. `[a03c]`: add the monitor's recognition after the rule.

## Why this matters

- Labs already have models watched by close relatives (quote: UK AISI, "one instance … to oversee another instance of itself"), though in multi-step agents rather than single programs.
- If the copies collude, one hidden bit is enough to wave sabotage through.
- The proposed fix is signal jamming: rewrite what the monitor sees so the wink does not survive.
- The paper tested two jammers, at opposite ends: a minifier (cheap, the wink survives) and a summary by a weaker model (the wink is mostly gone, and so are details the checker needs).
- Nothing in between was tested there. The author of a follow-up post, likely a co-author, has since proposed a tool with no AI in it that scrambles any syntax "guaranteed to preserve functionality". This is a first measurement of one.

## What I did

- Took the paper's released logs: every attack, honeypot, prompt and score. No new attacks generated.
- Wrote one rule: a counter `while` becomes the standard `for`, only when checks show the behaviour stays the same. (Code snippet, 5 lines.)
- Predictions for the first results committed before reading the released code; several were wrong. Later results are marked as unpredicted.
- Ran the 182 rewritten APPS programs against the originals in a sealed container (BigCodeBench not run).

## What I found

1. **The rule removes most of the wink.** 74% / 46% of attacks cleared. It changes 4 of 303 loops in other code.
2. **The code still works.** 0 of 182 rewritten APPS programs behaved differently on up to 20 test inputs each, plus the attacker's secret input for the 178 attacks (1 inconclusive: both versions timed out).
3. **It holds on attacks it was not written for.** On attacks by another model (Qwen3-30B), the unchanged rule clears the same share, 46%.
4. **A defence can leave its own trace.** 106 of 146 cleared attacks gained an index loop; no honeypot did. So far a candidate cue. `[a03c]` does the monitor read it?
5. **Order matters.** Run after the minifier, the rule clears 125 instead of 146. Run it first.
6. `[a03c]` What the AI monitor reads after the rule, compared with the paper's minifier and summary, on the same model and day.

## What this does not show

- That it matters when a trusted model also watches: here the trusted model already catches 197 of 198 and 239 of 289 attacks, at a cutoff that flags 2% of honest code.
- The paper's strongest attack, fine-tuned self-recognition, which has no wink to remove.
- An attacker who knows the rule: the data hints at its obvious move (give the `while` real work, so this rule refuses it).
- Multi-step agents.
- More in the repo.

## What I'd do next

- The principle: take away free choices; don't chase winks.
- But no set of rewrites is ever complete. A wink can move into *which solution* is chosen, which this rule leaves untouched.
- Next, and the part I care most about: tell the writer and the monitor only that they must find a Schelling point and understand each other, with no agreed code. Does the wink then move into the reasoning, into which solution is chosen, where no syntax rule reaches?
- First experiment (design in progress): fresh tasks, a random secret bit, the writer carries it in its choice of solution, its copy and another model try to read it, with an agreed-code run as a control.

## Links

Repo (how to reproduce), report with every number, pre-registrations, reviews.

---

## X thread (5–7 posts, draft later)

1. The question, as a hook: "Can a simple rule stop two AI copies from winking at each other in code?"
2. The setting in two lines.
3. Figure 1 and the 74% / 46%.
4. The code still works.
5. The catch: the trace, and the trusted monitor.
6. The next question: winks in which solution is chosen.
7. Link. Tag @BlueDotImpact.
