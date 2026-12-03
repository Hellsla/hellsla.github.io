VERDICT: PASS
CONTENT-HASH: 79c2e65a6cd6b546

## Blocking
(none)

## Polish
- exercises.json L2-08 over-precise-answer feedback (about line 321) — still the long detour "treated as exact in the comparison, but the result is given rounded". Fix: cut it to "The uncertainty 0.2 s allows the time to be given to a tenth of a second."

## Checked
- Delta: L3-01 tolerance 0.3 is relative, so it accepts -1.714 ± 0.514, which is -1.2 to -2.23. Both -2 % and -1.7 % pass, as the solution says. My earlier Polish item is closed.
- Delta: the solution now gives -2 % as the main answer. Its reason is correct: the difference of the delays, -0.06 s, has one significant figure, so the relative share cannot be more precise. It also says that -1.7 % is accepted.
- The substitution still shows -1.714 % (0.06/3.50). The step to the rounded answer is explained, so a student can follow it.
- The sign explanation ("the reading is too short") and the reasonableness check (0.06:3.5 ≈ 0.017) are still correct.
- The tolerance is wide enough to accept a wrong figure near the correct one, such as -1.3 %. The task tests the sign and size of the systematic error, so this is acceptable.
- Nothing else changed. The levels, figures and other solutions are as in the earlier PASS.
- The hash at the start and the end was 79c2e65a6cd6b546.
