VERDICT: PASS
CONTENT-HASH: 562e870b5944a354

## Blocking

## Polish
- lesson.md:152: the caption's "Helium fills only the top of the balloon, because the gas expands as the outside pressure falls" can read as though expansion during the ascent is why the balloon is only partly full at launch. Suggested fix: "At launch, helium fills only the top of the balloon, so that the gas has room to expand as the outside pressure falls during the ascent."
- inquiry.json pred-2 (50 ml option feedback): "push on it as much as the weight does" leaves out the outside air pressure on the piston. This is acceptable here (C), because the prompt itself says the weight keeps the pressure at 100 kPa. Optional: "as much as the weight (and the outside air) does".

## Checked
- I recomputed every number in one script with my own formulas: worked example 1.036 l (+30 %); misconception 1.035 l (+3.5 %); 313/293; kertaus 2020 N, p/A 5.05 MN; pred-1 pV 5.00 J; pred-2 60.2 ml, V/T 0.171 ml/K; γ = 0.171/50 = 1/293; syringe data pV 5040 against 5430 (+7.7 %), 168 kPa; virhe 252.5 kPa; siirto 1.069 l and the mistake value 2.10 l; check-c2 1.0999; check-2 120 kPa and the mistakes 108 and 0.12; exit ticket 160 kPa. All agree with the lesson. lesson-answers.py is correct.
- Model conditions are stated where each law is used: Boyle's law (fixed amount of gas, constant T, total pressure rather than gauge pressure, ordinary pressures). V ∝ T and p ∝ T are given for a fixed amount of dilute gas, in kelvins. The extension to 0 K is called a model prediction, because a real gas condenses first.
- Causality is right: in the micro model, halving V doubles how often particles hit per unit area at unchanged speed. Fast compression warms the gas, which raises pV, and a leak would lower pV.
- The figures are to scale as their captions claim. In boyle-graphs, pV = 2000 kPa·ml at every point and the slope of the line is about 2000. In absolute-zero, the points from 253 K to 373 K lie on lines through the origin (ratios 1.473).
- Simulation: it implements pV/T = const in all three modes. simState.constant is in SI units (J, m³/K, Pa/K). Particle speed is ∝ √T and the flash size ∝ speed. The axis ranges cover the slider ranges. The calc box says the pressure comes from the formula, and pred-3 says the simulation does not prove the law.
- exp-1 locks mode and Tc and varies Vml, and the keys p and constant give Pa and J. exp-2 is isobaric and varies Tc, and Vgas and VperT come from the adapter. The 390 px capture shows V/T = 0.1706 ml/K at 20 °C.
- Exactly one option is correct in every choice item, and every distractor's feedback names the real error.
- The explain model answers and criteria agree with the theory. The syringe data is labelled as invented example values.
- Scope: changes of state of a gas and the Boyle's-law experiment, inside FY3's central contents.
- The hash was identical at the start and at the end.
