VERDICT: PASS
CONTENT-HASH: 72062d1c3147c380

## Blocking

## Polish
- [Minor] sim canvas, extra-600K-2dm3 (390 and 1280 px) — at 600 K the red column pokes a few pixels above the rounded top of the thermometer tube, so the top reads as flat and clipped. Start the liquid's top at ty+2 when level is at its maximum, or clip it to the tube.
- [Minor] sim canvas, extra-600K-2dm3 — the particles fill only the left two thirds of the $2{,}0\,\text{dm}^3$ space in this capture. Most likely it is a snapshot just after expansion. If it persists in a running simulation, check it. For science: the gas should spread over the whole volume.
- [Minor] sim at 390 px — the streaks and the $V$ label under the cylinder are small (about 11–12 px). They stay readable and are unchanged from before, so this is optional.

## Checked
- Delta (graphics only in sim.js scene(); no control, text or label position changed). I opened these captures:
- sim-390 (initial state), sim-t100-390 (running), sim-t50-1280 (running).
- extra-600K-2dm3-390 and -1280, extra-100K-05dm3-390, extra-450K-15dm3-360.
- All labels are still LaTeX and none is clipped or overlapped: `$V = …\,\text{dm}^3$`, $600\,\text{K}$ and $100\,\text{K}$ on the scale, and the current $T$ below the bulb.
- The scale ticks, the piston and rod at both extremes, and the glass tube with its open end are clean.
- The gas tint warms with the temperature, and the particle streaks are subtle and distinct from the particles.
- The picture stays calm and in palette (no force, velocity or acceleration arrows are drawn). It is legible at 360 and 390 px.
- The page layout around the simulation (readout, sliders, closed boxes) is intact, with no overflow.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
