VERDICT: FAIL
CONTENT-HASH: 24a1be395256e179

## Blocking
- **A** (causality) content/en/FY3/fy3-14/lesson.md:215 and content/en/FY3/fy3-14/inquiry.json:182, :343, :424 (solutions of koe-1, siirto and tarkistus-2) — "Energy is conserved, because the calorimeter takes in no heat and no heat escapes", "In an insulated container energy is conserved, so", "No heat is transferred to the surroundings, so energy is conserved" and "The calorimeter is insulated, so energy is conserved" make conservation of energy depend on there being no losses. Energy is always conserved; the insulation is why the heat given out by the water equals the heat taken in by the ice. Same error as in fy3-7 — e.g. 215 "The calorimeter takes in no heat and no heat escapes, so the heat given out by the water equals …"; the others likewise.

## Polish
- content/en/FY3/fy3-14/inquiry.json:117 — "that heat is provided by freezing water" fails when all the water freezes — add "if there is enough water".
- content/en/FY3/fy3-14/inquiry.json:417 — melting does not reduce "the heat given out by the tea" — "that much less heat is left to warm the liquid from 0 °C".
- content/en/FY3/fy3-14/inquiry.json:250 — the hint says the table's model values were "measured" — "recorded".
- content/en/FY3/fy3-14/lesson.md:53, :156 and inquiry.json:310 — ice that does not "have time to melt": heat runs out, not time — "there is not enough heat to melt all the ice".
- Simulation — readout and canvas show decimal commas (25,1 kJ) in the English page; `tx` in sim.js always writes the comma.

## Checked
- Read the whole packet: lesson, inquiry, exit ticket, sim-spec and sim.js; not the exercise set.
- Recomputed with my own enthalpy balance: limit 26.57 °C; ice left 62.4, 24.7, 5.9, 18.5 and 224.7 g; difference 12.6 g; final temperatures 6.05, 10.07 and 40.06 °C; lemonade 39.9 g; exit ticket 66.8 kJ and 12.5 g.
- Mistake values 239, 53, 18.5, 4.2, 43.9, 438, 56 and 35 match the errors named.
- solve() of sim.js run in Node for six settings, all four cases: Tf and ice left equal my balance. The page itself was not run.
- One correct option in every choice item; each experiment varies one quantity and locks three.
- Captures seen: figures 2–5 and the simulation at 390 px. Not opened: hero, photo, experiments.
- Hash the same at the start and the end.
