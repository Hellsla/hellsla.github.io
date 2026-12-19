VERDICT: PASS
CONTENT-HASH: 0573260dcf9819c2

## Blocking
(none)

## Polish
- [Minor] sim canvas, current arrowheads (round 1 finding, now mostly fixed) — the arrowheads are now about as large as before, and the round 1 finding is resolved. The white outline still makes the fill look about 1 px narrower than the old unoutlined arrows, most visibly at 360 px. It is still clearly legible. No fix is needed.
- [Minor] sim 1280, canvas right edge (new, but already noted in round 1) — a faint grey band from the soft shadow is visible at the canvas edge beside the graph. Fix: clip the shadow inside the canvas.
- [Minor] sim graph, curve halo (new) — the halo under the red curve extends along the whole zero-current stretch of the axis and slightly thickens it at 360 px. The data point stays distinct. No fix is needed.

## Checked
- review/shots/fy6-14-sim-390.png and fy6-14-sim-1280.png: the circuit, graph, readout and controls are legible, nothing is clipped, and the contrast is good.
- docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-14-ennen-jalkeen.png, fy6-14-koko-360.png and fy6-14-pari-390.png (before and after: red and blue LED, reverse silicon diode, solar cell, at 360, 390 and 1280 px). There are no overlaps. Labels I, R, U_R, U_D, U and the axes are unchanged and readable. The colours are still separate: current violet, LED glow red and blue, power orange.
- New sentences, read from the source: lesson.md line 107 and the tarkistus-3 model answer. Typography is correct: $4{,}5\,\text{V}$:n, thin-space units, the colon division and the aligned display. The Finnish is fluent and the terms etuvastus, päästösuunta and kynnysjännite are consistent. Not opened: the other figures and the exercises, which are unchanged (exercises already PASS).

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
