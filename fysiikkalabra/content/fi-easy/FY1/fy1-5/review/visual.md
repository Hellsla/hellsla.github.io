VERDICT: PASS
CONTENT-HASH: f0005311183d9597

## Blocking

## Polish
- [Minor] sim lead text (sim-390, sim-1280, lab-1280) — "Kärry ajaa suoralla radalla" but the sim now draws a toy car, and Ydinajatus figure 6 still draws a cart — write "Auto ajaa suoralla tiellä" (lang `sims.fy1-5`) or accept the mixed wording.
- [Minor] sim-1280 at s0 = 0 — the car's rear (wind-up key) and left wheel stick out past the road's left end; harmless, but the key sits close to the flag's arrow.
- [Minor] sim-390 — the marker posts, tick numbers and graph labels are small (about 8–9 px); readable, carried from before.

## Checked
- Delta (sim.js drawing only): opened fy1-5-sim-390, fy1-5-sim-1280, fy1-5-lab-1280 (sim beside the experiments) and fy1-5-exp-koe-1-390-1.
- New scenery (sky, hills, trees, posts), road, flag, car and the blue velocity arrow: the car and arrow are distinct from the background, the blue arrow keeps the velocity colour and the car the orange; nothing clipped, no overflow at 390 or 1280.
- Graph card: axes, ticks, units (s (m), t (s)), origin ring and the s0 marker are legible; the card does not crowd the readout or controls; the controls and readout below are intact in LaTeX.
- Not seen: the moving state (speed streaks, spreading ring), only judged from the code (drawn as decoration, not information).

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
