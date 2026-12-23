VERDICT: PASS
CONTENT-HASH: 2c0d171856777383

## Blocking
- none

## Polish
- none

## Checked
Delta: sim.js now takes the decimal sign from the page language, so I looked at what that changes in the English page.
- fy1-3-sim-1280.png (initial state): the readout, stopwatch, axis ticks and $T$ and $\bar t$ labels all use a decimal point (`2.18 s`, `-0.220 s`, `0.000 s`). Nothing is clipped.
- fy1-3-sim-t100-1280.png (10 readings): the same decimal point throughout. The dots, the orange latest dot, the green $T$ line and the mean line stay distinct and the labels do not overlap.
- fy1-3-sim-t100-390.png: the layout holds at phone width. The readout wraps cleanly, the controls are intact, and the decimal point is consistent in the canvas and the readout.
- The sim's figures, page text and formulas were not changed by the diff, so I did not reopen them.

## Scores
illustrations 5 · typography 5 · Finnish (English prose) 4 · accessibility 5
