VERDICT: PASS
CONTENT-HASH: 8816662a5c358691

## Blocking

## Polish
- assets/sims/fy6/fy6-13/sim.js:1110-1114,1157 — the "Eriste" and "Lähde" labels, the "kytketty"/"irrotettu" options and the two breakdown messages are literals, not in `lang/<lang>.json` `sims.fy6-13`. Check that the English page shows them in English. This is i18n, not physics. — move them under `sims.fy6-13`.
- lesson.md:189 — "lightning is a dielectric breakdown of air on a large scale" is a fair simplification at this level (C). Real lightning starts at much weaker average fields than 3 MV/m. No change is required.

## Checked
- One script (my own formulas) recomputed every number and matched lesson-answers.py: C = 88.5 pF; Q/W in experiment 1 = 44.3/11.1, 88.5/44.3, 132.8/99.6, 177.1/177.1 nC/µJ; experiment 2 C = 177/88.5/44.3/22.1 pF; experiment 3 U = 1.00/0.476/0.270/0.179 kV and W = 44.3/21.1/12.0/7.9 µJ; experiment 4 glass Q = 496 nC; 160 V paper; worked example 6.75 J, 6.75 kW, 3.4 s; transfer 190.35 µJ (mistakes 380.7, 0, 42.3 right); TV 12 J; exit ticket 1.2 mC; retrieval 4.0 J; error-spotting 0.034 J, 33 840, 67 680, 2820.
- Models and conditions: C = ε0εrA/d says the gap is small compared with the plates and the dielectric fills the space. The ½QU energy loss is stated as this model's result. Dielectric strength is defined as a field and U_max = E_max d.
- Causality: polarisation weakens the field, so U falls and C rises. In the disconnected case the field does work pulling the dielectric in. Charging and discharging current is described qualitatively, as the scope requires. There is no exponential and no capacitor connections.
- The source-connected/disconnected table agrees with the theory, prediction 2, the sim and the conclusion's model answer.
- The predictions each have exactly one correct option, and every distractor's feedback is right. tarkistus-1 and tarkistus-2 are correct, and so are the virhe options.
- Experiments: each one varies one parameter and locks the others. Setting the adapter in `initial` order puts `lahde` last, so in experiment 3 the charge is held at 88.5 nC (the koe-3 capture shows the switch open). In experiment 5 the spark starts above 3.0 kV at 1.0 mm, which matches E_max = 3 MV/m.
- sim.js uses the same model as lesson-answers.py: connected Q = CU0; disconnected Q held, U = Q/C; a breakdown while disconnected discharges the capacitor. The `model`/`calc` boxes state the instant charging, the lack of leakage and the rounded table values. The removed legend paragraph changes no physics.
- Figures: the energy bars are a left Riemann sum under U = Q/C, U/2 is at the right height, and the discharge current is drawn negative. The formula section and the kaavat names are correct.
- Units in the sim (pF·kV = nC, nC·kV = µJ, kV/mm = MV/m) are correct.
