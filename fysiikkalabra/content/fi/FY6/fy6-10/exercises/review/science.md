VERDICT: PASS
CONTENT-HASH: 7c2a48b9643ae58e

## Blocking
- none

## Polish
- none

## Checked
- Round 2. Hash 7c2a48b9643ae58e at start and end.
- Blocking of round 1 fixed: the L3-01 hint (value 0, fires when |v| ≤ 0.02) now also tells a student with a very small number to check the unit, so the right force left in newtons (0,00072) gets the right advice; the part about directions stays true for 0. en and fi-easy are fixed the same way.
- Since round 1 exercises.json differs only in that one hint text; solutions.md and answers.py are unchanged. The lines below are from round 1 and still hold.
- Scope: only commit 91f30cc2 (the `mistakes` hints). The other differences in the packet come from the base pull request, which another session reviews; not judged here.
- All 13 tasks with hints recomputed in one script from the task data: the right answer agrees with the key, and every hint value is what the described error gives.
- No hint window reaches the right answer or the "Lähellä" band; en and fi-easy have the same values.
- L2-01: 0,4045 is r² = 4,04·10⁻³ m² multiplied by 100, so "neliön" is right. L3-04: 7,293 cm lies between the charges, where both forces point the same way.
- L3-05: 20,44 nC follows from r = L sin θ instead of 2L sin θ.
