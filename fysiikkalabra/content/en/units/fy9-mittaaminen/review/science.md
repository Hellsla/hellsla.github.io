VERDICT: PASS
CONTENT-HASH: 059fa9d5cce35da7

Full review, round 3 (work queue 44.3 a): en unit (unit.md, inquiry.json, teacher.md) together with the Sovella task set s1–s10. The changes since aa8a202468d79f74 were judged, and every number was recomputed again.

## Blocking
None.

## Polish
1. s2 c, reasonableness: a $2\,\%$ relative uncertainty of $783\,\text{kg/m}^3$ is about $\pm 16\,\text{kg/m}^3$. "About $\pm 20$" is a coarse rounding. It is harmless, but "about $\pm 15\,\text{kg/m}^3$" would match the stated $2\,\%$.
2. s9 a: the solution table and the rubric now give $T = 0.90\,\text{s}$ and $T^2 = 0.81\,\text{s}^2$, which is correct. The round-2 polish item is fixed.

## Checked
- I wrote my own numpy script (least squares and a brute-force search for the limiting lines through the error bars) and compared it with answers.py and the solutions. Everything agrees:
  - s1: $7.29\,\text{m/s}$, $26.3\,\text{km/h}$, $\Delta v = 0.123$
  - s2: $102\,\mu\text{m}$, $79.8\,\text{g/m}^2$, $783\,\text{kg/m}^3$
  - s3: $0.918$/$118.65$ (read $0.919$/$118.6$), limits $0.9085$–$0.932$; with row 60 the slope is unchanged and $b$ is $119.7$
  - s4: $1.0205$, $750\,\text{g}$
  - s5: $0.477$/$0.358$, limits $0.464$–$0.4915$; keeping the point leaves the slope unchanged
  - s6: $pV$ rises monotonically by $8.1\,\%$, $C = 2.603\,\text{J}$, $V_0 = 1.77\,\text{ml}$, $n = 1.06 \cdot 10^{-3}\,\text{mol}$, $p(V+V_0)$ varies by under $0.5\,\%$
  - s7: $30.0\,\text{N/m}$, limits $28.83$/$31.27$, $x$ intercepts $-0.20$/$+0.27\,\text{cm}$, $15.0 \pm 0.6\,\text{cm}$
  - s8: slope $5.175$, $s_0 = 0.010\,\text{m}$, maximum residual $0.008\,\text{m}$, limits $5.094$–$5.2415$, intercept range $+0.003$…$+0.012\,\text{m}$, no line through the origin fits; $5.5\,\%$, frame interval $0.0514\,\text{s}$
  - s9: $k = 4.039$, $g = 9.78$, $T(1.50\,\text{m}) = 2.46\,\text{s}$
  - s10: $-2.99\,\text{m/s}^2$, trapezium area $67.5\,\text{m}$, stop at $7.02\,\text{s}$, $-2.9\,\text{m/s}$ at $8\,\text{s}$
- Physics and the direction of each error are correct:
  - s1 d: start and stop delays
  - s6 d: fast compression raises the product and a leak lowers it
  - s8 c: air resistance cannot explain a $g$ that is too large; a longer real frame interval gives a $g$ that is too large
  - s9 c: a large amplitude makes $g$ come out too small
  - s10 c: extrapolating past the stop is invalid
- Rubrics: every criterion asks only what the task gives and what the solution shows. `practice.py check` OK, 140 points.
- Diff since round 2:
  - "Interpolation is usually reliable" is a correct qualification.
  - $1.0\,\text{m/s}$ is unchanged in value.
  - Lift feedback: $870/7.0 = 124.3\,\text{cm/s}$ is indeed a tangent point's height over its time, and the new wording is correct.
  - Spring hint and solution: $\Delta x = 0.080\,\text{m}$ and $W = 0.48\,\text{J}$ are correct.
  - teacher.md "slope of a straight line" matches s10 a.
- Inquiry numeric answers recomputed: $2.7\,\%$, $79\,\text{N/m}$, $1.24\,\text{m/s}^2$, $10.0\,\text{min}$, $1.5\,\text{m/s}$, $0.48\,\text{J}$, $28\,\text{kg/m}^3$.
- Unit text: the formulas, the linearisations and their conditions (from rest, $t$ from the start; constant $n$ and $T$), the rounding rules and the worked example ($1.0\,\text{m/s}$, area $2.25\,\text{m}$) are correct.
- Scope: earlier-course content only.
- The content hash was the same at the start and at the end.
