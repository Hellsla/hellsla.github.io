VERDICT: PASS
CONTENT-HASH: 1ddfbcc6fc1eb87f

## Blocking

## Polish
- content/fi/FY6/fy6-15/exercises/exercises.json (fy6-15-L3-05) — key 6,167 with tolerance 0.02 still accepts 6,2 kΩ, at which the current is 29,9 mA and the device does not trip; the solution now rounds down to 6,1 — answer 6.11, tolerance 0.01 (accepts 6,1 and 6,167, rejects 6,2), answers.py to match.
- content/fi/FY6/fy6-15/exercises/exercises.json (fy6-15-L3-04) — key 20,5 with tolerance 0.05 still accepts 21 A (rise 52,5 K) — answer 20.2, tolerance 0.02 (accepts 20, 20,4 and 20,5), answers.py to match.

## Checked
- Delta only: the rounded answers of L3-04 and L3-05.
- L3-04: k = 0,2974 K/W, limit 20,503 A; rise 47,6 K at 20 A, so 20 A is on the safe side. 16 A gives 30,4 K, 25 A gives 74,3 K; part c) still holds.
- L3-05: limit 6,167 kΩ. At 6,1 kΩ the current is 30,3 mA, so the device trips: rounding down is the right direction.
- Why the two tolerances are not blocking: L3-04 asks for the current at the limit, and both answers are the plain two-figure rounding of a right calculation.
- Content hash the same at the start and the end.
