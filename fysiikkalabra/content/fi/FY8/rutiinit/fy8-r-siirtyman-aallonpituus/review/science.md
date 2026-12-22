VERDICT: PASS
CONTENT-HASH: 6e58288b3831a036

## Blocking

None.

## Polish

- The substitution with 1240 gives another last digit in 6 of 900 rows (e.g. 1.01 and 4.21 eV: 388 against 387; 320 nm: 3.88 against 3.87). Within tolerance.
- `ylataso`: a sum of terms given to 0.01 eV keeps two decimals, so answers above 10 would be 14.20, not 14.2. Limiting the answer to below 10 eV avoids it.
- `ylataso-jouleja-lisatty` shows as the lower level itself, so a student who copies the lower level gets this feedback too.
- "Atomin elektroniverhon energiaerot ovat muutamia elektronivoltteja" holds for the outer electrons.

## Checked

- Round 3 delta since 7b35907965668de5: fi-easy, `ylataso`, context `ioni` now says "Ioni lähettää fotonin". Right, and consistent with the fi text; no number or formula changed. The rows were not recomputed; the results below are from round 2.
- Round 1 blocking item fixed: `aallonpituus` now runs 207 to 689 nm, so "näkyvän valon tai ultraviolettisäteilyn alueella" is true in every row and agrees with fy8-2.
- New hand test 2.00 and 3.90 eV gives 653 nm: right.
- 12 hand tests and all 900 rows recomputed with my own code: answers and every error value match, none within 3 % of the answer.
- The aligned formula block is right in fi, en and fi-easy.
