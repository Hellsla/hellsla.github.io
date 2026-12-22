VERDICT: PASS
CONTENT-HASH: 46da9858d8204a2b
## Blocking
- none
## Polish
- inquiry.json ennuste-1, option figure `fy5-2/opt-moved` — the arrows are drawn at about 1 : 2.5 (N1 : N2), while the feedback gives 49 N : 147 N = 1 : 3. The option is qualitatively right (the near support is longer, the sum equals G) and the figure does not claim to be to scale — redraw at 1 : 3 when regenerated.
## Checked
- sim.js diff ccb889b..0fe04ab: only gradients, shadows, highlights, wood grain and box tape changed. model(), simState keys, the force scale S = room/(G + F_b), arrow geometry, sliders, the adapter and the tip logic are unchanged.
- The new shadows and highlights carry no physical meaning that could mislead. (1280 px and koe-2 390 px captures).
- Sim readouts recomputed: default N1 = 261.6 N, N2 = 130.8 N, moments +392/−294/−98 Nm; koe-2 initial N1 = 235.4 N, N2 = 353.2 N.
- Recomputed in one script with moments about support 2 (lesson-answers uses support 1): worked example 392.4/196.2 N; koe-1 98.1/98.1, 78.48/117.72, 49.05/147.15 N; koe-2 N1 = 78.5, 47.1, 15.7, 0, −15.7 N, x_cm limit 3.5 m; siirto 1079.1 N (N = 1962 N); seesaw 294.3 N; virhe 78.48/117.72 N; kertaus 40 Nm. Every value matches.
- Mistake values (1962, 981, 883; 188, 235) are what the named errors produce. 883 is also G + F_d, as its feedback says.
- Equilibrium conditions, the moment condition about any point, the component rule F sin α · r, N1 r1 = N2 r2 and the x_cm formula each state their conditions (uniform plank, vertical forces, horizontal body).
- Toppling: the line through the centre of mass against the support area; the 30° slope figure matches tan 30° = 0.577 against b/h = 1.0 and 0.375. Sliding is excluded by friction, as the text says.
- Exactly one correct option in kertaus, ennuste-1, ennuste-2, virhe and tarkistus-1; every distractor's feedback gives the right physics.
- The experiments isolate their varied parameter (koe-1: x2, no box; koe-2: x_b, supports and mass locked); the simState keys N1, N2, xpp and kaatuu exist. Negative N1 past the limit is explained in the sim box.
- Diving-board FBD model answer: bolt pulls down, N largest and equal to the three downward forces, diver's force (not weight) on the board.
