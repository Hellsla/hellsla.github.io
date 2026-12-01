VERDICT: PASS
CONTENT-HASH: 717581791b04f4d7

## Blocking

## Polish
- inquiry.json `siirto` — the bird section and the transfer task use a DC resistance model for a high-voltage line, which carries AC. At 50 Hz and a 4 cm span the result is unchanged, so this is a fair simplification (C). An optional half-sentence ("the same holds for the alternating current of a power line") would close the question before a student asks it.
- inquiry.json `koe-1` — at the suggested value $R_3 = 30\,\Omega$ the branch currents are equal (0.18 A each). This is useful, but the intro's question "Which branch carries the larger current?" could add "or are they equal".
- inquiry.json `ennuste-2`, correct option — "changes only at the resistors" is right for the probe path A→F, which does not pass through the source. The theory says "in the source and the resistors". The two agree, but "between the points A–F" would make the scope explicit.

## Checked
- Recomputed in one script with my own formulas (R23, I1, U1, V_B, branch currents) and compared with lesson-answers.py: sim defaults (0.30/0.20/0.10 A, 3.0/6.0 V), koe-1 rows for R3 = 30, 60 and 120 Ω (I2+I3 = I1 on every row), koe-3 (V_A 3.0 V, V_F −6.0 V), the worked example (R23 20 Ω, I1 0.30 A, V_B 6.0 V, I3 0.20 A), the prediction 1 split, the error-spotting sum of 0.45 A, the transfer task 1.92 mV and its mistakes 192 and 1920 mV, check 2 (3.0 V, mistakes 15 and 9), the retrieval item 2.0 mA and its distractors, and the exit ticket (0.15 A, 3.5 V). All agree.
- Current law justified by conservation of charge with the steady-state condition stated; "current is not used up" is consistent across theory, misconception, tarkistus-1 and its feedback. The energy wording follows the guardrail ("internal energy … transferred … as heat").
- Voltage law and potential: the conditions are stated (ideal source, wires without resistance, ΔV signs). Voltage as a potential difference that does not depend on the zero point is consistent with the glossary.
- Potential graph to scale on the vertical axis (20 px/V; 9, 6 and 0 V at the right heights), horizontal where there are wires, rise and drops labelled correctly. Junction and circuit figures: the numbers match the model.
- Bird physics: parallel branch, millivolt voltage, negligible current, danger only with contact at a different potential, and a safety caveat for people. Correct.
- Every prediction, error-spotting and concept item has exactly one correct option, and each distractor's feedback names the real error.
- Experiments: koe-1 locks U, R1 and R2 and varies R3; koe-2 locks the circuit and the ground and varies the probe; koe-3 locks the circuit and the probe and varies the ground. The keys I1, I2, I3, Vp, VA, VB, VF and U1 all exist in simState, and the slider ranges and steps reach every suggested value.
- sim.js implements exactly the lesson's model; the readout's loop sum is 0.00 V. The zero-point shift subtracts phi[ground] from every potential. The model box states the limits (ideal source and wires, ideal voltmeter, model values).
- Explain model answers and criteria match the theory; the worked example is solved symbolically first, and its rounding and reasonableness check are sound.
- Scope inside the FY6 contents (connections of resistors, Kirchhoff, potential in a circuit).
