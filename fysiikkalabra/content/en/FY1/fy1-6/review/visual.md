VERDICT: FAIL
CONTENT-HASH: 9e535817176ebc85

## Blocking
- [Major] fy1-6-sim-1280.png, fy1-6-sim-390.png, fy1-6-lab-1280.png — visual verification incomplete: the delta redraws the air scene (sky, sun, clouds, hills, grass), the falling-ball states (speed streaks, new velocity arrow, shadows, trail-dot glows) and the moving graph (line glow, pulsing ring), but every capture shows only the initial vacuum state at t = 0 (balls at rest, no arrow, no lines). I cannot judge that the new arrow stays blue and visibly distinct from the ball colours, that the white speed streaks and the sun and clouds do not hide the balls, trail dots or labels, or that the graph glow still separates A and B and the whole-second markers — fix: add captures of the air environment and of a mid-fall moment (for example t = 2 s, both environments) to the screenshot set, then re-request the delta.

## Polish
- [Minor] sim at 390 px — scene and graph are small: tick labels on the m scale and the graph are about 8 to 9 px; acceptable but the fullscreen button helps only if it is noticed.

## Checked
- fy1-6-sim-1280.png and fy1-6-sim-390.png: vacuum initial state. Tube with metal end caps and tinted glass reads well, balls A and B and their labels sit clear of the caps, graph card with shadow, legend and axes are clean, controls and readouts are intact, nothing is clipped, no overflow.
- fy1-6-lab-1280.png: simulation next to the experiments, layout intact.
- The diff (the sim.js drawing code) was read. No text, formula or lesson content changed.
- Not opened: air state and mid-fall states (no captures exist).

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
