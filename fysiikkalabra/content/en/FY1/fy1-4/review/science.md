VERDICT: PASS
CONTENT-HASH: 31b2333a8dbfd41e

## Blocking

## Polish
- inquiry.json ennuste-2, option "At the first data point" — the feedback extrapolates to about $63\,\text{g}$ while the correct option and experiment 2 give about $61\,\text{g}$. Each figure is right for its own method, but a student may read them as a contradiction — add "(the first point has its own error, so the line from all the points gives about $61\,\text{g}$)".
- inquiry.json tarkistus-3 model — "on the line the errors have already been averaged out" overstates it — write "the fitted line averages out much of the random error".
- inquiry.json tarkistus-3 model — "ten times as large Δx makes the relative uncertainty one tenth" holds only for a fixed reading error — add "for the same reading error".
- inquiry.json simulaatio `model` — "their values are values from the model" is unclear, since the data points are invented example data and are not computed from the line model — write "the data are invented example data; the readings are model values".

## Checked
- One Python script recomputed every number. DS1: the segment slopes are 0.2/0.8/0.5/0.3/0.5. The best line through the origin has k = 0.49, d = 0.119. d(0.3) = 0.758, d(0.4) = 0.379, d(0.6) = 0.436. The one-point ratios are 0.60/0.40/0.533. All match the text.
- DS2: d(k = 0.8, b = 0) = 61.35 g, which the sim capture also shows. The best b at k = 0.8 is 61.3 g with d = 1.22 g. The first-point extrapolation gives 62.5 g.
- DS3: with b = 80 locked, the best k is −1.90 and d = 5.80 °C (least squares: d = 5.79). The residuals are +10/−1/−6/−6/−4/+1/+7, so above at the ends and below in the middle, as the text says. The T range is 60 °C. The capture's d = 17.2 °C at k = −1 is correct.
- Worked example: the line through A and B gives T = 8.0t + 20, so t = 2.5 min. Least squares gives 7.85 °C/min and 20.5 °C (2.48 min). Residuals are at most 0.8 °C, three above and three below. The condition that heat losses are small is stated.
- Numeric tasks: kuvaajasta 15 km/h (mistakes 16.7 and 0.067), siirto 20 days (mistakes 25 and 16) and tarkistus-2 7.0 h (mistakes 8.3 and 5.5) are all right. Each solution is solved symbolically first, and the extrapolation is flagged. The exit ticket (1.5 m/s, 2.0 m) and the pysähdy slope (2.0 m/s) are right.
- Figures marked "to scale" were checked from their pixel coordinates: scatter slope 0.50 with 3 points above and 3 below, slope figure P₁ (2, 2) and P₂ (8, 5) with b = 1, kettle 8.0 °C/min with the 2.5 min mark, cyclist b = 5 km with P₁ (1, 20) and P₂ (3, 50).
- sim.js implements the stated model: residuals, RMS d and least squares with an intercept, as in `calc`. Each experiment's initial values lie inside the slider ranges, locking isolates the varied parameter, and simState gives `d`.
- Choice items: exactly one option is correct in each, and every distractor's feedback is right.
- Guardrails: "do not usually", the outlier handling, the physical reason for the line through the origin (the push-off at s = 0, t = 0), interpolation vs extrapolation, and the slope read from two distant points on the line are all as required.
- Scope: within FY1 (graphical and linear model, s = vt).
