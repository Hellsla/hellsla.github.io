VERDICT: PASS
CONTENT-HASH: 2d9180d3e7f7f383

## Blocking

## Polish
- [Minor] sim canvas — the colour key still lives only in the closed How to use box (carried over).
- [Minor] sim canvas, 390 px — the gradient trails behind alpha and beta particles are only a few pixels wide and fade; they add little at phone size. Optional.

## Checked
- Diff read in full: only the sim's drawing code changed (gradients, soft shadows, shaded particles, trails, glow). Labels, colours' roles and physics are untouched.
- Opened fy8-12-sim-t25-1280 and fy8-12-sim-t100-390: the bench, source holder, GM tube, counter and gamma photons render cleanly. The white halo keeps the photons legible on the tube and holder. Labels and N, t readouts are unclipped, and the layout and controls survived.
- Opened docs/audits/2026-12-19-sim-grafiikka-fy8/fy8-12-ennen-jalkeen.png (Finnish page, 360, 390 and 1280 px, before and after): the alpha (purple), beta (blue) and gamma (orange) particles with their trails, the plates, the paper and the avalanche glow are clearer than before. Colours stay distinct, the particles are not mistaken for labels, and nothing overlaps.
- Not opened: the other contact sheets and the exercise captures. The diff does not touch them.
- Captures match hash 2d9180d3e7f7f383.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
