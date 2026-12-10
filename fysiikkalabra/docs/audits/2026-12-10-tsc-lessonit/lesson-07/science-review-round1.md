VERDICT: FAIL

Science review, TSC Lesson 7 · Engineering Lab I: Build (`jaksot/transatlantic/lessons/lesson-07.json`), 2026-12-10. I recomputed every number in my own script, using my own formulas.

## Major

- **sol-ex4 (c), A (the answer misses the target the task sets).** The limit is $q \le (V/t-\ell)/n = (7.2-1.0)/3\,\text{L/day} = 2.07\,\text{L/day}$. The stated answer "$2.1\,\text{L/day}$ instead of $2.5$, about $0.4\,\text{L}$ less" gives $36/(3\cdot2.1+1.0) = 4.93$ days, which is under the $5.0$ days the task asks for. An "at most" value is rounded down (house rule, NOTES.md §2): $2.0\,\text{L/day}$, that is at least $0.5\,\text{L/day}$ less (check: $36/7.0 = 5.14$ days). Another option is to keep $2.07$ and $0.43\,\text{L/day}$ with three figures. Also change the closing Check, which only compares $5.0$ with $4.8$ and never tests the answer against the target.

## Minor

- **sol-ex5 (b), internal consistency.** The answer line says "about $2.1\cdot10^{4}$ times $g$ (three significant figures as the data have …)". That is two figures, and the chain above it gives $2.12\cdot10^{4}$. Give $2.12\cdot10^{4}$, or say why two figures.
- **sol-ex5 Principle, B (causality).** "Setting this equal to $2gR$ shows that the speed needed does not depend on the mass". The independence from mass comes from $v^2 = 2gR$ itself (energy per unit mass). Equating it with $v^2 = 2aL$ only gives $a$. Move the clause, or say "the mass cancels already in $v^2 = 2gR$".
- **challenge / work-activities, internal consistency.** The challenge takes $3+3+2\,\text{min}$. None of the 75-minute budgets includes it ($10+55+10$, wrap-up $7+3$), and the work list says only that it "comes after". The pedagogy reviewer should decide where it fits in the lesson.

## Checked

- ex1: $P = UI = 0.20\,\text{W}$; $t = Q/I = 50\,\text{h}$; $Q = It = 2.88 \to 2.9\,\text{Ah}$ (rounded up, which is safe for an "at least" value). The check agrees.
- ex2: $235\,\text{g}$, margin $15\,\text{g}$ ($6.0\,\%$), $265\,\text{g}$ with the camera. The camera may be at most $15\,\text{g}$. Correct.
- ex3: $71\,\text{min}$, $16\,\text{min}$ over the budget, $53\,\text{min}$ without the feature, $2\,\text{min}$ left. Correct.
- ex4 (a) $4.8$ days and (b) $36/8.5 = 4.24 \to 4.2$ days are correct. $R = 7.2\,\text{L/day}$ is correct.
- ex5: $a = gR/L = 2.08\cdot10^{5}\,\text{m/s}^2$; $R/L = 2.12\cdot10^{4}$; $L = R/10 = 637\,\text{km}$. $v = \sqrt{2gR} = 11.18\,\text{km/s}$, which matches the NASA value $11.186\,\text{km/s}$. The conditions are stated: air ignored, constant acceleration, start from rest. Ignoring Earth's rotation is a simplification that suits the level.
- ex6: 1 run against $9/10 = 90\,\%$. The claim is limited to the conditions and the number of runs. Fair-test reasoning is correct.
- Exit ticket item 2: $1.5\,\text{Ah}/0.030\,\text{A} = 50\,\text{h}$. Correct.
- Time budgets: $4+6 = 10$, $5+30+8+12 = 55$, $10+55+10 = 75$. Figure 2 is to scale: $9.45$ px per min, so the boundaries at $5$, $35$, $43$ and $55\,\text{min}$ are correct. Figure 1's labels match its alt text.
- Safety: at most $5\,\text{V}$ (USB or batteries), no mains, no soldering, no heating. "Part warm → supply and ground may be swapped" is a correct cause.
- Units are in LaTeX with decimal points, and $g = 9.81\,\text{m/s}^2$ is used throughout.
- Sources: the Book Club table only connects each book to an exercise and makes no physics claims.
