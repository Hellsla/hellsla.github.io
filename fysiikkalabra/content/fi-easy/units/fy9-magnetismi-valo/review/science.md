VERDICT: PASS
CONTENT-HASH: 4a9dc4f54ef7e980

Delta review of s10-s16 (previously PASSed at 02ea8484, b57f894d and fadf5024). This round covers only the margin re-breaks and added intermediate rows since fadf5024; the rest is unchanged and not re-judged.

## Blocking

None.

## Polish

None.

## Checked

- s12: m v = 3,32e-26 * 1,5e5 = 4,98e-21 kg m/s; e B2 = 1,602e-19 * 0,50 = 8,01e-20 C T; r = 0,0622 m = 0,062 m; 2 dm v = 9,96e-22; dx = 0,0124 m = 0,012 m. Units: kg m/s over C T (T = kg/(C s)) gives m.
- s13: k g = 0,914e-3 * 9,81 = 8,97e-3 kg m/(A s^2); /0,050 = 0,179 T; /0,046 = 0,195 T; factor 1/0,92 = 1,09 consistent. Units correct in every row.
- s11 and s13 sums: one term per row, terms identical to before (9,495 and 12,405 recomputed).
- s10 P blocks (0,051 W; 12 W; 17 mW), s14, s15 blocks: values and units unchanged, only line breaks.
- 36 deg = 360 * 50 * 0,0020 correct; 3,6 V is the degree-mode error value, meaning unchanged.
- Formulas identical across fi/en/fi-easy apart from decimal comma/point.
- `python3 scripts/practice.py check units/fy9-magnetismi-valo` OK for all three (16 tasks, 247 points).
