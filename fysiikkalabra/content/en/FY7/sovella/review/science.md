VERDICT: PASS
CONTENT-HASH: f8ba644675820dbf

## Blocking
None.

## Polish
- fy7-s5 d, new accepted alternative (solutions.md): it earns the tick "separates the maxima ... and wrote down the angle difference", but gives no angle difference, which the task now asks for. The method itself is sound. Add one, e.g. helium red 667.8 nm at about 23.6° against hydrogen red at 23.2°.
- fy7-s1 e, model answer: "there are certainly such ions" is stronger than the new task text ("can be as much as 10 %"); write "there can be".
- fy7-s3 d: in m = ρlA, ρ is density, but in part a it is resistivity; part e writes ρ_Al (carried over).
- fy7-s1 e: the 27.3 kV alternative omits the comparison with the 10 % variation that its tick requires (carried over).
- fy7-s2 e: "felt most on an uphill" assumes full lamp power at low speed (B, minor, carried over).
- fy7-s4 b, third criterion: "billet" is "slab" elsewhere in the task (carried over).

## Checked
- Scope: delta, the diff of tasks.json and solutions.md since 9aeae7cdca.
- s1 e: "smaller or greater than planned" removes the ambiguity of "varies by 10 %". m10 : m11 = 0.9095, so 9 % less energy lies inside the 10 % limit.
- s2 e: the task now states that the lamp takes 3.0 W at the speed of part b, which the solution needs (the no-load voltage there is 9.9 V, not 6.0 V). Recomputed: 3.0 W : 0.60 = 5.0 W, F = 5.0 W : 5.236 m/s = 0.955 N, so 0.95 N stands.
- s5 d: the task now asks for the angle difference that the rubric required. Recomputed for 587.56 and 588.99 nm: 20.64° and 20.70° (0.05°) in the first order, 44.84° and 44.97° (0.14°) in the second. Agrees with the solution.
- s5 d alternative: other helium lines do tell helium from sodium, since the lamp is a hydrogen lamp.
- The new intro sentence on reasonableness matches the rubrics' criterion.
- The English set says the same physics as the Finnish one in every changed line; the numbers of tasks.json agree field by field (script).
- practice.py check run: no errors. Hash f8ba644675820dbf at the start and the end.
