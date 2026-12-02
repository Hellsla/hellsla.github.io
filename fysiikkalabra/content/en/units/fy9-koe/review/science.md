VERDICT: PASS
CONTENT-HASH: 0b94217cb456d44d

Blocking:
None. The round-1 item is fixed. The "Better" answer now says "When air resistance is neglected and the body falls from rest" before it concludes that the speed depends only on the height. With that, ½mv² = mgh and v = √(2gh) are correctly conditioned. The "Weak" answer is now called weak because it "does not say what the speed depends on". That describes what it lacks for the question and no longer suggests the force explanation is wrong. The experimental example now says "releasing the body from rest", which is the condition h = ½gt² needs.

Polish:
- Experimental example: "timing from the moment of release" and "air resistance negligible (a small dense body)" would complete the model's conditions. This is C-level here and not a finding against the PASS.
- Carried, still open: in s1 *Hyväksytään myös*, accepting 214 W with precision "justified by the result of part a" contradicts the c rubric, which asks for two figures because of 18 N. In s3 c, the answer and *Hyväksytään myös* justify two figures partly by "the time 6.0 h". The task sets that time span ("six hours later"), so it is exact (NOTES §2); the mass 0.50 kg alone gives two figures.

Checked:
- The hash was 0b94217cb456d44d at the start and the end (`units.py hash fy9-koe --lang en`). Since the round-1 version, git shows that only those three sentences of unit.md changed. I still re-read the whole packet.
- I recomputed every number in one script with my own formulas, side by side with the stated values. That covers the fall example (9.90 m/s, 35.7 km/h), the worked example (4.725 kWh; estimate 18 MJ; 2.4 h at 2 kW), the time budget (360 min), the hook and "Two answers" (71.1 N; 7.1 N gives 0.111 m/s²), and pred-3, pred-4 and pred-6. It also covers all 12 numeric review-test answers with every listed mistake value (including t8 −236.25, t12 11.57, t19 58.75 and t24 91.2/364.7) and check-2. For the task set it covers s1 a–e (36 198.9 J, 134.07 W, 214.07 W, 262.7 kJ, 12 %, 321 kJ at 18 %) and s2 (least-squares k = 2.490 Ω/m, b = 0.409 Ω, line points 0.91 and 2.90 Ω, ρ = 4.89·10⁻⁷ Ω m, single-point 8.93·10⁻⁷, copper 0.017–0.10 Ω). It covers s3 (1.455 W, ΔT 65/50 K) and s4 (86.2 %, 97 s, 1.9 %). All agree within rounding, and answers.py prints the same values.
- The graph figure is to scale: its line gives a slope of 0.62 m/s, x(1.0 s) = 1.03 m and x(5.0 s) = 3.51 m.
- Every choice item has exactly one correct option, and the distractor feedback is physically right. Rubric points add up (15/16/14/16). Every criterion asks only for what its task gives. The scope stays within FY1–FY8.
