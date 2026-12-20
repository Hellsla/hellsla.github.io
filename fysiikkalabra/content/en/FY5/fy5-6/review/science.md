VERDICT: PASS
CONTENT-HASH: bfd2b75276935490

## Blocking

## Polish
- inquiry.json:153 — "*Launch* sends the satellite from the highest point of its orbit": true only below the circular speed; above it (e.g. 8.00 km/s in koe-1) the launch point is the lowest point of the orbit (hmax 1700 km) — write "from the top of the picture" (or "from the launch point").
- inquiry.json:390 — "almost four times the correct speed": 30.8/7.66 = 4.02, slightly more than four; lesson.md (Common misconception) says "four times" — write "about four times".
- inquiry.json:490 — "at the highest point of its orbit" for a circular orbit means the top of the drawing; "at the top of its orbit in the drawing" avoids reading it as an altitude extremum.

## Checked
- Own script (RK4 integration and analytic apsides, not the lesson's code): 7.00 km/s crashes; 7.60 → hmin 154.9 km, T 89.9 min; 7.67 → 396.4/400 km, T 92.4 min; 7.68 → hmax 431.8 km; 8.00 → hmax 1700 km; all feedback, the koe-1 solution and the conclusion model answer agree.
- Worked example: r = 6.791·10⁶ m, v = 7659.7 m/s, T = 5570.6 s = 92.8 min; √(gR) = 7.91 km/s; error h-for-r 30.8 km/s (31.6 at 400 km) correct.
- Weightlessness: g(420 km) = 8.64 m/s² (88 %), 605 N vs 687 N; definition matches glossary (support force zero, weight acts); centrifugal-force rebuttal mechanism right.
- Data/interpret: v_GPS 3.874 km/s (model 3.873), mistakes 2.94 and 232 reproduce their errors; ISS 7.65, geo 3.07 km/s; geostationary h 35 786 km ("about 35 800").
- Transfer (Hubble) r = 6915 km, h = 544 km, v 7.59 km/s; check 2 M_Mars = 6.43·10²³ kg, the 7.39 h mistake 6.89·10²³; unit derivation correct; unknowns solved symbolically first.
- vr graph to scale: curve start (6371 km, 7.91), end (44 900 km, 2.98) and ISS/GPS/geo points match pixel positions within 1 px.
- Circular-model conditions stated (central mass ≫, only central gravity, exact circular speed); Earth 3.3 %, Moon 11 %, Halley ratio 60; Moon 1.023 vs 1.018 km/s with the common-centre-of-mass cause correct (√(1+1/81) gives 1.024).
- Predictions: one correct option each, distractor feedback physically right; experiments isolate v (h, m locked) and m (h, v locked); simState gives hmin, hmax, T, F at those values.
- sim.js: velocity Verlet with a = −γM r̄/r³, constants as stated, revolution by swept angle, crash/escape handled; limits (no drag, no other bodies, Earth fixed, Moon-distance test body) said in the model box; escape from 2000 km above 9.76 km/s ends as 'pois', not a false orbit.
- FBDs (paino figure, tarkistus-3 model answer): weight only in orbit, N = 0, acceleration separate in orange; no centrifugal or tangential force; scope inside FY5 (no ω, no Kepler, no potential energy).
