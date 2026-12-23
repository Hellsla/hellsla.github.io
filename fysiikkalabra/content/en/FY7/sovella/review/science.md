VERDICT: PASS
CONTENT-HASH: b4959a7ffbda3e44

## Blocking
None.

## Polish
- fy7-s4 b, third criterion: "billet" is called "slab" everywhere else in the task; use "slab".
- fy7-s3 c, rubric `conclusion`: the detail adds the 110 kV voltage drop, which part c does not ask for (carried over).
- fy7-s3 e: the force from effective currents is the time average; add "on average" (B, minor, carried over).
- fy7-s2 e: "felt most on an uphill" assumes full lamp power at low speed (B, minor, carried over).

## Checked
- Delta review: the diff since 88dd137528 changes one sentence in solutions.md (s2 e, Principle) and one rubric detail in tasks.json (s4 d). No number, unit, formula, answer or point changes.
- s2 e: "The efficiency gives the fraction of the dynamo's input power that reaches the light" is the correct definition, η = P_lamp : P_in, and agrees with the formula rows, the rubric and P_in = 3.0 W : 0.60 = 5.0 W, F = 0.955 N.
- s4 d: the cause (radiation, rolls, air) now stands first; the mechanism and direction (surface cooler than the interior) are unchanged and agree with the solution and the Finnish detail.
- Main answers of all five tasks recomputed from the task data with own formulas (s1 b–e, s2 a–c and e, s3 a–e, s4 a and c–e, s5 b–d): they agree with the solutions.
- practice.py check: OK, 5 tasks, 83 points. Hash b4959a7ffbda3e44 at the start and the end.
