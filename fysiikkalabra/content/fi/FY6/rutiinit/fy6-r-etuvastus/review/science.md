VERDICT: PASS
CONTENT-HASH: da22c973cf4d3314

## Blocking

None.

## Polish

- Unchanged: with a source of 10.0 V or more the difference can have only two significant figures, yet three are given. The 2 % tolerance accepts both.

## Checked

- Delta review: new constraint `virta` ≤ 25 mA and one hand test replaced; texts unchanged.
- The constraint is sensible: an indicator LED takes about 20 mA, and `resistanssi` uses the same 5–25 mA. It removes the earlier Polish item (42.4 mA). Currents are now 1.89–25.0 mA.
- (9.00 V − 3.30 V) / 228 Ω = 25.0 mA: right, and on the limit. All 11 tests agree with my own formulas.
- All 600 rows of the regenerated table recomputed (answer and error values): 0 mismatches. No error value within 10 % of its answer.
