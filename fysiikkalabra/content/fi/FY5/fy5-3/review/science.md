VERDICT: PASS
CONTENT-HASH: b59961a28d747a85

## Blocking

## Polish
- lesson.md:43 and inquiry.json:357 — "Kiihtyvyys tarkoittaa nopeuden muutosta" is looser than the chapter's own *Pohjatiedot* ("kertoo, kuinka nopeasti kappaleen nopeus muuttuu"), and at line 43 it stands beside Δv̄, which is the change itself — e.g. "Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu, ja nopeus muuttuu myös silloin, kun vain sen suunta muuttuu."
- inquiry.json:389 — the three figures are justified by the diameter 125 mm only, but 11 000 1/min read by the house rule has two significant figures — say how its zeros are read (a rated value, taken as exact); 72 is accepted either way.
- sim.js:205 — `\Delta\overline{v} = 0` — a zero vector is `\overline{0}`.

## Checked
- Hash the same at start and end; whole packet read.
- Recomputed: worked example 28,90 m/s and 104 km/h; retrieval 9,42 and 4,71 m; Etsi virhe 13,2, 6,60 and 26,4 m/s; Earth 29,89 km/s; grinder 71,99 m/s; all mistake values (4,76; 107 589; 29 886; 144; 4320); exit ticket 0,25 1/s, 4,0 s, 3,0.
- Definitions of uniform circular motion, velocity, speed, T, f and v agree in theory, summary, options and feedback.
- Causality: the net force points inward; the straight path after release follows from Newton's first law, with friction and vertical forces stated.
- Simulation run at four settings (r 0,5–3,0 m, T 2–10 s): v = 2πr/T, f = 1/T, |Δv̄|/v = 0,518; after release α = 90°, v_irti = v, Δv̄ = 0.
- Changed code: the velocity arrow has no minimum length now; its drawn length per m/s is the same at every setting (11,04 px), so koe 2's comparison of arrow lengths holds.
- Simulation assertions: the last commit that touched them only added one (arrow to scale).
- Experiments 1–3 lock the other parameter and measure keys that simState holds.
- Figures opened: tangents, four option paths, equal steps after release, Δv̄ triangle, 1 : 2 arcs and arrows are right.
- Each choice has exactly one correct option with right feedback; scope kept (no angular quantities, no a_n formula).
