VERDICT: PASS
CONTENT-HASH: 534b428f1e892616

## Blocking

## Polish

## Checked
- Delta review: L2-04 limit recomputed as 364.70 nm; 365 nm gives 3.397 eV, below 3.40 eV, so rounding down and its reason are right.
- L2-04 stored key 357.8 with 2 % is deliberate (comment in answers.py): it accepts 364 and 364.7 and rejects 365. Not in the diff.
- L2-06: wavelengths 1.6, 0.80 and 0.53 m have two figures like 0.80 m; the unrounded 0.5333 m is used for 120 Hz. Right.
- L3-04: the series limit is now 364 nm, the same number as in L2-04; 397.1 nm for n = 7 recomputed.
- Stored numbers compared with answers.py and the Finnish set by script: the same. The rest of the set was not read again. Hash the same at the start and the end.
