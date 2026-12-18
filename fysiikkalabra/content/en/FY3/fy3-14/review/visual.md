VERDICT: PASS
CONTENT-HASH: f8ba304aa91721e9

## Blocking

## Polish
- [Minor] sim canvas, cold-ice states (extra-6/7) — the readout "ice − 17,7 °C" shows a wide gap after the minus sign; this is existing canvas text, not part of the graphics diff. Tighten the minus (`{-}`) when the sim is next edited.
- [Minor] sim canvas at 1280 px — the legend (releases, warming, melting) sits next to the vessel bottom, close to the chart box edge. It is legible and not overlapping; optional spacing.

## Checked
- Delta: sim.js drawing code only (foam-wall vessel, gradients, bench shadow, ice cubes, arrows, bars).
- Opened sim-390 and sim-1280 (start state, ice at 0 °C).
- Opened extra-2 (melting, 390), extra-3 (end, all melted, 390), extra-6 (cold ice, water freezing, 1280), extra-7 (all frozen, 1280) and extra-8 (hot water, 1280).
- Vessel, ice cubes, heat arrows (orange = heat released), bars and legend are consistent with each other, and the colours separate. Labels, units and bar values are unchanged and legible; nothing is clipped or overlapping. The water level is constant, as before.
- Page layout around the sim is intact at 390 and 1280 px (readouts, sliders, closed boxes).
- Not opened: the other extra captures (1, 4, 5) and the 390 px versions of 6–8. Layout and states are the same family as those opened.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
