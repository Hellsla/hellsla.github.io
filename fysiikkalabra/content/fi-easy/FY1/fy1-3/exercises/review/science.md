VERDICT: FAIL
CONTENT-HASH: 43c25fc0f0996ddb

## Blocking
- solutions.md:105 (fy1-3-L3-01) — A: the rounding is still justified by the wrong datum. The answer is given to two significant figures "koska lukema 3,44 s ja oikea aika 3,50 s on annettu sadasosasekunnin tarkkuudella". But the limiting datum is Δt_sys = −0,06 s, a difference of two hundredths readings with one significant figure. Its ±0,01 s makes the ratio uncertain by about 15 %. The times 3,44 s and 3,50 s have three significant figures and do not limit the answer. Tolerance 0,17 now accepts −2 % (deviation 0,167), so no student is rejected, but the stated reason teaches the wrong rule in the chapter on measurement reliability. — Write the Vastaus line as: "$-1{,}714\,\% \approx -2\,\%$. Virhe $-0{,}06\,\text{s}$ on kahden lukeman erotus, ja siinä on vain yksi merkitsevä numero, joten tulos ilmoitetaan yhdellä merkitsevällä numerolla. Myös $-1{,}7\,\%$ kelpaa." Alternatively, keep −1,7 % and give a true reason, for example that the delays are exact and the answer is rounded to two figures for comparison.

## Polish

## Checked
- One script recomputed the changed answers with my own formulas and compared them with answers.py and the json:
  - L3-01: the error is 0,12 − 0,18 = −0,06 s and the true time is 3,44 + 0,06 = 3,50 s, so the relative error is −1,714 %. This matches answers.py and answer −1.714, and the tolerance of 0.17 (relative) accepts −2 %.
  - L3-03: 80,5 mm = 8,05 cm and 0,0809 m = 8,09 cm. The mean is 8,06 cm and the systematic error is 0,06 cm. The half-range is 0,025 cm, and the ratio of 2,4 makes "noin kaksi kertaa… selvästi hajontaa suurempi" right.
  - L3-06: t = s/c = 2,435 ms and Δt/t = 0,002464 %, which matches.
- L3-01: the sign mechanism (a late start shortens the reading, a late stop lengthens it), the symbolic chain t_oikea = t_lukema − Δt_sys, and the check 3,50 s → 3,44 s are right.
- L2-08, previous blocking item fixed: the table sums are 71,5 s and 71,8 s, and the ranges are 0,4 s and 0,3 s, which is 6,7 and 5,0 times the 0,06 s difference. "Vähintään viisinkertainen" is now exact in both exercises.json:313 and solutions.md:224.
- L2-08 text: the added instruction to compare the difference with the series' spread is backed by the data table, and exactly one option is correct.
- L2-09 → L3-06: the text, answer, tolerance and solution heading moved unchanged. No orphan id remains in answers.py or exercises.json. Level counts are 9/8/6 (23 in all), above the minimums of 5/4/3 and 20.
- Hash 43c25fc0f0996ddb (`--exercises --lang fi-easy`) was the same at the start and at the end.
