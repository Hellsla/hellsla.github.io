VERDICT: PASS
CONTENT-HASH: 55b5a0bfd2d16188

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
- Delta (task 88.4b, fy3-k5 d): the diff against the base branch changes only solutions.md (substitution 51.8 m, answer "at most about 51 m") and the tasks.json units_precision detail. Both are in LaTeX with `\,\text{m}`, no decimal comma. No other mention of 52 m remains. The reasonableness line (35 m + about 17 m = about 52 m) is compatible with 51.8 m. `practice.py check FY3/koe`: OK. No capture was opened (text-only change).
- The hash was run at the start and at the end: 55b5a0bfd2d16188.

## Scores
illustrations 5 · typography 4 · Finnish (English prose) 4 · accessibility 4
