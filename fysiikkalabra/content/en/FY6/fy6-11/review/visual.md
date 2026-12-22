VERDICT: PASS
CONTENT-HASH: d9849dde2d8d266b

## Blocking

## Polish
- [Minor] sim canvas, 390/360 px at d = 2 cm: the field lines, plate charges and ball are dense and small (unchanged by this diff, and the force arrow and \overline{F} stay readable).

## Checked
- Delta (only sim.js changed: warm background gradient, vignette, wire shadows, shaded terminal knobs, plate shading): fy6-11-sim-390, fy6-11-sim-1280.
- docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-11-ennen-jalkeen.png: before and after at 360, 390 and 1280 px, in three states (field lines, vectors with q = -3 nC at the edge, d = 2 cm with q = +3 nC).
- docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-11-en-390.png: Finnish and English pages side by side.
- The background is subtle and keeps the contrast of the green E lines, the red F arrow, the labels and the readout. Field lines, force arrow and LaTeX labels are unchanged, and the colour convention (F red, E green) holds. The shadows and the vignette add no clutter. Nothing is clipped, and the layout around the canvas (sliders, readout, opened sections) survived at both widths.
- Not re-judged: the lesson text and its figures, which are unchanged.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
