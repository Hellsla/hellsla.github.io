VERDICT: PASS
CONTENT-HASH: 7f9a1e17fbf4dafc

## Blocking
- none

## Polish
- [Minor] sim canvas, 360/390 px — the blue label "U = 1.455 V" still touches the battery box's dashed right edge (same before and after the change). Move the label a few px right, or give it a white backing.
- [Minor] sim canvas, 1280 px — the soft shadows and the lit balls add depth, but the dotted current path next to the wire shadow is a little busy around the ammeter. Optional, no change needed.

## Checked
- docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-8-ennen-jalkeen.png: before and after for three states (new battery, used in parallel, used in series with the switch open) at 360, 390 and 1280 px.
- fy6-8-en-390.png (Finnish and English pages side by side), fy6-8-koko-360.png, review/shots/fy6-8-lab-1280-1.png (English page, 1280 px).
- Delta covered: the bench background and white graph card, wire shadows, the lit current balls and arrowhead, the heat glow of Rs, the shaded battery, load and meters, the open switch, the graph markers and the halo of the present point.
- The simulation's labels (E, Rs, U, R, I, axes with units) are all still LaTeX and legible. The graph's quantities and units are unchanged. Markers are distinct from the dashed fitted line. Nothing is clipped, there is no horizontal overflow, and the controls are unchanged.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
