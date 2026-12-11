VERDICT: PASS
CONTENT-HASH: b7547859e6e55b89

## Blocking

## Polish
- lessons/FY6/fy6-3/figures.py:319–328 — the option figures still use generic points (0,11 A → 0,17 A, ×1,55) while the feedback quotes model values 0,182 A → 0,250 A (×1,37). Both are right for their claim; using the model's points in opt-less would make the "mittakaavassa" figure and the feedback show the same numbers.

## Checked
- Previous blocker fixed: opt-less is now described as "kaareutuu jyrkemmäksi virran kasvaessa" (U ∝ I^1,59, convex on (I,U) axes) and opt-more as "loivemmaksi" (U ∝ I^0,67), in figures.py and in the fi-easy figures.json ("muuttuu jyrkemmäksi / loivemmaksi, kun virta kasvaa").
- Previous polish fixed: the U-axis guides are formatted with one decimal ("1,5", "3,0") via `fi(round(v, 1))`.
- Recomputed the option curves: double 0,100→0,200 A (×2,00), less 0,110→0,170 A (×1,55), more 0,060→0,170 A (×2,83), same 0,12 A. Each matches its option's text and description.
- Model values from lesson-answers.py: I(1,5 V) = 0,1817 A, I(3,0 V) = 0,250 A, ratio 1,38 ≈ 1,4; U : I = 8,26 Ω ≈ 8,3 Ω → 12,0 Ω. These match all four feedbacks.
- Ennuste 1: `layout: figures` and one figure per option. The texts, feedback and correct flag are unchanged, so exactly one option is still correct (the current grows to less than double).
- The wrong options' figures show only their own claim, with no verdict. Feedback stays gated on commitment.
- Hash identical at start and end (b7547859e6e55b89).
