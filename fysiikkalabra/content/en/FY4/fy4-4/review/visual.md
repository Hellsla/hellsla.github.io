VERDICT: PASS
CONTENT-HASH: 7d2bcf62b87109f2

## Blocking
- none

## Polish
- [Minor] fy4-4-sim-t100-390 — at the end of the run the orange dashed model line and the blue points cross the "t (s)" axis label, which becomes hard to read — move the label above the axis end or give it a paper-coloured halo.
- [Minor] fy4-4-sim-390 — the readout shows "a_x = ... m/s^2" before the run (unchanged from the earlier report); a dash would be tidier.

## Checked
- Delta: only the simulation drawing changed. Opened fy4-4-sim-390, fy4-4-sim-t100-390, fy4-4-sim-t50-1280 and docs/audits/2026-12-18-sim-grafiikka-fy4a/fy4-4-en-390.png (fi beside en).
- Scenery, track, winches, cart, string, ruler, free-body diagram and graph render cleanly at both widths. Nothing is clipped or moved. Force red, velocity blue and acceleration orange are kept. Labels are still LaTeX and legible. Graph points are distinct markers and the model line is dashed.
- The English track labels now read "1.0 m" and "2.0" with a decimal point (approval B 489). The English graph ticks (0.2 … 1.0) and the readout also use a decimal point, so they match. The Finnish page keeps the comma.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
