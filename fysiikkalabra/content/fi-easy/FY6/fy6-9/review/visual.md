VERDICT: PASS
CONTENT-HASH: 31f4e3e3dd1770d8

## Blocking
(none)

## Polish
- [Minor] sim-390 / before-after sheet — the current arrowheads on the wires are small at 360–390 px (the notched head on a white edge is a little lighter than the old solid triangle). They still read clearly, so this is optional. Fix: if wanted, raise the head size `s` from 8 to 9 at narrow widths.
- [Minor] sim-390 — the green charge-level colour and the orange glow still have no legend (carried over from the previous round). The labels (latautuu, 0 %) carry the meaning.

## Checked
- Delta (only sim.js drawing changed: gradients, soft shadows, glow, notched arrowheads, graph glow and halo). Opened: fy6-9-sim-390, fy6-9-sim-1280 and docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-9-ennen-jalkeen.png (before and after at 360, 390 and 1280 px, three states: charging at 0 h, full at 1 h, discharging).
- The geometry, labels and KaTeX readout are unchanged and nothing is clipped. The shading is restrained and does not hide the symbols R, A, R_s or E.
- The current arrows stay violet, the red ring on the graph point stays distinct, the soft glow under the charged part of the curve does not blur the model line, and the faint predicted curve is still separate from the part already traversed.
- The glow round the cell reaches as far as before and fades smoothly. The tint is still orange and does not collide with the violet current. At 0 A the arrowheads are gone, as before. The charge-level fill is correct at 0 %, 53 % and 100 %. The page layout below the canvas is unchanged.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
