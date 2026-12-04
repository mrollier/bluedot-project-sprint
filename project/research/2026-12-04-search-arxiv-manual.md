# arXiv website search, 4 Dec 2026

This closes a gap in the 3 Dec searches. The arXiv API rate-limited every rerun on 3 Dec (HTTP 429), so recent arXiv listings were only reached through Semantic Scholar, OpenAlex and web search.

On 4 Dec, Claude ran the 13 queries below on the arXiv website in a normal browser (Playwright), one page at a time, at the participant's request. Each query is sorted newest first and lists up to 50 results with abstracts. The raw result lists are local only (`.playwright-mcp/arxiv_q01.txt` to `arxiv_q13.txt`, gitignored).

## Queries

| # | Query (all fields) | Results |
|---|---|---|
| q01 | "untrusted monitoring" | 5 |
| q02 | collusion monitor code | 4 |
| q03 | canonicalization steganography | 0 |
| q04 | paraphrasing defense collusion | 0 |
| q05 | steganography "language model" | 50 (cap) |
| q06 | semantic steganography paraphrase | 0 |
| q07 | steganography code generation | 49 |
| q08 | Schelling "language model" | 6 |
| q09 | "focal point" coordination LLM | 2 |
| q10 | "correlated failures" language models | 8 |
| q11 | self-preference LLM monitor | 9 |
| q12 | "AI control" protocol | 31 |
| q13 | monitor ensemble sabotage | 2 |

## Counts

| Step | Count |
|---|---|
| Results listed | 166 |
| Unique arXiv IDs | 154 |
| Already in the repo (any note, screening file or the dataset) | 50 |
| Not yet seen, first version Sep 2026 or later | 5 |
| Not yet seen, Dec 2025 to Aug 2026 | 37 |
| Abstracts read (the 42 above) | 42 |
| Not yet seen, before Dec 2025 (titles screened only) | 62 |
| Included | 0 |

The 62 older titles are mostly image, video and classical text steganography, plus three LLM items that touch hidden content but not collusion or monitoring: illegible chains of thought (2510.27338), TrojanStego (2505.20118) and LLMs as carriers of hidden messages (2406.02481).

## Abstracts read that come closest, all excluded

| arXiv | Date | Title | Why excluded |
|---|---|---|---|
| 2610.26935 | 17 Oct 2026 | How Intervention History Changes AI Agent Sabotage on Subsequent Tasks | Defer-to-trusted with a trusted monitor; no collusion, no signal, no rewrite |
| 2605.26047 | 26 May 2026 | Retrying vs Resampling in AI Control | Trusted monitor in BashArena; resampling raises safety 61% → 71%. No collusion |
| 2607.14570 | 16 Jul 2026 | Democratizing Agent Deployment Safety: A Structural Monitoring Approach | A non-AI monitor (control-flow and data-flow graph diffs) that flags sabotage. It is a detector, not a rewrite before an untrusted monitor; no collusion |
| 2608.23941 | 24 Aug 2026 | More Rejective, Not More Discriminative | How many actions one trusted-monitor call reviews; no collusion |
| 2606.20663 | 9 Jun 2026 | DrugBench: Evaluating AI Control Protocols for Medication Harm Mitigation | Control protocols in medicine; no collusion |
| 2604.13069 | 20 Mar 2026 | Geographic Blind Spots in AI Control Monitors | Knowledge gaps of a trusted monitor |
| 2608.19216 | 6 Jul 2026 | Bounded Sovereignty and the Control Tax | Position paper on access conditions |
| 2609.10744 | 9 Sep 2026 | CARTS: rank-transcoding steganography | Cryptographic text steganography; no monitoring, no defence by rewriting |

The other 34 are steganography in images, 3D or networks, provably secure text steganography with no collusion setting, or unrelated uses of "control" and "ensemble".

## What this changes

Nothing in the verdicts. The website search finds no arXiv paper, up to 4 Dec 2026, that the 3 Dec searches missed and that bears on OQ1–OQ6. Recall still depends on the query terms: three queries returned nothing because the website search matches exact words, not meaning.
