VERDICT: PASS
CONTENT-HASH: a2a847c0e57c4ec2

## Blocking
None.

## Polish
- Source B and the summary say the magnetic method measures the "total energy of the electrons". A diamagnetic measurement gives the plasma's total perpendicular energy (ions included). This simplification suits the level (class C) and leaves no wrong picture. Optional wording: "the total energy of the plasma particles".
- kev-kelvin "Principle": "k_B T, the typical energy of one particle's random motion" is fine as a convention statement. The mean kinetic energy is (3/2)k_B T, so "typical" (not "mean") is the right word. Keep it that way.
- Deterministic check: there is no `sovella/tasks.json`. This is expected (the unit has no Sovella task set) and is not a finding.

## Checked
- Hash a2a847c0e57c4ec2 at start and end (identical). Full review of unit.md, inquiry.json, teacher.md and unit.json, including the diff since b94f961ff347095e (LaTeX units, the why-invite prompt, model and criterion now an inference from Sources B and C, find-error removed, French corner optional).
- Recomputed Thomson widths (my own model): Gaussian, Δλ_FWHM = 2√(2 ln 2) · λ · 2 sin(θ/2) · √(k_B T_e / m_e c²), with λ = 694.3 nm and θ = 90°. Results: 0.10 keV → 32.3 nm, 0.40 → 64.7 nm, 1.6 → 129.4 nm, so the table (32, 65, 129) is right. 1.0 keV → 102 nm, which matches "about 100 nm ↔ about 1 keV". "Four times the temperature, twice the width" (√T) is correct. The distractor "doubles when temperature doubles" really is wrong, and its feedback numbers are right.
- kev-kelvin: T = E/k_B = 1.602e-16 J / 1.381e-23 J/K = 1.160e7 K, so 11.6 (with exact CODATA values, 11.605, inside the tolerance). Mistake values: 0.0116 (1 eV) and 11 600 000 (unit) are correct. The three significant figures are justified. Sun's core about 15 MK: correct.
- Teacher extension: √(2k_BT/m_e) = 1.88e7 m/s ≈ 1.9e7, which is 6.3 % of c. 1 eV ≈ 11 600 K: correct.
- Thomson figure: the cooler curve's FWHM is 80 px (peak 210), the hotter one's 160 px (peak 105). It is "twice as wide" with equal area (same density), consistent with check-2 and the aria-label.
- Physics of the predictions and checks: each has exactly one correct option. The feedback is right on width vs brightness (density, laser power), a symmetric spread vs a whole-plasma shift (bulk motion → shift), runaway electrons adding only a far tail, and systematic vs random error (check-1, misconception).
- Consistency: Sources A/D, summary, key idea, report model and check-3 all say about 1 keV ≈ ten million degrees, 22 July 1969, Nature November 1969. The sort-task classifications match the key idea.
- No physics outside the unit's level. Every student-facing number with a unit is LaTeX.
