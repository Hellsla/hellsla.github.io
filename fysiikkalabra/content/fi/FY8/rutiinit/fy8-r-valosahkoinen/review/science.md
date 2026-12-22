VERDICT: PASS
CONTENT-HASH: 89236caed36716fb

## Blocking

None.

## Polish

- The substitution with 1240 gives another last digit than the stored answer in 5 of 795 rows (320 nm: 1.74 against 1.73, 1.60 against 1.59, 1.58 against 1.57; W = 3.20 eV: 388 against 387, two rows). Within tolerance.
- `testit`: the new `us` test (300 nm, 2.30 eV, 1.83) is the same as an existing one, so `us` has only three different hand tests. Another input would test more, e.g. 200 nm, 3.68 eV gives 2.52.

## Checked

- Round 1 blocking item fixed: `ek` runs 1.00 to 4.06 eV and `us` 1.01 to 2.66 V, so every answer has two decimals and three figures. The reason "sadasosan tarkkuudella kuten irrotustyö" is right in fi, en and fi-easy and agrees with fy8-1.
- 12 hand tests and all 795 rows recomputed from h, c and e with my own code: answers and every error value match, and no error value is within 3 % of the answer.
- Each feedback still names the slip that gives its value. Every row emits electrons.
