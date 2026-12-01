VERDICT: FAIL
CONTENT-HASH: 06f2c3168cb27c3c

## Blocking
- exercises/solutions.md:295 (fy1-4-L2-09, model answer c) — A: arithmetic error. T_1 was changed to 7.3 °C but the 10 o'clock value was kept: 7.3 °C + 1.52 °C/h · 4 h = 13.38 °C ≈ 13.4 °C, not 13.3 °C. The least-squares line gives 13.37 °C. — Write "13.4 °C at 10 o'clock (measured 13.5 °C)". The "at most 0.2 °C" claim still holds.

## Polish
- exercises/solutions.md (fy1-4-L3-05, Reasonableness) — The scatter of about ±0.2 m is about 7 % of the 2.75 m rise, not "a few percent", and it does not by itself show that 16 % is reasonable. — Say instead that the range 0.42–0.58 m/s holds the least-squares slope 0.51 m/s, and drop the percentage argument.

## Checked
- L2-02, new data: least-squares fit s = 0.794t + 0.52; s(8.0 s) = 6.87 m, so 6.9 m. The line at 1.0 s and 6.0 s gives 1.31 m and 5.29 m, matching the solution's 1.3 m and 5.3 m. The by-eye line (k = 0.80, b = 0.5) has residuals within ±0.2 m with points on both sides. The relative tolerance 0.06 gives 6.5–7.3 m, as the solution states. answers.py = 6.9.
- L2-02: extrapolation is flagged, and the line is not forced through the origin (b ≈ 0.5 m). This is consistent with the guardrails, since no physical reason is given for a line through the origin.
- L2-09: a line fitted to 6–12 h gives T = 1.52t − 1.83. Read off the line: 7.3 °C at 6 h and 16.4 °C at 12 h, so k = 9.1 °C / 6 h = 1.517 °C/h, giving 1.5 °C/h. Other model values: 10.3 °C at 8 h, 22.5 °C at 16 h, −1.8 °C at 0 h, all correct. answers.py = 1.516667, which agrees with 1.517 within the 3 % tolerance. Part a) now says the points are not joined, which follows the guardrails.
- L3-05, new lines: k_max = 2.90/5.0 = 0.58 m/s and k_min = 2.10/5.0 = 0.42 m/s; k = 0.50 m/s, Δk = 0.080 m/s, so 16 %. answers.py = 16.0, tolerance 0.03.
- L3-05: neither line passes through a data point. Both have data points on each side: steeper line residuals +0.20…−0.27 m, gentler line −0.20…+0.45 m. The least-squares slope of 0.51 m/s lies inside 0.42–0.58 m/s. "Does not guarantee" is stated, as the guardrails require.
- L2-03's wording "uncertainty" in place of "error": the numbers are unchanged.
- Symbolic formulas come before substitution in every changed solution. The units are right.
- Hash 06f2c3168cb27c3c at start and end (--exercises --lang en).
