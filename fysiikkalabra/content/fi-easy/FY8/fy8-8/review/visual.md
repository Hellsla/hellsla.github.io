VERDICT: PASS
CONTENT-HASH: 4297972e4cafbcda

## Blocking

## Polish
- [Minor] fy8-8-sim-t25-1280.png — the emitted particle and its trail run off the right edge of the nucleus panel at the start of the run, so the particle is clipped for a moment. It is brief and was probably like this before, so no change is needed. If it is easy, shorten the particle's travel distance a little.

## Checked
- Delta: only sim.js changed (gradient shading, shadows, particle trails, a glow on the current cell, white edges on arrows). No text or figure changed.
- Opened fy8-8-sim-t25-1280.png, fy8-8-sim-t100-1280.png and fy8-8-sim-t50-390.png.
- The chart and the nucleus render cleanly. Visited cells are lit tiles and the current cell has an orange glow, so it still reads clearly. The nucleus has a soft shadow and the proton and neutron spheres stay distinct (red and grey).
- The alpha particle's trail is faint and does not hide the labels. The violet arrow keeps its white edge and stays legible.
- Labels, readout and controls are unchanged and not clipped. There is no horizontal overflow at 390 px or 1280 px.
- The shading is decoration only. The colour meanings are unchanged (green for a stable nucleus, violet for alpha, blue for beta).

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
