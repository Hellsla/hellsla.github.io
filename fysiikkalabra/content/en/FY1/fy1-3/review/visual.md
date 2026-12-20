VERDICT: PASS
CONTENT-HASH: 9aae0151da4954bd

## Blocking
- none

## Polish
- [Minor] simulation canvas, 390 px — the stopwatch caption (t_11, t_40) and the wall's faint horizontal line are small, but they are decoration and the main readings (stopwatch time, mean, T) stay legible — no action needed.

## Checked
Delta: sim.js drawing only (laboratory scene, speed streaks, plot card, dot highlights).
- fy1-3-sim-390.png and fy1-3-sim-1280.png: scene, plot card, controls and readout are intact, with nothing clipped and no overflow.
- en-fy1-3-extra-390-run.png: the running state has a ball with streaks, an orange latest dot with a halo and the stopwatch reading. The green T line and the mean line stay readable.
- en-fy1-3-extra-1280-sys40.png: 40 readings are stacked without overlapping labels. The dots stay distinct from the T and mean markers, and the orange latest dot is clear.
- en-fy1-3-extra-360-n20.png: the layout holds at 360 px, and the axis labels and the $t$ (s) title are intact.
- Colours: the ball is blue, the latest reading orange and T green, so they stay distinct. The mean line is ink, and nothing carries meaning by colour alone.
- Page text, figures and formulas were not changed by the diff, so I did not reopen them.

## Scores
illustrations 5 · typography 5 · Finnish (English prose) 4 · accessibility 5
