VERDICT: PASS
CONTENT-HASH: b5e31f7f61b8a08b

## Blocking
(none)

## Polish
- [Minor] sim canvas, current arrowheads — the new white-edged heads look slightly smaller than before at 360 px and in the series circuit's right-hand leg — optional: raise `s` from 7 to 8 sk.

## Checked
- Delta (sim.js, drawing only): opened docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-6-ennen-jalkeen.png (series and parallel, initial and heated, 360, 390 and 1280 px, before and after), fy6-6-sim-390 and fy6-6-sim-t100-1280.
- The beaker shading, coil, thermometer, power bar, wire shadow and bench vignette all keep the same layout, positions and LaTeX labels. Nothing is clipped or overlaps.
- The coil glow fades smoothly. At 360 px the coil's dark edge still reads as a coil.
- The power bar, the temperature readings and the purple current arrows stay legible. Buttons, sliders and readout are unchanged and fit without overflow.
- Text, figures and formulas are unchanged (the diff is sim.js only), so the earlier PASS on them stands.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
