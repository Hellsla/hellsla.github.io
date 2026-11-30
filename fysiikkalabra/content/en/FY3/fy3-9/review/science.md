VERDICT: PASS
CONTENT-HASH: fa6b1da7736915ff

## Blocking

## Polish
- lesson.md:56 — the BARREL caption gives a cause that does not quite work: "Helium fills only the top … because the gas expands as the outside pressure falls" reads as if the expansion explains the partial fill at launch. The real reason is that the balloon is only partly filled on the ground so that the gas has room to expand as it rises. — Suggested wording: "Helium fills only the top of the balloon at launch: as the balloon rises and the outside pressure falls, the gas expands and fills it."

## Checked
- The sim change (014a595ae3) removes only the canvas note about flashes. Its content is now in the `howto` box. The physics is unchanged: isothermal p = p₀V₀/V, isobaric V = V₀T/T₀, isochoric p = p₀T/T₀. `constant` converts kPa·ml to J (×1e-3) and ml/K to m³/K correctly. Particle speed ∝ √T. The `calc` box says the pressure is computed from pV/T = constant and is not a measurement.
- exp-1 (isothermal, Tc locked, V from 20 to 100 ml) and exp-2 (isobaric, Tc varied) each isolate the varied parameter. The adapter gives p, constant, T, Vgas and VperT at those values: 200 kPa at 25 ml, 5.00 J, 60.2 ml at 80 °C, 0.171 ml/K, 38.1 ml at −50 °C.
- All numbers recomputed in one script: kertaus 2020 N, 2.02 N and 5.05 MN; pred-1/2/3; γ = 1/293 = 3.41·10⁻³; syringe pV 5040/5050/5040/5430/5040, 168 kPa and +7.7 %; virhe 252.5 vs 40.4 kPa; siirto 1.069 l (mistake 2.10 l, 71 %, 108 kPa·l); check-c2 1.0999 (mistakes 5 and 10 %); check-2 120 kPa (mistakes 108 and 0.12); exit ticket 160 kPa.
- Worked example: V₂ = p₁V₁/p₂ = 1.036 l ≈ 1.0 l, +29.5 %, pV = 80.8 kPa·l. It is solved symbolically first, and two significant figures are justified. Misconception 1.035 l (+3.5 %); pysähdy 313/293 = 1.07.
- Figure boyle-graphs is to scale: the pixel positions match pV = 2000 kPa·ml for V = 10–40 ml in both panels, and the line's slope is about 2020.
- Figure absolute-zero is to scale: the points lie between 253 and 373 K, V/T and p/T are constant, and the extension passes through the origin.
- Micro figure: 8 particles in each state, gas heights 2 : 1, hit marks 4 → 8, arrows the same length. The iso-processes figure is consistent with the text.
- Conditions stated: fixed amount of gas, isothermal, absolute (not gauge) pressure, a dilute gas for V ∝ T and p ∝ T, and condensation before 0 K (guardrail on p ∝ T).
- Exactly one correct option in each choice item, and every distractor's feedback is right. Causality: more frequent hits at the same speed when compressed; faster and harder hits when heated.
- Scope: within FY3 "kaasujen tilanmuutokset". Content hash fa6b1da7736915ff at the start and at the end.
