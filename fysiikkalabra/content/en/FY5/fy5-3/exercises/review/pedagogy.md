VERDICT: PASS
CONTENT-HASH: 76917683acd2a7c6

## Blocking
None.

## Polish
- content/en/FY5/fy5-3/exercises/exercises.json (L1-12, feedback of $10^{2}$): the head estimate in the same task gives 440 m/s, not 460 - "If you got about $440\ldots460\,\text{m/s}$, ... the factor is above $3$".
- content/en/FY5/fy5-3/exercises/exercises.json (L1-12, task text): the rounding rule appears only in feedback and solution - add "If the factor in front of the power of ten is above $3$, the order of magnitude is the next power of ten." and keep the question last.

## Checked
- New $10^{2}$ feedback covers both routes to that choice: correct value rounded wrongly, and missing $2\pi$ (about 74 m/s, recomputed).
- Each route gets its own repair; neither contradicts the other choices' feedback.
- Solution: 464 m/s, factor 4.6, order 10^3 agree with the feedback.
- New Reasonableness wording (constant speed, direction turns slowly) is physically right and replaces the loose "steady motion".
- Figures unchanged in this diff; no captures needed.
