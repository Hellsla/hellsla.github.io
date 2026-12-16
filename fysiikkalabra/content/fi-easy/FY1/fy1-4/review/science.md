VERDICT: PASS
CONTENT-HASH: 1eb737de74e10c91

## Blocking

## Polish
- inquiry.json ennuste-2, third option — the feedback ends at "≈ 63 g" (point minus 16 g) while the correct option and the model answer say about 61 g — add "eli suunnilleen tyhjän lasin massa (noin 61 g)" so the two numbers do not seem to disagree.
- inquiry.json tarkistus-3 model — "Δx:n kymmenkertaistaminen pienentää suhteellisen epävarmuuden kymmenesosaan" holds only for a fixed reading error — add "kun lukemavirhe pysyy samana".
- inquiry.json koe-1 / sim.js — with dataset 1 the box "Näytä laskettu paras suora" draws the unconstrained least-squares line (k = 0,48 m/s, b = 0,05 m), while the experiment locks b = 0 (best k = 0,49 m/s). A student may read the small difference as an error. One clause in `model` ("laskettu paras suora saa myös vakiotermin vapaasti") would fix it.
- lesson.md pysähdy (interpolation) — "kuormituksen x" has no unit or physical meaning; a concrete quantity with a unit would be clearer.

## Checked
- Recomputed in one script: polyline slopes 0,2/0,8/0,5/0,3/0,5 m/s; d(b = 0) = 0,758/0,379/0,122/0,436 m for k = 0,3/0,4/0,5/0,6, and the slider minimum k = 0,49 m/s, d = 0,119 m. The options' "nelinkertainen/kolminkertainen" hold.
- Dataset 2: d(k = 0,8; b = 0) = 61,3 g; best b = 61,5 g, d = 1,23 g; 3 points above and 3 below. Dataset 3 with b = 80 locked: best k = −1,9 °C/min, d = 5,80 °C; residuals +10/−0,9/−5,7/−6,2/−3,7/+0,9/+7,0, so the ends-above, middle-below pattern is real. The correct option is the only right one.
- Worked example: k = 8,0 °C/min, b = 20 °C, t = 2,5 min (least squares gives 7,85, 20,5 and 2,48); deviations ≤ 0,8 °C, 3 above and 3 below; the condition that heat losses are small is stated.
- Cyclist 15 km/h (mistakes 16,7 and 0,067); plant 20 d (25, 16); hike 7,0 h (8,3, 5,5); exit ticket 1,5 m/s and 2,0 m; pysähdy 2,0 m/s. All correct.
- Figures (scatter, slope, kettle, cyclist): pixel coordinates match the stated data and lines to scale.
- sim.js: the deviations, RMS d and least-squares k, b are correct; the adapter sets aineisto, then k and b (the koe-2 capture shows k = 0,80, b = 0, d = 61,35 g); `simState.d` is present; every initial value is inside its slider range.
- Line through the origin for the cart is justified (pushed off from s = 0 at t = 0); extrapolation assumptions are stated in siirto and tarkistus-2.
- Outlier handling, "yleensä" in the fitting sentence, and slope read from the fitted line all follow the guardrails.
- Distractor feedback in kertaus, virhe, tarkistus-1 and check-c2 is physically correct.
- Scope: graphs and the linear model only, inside FY1.
