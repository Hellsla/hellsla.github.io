VERDICT: PASS
CONTENT-HASH: b59aae31de987181
## Blocking
- none
## Polish
- inquiry.json ennuste-1 option figure `fy5-2/opt-moved` — draws N1 : N2 at about 1 : 2,5 (not the 1 : 3 of the 49 N / 147 N in the feedback). The figure doesn't claim to be to scale and is right qualitatively (the nearer support's arrow is longer, the sum equals G) — draw it 1 : 3 next time the figure is redrawn.
## Checked
- sim.js diff of 0fe04ab9bf: only gradients, shadows, highlights, wood grain and box tape changed; model(), simState keys, slider ranges, the force scale S = room/(G + F_k), the arrows, the tip rule and the readout are unchanged; the shading draws inside the same tipped frame, so it can't misplace the plank or the plumb line.
- Sim model = lesson model: moments about support 1, N1 = G + F_k − N2, x_pp formula, tipping when N < 0; the model box states its limits (rigid plank, point supports that only push, model values).
- Screenshots 1280/390: readouts 261,6/130,8 N (20 kg at 1,0 m) and 235,4/353,2 N (koe-2 start) agree with my moments about support 2; arrows to one scale, sum of moments zero.
- One script, own formulas (moments about the other support / about B): koe-1 98,1/98,1, 78,5/117,7, 49,1/147,2 N; koe-2 N1 = 47,1 N at 3,2 m, 0 at 3,5 m with x_pp = 3,0 m, negative beyond; matches lesson-answers.py and every feedback.
- Worked example: 588,6 / 392,4 / 196,2 N, symbolic first, check with moments about the centre of mass is a real check; 3 s.f. justified.
- siirto 1079 N → 1080 N (bolt, about the support and checked via N = 1962 N); mistakes 1962, 981, 882,9 rightly diagnosed.
- tarkistus-2 294,3 N; mistakes 188 (arms swapped) and 235 (mg) right; kertaus 40 Nm, distractor 62,5 → "noin 63".
- virhe: N1 = 78,5 N, N2 = 117,7 N; the 98,1 N moment argument is right; exactly one correct option in each choice item; distractor feedback is right.
- Tipping figure: tan 30° = 0,577; b/h 1,0 stays, 0,375 tips; the "kaatuu" wording and pysähdy items agree; the 3/4–1/4 share is right.
- Experiments: koe-1 locks x1, xk, mk = 0, so x2 alone varies; koe-2 locks x1, x2, mk = 40, so xk alone varies; simState gives N1, N2, xpp and kaatuu at those values.
