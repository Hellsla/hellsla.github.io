VERDICT: PASS
CONTENT-HASH: c192882451053381

## Blocking

## Polish
- exercises.json:211 (fy1-6-L1-10, option $10^{-1}$) — "This would need a speed of $v = t/g$" mixes a consequence with a formula. $t/g$ has unit s³/m, not m/s. — "The error: $t$ divided by $g$, $2.0 : 9.81 \approx 0.2$; besides, the unit would not be m/s."

## Checked
- Recomputed all 19 numeric answers in one script against answers.py and exercises.json. All agree: L2-05 9.74 (fit), L2-06 0.201 s, L2-07 9.82, L3-04 62.0 %, L3-05 0.15 s and the rest. The tolerances fit.
- L1-10: $v = gt = 19.62\,\text{m/s}$, mantissa 1.96, so $10^{1}$. This is the one correct option. R1 holds. R2: 19.1…20.5 m/s is $10^{1}$ at both ends. answers.py asserts this and runs.
- L1-10 distractors: $t/g = 0.20$ gives $10^{-1}$; $g$ dropped gives 2.0, so $10^{0}$; 1962 cm/s read as m/s gives $10^{3}$ = 3600 km/h > 343 m/s. Each names its error and its number is right.
- The round 1 polish is fixed: the solution no longer gives a fall height ($s = \tfrac12 gt^2$ is outside FY1).
- The model's conditions are stated in the tasks: from rest, air resistance ignored, or a vacuum or the Moon.
- L3-04: the filter paper deviates 5 % at 0.10 s, and the levelling off is described without forces, which is a fair simplification for FY1.
- L2-07: the mid-blocking speed equals the mean speed under uniform acceleration. The clock offset cancels in Δt. The check (0.204 s, 0.459 s) is right.
- $g = 9.81\,\text{m/s}^2$, Moon 1.62 (1.622 MAFY), Mars 3.71.
- The options fit 360 px.
- Hash with --exercises --lang en at the start and the end: c192882451053381.
