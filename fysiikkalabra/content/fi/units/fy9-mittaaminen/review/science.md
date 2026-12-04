VERDICT: PASS
CONTENT-HASH: 41028175406a58f6

Round 5 was a full review. It covered unit.md, unit.json, inquiry.json, teacher.md, Sovella s1–s10 with their rubrics, solutions.md and answers.py. Since round 4 (FAIL 7f5e97ae5d1fe1e5), only s8 has changed (tasks.json and solutions.md).

## Blocking
None.

## Polish
- s8 b, Hyväksytään myös: if a student uses the accepted quadratic fit ($g \approx 9{,}77\,\text{m/s}^2$), the uncertainty criterion still expects extreme lines on $(t^2, s)$. A student who used the quadratic fit could instead estimate the uncertainty from the spread of repeated fits or say that it cannot be read from one fit.

## Checked
- Round-4 Blocking item (s8 a, criterion 5 and the model answer) is fixed. The words "pieni" and "ei vaikuta kulmakertoimeen" are gone. The text now says the intercept is about $+0{,}01\,\text{m}$, that no line through the origin fits within $\pm 0{,}01\,\text{m}$, and that $s$ is therefore not exactly proportional to $t^2$, with the cause pointed to c. This matches c ("vakiotermi kuuluu samaan ilmiöön").
- Round-4 Polish items are fixed. c now uses one interval, $10{,}20\ldots 10{,}50$, which equals $10{,}35 \pm 0{,}15$, and the ratio is $0{,}54 : 0{,}15 = 3{,}6$. b's Hyväksytään myös now credits a justified quadratic fit.
- s8 recomputed independently with numpy:
  - Linear fit on $t^2$: slope $5{,}175\,\text{m/s}^2$, intercept $0{,}0100\,\text{m}$, largest residual $0{,}0080\,\text{m}$.
  - Feasible lines through every $\pm 0{,}01\,\text{m}$ bar: slopes $5{,}094\ldots 5{,}2416$, giving $g$ from $10{,}19$ to $10{,}48$; intercepts $+0{,}0033\ldots{+}0{,}012\,\text{m}$.
  - Lines through the origin: none is feasible. The best origin fit misses a point by $0{,}0123\,\text{m}$, so the statement is true.
  - Quadratic fit: $4{,}884\,t^2 + 0{,}1257\,t + 0{,}0013$, which gives $g = 9{,}77\,\text{m/s}^2$ (0,43 %).
  - Values read from the line: $0{,}673/0{,}130 = 5{,}177$; at $0{,}020$ and $0{,}150\,\text{s}^2$ the line gives $0{,}1135$ and $0{,}7862\,\text{m}$.
  - Comparison: the difference is 5,50 %, and $\sqrt{10{,}35/9{,}81} = 1{,}027$.
  - All of these agree with the solution and answers.py.
- The physics is right. The $v_0 t$ term makes the $(t^2, s)$ points concave. That makes the fitted slope too steep and the intercept positive, and air resistance would act in the opposite direction. The direction of each cause is stated correctly.
- Other tasks recomputed independently; all agree with answers.py and the solutions:
  - s1: 7,294 m/s, 26,26 km/h, Δv 0,123.
  - s2: 102 µm, 79,85 g/m², 783 kg/m³.
  - s3: 0,9183 g/ml, 118,65 g, row 60 is 9,65 g off, 1,38 kg.
  - s5: 0,477 m/s, 0,358 m.
  - s6: 2,603 J, $V_0$ 1,77 ml, $n = 1{,}06 \cdot 10^{-3}$ mol; $p(V+V_0)$ spread 0,50 %.
  - s7: 29,98 N/m, 15,0 cm.
  - s9: 9,775 m/s², 2,46 s.
  - s10: −2,986 m/s², 67,5 m, $t \approx 7{,}0$ s, −2,9 m/s.
- The points add up: practice.py check is OK for fi, en and fi-easy (140 points). Scope is FY1 and FY3–FY5.
- The unit texts and inquiry have not changed since round 3, where they passed.
- `units.py hash` gave 41028175406a58f6 at the start and at the end.
