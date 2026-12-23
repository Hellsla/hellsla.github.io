VERDICT: FAIL
CONTENT-HASH: f8ba644675820dbf

## Blocking
1. **A, fy7-s3: power "becomes heat".** This breaks the guardrail "Energy into heat, never lämmöksi" (FY3–FY9, task texts included): the energy becomes internal energy. The Finnish says "muuttuu sisäenergiaksi" in all three places.
   - tasks.json, s3 text, NYT: "Part of this power becomes heat in the transmission line" -> UUSI: "Part of this power is changed into internal energy in the transmission line"
   - tasks.json, s3 a, NYT: "How much power is converted into heat in the line" -> UUSI: "How much power is changed into internal energy in the line"
   - solutions.md, s3 a Principle, NYT: "The power converted into heat in the resistance of the line" -> UUSI: "The power changed into internal energy in the resistance of the line"

## Polish
- tasks.json, s4 b criterion 3, NYT: "the large radiated power of the billet" -> UUSI: "the large radiated power of the slab".
- solutions.md, s2 e Reasonableness: a dynamo's power falls at low speed. NYT: "When riding more slowly the same power requires a larger force" -> UUSI: "If the light takes the same power at a lower speed, the force is larger"
- solutions.md, s5 d Improvements: the second order exists only if $d \ge 2\lambda$, that is, up to about 850 lines/mm for the yellow lines. After "A grating with more lines, in which the angles are larger," a short note would help.

## Checked
Full review; no earlier report used.
- Read in full: tasks.json (s1–s5, all criteria), solutions.md (every part, accepted alternatives, common errors), figures.json, answers.py, the scope in the packet, docs/physics-guardrails.md.
- Viewed all six rendered figures. Force diagram s1: F_m up, F_s down, equal lengths, upper plate positive, velocity not drawn as a force: right.
- Computed with my own script: s1 b–e; s2 a–c, e, and the gradient comparison; s3 a–e, including area, diameter, masses, forces and weight per metre; s4 a, c, d (±36 K), e with the reinforced and weakened wavelengths; s5 a–d, all six angles from the 600 lines/mm model, the ±3 nm and the helium and sodium angles in both orders. All agree. Points equal the sums of the criteria.
- Judged by reasoning: s1 a, s2 d, s3 d, s4 b, s5 e. Scope: no later-course physics.
- Not read: figures.py, carry.tsv; the Finnish only for the sentences on heat and the slab.
