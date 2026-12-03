VERDICT: PASS
CONTENT-HASH: 93390456432de3c2

## Blocking

## Polish
- content/fi/FY1/fy1-4/lesson.md:235 — the second pysähdy says "Jännitettä mitattiin välillä $x = 2\ldots 10$", so it is unclear whether voltage is $x$ or $y$, and the range has no unit. (Minor; the interpolation/extrapolation point itself is right.) — fix: "Suure $x$ mitattiin välillä …" or name the quantity on each axis.
- content/fi/FY1/fy1-4/inquiry.json:105 (and the sim readout) — $d$ is called "keskimääräinen poikkeama", but it is the RMS deviation. The Laskennan selitys box defines it correctly, so this is C, not a wrong picture. (Minor) — fix (optional): "neliöllinen keskipoikkeama" on first use.
- content/fi/FY1/fy1-4/inquiry.json:456 — the tarkistus-3 model answer says "kulmakertoimen suhteellinen virhe pienenee". Under the guardrail's terms this is an uncertainty, not an error. (Minor) — fix: "suhteellinen epävarmuus".

## Checked
- I recomputed everything in one script: the kettle example (by eye $k = 8{,}0$ °C/min, $t = 2{,}5$ min; least squares 7,85 and 2,48; largest deviation 0,8 °C, matching "noin yhden asteen"), both pysähdy items, the exit ticket, the interpret task (15 km/h and the mistakes 16,7 and 0,067), siirto (20 vrk; mistakes 25 and 16) and tarkistus-2 (7,0 h; 8,3 h and 5,5 h).
- Prediction and experiment numbers: cart with $b=0$, $d$ = 0,758 / 0,122 / 0,436 m at $k$ = 0,3 / 0,5 / 0,6, best $k$ = 0,49; liquid $d$ = 61,3 g at $b=0$, best $b$ = 61,3 g with $d$ = 1,2 g (the sim capture shows 61,35 g); coffee with $b$ = 80 locked, smallest $d$ = 5,80 °C, residuals + at the ends and − in the middle. The single-point values, the segment slopes and "≈ 63 g" all agree.
- Exactly one correct option in kertaus, ennuste-1, ennuste-2, koe-3, virhe, tarkistus-1 and check-c2, and each distractor's feedback is right.
- Experiments: each one locks the data set and one parameter and varies only the other. The initial values lie inside the slider ranges, and simState gives `d` (koe-2 capture checked).
- sim.js uses the right residual, RMS and least-squares formulas. The model box says the data are example data, the $x$ values are exact and set 3 is curved.
- The figures are to scale: scatter (slope 0,5, three points above the line and three below), slope (P₁ (2,2), P₂ (8,5), $b$ = 1), kettle (the line, A/B and 2,5 min) and the interpret graph.
- Guardrails: "yleensä" in the fit sentence; outliers are investigated, not dropped; the slope is read from the fitted line; extrapolation is flagged; the origin line is justified by the push from $s = 0$; constant power and small heat losses are stated in the example.
- Scope: within FY1 (graphical and linear model). Least squares is shown only as optional explanation.

## Scores
- 1 Physics and mathematical correctness: **5**. Every number reproduces, the model conditions are stated and only Minor wording points remain.
- 6 Experimental reasoning (physics): **5**. Example data are labelled as model values; deviation patterns separate a curved dependence from random error; extrapolation limits are stated.

Findings: 3 Minor (no A or B).
