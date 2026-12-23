VERDICT: PASS
CONTENT-HASH: 07d1290a93689b79

## Blocking

## Polish
- sim.js:1351 — in reverse beyond −2 V the graph marks "the point is outside the axis" with a violet triangle, while the legend says a violet arrow is the current's direction, and here no current flows — draw the marker in ink or grey.
- lesson.md, "Kynnysjännite ja ominaiskäyrä": "siellä virta on nolla" — the paragraph on directions says "ei käytännössä kulje"; "käytännössä nolla" would match it.
- lesson-answers.py — the comments "koe 3" and "koe 4" are swapped compared with inquiry.json.

## Checked
- Simulation change: only the legend, which now follows the chosen circuit, and two tests for it. Models, solvers, limits and simState keys are unchanged. Run at 1280 and 390 px: 9,40 mA, 1,90 V, 3,10 V, 17,8 mW; reverse 0 mA and −5,00 V; panel 5,67 V, 113 mA, 0,642 W. Arrows run from + to −, and none is drawn in reverse.
- Own solver, koe 1: U_D 1,77…1,94 V, I 0,70…21,4 mA; 3 V → 6 V gives 3,49 → 12,4 mA and 1,85 → 1,91 V. Koe 4: 13,0, 9,40 and 6,44 mA.
- Panel: maximum 0,918 W at 26,8 Ω (27 Ω: 4,98 V, 184 mA); 0,12 W at 300 Ω; U_t 6,00, 5,72 and 5,36 V; η 15,3 %.
- Example 200 Ω, 0,080 W, power balance 0,12 W; virhe 350 Ω, 16 mA; siirto 24,76 W and its three mistake values; tarkistus-3 about 2,5 A, 125 times 20 mA.
- Experiments isolate one parameter each and record keys that simState has.
- Each choice item has exactly one correct option; the wrong options' feedback is right.
- Figures drawn from the page: diode polarity, curves, I_k, U_t, the maximum power point and the 6,0 = 4,0 + 2,0 V bar agree with the model.
- Scope: components, not materials physics; the exponential law stays in the closed model box. The model's limits (leakage, breakdown, ideal source, temperature) are stated.
- Hash the same at the start and the end.
