VERDICT: PASS
CONTENT-HASH: b2b13b9ecb30b69c

## Blocking

## Polish
- [Minor] solutions.md headings: source headings `### Yleisiä virheitä` and `### Hyväksytään myös` are Finnish; the built English page shows no Finnish (source hygiene only).
- [Minor] fig-1 (LED threshold graph): the description could say what the error bar size means (measurement uncertainty of $U_\text{k}$); same as the Finnish.
- [Minor] fig-1 label "extrapolation" is set in plain small text in the SVG; it reads, but is smaller than the axis labels (same as the Finnish).

## Checked
- Finnish captures only (the tool cannot capture the English exam, so they are the layout reference): contact-1 (opening, Osa 1 multiple choice, opened solutions) and fig-2 at 390 px (LED threshold graph with error bars, dashed extrapolation, read-off points). Axes, units and ticks are legible and nothing is clipped. I did not open the other figure or stage captures.
- English figure texts: figures.json (all four aria-labels translated, decimal point, units in LaTeX, "extrapolation" label translated).
- Built page preview/en/FY8-koe.html: `lang="en"`, zero katex-error, the only Finnish string in the visible text is the language-menu link "Selkeä suomi".
- tasks.json and solutions.md scanned for decimal commas, `\times`, `\div` and plain-text quantities outside LaTeX: none (the other matches are SVG attributes).
- Not opened: English-specific screenshots (none exist); the English layout rests on the Finnish captures and the shared components.
- Hash run at the start and at the end: b2b13b9ecb30b69c.

## Scores
illustrations 5 · typography 4 · Finnish (English prose) 4 · accessibility 4
