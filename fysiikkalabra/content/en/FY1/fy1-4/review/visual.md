VERDICT: PASS
CONTENT-HASH: 31b2333a8dbfd41e

## Blocking

## Polish
- [Minor] Simulation canvas at 390 px (fy1-4-sim-390): axis tick numbers and the $s$ (m) / $t$ (s) labels are about 8-9 px (carried, canvas scales down); the added glow does not make this worse.
- [Minor] Data set 3 (extra-fy1-4-360-a3): the point at $t=0$ sits on the vertical axis and its white ring is partly hidden by the axis; an inset of the $t$ range would show it whole (not new).

## Checked
- Delta: only sim.js drawing changed (paper sheet, minor grid, glow on lines, bead data points, deviation feet, decimal sign from the page language).
- Opened fy1-4-sim-1280 and fy1-4-sim-390: canvas, controls, readout and closed boxes intact, no clipping or overflow.
- Opened extra-fy1-4-1280-a2 (data set 2, best-fit line shown) and extra-fy1-4-360-a3 (data set 3, 360 px).
- Opened extra-fy1-4-ennen-jalkeen-390 (before and after, data sets 2 and 3): same layout, scales, colours and positions; only shading added.
- Points stay distinct from the lines (blue beads against orange line and dashed green best fit); the deviations stay readable (red segments with a small foot on the line); the faint half-step grid does not compete with the numbered grid.
- Axes keep quantity and unit in LaTeX; readout values use the English decimal point ($0.30\,\text{m/s}$, $0.758\,\text{m}$); the English canvas ticks use integers and the decimal sign is now language-aware.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
