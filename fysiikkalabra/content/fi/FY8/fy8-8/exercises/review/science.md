VERDICT: PASS
CONTENT-HASH: 9b8c76d85e41723f

## Blocking

## Polish
- solutions.md:177 (L2-05 c) — "elektronisieppaus"; the lesson's formula label and text now say "elektroninsieppaus". Use one form.
- solutions.md L2-09 Vastaus — in a sum, the decimals limit the result: both energies have one decimal, so 2158,6 keV is the directly justified form. "Neljä merkitsevää numeroa" can stay as an accepted alternative, but give the decimal reason first.
- lessons/FY8/fy8-8/answers.py:24-25 — the comments say "2,2546 eV", but the value is 2,25454 eV (the solution now says 2,25454). Correct the comments.

## Checked
- New L1-04: N-13 β⁺ gives ¹³₆C + ⁰₊₁e + ν, so Z' = 6 and the stable C-13. The solution's conservation equations (A = A' + 0, Z = Z' + 1) are solved symbolically before substitution, and the check (N 6 → 7) is a real one. It is a one-step level-1 task and is not the worked example (Cs-137 β⁻). answers.py computes 7 − 1. Nothing else referred to the removed Am-241 task.
- Mistake values, recomputed in one script with my own conservation rules. Each value is what its feedback says: L1-02 222 (A unchanged), 220 (A − 2); L1-05 9 (parent N), 8 (Z' = 8); L1-07 138 (parent N), 134 (N − 4); L2-02 84 (after β⁻ only), 80 (wrong sign of β⁻); L2-04 142 (parent N), 140 (after α); L3-01 6 (α count), 8 (ΔZ total; α take 12); L3-03 88 (Z of the α emitter), 89 (wrong direction).
- Correct answers still hold, and none of them equals a mistake value: 218, 6, 10, 136, 82, 138, 4 (Th-232: 6 α, 4 β⁻), 87 (Fr-226 → Ra-226 → Rn-222), 4 (Rn-222 → Pb-206: 4 α, 4 β⁻).
- L2-03: E_v = hc/550 nm = 2,25454 eV, and 661 700 / 2,25454 = 293 497. This matches answers.py's 293 496,7 and the answer 2,93·10⁵.
- L2-07 "riippuu lineaarisesti": a physics correction. The fit has an intercept b ≈ 1,2 keV, so the old "verrannollinen" was wrong (A), and the Periaate now agrees.
- L2-05 c: right. Electron capture gives the same (Z', N') as β⁺ (Na-22 has about 10 % EC), so only a detected positron (or its annihilation) decides. EC is in the brief's Tiivistelmä.
- L3-04: the text now says that nuclei are missing between Pb-210 and Pb-206, which matches part b.
- L3-05: the levels are 0, 351,2, 820,1 and 1501,4 keV, and the missing line is 1150,2 keV (λ = 1,0781 pm). The new rejected candidate is E₂ = 1032,5 keV: it gives the lines 468,9, 681,3, 351,2 and 1501,4, but leaves 820,5 unexplained and 1032,5 and 1150,2 missing. The argument is correct.
- L3-06: EC = 2505,7 keV, λ = 0,49487 pm → 0,495. Three significant figures as the default precision is consistent with the house rule.
- The hash was 9b8c76d85e41723f at the start and at the end.
