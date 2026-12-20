VERDICT: PASS
CONTENT-HASH: fd4121a8319065ba

## Blocking

## Polish
- [Minor] sim canvas (parallel, 390 px) — the junction dots and the "R_2" row are small but legible; the soft shadows lower contrast of the wire very slightly, no fix needed beyond keeping the shadow alpha as is.

## Checked
- Hash at start and end (--lang en): fd4121a8319065ba.
- Delta covers only sim.js (bench vignette, wire shadows, shaded charge balls, shaded resistors and ammeter).
- Opened sim-390 and sim-1280 (series) and exp-koe-2-390-1 (parallel, resistors glowing): labels, LaTeX readouts, charge dots, junctions, resistor heat fill and ammeter all legible; the shadow and shading are subtle and nothing is clipped or overlapping; colours stay in the palette (current dots purple, voltages blue).
- Layout around the simulation (controls, readout, details) survived at both widths.
- Not reopened: figures and text, unchanged by the diff.

## Scores
illustrations 4 · typography 4 · Finnish n/a (English version) · accessibility 4
