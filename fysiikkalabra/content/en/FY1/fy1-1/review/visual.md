VERDICT: PASS
CONTENT-HASH: 6c34ae2626a317cb

## Blocking

## Polish
- [Minor] fy1-1-sim-t100-390 — at 10^9.5 m the Moon, Earth and Jupiter brackets are small and close together on a phone. This follows from the true proportions, so it is not a defect. It was already noted in the earlier review.

## Checked
- Delta: the only change is `assets/sims/fy1/fy1-1/sim.js`. The canvas values and the readout now take the page language's decimal sign. I judged the captures and did not read the code.
- Opened sim-390, sim-t50-1280 and sim-t100-390.
- The English page shows a decimal point everywhere: `5.0 · 10^{-3} m`, `2.3 · 10^{-2} m`, `1.7 m`, `2.4 · 10^4 m` and the readout `10^{5.1}`. No Finnish decimal comma is left.
- Labels are not clipped or overlapping and the contrast holds on the dark and daylight backdrops. The layout around the simulation (controls, readout, closed boxes) is unchanged at 390 and 1280 px.
- Figures, theory and exercises are unchanged by the diff and were not re-judged.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
