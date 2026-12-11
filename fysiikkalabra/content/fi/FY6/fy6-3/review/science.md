VERDICT: PASS
CONTENT-HASH: 3bfa97105dc965e6

## Blocking

## Polish
- lessons/FY6/fy6-3/figures.py:314–334: the option graphs start from different currents at 1,5 V (0,10 / 0,11 / 0,06 / 0,12 A), and none of them is the model's 0,182 A. The feedback quotes 0,182 A → 0,250 A beside a figure that shows 0,11 A → 0,17 A. The current ticks are unlabelled, so this misleads no one. Consider drawing every option from the model's value if the figures are redrawn some day (the I axis would then need to reach about 0,37 A).

## Checked
- Diff only: `layout: figures` and the four option figures of Ennuste 1. The option texts, the correct flag and the feedback are unchanged. The hero and micro pictures and the option drawings are approved by the teacher.
- The previous blocker is fixed. figures.py:320 (opt-less) now says "kaareutuu jyrkemmäksi" and :326 (opt-more) says "kaareutuu loivemmaksi". The en and fi-easy figures.json translations say the same.
- Recomputed from the drawn functions. opt-less: dU/dI goes from 14,5 Ω to 27,6 Ω and U : I from 13,6 Ω to 17,6 Ω, so the curve gets steeper (lamp behaviour) and matches its description. opt-more: dU/dI goes from 28,7 Ω to 12,0 Ω, so the curve flattens and matches its description. double: ratio 2,00, U : I = 15 Ω constant. same: vertical line at 0,12 A.
- Each drawing matches its option. Exactly one option is correct (the current grows by less than double, ratio 1,55 in the drawing).
- Feedback numbers recomputed: 1,5 V : 0,182 A ≈ 8,2–8,3 Ω (8,26 Ω with the model's unrounded current), 3,0 V : 0,250 A = 12,0 Ω, and 0,250 : 0,182 = 1,37 ≈ 1,4.
- Content hash was 3bfa97105dc965e6 at both the start and the end.
