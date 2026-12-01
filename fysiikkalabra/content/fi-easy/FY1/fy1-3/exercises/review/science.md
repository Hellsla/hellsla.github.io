VERDICT: PASS
CONTENT-HASH: 93579ec1f4f0e7aa

## Blocking

## Polish
- solutions.md:105 (fy1-3-L3-01) — "viiveiden erotus −0,06 s on annettu yhden merkitsevän numeron tarkkuudella": the difference is calculated, not given. — Say "viiveiden erotuksessa −0,06 s on vain yksi merkitsevä numero, koska se on kahden sadasosan tarkkuudella annetun viiveen erotus".

## Checked
- Previous blocking item fixed: L3-01's rounding now uses the limiting datum. Δt_sys = −0,06 s has one significant figure, so the answer is −2 %, and −1,7 % is also accepted. The answer is no longer justified by the three-figure times.
- One script recomputed the changed answers with my own formulas and compared them with answers.py and exercises.json:
  - L3-01 is −0,06/3,50·100 = −1,714 %. All three sources agree. With the relative tolerance 0,17, −2 % passes (deviation 0,167) and −1,7 % passes (0,008).
  - L3-03: 80,5 mm = 8,05 cm and 0,0809 m = 8,09 cm, so the mean is 8,06 cm and Δx_sys = 0,06 cm, which matches. In b) the half-range is 0,025 cm. A ratio of 2,4 supports "noin kaksi kertaa… selvästi hajontaa suurempi".
  - L3-06: s/c = 2,435 ms and Δt/t = 0,002464 %, which matches within the tolerance of 0,03.
- L3-01 physics: the sign mechanism, the symbolic chain t_oikea = t_lukema − Δt_sys, ε relative to the true time, and the reverse check 3,50 s → 3,44 s are right.
- L3-03: the mixed-unit data gives practice for the lesson's third misconception, and the conversions in the solution are right. b) is inside the lesson's method (half the range).
- L2-08: the sums are 71,5 s and 71,8 s and the ranges 0,4 s and 0,3 s. Both are at least five times the 0,06 s difference, so the new feedback and the model answer agree. The text now asks for the comparison with the spread, and exactly one option is correct.
- L2-09 → L3-06: the text, answer and tolerance are unchanged. No orphan id is left. Every numeric id in exercises.json has an answers.py line, and answers.py has no extra ids. The levels are 9/8/6 (23 in all), at or above the minimums.
- The hash (`--exercises --lang fi-easy`) was 93579ec1f4f0e7aa at the start and at the end.
