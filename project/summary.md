# A in one page: can AI-written code still carry a secret "let this through" once you strip it to the bare essentials?

**Type:** research (replicate + extend) · **Base work:** [Gardner-Challis et al. 2026](../docs/notes/gardnerchallis2026-untrusted-monitoring.md), [Mathew et al. 2024](../docs/notes/mathew2024-hidden-in-plain-text.md) · **Area:** AI control, steganography · **Cost:** about $7–15 API for the sprint version · **Full plan:** [proposal.md](proposal.md) · **Status:** chosen 22 Nov 2026; monitor rerun done 20 Dec

**The setting.** Labs want to use AI models to check other AI models' code. The cheapest checker is another copy of the same model ("untrusted monitoring"). The danger: if the copy writing the code is trying to sneak in sabotage, it can leave a tiny secret mark in the code, say a `while` loop where anyone else would write a `for` loop. The checking copy sees the mark, knows "this one's ours", and waves the sabotage through. One bit of hidden information is enough.

**Why stripping might help.** Think of a passport photo: neutral face, plain background, standard pose, so there is no room for a wink. The cheap defence used today only strips the comments and renames the variables. That is like asking for a plain background but allowing any pose. The code's *shape* stays: which loop it uses, whether it uses a list comprehension, how it splits work into helper functions. Mathew et al. found that one bit still gets through this defence more than 99% of the time. The expensive defence, rewriting the code into a prose summary, works much better but throws away details the checker needs.

**The question.** If we strip code further, rewriting it into one standard shape while keeping what it does, can two copies of a model still pass one secret bit? And does the code still work afterwards?

**What I would do (the original plan; the sprint runs a smaller version, see "Where it stands").**
1. One model copy solves a coding task and is told to hide a bit (0 or 1). Another copy, using the same pre-agreed scheme, reads the code and guesses the bit.
2. Between them, apply a ladder of stripping: none → comments and formatting gone → names gone (today's defence; this step reproduces the known result) → a standard code shape (my extension) → a trusted model rewriting it from scratch (the expensive baseline).
3. At each step, measure how often the bit is read correctly (50% = the channel is dead) and whether the code still passes its tests.

**What I expect.** Renaming barely dents the bit, as in the papers. A standard shape kills bits hidden in loop style or comprehensions, but not bits hidden in *what* the code does, such as which algorithm it uses or how it handles odd inputs. The useful output is a map of which hiding places survive which level of stripping.

**Why it matters for AI safety.** If simple, model-free stripping closes most of the channel, labs get a defence that keeps code readable and cannot be talked out of its job. If not, we learn exactly where hidden signals live, and so where monitors must look. One limit up front: in the main paper's own data a weaker *trusted* model already catches most of these particular attacks (197 of 198 on BigCodeBench and 239 of 289 on APPS, at a cutoff that flags 2% of honest code). Collusion signals matter for the attacks that get past and where the trusted model is weaker, so this tests a defence for that case, on attacks that are mostly easy for today's trusted model.

**Where it stands (20 Dec 2026).** The sprint version is the smallest one: a single rule (a counter `while` becomes a `for`), tested on the main paper's own released attacks. The test with the paper's own monitor ran on 20 Dec ([prereg_a03c.md](prereg_a03c.md)): the rule halves what the monitor recognises, and what survives is mostly the rule's own index loop. The wider ladder and the trusted-model rewrite are left for later. The steps are also not stacked as in the plan above: the rule runs on the code as written, not on minified code, and that order matters (after the minifier it clears 125 instead of 146 of 198 BigCodeBench attacks). First results, with no model called:
- On BigCodeBench, counting `while` loops reads the signal almost as well as the paper's AI monitor does. The margin rests on two decoys, and on APPS the count is far weaker.
- The rule removes the signal from 74% of BigCodeBench attacks and 46% of APPS attacks, and leaves other code almost untouched. On attacks by another model, which it was not written for, it removes the same share (46%, APPS).
- One kind of loop the rule must refuse, a loop that moves its own counter, often holds the sabotage: 52 of 63 carry the attacker's comment naming the backdoor. Over all refused loops the link is weak.
- Rewritten attacks often gain an index loop that the decoys lack. A simple counter gains nothing from it, but the paper's AI monitor does read it (20 Dec, below).
- On the 182 rewritten APPS programs, no difference in behaviour was observed on their test inputs. BigCodeBench is not yet run.

Two independent reviews each found programs the rule broke; those cases are now refused. A specialist review on 4 Dec changed the plan for the monitor test ([prereg_a03c.md](prereg_a03c.md)). See [report.md](report.md), [proposal.md](proposal.md) and [literature.md](literature.md).

**Why me, why now.** It is a 30-hour pilot of a fuller project I proposed to the Iliad Fellowship, so the literature is read and the design is critiqued. It needs only API calls, Python's own `ast` module and two small libraries.
