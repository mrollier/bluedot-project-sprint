# UK AISI's Alignment Team: Research Agenda
Benjamin Hilton, Jacob Pfau, Marie Buhl (posted as Marie_DB), Geoffrey Irving (2025-05-07), Alignment Forum post, first in the "UK AISI Alignment Team: Debate Sequence". https://www.alignmentforum.org/posts/tbnw7LbNApvxNLAg8/uk-aisi-s-alignment-team-research-agenda

## Summary
The post explains how the alignment team at the UK AI Security Institute chooses what to work on and fund. The method is to write safety case sketches for promising alignment proposals, find the holes, and turn the holes into well-defined subproblems that people in other fields can work on in parallel. The first sketch is the debate one ([buhl2025-debate-safety-case-sketch](buhl2025-debate-safety-case-sketch.md)). The team's first target is honesty, and the kind of argument it wants is an "asymptotic guarantee": a proof that a training process given enough resources produces a system with a stated property, plus evidence that training does converge.

This note covers only what the post says about debate and about missing theory. I read the whole post on 24 Nov 2026 (fetched as markdown from the Alignment Forum API). It is a companion to the institute-wide agenda published the day before at aisi.gov.uk, which I did not read.

## Key numbers
The post has no measurements. The quotable parts are its statements of what is missing.

- **Where debate stands in theory (Section 2).** "Theory expects debate (and other scalable oversight methods) will *not* converge to approximate honesty: the obfuscated arguments problem shows that honesty can be intractably harder than deception in some debate games."
- **What a fix would give (Section 2).** "asymptotic guarantees based on learning theory will usually guarantee a success rate of 1-ε". The worry is that a capable model could choose where the ε failures fall.
- **Stability as the price of the fix (Section 3).** On mitigating obfuscated arguments: "Such solutions might require strict stability assumptions, so we will examine ways to relax these."
- **Theory problem 4.2.2, "Stability threshold theorems".** "In various theoretical settings there are threshold theorems showing how to turn unstable computations into stable ones. Can we develop related theorems for the natural language context?"
- **Theory problem 4.2.3, "Stability and 'deliberate mistakes'".** "Most computations in practice will involve at least one non-stable point. For example, in debate, we might elaborate the problem a bit before presenting multiple bits of evidence, and getting the elaboration wrong dooms the whole computation." The ask: "Formalise the intuition that avoiding intentional mistakes requires weaker stability properties of the computation."
- **Theory problem 4.2.4.** Formalise honesty as distinct from correctness; this "could allow us to weaken the stability and resource requirements for debate."
- **Empirical problem 4.1.5, "Stability analysis".** "Is stability a problem in practice? Empirically examine scalable oversight protocol stability by testing the effects of small perturbations on outputs with both human and AI subjects."
- **Empirical problem 4.1.6.** "Do obfuscated arguments actually emerge as predicted?"
- **Who they want (Section 2 and close).** Theory in "complexity theory, game theory, learning theory and other areas". The post says the number of theorists on alignment "could grow by an order of magnitude studying solely existing problems".

## Critique
- It is an agenda. Nothing in it is a result, and the authors say many listed problems "are not concrete enough to work on yet".
- The stability problems are stated in words. The post predates the public prover-estimator paper and says its completeness proof was unpublished at the time.
- "At least one non-stable point" is an assertion about typical arguments with one example. No data on how common such points are or where in an argument they sit.
- The list is promised to be kept updated. I read the version served on 24 Nov 2026 and did not check its edit history.

## Relevance to project D
Problem 4.2.3 describes, in words, an argument with a single point that everything else depends on, and says most real arguments have one. That is the closest thing in this literature to a "hub claim", and the agenda asks for theory about how much such a point costs. Project D gives a toy answer in a different model: one hub costs a constant factor that depends on its distance from the target, and leaves the decay rate alone. The agenda's own question is about a different thing, intentional versus accidental mistakes at the unstable point, so the match is in the picture and not in the mathematics. The factor-graph threshold "branching × attenuation < 1" is also not one of the "threshold theorems" the post has in mind; those turn an unstable computation into a stable one.
