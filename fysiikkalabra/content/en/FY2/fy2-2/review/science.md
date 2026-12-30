VERDICT: PASS
CONTENT-HASH: 8bca069fb3aadb39

## Blocking
None.

## Polish
- assets/sims/fy2/fy2-2/sim.js:79 (`tx`) — the English canvas and readout show a decimal comma ("E = 3,2 · 10^7 J", "6,2 · 10^20 J") beside "0.75 kg/l" and the text's 3.2 — take the decimal sign from the page language, as fy2-4's `DEC` does.
- inquiry.json:204 (`johtopaatos`, model answer) — "In an energy chain, energy is conserved and is transformed at every step" — in the grid row of the table electricity stays electricity (40 MJ → 38 MJ) — "is transformed from one form to another along the chain". Not blocking: 2 MJ does change form there and the heat claim is limited.

## Checked
- Full review: lesson, inquiry, exit ticket, lesson-answers.py, sim-spec, sim.js and the sim's source texts.
- Recomputed in one script: 340 kJ, 380 kJ, 66 MJ (60 + 2 + 4), 51 GJ, 100, 160, 7,3, 2800 and the mistake values 60, 351 (350,7), 51 000, 0,1, 0,01.
- Sun on the Earth: 1361 W/m² · πR² · 3600 s = 6,2 · 10^20 J = 620 EJ; a thousand years of use is 41 days of sunlight.
- Simulation data recomputed from the stated sources (photon, AA, petrol, gas, flight, U-235, OL3, Finland, tanker, M 9): all agree.
- Changed code run in the built page: one press moves the view exactly one power of ten up and back (7,5 → 8,5 → 7,5).
- Experiments: simState gives 10 and 32 MJ, 620 and 620 EJ, as the predictions' feedback says.
- The replaced assertion (9 → 8,5) follows the corrected behaviour; it is not weaker.
- Figures: power-of-ten points at the right places; the 200 and 600 kJ branches look proportional.
- One correct option in every choice item; scope without power, kWh or energy formulas.
- Hash the same at the start and the end.
