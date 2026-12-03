VERDICT: FAIL
CONTENT-HASH: c768525a69b2d6df

## Blocking
- content/fi/FY1/fy1-8/exercises/exercises.json:225 with lessons/FY1/fy1-8/figures.py:235,240 (L2-05; L3-04 refers to the same experiment) — **B, Minor**.
  - Problem: the task says "Hän muuttaa vain massaa", but the figure the task shows changes more than the mass. Its description says "kevyt oranssi muovipallo" and "raskas teräskuula", and the radii are 14 and 18. So the material, the size and possibly the mass distribution (a hollow plastic ball) change as well. For a ball rolling down a ramp, mass distribution matters and mass alone does not: a hollow ball takes about 9 % longer than a solid one. In a chapter that teaches the fair test, the picture contradicts the claim "only the mass changes".
  - Fix: state the condition in the text ("kaksi samankokoista umpinaista palloa, jotka eroavat vain massaltaan") and draw two balls of the same size and kind, coloured only differently. Then update the figure description.

## Polish
- content/fi/FY1/fy1-8/exercises/solutions.md:182 (L3-04 Järkevyys) — Minor.
  - Problem: "Poikkeavaa mittausta ei poistettu eikä hypoteesia julistettu varmaksi." The task has no outlier, and the student's text did declare the hypothesis correct.
  - Fix: delete the sentence, or say "Parannetussa pohdinnassa hypoteesia ei julisteta varmaksi."
- solutions.md L3-05 Kaava/Sijoitus — Minor.
  - Problem: $T_\text{lasku}$ stands for a temperature drop, yet it has the symbol of a temperature.
  - Fix: $\Delta T$ for the drop and $\delta T$ (or $\Delta T_\text{ep}$) for its uncertainty.

## Checked
- One script recomputed all 17 numeric answers with my own formulas and compared them with answers.py and exercises.json. All agree, and each stored rounded answer is inside its tolerance.
- L2-07: the least-squares slope is 0,2995 m/s, so 0,30 is right. The 3,3 is 1/v in s/m.
- L3-01: v = 0,43 ± 0,03 m/s, and 0,50 m/s lies 2,1 uncertainties away.
- L1-10: 4,0 s × 343 m/s ≈ 1,37 km. The tolerance of 4 % also covers 340 m/s (guardrail P9).
- Rounding: the "vähintään" limits (L1-10, L3-05) are rounded up or stated as lower bounds. L2-01 and L3-01 give and accept both forms.
- L3-02 and L3-05: K/min and °C differences are handled correctly. Constant cooling is an assumption stated in the task, and the solution flags 10 min as a lower bound.
- Half the range is called a simple estimate of scatter, never the uncertainty of the mean. "Ei voida osoittaa ≠ ei vaikutusta" appears in L1-09, L2-05 and L3-04.
- L1-06…09 and L2-06: exactly one correct option or a correct true/false set, and every distractor's feedback is right.
- The symbols ε, Δt, ε_max and t̄ match the brief. Scope is FY1 (s = vt, ε = Δt/t, the mean, the slope).

## Scores
- Dimension 1, physics correctness: 4. All numbers are correct; L2-05's "vain massaa" contradicts its own figure.
- Dimension 6, internal consistency (physics): 4. The tasks, solutions and answers.py agree. The L2-05 task and its figure disagree, and two solution sentences are loose.
