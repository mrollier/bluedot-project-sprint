# Note format

File name: `<firstauthor><year>-<short-slug>.md`, e.g. `hendrycks2021-apps.md`. The PDF, if saved, is `<same key>.pdf`.

```markdown
# <Exact title>
<Authors> (<year>), <venue>. arXiv:<id> (or OpenReview / DOI / URL). PDF: [<key>.pdf](<key>.pdf)

## Summary
What they did and found, in a paragraph.

## Key numbers
- The results we might quote, with table or section references.

## Critique
- Weaknesses, confounds, what the paper does not show.

## Relevance
Which candidate in ideas/ this bears on, and how.
```

The source must be in the first 6 lines so `tools/papers.py` can find it. Read the work before writing its note; never cite from memory.
