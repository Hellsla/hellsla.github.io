VERDICT: PASS
CONTENT-HASH: 4022a6c4d47e4c89

## Blocking
(none)

## Polish
- [Minor] s9 solution, CONVERSIONS — the three chains are aligned at their own `=` signs, so one row starts left of the other two; harmless (carried).
- [Minor] fig `rengas` — bar labels "Δp = 230" and "Δp = 185" have no unit inside the figure; the axis carries it (carried).
- [Minor] fig `kartta` — "1st law" against "first law" in the text; use "first law" in both (carried).

## Checked
- Round 4 delta: rendered the s8 solution (card opened, every box open) from the built page at 390 px and 360 px, and opened the part b steps block at both widths.
- The SUBSTITUTION row for k is now split into the fraction line and "= 0.25 kPa/K". Every row fits inside its white box at 390 px and 360 px, with nothing clipped.
- A programmatic check of the s8 solution found no KaTeX element beyond the card edge. There is no horizontal page overflow (the document is exactly as wide as the viewport).
- Units are LaTeX with thin spaces. Part b reads in order: given, find, principle, reading the graph, formula, conversions, substitution, answer, reasonableness.
- The rest of the page is unchanged since the last PASS, so the earlier checks of the figures, the opening and the other solutions carry over. I did not reopen them this round.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
