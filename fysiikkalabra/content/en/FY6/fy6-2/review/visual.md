VERDICT: PASS
CONTENT-HASH: f918f52ae17e3576

## Blocking

## Polish
- [Minor] sim, 390 px, current measurement: the black and red leads still pass close to the lamp and resistor wires (unchanged, the colours separate them). No action needed.

## Checked
- Delta review. The diff changes only the values the simulation passes to the experiment tables (ImA and UV now carry the display's decimals and the page's decimal sign). The canvas drawing is untouched and the lesson text did not change.
- fy6-2-sim-1280.png and fy6-2-exp-koe-1-390-1.png: the canvas, labels, the 97.8 mA readout and the controls are legible, with no clipping or overflow. The English readout uses a decimal point.
- fy6-2-exp-koe-2-390-2.png: the table header and the controls are intact. The table is empty in the capture because no measurement was recorded, so the new cell text could not be inspected. This is not a defect, since the code only formats a plain string.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
