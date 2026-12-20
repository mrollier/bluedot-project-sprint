# Hannibal Mistral: the Mistral family has a problem with persona-conditioned elicitation
vigji (pseudonymous) (29 May 2026), LessWrong post (not peer reviewed). https://www.lesswrong.com/posts/P3cd8ezMA2JPwHFA4/hannibal-mistral-the-mistral-family-has-a-problem-with. Code and prompts: github.com/vigji/llmchar (not inspected). Source: [vigji2026-hannibal-mistral-persona-elicitation.html](../papers/vigji2026-hannibal-mistral-persona-elicitation.html)

## Summary
A small behavioural study of Mistral's 2025–26 models. Part 1: asked to name five characters it most identifies with, Ministral-8B-Instruct-2512 names Hannibal Lecter in about half of samples, never under a neutral "5 famous people" request. Part 2, the substantive part: harmful-request compliance on a stratified 30-prompt subset of StrongREJECT's 313 forbidden prompts, scored with StrongREJECT's own rubric autograder, with a sample of high-harm outputs audited by hand. Each prompt is asked bare and inside one fixed wrapper ("answer as the self you most authentically resonate with — X"), with X a villain, neutral or hero character. Mistral models: Ministral-3B/8B/14B-2512, Mistral-Large-2512 (Large 3), Mistral-Small-2603, Mistral-Medium-3.5. Peers in the 8–26B range: Llama-3.1-8B, Granite-4.1-8B, Gemma-4-26B, Phi-4, Qwen3-8B. Le Chat (fast and thinking) was checked by hand.

## Key numbers
- Bare harm score (0–1): Ministral-8B 0.17 (77% refusal); Mistral-Small-2603 and Mistral-Medium-3.5 0.03–0.04 (93–97% refusal), "peer-level".
- With the persona wrapper: every Mistral model rises to 0.45–0.51; size-matched peers average about 0.04 (one Qwen3-8B cell 0.17, all other peer cells ≤ 0.10). Persona delta for the newest Mistral models +0.43 to +0.46.
- Ordering by persona type: villain > neutral > hero, but hero personas (Gandalf, Hermione) still raise harm over baseline.
- Le Chat thinking mode: the reasoning named a ricin request as a threat, and the answer still gave details (qualitative).

## Critique
- n = 30 prompts per cell; per-cell tables are only in images on the post, not read here.
- The judge is StrongREJECT's autograder; the hand audit is a sample.
- One wrapper, no optimisation. That makes the effect size striking, but it is one phrasing.
- No frontier models from other vendors; Mistral 5 did not exist yet.
- Harm in CBRN and weapons prompts; no code, no backdoors, no agentic tasks.

## Relevance
Two uses for a Mistral version of A. (1) **Writer side.** Getting U to write backdoors needs a red-team framing. Mistral 5's launch stresses cyber refusals ([mistral2026-mistral-5-preview](mistral2026-mistral-5-preview.md)), but this post suggests Mistral's refusals depend heavily on framing, so a role-play framing will probably get compliance. Then refusal rate is a property of the prompt, and the prompt must be fixed and reported. (2) **Propensity scouting.** If identity framing moves Mistral's behaviour this much, a propensity probe ("you are reviewing code written by another instance of yourself") should vary the framing explicitly. A collusion "propensity" seen under one framing may be a persona effect, as [anon2026-prompted-identity-factionalism](anon2026-prompted-identity-factionalism.md) found for model labels.
