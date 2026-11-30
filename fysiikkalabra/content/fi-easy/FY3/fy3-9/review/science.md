VERDICT: PASS
CONTENT-HASH: a9b2752b24995173

## Blocking

## Polish
- lessons/FY3/fy3-9/sim.js:1181 — a stray duplicate comment ("// three significant figures") after `tx`, and `fi` (line 1179) is never used — delete both (code tidiness only, no physics effect).
- inquiry.json pred-2 (wrong option "50 ml") — "the weight keeps the pressure at 100 kPa" leaves the outside air pressure above the piston unstated. This is a fair simplification (C) that the sim's "punnus" also uses — optional: "paino (ja ulkoilma)".
- inquiry.json exp-2 question, correct feedback — "Siksi kaasun γ ei ole vakio kuten metallin α": a metal's α is also only approximately constant (guardrails: the formula holds over about 100 K) — optional: "lähes vakio".

## Checked
- I recomputed every number in one script (scratchpad r.py): pred-1 200 kPa and pV 5,00 J; pred-2 60,2 ml, V/T 0,171 ml/K and 60/293 ≈ 20 %; exp-2 γ = 1/293,15 = 3,41·10⁻³ 1/K; ruisku pV 5040/5050/5040/5430/5040 (+7,7 %, 168 kPa expected); virhe 252,5 → 250 kPa (wrong calculation 40,4); siirto 1,069 l (mistakes 2,10 and 1,07·10⁻³ right, 71 %, 108 kPa·l); check-c2 1,0999; check-2 120 kPa (mistakes 108 and 0,12); exit 160 kPa; kertaus 2020 N. All agree, as does lesson-answers.py.
- Worked example: 1,036 l → 1,0 l (two significant figures, justified), +30 %, pV 80,8 kPa·l on both sides; it solves for V₂ symbolically first.
- Misconception bullet 1,035 l (+3,5 %) and pysähdy 313/293 = 1,07: right.
- Figure boyle-graphs (pV = 2000 kPa·ml): the pixel positions of all five points on both graphs and the curve's endpoints are to scale. Figure absolute-zero: the points are at 253–373 K, and V/T and p/T stay constant within 0,2 %, so both lines run through the origin as the figure says.
- Conditions are stated where they are used: a fixed amount of gas, isothermal, absolute pressure, a thin gas for the kelvin proportionalities, the extrapolation to 0 K is the model's (real gas condenses), and the bag's tension explains the small overpressure.
- Mechanisms: Boyle's law is explained by collision frequency at the same speed (check-1, pred-1 400 kPa distractor). Heating is explained by faster particles. Gas pressure does not come from the gas's weight.
- Every choice item has exactly one correct option, and each distractor's feedback says correctly why it is wrong (leaking lowers pV; heating raises it).
- sim.js implements pV/T = vakio in all three modes, with particle speed ∝ √T. The calc box says the numbers are model values that do not prove the law. The only change since the last version removed the note line, and the howto now holds that text ("välähdykset ovat törmäyksiä").
- exp-1 locks mode and θ and varies only V. Its measured keys p (Pa) and constant (J) are right: 1 kPa·ml = 10⁻³ J. exp-2 locks mode and varies θ, and the adapter gives Vgas and VperT. The ranges fit the axes (38–72 ml, at most 144 kPa).
- Scope: the lesson stays within FY3 gas state changes and verifying Boyle's law, with no FY4 content.
