VERDICT: PASS
CONTENT-HASH: 374f22f2ce2da49e

## Blocking
None. The four findings of the previous report are fixed.

## Polish
- solutions.md, k4 b and k5 c: the newly asked questions (where the rest of the energy goes; does the water boil) are answered only under Järkevyys. Add them to Kysytty and Vastaus.
- tasks.json, k7 e, tick 4 wants the reason why the emissions are nearly equal, but the part only says "arvioi väitettä". Adding "Perustele." would ask for it openly.
- solutions.md, k5 d: say why 51,8 m becomes 51 m (an upper limit is rounded down, B 1028).
- tasks.json, k2 d, tick 3 also wants the extrapolation reason, which the question does not ask.
- tasks.json, k7 d, tick 3 compares with the windows' lifetime, which is not given.

## Checked
- Delta since 74752e188a60096e: two statements, two criteria and the k4 d rows. The packet predates the last re-break of k4 d into aligned rows; that diff was read too, and its numbers are unchanged.
- k4 b now asks where the rest of the energy goes; tick 4 matches.
- k5 c now asks whether the water boils; 325 kPa > 169 kPa, so it does not. Tick 4 matches.
- k7 a, tick 4 asks only for the outer walls (56 W/K against 40 and 25): matches the question.
- k7 e, tick 4 no longer needs Finland's electricity mix; its reason is right: two thirds of the heat comes from the ground, 284 kg against 296 kg.
- k4 d: 8 + 167 + 78 ≈ 250 kJ; symbols and substitutions agree.
- All other numeric answers recomputed in an independent script: agree with answers.py. Points of the changed parts unchanged (4, 4, 4, 4).
