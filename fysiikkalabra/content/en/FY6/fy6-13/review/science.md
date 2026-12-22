VERDICT: PASS
CONTENT-HASH: 549432ae271d1799

## Blocking

## Polish
- Kaava: the `kaavat` label "capacitor law" for C = Q/U is not a law. "definition of capacitance" would be more accurate.
- koe-5: the sim breaks down only when E > E_max, so at d = 1.0 mm with 0.1 kV steps the first spark appears at 3.1 kV. lesson-answers.py gives 3.0 kV. Say "just above 3 kV" or note the step.
- Worked example, reasonableness: "about 2 W" has one significant figure, but the text gives "≈ 3.4 s". Write "≈ 3 s" (carried over from my earlier reports).

## Checked
- sim.js diff against HEAD~1: drawing changes only (gradients, shadows, glow, spark layers, lit charges). `model()`, `cap()`, `onSource`, the adapter, `reset`, simState and the charge and field-line spacing are unchanged.
- One script, my own formulas: C = 88.5 pF. koe-1: Q 44.3/88.5/132.8/177.1 nC, W 11.1/44.3/99.6/177.1 µJ. koe-2: C 177.1/88.5/44.3/22.1 pF, E 1.0/0.50/0.25/0.125 MV/m. koe-3: U 1.00/0.476/0.270/0.179 kV, W 44.3/21.1/12.0/7.9 µJ. koe-4: glass Q 495.8 nC. Worked example: 6.75 J, 6750 W, Q 0.045 C. Kertaus: 4.0 J (distractors 4 kJ and 4 mJ). Virhe: 33 840, 67 680, 2820 and 0.034 J. Siirto: 190.35 µJ (mistakes 380.7 and 42.3). TV: 11.98 J. Exit: 1.2 mC. Paper: 160 V. 10 µF at 20 V: 2.0 mJ. All match the text, feedback, model answers and lesson-answers.py.
- Predictions and checks: each has exactly one correct option (ennuste-1 ×4 energy, ennuste-2 voltage drops, tarkistus-1 closer plates, tarkistus-2 decaying current). Every distractor is wrong, and its feedback repairs the right misconception.
- Experiments: each one locks everything except the varied parameter. In koe-3, `set()` applies `lahde` last and fires change, so `onSource` holds Q = C·U0 = 88.5 nC. The capture shows the open switch and 88.5 nC. Every measured key is in simState.
- Physics checked and correct: plate charges +Q and −Q (total zero), electrons leaving the + plate, polarisation direction (figure and sim molecules), E = U/d, the conditions of the parallel-plate formula, the connected/disconnected table and its mechanisms, and the field doing work on the slab. The half-energy loss is stated as a result of this charging model only. Charging is treated only qualitatively, which is within scope. In the sim, the battery polarity matches +Q on the left plate.
- Hash 549432ae271d1799 at start and end.
