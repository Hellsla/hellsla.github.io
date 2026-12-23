VERDICT: PASS
CONTENT-HASH: 65ea0e1db0d4a063

## Blocking
None.

## Polish
- x and y vary independently, so 36 of 300 rows have a mean density over 2.5 times the Earth's (up to 5.9 times), denser than any known rocky planet. A constraint such as `x <= 2.5 * y^3` would keep the planets plausible. The calculation is unaffected.

## Checked
- Own code: 4 of 4 hand tests agree; all 300 rows and every error value agree.
- `ei-neliota` is gx/y and `nurin` is gy²/x; each matches its feedback. Rows where x is close to y² are dropped; the closest error value left is 6.6 % from the answer, outside the 2 % tolerance.
- The ratio form follows from g = γM/R²; γ cancels. All data, g included, are in the situation.
- Ignoring rotation suits the level (C).
- Units, three significant figures and the reasonableness line are right.
