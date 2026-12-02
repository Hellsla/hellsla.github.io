VERDICT: PASS
CONTENT-HASH: d06eacfd48246216

## Blocking

## Polish
- lesson.md:176 — "etäisyyden vaihtelu vuoden aikana (noin 1 AU)": line 174 says the Earth–probe distance differs from the Sun–probe distance by up to about 1 AU, so the full swing over a year is up to about 2 AU. Both readings put the 0,5 AU offset inside the scatter, so this is not an error. — Optionally "kuin Maan liikkeen aiheuttama ero (enintään noin 1 AU)".
- lesson.md:121 — "oli silloin v = 15,341 km/s" (carried over from my previous report): the JPL value is a present-day value, and the probe has slowed by about 0,1 km/s since 2018 (an effect under 0,1 AU). — Drop "silloin" or give the JPL value its date.
- lesson.md:55 — "nopeus on sama kuin keskivauhti" holds only for v > 0 (carried over from my previous report; the chapter limits itself to the positive direction).

## Checked
- Delta: only lesson.md changed. Lines 8 and 37 now wrap the units in LaTeX ($\text{m/s}$, $\text{m}$, $\text{s}$). The units are unchanged and right.
- lesson.md:176 rewording: I recomputed the model value with s0 = 119,0 AU, v = 15,341 km/s and 2659 days from 2018-11-05 to 2026-02-15. It gives 142,56 AU. The difference from JPL's 143,05 AU is 0,49 AU ≈ 0,5 AU, which is 0,34 % of the distance, so "alle prosentti" is right.
- The new sentence keeps the causal step: the difference is smaller than the error that Earth's orbital motion brings in, so the comparison tests the model only to about 1 AU. This agrees with lines 172–174 and is unchanged from the fi version.
- No other number, symbol or claim changed. The rest of the lesson stands as I passed it.
- The hash was d06eacfd48246216 (--lang fi-easy) at the start and at the end.
