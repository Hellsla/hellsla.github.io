VERDICT: PASS
CONTENT-HASH: 95a5841ce0e658c8
SCOPE: delta added-exercise from 665b27fbb36f8dfa base 7c23a78e2fbb

## Blocking

## Polish

## Checked
- fy6-3-L2-09 (en): text data, answer $10^{0}\,\Omega$, tolerance, level, choice texts and correct flags equal the Finnish exercise; every number in the feedback and in the solution section equals the Finnish one (scripted comparison).
- Recomputed: $R = \rho l / A = 1.678\cdot10^{-8} \cdot 100 / 1.5\cdot10^{-6} = 1.12\,\Omega$ → $10^{0}\,\Omega$; R1 holds (factor 1.12), R2 holds (90…110 m gives 1.01…1.23 Ω, same decade).
- Distractors: $A = 1.5\cdot10^{-3}$, $10^{-8}$, $10^{-10}\,\text{m}^2$ give $1.1\cdot10^{-3}$, $112$, $1.1\cdot10^{4}\,\Omega$, each in its stated decade; each feedback names the right wrong conversion ($(10^{-4})^2 = 10^{-8}$ correct); a $1.5\cdot10^{-10}\,\text{m}^2$ wire is about $14\,\mu\text{m}$ across, "about 10 µm, thinner than a hair" is right.
- Reasons: exactly one correct; resistivity-as-resistance and length-independence feedback physically right.
- Solution: symbolic formula first, conversion $1\,\text{mm}^2 = 10^{-6}\,\text{m}^2$ shown, MAFY ρ, range sentence; 10 A drop $11\,\text{V}$ ≈ $4.9\,\%$ of 230 V correct for the one wire the task names.
- answers.py guards R1, R2 and the distractor decades.
