VERDICT: PASS
CONTENT-HASH: c2f82dc89996e443

## Blocking

## Polish
- [Minor] extra-20m-1240 — the gauge sits on the floor plate at 20 m, so its lower arrow is hidden and the circle touches the plate — expected for a gauge on the floor; optionally draw the lower arrow just above the plate.
- [Minor] extra-0m-1000 — at the surface the upward arrow rises above the water line into the air, and a lone tick of the h-bracket shows to the right with no bracket (h = 0) — optional: hide the stray tick at h = 0.

## Checked
- Delta (sim.js drawing code only): sim-390, sim-1280 (initial state, 10 m in water), extra-20m-1240-390, extra-3m-720-ylipaine-390, extra-0m-1000-390.
- Tank, water gradient, depth scale, gauge with pressure arrows, h bracket and pressure chart all render cleanly; labels are LaTeX with units, axes have quantity and unit, p0 dashed line, red marker and dashed guides are distinct from the blue model line. The ylipaine state correctly drops the constant term and the axis label changes to ylipaine.
- Layout of the surrounding card (readout, sliders, checkbox, details) survived at 390 px and 1280 px. The 360 and 1280 extra captures were not opened separately; the 390 captures show the same drawing.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
