VERDICT: PASS
CONTENT-HASH: bf932acb319f5fe7

## Blocking

## Polish
- [Minor] sim canvas — at 360 px the current heads (now with a white edge) are small beside the thick wires; they read, but a slightly larger head would help.
- [Minor] sim canvas — the discharging glow on the cell box is soft and the dashed box is partly hidden at 360 px; the cell reads, but it is the lowest-contrast element.

## Checked
- Delta: only sim.js drawing changed (gradients, soft shadows, sharper current heads, can fill). No text, formulas or labels changed.
- Opened docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-9-ennen-jalkeen.png (before/after at 360, 390, 1280 px, three states: charging, full, discharging), fy6-9-en-390.png (fi and en pages), review/shots/fy6-9-sim-390.png and fy6-9-sim-1280.png.
- Layout survived: labels (LaTeX), graph axes, marker, readout and controls are unchanged and unclipped. Colours stay in the palette, and the current stays violet.
- The head quads keep the tip and base positions, so the current direction reads correctly in every state. Zero current shows no heads.

## Scores
illustrations 5 · typography 4 · Finnish 4 · accessibility 4
