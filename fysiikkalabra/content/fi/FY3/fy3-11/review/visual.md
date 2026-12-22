VERDICT: PASS
CONTENT-HASH: 11e87a699afb83f3

## Blocking

## Polish
- [Minor] sim.js bars() — the only change (the "lämmitys" caption is hidden while the piston returns) happens in a state that no capture shows, because the captures cover only the heating run. By the code it only removes a caption, so the bars, labels and graph cannot be affected. Optional: add a mid-return capture next time.

## Checked
- Delta: sim.js bars() signature and caption condition only (diff read).
- sim-390, sim-1280 (via lab-1280), sim-t50-1280, sim-t100-1280, exp-exp-2-390-1.
- In the heating states and the initial state the caption "lämmitys" is still shown under the bars. The graph, the p ΔV area, the Q and ΔU + p ΔV bars, the LaTeX labels, the controls and the readout are intact and unclipped. The layout is unchanged at 390 and 1280 px.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
