VERDICT: PASS
CONTENT-HASH: 049d6110ec8ce1a0

Blocking:
None. The only change since the round-2 PASS (0b94217cb456d44d) is the last item of *Common mistakes*: "More answers are left than are allowed, so only the lowest-scoring ones are counted." The rule under *Limits and rules worth knowing* says the score is counted from the allowed number of answers with the lowest points, and the new item agrees with it. The old wording contradicted it; the change removes that inconsistency.

Polish:
- Carried, still open: in s1 *Hyväksytään myös*, accepting 214 W with its precision "justified by the result of part a" contradicts the c rubric, which asks for two figures because of the 18 N force.
- Carried, still open: in s3 c, the answer and *Hyväksytään myös* justify two figures partly by "the time 6.0 h". The task sets that time span ("six hours later"), so it is exact (NOTES §2). The mass 0.50 kg alone gives two figures.
- Experimental example: adding "timing from the moment of release" and "air resistance negligible" would complete the conditions of h = ½gt². (C-level.)

Checked:
- `units.py hash fy9-koe --lang en` gave 049d6110ec8ce1a0 at the start and at the end.
- Full re-read of unit.md, inquiry.json, teacher.md, tasks.json, solutions.md and answers.py. One script recomputed every number with my own formulas beside the stated ones. That covers the fall (9.90 m/s, 35.7 km/h), the worked example (4.725 kWh; estimate 18 MJ; 2.4 h at 2 kW), the time budget (sums to 360 min), the hook and "Two answers" (71.1 N; 7.1 N gives 0.111 m/s²), and pred-1/3/4/6. It also covers all 12 numeric review-test answers with every mistake value and check-2. For the task set it covers s1 a–e (36 198.9 J, 134.07 W, 214.07 W, 262.7 kJ, 12 %, 321 kJ at 18 %) and s2 (k = 2.490 Ω/m, b = 0.409 Ω, ρ = 4.89·10⁻⁷ Ω·m, single-point 8.93·10⁻⁷). It also covers s3 (1.455 W) and s4 (86.2 %, 97 s, 1.9 %). All agree, and answers.py prints the same values.
- Every choice item (pred-1…6, the 12 choice items of the review test, check-1) has exactly one correct option, and each distractor's feedback is physically right. Rubric totals: s1 15, s2 16, s3 14, s4 16. Every criterion asks only for what its task gives. The scope stays within FY1–FY8, and P1 wording holds (energy becomes internal energy).
