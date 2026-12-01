VERDICT: PASS
CONTENT-HASH: 9dd3c0dce3e73d8e

## Blocking

## Polish
- lessons/FY3/fy3-3/lesson-answers.py:1 — computes only the retrieval item (20, 8). The siirto (122 kPa, mistakes 404 and 83,8), check-2 (−273 °C), virhe (128 kPa) and worked-example (−270 °C) numbers are not computed there, and `g` is unused. — Add them, so the file holds every number of the text and the inquiry (CLAUDE.md). Minor.
- lesson.md:197 — the worked-example table is generated from p ∝ T (100·T/273,15, rounded) but is called measured ("mitataan", "mitattu arvo on 137 kPa"), so the "riippumaton tarkistus" is circular. — Call it example data, e.g. "Taulukossa on esimerkkimittaus …" (guardrail: say whether numbers are measured, simulated or calculated). Minor.
- inquiry.json pr-pumppu feedback — a temperature difference is written as "ΔT = … = 20 °C". The lesson keeps T for kelvin temperature and says differences are equal in K and °C. — Use Δθ, or add "= 20 K". Minor.
- sim.js:851 — after a T/V change, the experiment table could record a `pRel` from the partial window while `settling` is true. The value is unbiased but noisier. The intro asks the student to wait, so this is harmless. — Optionally, have the adapter refuse a record while settling. Minor.

## Checked
- Recomputed in one script: example k = 0,37 kPa/°C, θ₀ = −270,3 °C (least squares −271); 136,6 kPa; 293/283 = 1,035; virhe 128,2 kPa; siirto 121,67 kPa (tolerance ±2 % excludes 404 and 83,8); check-2 −273 °C (theory points −123,15/26,85/176,85 °C); pred-1 ratio 2,00, 327/27 = 12,1, √2 = 1,41; pred-2 50→100. All agree.
- sim.js: v ∝ √T, 2D pressure = momentum per time per wall length, averaged over both axes. For a fixed direction sample this gives exactly N v²/(2A), so p_meas/p_ref = (T/300)/V with only statistical noise. The pressure emerges from counted hits, and the sim's limits (2D, no collisions, equal speeds) are stated in `model`.
- exp-1/exp-2: initial T, V within the slider ranges; the locked variable isolates the varied one; `theta`, `vRel`, `pRel` and `pTheory` are in simState.
- Every choice item has exactly one correct option, and every distractor's feedback names the actual misconception correctly.
- Conditions: thin gas far from condensing for p ∝ T and ⟨E_k⟩ ∝ T (guardrail). Mallin rajat covers liquids/solids and temperature ≠ internal energy, and says motion does not stop at 0 K.
- Causality: more frequent hits (V↓) versus more frequent and harder hits (T↑), consistent across theory, predictions, conclusion and exit ticket.
- Kelvin figure measured: 853 px / 311 px = 2,74 versus 273,15/100 = 2,73, so it is to scale. Extrapolation SVG coordinates are consistent with −270 °C at 120 px.
- Worked example: solved symbolically, 2 significant figures justified by Δp = 37 kPa, extrapolation limit (liquefaction) stated.
- Scope: within FY3 (system, state variables, temperature, kelvin, extrapolation to absolute zero).

## Scores
- 1 Physics and mathematical correctness: 5 — every number reproduces, model conditions are stated where used, sim implements the stated model exactly.
- 6 Experimental reasoning (physics of models and uncertainty): 4 — model values clearly labelled in the sim and check-2, but the worked example's model-generated table is presented as measured (Minor).
- Findings: all four Minor; no A or B.
