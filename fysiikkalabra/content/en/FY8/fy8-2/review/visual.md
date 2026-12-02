VERDICT: PASS
CONTENT-HASH: 820f5de69c61d207

## Blocking

## Polish
- [Minor] sim 1280 (fy8-2-sim-1280) — the readout sits above the Mode/level controls while at 390 px it sits below them; unchanged by this diff, so no action needed here. Consider the same order at both widths in a shared-component pass.
- [Minor] sim canvas — the number format switches between the decimal comma on the canvas ("-13,6") and the decimal point in the readout ("-1.51 eV"). Teacher 2026-10-31 allows this, so it is not a finding.

## Checked
- Delta: the only text change is the removal of the line "The arrow is the transition..." from sim.js. Opened fy8-2-sim-390 and fy8-2-sim-1280. The canvas, the legend, the spectrum and the readout are clear. The lead text and the three closed boxes sit below the canvas. No clipping or overflow, and no gap where the line was.
- Teacher-approved pictures: opened the hero in fy8-2-intro-1280, and fy8-2-fig-4-390 (fluorescence) and fy8-2-fig-5-390 (levels). All three are legible, with consistent style, LaTeX labels and units. I did not open the greenhouse picture separately; it is a teacher-approved picture (teacher-figure).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
