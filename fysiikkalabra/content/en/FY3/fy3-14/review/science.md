VERDICT: PASS
CONTENT-HASH: 5de1c320296dbf2b

## Blocking
None.

## Polish
- inquiry.json:117 — "that heat is provided by freezing water" fails when all the water freezes — add "if there is enough water".
- inquiry.json:417 — melting does not reduce "the heat given out by the tea" — "that much less heat is left to warm the liquid from 0 °C".
- inquiry.json:250 — the hint says the table's model values were "measured" — "recorded".
- lesson.md:53, :156 and inquiry.json:310 — ice that does not "have time to melt": heat runs out, not time — "there is not enough heat to melt all the ice".
- Simulation — decimal commas (25,1 kJ) on the English page; `tx` in sim.js always writes the comma.

## Checked
- Full review: read lesson, inquiry, exit ticket, sim-spec and sim.js; not the exercise set.
- The earlier Blocking is fixed in all four places (lesson.md:215, solutions of koe-1, siirto, tarkistus-2): insulation is the reason why heat given out equals heat taken in, not why energy is conserved.
- Recomputed with my own enthalpy balance: limit 26.57 °C; ice left 62.4, 24.7, 5.9, 18.5 and 224.7 g; difference 12.6 g; final temperatures 6.05, 10.07 and 40.06 °C; lemonade 39.9 g; exit ticket 66.8 kJ and 12.5 g.
- Mistake values 239, 53, 18.5, 4.2, 43.9, 438, 56 and 35 match the errors named.
- Four end states and their boundaries agree in theory, figure, summary, feedback, calculation box and solve().
- One correct option in every choice item; feedback numbers right; each experiment varies one quantity and locks three.
- Simulation run in Chromium on the English preview page, ten settings, all four cases: Tf and iceLeftG equal my balance; mass conserved, no liquid below 0 °C or ice above it in the sampled frames; no page errors.
- Captures seen: figures 2–5 at 390 px (bars and graph to scale, corner at 26.6 °C) and the simulation at 1280 px. Not opened: hero, experiments.
- Hash the same at the start and the end.
