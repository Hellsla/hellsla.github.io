VERDICT: PASS
CONTENT-HASH: 8cf89b9c91ac260c

## Blocking

None.

## Polish

None.

## Checked

- Round 1 blocking item fixed: the fi feedback `teho-massa-tunnit` now says that the days were multiplied by 3600, the seconds in one hour, which is what its formula does. The en and fi-easy texts are correct too.
- `teho-massa`, step 7 names the fuel's mass in fi, en and fi-easy.
- fi `defekti-kilo`: the new wording is right (the slip is a multiplication by a thousand).
- Compared field by field with the round 1 texts: nothing else changed but the file layout.
- 12 hand tests and all 900 rows recomputed with my own code (E = dm * 931.5 MeV, dm = Pt/c^2, t = dm * c^2/P): answers and every error value match, none within 3 % of the answer.
