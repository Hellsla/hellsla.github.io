VERDICT: PASS
CONTENT-HASH: 3ae58b2d72a5d9dc

## Blocking

## Polish
- content/fi-easy/FY3/fy3-9/inquiry.json:154, 197 — "Tallenna mittaus" "lisää vain pisteen simulaation kuvaajaan": the button also adds a row to the simulation's own table (sim.js `rows.push`, rendered in `.sim-table`) — e.g. "lisää pisteen simulaation kuvaajaan ja rivin simulaation omaan taulukkoon".

## Checked
- Delta review: I judged the packet's diff in its context (both experiments in inquiry.json, the lesson.md changes, the theory sentences on proportionality to kelvins); I did not reread the whole chapter or recompute the unchanged tasks.
- Experiment 2: in sim.js the red point is the current state on V = V₀T/T₀, and the dashed line runs from the −50 °C end of the line to the origin, so the new question has one answer, 0 K; lesson.md:157 says the extension is the model's prediction and a real gas condenses first.
- Own values: V = 38.1, 50.0, 60.2 and 72.2 ml at −50, 20, 80 and 150 °C, V/T = 0.1706 ml/K, 1/293 K ≈ 3.4·10⁻³ 1/K; experiment 1: p = 200, 100 and 50 kPa at 25, 50 and 100 ml, pV = 5 J.
- Setups still isolate the varied parameter (mode and temperature locked in 1, mode locked in 2, p₀ constant).
- Button names match lang/fi-easy.json.
- Figure 3 (390 px capture, figures.py diff): heat Q enters from below at the T₁ container; weight unchanged and V₂ > V₁ in the isobaric part, piston level unchanged and gauge reading higher in the isochoric part; the aria text agrees.
- lesson.md: "yksiköineen" → "yksikköineen" is spelling only; the substitution it introduces is not affected.
- Simulation judged from code and captures, not run. Hash the same at the start and the end.
