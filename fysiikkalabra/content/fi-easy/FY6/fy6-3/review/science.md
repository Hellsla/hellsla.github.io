VERDICT: FAIL
CONTENT-HASH: 3b15fbf4e9204ed0

## Blocking
- lessons/FY6/fy6-3/figures.py:320 (content/fi-easy/FY6/fy6-3/figures.json:25–26) — A: the text descriptions of the two curved option graphs are swapped relative to what is drawn. On (I,U) axes (I horizontal), opt-less (I = 0,11 A·(U/1,5 V)^0,63, so U ∝ I^1,59) gets steeper as the current grows. That matches the drawing (shot fig-5) and the lamp's curve in the theory. The description says it "kaareutuu loivemmaksi virran kasvaessa". opt-more (U ∝ I^0,67) gets less steep (shot fig-2), but its description says "jyrkemmäksi". A student who uses the description (screen reader, alt text) gets the right answer's graph described with the shape of a falling differential resistance. That contradicts the theory (hot wire, larger resistance). — Fix: in opt-less write "kaareutuu jyrkemmäksi virran kasvaessa" and in opt-more write "loivemmaksi". Regenerate figures.json with scripts/figures.py.

## Polish
- lessons/FY6/fy6-3/figures.py:305 — the 3,0 V guide on the U axis is labelled "3", while the prompt and feedback say $3{,}0\,\text{V}$. Format it with one decimal ("3,0").
- lessons/FY6/fy6-3/figures.py:319–322 — the right option's figure goes from 0,11 A to 0,17 A (a factor of 1,55). The feedback quotes model values from 0,182 A to 0,250 A (a factor of 1,37). Neither is wrong, because the figures are generic shapes. But a figure that calls itself "mittakaavassa" next to different numbers in the feedback could confuse. You could use the model's points (0,182 A; 1,5 V) and (0,250 A; 3,0 V) in opt-less.

## Checked
- Delta: `layout: figures` and four option figures added to Ennuste 1. The text, feedback and correct flag are unchanged, and exactly one option is still correct (current grows to less than double).
- Recomputed the option curves at 1,5 V and 3,0 V: double 0,100→0,200 A (×2,00), less 0,110→0,170 A (×1,55), more 0,060→0,170 A (×2,83), same 0,12 A. Each matches its option's claim. Model: 0,182→0,250 A (×1,37), U : I = 8,24 Ω → 12,0 Ω, matching the feedback.
- Drawings (shots fig-2…fig-5): the straight line through the origin, the convex curve for less than double, the concave curve for more than double and the vertical line for "same" are all right for (I,U) axes. The convex curve is consistent with the lamp curve in the theory.
- The wrong options' figures show only their own claim, with no verdict. Feedback is still gated on commitment.
- Hash identical at start and end (3b15fbf4e9204ed0).
