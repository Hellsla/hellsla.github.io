VERDICT: PASS
CONTENT-HASH: a4b5a404e579c921

## Blocking

None.

## Polish

- `ylataso`: the substitution with 1240 gives another last digit in 3 of 300 rows. Within tolerance.
- From the earlier report: `ylataso-jouleja-lisatty` shows as the lower level itself, so a student who copies the lower level gets this feedback too.
- From the earlier report: "Atomin elektroniverhon energiaerot ovat muutamia elektronivoltteja" holds for the outer electrons.

## Checked

- Delta review: `ylataso` is limited to answers of at most 9.99 eV, and one hand test is replaced. No text changed.
- All 300 `ylataso` rows recomputed with my own code: answers 2.78-9.99 eV and both error values match, none within 3 % of the answer.
- With the limit every answer has two decimals, like the terms of the sum, so three significant figures is now also right for the addition. The earlier polish item is fixed.
- New hand test: 3.50 eV and 250 nm give 3.50 + 4.96 = 8.46 eV: right. The other three `ylataso` tests agree.
- Each of the three contexts still has 100 rows; lower levels 1.00-7.49 eV and wavelengths 200-700 nm are plausible.
- Not redone: `aallonpituus` and `energiaero`, which are unchanged.
