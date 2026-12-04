VERDICT: FAIL
CONTENT-HASH: 7f5e97ae5d1fe1e5

Full review, round 4: unit.md, unit.json, inquiry.json, teacher.md, Sovella s1–s10 with rubrics, solutions.md and answers.py. Since round 3 (PASS a2f518cd9bdface3), s8 (initial speed) and s6 d have changed.

## Blocking
1. **B, s8 a (rubric criterion 5 and the model answer's intercept paragraph): the intercept is called small and harmless, but c now names it as the sign of the error.** The a criterion gives a point for "Se on pieni … Koska suoraa ei ole pakotettu origon kautta, vakiotermi ei vaikuta kulmakertoimeen". The model answer says the same. That holds only for a constant offset in $s$, and this offset is not constant. Fitting a line to the quadratic fit $4{,}884\,t^2 + 0{,}126\,t + 0{,}0013$ gives exactly the line from the data: slope $5{,}175\,\text{m/s}^2$ and intercept $0{,}0100\,\text{m}$. So the whole intercept and the whole 5,5 % excess in the slope come from $v_0 t$. The same criterion also says that no line through the origin fits ($+0{,}003\ldots{+}0{,}012\,\text{m}$), so the intercept is significant, not "pieni". c then says "Suoran vakiotermi … kuuluu samaan ilmiöön". The round-3 fi-easy report asked for this criterion to change along with c, but only c changed. Fix (fi, en, fi-easy): give the point for noting that the intercept is about $+0{,}01\,\text{m}$, that no line through the origin fits within $\pm 0{,}01\,\text{m}$, and so $s$ is not exactly proportional to $t^2$ (cause: c). Remove "pieni" and "ei vaikuta kulmakertoimeen".

## Polish
- s8 c (criterion 1 and the solution): the interval $10{,}19\ldots 10{,}48$ (from the extreme lines) and the stated $(10{,}35 \pm 0{,}15)$, which gives $10{,}20\ldots 10{,}50$, still differ. Use one of them.
- s8 b, Hyväksytään myös: the text now says that the ball is already moving. A student who justifies a quadratic $s(t)$ fit ($g \approx 9{,}77\,\text{m/s}^2$) could be credited in b or c.

## Checked
- The round-3 fix is correct. In my quadratic fit, $c_2 = 4{,}884$, $v_0 = 0{,}126\,\text{m/s}$, $s_0 = 0{,}0013\,\text{m}$, $g = 9{,}77\,\text{m/s}^2$ (0,43 %). That is consistent with release just before $t = 0$: $v_0^2/2g \approx 0{,}8\,\text{mm}$. $s$ against $t^2$ is concave, so the fitted line is too steep, and the sign is right. Air resistance is correctly ruled out. The task text and hints are consistent with the data.
- s6 d: with $V_0 = 1{,}8\,\text{ml}$, $p(V+V_0)$ runs from 2599 to 2612 kPa·ml, a spread of 0,50 % of the mean, so "noin puolen prosentin" is right.
- Recomputed independently with numpy and compared with answers.py:
  - s1: 7,294 m/s, 26,26 km/h, Δv 0,123.
  - s2: 102 µm, 79,85 g/m², 783 kg/m³.
  - s3: k 0,9183, b 118,65, row 60 is 9,65 g off the line, 1496 g at 1,50 l.
  - s5: 0,477 m/s, 0,358 m, origin fit 0,6341.
  - s6: $pV$ 2269 and 2454, C 2,603 J, $V_0$ 1,77 ml, $n = 1{,}06 \cdot 10^{-3}\,\text{mol}$.
  - s7: 29,98 N/m, 15,0 cm.
  - s8: slope 5,175, extreme lines 5,094 and 5,2415, intercepts 0,0033 to 0,012, largest residual 0,0080 m, read slope 5,177.
  - s9: g 9,775, 2,46 s.
  - s10: −2,986 m/s², 67,5 m, −2,94 m/s.
  - All agree.
- Unit texts and inquiry: unchanged since round 3, where they passed.
- The points add up, and practice.py check passes. The scope is FY1 and FY3–FY5.
- `units.py hash` gave 7f5e97ae5d1fe1e5 at the start and at the end.
