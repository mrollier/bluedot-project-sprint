# Note format

File name: `<firstauthor><year>-<short-slug>.md`, e.g. `hendrycks2021-apps.md`. Notes live in `docs/notes/` and are pushed. The source itself (PDF, saved page) goes in `docs/papers/<same key>.pdf`, which is gitignored: never put source material in `docs/notes/`.

```markdown
# <Exact title>
<Authors> (<year>), <venue>. arXiv:<id> (or OpenReview / DOI / URL). PDF: [<key>.pdf](../papers/<key>.pdf)

## Summary
What they did and found, in a paragraph.

## Key numbers
- The results we might quote, with table or section references.

## Critique
- Weaknesses, confounds, what the paper does not show.

## Relevance
How this bears on the project, and how.
```

The source must be in the first 6 lines so `tools/papers.py` can find it. Read the work before writing its note; never cite from memory.
