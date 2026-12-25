VERDICT: PASS
CONTENT-HASH: 4609eb15b4423bd6

## Blocking
None.

## Polish
- inquiry.json:112 — “Mitä enemmän tehoa vastuksessa muuttuu sisäenergiaksi”: energy is converted, not power — “Mitä suurempi teho vastuksessa on”.
- sim.js:93 / inquiry.json:112 — above 0.6 A in the main wire all dot speeds are scaled down together, so in koe 2 at R2 = 10 Ω (I = 660 mA) the R1 dots slow by 9 % although I1 stays 60 mA, and much more at 12 V; readings stay right and the parts stay comparable — say in the howto or model box that dot speeds are scaled down at large currents.
- inquiry.json:396 — the refrigerator's current is justified with I = U : R, but a refrigerator is a motor load, not a resistor — justify it by the unchanged voltage alone, as the other feedbacks do.

## Checked
- All numbers recomputed with own formulas: checkpoints, worked example, error item, transfer task and its mistakes (0.109 A; 0.60 and 0.598 A), check 2, exit ticket: agree.
- Koe 1 and 2 at R2 = 50, 100 and 200 Ω: simState formulas give the values quoted in feedback and the model answer; only R2 varies.
- Characteristic-curve figure against its polylines: 0.178 A, 1.43 V + 3.56 V = 5.0 V; resistor line is 20 Ω.
- R(R2) graph: series 100 to 300 Ω, parallel 0 to 67 Ω, 50 Ω at 100 Ω; to scale.
- Circuit figures as rendered: polarity, current arrows, nodes and values match text and solution.
- Ideal battery and zero-resistance wires stated in theory, tasks and model box.
- Energy wording: internal energy, then transferred as heat.
- Every choice item has exactly one correct option; distractor feedback is right.
- This version's (fi-easy) theory, summary, solutions and sim texts agree with one another.
