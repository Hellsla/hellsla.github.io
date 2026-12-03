VERDICT: PASS
CONTENT-HASH: e32d0edc57e6f185

## Blocking
None.

## Polish
- Variety: s1 b, s2 a, s7 b and s8 d all ask for the work of a resistive force as an energy difference. s1 d and s7 d both test that mass does not matter. Swapping s7 d for something else, such as a sled on a different slope with a given friction force, would add variety.
- s7 and s8 reuse FY4 figures and have the usual a-d ladder. They are less "unfamiliar" than s1-s6, but the figure must be read to get the data, so they still meet the criterion.
- s4 c is marked "word" but also needs a computation (power about 9,5 MW). Its 5 points should say how many are for the number.
- Load: 124 points over 8 tasks is more than one lesson. teacher.md already lets the fast pairs go straight to s3, so state in the intro that the tasks are chosen from, not all done.
- s1 c: "use the GPS reading" is given as a hint. The task text itself is clearer if it says the 15,0 m/s is the speed just before the brake.

## Checked
- All 8 tasks demand independent application. Each is a new but authentic case: zip line, curling, braking test, power plant claims, a student's flawed conclusion, pile driver, sled, football. No title or part text names a formula or model.
- Rising demand within tasks: s1 goes from a frictionless idealisation, to the work of resistance, to impulse, to evaluating a claim. s2 and s6 chain their parts with correct numbers (I recomputed s2: mu about 0,010, v2' = 0,57 m/s, s about 1,6 m; s6: v = 3,43 m/s, common speed 2,61 m/s, loss 4,9 kJ, heating about 7 K after 50 blows).
- s3 (20 p) is a real linearisation task: it gives data, asks for a graph, a new quantity s/v0, reading the slope, a model-based extrapolation and an uncertainty estimate. Its data fit t_r about 0,86 s and a about 6 m/s^2, which are realistic.
- s5 is an authentic error-analysis task. The percent changes of -11,9, -6,3, -3,7 and -2,9 % are largest at the slowest speed, which fits constant rolling resistance. The model answer says so, and part c asks for a design improvement. This is strong experimental-reasoning work.
- s4 claims are well chosen: claim 1 is false (P is proportional to v^3, so about +238 %), claim 2 is half true, and claim 3 is true (both +33 %).
- Rubrics: criteria are specific, and points go to concept, equation, calculation, units and reasonableness. None go to irrelevant things. Common mistakes are real (using the wrong mass, friction "disappearing" momentum, repeats instead of fixing the systematic error).
- Model solutions use a consistent given/asked/principle/formula/substitution/answer/reasonableness layout, with significant figures justified. They are learnable.
- Finnish easy language is plain and short-sentenced.
- docs/coverage/FY4.md: it lists no gaps, and this set does not claim to close any. FY4 cannot be judged by this unit alone, and nothing here contradicts it.
- practice.py check: OK. The hash comes from `scripts/units.py hash fy9-sailymislait --lang fi-easy`. `practice.py hash` printed an empty-input hash for a unit, so it was not used.
