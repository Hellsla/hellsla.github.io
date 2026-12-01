VERDICT: FAIL
CONTENT-HASH: 2d8bc437a6bc72e9

## Blocking
- tasks.json:132 (fy6-s1 d, criterion `uncertainty`) — "Ääriviivojen kulmakertoimet poikkeavat toisistaan $\frac{2 \cdot 0{,}02\,\text{V}}{0{,}50\,\text{A}} = 0{,}08\,\Omega$, joten $R_\text{s} = (1{,}20 \pm 0{,}08)\,\Omega$". Tilting each end by 0.02 V changes the slope by 0.08 Ω **from the best line**; the steepest and the shallowest line then differ from *each other* by 0.16 Ω. As written, the ± does not follow from the text. The solution (solutions.md, *Epävarmuus*) says it correctly. A, **Minor**. — Fix: "Ääriviivojen kulmakertoimet poikkeavat parhaan suoran kulmakertoimesta enintään $\ldots = 0{,}08\,\Omega$".

## Polish
- tasks.json:9 and solutions.md:129 (fy6-s1) — the aside "Se ei ole sama asia kuin varauksenkuljettajien ajautumisnopeus…", with a drift-velocity calculation (0.07 mm/s, an electron density the task does not give), has nothing to do with the battery task and brings in a quantity none of the parts asks for. The number checks out (0.073 mm/s). **Minor**. — Fix: delete both sentences and keep the definition of ryömintä.
- tasks.json:548 and solutions.md:298 (fy6-s4 d) — "se on edelleen $300\,\text{V}$:ssa" holds only if the capacitor was charged and has no discharge resistor; the task does not say so. B, **Minor**. — Fix: "voi olla edelleen lähes $300\,\text{V}$:ssa".
- fy6-s3 a, *Järkevyys* — "kipinöintiä ei synny" holds under the stated homogeneous-field assumption; near a sharp nozzle edge the field is larger. C/B, **Minor**. — Fix: "homogeenisen kentän mallissa kipinöintiä ei synny".

## Checked
- I recomputed everything in one script. s1: least-squares fit −1.194 V/A and 4.598 V, largest residual 0.0197 V; c) 0.50 A, 2.0 W, 0.30 W, 13.0 %, $I_\text{k}$ 3.83 A; the drift tilt 0.06 Ω and the intercept shift +0.006 V (so "small effect on E" holds). s2: 2.5 A, 10.0 V, 16.7 / 8.3 / 5.0 W = 30 W; c) 1.76 A, 10.59 V, 18.7 W, 2.49 W; d) 2.0 Ω, 4.29 A, 8.57 V, 14.7 W. s3: 1.8·10⁻⁷ N, mg 2.2 %, 13.4 m/s, 14 %, 3.1·10⁻⁸ J, 3.24·10⁻⁹ N (1.8 % and 0.82×). s4: 14.85 J, 7.99 J, 6.86 J, 46.2 %, 26.4 A, 6.9 kW, 0.30 A, 1.5 m. All agree with answers.py and the text.
- Points: each part's criteria add up to the part's points (15, 15, 16, 14).
- Figures: the s1 voltmeter sits directly across the battery (ammeter outside it), the current runs + → −, the s1 model graph line goes through (0.10; 4.48) and (0.60; 3.88), and the s3 field points from +60 kV to the grounded plate.
- Scope: capacitor discharge only qualitative, no exponential; Coulomb, the uniform field, potential, internal resistance and the fuse are all FY6 contents.
- Energy wording follows P1 ("ilman sisäenergia kasvaa … siirtyy lämpönä").
- *Hyväksytään myös* covers the other methods (fit by calculator, $\frac{1}{2}QU$, $1-(U_2/U_1)^2$, $v=\sqrt{2ad}$).
- Significant figures are justified (the time span "noin 1,0 ms" limits s4 c to 26 A).
- Safety statements are exact (s4 d: the estimate is idealised, servicing needs a qualified person).

## Scores
- Dimension 1 (physics correctness): 5 — every result and model is right.
- Dimension 6 (internal consistency, physics): 4 — one rubric detail disagrees with its own solution.
- Findings: 0 Critical, 0 Major, 4 Minor (1 A, 2 B, 1 C/B).
