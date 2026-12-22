VERDICT: PASS
CONTENT-HASH: 4974e8cf99de0204

## Blocking
- none

## Polish
- [Minor] sim canvas, picture panel — the label $L = 90.0\,\text{dB}$ sits over the pale outer wavefronts and glows at 360–390 px (same as before the change) — optional: give the label a pale backing or move it clear of the arcs.

## Checked
- Delta (sim.js, graphics only): fy5-15-sim-390, fy5-15-sim-t100-1280 and the before/after sheet docs/audits/2026-12-19-sim-grafiikka-fy5/fy5-15-ennen-jalkeen.png (all 5 states at 360, 390 and 1280 px).
- New look: the softer gradient background, the panel edge shadow, the floor boards, the shaded loudspeaker cabinets and cones, the tripod and meter bodies, the glow on the wavefronts, the graph-paper plot area and the curve with a pale rim. All read cleanly.
- Labels ($L$, $r$, axis titles, ticks) are KaTeX, upright units, and nothing is clipped or overlapping. The meter point and dashed guides are still distinct from the curve. Data and model roles are unchanged.
- The wavefronts stay orange, the loudspeakers stay dark, and no colour convention is broken. Contrast is fine.
- Layout around the sim (controls, readout, details) is intact at 390 and 1280 px.
- Text and figures were not changed by the diff and were not reopened.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
