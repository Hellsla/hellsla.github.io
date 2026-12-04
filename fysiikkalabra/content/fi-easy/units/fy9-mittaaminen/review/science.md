VERDICT: PASS
CONTENT-HASH: 3a46eadef1e940ca

Full review, round 4 (fi-easy): unit.md, unit.json, inquiry.json, teacher.md, Sovella s1–s10 with rubrics, solutions.md and answers.py. Change since round 3: s8 (text, a, c, hints, rubric), s6 d wording, answers.py quadratic fit.

## Blocking
None.

## Polish
- s8 c (solution and conclusion criterion): the interval $10{,}19\ldots 10{,}48\,\text{m/s}^2$ (extreme lines) still differs a little from the stated $(10{,}35 \pm 0{,}15)$, which gives $10{,}20\ldots 10{,}50$. Carried from round 3; use one of them.
- s8 b, *Hyväksytään myös*: a student who reads the new task text and fits $s(t)$ with a second-degree polynomial gets $g \approx 9{,}77\,\text{m/s}^2$. The part asks for the value from the graph, so 10,35 is right, but a note that the quadratic value is accepted with that reasoning (or is credited in c) would avoid a dispute.
- s8 a model answer: "vakiotermi ei vaikuta kulmakertoimeen" is true of the fitting procedure; since c now says the intercept and the too-steep slope come from the same cause, "the intercept is allowed for in the fit" would read more consistently.

## Checked
- Round-3 Blocking item fixed. The task text now says $t = 0$ is the first frame just after release and the ball already moves (as in the chapter *Kiihtyvyys ja tasaisesti kiihtyvä liike*). a's reasoning and its criterion are "likimain" with a stated condition (small $v_0$), which is a correct B-type condition. c names the initial velocity as the leading cause, explains the mechanism ($v_0\sqrt{t^2}$ makes the $(t^2, s)$ points concave, so the fitted line is too steep), and keeps scale and frame interval as other possible causes; the rubric and the improvements follow it.
- Recomputed in my own script: quadratic fit $s = 4{,}884\,t^2 + 0{,}1257\,t + 0{,}0013$, so $g = 9{,}77\,\text{m/s}^2$, $v_0 = 0{,}13\,\text{m/s}$, $0{,}43\,\%$ from 9,81 (text "noin 0,4 %": fine). Linear fit on $t^2$: slope 5,175, intercept 0,0100 m, $g = 10{,}35$; residuals −0,008…+0,006 m with the concave pattern (negative at both ends). A noise-free $s = 4{,}88\,t^2 + 0{,}126\,t$ fitted on $t^2$ gives $g = 10{,}34$, so "alkunopeus riittää selittämään koko eron" is true. $v_0 = 0{,}13\,\text{m/s}$ means about 13 ms after release, about 1 mm fallen, consistent with $s(0) = 0{,}002\,\text{m}$. Frame interval 0,0514 s and 2,7 % unchanged and correct.
- s6 d: $p(V + 1{,}8\,\text{ml})$ runs 2599–2612 kPa·ml, a range of 0,50 %; "noin puoli prosenttia" is right.
- answers.py prints the new keys (c2 4,884, v0 0,126, s0 0,0013, g 9,77, rel 0,4) matching the solution. The other tasks' numbers re-run unchanged from round 3 (s1 7,294 m/s; s2 102 µm, 783 kg/m³; s3 0,918, row 60 off by 9,65 g; s5 0,477; s6 2603, −1,77 ml, 1,06·10⁻³ mol; s9 9,775, 2,46 s; s10 −2,986, 67,5 m).
- Scope FY1, FY3–FY5; practice.py check OK; points add up.
- Hash 3a46eadef1e940ca at the start and at the end.
