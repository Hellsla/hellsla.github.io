VERDICT: PASS
CONTENT-HASH: b9e6ab57a4062da1

## Blocking
None.

## Polish
- lesson.md:203 — "the thin air slows the station down and its orbit slowly descends": drag brakes the station, but in the lower orbit its speed is greater (exercise L3-02) — "the thin air drags on the station and its orbit slowly descends".
- inquiry.json:153 (howto) — "from the highest point of its orbit" holds only below the circular speed; above it the launch point is the lowest — "from the top of the picture".
- lesson.md (Orbital period and orbital radius, stop-and-think) — 3.0 km/s with a period of 4.0 h (r about 6900 km) cannot be an Earth satellite, and no central body is named — name another body or change the numbers.
- lesson.md (Geostationary orbit) — the period fixes the radius only around one and the same central body — add it.
- lesson.md (figure iss-voimat) — the body is labelled ISS, the text alternative says "the satellite" — "the space station ISS".

## Checked
- New force diagram iss-voimat (code and the 390 px capture): one force, F from the body's centre towards the Earth's centre; v tangential and aₙ towards the centre beside the body; the positive direction agrees with γMm/r² = mv²/r; the task excludes drag.
- Worked example recomputed: v = 7659.7 m/s, T = 5570.6 s; surface orbit 7.9 km/s.
- Experiment 1 by the energy equation: 7.00 hits the Earth; 7.60 → 155/400 km; 7.67 → 396/400; 7.70 → 400/503; 7.75 → 400/686; 8.00 → 400/1700. All feedback agrees.
- Experiment 2: 8.69 N, 8.69 kN, 3.65 MN, T 92.4 min; only m varies.
- Numeric items: GPS 3.874 km/s (mistakes 232 and 2.95), Hubble 544 km, Mars 6.43 · 10²³ kg (mistake 6.89), error item 30.8 km/s.
- Text: 8.64 m/s², 88 %, 605 N, geostationary altitude 35 786 km, Moon 1.023 and 1.018 km/s, spreads 3 % and 11 %.
- Every choice item has exactly one right option; inquiry.json's numbers equal the Finnish ones in a script comparison.
- Simulation code: velocity Verlet with a = −γMr̄/r³; mass changes F, not the path; limits stated.
- Weightlessness: free fall, support force zero, gravity acting; no centrifugal force.
- Hash the same at the start and the end.
