# Visual audit fy2-6 (en) — differences from fi only
Same as fi #1 (table narrow column at 390 px; en worse, see #1 below). Hero, fi-bars structure, example chain identical to fi.

## Findings
- [Minor] #1 Table "Three properties" at 390 px (`stage-selita-390-2`): the header cell renders "Weather--" followed by "dependent": source `Weather-&shy;dependent` has a real hyphen plus a soft hyphen, so wrapping shows a double hyphen. Fix: `Weather&shy;-dependent`→ better `Weather-dependent` with `&#8203;` or just `Weather-dependent`.
- [Minor] #2 Fig 3 labels "nuclear / wind / hydro / biofuels / fossil / solar" in English: "fossil" omits "and peat" (same as fi #2).
Decimal points correct in text and bars (0.9, 20.2); English figures (fig-2, fig-3, fig-4) fully translated, no clipping.

## Checked
fig-2, fig-3, fig-4 at 390; stage-selita-390-2; text of lesson.md read in packet. Other captures not opened (layout identical to fi).

## Scores
7 illustrations 5: labels translated, same quality. 8 typography 5: decimal point, thin spaces right. 9 English 5: natural, consistent. 10 accessibility 4: double-hyphen artefact in table header.
