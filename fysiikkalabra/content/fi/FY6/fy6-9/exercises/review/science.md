VERDICT: PASS
CONTENT-HASH: 58ba194db60d32da

## Blocking
- none

## Polish
- none

## Checked
- Round 2. Hash 58ba194db60d32da at start and end.
- Blocking of round 1 fixed: the L2-06 hint (value 11.1) now says "resistanssien sisäenergiaksi muuttuvaa osaa", as the task, its solution and the guardrail do; en and fi-easy are fixed the same way.
- Since round 1 exercises.json differs only in that one hint text; solutions.md and answers.py are unchanged. The lines below are from round 1 and still hold.
- Scope: only commit 91f30cc2 (the `mistakes` hints). The other differences in the packet come from the base pull request, which another session reviews; not judged here.
- All 11 tasks with hints recomputed in one script from the task data: the right answer agrees with the key, and every hint value is what the described error gives.
- No hint window reaches the right answer or the "Lähellä" band; en and fi-easy have the same values.
- The two graph tasks (L1-05, L2-08): the hint values follow from the drawn steps; 5,5 Ah and 94,35 Wh are the axis readings taken as durations.
- L2-06: 12,6 Wh is the energy the charger gives and 11,1 Wh the part EIt, as the hints say.
