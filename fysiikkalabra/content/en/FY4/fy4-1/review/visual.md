VERDICT: PASS
CONTENT-HASH: 0e0ed5e1c4d5d225

## Blocking
(none)

## Polish
- [Minor] sim canvas, 1280 px, car E at x = 0 m — the blue arrow and car body sit over the first blue position ticks (same before and after the change) — optionally lift the ticks a few px above the car roof.
- [Minor] sim canvas at 360/390 px — the speed lines behind the cars are very faint — optional: slightly stronger stroke.

## Checked
- Delta (sim.js drawing code only). Opened extra-fy4-1-ennen-/jalkeen-390-run, jalkeen-360-c4-t5, jalkeen-390-c3-t6, jalkeen-1280-c4-t10, ennen-1280-c4-t10.
- After the change: sky, hills and clouds, lane edges, glossy cars with speed lines, halo on the live graph point, rounded graph panel. Axis labels, ticks, legend (A/D/E), the open end marker and the dashed time line are all legible and unclipped at 360, 390 and 1280 px.
- Velocity arrows are still on top of the cars and show direction. Data points are still distinct markers on lines. Colours are unchanged (A orange, second car blue), and no text or label was lost.
- The simulation's LaTeX labels are unchanged, and the 1280 px canvas fills its panel without a large empty area.
- Decimal point in the readout and slider label: opened fy4-1-sim-390, fy4-1-sim-1280 and fy4-1-sim-t50-390. "$t = 0.0\,$s", "$x = 8.3\,$m", "$s = 16.6\,$m" and the slider's "Moment $t = 4.2\,$s" all use a point, are set in KaTeX with an upright unit and thin space, and match the English text. The canvas axes carry integers only. No clipping at 390 or 1280 px.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
