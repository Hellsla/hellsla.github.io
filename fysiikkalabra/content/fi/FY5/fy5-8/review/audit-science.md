VERDICT: PASS
CONTENT-HASH: b2a62e4c8445f2f5

## Blocking

## Polish
- lesson.md:222 and lesson.md:226 — Minor (C, no wrong picture): $x$ is named "jousen venymä tai puristuma lepopituudesta", but the next sentences use it as a signed coordinate ($x < 0$ when compressed). A reader could take a compression as a positive $x$ and get the sign of $F$ wrong. — Name $x$ as the position, i.e. stretch ($x > 0$) or compression ($x < 0$) from the rest length, as the Ydinajatus already does.

## Checked
- One script recomputes every lesson-answers.py number with its own formulas, and all of them agree. Worked example: $k = mg/x = 392{,}4\,\text{N/m}$ and $E_\text{p} = 0{,}1766\,\text{J}$, the same as the triangle check $\tfrac12 F_\text{v}x$. The answer has 2 significant figures because the 3,0 cm reading limits it. Pysähdy: $0{,}90\,\text{J}$. Kulmakerroin: $40\,\text{N/m}$.
- Siirto: $v = x\sqrt{k/m} = 3{,}354\,\text{m/s}$. The three mistake values (4,743; 0,1061; 335,4) are what the named errors give. $E_\text{p} = 0{,}45\,\text{J}$ and $12\,\text{km/h}$ are both plausible. Check 2 gives $+10\,\text{N}$, check 3 gives $0{,}15\,\text{m}$ with $N \approx 59\,\text{N}$, and the exit ticket gives $1{,}0\,\text{J}$.
- Mittaus: the least-squares fit through the origin gives $29{,}95\,\text{N/m}$. The answer of 30 lies within tolerance 0,07, the line passing through the origin has a physical reason, the slope is read from the fitted line, and the data are labelled as invented example data. The mistake value 3,06 equals 0,300/0,098.
- Figures checked from pixel coordinates. Kulmakerroin: the plotted points sit 0,8–0,15 N off a line of slope 39,9 N/m, and the triangle is at (0,025; 1,0) and (0,100; 4,0). Pinta-ala: $x$, $2x$, $kx$ and $2kx$ are to scale, so $4E_\text{p}$ is right. Suunta: equal arrows pointing towards equilibrium, one a pull and one a push. Esimerkki: $F = G$. Mittaus: these are the table's points.
- Force diagrams. Esimerkki shows Maa and jousi only, with N3 used for $F_\text{v}$. Virhe: the only error in the figure is $\overline{F}_2$, the third-law partner of $\overline{F}_1$, and every distractor's feedback is right. Malli-laatikko: four forces, with $F = F_\mu$ at constant velocity.
- sim.js implements $F=-kx$, $F_\text{k}=kx$, $F_\text{v}=kx$ and $E_\text{p}=\tfrac12kx^2$, and the arrows are a pull or push on the correct face. The limits are stated: no friction, the law holds over the whole range, $k$ hidden. simState gives F, Fk, Fv and Ep.
- Experiments: exp-1 and exp-2 lock the spring (B) and vary $x$. exp-3 locks $x = 0{,}10$ and varies the spring. The readouts give the values the feedback quotes (0,063 J from toFixed(3) of 0,0625; 8,0 N gives 80 N/m).
- Predictions 1–3, kertaus, check-1: each has exactly one correct option, and every distractor's feedback names the actual reason.
- Conditions are stated where used: the linear law only "kun ei venytetä liikaa"; rest length is the equilibrium only for a horizontal spring; the hanging weight equals $mg$ only at rest; massless plunger, no friction.
- The text stays within FY5 scope: harmonic force and its potential energy, and the period is left to the next chapter.

## Scores
- 1 Physics and mathematical correctness: 5. Every number reproduces, models and conditions are stated where used, and the figures are to scale. The one sign-wording item is Minor.
- 6 (physics of experimental reasoning): 4. The slope is read from a fitted line, the line through the origin is justified, data are labelled as example or model values, and the controlled variables are right. Uncertainty is only mentioned qualitatively.
- Findings: one Minor (C).
