VERDICT: PASS
CONTENT-HASH: e7bc91f0ac40b6d2

## Blocking
(none)

## Polish
- [Minor] sim canvas, current arrows (360/390/1280) — the new white-edged arrowheads are clearly smaller and thinner than before, so the violet current direction is weaker, most at 360 px on the bottom and right wires — NEW. Restore the earlier arrowhead size, or keep the new style and make the head about 20 % larger.
- [Minor] sim canvas at 1280 px, right edge of circuit canvas — the bench gradient ends in a grey vertical band/shadow strip against the graph panel — NEW (before: flat edge). Fade or clip the shadow so it does not read as a stray line.
- [Minor] graph halo under the red curve (360) — the pink halo along the zero-current baseline (U_D < 0) makes the line look thicker than the axis; the plotted point is still distinct — NEW; acceptable, optionally weaken the halo.
- [Minor] "Violetti nuoli: ..." caption / text at 390 — the 390 capture still shows older wording ("virran suunta", "kennon teho") than the 360/1280 captures: only a stale-capture difference, not a drawing change; no action.

## Checked
- docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-14-ennen-jalkeen.png (all states: red LED, blue LED over-current, reverse diode, solar cell, at 360/390/1280), fy6-14-koko-360.png, fy6-14-koko-1280.png.
- review/shots/fy6-14-sim-390.png (the current page, as is).
- Delta covers only the canvas drawing: labels, texts and positions are unchanged, with no new overlaps or clipping at 360/390/1280. Axis labels, ticks, the operating point (now with a halo) and the orange P rectangle stay legible. Contrast of dark wires and axes on the warm gradient is good. I did not open the other lesson captures.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
