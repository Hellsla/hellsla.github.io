VERDICT: PASS
CONTENT-HASH: 4c081d3d12c30a93

## Blocking

## Polish
- lessons/FY5/fy5-6/lesson-answers.py — the koe-1 mistake value 31.6 (√(γM/h), h = 400 km) is right but still not computed there. Add a line for it so a later edit is caught.
- lesson.md "Kaava" — "Näin on määritetty … massat": an orbit gives γM, and M follows only once γ is known. This is fine at this level (C); an optional half-sentence could say so.

## Checked
- I recomputed all numbers in one script, using conic apsides rather than Verlet. g at the ISS is 8,64 m/s² (88 %), and the weights are 605 and 687 N. Example: 7659,7 m/s and 5570,6 s (92,8 min); √(gR) = 7,91 km/s. Also: vT 43 200 km; GEO 35 786 km; Hubble 544 km; Mars 6,428·10²³ kg (mistake value 6,89·10²³); GPS 3,874 km/s (mistake values 2,94 and 232); exit ticket 7,54 km/s; spreads 3,3 % and 11 %. All match the lesson.
- Koe-1: the answer 7.67 is right (circular speed 7,671 km/s). The round-1 Blocking item is fixed: the mistake value is now 31.6. Sim claims against the analytic ellipse: 7,00 km/s crashes; 7,60 km/s gives 155 km and 89,9 min; 7,67 gives 396 km; 7,68 gives 432 km; 8,00 gives 1700 km.
- Koe-2: the forces 8,69 N, 8,69 kN and 3,65 MN are right, and the path is the same for every mass. Holding h and v fixed isolates m. simState gives hmin, hmax, T and F.
- sim.js diff since the last PASS: graphics only. The integrator, the lap, crash and leave-view logic, and simState are unchanged. The 1280 px capture shows F/m = 8,69 m/s² at 6771 km, which is correct.
- The model box states the limits (no drag, no Moon or Sun, Earth fixed, test body at the Moon's distance).
- The vr figure is to scale (ISS, GPS and GEO points correct). In the cannon figure the faster orbit has its perigee at launch. In the paino figure F is 12 % shorter and N = 0.
- Moon's 0,5 % excess: the two-body speed √(γ(M+m)/r) = 1,024 km/s matches the measured 1,023 km/s.
- Kertaus, the three predictions, virhe and tarkistus-1 each have exactly one correct option, and every distractor's feedback is correct.
- Weightlessness (no support while falling freely with the surroundings, gravity still acting) and the refutation of centrifugal force agree across the glossary, theory, prediction 3, the exit ticket and the summary.
- Scope: no ω, no Kepler's laws, no potential energy; γ and v = 2πr/T throughout.
