VERDICT: PASS
CONTENT-HASH: d42e84278cd9d17e

## Blocking
None.

## Polish
- content/fi-easy/FY3/fy3-7/lesson.md:39 — the quick question does not give the temperature of the ice; Q = sm alone is enough only for ice at 0 °C — add "0-asteisen jään".
- content/fi-easy/FY3/fy3-7/lesson.md (heating curve) — "jää" stands directly under the 0 °C flat part and "sulaa Q = sm" one row lower, so the flat part can be read as "jää" — set the melting label right under the flat part.
- content/fi-easy/FY3/fy3-7/inquiry.json:145 — "Siksi vesi kiehuu 100 °C:ssa" follows the sentence on the volume of the steam, so the cause reads wrong — "Paine on vakio. Siksi vesi kiehuu 100 °C:ssa."

## Checked
- Read all the easy Finnish text of the packet; the drawing coordinates and sim.js were compared with the Finnish packet by script (identical) and read there.
- Captures seen: figures 2–9 and 17–20 at 390 px and the simulation at 1280 px. Not opened: hero, scene, photos, the experiment captures.
- Every number recomputed in one script from the task data: 21 s, 83.5/167/565/1130 s, r/s = 6.77, 66.8 kJ, 188 W, 0.597 kg, 2.34 MJ/kg (3.7 % over), 133 g, 264 J, 55 %; the mistake values 0.048, 27.8, 11300, 0.677 and 4.04 match the errors named.
- Changed sentences: the solutions of siirto and check-2 now say that without losses all the heater's energy goes to vaporisation or to the water; no text of the lesson makes conservation depend on losses. The worked example names its assumption and treats the losses rightly.
- Heating curve from its coordinates: lengths and slopes follow c, s and r; saturation curve passes the table points, dew point 20 °C; phase diagram regions and slopes right.
- sim.js read; its stages() and stateAt() run in Node at six energies: stage limits 21, 188, 397.5, 1527.5 and 1557.5 kJ for 0.50 kg, right phase and temperature. The page itself was not run this time.
- Each experiment locks one quantity and varies the other; tMelt and tBoil are in simState.
- One correct option in every choice task; feedback, model answers and exit ticket agree with the theory.
- Hash the same at the start and the end.
