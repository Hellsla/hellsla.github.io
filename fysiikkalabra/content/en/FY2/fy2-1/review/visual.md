VERDICT: PASS
CONTENT-HASH: aab17f65c772eaca

## Blocking
- none

## Polish
- [Minor] sim canvas at 390 px — axis tick labels and the bar/chart text stay small (about 8-9 px) as before; the new soft shadows and hills do not hurt them. Optional: enlarge if the canvas is ever redrawn.

## Checked
- Delta (sim.js drawing only: sun, clouds, hills, concrete depth, rim coping, skater details and speed streaks, shadows on panels, bar gloss, chart band edges). Opened fy2-1-sim-390, sim-t50-390, sim-t100-390 (phone) and sim-t25-1280 (laptop).
- Scene: half-pipe, dashed h0 and h = 0 levels and their LaTeX labels remain legible over the new hills and sky; the skater is recognisable, follows the slope, stays upright on the surface. Hills are pale and do not compete with the data.
- Bar: Ep blue, Ek orange, Eth red, legend and "E = 981 J" intact; the gloss does not change the colour-to-energy mapping. Graph: bands, dashed total and the moment marker with its soft ring are clear; axes and ticks unchanged.
- Controls, readout (units in LaTeX, upright) and closed boxes below the sim unchanged; no clipping or overflow at 390 or 1280 px.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
