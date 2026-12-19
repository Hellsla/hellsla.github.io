VERDICT: PASS
CONTENT-HASH: ef6cfe4752737c5c

## Blocking

## Polish
- inquiry.json:kertaus — the distractor $500\,\text{A}$ comes from $R : U$, whose unit is Ω/V, not A. Its feedback could add that the unit does not even come out as amperes. This is a teaching point, not an error.
- lesson.md "A bird on a wire" — "danger would arise only if it touched another wire or a pylon" is a fair simplification (C) for small birds. A large bird can also cause a flashover across the gap without touching. Leaving it out is fine at this level.

## Checked
- Recomputed in one script with my own formulas: sim defaults (R23 = 20 Ω, I1 = 0.30 A, U1 = 3.0 V, V_B = 6.0 V, I2/I3 = 0.20/0.10 A), the experiment 1 rows (R3 = 30/60/120 Ω), experiment 3 (V_A = 3.0 V, V_F = −6.0 V), the worked example (0.30 A, 6.0 V, 0.20 A), prediction 1, Find the error (sum 0.45 A), siirto 1.92 mV and its mistakes 192 and 1920 mV, check 2 (3.0 V; mistakes 15 and 9), kertaus 2.0 mA and its distractors, and the exit ticket (0.15 A, 3.5 V). Every value agrees with lesson-answers.py and the text.
- Definitions of potential, voltage as a potential difference, junction, loop and both Kirchhoff laws match the glossary. Every sign convention for ΔV (source +U, resistor ∓RI, wire 0) is correct.
- Conditions are stated where they are used: ideal source, wires with no resistance, steady currents for the current law, one source in the "source voltage = sum of resistor voltages" statement, and a voltmeter that draws no current (sim model box).
- Causality: the current law comes from conservation of charge. A resistor changes electrical energy into internal energy that leaves as heat (the guardrail wording), and current is not used up in it.
- Potential graph: the vertical axis really is to scale (20 px/V). The rise falls in the U band, the 3.0 V and 6.0 V drops fall in the R1 and R2 bands, and the wire segments are horizontal.
- Figures: the junction arrow widths are proportional to 0.30/0.20/0.10 A. The circuit figure's potentials at A–F are correct, and R2 sits in the B–E branch, which matches the graph's loop.
- sim.js implements the stated model exactly: phi, the zero-point shift, sumLoop = 0, and the graph path F→U→A→R1→B→R2→E→F. simState provides I1, I2, I3, Vp, VA, VB, VF and U1 for all three experiments.
- Experiments: experiment 1 varies only R3 (U, R1, R2 locked), experiment 2 only the probe, experiment 3 only the zero point. Each setup isolates its variable.
- Predictions, Find the error and check 1 each have exactly one correct option. Every distractor's feedback names the actual misconception with correct numbers.
- Model answers (conclusion, check 3) and the bird-on-a-wire reasoning (millivolts between the feet, current law) agree with the theory and the summary. Everything is within the FY6 contents (Kirchhoff's laws, potential, branching circuits).
