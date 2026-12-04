VERDICT: PASS
CONTENT-HASH: e9b7168c14a6f2c9

Full review, round 5 (work queue 44.3 a): en unit (unit.md, unit.json, inquiry.json, teacher.md) together with the Sovella task set s1–s10. Since my round-4 PASS (3c83167fcb698441) only commit 4367347ae3 changed: s8 a (intercept criterion and model answer), s8 c (uncertainty range) and s8 Hyväksytään myös.

## Blocking
None.

## Polish
1. s8 c: "$0.54 : 0.15 \approx 3.6$" uses the rounded $\Delta g$; with the unrounded $0.147$ it is $3.7$. Both are right for the stated numbers, and "more than three times" holds either way.
2. s2 c (carried over): "about $\pm 20\,\text{kg/m}^3$" is a coarse rounding of $15\,\text{kg/m}^3$.

## Checked
- The fi round-4 blocking item (B, s8 a) is fixed in en. The criterion now gives the point for an intercept of about $+0.01\,\text{m}$ and for noting that no line through the origin fits within $\pm 0.01\,\text{m}$, so $s$ is not exactly proportional to $t^2$ (cause: c). "Small" and "does not affect the slope" are gone from the criterion and the model answer. No other en text repeats them; the only "constant term is small" left is a wrong option in inquiry.json, as it should be.
- My own numpy script (independent of answers.py), s8:
  - Linear $(t^2, s)$ fit: slope $5.175$, intercept $0.0100\,\text{m}$, $g = 10.35\,\text{m/s}^2$, largest residual $0.0080\,\text{m}$.
  - Extreme lines through every $\pm 0.01\,\text{m}$ bar: slopes $5.094$ and $5.2415$, so $g$ is between $10.19$ and $10.48$ and $\Delta g = 0.147$.
  - Intercepts of the feasible lines: $+0.0033\ldots{+}0.012\,\text{m}$, and no line through the origin is feasible. This confirms the new criterion.
  - Read points $(0.020;\ 0.113)$ and $(0.150;\ 0.786)$ lie on the fit. Slope $5.177$.
  - Quadratic $s(t)$: $4.884\,t^2 + 0.1257\,t + 0.0013$, so $g = 9.77\,\text{m/s}^2$ (0.4 %).
  - Time scale $\sqrt{10.35/9.81} = 1.027$.
- The range $10.20\ldots 10.50$ now follows from the stated $(10.35 \pm 0.15)\,\text{m/s}^2$, the same in c's solution and its rubric. $9.81$ is outside both ranges.
- Accepting a justified quadratic fit in b is physically correct: it is the better model for the stated initial speed.
- s8 points: a 5, b 5, c 4.
- Rest of the set recomputed with the same script, and all values agree with answers.py and the solutions:
  - s1: 7.294 m/s, 26.26 km/h, $\Delta v$ 0.123.
  - s2: 102 µm, 79.85 g/m², 783 kg/m³.
  - s3: k 0.9183, b 118.65, row 60 is 9.65 g off the line, 1.38 kg.
  - s5: 0.477 m/s, 0.358 m, origin fit 0.634.
  - s6: $pV$ 2269 and 2454, C 2.603 J, $V_0$ 1.77 ml, $n = 1.06 \cdot 10^{-3}\,\text{mol}$, spread of $p(V+V_0)$ 0.50 %.
  - s7: 29.98 N/m, 15.0 cm.
  - s9: 9.775 m/s², 2.46 s.
  - s10: −2.986 m/s², 67.5 m, −2.94 m/s.
- Unit texts and inquiry: unchanged since round 4.
- `practice.py check`: OK in all three languages, 140 points.
- Scope: FY1 and FY3–FY5 only.
- `units.py hash fy9-mittaaminen --lang en` gave e9b7168c14a6f2c9 at the start and at the end.
