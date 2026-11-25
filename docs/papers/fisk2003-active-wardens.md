# Eliminating Steganography in Internet Traffic with Active Wardens
Gina Fisk, Mike Fisk, Christos Papadopoulos, Joshua Neil (Los Alamos National Laboratory and USC, 2003). Information Hiding 2002 (IH 2002), LNCS 2578, pp. 18–35, Springer 2003. DOI: 10.1007/3-540-36415-3_2. PDF: [fisk2003-active-wardens.pdf](fisk2003-active-wardens.pdf)

## Summary
The paper builds an *active warden*: a firewall-like service that rewrites all outgoing network traffic so that hidden channels in it stop working. The threat is a malicious insider, or malware, leaking data out of a high-security site.

The central idea is **Minimal Requisite Fidelity (MRF)**: keep exactly as much of the signal as the legitimate receiver needs, and destroy the rest. The authors split carriers into two kinds:
- **Unstructured carriers**, such as images, audio and plain text, are judged by a human. Their MRF is fixed by perception, so it is subjective. A warden can add noise, but an adversary can always accept visible damage to push a signal through. That is an endless game of measure and counter-measure.
- **Structured carriers** have an objective, written semantics. The authors name network protocols and "computer languages (such as XML, machine code, etc.)". Here MRF can be read off the specification, and the warden "can completely eliminate certain subliminal or covert channels". Adding random noise is not an option, because it breaks the overt function.

For IPv4 they sort every header field into a type, and each type gets its own rule:
- **Constant** (version, padding): fixed.
- **Free** (type of service, don't-fragment flag, reserved bits): set to safe defaults. The authors explicitly advise against randomising these.
- **Decreasing** (time to live): may only be lowered.
- **Tokens** (IP identification, source address): only equality between packets matters. These are mapped through a bijection that is stable within a connection.
- **Derivative** (length, checksum): recomputed.
- **Fragmentation**: payloads may be re-fragmented.
- **Dependent** (destination address, protocol, payload): cannot be changed by the warden at all.

Figure 1 gives channel sizes. Examples: 31 bits per packet in IP padding, 16 bits in the IP identification field, 32 bits per connection in the TCP initial sequence number, 16 bits in the urgent pointer when it is unused, and 6 reserved TCP bits.

The token fields are where the paper reasons about adaptive attackers. If the warden used a fixed, known relabelling f, the sender could transmit f⁻¹(x) so that x arrives. The authors therefore relabel through a cipher with a fresh pseudo-random key per connection. The TCP initial sequence number is encrypted once, and the resulting offset is applied to every later packet.

A month-long trace of more than six billion packets (Figure 2) checks the specification against real use. It shows anomalies the warden must not break: the urgent bit is set in 13,934 packets but the urgent pointer is non-zero in 1,479,773, and reserved TCP bits are set in 429,164. The prototype enforces only six rules, through a modified Covert TCP tool. The authors report "minimal delay" and "complete elimination" of data in those fields, but give no numbers.

## Critique
Strengths:
- The structured/unstructured distinction and MRF are clean and still useful.
- The field taxonomy is a model of a specification-driven rule set.
- The f⁻¹ argument is the right threat model: the attacker knows the rewriting.
- Checking the specification against real traces, before trusting it, is good practice.

Weaknesses:
- **The evaluation is a proof of concept.** There are six rules, no capacity or throughput numbers, and the full warden is "in progress".
- **High assurance comes from a finite world.** It holds only because a header has a small, fixed set of fields with written meanings. Nothing like that exists for program semantics, so the guarantee does not transfer.
- **Much is left out.** Timing channels, the "dependent" fields and low-bandwidth leakage are explicitly out of scope. The authors accept that small amounts per day will get through.
- **The keyed randomness may not be needed.** It is justified against an inverting attacker, but a deterministic many-to-one map (for example, numbering identifiers in order of first appearance) would remove the channel just as well. The cipher looks like an engineering choice: it gives a stateless bijection without a lookup table. It is not a security necessity, and the paper does not discuss the alternative.
- **One back-of-envelope figure is loose.** Over 500 million packets a day at 1 bit per packet gives about 23 GB a year, not "over 26 GB", unless the daily count is well above 500 million.
- **Two closely related lines of work are mentioned only in passing:** traffic normalisers (Handley, Kreibich & Paxson 2001) and protocol scrubbers (Malan et al. 2000), which reduce traffic to a canonical form against evasion of intrusion detection. We have read neither.

## Relevance
Bears on A ([ideas/A_code-stego](../../ideas/A_code-stego/proposal.md)). This is the classical precedent: a warden that rewrites a structured carrier so that only what the specification needs survives, with fixed defaults for free fields. Project A's loop rule is the same idea applied to Python source, so the idea is not new; the carrier and the measurement are. The paper also names the two things to measure: how much of the covert channel the rewrite destroys, and whether what the honest reader needs survives. (Note carried over from the October 2026 Iliad review; relevance rewritten 24 Nov 2026.)
