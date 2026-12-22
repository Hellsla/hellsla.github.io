VERDICT: PASS
CONTENT-HASH: dc411e668a2be70e

## Blocking
- none

## Polish
- [Minor] sim 1280 — the "Yhden kaiuttimen ääniteho" label wraps over two lines and the three controls sit at uneven heights (unchanged by this diff) — align the controls in one row if the template allows.
- [Minor] sim, panel shadow — the new soft shadow under the picture is faint at 390 px; it neither helps nor hurts — leave it.

## Checked
- docs/audits/2026-12-19-sim-grafiikka-fy5/fy5-15-ennen-jalkeen.png: all four states (initial, 4 speakers, 10 speakers, 2 speakers) at 360, 390 and 1280 px, before and after.
- fy5-15-sim-390 and fy5-15-sim-1280: the initial state with the controls and readout.
- Delta (sim.js, graphics only): gradient backdrop, floor boards, speaker and meter shading, glow round the wavefronts, graph-paper plot area, curve with a pale rim. No label, number, scale or colour role changed.
- Nothing is clipped or overlapping. The $L$ label, the $r$ dimension line and the axes are legible. The curve and the marker dot stay clearly distinct from the grid. The wavefront glow does not hide the $L$ label.
- The graph still has quantities and units on the axes ($L\,(\text{dB})$, $r\,(\text{m})$). The readout is unchanged and uses LaTeX units with a thin space.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
