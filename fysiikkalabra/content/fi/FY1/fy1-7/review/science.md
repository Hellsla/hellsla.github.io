VERDICT: PASS
CONTENT-HASH: 225a7ea28ac9d623

## Blocking

## Polish
- content/fi/FY1/fy1-7/inquiry.json:143 — the prompt asks for the slope of the drawn line but then names the first and last table rows as the two points; the guardrail says to read the slope from points on the fitted line. Here the origin fit (8,966 g/cm³) gives 44,8 g and 224,1 g at those volumes, so the result is the same (C). Optionally write "suoran pisteistä kohdissa $V = 5{,}0$ ja $25{,}0\,\text{cm}^3$".

## Checked
- Recomputed: two-point slope (224,3 − 45,1)/(25,0 − 5,0) = 8,96 g/cm³; least squares through the origin 8,966; free fit 8,962 with intercept 0,07 g; row 5 alone 8,97. The answer 8,96 (tolerance 2 %), copper, and the solution's claim "sovitetun suoran kulmakerroin on myös 8,96" all hold.
- A line through the origin has a physical reason (zero volume means zero mass), and the data's intercept of 0,07 g agrees with it.
- The new "Kuvaajan lukeminen" step names the axes, both from zero, and says the slope is the density. It agrees with Periaate ("mittausepävarmuuden rajoissa suoralla").
- The mistake value 0,112 (inverted ratio, 20,0/179,2) is still right.
- lesson.md:11 "massaltaan erisuuria" is correct and consistent with the glossary's mass definition.
- The two pictures in the diff are teacher-approved figures and were not judged.
