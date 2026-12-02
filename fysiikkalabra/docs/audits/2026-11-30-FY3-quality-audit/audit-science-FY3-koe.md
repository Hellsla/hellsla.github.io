VERDICT: PASS
CONTENT-HASH: 09aa7395019efc50
Mode: audit (full)

## Blocking

## Polish
- Minor — content/fi/FY3/koe/solutions.md:289 (k5 c). It says "kolmen merkitsevän numeron tarkkuudella, koska paineet on annettu kolmella", but the height 35 m has two significant figures, and ±0,5 m means about ±5 kPa. — Give the real reason: the precision of the subtraction is set by ρgh, so about 325 kPa within ±5 kPa; or state "noin 320–330 kPa".
- Minor — solutions.md:427 and the k6 e conclusion criterion. They suggest "mittaus, jossa lämpötila vaihtelee yhtä paljon huoneen lämpötilan ala- ja yläpuolella", but during melting the mixture is fixed at 0 °C, so this only helps the heating phase (the slope). — Say "lämpenemisvaiheessa".
- Minor — k7 a (tasks.json criterion 4 and the solution) says "ikkunoiden kautta lähes yhtä paljon" for 40 W/K against 56 W/K (71 %). — Write "noin kaksi kolmasosaa seinien määrästä".

## Checked
- One script recomputed every answer from the task data with my own formulas. All agree with tasks.json and answers.py: 4,05 N; 160 J; 10,3 m; ratio 6,8; 1,068; θ₀ −273 (fit −273,4), −282; 130,4 kPa; 0,0535 mol; 5,12 cm; 26,7 J; 66 J; 922 kJ; 47,7 % (45,6–50,1 %); 252 kJ; 15,1 cm; 325 kPa; 51,8 m; 7,61 min; 277 W; 316 kJ/kg (−5,1 %); 2420 W; 20,3 MWh; 6,78 MWh; 2244 → 748 kWh; 112 €; 80 a; 284 and 296 kg CO₂.
- k3: Q = 93 J agrees with C_p of a diatomic ideal gas (93,4 J), so the data is self-consistent. ΔU = Q − W is stated with W done by the gas, while k1 e states ΔU = Q + W with work done on the gas. Each sign convention is defined where it is used.
- k2: L/T is constant to 0,5 %, so the invented data agrees with the ideal-gas model. The systematic-error reasoning in d is right.
- k6 e: all three error sources make the result too small, and each direction is right.
- Osa 1 has exactly one correct option per item. The distractors are real errors (Celsius ratio, mass and weight, adiabatic ΔU, a hole in a plate, greenhouse mechanism), and the Perustelu says why each is wrong.
- The emission factors 94,6 and 74,1 g/MJ match IPCC 2006. The heat-pump energy balance Q₁ = Q₂ + W and the COP/efficiency distinction are right. "Muuttuu sisäenergiaksi, joka siirtyy lämpönä" follows P1.
- Points: Osa 1 20, every Osa 2 task 15, every Osa 3 task 20, maximum 70.
- Scope: W = Fs, graphical integration, pV = nRT, the first law, U-values and heat pumps; no FY4 content.
- The figures (work, heating, model graphs) carry the task's numbers, and their captions match.

## Scores
- 1 Physics and mathematical correctness: 4. Every number and model is right; three Minor imprecisions in the reasoning.
- 6 Internal consistency (physics): 5. Solutions, rubrics, answers.py, figures and the FY3 chapters agree (169 kPa at 115 °C is the same in Sovella).
- Findings: Critical 0, Major 0, Minor 3.
