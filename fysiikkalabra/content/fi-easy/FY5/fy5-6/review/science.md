VERDICT: PASS
CONTENT-HASH: 112c430d4c0f6a83
## Blocking
- none
## Polish
- inquiry.json:390 — in the virhe feedback, 30,8 km/s is called "lähes neljä kertaa liian suuri", but 30,8 / 7,66 = 4,02, which is a little more than four. lesson.md says "nelinkertainen" — write "noin neljä kertaa".
- inquiry.json:130 — the ennuste-3 option says "Noin 400 km", but its feedback quotes the 420 km values (8,6 m/s², 605 N). The text is consistent (ISS at 420 km), but the 400 km of the experiments is mixed into it. Optional: "Noin 420 km".
## Checked
- Recomputed in one script: g at the ISS 8,64 m/s² (88 %), 605/687 N; worked example r = 6,791·10⁶ m, v = 7659,7 m/s, T = 5570,6 s = 92,8 min, √(gR) = 7,91 km/s; the wrong h substitution gives 30,8 km/s; geostationary h = 35 786 km; vT = 43 200 km.
- Sim runs recomputed with my own Verlet code and checked against analytic perigee and apogee from the energy: 7,00 crashes; 7,60 gives 155/400 km and 89,9 min; 7,67 gives 396/400 km and 92,4 min; 7,68 gives hmax 432 km; 8,00 gives 1700 km; 10,0 gives 31 900 km. Every feedback, model answer and koe-1 solution number matches. The koe-1 answer 7,67 (v_c = 7,671) and its tolerance are right.
- Koe-2: F = 8,69 N, 8,69 kN and 3,65 MN. Only m varies (h and v are locked). simState provides hmin, hmax, T and F, and F stays practically constant on the near-circular orbit.
- Data table: v from 2πr/T is 7,65 / 3,87 / 3,07 / 1,023 km/s. The GPS mistakes give 2,95 and 232. The Moon's +0,5 % is explained correctly by the two-body correction √(1 + m/M), which gives 1,024 km/s.
- Transfer task (Hubble): r = 6,915·10⁶ m, h = 544 km, v = 7,59 km/s. Phobos gives Mars 6,428·10²³ kg; the 7,39 h mistake gives 6,89·10²³ kg. Solutions are symbolic first and give the reason for their rounding.
- Spreads: Earth 3,3 %, Moon 11 %, Halley about 60-fold. The vr graph's points (ISS, GPS, geostationary) and its curve are to scale, as its caption says, within 0,02 km/s.
- Physics: weightlessness is free fall with N = 0 while weight acts, and the centrifugal force is refuted correctly. The model's conditions (central mass much larger, no other forces, circular speed) are stated in the text and in the sim box. Escape speed, Kepler's laws and angular quantities are left out, which keeps the lesson in scope.
- Exactly one correct option in each of kertaus, ennuste-1/2/3, virhe and tarkistus-1. The distractors' feedback is right, and so is tarkistus-1's factor of 1/2 for radius 4r.
- Figures: orbit and paino force diagrams (only F in space, a drawn beside the body, F 12 % shorter, N = F on the ground); cannon paths (slow dips, fast ellipse with perigee at launch); the malli diagram described in the catalogue; tarkistus-3's criteria.
- sim.js: a = −γM r̄/r³, velocity Verlet with steps of 1/1500 of the local period, crash and leave-view handling, measurements fixed after one revolution. The model's limits (no air, Moon or Sun; Earth fixed; Moon-distance satellite is a test body) are stated.
