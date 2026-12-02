VERDICT: PASS
CONTENT-HASH: 0ae04f2313f75c10

## Blocking

## Polish
- solutions.md:177 (L2-05 c) — the lesson's formula label and text now say "elektroninsieppaus", but this solution says "elektronisieppaus". Use one form.
- solutions.md L2-09 Vastaus — in a sum the decimals decide: both energies have one decimal place, so 2158,6 keV is the directly justified result. Give that reason first; "neljä merkitsevää numeroa" can stay as an accepted alternative.
- lessons/FY8/fy8-8/answers.py:24-25 — the comments say "2,2546 eV", but the value is 2,25454 eV, as the solution now says. Correct the comments.

## Checked
- New L1-04: N-13 β⁺ → ¹³₆C + ⁰₊₁e + ν, so Z' = 6 (stable C-13). The solution solves for Z' symbolically before substituting, and its check (N 6 → 7) is real. It is a one-step level-1 task and not the worked example; answers.py computes 7 − 1.
- Mistake values, recomputed in one script with my own conservation rules. Each value is what its feedback says, and none equals its task's answer:
  - L1-02: 222 (A unchanged), 220 (A − 2)
  - L1-05: 9 (parent N), 8 (Z')
  - L1-07: 138 (parent N), 134 (N − 4)
  - L2-02: 84 (after β⁻ only), 80 (wrong sign)
  - L2-04: 142 (parent N), 140 (after α)
  - L3-01: 6 (α count), 8 (ΔZ; the α decays lower Z by 12)
  - L3-03: 88 (Z of the α emitter), 89 (wrong direction)
- Answers recomputed: 218, 6, 10, 136, 82, 138, 4, 87 (Fr-226 → Ra-226 → Rn-222), and 4 for Rn-222 → Pb-206 (4 α, 4 β⁻). The added `exact: true` fits every one of them, since each is an integer count fixed by conservation.
- L2-03: E_v = 2,25454 eV and 661 700 / 2,25454 = 293 497, which matches answers.py (293 496,7).
- L2-07: "riippuu lineaarisesti" is a correct physics fix, because the fit has an intercept of b ≈ 1,2 keV.
- L2-05 c: correct. Electron capture gives the same Z' and N' as β⁺, so only a detected positron (or its annihilation radiation) decides.
- L3-04: the text now says the table skips nuclei between Pb-210 and Pb-206.
- L3-05: the new rejected candidate (1032,5 keV) leaves 820,5 unexplained and two lines missing, so the argument is correct. The levels 0, 351,2, 820,1 and 1501,4 keV give the missing line 1150,2 keV (1,0781 pm).
- L3-06: "lopputuloksen oletustarkkuus" replaces the wrong reason from my previous Polish item. 0,49487 pm rounds to 0,495.
- The hash was 0ae04f2313f75c10 at the start and at the end.
