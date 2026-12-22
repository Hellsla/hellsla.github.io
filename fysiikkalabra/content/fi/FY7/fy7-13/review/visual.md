VERDICT: PASS
CONTENT-HASH: dbc56a9d19de4a12

## Blocking

## Polish
- [Minor] sim.js, faint out-of-screen rays — on a phone the lower rays now run to the canvas edge and cross the L dimension line and brush the "m" of the L label, and an upper ray crosses the word for the screen label (as before); they are faint (alpha 70) and every label stays readable — optionally stop the rays' glow near labels; no action needed.

## Checked
- Opened sim-390 (zoomed), sim-1280, extra-jalkeen-N100-vihrea-390, N1000-L2-390, N600-sininen-L05-390 and jalkeen-koko-fi-1280 (this language's own sim-390 and sim-1280 as well). Delta covers only the drawing code: dark gradient room, shaded screen, laser tube, grating, beam glow. Labels (laser, grating, screen, x (cm), theta_1, L, scale numbers) stay legible and unclipped; spots, scale and rays remain distinct; no physics or text changed. Rays beyond the screen no longer stop short on the lower side.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
