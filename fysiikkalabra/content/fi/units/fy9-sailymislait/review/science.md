VERDICT: PASS
CONTENT-HASH: d2a4679eae9426f4

## Blocking
(none)

## Polish
- [Minor] Two places say kinetic energy "katosi"/"katoaa": s5 b model answer ("liike-energiasta katosi kokeessa 2 noin puolet") and the Tutki line of teacher.md. The unit's point is that energy does not vanish, so "muuttui sisäenergiaksi" would match the other texts. This is wording, not an error.
- [Minor] teacher.md, Nopeat: the ice-road extra question gives "Reaktiomatka noin 19 m" but states no reaction time (19 m assumes t_r ≈ 0,86 s from s3). Name that value in the question.
- [Minor] s3 d's "kitkakerroin" μ = a/g does not say sliding or maximum static. The unit text says "lukkojarrutuksen rajalla", so this is fine at this level (C).

## Checked
- I recomputed every number with my own formulas in one script, side by side with the stated values. All agree within rounding.
  - The hook, the aineisto (41,7 %, its mistakes, jousi 2 %, kumi 25 %), every Sovella choice and numeric task with its mistakes, tarkistus-2 and the teacher's ice estimate.
  - Long tasks s1–s8, all parts. In s3 my least-squares fit gives t_r 0,864 s and a 6,26 m/s², and the line passes through (10; 1,66) and (25; 2,86). The s5 deceleration check is 0,011 m/s².
- Figures:
  - The catalog values of fy4-8/palkit-asteikko, fy4-9/tarkistus-kolmio and fy4-9/pysaytys match the tasks.
  - The collision figure is to scale.
  - The unit text's derivations are symbolic first and correct, including the stated condition for the wind formula.
- Choices: each has exactly one correct option. The distractor feedback is right, and the condition for conservation of momentum is always stated.
- Rubrics:
  - Every part's points add up, and the total of 124 matches teacher.md.
  - Every criterion asks only what its task gives.
  - "Hyväksytään myös" covers the other routes.
- Guardrails:
  - "lämmöksi" appears only in s5's quoted misconception.
  - ΔU = cmΔT has its condition, and the efficiency limit is right.
  - The fit and extrapolation wording follows the guardrails.
- Scope: FY4, plus FY1-4 and FY3-6 where linked. No later-course physics.
- Hashes were the same at start and end: unit d2a4679eae9426f4, practice fb2853d99923d90c.
