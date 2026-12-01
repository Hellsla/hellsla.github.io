VERDICT: PASS
CONTENT-HASH: 8a589c3a2cf983a0

## Blocking

## Polish
- lessons/FY1/fy1-5/answers.py (L3-01 comment) — "7,90 years -> 7,9 years" contradicts the three-figure answer 7.90 a. — "-> 7,90 a".
- solutions.md:100 (fy1-5-L3-01, Reasonableness) — it ends with "fits the result $7.9\,\text{a}$" after the Answer gives 7.90 a. — Use $7.90\,\text{a}$ or "about 8 years".

## Checked
- The previous blocking item is fixed: the Answer is $7.90\,\text{a}$ with three significant figures, which the data 40.0 AU, 60.0 AU and 12.0 km/s support. `answer` 7.9 (in JSON the same number as 7.90), unit "a", tolerance 0.02.
- My own formula gives $t = 20.0 \cdot 149\,597\,870.7\,\text{km} / 12.0\,\text{km/s} / 31\,557\,600\,\text{s} = 7.9008\,\text{a}$, and answers.py gives 7.900784. The intermediate values 2.9920·10⁹ km and 2.4933·10⁸ s are right.
- The Formula step solves $t = (s-s_0)/v$ symbolically before any number is substituted. The Reasonableness step is a real check: about 2.5 AU/a, so about 8 a.
- The task states the constant-speed assumption and calls the result a model value. The probe is fictional, so no invented measurement is given.
- All 22 en answers agree with answers.py within tolerance. The L3-01 answer, unit and tolerance match fi.
- The hash was the same at the start and at the end.
