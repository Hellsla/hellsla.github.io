VERDICT: PASS
CONTENT-HASH: 03c4a69146d2df7f

## Blocking

## Polish
- [Minor] sim-1280: a faint warm-grey line runs a few px past the bench's right end (the bench highlight or shadow), and the top of the sim background is lighter than the card. This is cosmetic only.
- [Minor] sim-390 (carried over): the "Assumptions of the model and explanation" and "Assumptions of the model" disclosures sit close together with similar names. This is not part of the diff.

## Checked
- Delta (sim.js: background gradient, bench, glass stands and sphere shading). Opened sim-390, sim-1280, docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-10-ennen-jalkeen.png (before and after at 360, 390 and 1280 px, three states including field lines and the 1/r^2 axis) and fy6-10-en-390.png (fi and en).
- Labels, force arrows (red), the graph and the readout are unchanged and fully legible over the new background. Contrast of the F-labels is good. Field lines and arrows stay clear against the gradient. Nothing is clipped, and the layout is unchanged at 360, 390 and 1280 px. The same canvas drawing appears in fi and en.
- The shading is subtle and does not suggest anything physically misleading. The sphere colour still encodes the charge sign (pink for +, blue for -), and the +/- symbols stay visible.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
