VERDICT: PASS
CONTENT-HASH: 6cb35050ad218c45

## Blocking

## Polish
- [Minor] sim lead text (sim-390 caption) — still says "A trolley moves along a straight track", but the sim now draws a toy car; call it "A toy car" for consistency with the picture.
- [Minor] sim-390 — the wind-up key behind the car reads as two small circles at 366 px; decorative only, nothing to fix unless it distracts.
- [Minor] sim captures show the start state only (t = 0); the speed streaks and the turning wheels while running were not seen in a capture.

## Checked
- Delta: the simulation's redrawn scene (sky, hills, trees, road, marker posts, toy car, velocity arrow, graph box moved down).
- Opened fy1-5-sim-390 and fy1-5-sim-1280. Captures were taken at 16:51, after the last sim.js change (16:26 / commit 16:28), so they show the new drawing; the English page's hash (6cb35050ad218c45) matches the packet and the screenshot stamp.
- Ruler numbers, the s (m) and t (s) axis titles, graph ticks and the readout are intact and legible; no clipping or overlap; the graph box fits under the ruler; the velocity arrow is blue and the car orange (convention kept); the arrow sits above the car and does not collide with the flag at s0 = 0.
- Labels and readout are LaTeX with units; the controls and closed boxes are unchanged. The rest of the page is untouched by the diff.

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
