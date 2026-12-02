VERDICT: PASS
CONTENT-HASH: bbb119c55d2a3d4c

## Blocking
- none (no Critical or Major defect found)

## Polish
- [Minor] content/fi-easy/FY1/fy1-6/exercises/solutions.md:160 (L2-06 Kaava) — the Kaava line contradicts the Periaate line just above it. Evidence: Periaate says the points fit v = k t + b, with t counted from the start of the measurement, but Kaava opens with "v = k t" in the same symbol t. The derivation b = k t₀ only follows from v = k t + b at t = 0. Fix: `v = k\,t + b`, then `v(0) = b = k\,t_0`, so `t_0 = b/k`.
- [Minor] content/fi-easy/FY1/fy1-6/exercises/exercises.json:328, 336 and solutions.md:209 (L2-08 reasons and model answer) — the feedback explains mass independence through a larger pull and greater inertia that "kumoavat toisensa". The physics is right, but this is the force argument the lesson defers ("Syy selitetään myöhemmin voimien yhteydessä"; FY1 scope: forces are FY2/FY4). Fix: keep the qualitative wording, or point to the later chapter. The correct reason ("g on sama kaikille kappaleille") already carries the task.

## Checked
- I recomputed all 22 numeric answers in one script with my own formulas, and every one agrees with exercises.json and answers.py: 29,43; 7,848; 6,48; 9,8; 22,26; 35,316; 4,866; 1,2232; 2,5; 26,715; 9,8; 9,743; 0,2007; 9,822; 1,0; 8,108; 4,43; 62,03 %; 0,150 s.
- L2-05: a least-squares fit gives slope 9,74, or 9,77 through the origin. The solution reads 9,75 from the line through (0; 0) and (0,60; 5,85), and the tolerance (9,25–10,23) covers a line fitted by eye. The origin is justified by "levosta".
- L2-06: the fit gives k = 9,80 m/s², b = 1,97 m/s and t₀ = 0,20 s, within ±0,02 s.
- L2-07: v₁ = 2,00 and v₂ = 4,50 m/s. The mean speed during the light cut equals the speed at the cut's time midpoint (uniform acceleration), and t₀ cancels in Δt. The check (falling times 0,204 and 0,459 s, Δ = 0,255 s) is a real one.
- L3-04: the ball deviates from gt by at most 0,009 m/s; at 0,10 s the paper is 5,2 % below the model; the paper levels off near 1,5 m/s. The data are plausible for drag that grows with speed.
- L3-05: the ratios 7,54 / 8,91 / 9,25 come out as stated, the slope is 9,8, and t₀ = 0,65 − 0,50 = 0,15 s. The explanation (clock offset, largest relative error at the shortest reading) is correct.
- L2-02 figure: A passes (5; 20) and B passes (5; 40) on grid crossings, so g_B = 8,0 and t_B = 2,5 s. The description gives the same values without giving the answer.
- Choice tasks L1-06, L1-07 and L2-08 each have exactly one correct option, and each distractor's feedback is right.
- Significant figures follow the limiting datum; L3-03 uses the decimal rule for a difference.
- The planetary values are the MAFY ones (Moon 1,62, Mars 3,71); L1-09 has a ±4 % tolerance for the table look-up.

## Scores
- 1 Physics and mathematical correctness: 5. Every answer reproduced, and the models and conditions are right.
- 6 Experimental reasoning (physics part): 5. The fits, the intercept, the light gates and the clock offset are all handled correctly.
