VERDICT: PASS
CONTENT-HASH: e490c0b0528465b9

## Blocking
- none.

## Polish
(Carried over from round 1; the text they concern is unchanged.)
- solutions.md, fy5-s4, also accepted, part d — the intensity method replaces the first criterion's step, but that tick is not listed, so a student could lose a point — name it, and let the criterion accept 94 dB from I₂ = 4I₁.
- solutions.md, fy5-s3, also accepted, part b — a calculator fit earns the slope tick, whose text asks for two points — widen it as in fy5-s2 b.
- tasks.json, fy5-s1 b — the 4 % tolerance reaches 2.6 t, which the solution rejects — use 2579 and a smaller tolerance.
- solutions.md, fy5-s3 c — 0.02 s in T is 0.02–0.03 s² in T², close to the intercept 0.028 s² — rest the conclusion on the observed scatter (at most 0.005 s²).
- tasks.json, fy5-s4 — 20.0 °C is given for the tuning, not for the recorded signal that b uses with 343 m/s — say so.
- solutions.md, fy5-s3, also accepted, part d — the Finnish condition is missing (the student says and justifies that the spring's mass is ignored) — add it.

## Checked
- Round 2. The committed version gives the round 1 PASS hash, and the diff from it is one sentence: fy5-s3 d now asks for "a model that also explains the deviation in part c".
- The new sentence is right: the deviation (intercept 0.028 s²) is explained by the spring's moving mass, so the task still asks for the effective mass, now without giving it away.
- Recomputed: 0.433 m/s with a third of the spring's mass (265 g), 0.434 m/s with the graph's 14 g (264 g), 0.446 m/s with a massless spring. The first two round to 0.43 m/s.
- It agrees with part c, the solution ("the model of the problem"), the three criteria and the accepted answers (14 g in full; a massless spring two points of three, because it does not explain the deviation).
- A hook-mass explanation in part c, which is accepted, leads to the same model and answer.
- Not recomputed in this round: the other tasks, answers.py and the figures, all unchanged since the round 1 PASS.
- practice.py check: OK. The hash was the same at the start and the end.
