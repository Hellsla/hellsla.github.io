VERDICT: PASS
CONTENT-HASH: 727ccaa1d6c516da

## Blocking

## Polish

## Checked
- I recomputed L3-01 with my own model: reading = true − 0,18 s + 0,12 s. The error is −0,06 s, the true time is 3,50 s and the relative error is −1,714 %. This agrees with answers.py line 39 and with exercises.json.
- L3-01 tolerance 0.3 (relative, templates/virhe.js): it accepts −2 % (|−2 + 1,714| = 0,29 ≤ 0,51), −1,7 % and −1,74 % (the error divided by the reading). It rejects the wrong sign (+2 %) and −5,2 % (only the start delay, divided by the reading). This settles my earlier blocking item: −2 % is now accepted.
- L3-01 Vastaus line: "viiveiden erotuksessa −0,06 s on vain yksi merkitsevä numero" is correct. 0,18 s and 0,12 s are given to hundredths, so their difference has one significant figure. This datum limits the answer, so −2 % is justified and −1,7 % is acceptable. The sign explanation ("lukema on liian lyhyt") is correct.
- L2-08 (exercises.json:313, solutions.md:224): the text now says "vähintään viisinkertainen". The ranges compared with the difference of the means are 0,4/0,06 ≈ 6,7 and 0,3/0,06 = 5,0, so the claim is true. This settles my other earlier blocking item.
- L2-08 still says that the data does not show a difference, and not that the times are the same, as the guardrails require.
- The hash was 727ccaa1d6c516da at the start and at the end.
