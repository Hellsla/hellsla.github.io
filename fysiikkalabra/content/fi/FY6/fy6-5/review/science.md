VERDICT: PASS
CONTENT-HASH: e32cb3f3905b9185

## Blocking

## Polish
- inquiry.json ennuste-2 (correct option) — "Lukema muuttuu vain vastusten kohdalla" is right for the tour A→F, which does not cross the source, but the theory and the conclusion say "vain lähteessä ja vastuksissa". It is not wrong, so this is not blocking — optionally say "kohdasta A kohtaan F kuljettaessa lukema muuttuu vain vastusten kohdalla" so the two statements cannot look contradictory.
- assets/sims/fy6/fy6-5/sim.js:952–956, 978–983 — the control labels ("Mittauskohta", "Nollakohta", "lähteen miinusnapa", "haarautumispiste B") and the readout words are Finnish literals and not `lang/fi.json` strings. This is a house-rule matter, not a physics one; noted for the developer.
- sim.js readout — the currents are shown as 0,300 A with three decimals, and the canvas shows 0,30 A. Both are model values, so this is harmless; the readout could use the canvas's two figures.

## Checked
- I recomputed in one script with my own formulas: sim and koe-1 currents (R₃ = 30/60/120 Ω: I₁ = 0,36/0,30/0,265 A, I₂ + I₃ = I₁ every time), koe-3 potentials (V_A = 3,0 V, V_F = −6,0 V, U₁ unchanged), worked example (R₂₃ = 20 Ω, I₁ = 0,30 A, V_B = 6,0 V, I₃ = 0,20 A), ennuste-1, virhe (0,30 + 0,15 = 0,45 A), siirto (4,8·10⁻⁶ Ω, 1,92 mV; mistakes 192 and 1920 mV), tarkistus-2 (3,0 V; mistakes 15 and 9 V), kertaus (2,0 mA; distractors), exit ticket (0,15 A; 3,5 V). Every number agrees with lesson-answers.py and the text.
- Definitions match the glossary: virtalaki from conservation of charge with steady currents stated; potential relative to a chosen zero point; U_AB = V_A − V_B; ΣΔV = 0 with the sign rules (+U across the source, −RI along the current). The source and the wires are stated as ideal where they are used. Energy wording follows guardrail P1.
- Causality: the current does not wear out (the charge is conserved); a resistor lowers the potential. The bird explanation (parallel to a near-zero-resistance segment, millivolts, the hazard being a different potential, a warning about arcs for people) is sound.
- Figures: junction 0,30 = 0,20 + 0,10 A, and the arrow widths are ordered as the currents. Circuit potentials A 9,0, B = C 6,0, D–F 0 V. The potential graph's vertical axis really is to scale (20 px/V), the path is F→U→A→R₁→B→R₂→E→F, and the steps are +9, −3, −6 V.
- Simulation: solve() implements the lesson's model; the zero-point shift subtracts the same amount from every potential; the sumLoop readout is 0; the graph mapping of C→B and D→E is right (same wire); the limits are stated in the model box.
- Experiments: koe-1 locks U, R₁, R₂ and varies R₃; koe-2 locks every circuit value and the zero point and varies the probe; koe-3 varies only the zero point. The measured keys I1, I2, I3, Vp, VA, VB, VF, U1 exist in simState, and the slider ranges include every suggested value.
- Every choice item has exactly one correct option, and each distractor's feedback names the right reason.
- Scope: within FY6 "vastusten kytkennät ja Kirchhoffin lait" and the täsmennykset (branched circuit, potential graph, loop sum).
