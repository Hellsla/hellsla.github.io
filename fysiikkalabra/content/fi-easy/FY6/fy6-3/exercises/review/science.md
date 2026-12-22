VERDICT: PASS
CONTENT-HASH: 435df9bde612ac1f
SCOPE: delta added-exercise from 0403a43777fa1082 base 267855b7335a

## Blocking

## Polish
- exercises/solutions.md:262 (L2-09 Järkevyys) — an extension cord carries the current out and back, so the drop over the whole cord at 10 A is about 22 V (about 10 % of 230 V), not 11 V; the sentence is right for the one conductor the task names, but a student may read it as the cord's loss — add "yhdessä johtimessa; paluujohdin kaksinkertaistaa häviön".
- exercises/solutions.md:260 and exercises.json:378 (L2-09) — unit written $\Omega\text{m}$; the lesson writes $\Omega\cdot\text{m}$.
- exercises/solutions.md:260 (L2-09) — $1{,}12\,\Omega$ keeps three figures from 2-figure data; harmless here because only the decade is asked, but "≈ 1,1 Ω" matches the data.

## Checked
- L2-09 physics: $R = \rho l : A$ is the right law (uniform copper conductor, 20 °C table value); within FY6 "resistanssi ja Ohmin laki" and the lesson's resistivity section; 1,5 mm², 100 m realistic for an extension-cord conductor.
- Recomputed: MAFY ρ = 1,678·10⁻⁸ Ω·m gives 1,119 Ω, lesson table 1,7·10⁻⁸ gives 1,133 Ω; both decade 10⁰; 90…110 m gives 1,01…1,23 Ω, same decade.
- Distractors: A = 1,5·10⁻³, 10⁻⁸, 10⁻¹⁰ m² give 1,12·10⁻³ Ω, 112 Ω, 1,12·10⁴ Ω, as the feedback states; (10⁻⁴ m)² = 10⁻⁸ m² right; 1,5·10⁻¹⁰ m² is a wire about 12–14 µm across, "noin 10 µm, hiusta ohuempi" fair.
- Exactly one correct choice and one correct reason; each wrong reason really wrong (ρ ≠ R, R ∝ l, mm² ≠ 10⁻³ m²) and its feedback says why correctly.
- Solution: principle and reason stated, formula symbolic first, conversion (10⁻³ m)² = 10⁻⁶ m² right, head estimate then precise check, decade rule (mantissa < 3) consistent with answers.py.
- Järkevyys numbers: 1,12 Ω · 10 A = 11,2 V, 4,9 % of 230 V right.
- answers.py: new block computes the same physics; all asserts hold; script runs and prints every answer unchanged.
- Hash identical at start and end.
