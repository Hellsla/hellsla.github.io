VERDICT: FAIL
CONTENT-HASH: d894e255c4e6f436

## Blocking
- ratkaisu step 5, all variants and substances (fi, en, fi-easy): the molar masses of the salt and of water start from numbers and have no formula with coefficients anywhere; the last calculation also starts from numbers. Fix: add `M(Na2CO3) = 2 · M(Na) + M(C) + 3 · M(O)`, `M(H2O) = 2 · M(H) + M(O)` and the equation row of n(H2O) or m(H2O). Guardrails section 4 (teacher 2026-12-29, B 1164): the Sijoitus step starts with the quantity equation, also when the Kaava step already shows it; a molar-mass calculation shows formula with coefficients, substitution, result. 
- Step 1: `m = ... g` -> `m(\ce{Na2CO3.10H2O}) = ... g` etc. (same section: the substance in parentheses); otherwise m is unclear beside m(H2O).

## Polish

## Checked
- Molar masses (286.150, 246.482, 147.012, 244.232 g/mol), all 600 answers and error values and 8 tests recomputed; coefficients 10, 7, 2, 2 right. Feedback correct (moles per mole, molecules per formula unit). Not checked: MAOL values for Mg and Ba (teacher).
