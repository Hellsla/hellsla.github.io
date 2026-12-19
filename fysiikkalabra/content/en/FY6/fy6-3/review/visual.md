VERDICT: PASS
CONTENT-HASH: 89cef1ea23e7b8ad

## Blocking
- none

## Polish
- [Minor] sim lamp at 3,0 V — the new glow fades smoothly and is weaker than the old orange halo, but the filament cross and the warm glass stay clear; if the teacher wants a stronger "bright lamp" cue, raise the glow's alpha a little. Not required.
- [Minor] sim 1280 layout — the voltage, wire length and wire area sliders sit at uneven heights and widths. This was already so and the diff does not touch it.

## Checked
- Delta: sim.js (backdrop, wire shadow, lit-ball charges, ceramic resistor, lamp glass and glow, wire gradient, meter dials, mark halo). The figures.json lines only record the approved opt-less and opt-more drawings.
- Opened fy6-3-sim-390, fy6-3-sim-1280, fy6-3-lab-1280, fy6-3-fig-1-390.
- Opened docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-3-ennen-jalkeen.png (Finnish page, same canvas drawing): the resistor, the lamp at 3,0 V and the wire, each at 360, 390 and 1280 px, before and after.
- Resistor: clean, nothing clipped, labels and axes unchanged, the present-reading ball stands out from the grey line.
- Lamp: glow soft and inside the card, filament cross legible, marked points distinct from the curve.
- Wire: the copper-toned wire with its clamps stays visible and keeps its thickness cue; nothing hides the graph.
- Not opened: the rest of the page, which the diff does not touch. The option graphs fig-2..5 were passed earlier and are unchanged.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
