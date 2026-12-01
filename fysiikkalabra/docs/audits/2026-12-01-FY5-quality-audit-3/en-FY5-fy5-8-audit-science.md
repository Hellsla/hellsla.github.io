VERDICT: PASS
CONTENT-HASH: 9bf85ca201cc7216

## Blocking

## Polish
- inquiry.json `virhe`, second option's feedback — "pulls the object towards its equilibrium position, that is up": the hanging object is already at its equilibrium position, and the lesson says rest length and equilibrium coincide only for a horizontal spring (the Finnish "tasapainoasemaansa" refers to the spring; English "its" reads as the object's) — write "towards the position where the spring has its rest length, that is up". Minor.
- inquiry.json `siirto` — the task neglects "the tilt of the table", the solution's Principle says "the table is horizontal" — use the task's wording. Minor.

## Checked
- One script recomputed every lesson-answers.py number with my own formulas: experiments (F, F_v, E_p 0.0625/0.250/1.00 J, k_C 80 N/m), kaava 40 N/m, worked example 392.4 N/m and 0.1766 J, siirto 3.354 m/s and its three mistakes, check-2 +10 N, check-3 0.15 m and N 58.86 N, exit 1.0 J: all agree.
- mittaus: F_v = mg right; fit through origin 29.95 N/m, free fit 29.98 N/m (intercept −0.002 N): answer 30 N/m ± 7 % holds; mistakes 0.3 and 3.06 are what their feedback says.
- Figures to scale: kulmakerroin slope 39.9 N/m with points near the line; pinta-ala ratios and four equal triangles; pari equal, opposite forces on different objects; esimerkki FBD only G and F, equal.
- virhe (wrong=): the only error is F_2 drawn on the block; exactly one correct option.
- check-3 criteria and model figure: four forces, F = F_μ, N = G, no F_v.
- Sim implements F = −kx, F_k = F_v = kx, E_p = ½kx²; arrow directions right for both signs; simState has every measured key; locks isolate x (exp-1, exp-2) and k (exp-3).
- Conditions stated where used: linear range, horizontal spring, line through origin, slope from the fitted line, example data labelled, sim's unlimited linearity in the model box.
- Predictions, conclusion, summary and exit ticket agree with the theory.

## Scores
- 1 Physics and mathematical correctness: 5 — every number reproduced, conditions stated; one Minor wording ambiguity.
- 6 Experimental reasoning (physics): 4 — fitted line, origin justified, labelled example data; uncertainty of k only qualitative.
