VERDICT: PASS
CONTENT-HASH: 68c17b52afd1e4c5

## Blocking

## Polish
- [Minor] Aineisto 3, point (0; 90) sits on the y-axis, so its bead is half over the axis and the deviation foot at about 82 °C is hard to see. Same as before the change; the data fixes the point, so no fix is needed.
- [Minor] Carried from the previous report: Ennuste 1 option figures are small at 390 px, with tick numbers about 8-9 px. The simulation canvas at 390 px also has small axis labels. They are readable, and the canvas text is LaTeX.

## Checked
- Opened extra-fy1-4-ennen-jalkeen-390.png (data sets 2 and 3, before and after), extra-fy1-4-1280-a3.png, extra-fy1-4-360-a1.png, fy1-4-sim-390.png and fy1-4-sim-1280.png.
- Delta: sim.js now draws the graph paper, glowing lines, shaded data points and deviation feet. Axes, ticks, labels, colours and layout are unchanged. Data points (blue beads) stay clearly separate from the student's line (orange) and the best-fit line (green, dashed). Deviations are red.
- The soft glow and the minor grid do not hide the data; points and lines are legible at 360, 390 and 1280 px.
- Nothing is clipped; the controls and readouts below the canvas are intact. Units and numbers in the readout are LaTeX with the decimal comma. The new DEC code is language-aware; I did not check an English page.
- I did not re-judge the rest of the page: the diff touches only sim.js, and the previous PASS covers the figures, theory, example and exercises.

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
