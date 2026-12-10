VERDICT: FAIL
CONTENT-HASH: 78ba87730377cd93

## Blocking
- lessons/FY6/fy6-3/figures.py:320 and :326 (figures fy6-3/opt-less and fy6-3/opt-more, now the option figures of Ennuste 1 in inquiry.json) — A: the descriptions read by screen readers say the opposite of the drawings. The axes are I horizontal and U vertical. opt-less draws I = 0,11 A · (U/1,5 V)^0,63, so U(I) gets steeper as the current grows (U : I rises from 13,6 Ω to 17,6 Ω, the lamp behaviour), but the text says "kaareutuu loivemmaksi virran kasvaessa". opt-more draws I ∝ U^1,5, so U(I) gets flatter (U : I falls from 25 Ω to 17,7 Ω), but the text says "kaareutuu jyrkemmäksi". A screen-reader user who picks the right option therefore hears a curve that means falling resistance, which contradicts its feedback ("kuuman langan resistanssi on suurempi") and the lesson's lamp curve. — fix: swap the wording: opt-less "kaareutuu jyrkemmäksi virran kasvaessa", opt-more "kaareutuu loivemmaksi virran kasvaessa". The drawings stay as they are. Changing the description text probably needs the figures approved again.

## Polish
- lessons/FY6/fy6-3/figures.py:314–334 — the option graphs start from different currents at 1,5 V (0,10 / 0,11 / 0,06 / 0,12 A), and none of them is the model's 0,182 A. The feedback quotes 0,182 A → 0,250 A next to a figure that shows 0,11 A → 0,17 A. Consider drawing every option from the model's 0,182 A at 1,5 V (on the 0–0,30 A axes, "double" reaches 0,364 A, so the axis would need to be longer), or leaving the current ticks unlabelled, as they are now.

## Checked
- Only the diff: `layout: figures` and four option figures added to Ennuste 1. The option texts, the correct flag and the feedback are unchanged.
- Each drawing matches its option. double: a straight line through the origin, ratio 2,00. less: ratio 1,55 < 2, with U : I rising. more: ratio 2,83 > 2. same: a vertical line, I constant (screenshots fig-2…fig-5).
- Exactly one option is correct (current grows by less than double). The opt-less figure is marked "reveals" in REUSE, and it is shown only as an option.
- Feedback numbers recomputed: R(1,5 V) = 8,26 Ω → 8,3 Ω, I = 0,182 A; 3,0 V : 0,250 A = 12,0 Ω; 0,250 : 0,182 = 1,37 ≈ 1,4.
- Content hash 78ba87730377cd93 at the start and at the end.
