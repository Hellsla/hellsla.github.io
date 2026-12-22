VERDICT: PASS
CONTENT-HASH: 92ce78f9ea543246
SCOPE: delta added-exercise from dcbba2c0d74162dd base 16be6589b711

## Blocking

## Polish
- content/en/FY2/fy2-5/exercises/solutions.md (fy2-5-L1-10, Closer calculation) — the extremes sentence (1250 and 2031 MJ) still sits in "Closer calculation", not in Reasonableness. — Optional: move it into Reasonableness (C; the content is right where it is).

## Checked
- Hash 92ce78f9ea543246 at the start and the end. Delta judged: fy2-5-L1-10 only.
- Previous Blocking fixed: a **Reasonableness:** paragraph now checks the result physically (about 1.6 GJ per tank; at 6 l/100 km a tank lasts 50/6·100 ≈ 830 km, "about 800 km" is right).
- Recomputed E = HρV: 43.4 MJ/kg × 0.75 kg/l × 50 l = 1627.5 MJ → 10^3 MJ (mantissa 1.6 < 3); extremes 1250 and 2031 MJ, same decade; agrees with answers.py and the key.
- Distractors recomputed: 5 l 163 MJ → 10^2; 500 l 1.63·10^4 MJ → 10^4; mass in grams 1.63·10^6 MJ → 10^6. Each feedback correct; exactly one option correct.
- m = ρV (FY1 prerequisite) and E = Hm inside FY2 scope; H = 43.4 MJ/kg is MAFY's petrol LHV; 50 l tank and 0.75 kg/l realistic.
- Solution symbolic first (E = HρV), units right, answer as a power of ten with its unit.
