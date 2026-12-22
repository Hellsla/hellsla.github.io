VERDICT: FAIL
CONTENT-HASH: b6f59a713cdd995c

## Blocking
- content/fi-easy/FY5/fy5-3/exercises/exercises.json:165 — **B** — L1-12, feedback of the correct option: "satoja metrejä sekunnissa ja lähempänä tuhatta" holds only on the power-of-ten (logarithmic) axis, which is not said. As plain numbers 464 is closer to 100 (difference 364) than to 1000 (536), so a student who checks the claim finds it false and picks $10^2$. The task text (line 150) adds to this: it defines the order of magnitude only as "lähin kymmenpotenssi". — Fix: give the rule the solution already uses: "kerroin 4,6 on yli 3, joten suuruusluokka pyöristetään ylöspäin: $10^3$ m/s", and in the task text "lähin kymmenpotenssi kymmenpotenssien akselilla" or the factor-3 rule.

## Polish
- content/fi-easy/FY5/fy5-3/exercises/exercises.json:161 — L1-12, option $10^2$: a student can also reach it from the right speed 464 m/s by rounding down; the feedback names only the missing $2\pi$ — add the rounding case.
- content/fi-easy/FY5/fy5-3/exercises/solutions.md — L1-12 reasonableness: 6357 km is the polar radius and does not apply at the equator — vary only $T$ (464–465 m/s).

## Checked
- L1-11: $T = 365\cdot 24\cdot 3600$ s $= 3.1536\cdot10^7$ s and $v = 29.886$ km/s; conversion, substitution and result now agree (3.15 would give 29.92).
- L1-12 recomputed: 463.8 m/s (sidereal day 465.1); distractors 73.8, 11 130 and $1.67\cdot10^6$ m/s, as their feedbacks say; $10^3$ is right by the factor-3 rule.
- Rewritten formula blocks read on disk (the packet flattens the aligned rows): each starts from $v = 2\pi r/T$ or the stated relation and the algebra is right.
- Recomputed: 2.262, 2.513, 7.710, 14.14 m/s, 19.23 km/h, 462.7/408.3/213.1 m/s, 74.7 min; all agree with answers.py and the text.
- Carousel picture: the two dimension lines are in the ratio 1 : 3, as 0.60 m and 1.80 m.
- Every number in solutions.md is the same as in the Finnish set; paragraph splits change no physics.
- Hash the same at the start and the end.
