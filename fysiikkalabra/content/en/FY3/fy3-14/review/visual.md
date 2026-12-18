VERDICT: PASS
CONTENT-HASH: 764f55af5cabb8ef

## Blocking

## Polish
- [Minor] sim canvas, floating cubes (t100-1280) — the cubes now sit almost fully submerged, only about 8 % above the surface, so they read as small blue ticks on the waterline. This is physically right for ice; optionally give the cubes a slightly lighter outline so they stay visible on the blue water.
- [Minor] sim canvas at 1280 px — the legend still sits close to the vessel bottom and the chart box edge (carried from the previous report, optional spacing).
- [Minor] sim canvas, cold-ice states — the readout "ice − 17,7 °C" still has a wide gap after the minus sign (carried from the previous report). Use `{-}` when the sim is next edited.

## Checked
- Delta: sim.js only (the FLOAT constant for the cubes' depth, the arrows' new start and end, and the extra colour stop in tempColor).
- Opened sim-390 (start state: cubes on the rack above the vessel), sim-t50-390 (melting), sim-t25-1280 (melting), sim-t100-1280 (end state).
- The cubes now float with a small part above the surface. The orange heat arrows end at the cubes' undersides and stay inside the water. Bars, legend and readout are unchanged, legible and not clipped.
- The new pale-cream colour stop is not visible in these states, which hold water at 0–20 °C. The tint is a presentation detail, so I did not open a mid-temperature capture.
- Page layout around the sim is intact at 390 and 1280 px (readouts, sliders, closed boxes).
- Not opened: the figures, worked example and exercises, which the diff does not touch.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
