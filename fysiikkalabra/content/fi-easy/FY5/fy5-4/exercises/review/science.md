VERDICT: PASS
CONTENT-HASH: f7e85edd37d2cd2f

## Blocking

## Polish
- content/fi-easy/FY5/fy5-4/exercises/solutions.md:166 (L3-03) — "about 450 m" is a smallest allowed radius (exactly 453 m), so by the rounding rule it would be 460 m — optional (carried over).

## Checked
- Judged the diff only. The hash was the same at the start and the end.
- Every new `mistakes` value recomputed from the task text with my own formulas in one script; all 16 tasks agree to within rounding, and so do their answers. Examples: L2-01 m(g − v²/r) = 0,465 kN, mv²/r = 0,32 kN, mg = 0,785 kN; L2-03 m(g + v²/r) = 17,53 kN; L3-01 √(μ₀r) = 8,82 km/h and v² = 211,9; L3-02 v/r = 8,84; L3-03 with v left in km/h 2610 m.
- Each feedback names the error that really gives its number (missing square, net force given for the normal force, N = mg on a curved path, double-counted centrifugal force) and does not give the answer.
- No mistake value lies in the accepted or "near" range of its answer.
- L2-01 and L2-03 feedback agrees with the brief: N > mg in the dip, N < mg on the hill.
- L2-07 feedback asks for the real horizontal forces: consistent with "no real centrifugal force" in the ground frame.
- Script comparison: answers, units, tolerances, mistake values and correct options are the same as in the Finnish set.
