VERDICT: FAIL
CONTENT-HASH: 9531f6927031d399

## Blocking
- tasks.json:132 (fy6-s1 d, criterion `uncertainty`; inherited from fi) — "Ääriviivojen kulmakertoimet poikkeavat toisistaan … $= 0{,}08\,\Omega$. Pelkän hajonnan perusteella $R_\text{s} = (1{,}20 \pm 0{,}08)\,\Omega$." Each extreme line differs from the **best** line by 0.08 Ω, so the two extreme lines differ from each other by 0.16 Ω; the solution says it correctly. A, **Minor**. — Fix: "poikkeavat parhaan suoran kulmakertoimesta enintään …".

## Polish
- tasks.json:85 (fy6-s1 c, task text) — "Kuinka suuri osa pariston koko sähkötehosta siirtyy lämpönä pariston sisäiseen resistanssiin?" The Finnish has "sisäisessä resistanssissa". *Into* the resistance turns the direction around: electrical energy goes into the resistance and leaves it as heat. Translation-specific, A, **Minor**. — Fix: "…muuttuu sisäenergiaksi pariston sisäisessä resistanssissa" or keep the fi wording "siirtyy lämpönä pariston sisäisessä resistanssissa".
- tasks.json:9 and solutions.md:119 (fy6-s1; inherited) — the aside on "ajautumisnopeus" (drift velocity) adds a concept no part needs and is a hard word load for an S2 reader (NOTES §12: only what the task needs). **Minor**. — Fix: delete it and keep the definition of ryömintä.
- tasks.json:548 and solutions.md:284 (fy6-s4 d; inherited) — "Se on edelleen 300 V:ssa" holds only if the capacitor was charged and has no discharge resistor. B, **Minor**. — Fix: "Se voi olla edelleen lähes 300 V:ssa".

## Checked
- Every number in tasks.json and solutions.md is identical to the Finnish original (automatic diff, figures excluded).
- I recomputed all results independently (same script as the fi audit): s1 4.60 V, 1.2 Ω, 2.0 W, 13 %, ±0.08 Ω and 0.06 Ω; s2 2.5 A, 16.7 W, 18.7 W, 4.29 A, 8.6 V; s3 1.8·10⁻⁷ N, 13.4 m/s, 14 %, 3.2·10⁻⁹ N; s4 14.85 J, 6.86 J, 46.2 %, 26.4 A, 0.30 A.
- The shorter sentences keep every condition: constant lamp resistance, uniform field, weight and drag left out in s3 b, the fuse's operating time simplified, the body current an idealised estimate.
- Guardrail P1: "ilman sisäenergia (ilman hiukkasten energia) kasvaa … siirtyy lämpönä" is right, and the added gloss suits S2.
- The rubric points add up as in fi; *Hyväksytään myös* is complete.

## Scores
- Dimension 1 (physics correctness): 5 — every result is right.
- Dimension 6 (internal consistency, physics): 4 — one rubric detail against its solution, and one direction slip in translation.
- Findings: 0 Critical, 0 Major, 4 Minor (A 2, B 1, scope/language 1).
