VERDICT: PASS
CONTENT-HASH: 00721b8f2daf2c90

## Blocking

## Polish
- lessons/FY1/fy1-5/answers.py (L3-01 comment) — "7,90 years -> 7,9 years" contradicts the three-figure answer 7,90 a. — "-> 7,90 a".
- solutions.md:100 (fy1-5-L3-01, Järkevyys) — it ends with "sopii tulokseen $7{,}9\,\text{a}$" after the Vastaus gives 7,90 a. — Use $7{,}90\,\text{a}$ or "noin 8 vuotta".

## Checked
- The previous blocking item is fixed: the Vastaus is $7{,}90\,\text{a}$ with three significant figures, which 40,0 AU, 60,0 AU and 12,0 km/s support. `answer` 7.9 (in JSON the same number as 7,90), unit "a", tolerance 0.02.
- My own formula gives $t = 20{,}0 \cdot 149\,597\,870{,}7\,\text{km} / 12{,}0\,\text{km/s} / 31\,557\,600\,\text{s} = 7{,}9008\,\text{a}$, and answers.py gives 7.900784. The intermediate values 2,9920·10⁹ km and 2,4933·10⁸ s are right.
- The Kaava step solves $t = (s-s_0)/v$ symbolically first. Järkevyys is a real check: about 2,5 AU/a, so about 8 a.
- The task states the constant-speed assumption and calls the result a model value. The probe is fictional, so no measured data is invented.
- L2-07: the gloss "suhteellinen epävarmuus eli epävarmuuden osuus mitatusta ajasta" is a correct definition. No data or answer changed.
- L3-04: "videoanalyysillä eli videokuvasta kuva kuvalta mittaamalla" is correct. L3-05: "kuvausvälin eli kahden kuvan välisen ajan" is correct. Neither changes a number.
- All 22 fi-easy answers agree with answers.py within tolerance. The L3-01 answer, unit and tolerance match fi and en.
- The hash was the same at the start and at the end.
