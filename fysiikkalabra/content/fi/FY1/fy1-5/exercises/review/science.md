VERDICT: PASS
CONTENT-HASH: a1917c605c177798

## Blocking

## Polish
- lessons/FY1/fy1-5/answers.py (L3-01 comment) — "7,90 years -> 7,9 years" contradicts the solution's three-figure answer 7,90 a. — Write "-> 7,90 a".
- solutions.md:100 (fy1-5-L3-01, Järkevyys) — it closes with "sopii tulokseen $7{,}9\,\text{a}$" after the answer has been given as 7,90 a. — Use $7{,}90\,\text{a}$, or say "noin 8 a".

## Checked
- The previous blocking item is fixed: the Vastaus is now $7{,}90\,\text{a}$ with three significant figures, which the data 40,0 AU, 60,0 AU and 12,0 km/s support. `answer` 7.9 (the same number as 7,90 in JSON), tolerance 0.02.
- One script recomputed L3-01 with my own formula: $t = (s-s_0)\cdot\text{AU}/v/\text{a} = 20{,}0 \cdot 149\,597\,870{,}7\,\text{km} / 12{,}0\,\text{km/s} / 31\,557\,600\,\text{s} = 7{,}9008\,\text{a}$. answers.py gives 7.900784.
- The intermediate values 2,9920·10⁹ km and 2,4933·10⁸ s are right. The Kaava step solves $t = (s-s_0)/v$ before any number.
- Järkevyys is a real check: 2,5 AU per year gives about 8 a.
- The task states the constant-speed assumption and calls the result a model value. The probe is fictional, so no invented measurement is given.
- Every answer in exercises.json in fi, en and fi-easy (22 each) agrees with answers.py within its tolerance. L3-01 has the same answer, unit and tolerance in all three languages.
- The hash was the same at the start and at the end.
