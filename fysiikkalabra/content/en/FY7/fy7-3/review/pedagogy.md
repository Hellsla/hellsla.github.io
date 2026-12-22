VERDICT: PASS
CONTENT-HASH: 5092b4e5ba4a6d4d

## Blocking

## Polish
- assets/sims/fy7/fy7-3/sim.js (drawing) — with the sensor at the N pole (I=3, N=400, l=10, x=8) the sensor box sits on top of the N sphere and hides its letter, and the purple current markers are crowded at the coil ends so the arrowheads blur — draw the sensor in front with a small offset or a white outline, and thin the markers at high turn density.
- assets/sims/fy7/fy7-3/sim.js (drawing) — at I=0 the coil is shown plain, with no field lines and no N/S spheres. This is correct and the readout 0,00 mT agrees, but the field-line colour pulses between a pale and a full green during the animation. Colour carries meaning, so keep the green constant and let only the arrowheads or markers move.
- inquiry.json "ennuste-2", "johtopaatos" — the 1.25 mT at the end of the coil and the 2.41 mT at 5 cm are model values that the student reads from the sim at x=±10 and x=±5. Both are fine, but say in the experiment intro that x=10 is the very end of the coil (the sensor sits on the N sphere there).

## Checked
- All nine after captures (390 and 1280 px, I=0, strong coil, stretched coil with reversed current, and the full Finnish page): nothing clipped, the readout, sliders and menus stay legible, the graph labels are intact and the sensor point is circled.
- The change keeps what the lesson teaches. The field lines, the S and N poles, the l bar, and the graph B(x) with the coil shaded all remain, and the graph axis rescales (0–16 mT) when the field grows.
- Reversing the current swaps N and S and the direction of the field-line arrows (the l=40 capture). The colour code is stated under the sim: green field lines, violet current. Colour never works alone, because N and S carry letters.
- The prediction-experiment pairs (stretched coil, end of the coil) can still be refuted from the sim's readouts, and the locked parameters match the varied quantity.
- The learning path covers the slot's goals: right-hand rule, wire and coil formulas, electromagnet, and the μ0 determination with its uncertainty.
- The worked example is staged one step per stage. The Tarkista distractors follow misconceptions (field away from the wire, uniform field, total number of turns).
- Workload is one lesson, because retrieval, reflection, find-the-error and transfer are optional.
- Exercises were not judged (a separate set).
