VERDICT: PASS
CONTENT-HASH: fe1331a18e7deccd

## Blocking
- none

## Polish
- [Minor] sim canvas at 390 px — the speed streaks behind the skater, the small shoes and the glint on the helmet are very small (about 1 px). They are decoration and carry no meaning. Optional: leave as is.

## Checked
- Delta, sim.js drawing only (scene, soft panel shadows, skateboarder, bar gloss, chart edges). Opened fy2-1-sim-390, sim-t50-390, sim-1280, sim-t50-1280 and sim-t100-1280 (fi-easy).
- The sky, sun, clouds, hills and concrete half-pipe stay behind the labels. The labels $h_0 = 2{,}0\,\text{m}$ and $h = 0$ and the dashed levels read clearly; the rims, the skateboarder and the board are in the right places and the board follows the slope.
- The bar chart keeps its scale and its $E_\text{p}$, $E_\text{k}$, $E_\text{lämpö}$ legend. The gloss does not hide the colours, and the energy bands and the total line in the chart still read. The ring marker at the present moment is visible and does not hide the data.
- The readout, controls and speed selector are intact, with nothing clipped or overflowing at 390 px or 1280 px. The canvas keeps its decimal comma and the LaTeX units.
- The text and figures outside the simulation are unchanged by the diff and were not re-reviewed.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
