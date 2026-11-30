VERDICT: PASS
CONTENT-HASH: 546aacc248044ff7
SCOPE: delta simulation,tests-weakened,wording from 37809b21af7c6c0d base b3ee786

## Blocking
(none)

## Polish
- [Minor] sim-390 / sim-1280 — the one-line legend under the canvas was removed (house rule: little text in the simulation); the legend for orange disc, grey ring and dashed law is now only in the closed "How to use" box, which explains it fully. Acceptable, and the orange "undecayed N" caption still carries the colour meaning on the canvas.

## Checked
- Delta: removal of the legend paragraph in sim.js, button label "Stop" changed to "Pause", and the matching "howto" wording in inquiry.json (consistent: "Start ... Pause").
- Opened fy8-9-sim-390 (366 px) and fy8-9-sim-1280: no legend paragraph, layout intact, nothing clipped, controls and readout in order, KaTeX labels render with upright units.
- The Start button is shown in the initial state; the "Pause" label is only set in code while running and was not captured. A short label with no width risk.
- The rest of the page is unchanged since the PASS at hash 37809b21af7c6c0d.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
