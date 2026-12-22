VERDICT: PASS
CONTENT-HASH: def3cd965b352b50

## Blocking
(none)

## Polish
- [Minor] sim canvas, ice cubes at 390 px — the floating cubes are now small and sit only slightly above the surface (FLOAT 0.08); their outline is faint against the water. A slightly stronger outline would help. Readable as is.
- [Minor] sim canvas, tempColor — the new cream stop at 37,5 °C is not visible in the captures (all at 20 °C or 0 °C); not judged in a warm state, so it is a suggestion only.

## Checked
- Delta: only sim.js drawing code changed (arrows, cube height, colour ramp). Opened sim-390, sim-t25-390, sim-t50-1280 and sim-t100-1280.
- The orange heat arrows now stay inside the water and end under the cubes; they no longer poke above the surface or over the cubes. Cubes float with the surface just above them and melt away by t100.
- Labels, readout, legend and bars are unchanged and LaTeX-set (units upright, thin space, decimal comma). Nothing clipped or overlapping at 390 or 1280 px. The page layout around the sim is intact.
- Not opened: the rest of the lesson, which the diff does not touch. Warm-water colour states (the ramp change) have no capture.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
