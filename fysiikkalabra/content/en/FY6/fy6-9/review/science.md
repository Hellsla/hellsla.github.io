VERDICT: PASS
CONTENT-HASH: 3e95454442502a12

## Blocking
None.

## Polish
- lesson.md:89 (Charge alone does not tell the energy): "$3.85\,\text{V} \cdot 5.0\,\text{Ah} \approx 19.3\,\text{Wh}$" gives three figures from a factor written with two. Fix: write "$5.00\,\text{Ah}$" (the marking is 5000 mAh).
- assets/sims/fy6/fy6-9/sim.js:61: at $t = 0$ and while the cell discharges the readout says "Efficiency 0 %", although no charging energy has passed and the ratio is undefined. Fix: show a dash when W_ch is not positive. This is a shared simulation, so it is not tied to this figure change.
- lesson.md, figure lataus: the white background of the moved label still cuts a small gap in the E curve near t = 0.5 h, and the label "charging current I" touches the lower curve at its first letter. Fix: move the E label about 10 units down and the I label about 10 units right.

## Checked
- Read: the whole packet to its end (lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails) and the working-tree diff (the label of E in the figure lataus moved 40 units right).
- Recomputed in one script with a numeric integration of the circuit, not the closed form: experiment 1 gives 2.2, 1.475, 0.989, 0.663 A and 3.40 to 4.17 V; charging time 1.62 h.
- Experiment 2: -0.88, -0.08, 0.32, 1.12 A. Experiment 3: 2.01, 1.37, 0.87 h and 86, 83, 76 %.
- Energy balance of the full charge: 9.0 = 7.6 + 1.12 + 0.28 Wh, efficiency 84 %; the drawn arrow widths have the same ratios.
- Worked example 2.0 A and 3.90 V from both sides; without E 16.8 A.
- Numeric tasks: error item 4.0 A (35 A wrong, 14 % without R_s), transfer 1.68 (mistakes 2.5, 2.4, 1.75), check 6.0 A (48, 7.2), exit ticket 9000 C.
- Figure lataus: end points, axes and the U_ch - E arrow match the model; the moved label still names the E curve.
- Potential graph drops 0.88, 0.22, 3.40 V; the current directions, polarities and symbols in both circuit figures are right.
- One correct option in every choice item; feedback, model answers and criteria agree with the theory; each experiment varies one parameter and locks the rest.
- Constant-voltage model, missing diode and the real constant-current phase are stated where they are used; scope FY6 kept.
