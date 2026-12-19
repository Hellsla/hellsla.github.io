VERDICT: FAIL
CONTENT-HASH: 68a65b634bef8e58

## Blocking
- inquiry.json:216 (koe-1 `question.mistakes`) — A (assessment): the mistake value 30.8 belongs to the *Etsi virhe* task (h = 420 km). Koe-1 asks about h = 400 km, and putting h in place of r there gives √(γM/400 km) = 31,56 km/s ≈ 31.6. A student who makes the error this feedback is written for enters 31.6, gets no targeted feedback, and 30.8 can never be matched. — Change the value to 31.6. Its feedback text is right as it stands.

## Polish
- lessons/FY5/fy5-6/lesson-answers.py — the koe-1 mistake value (√(γM/h) at h = 400 km) is not computed there, so the 420/400 km mix-up went through. Add a line for it, e.g. `a["sim-wrong-h-400"]`.
- lesson.md "Kaava": "Näin on määritetty esimerkiksi Maan, Auringon ja Marsin massat": strictly, the orbits give γM, and M follows only once γ is known. It is fine at this level (C). An optional half-sentence could say so.
- lesson.md "Milloin ympyrämalli pätee": the Moon's 0,5 % excess is correct, since the two-body speed √(γ(M+m)/r) = 1,024 km/s matches the measured 1,023 km/s. No change needed. It is only noted because the exercises might quote the 1,018 value.

## Checked
- I recomputed every number in one script with my own formulas and conic-section apsides rather than the lesson's Verlet run. ISS g 8,64 m/s² (88 %), 605/687 N; example v 7659,7 m/s and T 5570,6 s (92,8 min); √(gR) 7,91 km/s; geostationary height 35 787 km; Hubble 544 km; Mars 6,428·10²³ kg (mistake 6,89·10²³); GPS 3,874 km/s (mistakes 2,94 and 232); exit ticket 7,54 km/s. All agree with the lesson.
- Sim claims match the analytic ellipse: 7,60 km/s → hmin 155 km and T 89,9 min; 7,67 → 396 km; 7,68 → 432 km; 8,00 → 1700 km; 10,0 → 31 900 km; circular speed 7,671 km/s and T 92,4 min; forces 8,69 N, 8,69 kN and 3,65 MN.
- sim.js: velocity Verlet with a = −γM r̄/r³. Mass enters only F, never the motion. T is measured over a 360° sweep (equals the period for an ellipse). The crash, leave-view and lap logic is sound. simState gives hmin, hmax, T and F as koe-1 and koe-2 measure them. Locked h/m and h/v isolate the varied parameter. The model box states the limits (no drag, no Moon or Sun, Earth fixed, test body at the Moon's distance).
- The vr figure claims to be to scale. Its pixel positions give ISS (6818 km, 7,65), GPS (26 590 km, 3,88) and GEO (42 140 km, 3,07): correct.
- Cannon figure: the faster orbit is an ellipse with its perigee at the launch point. Paino figure: F is about 12 % shorter and N = 0, which agrees with 88 %.
- Data: Earth's spread 3,3 %, Moon's 11 %, Halley's ratio about 60. These match the NASA values.
- Predictions 1–3, kertaus, virhe, tarkistus-1: exactly one correct option each, and every distractor's feedback is correct.
- Weightlessness is defined as having no support (tuettomuus) while falling freely with the surroundings, with gravity acting. This is consistent with the glossary, the theory, ennuste-3, the exit ticket and the summary. Centrifugal force is refuted correctly.
- Scope: no ω, Kepler's laws or potential energy. γ is used, and v = 2πr/T.
