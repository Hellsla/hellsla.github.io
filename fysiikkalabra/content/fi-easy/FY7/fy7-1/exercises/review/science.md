VERDICT: PASS
CONTENT-HASH: 61b3cabe5e06b3c8

## Blocking
None.

## Polish
- exercises.json:186 (L2-02, mistake 78) — the task has three components of one field, not several fields (carried over) — "Kentät ovat kohtisuorassa." → "Komponentit ovat kohtisuorassa."

## Checked
- L2-02 recomputed from the task text: √(12² + 18² + 48²) = √2772 = 52.65 µT → 53 µT; it agrees with answers.py, the key and the solution. Close to Finland's 52 µT, so the data are realistic.
- L2-02 mistakes: 78 = 12 + 18 + 48; 21.6 = √(12² + 18²), the third component left out. Leaving out B_y gives 49.5 µT, now outside the ±2 % tolerance.
- L2-06: desk √(31² + 28² + 62²) = √5589 = 74.76 µT → 75 µT, about 25 µT above 50 µT; window 48.5 and sofa 50.6 µT unchanged. All three desk components differ from the other places, as the answer says.
- No old value (49.7, 70.7, 2473, 5001) is left in the set.
- The other mistake values recomputed: 51.19 = 53 sin 75°; 62 = 14 + 48; 12.82 = 53 cos 76°; 29.25° = atan(14/25); 231.2 = 52/cos 77°; 25.02° = atan(14/30); 36.87° = atan(15/20); 39 = 14 + 25. Each feedback names the right error.
- Figure description (two magnets): the field lines no longer "start" from the magnets, so it does not give away which poles face; right.
- L3-02: the clip is heated and cools, passive: the same physics, no instruction to use a flame.
- Answers, tolerances, mistake values and the numbers of the solutions are the same in fi, en and fi-easy (compared by script).
- Delta review of the diff and the solutions it touches. Hash 61b3cabe5e06b3c8 at the start and the end.
