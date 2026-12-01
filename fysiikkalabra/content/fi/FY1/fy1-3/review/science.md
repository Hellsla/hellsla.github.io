VERDICT: PASS
CONTENT-HASH: d9aafec7e455e37f

## Blocking

## Polish
- content/fi/FY1/fy1-3/inquiry.json:291 — exp-3 still gives the smaller half-range as $0{,}0850\,\text{s}$, but the readout shows three decimals — write $0{,}085\,\text{s}$ (carried from the previous report).

## Checked
- Prediction 2 (inquiry.json:87–108): the new prompt asks for the direction. Exactly one option is correct: "Oikean ajan yläpuolelle, ja ero jää pysyvästi" is right for a +0,30 s systematic error. Its feedback gives the size, about 0,30 s, and exp-2's model mean of 2,70 s against 2,40 s, so the dropped magnitude is still taught.
- Each distractor stays wrong and its feedback still fits. "Poistavat myös tämän virheen": only the random part cancels. "Yhä kauemmas": the mean of a constant offset stays at that offset. "Vaihtelee yhtä paljon kuin alussa": the mean settles.
- Prediction 1's correct feedback now says "kumoavat osin toisensa". This is more accurate (the mean's deviation shrinks but is not zero: −0,0005 s at n = 40).
- The changes in lesson.md are subheadings and a paragraph split. The new wording "Virhearvio on tässä arvio mittausepävarmuudesta" and "Mittausepävarmuuden arvion $\Delta x$ suhdetta tulokseen" keep the terms apart as the guardrails ask: the estimate is positive, it is not the error itself, and it is not a hard limit. Half the range is still not called the uncertainty of the mean.
- No number, formula or sign changed in the lesson text. The formulas $\Delta x = (x_\text{max}-x_\text{min})/2$, $\Delta x = d/2$, $\varepsilon$ and the correction keep their symbols and conditions.
- The fi-easy inquiry carries the same new correct option.
- The hash was d9aafec7e455e37f at the start and at the end.
