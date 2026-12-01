VERDICT: FAIL
CONTENT-HASH: 93579ec1f4f0e7aa

## Blocking
- exercises.json fy1-3-L3-01 (answer -1.714, tolerance 0.17) and solutions.md line 105 — the solution now gives $-2\,\%$ as the answer ("yhden merkitsevän numeron tarkkuudella") and says $-1{,}7\,\%$ "kelpaa myös". The check accepts only -1,54…-1,88, so a student who follows the solution and types -2 is marked wrong. The solution and the check contradict each other, and the task text does not tell how many digits to give. Fix: widen the tolerance to 0,3 (accepts -2 and -1,7) and keep the solution wording, or return the solution to -1,7 as the main answer.

## Polish
- exercises.json fy1-3-L2-08 option 4 feedback — still "$14{,}30\,\text{s}$ ja $14{,}36\,\text{s}$ pidetään vertailussa täsmällisinä", which is muddled. Shorten to: "Laskimen antama keskiarvo pyöristetään, koska epävarmuus on $0{,}2\,\text{s}$."
- solutions.md line 105 — the new reason ("erotus $-0{,}06\,\text{s}$ on annettu yhden merkitsevän numeron tarkkuudella") conflicts with the lesson, which rounds the error estimate to one figure and the result to the same decimal. Name the rule the lesson teaches, or keep the earlier two-figure reasoning. The two readings of significant figures in one solution (one figure for the difference, two for the readings) can confuse a student.

## Checked
- Delta judged in context: only the L3-01 answer paragraph changed; the rest of the solution (Annettu to Järkevyys, the -1,714 % calculation, the sign explanation) is unchanged and correct.
- The sign check ("aloitusviive suurempi, lukema liian lyhyt") and the 0,06 s : 3,5 s ≈ 0,017 sanity check still hold.
- Counts and levels, and the L2-08 wording fixes from the previous round, are as I approved earlier.
- Finnish in the changed paragraph is correct (case after number+unit, glossary terms).
- Content hash is the same at the start and at the end of the review.
