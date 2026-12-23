VERDICT: PASS
CONTENT-HASH: de7737752f0c06d6

## Blocking

## Polish
- [Minor] fy3-6-exp-koe-2-390 (Alkutila box, also koe 1) — untouched text shows "20 °C", "90 °C" and "4190 J/(kg·K)" as plain text beside LaTeX masses — set them as inline maths when the file is next edited.
- [Minor] sim chart, koe 2 (start 90 °C) — the top gridline and tick are 80, and the start point and axis rise above them — extend the ticks to 100.
- [Minor] checks.txt — "FAIL layout 360 px" (session browser, not the CI image) gives no detail and I could not rerun it; the changed click listener draws nothing, so it is unlikely to be the cause — rerun in the CI image before the gate.

## Checked
- Delta: only the Upota button's event binding in sim.js (and the sim test file); no drawn change.
- Opened: fy3-6-sim-390, sim-t25-390, sim-t50-390, sim-t100-390, sim-1280, sim-t50-1280, lab-1280-1, exp-koe-2-390-1.
- The button starts the run at 390 and 1280 px: curves, thermometer values and heat arrows progress to the equilibrium line; layout, controls and readout are intact, also beside the experiments.
- Not checked: 360 px (no capture).

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
