VERDICT: PASS
CONTENT-HASH: 34221b9358bcd6e0

## Blocking

## Polish
- [Minor] solutions.md fy1-k1 i) — the display `$$\begin{aligned}…$$` sits mid-sentence ("so the speed of both is … ."), so the full stop lands on its own line in the built page. Same layout as the Finnish, so it is not an English-only problem. Fix: end the sentence before the display, or move the full stop into the display.
- [Minor] solutions.md — the source headings `### Yleisiä virheitä` are Finnish. The built English page shows "Common mistakes" (7 matches), so readers never see the Finnish. This is only a source-hygiene note.
- [Minor] figures (k2, k3, k6, k7) — the English labels are LaTeX (`\text{ball}`, `\text{filter}`, `\text{Elina}`, `\text{Aaro}`) and no longer than the Finnish ones. Nothing clips. The curve-fit line in the k6 graph is dashed and has no legend entry, as in the Finnish version. No change needed.

## Checked
- Finnish captures only (the tool captures this page in Finnish, so these are the layout reference): contact-1.png, fig-1 to fig-5 at 390 px (k1 walk graph, k2, k3, k6, k7).
- The English text of the figures, read from the SVG source in en/solutions.md. Labels, axis titles and `aria-label`s are in English. Decimal points are used throughout the maths ($0.5$, $4.5 \cdot 10^{-8}$). The only unit labels are `\text{min}`, `\text{cm}`, `\text{km}`, `\text{mm}` and `\text{s}`.
- The built page preview/en/FY1-koe.html. `lang="en"`. No decimal comma, no plain-text quantity with a unit, and no leftover Finnish words in the visible text. The headings map to English.
- tasks.json and solutions.md read in full: `\cdot` for multiplication, a colon for written division, `\Delta`, `\pm` and `\mu\text{m}` all set correctly. No `\times` or ÷.
- Not opened: English-specific screenshots, which do not exist. Layout was judged from the Finnish captures plus a passing check_layout.py at 360 and 768 px.
- The hash was run at the start and again at the end: 34221b9358bcd6e0.

## Scores
illustrations 5 · typography 4 · Finnish (English prose) 4 · accessibility 4
