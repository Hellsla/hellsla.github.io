VERDICT: PASS

## Blocking
- none

## Polish
- [Minor] weak-list (table, after-390-08/09, after-1280-07) — the empty template renders as thin empty slivers at 1280, and on a phone as three identical cards with no "Weakness" label (empty first cell) and no room to write. It is copied into a notebook, so it works, but it looks broken. Fix: put one example row (made up) or a hint "Row 1: ...", or show it as a labelled list.
- [Minor] fig-ba (after-390-05) — at 390 px the scaled type in Figure 2 (tick numbers, "before", "after", ranges line) is about 9-10 px and cramped. Fix: raise the SVG font size or widen the viewBox ratio so panels A/B are taller.
- [Minor] activities (after-390-07, after-1280-06) — the line breaks after "(" ("write the change and your prediction (" / "5 min)."), and at 1280 the 4+1 grid of cards leaves an orphan card and white gaps (card 3 and 4 are short). Fix: non-breaking space before the formula and a 1-column or 3-column layout. Same orphan gap in "What you need" (left card is half empty beside Safety first).
- [Minor] fig-loop (after-1280-01) — about 150 px white gap under the figure caption beside the taller objectives card. Fix: none needed in the template beyond centring, or accept.
- [Minor] sol-ex2, sol-ex5 (after-1280-09/10) — stacked fractions in the aligned rows touch (t1/t2 and Δϑ1/Δϑ2 rows). Fix: add `\\[0.5em]` between rows. Also sol-ex3 point 1 says "A steeper ramp" while the exercise only says "the angle of the ramp" is changed: write "A different ramp angle".

## Checked
- Opened all 29 screenshots: after-390-01..17 and after-1280-01..12 (17 + 12).
- Figure 1 (loop, 390 and 1280) and Figure 2 (panels A and B, 390 and 1280): geometry, labels, colours (blue before/after, red mean, palette consistent), captions say "example values" and "made for this course"; alt texts match the drawings (ranges 0.8/0.6 s, change -2.0 s; B overlaps).
- Tables on a phone (vocabulary, feedback kinds, before-and-after, frames, criteria): stack into readable label/value rows, no overflow, no clipping.
- LaTeX: all values with units are KaTeX with thin spaces, decimal point, `\cdot`, aligned solution chains (all six solutions and the check answer open) fit at 390 px; order principle, symbols, substitution, result, check is kept.
- Editorial: fluent plain English for non-native readers, consistent terms (version, change, mean, range), one voice, solutions complete with Given/Principle/Answer/Check. No plain unit in prose seen.
- Did not read the SVG sources; the captures showed no defect needing it.

## Scores
illustrations 4 · typography 4 · Finnish n/a (English page; English editorial 4.5) · accessibility 4
