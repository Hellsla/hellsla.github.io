VERDICT: PASS
CONTENT-HASH: 30c6af0739be5b9a

## Blocking

## Polish
- content/fi/FY5/fy5-3/exercises/solutions.md:135 — L1-07 now says only "kaksi merkitsevää numeroa" with no reason (house rule 7 asks for one) — add for example "riittää tässä, koska tulos on tasan 0,020 s".
- content/fi/FY5/fy5-3/exercises/solutions.md:203 — the L2-06 check still uses 3075 m/s while the substitution row now ends in 3074,5 m/s — use 3074,5 in both (the product 2,649·10⁸ m is unchanged).
- content/fi/FY5/fy5-3/exercises/solutions.md:331 — L1-12: 6357 km is the polar radius and does not apply at the equator — vary only T, 464…465 m/s (carried over, not part of this diff).

## Checked
- Judged the diff only: the `mistakes` of the numeric tasks and the solutions of L1-06, L1-07 and L2-06.
- Every mistake value recomputed from its wrong model: L1-01 0,4167 (r/T) and 1,309 (half the circumference); L1-02 3; L1-03 4; L1-04 7,5; L1-05 3838; L1-08 0,03333; L1-10 0,754 (point A) and 2,513 (the edge); L2-01 0,06375; L2-02 11,97; L2-04 169 and 65; L2-07 32; L2-08 3,77; L3-01 6,356; L3-02 0 and 20; L3-03 3,076 and 7,691.
- Each feedback names the error that gives its value; none lies within 5 % of the right answer.
- L1-06: "koska kappaleen etäisyys keskipisteestä ei kasva" is the right reason; the old one argued about a velocity's direction from a missing force.
- L2-06: 2π · 42,16·10⁶ m / 86 160 s = 3074,50 m/s, so 3074,5 m/s is right and rounds to 3,07 km/s, the key.
- The answers of the changed tasks recomputed; answers.py and exercises.json agree.
- Hash the same at the start and the end.
