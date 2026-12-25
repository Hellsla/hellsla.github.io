VERDICT: PASS
CONTENT-HASH: fae25ed89461a250

## Blocking
None.

## Polish
- exit-ticket.json:3 — a toy car with 1,2 kJ of kinetic energy is unrealistic (a 1 kg car would go about 49 m/s) — use joules, e.g. 5,0 J and 1,2 J, or an electric scooter.
- inquiry.json:361 (`virhe`, right option's feedback) — "Lämpöenergia on yhtä suuri kuin auton alkuperäinen liike-energia": it is the increase of thermal energy that equals it — "Lämpöenergia on kasvanut yhtä paljon kuin …".

## Checked
- Full review: lesson.md, inquiry.json, exit-ticket.json, lesson-answers.py, sim-spec.md and sim.js read in the packet.
- Simulation model integrated again with my own scheme (step 0,02 ms): 63/918 J, 862/119 J, 424/557 J without friction; mechanical energy 469 J and 143 J, thermal 512 J and 838 J with small friction. The text agrees.
- The three energies are computed separately, so the constant sum is a result; the missing air resistance and the constant friction per metre are stated.
- Experiments: only t varies; friction and start height are locked, and simState has every measured key.
- Numeric tasks recomputed: 0,29 J, 335 kJ, 2380 J, example 120 J, exit ticket 3,8 kJ; mistakes and hints match.
- Each choice item has one right option; distractors are wrong and their feedback is right.
- Figure `sailyminen`: bars to scale at 0,16 px/J (800; 300 + 450 + 50; 700 + 100 J), the middle position agrees with 300 J.
- Pictures opened as files: hero, seven energy forms, torch chain (heat arrow wider than light), hydropower photo; they match their texts.
- Scope: no expressions for E_k or E_p; heat and thermal energy kept apart; isolated system stated.
- Not checked: the built page and the running simulation in a browser (the code was read).
