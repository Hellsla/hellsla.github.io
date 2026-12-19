VERDICT: PASS
CONTENT-HASH: a152043ee29ee2a6

## Blocking
(none)

## Polish
- [Minor] sim 360/390/1280, current arrows — new: the white-edged arrowheads are smaller and thinner than before, so the circuit arrow (the lower-left one and the one beside the LED) is a little less prominent; at 1280 px it is still readable. Fix: make arrowheads about 15 % larger if the teacher wants the old weight.
- [Minor] sim 1280, canvas right edge — new: the bench gradient and soft shadow leave a faint grey vertical band at the circuit canvas edge beside the graph. Fix: fade the shadow or clip it inside the canvas.
- [Minor] graph halos — new: the halo under the red LED curve and the point's glow lightly blur the steep curve; the data point stays distinct. No fix needed.

## Checked
- docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-14-ennen-jalkeen.png (before/after at 360, 390 and 1280, red LED, blue LED, reverse silicon diode, solar cell), review/shots/fy6-14-sim-390.png, fy6-14-koko-1280.png.
- Delta covers only the sim drawing. Texts, labels, positions and the readout are unchanged and no clipping or overlap was seen. Labels (I, R, U_R, U_D, U, axes) keep their contrast on the warm background. Colours still separate: current violet, LED glow red and blue, power orange.
- Not opened: the other figures and the rest of the page (unchanged in this delta).

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
