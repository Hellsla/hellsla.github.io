VERDICT: PASS
CONTENT-HASH: 89856d94e4cbda12

## Blocking

## Polish
- exercises/solutions.md (fy1-4-L2-09, model answer c): "at most 0.1 °C" holds for the rounded model values. Unrounded, the line from (6 h; 7.3 °C) to (12 h; 16.4 °C) gives 13.37 °C at 10 h against a measured 13.5 °C, a difference of 0.13 °C. Write "about 0.1 °C".

## Checked
- L2-09, my earlier blocking item is fixed: 7.3 + 1.517 · 4 = 13.37 ≈ 13.4 °C at 10 o'clock, which the text now says. Other values: 10.3 °C at 8 h, 22.5 °C at 16 h, −1.8 °C at 0 h, all correct. The least-squares line is T = 1.52t − 1.83. answers.py = 1.516667 and json = 1.517, both inside the 3 % tolerance.
- L2-09 a), b): the points are not joined, and the slope comes from two far-apart points on a line fitted by eye. Both follow the guardrails.
- L2-02 now gives a data table and shows no figure. My least-squares fit is s = 0.794t + 0.52, so s(8.0 s) = 6.87 m. The solution's by-eye line (k = 0.80 m/s, b = 0.5 m) gives 6.9 m, with residuals 0.0 … +0.2 m on both sides. json, answers.py and the tolerance 0.06 (6.5–7.3 m) agree. Extrapolation is flagged, and the line is not forced through the origin.
- L3-05: k_max = 2.90/5.0 = 0.58 m/s, k_min = 2.10/5.0 = 0.42 m/s, k = 0.50 m/s and Δk = 0.080 m/s, so 16 %. The least-squares slope of 0.51 m/s lies inside the range. Both lines have data points on each side, and neither has to pass through a point. "Does not guarantee" is stated.
- L3-05 reasonableness check: the band width of about 0.4 m is 15 % of the 2.75 m rise. Lines along the band edges that cross in the middle have half-slope difference ≈ band/span, so this is a real order-of-magnitude check. That settles my earlier polish point.
- I recomputed all 20 answers.py values. Each one lies within its json answer's tolerance.
- Symbolic formulas come before substitution, and the units are right in every changed solution.
- Hash 89856d94e4cbda12 (--exercises --lang en) at start and end.
