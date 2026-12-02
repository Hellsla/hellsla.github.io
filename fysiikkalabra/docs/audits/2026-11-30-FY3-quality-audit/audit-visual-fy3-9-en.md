VERDICT: PASS
CONTENT-HASH: fa6b1da7736915ff
Mode: audit (full)

## Blocking
(none)

## Polish
- [Minor] lesson.md figure `micro-boyle` (fig-2-390, fig-row-1280) — the word "hit" floats at the top centre with no pointer; it is unclear it names the flash marks on the walls — add a short leader line to a collision mark, or drop the label (target: figures.py).
- [Minor] figure `boyle-graphs` at 1280 (theory-1280-2) — beside the photo the figure is scaled to about 415 px; the x-axis title "V (ml)" nearly touches the "p (kPa)" title of the lower graph and ticks fall to about 12 px. Fine at 390. Add vertical space between the panels.
- [Minor] lesson.md Formula section — "(Pa)" and "(m³)" are plain-text units with a Unicode superscript, not LaTeX: write `$\text{Pa}$` and `$\text{m}^3$`. Also inquiry pred-2 "60 degrees", exp-2 intro "in ml/K" are plain quantities/units.
- [Minor] Common misconception bullet 2 and the worked-example chain use `/` for division (`V_1 T_2 / T_1`, `293\,\text{K} / 283\,\text{K}`); NOTES §1 asks for a colon in chains.
- [Minor] exercise 11-22/L3 solutions — unit fractions `\tfrac{\text{kPa}}{\text{K}}` inside a fraction render very small (L2-8 capture); "40.0 cm − 10.1 cm" in the significant-figure note against 10.075 cm in the chain. Prior-knowledge line "for air γ" has tight spacing before the inline fraction.

## Checked
fig-1…fig-5-390, fig-row-1280, intro-1280, theory-1280-2/-3, example-390-1, sim-390, exp-exp-2-390-2, stage-tutki-390-3, open-exercises-L2-1280-8, L3-1280-5. No clipping, no overflow, KaTeX clean; graphs have axes, units, distinct markers and dashed extension labelled as a prediction; hero is restrained and readable. Misconception display chain and the tarkista/open states were judged from source and the layout checks, not opened.

## Scores
illustrations 4 · typography 4 · Finnish (English) 4 · accessibility 4
