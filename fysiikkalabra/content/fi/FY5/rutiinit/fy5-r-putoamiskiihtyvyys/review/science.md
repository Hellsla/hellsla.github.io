VERDICT: PASS
CONTENT-HASH: 80df3538cd631f87

## Blocking
None.

## Polish
None.

## Checked
- Round 1 polish item done: with `x <= 2.5 * y^3` every row's mean density is at most 2.49 times the Earth's.
- Own code: all 300 regenerated rows and error values agree. The closest error value is 5.3 % from the answer, outside the 2 % tolerance. Answers span 1.88–37.4 m/s².
- Changed hand test x = 8.95, y = 1.85: 9.81·8.95/1.85² = 25.65, so 25.7 is right; density ratio 1.41 meets the constraint. The other three tests agree and meet it too.
- Step 1 now says M and R are the Earth's mass and radius; γ cancelling in the comparison is right.
