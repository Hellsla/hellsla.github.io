VERDICT: FAIL
CONTENT-HASH: 595db4bfe547bb2f

## Blocking
- exercises.json:279 (fy1-5-L2-09, option $10^{7}\,\text{s}$) — A: "Hours have probably been converted to seconds twice" does not give this option. Converting twice gives $36\cdot3600\cdot3600 = 4.7\cdot10^{8}\,\text{s}$, which is order $10^{9}$, not $10^{7}$. The Finnish text, fi exercises.json:279 ("kahteen kertaan"), has the same error. — Name an error that does lead to $10^{7}$, for example "seconds multiplied by 60 once more: $129\,600\cdot60 = 7.8\cdot10^{6}\,\text{s}$". The back-computed speed 1.8 cm/s can stay.

## Polish
- exercises.json:299 — "$18\,\text{km/h}$, a fast cyclist": 18 km/h is an ordinary cycling pace. — Write "a cyclist's pace".
- solutions.md:247 — "walking hundreds of kilometres": the distance is 180 km. — Write "nearly two hundred kilometres".
- exercises.json:279 — "the pace of a snail": a garden snail moves at about 1 mm/s, so 1.8 cm/s is faster than a snail. This is a fair figure of speech, not an error.

## Checked
- Recomputed: $t = s/v = 180/5 = 36\,\text{h} = 129\,600\,\text{s}$, mantissa 1.3, so $10^{5}\,\text{s}$. This is the one correct option.
- R1: the mantissa 1.3 is outside 2.5…3.5. R2: at 4…6 km/h, $t = 1.08\ldots1.62\cdot10^{5}\,\text{s}$, all $10^{5}$. answers.py asserts this and runs. The range 4…6 km/h is defensible.
- Option $10^{3}$: 648 km/h is right. 36 h converted only to minutes gives 2160, which is $10^{3}$. The error named is consistent.
- Option $10^{4}$: 50 km/h gives 3.6 h = $1.3\cdot10^{4}\,\text{s}$. Right.
- Reasons: $t = sv$ has unit km²/h; km ÷ km/h gives hours, not seconds; 5 km/h ≈ 1.4 m/s. All right, and exactly one reason is correct.
- The solution derives $t = s/v$ from $s = vt$ before substituting. It is inside FY1 scope (uniform motion).
- The diff's m/s and km wrapped in LaTeX (L1-08, L1-09) change no physics.
- The options and reasons are short and fit 360 px.
- The hash was the same at the start and the end.
