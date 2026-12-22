VERDICT: PASS
CONTENT-HASH: 4d852b0f14f9f9b4

## Blocking

None.

## Polish

- `laser`: with hc = 1.98647e-25 two of 300 rows still sit on a rounding boundary (4.74 nW, 505 nm: 12.1 against 12.0; 2.89 nW, 465 nm: 6.77 against 6.76). Within tolerance.
- `laser`, `sininen` 400-470 nm: about 400-430 nm is violet; "sinisen tai violetin" would be exact.

## Checked

- Round 1 blocking item 1 fixed: all nine level situations in fi, en and fi-easy say that the level values in the figure are exact, so the power decides the figures, as the answer step says.
- Round 1 blocking item 2 fixed: the substitution now reproduces the stored answer in 298 of 300 `laser` rows (252 before).
- 16 hand tests and all 1200 rows recomputed from e, h and c with my own code: answers and every error value match, none within 3 % of the answer.
- The aligned formula block of `laser` is right in all three languages.
- Figure, template and feedback texts are unchanged since round 1.
