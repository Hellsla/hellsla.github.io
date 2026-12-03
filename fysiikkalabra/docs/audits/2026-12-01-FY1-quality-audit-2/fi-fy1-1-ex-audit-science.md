VERDICT: PASS
CONTENT-HASH: 52b2f576c5d9dea2

## Blocking

## Polish
- content/fi/FY1/fy1-1/exercises/exercises.json:361 (fy1-1-L3-05) — Minor, consistency between chapters. The task uses $d_0 = 119{,}0\,\text{AU}$ (Burlaga et al. 2019), which gives 142,5 AU. The course scope note (the teacher's brief for the Voyager data, which fy1-5 uses) fixes 119,7 AU, which gives 143,2 AU. Both are sourced values, and the 0,6 AU difference does not change the task's conclusion, since 142,5 and 143,05 differ by less than 1 AU. But the same probe has two different starting distances in the course, and nothing explains why. Fix: use 119,7 AU with the brief's source (answer 143,2 AU), or add one sentence saying why the value differs.
- content/fi/FY1/fy1-1/exercises/solutions.md:182 (fy1-1-L2-07) — Minor, guardrail wording. The guardrail says "puoleksi pienimmästä asteikkovälistä"; the solution writes "puoleksi pienimmästä lukuvälistä" (0,25 mm). The task does say the reading was taken to 0,5 mm, so the number is consistent with that. Fix: say "puoleksi lukematarkkuudesta $0{,}5\,\text{mm}$", so that it does not read as a redefinition of the 1 mm scale division.

## Checked
- I recomputed all 20 numeric answers in one script from the task texts with my own formulas. Every one agrees with exercises.json and answers.py within 0,3 %.
- L2-07: the fit through the origin gives slope ΣNh/ΣN² = 0,1019 mm, which is 30,6 mm at N = 300. A free fit gives 0,1017 mm with an intercept of 0,03 mm, so forcing the line through the origin is justified and the reason is stated. 0,10 mm is inside the 5 % tolerance.
- L3-04: V = 5,0 m³, drop volume 4,19·10⁻⁹ m³, N = 1,19·10⁹. A diameter 20 % too large gives N × 1/1,2³ = 0,58, which is −42 %, so the drop size really is the dominant assumption. The 10 min is exact, and that is stated.
- L3-05: 15,341 km/s · 7,25 a = 23,46 AU. The student's error (km/s × a, and adding km to AU) is identified correctly. The Sun versus Earth distance caveat of ≤ 1 AU is right, and so is the "supports but does not prove" reasoning. 7,25 a fits Nov 2018 → Feb 2026.
- L1-09: the diameter ratio is 400, which gives 1,5·10¹¹ m. Each distractor's feedback is quantitatively right: apparent size about 100×, about 1000× and about 1/100 of the Moon's.
- L2-05: the 1,0 m point is 15,05 AU, closer to Uranus (Δ 4,15 AU) than to Saturn (Δ 5,47 AU). Jupiter is at 34,6 cm.
- L2-06 and L3-02: each order of magnitude follows the lesson's "noin 3" rule. 9,46·10²⁰ → 10²¹ gives Δ = 21; Planck → proton 20 > proton → human 15.
- L1-04: the lead atom 3,5·10⁻¹⁰ m and nucleus 1,4·10⁻¹⁴ m are realistic (1,2 fm · 208^{1/3} ≈ 7 fm radius). L1-10: MAFY radii give 109, with a 4 % tolerance for table variants.
- L1-06: one correct option. The distractor feedback agrees with the glossary's *malli* and adds the condition about air resistance.
- Every solution has the seven steps, is symbolic before substitution, and has rounding tied to the limiting datum. The reasonableness checks are real (orders of magnitude, light time to the Sun 8 min). The scale-marks figure gives n = −10 and −2 on gridlines.

## Scores
- Dimension 1 (physics accuracy): 5. Every answer recomputes and every model fits its situation, with its assumptions stated in the task.
- Dimension 6, physics consistency: 4. The only inconsistency is the Voyager starting distance, which differs from the course brief.
