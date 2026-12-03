VERDICT: PASS
CONTENT-HASH: 3adb43b8f927fac3

## Blocking

## Polish
- solutions.md:160 (L2-06, Kaava): Minor. The chain starts with `v = k\,t`, but the Periaate (and the data) use `v = k t + b`. With t counted from the start of the measurement, the model is v = k(t + t₀), so b = k t₀; as written, the first row contradicts the intercept. Fix: `v = k\,t + b`, `v = k\,(t + t_0)`, `b = k\,t_0`, `t_0 = b/k`.
- solutions.md:212–217 (L1-09): Minor. It uses g_Kuu = 1,622 m/s², while L1-03, L1-06 and the lesson use 1,62. The ±4 % tolerance covers both, and P9 allows small differences. Fix: confirm the MAFY value; if MAFY prints 1,62, use it.

## Checked
- I recomputed all 19 numeric answers in one script with my own formulas and compared them with `python -I lessons/FY1/fy1-6/answers.py`. All match (L1-09 differs by 0,12 % because of 1,622 against 1,62).
- L2-05: the LSQ slope is 9,74 and through the origin 9,77. The 5 % tolerance matches the solution's accepted range of 9,3–10,2. The deviation from 9,81 is 0,6 %.
- L2-06: k = 9,80 and b = 1,97, so t₀ = 0,20 s.
- L2-07: v = 2,00 and 4,50 m/s; g = 9,82. The mid-interval-time argument is correct for uniform acceleration. The check (0,204 s and 0,459 s, Δ 0,255 s) is consistent.
- L3-04: the paper's deviation is 5,2 % at 0,10 s and 62,0 % at 0,40 s. The ball's data follows g t within 1 %. The paper levels off near 1,5 m/s, which is plausible for a coffee filter.
- L3-05: the ratios are 7,5, 8,9 and 9,2; slope 9,8; t₀ = 0,15 s. The explanation of why every ratio is too small is right.
- L3-03: the shortfall of 4,43 m/s rounds to 4,4 by decimal places, a correct justification. The data is plausible (the drag model gives a terminal speed of about 40 m/s).
- L2-02: the figure's lines pass through (6; 24) and (5; 40). Reading 20 m/s at 5 s gives 2,5 s. The figure gives the needed values without giving away the answer.
- Choice tasks L1-06, L1-07 and L2-08 (options and reasons): exactly one correct option and one correct reason. Each distractor's feedback is correct. The inertia remark in L2-08 is a qualitative C simplification, consistent with the lesson deferring the cause to forces.
- Notation (v = g t, Δv/Δt, g = 9,81 m/s², downward positive) matches the brief. Rounding is justified by the limiting datum. The sets meet the minimum counts (9/8/5).

## Scores
- 1 Physics and mathematical correctness: 5. Every answer recomputes with the right model; conditions (from rest, no air) are stated in each task.
- 6 Experimental reasoning (models and uncertainty): 5. The data tasks use fitted lines, intercepts, clock-offset systematic error and where the model stops holding, all correctly.
