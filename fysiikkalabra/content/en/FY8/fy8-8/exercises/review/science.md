VERDICT: PASS
CONTENT-HASH: 6162054eacf7f56e

## Blocking

## Polish
- solutions.md L2-09 Answer — the decimals limit a sum: both energies have one decimal place, so 2158.6 keV is the directly justified result. Give that reason first; "four significant figures" can stay as an accepted alternative.
- solutions.md L1-04 Answer — "charge numbers are counted as pieces" reads oddly. "Charge numbers are whole numbers" says it.
- lessons/FY8/fy8-8/answers.py:24-25 — the comments say "2,2546 eV", but the value is 2.25454 eV, as the solution now says. Correct the comments.

## Checked
- New L1-04: N-13 β⁺ → ¹³₆C + ⁰₊₁e + ν, so Z' = 6 (stable C-13). The solution solves Z' = Z − 1 symbolically, and its check (N 6 → 7) is a real one. It is a level-1 task with one step, and it is not the worked example. answers.py computes 7 − 1.
- Mistake values, recomputed with my own conservation rules in one script; each is what its feedback says. L1-02: 222 (A unchanged), 220 (A − 2). L1-05: 9 (parent N), 8 (Z'). L1-07: 138, 134. L2-02: 84, 80. L2-04: 142, 140. L3-01: 6 (α count), 8 (ΔZ; α lower Z by 12). L3-03: 88, 89. None equals its task's answer.
- The answers still hold: 218, 6, 10, 136, 82, 138, 4, 87, 4.
- `exact: true` was added to L1-01, L1-03, L1-08, L2-05, L2-06 and L3-04. Every one of these answers is an integer count fixed by conservation of A and Z, or a row count, so an exact check is right.
- L2-03: E_g = 2.25454 eV and 661 700 / 2.25454 = 293 497, which matches answers.py (293 496.7).
- L2-07 "depends linearly": a correct physics fix, since the fit has an intercept of b ≈ 1.2 keV; "proportional" was wrong.
- L2-05 c: right. Electron capture gives the same Z' and N' as β⁺, so only a detected positron (or its annihilation radiation) decides.
- L3-04: the text now says the table skips nuclei between Pb-210 and Pb-206, which matches part b. L3-05: the new rejected candidate (E₂ = 1032.5 keV) leaves 820.5 unexplained and two transitions missing. The argument is correct, and the levels 0, 351.2, 820.1 and 1501.4 keV give the missing line 1150.2 keV (1.0781 pm).
- L3-06: "default precision of a final result" replaces the wrong reason from my previous Polish item; 0.49487 pm → 0.495, recomputed.
- The hash was 6162054eacf7f56e at the start and at the end.
