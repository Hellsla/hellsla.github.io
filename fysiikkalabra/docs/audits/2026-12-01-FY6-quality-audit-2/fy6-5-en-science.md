VERDICT: PASS
CONTENT-HASH: 717581791b04f4d7

## Blocking

## Polish
- inquiry.json:98 — Minor. The correct option of prediction 2 says "The reading changes only at the resistors". This holds for the walk A→F the prompt describes, but the theory and the conclusion's model answer say "only in the source and the resistors". Fix: "changes only at the resistors and the source" (or "between A and F only at the resistors").
- lesson.md:94 — Minor (C, no wrong picture). $\Delta V$ is given only for a resistor traversed in the direction of the current. Fix: add one clause, "against the current $\Delta V = +RI$", so that loops with two sources (exercise set L3-04) follow from the stated rule.

## Checked
- Recomputed every number in one script with my own formulas: the junction figure, the circuit figure (A 9.0, B/C 6.0, D/E/F 0 V), the potential graph, the worked example (R23 20 Ω, I1 0.30 A, V_B 6.0 V, I3 0.20 A), all three pysähdy answers, the exit ticket.
- inquiry: the kertaus options (2.0 mA, plus 2.0 A, 8.0 kA and 500 A as the error values), the prediction 1 split (0.20/0.10 A), the find-the-error item (0.30/0.15 A; the sum 0.45 A), the siirto item (1.92 mV; the mistakes 192 and 1920 mV; the reasonableness check 48 V : 25 000), and tarkistus-2 (3.0 V; the mistakes 15 and 9). Every keyed option is the only correct one, and every distractor's feedback is correct.
- Experiments: koe-1 locks U, R1 and R2 and varies R3 (rows 0.36/0.30/0.2647 A, with I2 + I3 = I1). koe-2 locks the circuit and the zero point and varies the probe. koe-3 varies the zero point (V_A 3.0, V_F −6.0, U1 3.0 V). The keys I1, I2, I3, Vp, VA, VB, VF and U1 all exist in simState.
- sim.js implements the lesson's model (R23, I1, U23, the potentials, the zero-point shift). The graph's range (−13…13 V) covers every slider value. The model box states the ideal source, the ideal wires, constant R and the ideal voltmeter.
- Circuit and junction images: the point positions match the labels, the + plate is the long one, and the arrow widths are about 3:2:1.
- The potential graph's vertical axis is truly to scale (60 px per 3 V). The drops sit in the R1 and R2 bands.
- Causality: the current law comes from conservation of charge with the steady-state condition stated. The resistor's energy "changes into internal energy … transferred as heat" (guardrail P1).
- The bird explanation (a parallel branch over a millivolt piece of wire, danger from a second potential, the arc warning for people) is correct.
- Scope: Kirchhoff's laws, potential and the potential graph are FY6 central contents.

## Scores
- Dimension 1 (physics correctness): 5. Every number recomputes, the models' conditions are stated, and no A or B finding.
- Dimension 6 (internal consistency, physics): 4. There is one small wording mismatch between prediction 2's key and the theory (Minor).
- Findings: 0 Critical, 0 Major, 2 Minor (both Polish, neither A nor B).
