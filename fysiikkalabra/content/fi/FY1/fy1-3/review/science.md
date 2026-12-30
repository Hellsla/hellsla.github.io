VERDICT: PASS
CONTENT-HASH: 3ab2a1910a6d377b

## Blocking
(none)

## Polish
- assets/sims/fy1/fy1-3/sim.js:71 — in 23 of 3640 slider states the shown mean and the shown mean − T differ by 0,001 s, because a tie at 0,0005 s rounds differently (e.g. sat 0,05 s, sys −0,30 s, n = 20: 2,111 s and −0,288 s); no experiment row is affected — optional: compute the shown difference from the rounded mean.

## Checked
- Own recomputation: worked example 3,18 s ± 0,12 s and 3,8 %; coins 5,24 g; check 2,08 %; ice water 1,5 °C ± 0,1 °C; gross-error feedback (0,09 s → 0,62 s, shift 0,2 s): all agree.
- Experiments from the sim's series: exp-1 mean − T −0,22 / +0,076 / −0,0005 s, half-range 0 / 0,25 / 0,26 s; exp-2 mean 2,6995 s; exp-3 0,525/0,085 = 6,2. Each locks the parameters it does not vary.
- Definitions and conditions: error, uncertainty, resolution and scatter kept apart; half-range called an estimate of scatter, cautious for the mean; constant-error condition stated at the correction formula.
- Outliers: checked first, left out only for a found and recorded cause, consistently in text, options and summary.
- Error-kinds figure: dot means 2,41 s and 2,59 s from the circle coordinates, true value at 2,40 s.
- Assessment: one correct option in each choice task, distractors wrong with correct feedback; exit ticket 19,9 g and 2 % right.
- Simulation change: a mean − T that would show as zero is now printed as 0,000 without a sign (all 3640 slider states recomputed: no signed zero left); long ticks now sit under the numbers 1,6…3,2 s. The model is unchanged and matches the text.
- tests/sims/fy1-3.json against c7e0cf7: all 45 old assertions are identical, one is added; nothing was removed or loosened.
- Scope: FY1 only, no later-course physics.
