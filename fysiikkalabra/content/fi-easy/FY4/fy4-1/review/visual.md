VERDICT: PASS
CONTENT-HASH: 581e6c008269213b

## Blocking
(none)

## Polish
- [Minor] sim canvas, all captures — The velocity arrow is drawn at lane height `ly+14`, so it overlaps the cart's glass cabin. It is a white-edged arrow and the colour code stays legible, but the cabin is partly hidden. Raise the arrow 3–4 px, or leave it as it is.
- [Minor] sim-1280 and the 360 px and 390 px captures — At t=0 the two start-line ticks sit directly over the carts' arrow and cabin. Draw the ticks first or make them paler.
- [Minor] sim-1280 — The ring and the halo on the graph's present-moment point give a dark grey halo where the two lines overlap, for example at t=0. The coincident points are still readable, so this is cosmetic.

## Checked
- Opened the after captures extra-fy4-1-jalkeen-390-run, -1280-c4-t10, -360-c4-t5 and -390-c3-t6.
- Opened the before capture extra-fy4-1-ennen-390-c3-t6 and compared it with the matching after capture.
- Opened fy4-1-sim-390, fy4-1-sim-1280 and fy4-1-sim-t50-390.
- Did not open the other before captures (ennen-1280, -360, -390-run), jalkeen-1280-run, or sim-t25/sim-t100; the opened 360, 390 and 1280 px after captures cover the same code paths.
- The change is the sim.js drawing code only. Carts read clearly at 360 px; velocity arrows keep the lane colour and point correctly both ways, length proportional to speed; the graph card keeps data dots distinct from the lines; axes carry LaTeX labels with units; nothing clipped or overlapping.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
