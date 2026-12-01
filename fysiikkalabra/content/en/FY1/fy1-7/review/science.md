VERDICT: PASS
CONTENT-HASH: a7b526fddeac6ed0

## Blocking

## Polish
- content/en/FY1/fy1-7/inquiry.json:143 — the prompt asks for the slope of the drawn line but names the first and last table rows as the two points; the guardrail says to read the slope from points on the fitted line. The origin fit (8.966 g/cm³) gives 44.8 g and 224.1 g at those volumes, so the result is the same (C). Optionally write "the points of your line at $V = 5.0$ and $25.0\,\text{cm}^3$".

## Checked
- Recomputed:
  - two-point slope (224.3 − 45.1)/(25.0 − 5.0) = 8.96 g/cm³;
  - least-squares fit through the origin 8.966;
  - free fit 8.962 with intercept 0.07 g;
  - row 5 alone 8.97.
- The answer 8.96 (tolerance 2 %), copper, and "the line fitted to all five points is also 8.96" all hold.
- The line through the origin has a physical reason (zero volume means zero mass), and the data's intercept of 0.07 g agrees with it.
- The new "Reading the graph" step names both axes, says both start from zero and that the slope is the density. It agrees with the Principle step ("within the measurement uncertainty").
- The mistake value 0.112 (inverted ratio) is unchanged and right.
- lesson.md "differ in mass" is correct and consistent with the definition of mass.
- The two pictures in the diff are teacher-approved figures and were not judged.
- Same content as the Finnish version.
