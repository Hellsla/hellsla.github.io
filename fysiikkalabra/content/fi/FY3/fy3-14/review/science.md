VERDICT: PASS
CONTENT-HASH: 53761fb6b993f134

## Blocking
None.

## Polish
- inquiry.json:113 — 'sen lämmön antaa jäätyvä vesi' fails when all the water freezes (the freezing then covers only part of that heat; the box itself names this case) — add 'jos vettä riittää'.
- inquiry.json:115 — 'Muuten jäätä jää ja lämpötila on 0 °C' is corrected only two sentences later by the all-frozen case — 'Muuten jäätä jää, ja lämpötila on 0 °C, ellei kaikki vesi jäädy'.
- inquiry.json:413 — melting does not reduce what the tea gives out — say that less heat is left to warm the liquid from 0 °C.
- inquiry.json:246 — the hint calls the table's model values 'mitattu' — 'kirjattu'.

## Checked
- Full review of the current files. The packet carried an older hash; compared line by line, only the prompt of `johtopaatos` differs in inquiry.json (it now asks whether the numbers are model values or measurements), which agrees with its model answer and criteria. sim.js differs from the packet only by the interface-text calls.
- Theory: the four end states, their boundaries (≥ where exact), the condition T_j ≤ 0 °C < T_v and the Celsius-only warning are right and agree in the text, state figure, summary and sim boxes.
- Sim: solve() and stateAt() run in Node for 11 settings covering all four cases; end temperature and ice mass equal my own enthalpy model, and the animated state ends in the solved state.
- Sim changes judged: the ice is counted as used up at 0,05 g, the water level rises when the ice goes in, the ice bar's sum stands over its own bar; none changes a result or misleads. The pace is stated to be illustration only.
- Predictions and experiments: 24,7 g; 5,9 and 18,5 g (difference 12,6 g); 62,4 g; 10,1 °C; limit 26,57 °C. Each experiment locks everything but its varied parameter; one correct option each.
- Worked example 6,05 °C, balance 18,8 kJ on both sides; transfer 39,9 g (mistakes 43,9 and 438); tea 40,06 °C; error task 0,225 kg of ice left; exit ticket 66,8 kJ and 12,5 g.
- Figures: before/after masses, energy bars 25,1 and 35,5 kJ and the T(T_v) graph (26,6 °C; 40 °C at 80 °C) are right and to scale.
- Hash the same at the start and the end.
