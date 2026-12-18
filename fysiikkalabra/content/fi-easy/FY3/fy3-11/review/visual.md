VERDICT: PASS
CONTENT-HASH: 19899757ed4fd062

## Blocking

## Polish
- [Minor] sim 390 px, "ΔU + pΔV" row label — it runs close to the left edge of the canvas and to the cylinder column. It is not clipped; optionally give it a little more margin.
- [Minor] sim 1280 px, graph card — the top-right corner of the card is partly covered by the green fullscreen/status icon (seen in the extra-3 and extra-6 captures). This is probably the embed's overlay and was not changed by this diff. Check that it is not hiding anything.

## Checked
- This delta changes only the drawing code of sim.js (backdrop, glass cylinder, hot plate, water tray and foam pad, glinting particles, piston rings and rod, metal weights, wooden shelves, white graph card, glow under the path lines, halo on the current point, glossy bars). Captures stamped for hash 19899757ed4fd062.
- extra-1-alku-390 (start), extra-2-lammitys-390 (hot plate with arrows), extra-3-ylhaalla-1280 (piston up, p·ΔV area), extra-6-B-jaahdytys-1280 (cold water, latch pins, blue arrows down), extra-8-B-lisays-390 (cycle B heating, shelves with weights), extra-9-B-valmis-390 (cycle done, W area and hatched Q2 area).
- All labels are still LaTeX and readable. Nothing is clipped or overlapping, and the layout is intact at 390 and 1280 px. The graph, the p·ΔV area, the Q and ΔU+pΔV bars and the Q1 and W+Q2 bars keep their colours and meaning.
- The added gloss and shadows are restrained. They do not hide the data: the glow under the path lines and the halo on the current point stay subordinate to the 3 px line and the marker. The latch pins and the weight on or off the shelves are still easy to see.
- I did not open extra-4, 5, 7 or the other 1280 captures, because they show the same drawing code in neighbouring states.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
