VERDICT: PASS
CONTENT-HASH: a070c20fd656fc34

## Blocking

## Polish
- [Minor] sim canvas, end state (extra-fy3-6-loppu-390) — at t = 10 s the marker's halo touches the "24.6 °C" label at the right edge of the chart. Move the label a few px right, or hide the halo once the clock has stopped.
- [Minor] sim canvas, start state — the dashed T_eq line and the "T 24.6 °C" label are already visible before "Immerse". That is fine as a prediction aid, but the 20 °C tick and the water marker overlap slightly (cosmetic).
- [Minor] sim (all captures) — the new glow under the curves and the halo around the markers are soft and pale. Data lines and markers are still clearly distinct, so no change is needed. Keep the glow this light.

## Checked
- Delta: sim.js drawing only (backdrop and bench, shaded vessel, water gradient, body gradient and shadow, chart card, curve glow, marker halo). The webp figures and lesson.md carry only teacher-approved figure changes.
- Opened: extra-fy3-6-alku-390, ajo-1s-390, loppu-390, kylma-kappale-1s-390 (cold body, heat arrows point inward, chart axis rescaled 0–60 °C), fy3-6-sim-390, sim-1280, sim-t50-1280, intro-1280 (hero), fig-1-390.
- Layout survived. The chart text is legible at 390 px. The heat-flow arrows are red and the water and object curves keep their blue and orange. The hot and cold body colours are clear. The controls sit below the canvas without clipping.
- I did not open the other fig-N or exercise captures. The packet says the diff does not touch them.

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
