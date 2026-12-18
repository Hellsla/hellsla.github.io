VERDICT: PASS
CONTENT-HASH: 21b8f80214c3e906

## Blocking

## Polish
- [Minor] sim state B-jaahdytys (extra-6, 1280 px) — The status line says "heating" while the gas is cooling in cold water (blue arrows, blue p-V segment). It is existing text and a graphics-only change cannot cause it, so it is not a regression. Use a neutral or state-specific word ("cooling") later.
- [Minor] sim state A-paluu (extra-4, 390 px) — The red and blue segments meet at the marker with overlapping halos, so the transition is slightly busy. It stays legible and needs no fix.
- [Minor] fig-5 (V,p graph) — The description could say "schematic, not to scale" (carried over from the previous report).

## Checked
- Delta: only sim.js drawing changed (backdrop, cylinder, graph), with no text, label or position changes. I judged it from the captures under content/en/FY3/fy3-11/review/shots/.
- Opened at readable size:
  - extra-1-alku-390
  - extra-2-lammitys-1280
  - extra-3-ylhaalla-390
  - extra-4-A-paluu-390
  - extra-5-A-valmis-1280
  - extra-6-B-jaahdytys-1280
  - extra-8-B-lisays-390
  - extra-9-B-valmis-1280
- Every state is cleanly drawn: the piston, rod and weights are intact and nothing is clipped or overlapping. The p-V graph keeps quantities and units on its axes (p (kPa), V (l)), its ticks and the shaded work area. Heat flow reads correctly: red arrows and hot plate for Q in, blue arrows and cold water for Q out.
- Project colours are intact: red Q, purple ΔU, amber work, blue Q₂. Hatched and solid areas are distinguishable. The readout bars and their LaTeX labels are unchanged.
- I did not open the earlier text and figure captures; the diff touches none of them.

## Scores
illustrations 5 · typography 4 · Finnish 5 · accessibility 4
