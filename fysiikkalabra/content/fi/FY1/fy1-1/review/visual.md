VERDICT: PASS
CONTENT-HASH: 9758ee06b9a1a5ef

## Blocking

## Polish
- [Minor] extra-fy1-1-L4-390/-360: at 10^4 m the leader lines from "Burj Khalifa" and "Mount Everest" run long and diagonal and cross the neighbouring labels' area. This is a label-placement detail from before this change; it does not affect meaning.
- [Minor] sim-t50-1280 (zoom frame near 10^5 m): the translucent light column and the glow around the neutron star look like a large pale blue rectangle beside the sphere. It is a decorative backdrop, not wrong, but it could be softened.
- [Minor] extra-fy1-1-Lm10-390: the gamma-ray symbol is a tiny purple "~" at the far left, and the specks around the dashed atom circles are faint. Both are acceptable.

## Checked
- Delta: only the drawing code of sim.js changed (a backdrop, a floor, specks and star tints).
- Opened extra-fy1-1-Lm10-390 and -1280, L4-390 and -360, L9-390, L21-390, run-390 and run-1280.
- Opened fy1-1-sim-1280 and fy1-1-sim-t50-1280.
- Labels and numbers in every state are unchanged and LaTeX-rendered (units upright with a thin space, decimal comma).
- Label contrast holds against both backdrops: pale text on the dark ones (atoms, Sun, Milky Way) and dark text on the daylight ones (Everest, whale).
- Nothing is clipped or overflowing at 360, 390 or 1280 px; the readout and controls below the canvas are intact.
- The depth effects (floor, light, drifting specks) sit behind the data; the map, scale bar and object markers stay readable.
- The figure inventory and the exercises were not opened, because the diff does not touch them.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
