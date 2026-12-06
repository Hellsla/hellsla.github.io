VERDICT: PASS
CONTENT-HASH: bc8ecd97bc6b84d3

## Blocking

## Polish
- lesson.md:121, "oli silloin v = 15,341 km/s": carried over from my previous report. The JPL value is a present-day value, so give it its date or drop "silloin".
- lesson.md:55, "nopeus on sama kuin keskivauhti": carried over. This holds only for $v > 0$. The chapter keeps to the positive direction.

## Checked
- Delta only: `"layout": "figures"` and three option figures for Ennuste 1. The hash was bc8ecd97bc6b84d3 (`--lang fi-easy`) at the start and at the end.
- opt-origin: the points are (0; 0), (2; 4), (4; 8) and (6; 12) m, and the line goes from (0; 0) to (7; 14). That is $s = 2{,}0\,\text{m/s}\cdot t$, which matches the prompt and the correct option's feedback ($4{,}0\,\text{m}$ at $2{,}0\,\text{s}$, $8{,}0\,\text{m}$ at $4{,}0\,\text{s}$).
- opt-offset: the points are 4, 8, 12 and 16 m, all on $s = 4\,\text{m} + 2{,}0\,\text{m/s}\cdot t$, with the same slope as the correct option. This shows exactly the misconception the option text states (an intercept $s > 0$) and nothing else. Its feedback ("motion shows as the slope, not the starting position") is correct against this figure.
- opt-scatter: the residuals are +0,5, −0,6, +0,6 and −0,5 m about the line through the origin with slope 2. That is "near but not exactly on" it, with points on both sides, as the caption says. The feedback is correct: model values have no scatter.
- All three use the same axes (0–7 s, 0–18 m) and the same slope. Only the property the options differ in changes, so no figure gives away the verdict. Exactly one option is correct.
