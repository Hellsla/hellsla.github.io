VERDICT: FAIL
CONTENT-HASH: 8e3a656581a778f1
Round: 1

## Blocking
1. **A, assessment (pituus, massa):** `tarkistus: tavallinen` accepts ±2 % (`rutiini.py` line 690, `rutiini.js` line 134), and every reading now lies within 2 % of the mean. Copying any one reading (84.0 g for a mean of 84.2 g) is therefore marked correct in every pituus and massa row, so the task no longer tests the mean. The narrowed ranges caused this: before, copying x1 passed in about 81–100 % of cases. Fix: `"tarkistus": "tarkka"` for pituus and massa. Rows whose answer equals a reading are already dropped, so no copied reading would pass.

## Polish
- aika (unchanged): the same weakness in part; copying x1 passes in about 68 % (heilahdus), 35 % (pallo) and 38 % (juoksu) of random cases. `tarkka` would suit it too.

## Checked
- Recomputed all 732 rows and all 18 tests with my own formula: 0 deviations (e.g. 336.5/4 = 84.125 → 84.1; 337.1/4 = 84.275 → 84.3).
- New ranges and spreads (0.3–0.6 cm, 0.3–0.4 g) are plausible; "width" and "scale" agree in fi, en, fi-easy.
- Acceptance shares: 4000 random draws per context, old and new ranges. Player code read, not run.
