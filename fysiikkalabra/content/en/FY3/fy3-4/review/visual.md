VERDICT: PASS
CONTENT-HASH: e944c92f2b7c98b2

## Blocking
- none

## Polish
- [Minor] sim, extra-0m-1000-1280 — at h = 0 the gauge straddles the surface line and a short stray dash sits right of the tank at the 0 m level (the h bracket's top tick without the bracket) — hide the bracket stub when h = 0.
- [Minor] sim, extra-20m-1240 — at the floor the side arrows overlap the tank's base line and plate; still readable, but a slightly higher gauge centre (gauge radius above the floor) would separate them.

## Checked
- Delta (only sim.js drawing code changed; controls, text and label positions untouched).
- fy3-4-sim-390 and fy3-4-sim-1280 (initial state, 10 m in water): tank, gauge with red force arrows, h bracket, chart with the blue line, red marker with dashed guides, p0 reference and axis labels; the controls and readout below survive without clipping.
- Extra captures opened: 20m-1240 (360 and 1280), 3m-720-ylipaine (390 and 1280), 0m-1000 (1280). The chart axis rescales correctly (400 kPa; the gauge-pressure axis without the constant term and with the title "gauge pressure ρgh"), the marker labels do not collide with the line or axes, and the quantities and units are on the axes. Force arrows are red and the line is blue, which fits the colour convention.
- Labels are LaTeX-set with thin-space units. The scale marks of the tank match the depth axis.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
