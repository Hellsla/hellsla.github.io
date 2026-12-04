VERDICT: FAIL
CONTENT-HASH: 45521987d08eeb5b

Full review, round 3 (fi-easy): unit.md, unit.json, inquiry.json, teacher.md, Sovella s1–s10 with rubrics, solutions.md and answers.py.

## Blocking
1. **A, s8 (task text, c solution, c rubric): the data contradict the stated release time, so the explanation of the 5,5 % error is wrong.** The text says that at $t = 0$ the ball leaves the holder. The data (the shared figure `fy4-2/fall-points`) were made with an initial velocity. A quadratic fit gives $s = 4{,}88\,t^2 + 0{,}126\,t + 0{,}001$ (SI), so $g = 9{,}77\,\text{m/s}^2$ and $v_0 \approx 0{,}13\,\text{m/s}$. The chapter *Kiihtyvyys ja tasaisesti kiihtyvä liike* uses the same points and says that the first frame is just after release, the ball is already moving, and $g \approx 9{,}77$. Here the $(t^2, s)$ line is too steep ($10{,}35$) because the term $v_0 t$ is fitted as part of $t^2$, and the significant intercept ($+0{,}003\ldots{+}0{,}012\,\text{m}$; no line through the origin fits) shows this. The c answer and rubric blame a 5,5 % scale error or a 2,7 % longer frame interval. Neither is in the data, and the real cause is not named or accepted. Fix, for example: say in the text that $t = 0$ is the first frame, taken just after release (as in fy4-2). Make c's leading cause "the ball was already moving at $t = 0$, so $s = \tfrac{1}{2}gt^2$ does not hold exactly; the intercept shows it". Keep scale and frame rate as other possible causes. Do the same in a's intercept criterion and in fi and en, which have the same text.

## Polish
- s8 c (rubric and solution): the interval $10{,}19\ldots 10{,}48\,\text{m/s}^2$ comes from the two extreme lines. The stated result $(10{,}35 \pm 0{,}15)$ gives $10{,}20\ldots 10{,}50$. Use one of them.
- s6 d: "Vaihtelu alle puoli prosenttia". With $V_0 = 1{,}8\,\text{ml}$ the range is 2599–2612 kPa·ml, so the spread is $\pm 0{,}25\,\%$ (a range of $0{,}5\,\%$). That is fine, but "noin" would be safer.

## Checked
- The round-2 Blocking item is fixed. The 1,243 feedback in `tangentti-nopeus` now asks for the tangent's slope. The polish items are fixed too: $T = 0{,}90\,\text{s}$ and "yleensä luotettavaa".
- I recomputed everything in my own script, with my own least-squares fits and feasible-line ranges:
  - s1: 7,294 m/s, 26,26 km/h, Δv 0,123, intervals overlap.
  - s2: 102 ± 2 µm, 79,85 g/m², 783 kg/m³.
  - s3: k 0,918, b 118,65, row 60 is 9,65 g off the line (other residuals ≤ 0,7 g), k from 0,908 to 0,932.
  - s4: 1,0205, 750 g.
  - s5: 0,477, 0,358 m, extremes 0,464 and 0,492, origin fit 0,6341.
  - s6: pV rises on every row, C 2,603 J, $V_0$ 1,77 ml, n 1,06·10⁻³ mol.
  - s7: data match fy5-8/mittaus; 29,98 N/m, 28,83 and 31,27, x-intercepts −0,20 and +0,27 cm, 15,0 ± 0,6 cm.
  - s9: g 9,775, T(1,50 m) 2,46 s.
  - s10: −2,986, 67,5 m (also by trapezoids), $t_\text{stop}$ 7,02 s, −2,92 m/s.
  - The inquiry numbers: −272 °C, 2,7 %, 79 N/m, 1,24, 10 min, 1,5 m/s, 0,48 J, 36 m and 2,0 m/s², 28 kg/m³, and the mistake values.
- Points add up, and practice.py check passes. The scope is FY1 and FY3–FY5.
- The hash was 45521987d08eeb5b at the start and at the end.
