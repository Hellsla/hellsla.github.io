VERDICT: PASS
CONTENT-HASH: 68c17b52afd1e4c5

## Blocking

## Polish
- inquiry.json ennuste-2, third option's feedback — it extrapolates from the first raw point and gets "noin 63 g", but the correct option, Koe 2 and the model answer all say about 61 g (the least-squares line gives 62,3 g; with k = 0,80 locked the best b is 61,5 g). The point of the feedback still holds, but a student who compares the numbers sees two intercepts — say "noin 62–63 g, lähellä tyhjän lasin massaa" or note that the first point has its own random error.
- inquiry.json tarkistus-3 model — "Δx:n kymmenkertaistaminen pienentää suhteellista epävarmuutta kymmenesosaan" holds only when the reading error stays the same size. Add "kun lukemavirhe pysyy samana".

## Checked
- One script recomputed every number: Koe 1/ennuste-1 d values 0,122 / 0,436 / 0,379 / 0,758 m (best k with b = 0 is 0,49 m/s); the segment slopes 0,2…0,5; s/t 0,60 / 0,40 / 0,53; Koe 2 d(b = 0) = 61,3 g, minimum 1,2 g at b ≈ 61,5 g; Koe 3 minimum 5,80 °C at k = −1,90 with b = 80 (least-squares 5,79), residuals +10 / − / − / − / − / + / +7, so the pattern claim holds.
- Worked example: k = 8,0 °C/min, b = 20 °C, t = 2,5 min, solved symbolically first; the points' greatest deviation is 0,8 °C; 3 points above, 3 below; constant power and small losses stated (guardrail on heating).
- Interpret 15 km/h (mistakes 16,7 and 0,067), siirto 20 vrk (25, 16), tarkistus-2 7,0 h (8,3, 5,5), exit ticket 1,5 m/s and 2,0 m, pysähdy 2,0 m/s: all right.
- Figures recomputed from SVG coordinates: the scatter plot (points match dataset 1, line 0,5 t, 3 points above and 3 below), the slope figure (k = 0,5, b = 1, P₁ (2, 2), P₂ (8, 5)), the kettle figure (all six points, the line, 2,5 min) and the cyclist figure (b = 5 km, P₁ (1, 20), P₂ (3, 50)) are to scale as their captions say; the four option figures match their texts.
- sim.js: RMS deviation and the least-squares fit are right; datasets match the inquiry; simState gives d at every experiment's initial values; the locked parameters isolate k or b; the model box states the example data, error in y only and the curved dataset 3.
- Every choice item has exactly one correct option; the distractors' feedback is right.
- Origin line justified physically (start from s = 0 at t = 0); extrapolation flagged as an estimate in theory, siirto and tarkistus-2; outlier handling follows the guardrail.
- Scope: graphs and the linear model only; the least-squares formula is confined to the calc box and marked as not required.
