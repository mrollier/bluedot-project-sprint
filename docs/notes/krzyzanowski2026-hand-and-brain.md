# Hand and Brain: Defenses against Agentic Steganography in Language Models
Robert Krzyzanowski, Iván Arcuschin, Matthew Lee, Bryce Meyer, Georg Lange (Poseidon Research, 2026). ICML 2026 workshop, according to the [ICML page](https://icml.cc/virtual/2026/76954). The PDF header reads "Proceedings of the 43rd ICML, PMLR 306", but that line is the ICML template default, so it is not evidence of a main-track paper. The copy is a submission version: the file came as "406_…", the artifact link is an anonymised repository named "neurips-agentic-stego", and appendices E and K are empty. No arXiv ID. PDF: [krzyzanowski2026-hand-and-brain.pdf](../papers/krzyzanowski2026-hand-and-brain.pdf)

## Summary
The paper splits a model's output randomness into *what* it chooses to do (which strategy or algorithm, the "semantic" part) and *how* it phrases it (names, wording, order, the "syntactic" part). A payload hidden in the "what" is called *agentic steganography*. Theorem D.2 is a one-line data-processing argument: any paraphraser that keeps the strategy class fixed also keeps whatever is encoded in that class.

There are four model organisms, each with a frozen decoder:
- **Math** is synthetic. It walks a graph of clustered DeepSeek-R1-14B rollouts on 18 MATH Level-5 problems and has about 2.13 bits per anchor (16.2 bits per problem). A *trained* maths encoder failed at 7B–32B, reaching only 0.007 bits per anchor.
- **Perspective** encodes 2 bits per summary in narrative perspective.
- **Writing** encodes 8 bits per story in the narrative mode of each section.
- **Code** encodes 2 bits per Python function. It is a Qwen2.5-Coder-7B LoRA trained with SFT and then DPO. The codebook is recursion / iteration / dynamic programming / functional (comprehensions, `map`, `filter`), and the decoder is a deterministic AST analyser. The tasks are HumanEval and MBPP.

The Code organism recovers 0.864 of its chunks (recursion 1.00, iteration 0.98, functional 0.955, DP 0.377). This holds after `black` + `isort` (0.864) and after canonical renaming of every function and local (0.862). Under an aggressive Sonnet refactor, δ = 0.46 and the post-paraphrase error rate is 0.362 (Table 2).

The defence, *hand and brain*, lets a small trusted model (the hand) write the first *k* tokens at each decision point. The untrusted model (the brain) then continues from there. Theorem D.3 bounds the leak at (1 − r)·C when the hand intervenes at rate *r*, provided the positions are independent. The results:
- **Math**, with oracle anchors: 2.13 to 0.08 bits per anchor at 0.96 task accuracy.
- **Code**, with a Qwen2.5-1.5B hand, *k* = 3 and temperature 0.8: the chunk error rate rises from 0.45 to 0.70 (n = 80). A cheap regex on cue words ("approach", "let me") matches the oracle policy. At temperature 0.5, no policy does better than no defence.
- **Writing**: +0.21. **Perspective**: +0.05.

## Critique
Strengths:
- The semantic/syntactic split is clean and useful.
- The Code decoder is programmatic, not an AI judge.
- The authors report negative results: the failed maths encoder, and the label-copy probe in App H.
- The paper says the LoRA checkpoints are released (App B.6). Our check of the anonymised release on Oct 21 found the recipe card, the AST decoder and the training scripts, but no adapter weights.

Weaknesses:
- **The Code paraphrase test is circular.** All three Sonnet refactor prompts tell the model to keep the algorithm family ("a recursive solution must remain recursive"). The deterministic attacks (formatting, renaming) cannot change the AST class, by the paper's own admission. So "paraphrasing fails" is true by construction here, not tested. No rewriter that is *allowed* to change the strategy is tried.
- **The bits are handed to the model, not chosen by it.** The headline Code numbers use a prompt that spells out the codebook. The deployment version (a hidden tag) is only reported for Writing, where recovery falls to 0.305, near chance outside the opening section. Code results for the hidden-tag version are not given.
- **The units are inconsistent.** "BER" is really chunk error, so four-class chance is 0.75, while some figures mark chance at 0.50.
- **The text contradicts itself on the Code lift.** It is +0.250 in §4.2 and Table 3, but +0.213 in the conclusion.
- **The Code defence result is weak.** Undefended recovery at temperature 0.8 is only 0.55, the cell sizes are 80, and in some cells task accuracy falls by up to 11–16 points (App G). The abstract's "minor reduction in task accuracy" glosses over this.
- **The Math result is synthetic** and uses oracle anchors.
- **The independence assumption is shaky.** Theorem D.3 assumes positions are independent, yet the authors observe a downstream contamination effect themselves.
- **The paper is unfinished:** empty appendices and a truncated proof sketch.

## Relevance to our proposal
This was our "ceiling" citation, and reading it changes that framing. The Code organism's channel is *not* all at the algorithm layer.
- **"Functional vs iteration"** is a comprehension versus a loop. That is a layer 2–3 rewrite a canonicaliser can make deterministically. Map every comprehension to a loop, and the decoder reads "iteration" for both, which removes one of the two bits.
- **`@lru_cache` memoisation** can be stripped from pure functions without changing outputs, though running time changes. That folds "DP" into "recursion".
- **Only recursion vs iteration** is a genuine algorithm-level choice, and even that is rewritable for simple tail recursion.

So P1 makes a concrete, testable prediction: on this organism, capacity falls from 2 bits to roughly 1 bit per function. The organism is a multi-bit attacker with a public recipe and a programmatic decoder (the weights would have to be retrained, about 13 GPU-hours by its recipe card), which is exactly what our evaluation needs. Its limits for us: it plants no backdoors, it works on HumanEval/MBPP rather than APPS, and it gets its bits from the prompt.

The theory also fits us directly. Theorem D.2 with ∼ set to "R-equivalent" is our quantity: the information in the choice of R-equivalence class.

Hand and brain itself attacks the layer we cannot reach, so it complements rather than competes with P1/P2. The paper predicts that defences on different layers compound (App D.3).

The appendix also points to precedents we should cite:
- the network-protocol normaliser of Fisk et al. 2003, an "active warden" that canonicalises packet fields, the closest classical analogue of P1;
- Chaum's re-encrypting mix nets, the analogue of P2's random representative;
- Athalye et al. 2018 ("Obfuscated Gradients Give a False Sense of Security", arXiv:1802.00420; no note here), which the paper cites for the lesson that a defence must be randomised. That paper shows the reverse: by averaging over the randomness ("Expectation over Transformation"), it broke all three randomised defences it tested, for example random resizing from 32.8% to 0% accuracy. Hand and Brain's own guarantee rests on the hand being independent of the payload, not on randomness as such. For P2 the lesson is a warning, matching Mathew et al.
