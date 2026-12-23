VERDICT: PASS
CONTENT-HASH: fd834d4053494578

## Blocking
None.

## Polish
- L3-05: the answer 6.167 kΩ with 2 % tolerance also accepts 6.2 kΩ (open since the previous report; the solution explains the rounding).

## Checked
- Delta: L3-02 with 30 kΩ for the shoes and the floor.
- Recomputed: 230 V : 31.5 kΩ = 7.302 mA, the same in exercises.json, answers.py and the solution. Without the resistance of the body 7.67 mA, outside the 2 % tolerance.
- The solution still holds: below the let-go threshold 10 mA, above the threshold of perception 0.5 mA, 150 mA without shoes.
- The warning that shoes are not protection stays, and it now has more weight because the margin is small.
- Hash the same at the start and at the end.
