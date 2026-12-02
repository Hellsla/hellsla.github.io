VERDICT: PASS
CONTENT-HASH: e3ad841192b297a5

## Blocking

## Polish
- content/fi-easy/FY1/fy1-7/inquiry.json:143 — the prompt asks for the slope of the drawn line but names the first and last table rows as its two points; the guardrail says to read the slope from points on the fitted line. Here the fit through the origin (8,966 g/cm³) gives 44,8 g and 224,1 g at those volumes, so the result is the same (C). Optional: "suoran pisteet kohdissa $V = 5{,}0$ ja $25{,}0\,\text{cm}^3$".

## Checked
- Recomputed:
  - two-point slope: 8,96 g/cm³;
  - least-squares fit through the origin: 8,966;
  - free fit: 8,962, intercept 0,07 g;
  - single row: 8,97.
- The answer 8,96, copper, and the claim "sovitetun suoran kulmakerroin on myös 8,96" hold.
- The line through the origin has a physical reason (zero volume means zero mass), and the data's intercept agrees.
- The new "Kuvaajan lukeminen" step names both axes, both from zero, and says the slope is the density. It agrees with Periaate.
- The mistake value 0,112 (inverted ratio) is unchanged and right.
- lesson.md: "massaltaan erisuuria" is correct and matches the mass definition.
- The two pictures in the diff are teacher-approved figures and were not judged.
- Same content as the fi version; the physics did not change.
