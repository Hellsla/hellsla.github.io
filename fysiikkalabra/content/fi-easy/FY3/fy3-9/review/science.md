VERDICT: PASS
CONTENT-HASH: ea383fd9655c6d10

## Blocking

## Polish
- inquiry.json exp-2 question, correct feedback — "kaasun γ ei ole vakio kuten metallin α" reads as if a metal's α were exactly constant; it only varies much less. Could say "toisin kuin metallin α, joka muuttuu vähän". (C, not blocking.)
- lesson.md Ydinajatus, isokoorinen sentence — the condition "kaasun määrä sama, harva kaasu" is stated in the sentence before it (isobaric) and in Kaava. Repeating "samoin" there would tie it to the isochoric case as well.
- sim.js last line — a duplicated trailing comment ("three significant figures" after `tx`). Code only; students do not see it.

## Checked
- I recomputed every number in one script: worked example (1,036 → 1,0 l, about 30 %, pV 80,8 kPa·l), the misconception (1,04 l, 3,5 %), the pysähdy boxes (×3, 1,07), kertaus (2020 N, 5,1 MN, 2,0 N), pred-1/2/3, γ = 1/293, ruisku pV column (5040/5050/5430, 168 kPa, about 8 %), virhe (252,5 → 250, 40), siirto (1,0693, mistakes 2,10 and 0,00107), check-c2 (1,0999), check-2 (120, 108, 0,12) and the exit ticket (160). All agree; lesson-answers.py matches.
- Kaava figure (boyle-graphs) is to scale as its label says: every point and both curves give pV ≈ 2000 kPa·ml within pixel rounding. In the absolute-zero figure, V/T and p/T are constant over 253–373 K and the dashed extension passes through the origin.
- Conditions are stated where the laws are used: closed amount of gas, isothermal case, total pressure rather than gauge pressure, thin gas, kelvins, and that the extrapolation to 0 K is a model prediction (a real gas condenses first).
- Causality: in the micro model the halved volume doubles the hit rate per unit area at unchanged speed. pred-2 explains the free-piston mechanism. Every distractor's feedback names the real misconception.
- Exactly one correct option in every choice item. Every distractor is really wrong, with right feedback (leak lowers pV, while rapid compression warms the air and raises it).
- Experiments: exp-1 locks the mode and θ and varies V; simState gives p (Pa) and constant = pV (J). exp-2 locks the mode and varies θ; the adapter gives T, Vgas and VperT. All requested values are inside the slider ranges.
- Simulation: the formulas pV/T = const are implemented correctly in all three modes. Speed ∝ √T. The hit rate ∝ √T/V shows p qualitatively. The axes start at zero and the ranges hold the extremes (250 kPa, 72,2 ml, 144 kPa). The calc box says the values come from the model and are not measurements. The graphics-only change alters no physics (screenshots at 1280 px and of exp-2).
- Scope is FY3 (gas changes of state, verifying Boyle's law, 1/V column). Units are right (1 kPa·l = 1 J). Significant figures are justified.
- The explain model answers (johtopäätös, check-3) agree with the theory and keep model values apart from the invented example data.
