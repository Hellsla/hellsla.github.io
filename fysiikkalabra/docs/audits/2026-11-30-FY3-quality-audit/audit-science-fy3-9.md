VERDICT: PASS
CONTENT-HASH: b30d96418838c078
Mode: audit (full)

## Blocking

## Polish
- lesson.md:12 and inquiry.json:59, 72 (pred-1 feedback) — Minor, B: these say the particles "osuvat seinämiin kaksi kertaa niin usein" when the volume halves. That is true only per unit wall area. The total number of hits on all the walls does not double: the side walls shrink with the piston. check-1's feedback (inquiry.json:408 ff.) already says it correctly ("seinämän pinta-alaa kohti"), and so does the micro-boyle caption ("männän ja pohjan osumamerkkejä"). — Fix: add "pinta-alaa kohti" in all three places.
- lessons/FY3/fy3-9/lesson-answers.py — Minor, coverage: only check-c2 and the retrieval task are computed. The worked example, pred-1/pred-2, the exp-2 question (γ = 1/293), the ruisku pV column, virhe, siirto, check-2, the exit ticket and the "1,04 l / 3,5 %" misconception example are missing. — Fix: add them. All of them are right (below).
- inquiry.json "siirto" solution, Järkevyys — Minor: "1,50 l / 1,4 ≈ 1,07 l" uses the ratio rounded to 1,4, which gives 1,071. The check holds only because of the "≈". — Fix: use 101/72,0 ≈ 1,40.

## Checked
- One script recomputed every number:
  - example: 1,036 → 1,0 l, pV 80,8 kPa·l, +30 %;
  - 293/283 → 1,04 l, +3,5 %; 313/293 = 1,07;
  - retrieval: 2020 N, and the distractor 5,05 MN;
  - pred-1: 200 kPa, 5,00 J;
  - pred-2: 60,23 ml, V/T 0,1706 ml/K, the distractor 110 ml;
  - exp-2: 0,1706/50 = 3,41·10⁻³ = 1/293;
  - ruisku: pV 5040/5050/5040/5430/5040, +7,7 %, 168 kPa;
  - virhe: 252,5 ≈ 250 kPa;
  - siirto: 1,069 → 1,07 l, the distractor 2,10, 71 %;
  - check-c2: 1,0999; check-2: 120 kPa (the distractors 108 and 0,12);
  - exit ticket: 160 kPa.
- Boyle's law is given with its conditions: a closed amount of gas, constant T, a thin gas at ordinary pressures, absolute pressure. V ∝ T and p ∝ T are given for a fixed amount of a thin gas, with T in kelvins. The extrapolation to 0 K is called a model prediction, and the text says the real gas condenses first.
- The boyle-graphs figure is to scale: the points lie on pV = 2000 kPa·ml, and the 1/V line passes through the origin. In absolute-zero, V and p at 253 K and 373 K have the ratio 1,476 = 373/253, and the dashed extension reaches the origin.
- sim.js uses p = p₀V₀/V, V = V₀T/T₀ and p = p₀T/T₀, with particle speed ∝ √T. The constant in simState is in J for the isothermal case. The adapter gives Vgas and VperT, which are the keys exp-2 measures. exp-1 locks the process and θ and varies V; exp-2 locks the process (isobaric) and varies θ.
- Every choice item has exactly one correct option. Each distractor's feedback names the actual error (Celsius ratio, inverted ratio, leak against heating).
- The ruisku data are labelled as invented example values. The conclusion's model answer separates the sim's model values from the data.
- The scope is FY3 (gas changes of state); nothing goes beyond it.

## Scores
- 1 Physics and mathematical correctness: 4. Everything is correct and reproduced. One imprecision (collisions not stated per unit area) leaves only a small B-level gap in the main text.
- 6 Experimental reasoning (physics): 4. The variables are isolated, the outlier analysis has the right physical cause, and the invented data are labelled. Uncertainty is mentioned only qualitatively.

Findings: Critical 0, Major 0, Minor 3.
