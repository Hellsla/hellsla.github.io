VERDICT: PASS
CONTENT-HASH: 465b2f94eac9e2a6

## Blocking

## Polish
- `exercises/solutions.md:117` (L3-01) — "yhden desimaalin tarkkuudella" gives no reason, though the levels are whole decibels; a student who rounds the total to 85 dB answers 5 dB and is rejected — give the reason (the difference of levels is computed from unrounded values), or ask for one decimal in the task.
- `exercises/exercises.json` (L2-05) — the window also accepts the first doubling alone (6.1 dB) and the model value 6.02 dB, so the check does not show that the mean was computed. The solution shows it.
- `exercises/exercises.json` (L3-04) — ±5 % also accepts the power from one reading at 5, 10 or 20 m instead of the mean of four. Part c asks for the reason, so the solution covers it.

## Checked
- Delta: the packet's diff was judged in the context of its task and solution; the rest of the set was not reviewed again.
- L3-01 recomputed: crowd 42 + 10 lg 12 000 = 82.79 dB; with the 80 dB announcement 84.63 dB; rise 4.63 dB. Key, solution and answers.py agree.
- Window 4.54–4.72 dB: 4.6 and 4.63 accepted; 5.8 (crowd + 3 dB), 3.0 (announcement + 3 dB) and 2.8 (crowd alone) rejected. The earlier Blocking item is resolved.
- The solution adds intensities, not levels, and states the sources' independence.
- The reasonableness check is right: the total is less than 3 dB above the louder source.
- Hash the same at the start and the end.
