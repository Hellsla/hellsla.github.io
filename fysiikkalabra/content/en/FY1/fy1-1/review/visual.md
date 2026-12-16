VERDICT: PASS
CONTENT-HASH: dfb4bd846524b8a1

## Blocking

## Polish
- [Minor] extra-fy1-1-L9-1280 / fy1-1-sim-t100-390 — at 10^9.6 m the planets are very small next to the Sun, and the brackets for Earth and Moon are hard to tell apart at 390 px. This follows from the true proportions, so it is not a defect. Optionally enlarge the brackets' end ticks.
- [Minor] fy1-1-sim-t50-390 — the readout line "Visible: ... neutron star," wraps early, so the list breaks on its own row. This is shared layout and cosmetic only.

## Checked
- Delta: only the drawing code of assets/sims/fy1/fy1-1/sim.js changed (a backdrop, a floor, a shadow, light and clipping to the floor). I judged it from the captures and did not read the code.
- Opened sim-390, sim-1280, sim-t50-390, sim-t100-1280.
- Opened extra-fy1-1-Lm10-390, Lm10-1280, L4-390, L9-390, L9-1280, L21-390, L21-360, run-390.
- Everything stays inside the canvas, and the new clip stops pictures from running over the labels below the floor.
- The floor line, object brackets, leader lines, LaTeX labels (values with units and decimal comma in the canvas are allowed), the power-of-ten scale bar and the map with its orange marker are all legible and not overlapping.
- The dark backdrop at atom and Sun scale and the daylight at human scale and Everest scale are consistent. The Milky Way and the Moon are cropped as designed.
- Contrast of the light labels on the dark backdrop and the dark labels in daylight is good.
- Page layout around the simulation (controls, readout, closed boxes) is unchanged and not clipped at 390 or 1280 px.
- Figures, theory and exercises are unchanged by the diff and were not re-judged.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
