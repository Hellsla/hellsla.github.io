VERDICT: PASS
CONTENT-HASH: 055d08b10ed91e2a

## Blocking
None.

## Polish
None.

## Checked
- Full review: read the lesson text, inquiry.json, exit ticket, lesson-answers.py, sim-spec and all of sim.js; looked at the captures of the simulation and the figures (contact sheets).
- Recomputed: 180 C and 1.1e21 electrons; 6.24e18 per coulomb; 0.200 A; 432 kJ = 0.12 kWh; 5400 C = 1.5 Ah; wrong values 20, 5, 7.2, 12000, 90, 1350; exit ticket 6.0 J: agree.
- Glove question: now intact insulating gloves made for live working, so it no longer suggests that any rubber glove protects.
- Simulation: replayed the dot count in a script for all six circuits and random starting phases: Q_A = Q_B = 1.00, 2.00, 3.00 C with one lamp and half of that with two. The simulation was not run in a browser.
- sim.js change: `pending` names QA and QB until a measurement is complete; the model, counting and drawing are unchanged. With an open switch a completed measurement of 0 C is still a result. The page reads `pending` only with #2028 (shared change, not in this branch); until then only the instruction text tells the student to wait.
- Electrons move against I, + is the long line, A is before and B after the lamps in the direction of I.
- Each choice has one right option; the experiments vary one quantity and lock the others.
- Content hash the same at the start and at the end.
