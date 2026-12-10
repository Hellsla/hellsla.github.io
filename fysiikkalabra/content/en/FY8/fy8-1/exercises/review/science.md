VERDICT: PASS
CONTENT-HASH: c7c89a79e98c5ad2
SCOPE: delta added-exercise from ae4830948b50fa41 base 267855b7335a

## Blocking

## Polish

## Checked
- Delta: only fy8-1-L2-11 added (order of magnitude, photon flow of sunlight on 1 m²); the other exercises were not re-reviewed.
- Physics: E = hc/λ and P = NE give N = Pλ/(hc), within E = hf and the photon as the quantum (FY8 central contents). The task states the model's simplification (all light at 550 nm), and the reasonableness check says real sunlight has every wavelength.
- Recomputed with my own script: E = 3.612e-19 J = 2.254 eV, N = 1.938e21 s⁻¹, order of magnitude 10^21 (mantissa 1.9 < 3). The range 600–800 W and 500–600 nm gives 1.51e21–2.42e21, the same decade. 1.9e21 photons is 3.2 mmol. All of these agree with the solution.
- Exactly one correct choice. The distractors are really wrong, and their feedback numbers are right: eV not converted gives 311 (10^3); per cm² gives 1.9e17 (10^17); 550e-6 m gives 1.9e24 (10^24).
- Reasons: one correct. The three wrong ones (N = P, N = PE with its unit W·J, eV used directly) each have the right physics in their feedback.
- Solution: Asked, Principle, Assumptions with sources, symbols first, conversion, substitution with units, answer and a real reasonableness check.
- answers.py `_oom_fy8_1_L2_11` asserts pass (python -I).
- Hash c7c89a79e98c5ad2 at the start and at the end.
