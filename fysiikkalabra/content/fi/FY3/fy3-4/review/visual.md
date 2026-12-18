VERDICT: PASS
CONTENT-HASH: 1c5d9ee7f99c8ebf

## Blocking
(none)

## Polish
- [Minor] extra-0m-1000 (1280) — with the gauge at the surface the h bracket collapses to a lone tick right of the tank, and the surface line is broken by the gauge; it is correct for h = 0 but a little unexplained — optional: draw nothing for the bracket at h = 0.
- [Minor] extra-20m-1240 — the gauge at 20 m overlaps the floor line and its shadow overlaps the base plate; it reads as "on the floor", which is intended — optional: nudge the shadow.

## Checked
- Delta: only sim.js drawing code changed. Opened sim-390, sim-1280 (initial state, 10 m in water).
- Opened extra-20m-1240 at 390 and 1280, extra-3m-720-ylipaine at 390 and 1280, extra-0m-1000 at 390 and 1280 (the 360 px versions were not opened; the 390 captures show no clipping).
- In all states the LaTeX labels render, the units are upright with a thin space, and the axes carry quantity and unit (p (kPa), h (m)). The force arrows are red, the data point is a marker distinct from the line, and the dashed p0 and read-off lines are clear. In the ylipaine chart the axis is relabelled "ylipaine ρgh" and starts at 0. Readout, sliders and controls are unchanged and not clipped.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
