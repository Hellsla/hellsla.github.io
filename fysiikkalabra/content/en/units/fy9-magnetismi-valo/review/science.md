VERDICT: PASS
CONTENT-HASH: 0b605bf49c2fd6a0

Delta review of the added tasks s10-s16 only (previously PASSed at 02ea8484). This round covers only the layout-only re-break of formulas since that commit (long inline formulas in solutions.md and tasks.json turned into aligned display blocks; s12 Δx and s13 sum blocks re-broken). The rest of the unit is unchanged. No SCOPE line.

## Blocking
None.

## Polish
1. s12 Δx: units inside the fraction were dropped and `\,\text{m}` placed after it. Dimensionally kg·(m/s)/(C·T) = m, so the result is correct and clear; the other formulas keep units inside, which is a minor inconsistency only.
2. Rubric/detail texts now contain display blocks mid-sentence; rendering is a layout matter, not physics.

## Checked
- Every changed line compared old vs new: no number, sign, unit or meaning changed (s10 e, I, F, P; s11 v; s12 ΔΦ, U_max, E, v, m, r, Δx = 0.012 m recomputed 9.96e-22/8.01e-20 = 0.0124 m; s13 B; s14 angle and u; s16 P). Sum block of s13 contains the same six terms in the same order.
- Formulas identical across fi, en and fi-easy apart from decimal comma/point.
- `python3 scripts/practice.py check units/fy9-magnetismi-valo` OK for all three languages (16 tasks, 247 points).
