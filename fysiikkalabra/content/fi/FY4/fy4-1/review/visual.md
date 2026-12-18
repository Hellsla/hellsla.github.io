VERDICT: PASS
CONTENT-HASH: 50351e834e1caa41

## Blocking

## Polish
- [Minor] sim canvas, fullscreen button — the round button sits over the sky's top-right corner and covers a little of the hills at 390 px; unchanged by this diff, optional to move it.
- [Minor] sim canvas, speed lines behind the carts — the three short motion lines are faint and barely readable at 360 px; fine to leave, they carry no information.

## Checked
- Delta: sim.js drawing only (sky, clouds, hills, ground, lane depth, cart shadow, glow marks). Opened extra-fy4-1-ennen/jalkeen 390-run, jalkeen 1280-c4-t10, 360-c4-t5, 390-c3-t6, ennen 1280-c4-t10, and fy4-1-sim-1280.
- Positions, scales, axis labels (LaTeX, units), legend, colours (A orange, B/D/E blue) and velocity arrows are unchanged; ruler ticks and tick labels stay legible on the paler ground; data markers, lines and the open "now" marker remain distinct, and the glow is subtle and does not hide data.
- Sky, hills and ground fade into the page below with no seam or clipping; nothing overlaps the ruler or the graph at 360, 390 and 1280 px.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
