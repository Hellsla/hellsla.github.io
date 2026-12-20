VERDICT: PASS
CONTENT-HASH: a258882e3044b1ab

## Blocking
(none)

## Polish
- [Minor] sim canvas, fy3-3-extra-450K-15dm3-1280 — a few particles touch or overlap the dark frame and piston, and their velocity tails are cut at the wall. The effect is slight and only seen in motion. Fix: inset the particle clip by a few pixels.
- [Minor] sim canvas, fy3-3-extra-100K-05dm3-1280/-390 — the "V = 0,5 dm³" label sits tight under the lower rail and is nearly touching it. It stays legible. Fix: lower the label by about 4 px.
- [Minor] sim canvas, fy3-3-sim-390 — the thermometer's "300 K" caption is small at 390 px but readable. It is the same size as in the previous version, so no change is needed.

## Checked
- Delta: only the drawing code of `scene()` changed, with no controls, text or label positions moved. I judged the picture in its states and the layout around it.
- Opened sim-390 and sim-t50-1280 (initial and running states, with controls, readout and the closed boxes under them). The layout survived: no clipping, and the V label, thermometer and K labels are in place.
- Opened extra-600K-2dm3 at 390 and 360. The piston is far right, the thermometer is full, particles are hot and spread across the container, and the 600 K/100 K ticks and labels read.
- Opened extra-100K-05dm3 at 390 and 1280. The gas is compressed in the left quarter, the bulb has no column, and the particles are slow with short tails.
- Opened extra-450K-15dm3-1280. The piston is at 1,5 of 2,0, and the mercury level matches 450 K on the 100–600 K scale.
- The piston position scales correctly with V in every state. Gas tint and mercury level follow T. The colours are consistent with the palette and the picture is clear. All labels are still KaTeX with decimal commas, which the simulation canvas may keep.
- I did not open the t25, t100 or 360 px captures of the other states, or the rest of the page (text, theory, exercises). They are untouched by the diff.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
