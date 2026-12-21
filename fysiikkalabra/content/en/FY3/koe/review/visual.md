VERDICT: PASS
CONTENT-HASH: 65e3434853ddde8b

## Blocking

## Polish
- [Minor] solutions.md fy3-k1 d) — the display `$$\begin{aligned}…$$` sits mid-sentence and is followed by ". The option…", so the full stop lands on its own line. The Finnish has the same layout. Fix: end the sentence before the display, or put the full stop in the display.
- [Minor] solutions.md — the source headings `### Yleisiä virheitä` (7 matches) are Finnish. The built page maps them to "Common mistakes", so readers do not see them. This is a source-hygiene note only.
- [Minor] solutions.md fy3-k1 c) — "the specific heat capacity of metal per unit mass is in fact smaller than that of wood" is fine as wording. "for science:" check that it holds for the spoon materials (the Finnish says the same).
- [Minor] solutions.md 17 and 158 — "metre" and "litre" are British spellings, and the rest of the file is consistent. Fine.

## Checked
- The English tasks.json, solutions.md and figures.json against the Finnish originals: line count (1114 and 509 lines) and every number per line are identical. There is no decimal comma and no `\times`, `×` or `÷`. No plain-text quantity with a unit sits outside `$…$` in solutions.md.
- The two SVGs (k2 and k6 graphs) in en/solutions.md. The aria-labels are English and match the Finnish figure descriptions, with numbers equal. The axis titles and ticks are LaTeX (`\text{mm}`, `\text{min}`, `{}^\circ\text{C}`).
- Finnish figures and layout are the reference: preview/FY3-koe.html. No English captures exist, so no English screenshot was opened.
- `practice.py check`: OK for en, fi and fi-easy.
- The hash was run at the start and at the end: 65e3434853ddde8b.

## Scores
illustrations 5 · typography 4 · Finnish (English prose) 4 · accessibility 4
