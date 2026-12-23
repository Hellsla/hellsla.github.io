VERDICT: PASS
CONTENT-HASH: f12a872d12e118b8

## Blocking

## Polish
- content/fi-easy/FY5/fy5-3/exercises/solutions.md:135 — L1-07 says only "kaksi merkitsevää numeroa" with no reason (house rule 7 asks for one) — add for example "Se riittää, koska tulos on tasan 0,020 s" (not part of this diff).
- content/fi-easy/FY5/fy5-3/exercises/solutions.md:203 — the L2-06 check still uses 3075 m/s while the substitution row now ends in 3074,5 m/s — use 3074,5 in both (the product 2,649·10⁸ m is unchanged).
- content/fi-easy/FY5/fy5-3/exercises/solutions.md:331 — L1-12: 6357 km is the polar radius and does not apply at the equator — vary only T, 464…465 m/s (carried over).

## Checked
- Judged the diff only: the `mistakes` of the numeric tasks and the solutions of L1-06 and L2-06.
- Every mistake value recomputed from its wrong model; all agree and are the same as in the Finnish set (0,4167, 1,309; 3; 4; 7,5; 3838; 0,03333; 0,754, 2,513; 0,06375; 11,97; 169, 65; 32; 3,77; 6,356; 0, 20; 3,076, 7,691).
- Each simplified feedback names the error that gives its value; none lies within 5 % of the right answer.
- L1-06: "koska kappaleen etäisyys keskipisteestä ei kasva" is the right reason; the old one argued about a velocity's direction from a missing force.
- L2-06: 2π · 42,16·10⁶ m / 86 160 s = 3074,50 m/s, so 3074,5 m/s is right and rounds to 3,07 km/s, the key.
- L3-03: the chain moves both sprockets at the same rim speed, so the smaller rear one turns more often (2,5 1/s against 1,0 1/s); the feedback leads there.
- Answers, units, tolerances and figure ids are the same as in the Finnish set (compared by script).
- Hash the same at the start and the end.
