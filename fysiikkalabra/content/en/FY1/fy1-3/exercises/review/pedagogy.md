VERDICT: PASS
CONTENT-HASH: f63269a296553f75

## Blocking
(none)

## Polish
- exercises.json L3-01 tolerance / solutions.md Answer — the solution says "-2 % is also accepted", but tolerance 0.17 around -1.714 accepts only -1.55 to -1.88 if it is absolute, so -2 would fail. Fix: say only that -1.7 % is expected, or set the tolerance to 0.3.
- exercises.json L2-08 over-precise-answer feedback — the sentence "treated as exact in the comparison, but the result is given rounded" is still a long detour. Fix: cut it to "The uncertainty 0.2 s allows the time to be given to a tenth of a second."

## Checked
- Delta: the L2-08 wording "range within each series … at least five times the difference" is correct (0.4/0.06 = 6.7, 0.3/0.06 = 5), and the solution uses the same wording and the term "range".
- Replacing "spread" by "range" removes an ambiguity for a student, since the solution defines the range as largest minus smallest.
- The L2-08 feedback is now split into sentences and is easier to read; the content is unchanged.
- L3-01 solution: -1.714 % is correct (0.06/3.50), and the rounding to two figures is now explained by the data's hundredths.
- The levels, figures and other solutions are unchanged and the earlier PASS stands.
- The hash at the start and the end was f63269a296553f75.
