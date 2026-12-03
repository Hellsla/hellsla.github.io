VERDICT: PASS
CONTENT-HASH: faa29c956088cf6f

## Blocking

## Polish
- lesson.md:35 — "sitä suuremman osan lämmöstä kone voi muuttaa työksi" states an upper limit, not what a real engine reaches. This is a fair simplification (C) and the sentence already says "voi". Optional fix: "sitä suuremman osan lämmöstä kone voi enintään muuttaa työksi".

## Checked
- Delta: the only change is the added sentence "Lämpötilat lasketaan kelvineinä." in lesson.md:35. It fixes my earlier Polish item. The ratio (T₁ − T₂)/T₁ only makes sense with absolute temperatures. The difference is the same in K and °C, so asking for both temperatures in kelvins is correct and does no harm.
- Context: the paragraph still states the second law qualitatively and calculates no cycles, which fits the slot note. Its wording agrees with the energy balance Q₁ = W + Q₂ in the paragraph before it.
- The heat-engine figure that follows (T₁, T₂, 60 = 24 + 36, so W = 40 % of Q₁) is unchanged. Its labels agree with the sentence.
- No numbers, symbols, formulas or other files changed, so the recomputation and sim checks from my previous report still hold.
- Content hash `reviews.py hash fy3-11 --lang fi-easy` = faa29c956088cf6f at the start and at the end.
