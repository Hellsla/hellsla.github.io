VERDICT: PASS
CONTENT-HASH: 5dbc6808fa4fcb02

## Blocking
None.

## Polish
- inquiry.json:117 — "that heat is provided by freezing water" fails when all the water freezes — add "if there is enough water".
- inquiry.json:119 — "Otherwise some ice is left and the temperature is 0 °C" is corrected only later by the all-frozen case — add "unless all the water freezes".
- inquiry.json:417 — melting does not reduce "the heat given out by the tea" — "less heat is left to warm the liquid from 0 °C".
- lesson.md:53, :156 and inquiry.json:310 — ice that does not "have time to melt": heat runs out, not time — "there is not enough heat to melt all the ice".
- Simulation — decimal commas (25,1 kJ) on the English page; `tx` in sim.js always writes the comma. Repeated.

## Checked
- Full review of the current files; the packet is older. Since it: one added question in the conclusion (its model answer covers it), and the sim's texts moved to lang.
- solve() compared with my own enthalpy balance over 20 790 settings, all four end states: no difference.
- Recomputed: limit 26.57 °C; ice left 62.4, 24.7, 5.9, 18.5 and 224.7 g; difference 12.6 g; 6.05, 10.07 and 40.06 °C; lemonade 39.9 g; exit ticket 66.8 kJ and 12.5 g.
- Mistake values 239, 53, 43.9, 438, 56 and 35 match the errors named.
- Boundaries (≥ and ≤) agree in theory, states figure, summary, feedback and solve().
- One correct option in every choice item; each experiment varies one quantity and locks three.
- English sim texts say the same as the Finnish ones, with m_w, m_i, T_w and T_i as in the lesson.
- Captures seen: simulation at the start and the end (1280 px), energy-balance figure. The simulation was not run live.
- Numbers match the Finnish text file by file. Hash the same at the start and the end.
