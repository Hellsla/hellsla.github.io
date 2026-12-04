VERDICT: PASS
CONTENT-HASH: e96f0567727860ed

Full review, round 5 (fi-easy): unit.md, unit.json, inquiry.json, teacher.md, Sovella s1–s10 with rubrics, solutions.md and answers.py. Since round 4 (PASS 3a46eadef1e940ca) only s8 has changed: a criterion 5 and the model answer's intercept paragraph, c's interval and ratio, b's *Hyväksytään myös*, one pair of quotation marks.

## Blocking
None.

## Polish
- s8 b, *Hyväksytään myös*: a student who uses the accepted quadratic fit ($g \approx 9{,}77\,\text{m/s}^2$) cannot meet the uncertainty criterion as written (extreme lines on $(t^2, s)$). A line saying how the uncertainty is credited then (spread of the fit, or a justified statement that one fit does not give it) would avoid a dispute.
- answers.py still prints `s8-c-times` 3,67 (from $\Delta g = 0{,}147$); the text now says $0{,}54 : 0{,}15 \approx 3{,}6$. Both are right for their inputs; aligning the key would keep answers.py the source of the printed number.

## Checked
- Round-4 Polish items are fixed. a criterion 5 and the model answer no longer call the intercept small or say it does not affect the slope; they say it is about $+0{,}01\,\text{m}$, no line through the origin fits within $\pm 0{,}01\,\text{m}$, so $s$ is not exactly proportional to $t^2$, cause in c. This matches c ("vakiotermi kuuluu samaan ilmiöön"). c and its conclusion criterion now use one interval $10{,}20\ldots 10{,}50$ $= 10{,}35 \pm 0{,}15$; the ratio $0{,}54 : 0{,}15 = 3{,}6$ ("yli kolme kertaa": right).
- s8 recomputed in my own script from the task table: linear fit on $t^2$ slope $5{,}1750$, intercept $0{,}0100\,\text{m}$, largest residual $0{,}0080\,\text{m}$; all lines through every $\pm 0{,}01\,\text{m}$ bar (grid search): slopes $5{,}094\ldots 5{,}2415$ ($g$ $10{,}19\ldots 10{,}48$), intercepts $+0{,}0033\ldots{+}0{,}0120\,\text{m}$; best line through the origin misses a point by $0{,}0122\,\text{m}$, so "mikään origon kautta kulkeva suora ei sovi" is true. Read points: $0{,}673/0{,}130 = 5{,}177$; the line gives $0{,}1135$ and $0{,}7862\,\text{m}$ at the circled $t^2$. Quadratic fit $4{,}884\,t^2 + 0{,}1257\,t + 0{,}0013$: $g = 9{,}77$, $0{,}43\,\%$ below 9,81. $5{,}50\,\%$; $\sqrt{10{,}35/9{,}81} = 1{,}0272$, $0{,}0514\,\text{s}$; check $\tfrac12 \cdot 10{,}35 \cdot 0{,}16 = 0{,}828\,\text{m}$. All agree with the solution, rubric and answers.py.
- Physics of s8: the $v_0 t$ term makes $(t^2, s)$ concave, so the fitted slope is too steep and the intercept positive; air resistance would lower $g$; scale and frame-interval errors are stated in the right direction. "Likimain" in a with the stated small-$v_0$ condition is a correct B-type condition.
- Other tasks re-run unchanged: s1 7,294 m/s, 26,26 km/h; s2 102 µm, 783 kg/m³; s3 0,9183 g/ml, 118,65 g, row 60 off by 9,65 g; s5 0,477 m/s, 0,358 m; s6 2,603 J, $V_0$ 1,77 ml, $n = 1{,}06 \cdot 10^{-3}$ mol; s9 9,775 m/s², 2,46 s; s10 −2,986 m/s², 67,5 m. Agree with answers.py and the solutions.
- Unit texts, inquiry and teacher.md unchanged since round 4 (git diff); passed then.
- practice.py check OK, points add up; scope FY1, FY3–FY5.
- `units.py hash fy9-mittaaminen --lang fi-easy` e96f0567727860ed at the start and at the end.
