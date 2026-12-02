VERDICT: PASS
CONTENT-HASH: a3fd24e9d4512fee
SCOPE: delta simulation,teacher-figure,tests-weakened from e6f339d3b8adcaba base b3ee786

## Blocking
(none)

## Polish
- [Minor] sim 390 px — the energy bars and the "natrium" label are small on a phone, but legible and consistent with the other figures. Optional: larger tick numbers in the bar chart.
- [Minor] sim — with the note line removed, the legend "photons as wavy lines, electrons as blue dots" is gone. The purple $hf$ and blue $e^-$ labels on the canvas still carry the meaning; no fix needed. Keep the lead text under the simulation.

## Checked
- Delta: the removal of the `p.createP(...).class('note')` line under the simulation; the three teacher-approved pictures are unchanged in content.
- Opened fy8-1-sim-390 and fy8-1-sim-1280: layout survived, no gap or clipping; readout, sliders and selects intact, LaTeX units upright with thin space, bar chart labelled with its axis, closed boxes Käyttöohje, Mallin oletukset, Laskennan selitys below the controls.
- Opened fy8-1-top-390: hero illustration restrained, reads at 390 px, phenomenon in the middle third.
- Opened fy8-1-fig-3-390: energy diagram clear, LaTeX labels, distinct colours.
- Other figures, stage and exercise captures not opened (outside the diff).

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
