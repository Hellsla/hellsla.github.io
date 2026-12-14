VERDICT: PASS
CONTENT-HASH: 41c3567558316fb3

## Blocking
(none)

## Polish
- [Minor] Simulation readout (sim-390, sim-1280), not changed in this diff — "v : t ei ole vielä määritelty" at t = 0 reads clumsily and takes two lines at 390 px. A shorter text such as "ei määritelty" would do.
- [Minor] Simulation at 390 px (sim-390) — the canvas and graph are small (tick labels about 8 px). They are legible, and the fullscreen button helps.
- [Minor] Air scene (extra-390-run) — the white speed streaks above the balls are faint against the light sky. They are decorative only, so this does not matter.

## Checked
- Delta: only sim.js changed, and it is drawing only (sky, sun, clouds, hills, glass tube with metal end caps, ground, ball shadows, glossy balls, trail-dot glow, speed streaks). I opened sim-1280, sim-390, extra-390-air3, extra-390-run, extra-360-run and extra-1280-vac2.
- The ball positions, the 0–80 m scale and the graph are unchanged and still agree. The ball depth at t = 3 s matches the graph.
- The ball colours stay orange for A and blue for B. The velocity arrows are blue and consistent, and the arrow length grows with v.
- The vacuum tube and end caps do not hide the balls or the scale at t = 0 or t = 2,5 s. The labels A, B, m and the axes are LaTeX and legible.
- The 360, 390 and 1280 px layouts survived: no clipping or overflow. The controls and readout sit below the picture as before.
- I did not re-open the figures, theory or exercises, because the diff does not touch them.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
