VERDICT: PASS
CONTENT-HASH: 7993be53319a4e00

## Blocking
(none)

## Polish
- inquiry.json `ennuste-dc` — prediction 1 (battery, 0 V) is not tested by the simulation or any experiment. It is settled only by reading the theory (`reveal.after: teoria-osa`), so the evidence is a statement and not something the student does. Consider a short "switch on and off" data item or a Pysähdy-style check, or accept this as a conceptual prediction.
- inquiry.json `koe-1` — the simulation only evaluates P_h = R I² and I = P/U, so the experiment confirms the formula's arithmetic more than the physics. This is acceptable for a model-based lesson, and the conclusion and the values are labelled model values. A second variable (length, power) as an optional experiment would show the share of loss growing and the "impossible" case.
- inquiry.json `ennuste-jannite` — the prompt says "the same line" but gives no resistance or length. The feedback then quotes 6.0 MW and 1.5 MW, which the student cannot derive before the experiment. State "a line of 150 km (6.0 Ω)" in the prompt.
- Simulation capture (#2, 390 px) — the box row shows "Assumptions of the model and explanation" above the separate boxes How to use, Assumptions of the model and How the calculation works. This looks like a duplicate or leftover box, and the lead text sits below the boxes. Check the shared component.
- inquiry.json `tarkistus-2` — the mistake value 95.83 (turns ratio inverted, 5.0·19.17) is a good one, but its feedback could show how to decide the direction: "step-down means I_1 < I_2".

## Checked
- Path: prior knowledge (induction, effective values) is retrieved, then predictions, a simulation with a locked experiment, theory, a staged 7-step example, a transfer task and three checks. This is one lesson of work, and the goals are covered with nothing extra.
- The hook question is answered only after the student commits; feedback is tied to the model values.
- Prediction 2 can be refuted: the table at 100, 200 and 400 kV shows ¼ and not ½ or ×4. Each distractor's feedback repairs its misconception (U²/R, "same power so same loss").
- Find-the-error and the wind-farm task have progressive hints and real mistake values (U²/R, RI, MW and kW).
- Worked example: staged, symbolic first, kV units cancelling, power check 9.0 MW on both sides.
- Figures: hero, transformer, grid, loss graph and the charger are placed beside their paragraphs. Descriptions give the data and not the answer. The loss graph matches the model values.
- Simplifications (two-wire model, ideal transformers, three-phase note) are stated where they are used.
- The exit ticket (turns-ratio calculation and I→I/3 gives ⅑) tests the core ideas.
- The 390 px simulation capture is readable, and the readout, bars and sliders are understandable.
- English reading level and terms (primary coil, turns ratio, high voltage) are fine.
