VERDICT: FAIL
CONTENT-HASH: 733623e7095c1476

## Blocking
- content/fi-easy/FY5/fy5-3/exercises/solutions.md:331 — **A** — L1-12 reasonableness: "emme tunne sitä, koska nopeus on tasainen" contradicts the lesson, which lists "nopeus ei muutu" in uniform circular motion as the common misconception (the speed is constant, the velocity turns all the time). The cause is also wrong: a rider on a steadily turning carousel does feel the motion. At the equator the velocity turns only $360^\circ$ in 24 h, so the acceleration is tiny ($v^2/r \approx 0.034$ m/s²). My previous review missed this sentence; it is in this same diff. — Fix: for example "emme tunne sitä, koska vauhti on tasainen, nopeuden suunta kääntyy hyvin hitaasti ja kaikki ympärillämme liikkuu mukana."

## Polish
- content/fi-easy/FY5/fy5-3/exercises/exercises.json:161 — L1-12, option $10^2$: the feedback names only the missing $2\pi$, but the option is also reached from the right 464 m/s by rounding down — add that case.
- content/fi-easy/FY5/fy5-3/exercises/solutions.md:331 — L1-12: 6357 km is the polar radius and does not apply at the equator — vary only $T$ (464–465 m/s).

## Checked
- The previous blocking item is fixed: the L1-12 task text now gives the factor-3 rule before the answer, the same rule as in the feedback and the solution.
- With that rule exactly one option is right: 464 m/s (4.6) and the head estimate 444 m/s (4.4) both give $10^3$.
- L1-12 distractors 73.8, 11 130 and $1.67\cdot10^6$ m/s give $10^2$, $10^4$ and $10^6$ by the same rule, as their feedbacks say.
- L1-10 2.262 m/s, L1-11 29.886 km/s, L2-08 2.513 m/s: agree with answers.py, the solutions and the tolerances.
- Changed solutions recomputed: 18.85 m/s, 6.185 m, 0.4006 m/s, 5.98 min, 4523 1/min, 25.0 m/s, 7.710 m/s, 14.14 m/s, 19.23 km/h.
- L3-04: 462.7, 408.3 and 213.1 m/s, difference 249.6 m/s, 6.0 %. L3-05: 458 and 198 1/min, 20 625 turns, 5378 m, 74.7 min.
- Formula blocks read on disk: aligned rows from the basic relation, algebra right.
- Carousel picture opened (without its overlaid labels, which were read in the figure code: 0.60 m and 1.80 m): the points lie at about 1 : 3; no speed given away.
- L1-06 option figures (code): only the tangent one is right.
- Hash the same at the start and the end.
