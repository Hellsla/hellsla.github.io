VERDICT: PASS
CONTENT-HASH: 764f55af5cabb8ef

## Blocking

## Polish
- lessons/FY3/fy3-14/sim.js:876 — the water thermometer shows the original water alone (meltwater excluded) until the last ice melts, then switches to the mixed value Tf. With 0.30 kg of water at 80 °C and 0.10 kg of ice it drops from about 53 °C to 40 °C in one frame. The howto mentions this, but a student watching can read it as a physical jump. Fix: show the liquid's mixed temperature, (m_w T_w + m_melt·0)/(m_w + m_melt), the whole time, or say in `model` that the thermometer reads the original water until all the ice has melted.
- inquiry.json simulaatio.howto — "The final state tells you which of four cases applies": the readout (sim.js:881) shows T, ice left and the heats, but no line naming the case, and the sim-spec asks for one. Fix: add the case line to the readout, or say that the case is read from T and the ice left.
- inquiry.json koe-1.question — the prompt asks for "the exact initial temperature" and the key is 26.6, but the solution's Answer gives 27 °C. Both fall inside the tolerance; make the prompt and the answer say the same precision.

## Checked
- The sim's physics in `solve`/`stateAt` is unchanged since the last pass (the diff touches only the colour scale, the drawing and the FLOAT = 1 − 917/1000 ≈ 0.08 immersion). I rederived all four cases by hand: Qend agrees with the end state in every case, and the case-4 energy balance closes (34.8 kJ = 34.8 kJ for 0.10 kg of water at 0 °C with 0.50 kg of ice at −40 °C). The axis maximum of 250 kJ covers the slider range (largest bar 209 kJ).
- The boundary cases follow the guardrails: Q_w ≥ Q_i gives T = 0 °C exactly when the two are equal, case 3 (part of the water freezes at 0 °C) and case 4 (all water frozen, below 0 °C) are both there, and the theory, summary, misconception, sim boxes and feedback all agree.
- Figures: 24.7 g of ice left and 0.375 kg of water; 25.1, 2.1 and 33.4 kJ (35.5 kJ in all); graph break at 26.57 °C (x = 252.8), T(80 °C) = 40.07 °C (y = 69.6), dot at 20 °C. All drawn to scale.
- Worked example: 25 140 J, 17 540 J and 6.05 → 6.0 °C, the sig-fig reasoning holds, about 19 °C without the latent heat, 2/3 of the heat goes to melting, and the balance closes at 18.8 kJ.
- Predictions: 75.3 g melts and 24.7 g is left; 5.9 g and 18.5 g left, a difference of 12.6 g, warming 4.2 kJ, about 1/8 of the melting heat. Exactly one option is correct in each, and every distractor's feedback is right.
- Experiments: initial values, locked keys and the varied key isolate the parameter; Tf and iceLeftG are in simState; the slider steps reach 26.5/27.0 °C and −20 °C. Model answer values 62.4 g and 10.1 °C check out.
- Find the error: −25.6 ≈ −26 °C, 0.225 kg left. Transfer: 39.9 g, with mistakes 43.9 and 438 (437.5) g. Check 3: 40.06 °C, mistakes 56 and 35 °C, the balance closes at 25.1 kJ.
- Exit ticket: 66.8 kJ; 4.19 kJ of heat melts 12.5 g. 334/4.19 = 79.7 K ("almost 80 K").
- Scope: inside FY3's heating, changes of state and energy conservation. Melting is described as an increase in interaction energy, in line with the guardrails.
