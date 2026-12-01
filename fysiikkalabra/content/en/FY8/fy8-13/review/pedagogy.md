VERDICT: PASS
CONTENT-HASH: a3efa08c7bd22c4d
SCOPE: delta comments,numbers from 3fe0b0b7148d9f04 base 9c2e72b

## Blocking

## Polish
- The five polish items of round 1 still stand (ennuste-3 pending wording, model note on the photon dots, virhe optional, workload, example Reasonableness check). None is made worse by this diff.

## Checked
- The diff only gives the `siirto` task three significant figures (1.00 m, 3.00 m, 12.0 mm, 6.00 mm) in the prompt, hint, feedback and solution. It does not change the task's reasoning or difficulty.
- The answer is still 12.5 µSv: 1800/36 = 50 µSv/h, and 50 × 0.25 h = 12.5 µSv. The distractors 37.5, 25, 50 and 750 still match the errors their feedback names.
- The new answer sentence ("three significant figures, because all the given values have three") is clearer for a student than the old note about exact ratios.
- The solution keeps its order: given, asked, principle, formula, conversions, substitution, answer, reasonableness.
