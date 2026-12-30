VERDICT: PASS
CONTENT-HASH: 0cb1603e1d0bd689

## Blocking
None.

## Polish
- fy1-s1 d, tick 1: the interval is 0.4-2.0 s only, though part b also accepts points from 0.6 s (as before).
- fy1-s1 b: the solution accepts a slope from a software fit, but the graph_read tick asks for two points read from the line (shared text, not changed here).

## Checked
- Delta review of the rubric only, against main: every other field of tasks.json is unchanged (compared by script), and solutions.md and the shared criteria texts are the same as on main. No page or capture was viewed.
- Points: every tick is 1 point, each part has the same points as before, total 41 (12 + 15 + 14).
- Recomputed from the task tables: fit 0.800 m/s (t from 0.4 s) and 0.799 m/s (t from 0.6 s), constant term -0.16 m, 7.8 m at 10 s; means 2.37 s and 2.40 s, half ranges 0.08 s and 0.07 s, difference 0.03 s. The ticks agree.
- s1: each tick is asked by its part and shown in the model answer.
- s2 a: four weaknesses, each with a reason and a fix, as the task asks. b and c agree with the solution, also when the standard error is used.
- s3: the six 2-point criteria are each split into two acts; the only content dropped is the word "correctly" for the calculated result.
- Translation: every tick was read against the Finnish one; act, numbers, units, tags and keys agree.
- fy1-s1 d, tick 1 was re-read after its interval was restored to 0.4–2.0 s: it says the same as the Finnish tick, and `practice.py check FY1` passes.
