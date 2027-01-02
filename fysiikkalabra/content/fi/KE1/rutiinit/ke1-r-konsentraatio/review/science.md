VERDICT: FAIL
CONTENT-HASH: e397f3a1d29110d8

## Blocking
- ratkaisu step 5, both variants (fi, en, fi-easy): c starts from numbers; in `massasta` the molar mass has no formula with coefficients anywhere. Fix: add `c(NaCl) = n(NaCl)/V`, `c(NaCl) = m(NaCl)/(M(NaCl) · V)` and e.g. `M(KNO3) = M(K) + M(N) + 3 · M(O)` as first rows. Guardrails section 4 (teacher 2026-12-29, B 1164): the Sijoitus step starts with the quantity equation, also when the Kaava step already shows it; a molar-mass calculation shows formula with coefficients, substitution, result. 

## Polish
- Error `kertolasku` is n · V with V in millilitres (1.05 for 0.00105), so a student who converts correctly and then multiplies gets no feedback. Use n * V / 1000.

## Checked
- Molar masses, all 600 answers and error values and 8 tests recomputed (0.0114-1.90 and 0.0058-4.42 mol/l in the sample). Volume is that of the solution; feedback correct. Not checked: KNO3 solubility (about 2.7 mol/l from memory) and MAOL values (teacher).
