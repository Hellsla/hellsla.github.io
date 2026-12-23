VERDICT: PASS
CONTENT-HASH: fba83b8dd91c400c

## Blocking

## Polish
- [Minor] tasks.json fy6-k6 — "read the reading $m$ of the balance" is clumsy. Fix: "read the balance reading $m$".
- [Minor] tasks.json fy6-k5 and solutions.md — the standlight "burns" and has a "burning time". For an LED, "stays lit" and "lighting time" read more naturally. Optional wording.
- [Minor] solutions.md — four-digit values lack a thin-space separator ("$6400\,\text{A}$", "$1100\,\text{V}$") while "$10\,240\,\text{Wh}$" and "$86\,400\,\text{s}$" have one. Make them uniform, or leave it, since the Finnish text does the same.
- [Minor] solutions.md — the source headings `### Yleisiä virheitä` and `### Hyväksytään myös` are Finnish. The built English page shows "Common mistakes" and nothing in Finnish. Source hygiene only.
- [Minor] solutions.md fy6-k1 e) and f) — an inline `$$aligned$$` sits mid-sentence with a full stop after it. The Finnish text lays it out the same way, so this is not an English-only problem.

## Checked
- Layout, from the Finnish captures only (the English page cannot be captured): contact-1.png, plus fig-1 to fig-7 at 390 px (k1 switch circuit, battery U–I graph, charging graphs A–D, k2 graph, k3 circuits, k6 set-up, k6 graph). All are legible and nothing is clipped.
- English figure text, read from preview/en/FY6-koe.html: all 7 figures have English LaTeX labels and no Finnish words. The decimal point is used throughout ($0.2$, $5.0\,\text{V}$, $(400;\ 2.24)$, $3.0\,\text{cm}$). The aria-labels are English.
- Label length against figure space. "insulating rod" is a 143 px box starting at x=296 in a 600 px viewBox. "resistor" is 108 px wide. "connection 1" and "connection 2" are about as long as the Finnish "kytkentä". Nothing overflows or overlaps.
- tasks.json and solutions.md read in full. I found no `\times` or ÷, no plain quantity with a unit, and no decimal comma left in the English text. Written divisions use a colon, `\Delta` and `\pm` are set correctly, and multiplication is `\cdot`.
- Built English page: `lang="en"`, no Finnish text. The headings map to English ("Model answer", "Common mistakes").
- I did not open English-specific screenshots, because none exist. The packet's screenshot table was empty and I judged layout from the Finnish captures and the Finnish `shots.md`.
- The hash was a8cd92824eb0a28b at the start and again at the end.

## Scores
illustrations 5 · typography 4 · Finnish (English prose) 4 · accessibility 4
- Delta (B 536) from a8cd92824eb0a28b; earlier checks stand. Short inline text only: wording consistent with rubric and solutions, no layout effect.
