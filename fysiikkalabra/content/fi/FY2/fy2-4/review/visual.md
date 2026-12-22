VERDICT: PASS
CONTENT-HASH: 79d96816f2860c14

## Blocking
- none

## Polish
- [Minor] sim canvas, kettle state — the label "$P_\text{h} = 200\,\text{W}$ (lämpö)" looks slightly wider spaced than "1,8 kW" on the same canvas; check that fP gives the same thin space everywhere (not caused by this diff).
- [Minor] the motor and LED states are not in the standard captures (only the lamp is); I looked at them only through my own renders of the preview, so the capture set could include a second device.

## Checked
- review/shots/fy2-4-sim-390.png and fy2-4-lab-1280.png (lamp): new light card, soft shadows, chevrons inside the arrows, glowing bulb; labels (LaTeX, in colour), readout, controls and closed boxes intact, no clipping or overflow at 390 or 1280 px.
- My own 1280 px renders of the canvas from preview/fy2-4.html for the kettle, car engine and solar panel (the motor and LED states were not opened): arrow widths still proportional to power (kettle: wide green, thin orange), colours still carry the meaning (grey in, green useful, orange loss), chevrons point along the flow, device icons clear and not cluttered, labels do not collide with the shading.
- Diff read: the visual redesign, the language-aware decimal sign (Finnish output unchanged) and the comments; no text or figure outside the canvas changed.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
