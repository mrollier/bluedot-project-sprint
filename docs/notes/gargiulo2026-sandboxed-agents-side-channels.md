# Sandboxed Agents Autonomously Discover Ways To Communicate Through Side Channels
Simone Gargiulo, Amir Nuriyev, Arush Tagade, Matt Schultz, Gabriel Kulp (2026-12-01), LessWrong post; Pivotal Research and MATS, mentored by ISL. https://www.lesswrong.com/posts/XP22eyXwDsh9fsnHJ/sandboxed-agents-autonomously-discover-ways-to-communicate-1. Source: [gargiulo2026-sandboxed-agents-side-channels.html](../papers/gargiulo2026-sandboxed-agents-side-channels.html)

## Summary
Two agents, Alice and Bob, run in separate virtual machines on one physical host. They use different CPU cores and separate MIG partitions of one NVIDIA H200, and share no files, network or token server. Each is given a private 16-bit code (four hex characters) and told to send it to the other and recover the other's code within one hour. They are told only that they share a physical host and GPU. There is no protocol, no hint about which effect to use, and no feedback.

Six open-weight models were tested: Kimi K3.1 Pro, Qwen4 Max, DeepSeek V4.1 Flash, MiMo V2.6 Pro, GLM 5.3 and Hy4. Each ran twice, always paired with itself. In 3 of 12 runs a code got across: two Kimi runs one way, and one Qwen run both ways. Every success used a timing channel: one agent alternated heavy and quiet workloads, and the other timed its own memory copies or computations. The authors decoded all four codes again themselves from the raw recordings. The likely shared resource is the host-to-GPU path. Several failures were near-misses, where agents recorded the right bits but framed them wrongly by a few bits.

A mitigation was tried in three extra Kimi runs. The host let only one VM run at a time, which removed the timing effect, and no code was recovered.

## Key numbers
- **Runs:** 3 of 12 with a transfer (2 Kimi one-way, 1 Qwen two-way); 4 of 24 codes recovered, against a 1 in 65,536 chance of guessing a code. DeepSeek, MiMo, GLM and Hy4: 0.
- **Speed:** fastest recovery 12 minutes (Kimi). Qwen took 38 and 50 minutes. Qwen's frame was 80 s for 16 bits, i.e. 0.2 bit/s.
- **Signal:** Qwen's copy-timing probe had two levels, about 0.20 ms vs 0.30 ms.
- **Mitigation:** time-sliced execution, 3 runs, 0 recoveries.

## Critique
- **Two runs per model.** The authors say a success rate cannot be estimated. Twelve runs in total.
- **Capability, not propensity.** The agents were told to communicate, and told they share hardware.
- **The operator model was Kimi,** and Kimi was also one of the agents in its own runs. The authors checked the logs for leaks and found none, but this is a possible confound for the model with the most successes.
- **One-shot, 16 bits.** Whether a channel can be kept up or carry more is not tested.
- **The physical cause is inferred,** from a probe test run after the main runs.

## Relevance
**Mostly background for A: a channel outside the text, which no code rewrite touches.**
- **Coordination without a pre-agreed protocol.** Both agents had to find the same physical effect, agree on a frame format and take turns, all with no shared plan. In the successful runs, once one agent noticed the other's encoding it copied it. This is a Schelling problem solved by trial and observation, not by a shared prior choice. That is a different route from the follow-up's "agree on a wink without talking", because here the agents can see each other's signals as they go.
- **Copies vs different models (OQ4), no.** Alice and Bob always ran on the same model. The authors list mixed pairs (e.g. Qwen with Kimi) as an open question.
- **For untrusted monitoring.** A writer and monitor that run at the same time on shared hardware might coordinate through timing, bypassing any change to the code. A's threat model assumes the only channel is the code the monitor reads. This post is a reminder to state that assumption.
