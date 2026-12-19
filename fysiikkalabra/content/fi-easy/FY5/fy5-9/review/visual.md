VERDICT: PASS
CONTENT-HASH: 23608905e7361515

## Blocking
- none

## Polish
- [Minor] sim-1280 / sim-t100-1280 — the fullscreen button overlaps the readout "n = …" at the top right of the graph panel (also before the change, so not new) — move the readout left of the button or the button outside the readout row.
- [Minor] sim-t100-1280 — the velocity arrow \(\overline{v}\) is very short next to \(\overline{a}\) and \(\overline{F}\) (correct near maximum extension, but its label is small) — optional.

## Checked
- Delta (only sim.js changed, the simulation's drawing): sim-1280 (t0), sim-t100-1280, sim-t50-390 and the before/after sheet docs/audits/2026-12-19-sim-grafiikka-fy5/fy5-9-ennen-jalkeen.png (spring and pendulum, 360/390/1280 px).
- Colours kept: force red, velocity blue, acceleration orange; labels in LaTeX with the overline; axes with quantities and units (x (cm), t (s)); the period marker T is clear; the energy bar labelled E_k, E_p and E.
- Layout survived: no clipping or overflow of the sim card at 390 or 1280 px; the graph's grid, the spring coils and the block are clearer than before; the pendulum's scale and arc are intact.
- The text around the simulation is unchanged, so the figures, the example and the exercises were not reopened.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
