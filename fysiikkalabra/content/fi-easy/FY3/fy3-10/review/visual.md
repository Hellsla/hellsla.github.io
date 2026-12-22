VERDICT: PASS
CONTENT-HASH: fc286bcd89553e5d

## Blocking

## Polish
- [Minor] sim canvas at 390 px — the new glow and bolt heads are fine detail that shrinks with the canvas; nothing essential is lost (bar, gauge, readout stay legible). No change needed.

## Checked
- Delta: only sim.js drawing code changed (backdrop, cylinder shading, bolts, gauge bevel, sphere sprites, flash halo, bar card and shadow). Judged from captures.
- Opened fy3-10-sim-1280 (initial state), fy3-10-sim-t100-1280 (running, wall flashes) and fy3-10-sim-t50-390 (phone).
- Particles keep the speed colour scale (blue slow to orange fast), match the legend and stay distinct against the dark gas region. Wall flashes stay visible. The bar and its dashed reference line, the axis ticks, the labels "mitattu" and "V = 100 %" and the gauge are unclipped and readable. The readout and controls below are unchanged.
- Text, formulas and figures were not touched by the diff.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
