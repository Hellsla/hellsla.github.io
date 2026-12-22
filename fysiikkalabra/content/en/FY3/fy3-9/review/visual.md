VERDICT: PASS
CONTENT-HASH: 562e870b5944a354

## Blocking

## Polish
- [Minor] sim canvas, graph card — the white card runs from x 298 to 596 of 600, so the right margin is 4 canvas px (about 2.4 px at 366 px wide) while the left gap to the cylinder is wide. Nothing is clipped, and the card's soft shadow stays inside the canvas. A margin of 8 to 10 px, matching the 10 px at the top, would look more even.
- [Minor] sim canvas at 390 px — the axis ticks and tick numbers on the card are very small (about 7 px). This comes from scaling the 600 px canvas and was already so; the readout beside it carries the values.

## Checked
- Contact sheet 1 (all sim captures, figures 1 to 5, the example).
- fy3-9-sim-390 (366 px wide; this width is the 390 px viewport, and the canvas scales in proportion, so I read the 360 px case from it): graph card edge, shadow, the axis name "V (ml)" and the tick "80" all sit inside the card. Nothing is clipped.
- fy3-9-sim-t100-1280: wall gradient and window light are quiet. Metal parts are outlined, the pale cylinder interior is readable and the particles stay distinct. The glow under the theory curve does not hide the curve, and the lit red measurement point and halo are clear.
- English decimal point on the canvas: "100.0 kPa" and "V = 50.0 ml". The readout also uses a point, so the two agree.
- Delta scope: only the drawing and the decimal sign changed (sim.js). I did not open the unchanged text captures.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
