VERDICT: PASS
CONTENT-HASH: d535df7513a07cfe

## Blocking

## Polish
- inquiry.json simulaatio.howto — "the steepest is aluminium, the gentlest is borosilicate glass" describes the thin lines. That is not true when aluminium or borosilicate glass is the chosen substance, because the chosen one is drawn thick. "The dashed line is the situation at 20 °C" follows the graph sentence, but the graph has no dashed line (its ΔT = 0 line is solid). Fix: "the lines of all five substances; aluminium is the steepest" and "the dashed outlines (lattice, rod) show 20 °C".
- inquiry.json johtopaatos.model — "Δl = 6.0 mm" sits next to "12.0 mm", while the prediction feedback says 6.00 mm. Fix: write 6.00 mm and 12.0 mm, or 6.0 mm and 12 mm.
- inquiry.json olomuodot (correct option) and lesson.md "Thermal expansion of different substances" — the gas case is a fair simplification (C). At constant pressure a gas's expansion is set by pressure balance (ideal gas γ = 1/T), not by interaction strength. "Almost free" plus "at constant pressure" leaves no wrong picture, so this is optional: one clause could say that the volume of a gas grows until its pressure again equals the outside pressure.

## Checked
- I recomputed all the numbers in one script with my own formulas, and every one matches: worked example 86.4 mm → 87 mm (at-least value rounded up), αΔT = 0.072 %; pred-1 and pred-2 6.00/12.0 mm, 0.0600 %; the interpret table 0.36/2.1/11/34 cm³; virhe 28 → 1.8 mm, 0.7 %, ×15; siirto 44 mm, mistakes 0.044 and 110, 43 mm with the glass included (γ_glass ≈ 27·10⁻⁶ makes ethanol's coefficient about 41 times larger); check-2 23·10⁻⁶ 1/K from both columns, mistakes 46 and 15.3; exit ticket 21 mm; air/steel ≈ 94, given as "about a hundred".
- Table values (α of steel, Al, Cu, glass, borosilicate glass; γ of water, ethanol, petrol at 20 °C; air at constant pressure = 1/293 K) are correct.
- Conditions are stated where the laws are used: at most about 100 K for solids, liquid γ only near 20 °C, a gas at constant pressure, γ ≈ 3α only for small changes. The sim's range (ΔT −60…+100 K) stays inside them.
- The micro model is the right mechanism: an asymmetric interaction makes the mean spacing grow, and the particles do not grow. The pred-3 options and feedback, check-3's model answer and criteria, and the misconception section all agree with it.
- Water anomaly: the 4 °C density maximum, freezing from the surface and check-1's options and feedback are correct. The hole question has exactly one right option, and its four figures show larger, same, smaller and oval correctly; the larger hole grows in about the same ratio as the plate.
- sim.js: ΔT = T − 20, ΔL = αL₀ΔT, drawn spacing 1 + 100·αΔT for both lattice and rod, vibration amplitude ∝ √T(K), α constant. The model box says the spacing comes from the formula and that the drawn vibration is symmetric, so the sim does not mislead. The "under 0.3 %" claim is right (largest 0.23 %).
- Experiments: exp-1 locks material and L₀ and varies T; exp-2 locks material and T and varies L₀. simState gives dT, dL and rel.
- The worked example follows all seven steps and solves symbolically first; the significant figures are justified by α and ΔT (two figures each).
- Scope: thermal expansion is an FY3 central content, and nothing is used from later courses.
- Hash at start and end: d535df7513a07cfe (--lang en).
