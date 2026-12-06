VERDICT: PASS
CONTENT-HASH: fc82c9cd6b6b03e6

## Blocking

## Polish
- exercises.json:232 (fy1-1-L1-11, option $10^{4}$) — the stated error, "the difference of the powers of ten was counted as four steps", is not a natural slip. The back-computed atom diameter ($7\cdot10^{-9}\,\text{m}$, 70 times too large) is right. — Name a slip a student really makes, for example "the hair taken as $10^{-6}\,\text{m}$ (1 µm) instead of $10^{-4}\,\text{m}$".

## Checked
- Recomputed every numeric answer in one script against answers.py and exercises.json, for example L1-04 $2.5\cdot10^{4}$, L2-01 930, L2-04 1.31 million, L2-07 0.102 mm, L3-04 1.19 billion and L3-05 142.5 AU. All agree and the tolerances fit.
- L1-11: $N = d_\text{hair}/d_\text{atom} = 7\cdot10^{5}$, mantissa 7, so $10^{6}$. This is the one correct option. R1: 7 is outside 2.5…3.5. R2: the extremes $4.5\cdot10^{5}$ and $1.1\cdot10^{6}$ both give $10^{6}$. answers.py asserts this and runs.
- L1-11 wrong options: $10^{5}$ (7·10⁵ read without rounding up, factors 1.4 and 7 right) and $10^{8}$ (diameter taken as 1 pm, so $7\cdot10^{7}$) each name a real error with the right number.
- Round 1 polish is fixed: the reasonableness line now says $7\cdot10^{5}$ and six steps, and the "nucleus" remark is gone.
- The ranges are defensible: hair 50–100 µm, H atom about 0.9–1.1·10⁻¹⁰ m.
- L1-09 distractor factors (×4 gives 100 times larger, ×0.39 gives about 1000 times, ×39 000 gives 1/100) are right.
- L2-05: the 1.0 m point is 15.05 AU. Uranus is closest (4.15 AU against 5.47 AU).
- L3-05: $d_0 = 119.0\,\text{AU}$ is cited (Burlaga 2019). The distance from the Sun against the distance from the Earth (±1 AU) is handled correctly.
- The solutions are symbolic first, and the order-of-magnitude rule (a > 3) is the glossary's.
- The options are short powers of ten and fit 360 px.
