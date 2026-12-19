VERDICT: PASS
CONTENT-HASH: d29b62a71b4cdbe7

## Blocking

## Polish
- lesson.md:291 — "Heating wires are made of nichrome because of its high resistivity": the reason is also that nichrome withstands a glowing temperature without oxidising (a high resistivity alone would not do). Polish only (C): if you want, add "and it does not oxidise when hot".
- assets/sims/fy6/fy6-3/sim.js:1006,1123 — the dots move at a speed set by I, also inside the wire. In koe-4 the thicker wire therefore shows faster dots, while the real drift speed I : (nqA) stays the same when l and U are fixed. The howto says the dots show the current and that their speed follows I, so this is acceptable (C). If you want, add "(not the speed of the electrons)" to the howto.

## Checked
- Recomputed every number in one script with my own formulas, and all of them match. Lamp at 0.5/1.5/3.0 V: 4.75/8.26/12.0 Ω and 0.105/0.182/0.250 A, ratio 1.38. Tangent at 3.0 V: 26.7 Ω (the wrong 27 Ω in the find-the-error item). Wire: 2.50/5.00 Ω and 0.600/0.300 A (koe-3), 5.00/2.50/1.25 Ω (koe-4). Worked example: 4.8 m (1 m = 2.5 Ω). Transfer task: 0.408 Ω, with the 0.204 and 4.08·10⁻⁴ mistakes. Exit ticket: 150 Ω. Review item: 40 C. Nichrome/copper ≈ 65.
- tarkistus-2: a least-squares line through the origin over the five points in figures.py has slope 22.0 Ω. The single points give 21.5–23.5 Ω. The solution gives a physical reason for the line through the origin and reads the slope off the line, not off the raw points.
- The curves figure is to scale: the lamp point sits at (0.250 A; 3.00 V), the resistor line follows 10 Ω, and a sample point on the lamp curve matches the model (0.105 A at 0.50 V). The wire figure is to scale: the 2l length is right, and doubling A makes the drawn thickness √2 times larger.
- The current direction (+ to −) in the measuring-circuit figure and in the sim (dots, arrow, dots inside the wire) is the same everywhere. The ammeter is in series and the voltmeter in parallel.
- sim.js uses the same models as lesson-answers.py, the `calc` box and the `model` box. Its limits are stated: ideal meters, constant temperature for the resistor and the wire, and the lamp formula marked as a model, not a law of physics. simState gives I.
- Experiment setups: each one locks everything except the varied parameter. The slider steps reach the asked values (L 1.00/2.00 m, A 0.10/0.20/0.40 mm²), and the largest wire current, 4.8 A, stays on the graph.
- Predictions: each has exactly one correct option. Every distractor's feedback uses the model's numbers and names the right mechanism (a hot wire has more collisions, current is not used up, collisions grow in proportion to length). The option figures match their wording (current ratios 2, 1.55, 2.83, constant).
- Ohm's law is stated with its condition (metal, constant temperature) everywhere: theory, summary, glossary, tarkistus-1. Resistance is defined as U : I at every operating point, including for the lamp.
- Resistivity values in the table are correct at 20 °C. The scope is inside FY6 (resistance, Ohm's law, characteristic curve, resistivity).
- Significant figures and their reasons are correct in the worked example, the transfer task, koe-1 and tarkistus-2.
