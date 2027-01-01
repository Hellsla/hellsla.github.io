VERDICT: PASS
CONTENT-HASH: ce268eda37e9ccb9
SCOPE: delta added-exercise from 627a560a0dc40f98 base 1570e6eddaa6

## Blocking
None.

## Polish
- `exercises/solutions.md:399` (fy3-8-L1-10) — the bond-strength reason is a fair simplification (C), but the brief's lesson never names it; the task is solvable by elimination. — Optional: one sentence in the lesson.

## Checked
- Previous Blocking (L2-13, false precision) is fixed: line 414 rounds 1,38 to 1,4 mm/m, and line 415 gives 1,4 mm/m with the limiting data 0,69 mm and 0,50 m named.
- L2-13 recomputed: 0,69/0,50 = 1,38 and 1,02/1,00 = 1,02 mm/m, same as answers.py; the data agree with αl₀ΔT (0,69 mm and 1,02 mm at 60 K); the rounded 1,4 is 1,4 % from the key, inside the 2 % tolerance.
- L2-13 a) and c): the original length differs, so the group's conclusion is unjustified; equal lengths and equal ΔT make the changes directly comparable.
- L1-10: one right option; particles do not swell, their number does not change, steel's particles vibrate too.
- L2-12: only the first set-up varies the original length alone; each distractor's feedback names the right fault.
