VERDICT: FAIL
CONTENT-HASH: f6ae5281c5d5cf1e

## Blocking
- inquiry.json:202 (koe-1, question) — A: the check accepts at least ±2 % whatever `tolerance` 0.001 says, so 7,60, 7,70 and 7,75 km/s all get "Oikein" (tried in the browser). 7,60 is the task's own listed mistake (lowest height 155 km), and its feedback never shows; the answer contradicts ennuste-1 ("Ympyrärata syntyy vain yhdellä nopeudella") — make it a choice question like koe-2 of fy5-9: "Millä näistä lähtönopeuksista rata on lähimpänä ympyrää?" with 7,60, 7,67 (correct), 7,70 and 7,75 km/s, each feedback naming the lowest and highest height of the model.

## Polish
- inquiry.json:380 — "Tulos 30,8 km/s on lähes nelinkertainen": 30,8 / 7,66 = 4,02 — "noin nelinkertainen", as in lesson.md:261.
- lesson.md:35 — "osuu Maahan, jos nopeus on paljon liian pieni": from 400 km about 1,5 % too slow (below 7,55 km/s) is enough — "selvästi liian pieni".
- lesson.md:149 — the definition of weightlessness adds "samalla kiihtyvyydellä kuin ympäristönsä", which does not fit the section's own example of a jump — "kappaleeseen vaikuttaa vain gravitaatio" is the definition; the surroundings belong to the space station case.

## Checked
- Read: the whole packet (lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails) and CLAUDE.md; figures 6–14 (390 px), the simulation at 1280 px and the code of the model force diagram.
- Recomputed: ISS 7659,7 m/s, 5570,6 s, 8,64 m/s², 605 N; geostationary r = 4,216·10⁷ m; GPS 3,874 km/s; Hubble 544 km; Mars 6,43·10²³ kg; Moon 1,023 and 1,018 km/s; the mistake values.
- Orbits from my own energy equation: 7,60 km/s gives 155 km, 7,67 gives 396 km, 7,68 gives 432 km, 8,00 gives 1700 km; the simulation in the browser agrees, and mass changes only F.
- Experiments lock h and m, or h and v; the measured keys exist in simState.
- Force diagrams: one force on the satellite and on the astronaut in orbit, F = N on the ground, velocity and acceleration beside the body.
- v(r) graph: curve and three points at the computed places.
- The model's conditions are stated; the Moon's 0,5 % deviation is explained correctly.
- Every choice has exactly one correct option.
- Scope: no Kepler's laws, gravitational potential energy or angular quantities.
