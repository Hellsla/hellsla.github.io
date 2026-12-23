VERDICT: PASS
CONTENT-HASH: d3fc9adc02d29689

## Blocking

## Polish
- [Minor] solutions.md headings — source headings `### Yleisiä virheitä` and `### Hyväksytään myös` are Finnish; the built English page shows no Finnish (source hygiene only).
- [Minor] fy7-k2 graph — the error bars are short blue ticks beside a black fit line; they read well, but the description could say what the bar size means (measurement uncertainty of $r^2$). Same as the Finnish.
- [Minor] tasks.json / solutions.md — `$q\overline{v} \times \overline{B}$` is a vector cross product, so `\times` is correct there and not a notation finding.

## Checked
- Finnish captures only (the tool cannot capture the English exam, so these are the layout reference): fig-1 to fig-4 at 390 px (flux graph, k2 graph with error bars, generator voltage graph, k7 Wien graph). Axes, units, ticks and the marked read-off points are legible and nothing is clipped.
- English figure texts: figures.json (all four aria-labels translated, decimal point, units correct) and the SVG labels in solutions.md (LaTeX, English axis titles, `(80; 1.4)`-style point labels).
- Built page preview/en/FY7-koe.html: `lang="en"`, no katex-error, no decimal comma, no `\div`, headings and exam structure read in English; first 5 000 characters of the visible text read as prose.
- tasks.json and solutions.md scanned for plain-text quantities (only aria-labels and SVG attributes match), `{,}` leftovers and `\times`.
- Not opened: English-specific screenshots (none exist), so the English layout rests on the Finnish captures and the shared components. I did not open every Finnish stage capture.
- Hash run at the start and at the end: d3fc9adc02d29689.

## Scores
illustrations 5 · typography 4 · Finnish (English prose) 4 · accessibility 4
