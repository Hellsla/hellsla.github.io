VERDICT: PASS
CONTENT-HASH: 8007179b46a14279

## Blocking

## Polish
- exercises.json:60 (fy3-3-L1-05) — same step as L1-03 (300 K to 600 K, factor 2), so the feedback of L1-03 gives its answer — other temperatures, for example 27 °C to 177 °C (factor 1.5). Repeated from the previous report; not part of this delta.

## Checked
- Delta review: L2-06, L2-08 and L3-04 in solutions.md, L2-08 tolerance in exercises.json and answers.py.
- L2-08 recomputed: 25 kPa / 0.275 kPa/°C = 90.9 °C; a least-squares line gives 90.2 °C and interpolation between the last two points 90.4 °C, both accepted.
- L2-08 tolerance 0.05: band 86.4–95.4 °C, stated as 87 to 95 °C. A last-point reading of 101.5–103.5 kPa gives 94.3–87.7 °C, inside the band; the wrong model p ∝ θ gives 97.6 °C, outside it.
- L2-08: "pressure at 0 °C" is right, because the vertical axis of the figure is not at 0 °C.
- L2-06: 10.1/5.8 = 1.74; 10.1/60.0 = 0.168 and 5.8/34.4 = 0.169; cooling water does not go below room temperature: right.
- L3-04: 37.0 − 36.4 = 0.6 K and 37.6 − 0.6 = 37.0 °C; the new symbol is the expected forehead reading, which the text says.
- Hash the same at the start and the end.
