VERDICT: FAIL
CONTENT-HASH: 22c05155cccec329

## Blocking
- content/fi-easy/FY5/fy5-3/exercises/exercises.json:150 — **B** — L1-12, task text: "Suuruusluokka on lähin kymmenpotenssi" gives the key $10^3$ only on the power-of-ten (logarithmic) axis, which is not said. As plain numbers 464 is nearer to 100 (difference 364) than to 1000 (536), so by the definition the task gives, a student with the right speed picks $10^2$, is marked wrong and is told that $2\pi$ was forgotten. The rule that decides the task ("kerroin yli 3") appears only after the answer. This is the open half of the previous finding: the feedback was corrected, the task text was not. The Finnish set gives no such definition, so it has no conflict. — Fix: give the rule in the task text, for example "Suuruusluokka on luvun koko kymmenpotenssina. Jos kerroin on yli $3$, pyöristä ylöspäin seuraavaan kymmenpotenssiin."

## Polish
- content/fi-easy/FY5/fy5-3/exercises/exercises.json:161 — L1-12, option $10^2$: the feedback names only the missing $2\pi$, but the option is also reached from the right 464 m/s by rounding down — add that case.
- content/fi-easy/FY5/fy5-3/exercises/solutions.md:331 — L1-12 reasonableness: 6357 km is the polar radius and does not apply at the equator — vary only $T$ (464–465 m/s).

## Checked
- L1-12, corrected feedback of the right option: $4\cdot10^7/9\cdot10^4 = 444$ m/s, so $4.4\cdot10^2$ is right; the factor-3 rule gives $10^3$, and the solution (4.6, 464 m/s) says the same. The false "lähempänä tuhatta" is gone.
- L1-12 recomputed: 463.8 m/s (sidereal day 465.1); distractors 73.8, 11 130 and $1.67\cdot10^6$ m/s, as their feedbacks say.
- L1-10 2.262 m/s, L1-11 29.886 km/s, L2-08 2.513 m/s: agree with answers.py, the text and the tolerances.
- Rewritten formula blocks read on disk: they are aligned rows, start from the basic relation, and the algebra is right.
- Other changed solutions recomputed: 18.85 m/s, 6.185 m, 0.4006 m/s, 5.98 min, 4523 1/min, 25.0 m/s, 7.710 m/s, 14.14 m/s, 19.23 km/h; 462.7/408.3/213.1 m/s, difference 249.6; 458 and 198 1/min, 20 625 turns, 5378 m, 74.7 min.
- L3-01 principle: runners side by side are on the same line through the centre; right.
- Option figures of L1-06 (code): only the tangent one is right; descriptions match.
- Carousel picture: dimension lines in the ratio 1 : 3, as 0.60 m and 1.80 m.
- Hash the same at the start and the end.
