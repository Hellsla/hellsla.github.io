VERDICT: PASS
CONTENT-HASH: 0e984e19aec2170d

## Blocking

## Polish
- exercises/solutions.md (fy3-8-L2-07, Järkevyys), carried over: the check uses 10,4 m while the answer is 10,5 m; use 10,42 m, the unrounded limit.

## Checked
- Delta: L2-07 (rounding instruction), L3-03 (stored answer 457), L3-04 (wording), L3-05 (tolerance 0.03 to 0.02).
- L2-07: 0.010 m / (12·10⁻⁶ · 80) = 10.42 m, an 'at least' value, so up to 10.5 m; the task now says so.
- L3-03: 475 − 18 = 457 cm³; the solution's rounded 460 cm³ is inside 2 %.
- L3-04: 12·10⁻⁶ · 25.0 m · 44 K = 13.2 mm; the Sun heating the rail above the air temperature is right.
- L3-05: 75.9 mm; the new tolerance rejects the result without the bulb's expansion (77.8 mm) and accepts the rounded 76 mm.
- All 21 numeric answers agree with answers.py within tolerance. Hash the same at the start and the end.
