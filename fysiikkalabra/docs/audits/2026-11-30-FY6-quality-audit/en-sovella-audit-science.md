VERDICT: FAIL
CONTENT-HASH: 1d512ee12420595c

## Blocking
- tasks.json:132 (fy6-s1 d, criterion `uncertainty`; inherited from fi) — "The slopes of the extreme lines differ by $\frac{2 \cdot 0.02\,\text{V}}{0.50\,\text{A}} = 0.08\,\Omega$, so … $R_\text{int} = (1.20 \pm 0.08)\,\Omega$". Each extreme line differs from the **best** line by 0.08 Ω, so the two extreme lines differ from each other by 0.16 Ω. The solution (solutions.md:139) states it correctly. A, **Minor**. — Fix: "The slopes of the extreme lines differ from the best line's slope by at most …".

## Polish
- solutions.md:117 (fy6-s1 c, Principle) — "Of the electric power, heat is produced both in the resistor and inside the battery". The Finnish says "siirtyy lämpönä" (is transferred as heat); "heat is produced" breaks guardrail P1 and contradicts the answer line's own "transferred as heat". Translation-specific, A/B, **Minor**. — Fix: "electric energy becomes internal energy both in the resistor and inside the battery, and it is transferred as heat to the surroundings".
- tasks.json:9 (fy6-s1) — "This slow change … is called creep of the reading. It is not the same thing as the drift velocity…". The standard English term for a slow change of a reading is *drift*. Calling it "creep" and then warning about "drift velocity" makes the aside more confusing than in the Finnish, and the aside (with solutions.md:137's 0.07 mm/s, checked: 0.073 mm/s) is not needed by any part. **Minor**. — Fix: delete both sentences, or say "slow drift of the reading".
- tasks.json:548 and solutions.md:333 (fy6-s4 d; inherited) — "it is still at 300 V" holds only if the capacitor was charged and has no bleed resistor. B, **Minor**. — Fix: "it may still be at nearly 300 V".

## Checked
- Every number in tasks.json and solutions.md is identical to the Finnish original (automatic diff). The only addition is "8.6 V" in *Also accepted*, which is correct.
- I recomputed all results independently (shared with the fi audit): 4.598 V and −1.194 V/A; 0.50 A, 2.0 W, 13 %; 2.5 A, 16.7 W, 1.76 A, 18.7 W, 4.29 A, 8.57 V; 1.8·10⁻⁷ N, 13.4 m/s, 14 %, 3.24·10⁻⁹ N; 14.85 J, 6.86 J, 46.2 %, 26.4 A, 0.30 A.
- Symbols renamed consistently ($R_\text{int}$, $R_\text{par}$); the conditions (constant lamp resistance, uniform field, ignored weight and drag, idealised body current) are kept.
- Energy in s3 c: "internal energy of the air increases … transferred further as heat" is correct.
- The rubric points add up as in fi.

## Scores
- Dimension 1 (physics correctness): 5 — every result is right.
- Dimension 6 (internal consistency, physics): 4 — the rubric's uncertainty detail and one "heat is produced" sentence disagree with the solution.
- Findings: 0 Critical, 0 Major, 4 Minor (A 1, A/B 1, B 1, wording 1).
