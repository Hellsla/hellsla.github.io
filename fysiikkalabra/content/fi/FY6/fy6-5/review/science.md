VERDICT: PASS
CONTENT-HASH: f1df014e8dfbce81

## Blocking

## Polish
- assets/sims/fy6/fy6-5/sim.js:931,956 — the reference option is labelled "haarautumispiste B", but point B is drawn on the wire to the left of the junction dot (X.B 245, junction X.J 300). They are the same potential, so the physics is right, but a student may look for B at the dot. Fix: put B at the junction, or call the option "kohta B".
- inquiry.json ennuste-2, 4th option feedback — "potentiaali laskee vähitellen vastus kerrallaan": "vähitellen" can read as a smooth fall, which is the misconception the first option tests. Fix: "laskee portaittain, vastus kerrallaan".

## Checked
- Recomputed in one script (scratchpad recompute_fy65.py) against lesson-answers.py, all in agreement: sim state at load (R23 20 Ω, I1 0,30 A, U1 3,0 V, V_B 6,0 V, I2 0,20 A, I3 0,10 A); koe-1 at R3 = 30/60/120 Ω (I1 0,36/0,30/0,265 A, with I2 + I3 = I1); koe-3 with reference B (V_A 3,0 V, V_F −6,0 V, U1 unchanged); worked example (0,30 A, V_B 6,0 V, I3 0,20 A); siirto 1,92 mV and its 192 and 1920 mV mistakes; tarkistus-2 3,0 V; kertaus 2,0 mA and its distractors; exit ticket 0,15 A and 3,5 V.
- sim.js solve(): the model is the same as sim-spec, the calc box and the lesson. An ideal source, ideal wires and the voltmeter drawing no current are stated in the model box. The reference shift subtracts the same value from every potential. The potential-graph path (rise at the source, drops in R1 and R2, flat in the wires) and its probe mapping (C to B, D to E) are right. The 1280 and 390 px captures show the right values.
- Experiments: each locks everything except its varied parameter, and probe and ground do not affect koe-1's currents. simState has I1, I2, I3, Vp, VA, VB, VF and U1.
- Predictions: exactly one correct option in each. Every distractor's feedback names the real reason (charge conservation, equal voltage across parallel branches, potential being constant along a wire).
- Etsi virhe: one correct option. The wrong sum 0,45 A > 0,30 A is used rightly as the current-law check.
- Static figures: the potential graph's vertical axis is to scale at 20 px/V (0/3/6/9 V), and its rise and drops sit at U, R1 and R2. The circuit figure's potentials A–F agree with the text and the sim.
- Definitions agree with the glossary: potential, voltage as a potential difference that does not depend on the reference, the current law from charge conservation, and the voltage law as Σ ΔV = 0 with the sign convention stated.
- Energy wording follows the guardrail ("sisäenergiaksi, joka siirtyy lämpönä ympäristöön"), and "virta ei kulu" is stated consistently in the theory, tarkistus-1, the misconception section and the summary.
- Bird section: the mechanism is right (a parallel branch across a near-zero-resistance wire segment gives only millivolts, so the current through the bird is negligible), and the high-voltage arc warning is included.
- Scope: Kirchhoff's laws, branching circuits and potential graphs, as in the slot's täsmennys. Nothing beyond FY6.
