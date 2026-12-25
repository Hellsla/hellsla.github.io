VERDICT: PASS
CONTENT-HASH: b41fdbace95f7429

## Blocking
None.

## Polish
- lesson.md:113 (Esimerkki) — γ names the angle between ray and wall, but the course uses γ for the gravitational constant (scope notes) — another letter, e.g. δ, avoids the double use.
- sim.js:26 (sources) — sources λ/8 apart give θ = 37.4° at b = λ, where the continuous gap gives 37.1° — λ/32 spacing in thetaHalf would remove the difference; if changed, update the feedback numbers too.

## Checked
- Spreading angle from my own continuous formula sin(u)/u = 1/2, u = πb sinθ/λ: 90°, 37.1°, 17.6°, 8.7° for b = 1, 2, 4, 8 cm at λ = 2 cm; 11.6° and 23.7° for b/λ = 3 and 1.5. All lesson values agree within 0.3°; θ = 90° holds up to b ≈ 0.60λ, so "alle noin puolet" is right.
- Obstacle amplitude at P, own integration: 84 %, 71 %, 32 % for b = 1, 2, 8 cm (model 84, 71, 33 %).
- Numbers: kertaus 20 m, ennuste-1 60°, Esimerkki 50°/50°/40°, siirto 55° (turns 110° + 70° = 180°), tarkistus-2 1.5, exit ticket 65°; the listed mistakes 35, 145, 150 and 0.00135 come from the errors described.
- Simulation run in the browser: wall at α = 0, 30, 60° (β = α, reflected crests tangent to the wavelets), gap at b/λ = 0.5, 1, 1.5, 4, obstacle at b/λ = 0.5 and 4; the pictures match the readouts.
- Rope run in the browser: yh = −3.0 cm at the fixed end, whose displacement stays 0; +3.0 cm at the free end, which reaches 6.0 cm; the run ends at 4.0 s.
- Experiments: koe-1 varies only α, koe-3 only b, koe-4 only λ, koe-2 only the end; the measured keys exist in simState (yh stays empty until the pulse has left the end).
- Figures 1–6: fronts perpendicular to rays, pulse inverted only at the fixed end, angles from the normal, AD = BC in the Huygens figure.
- Causality: the wall's opposite force inverts the pulse; no work at a fixed end; congruent triangles give β = α.
- Choices: exactly one correct option in each; the distractors are wrong and their feedback is right.
- Theory, summary, conclusion, feedback and exit ticket agree; scope stays within reflection, Huygens and diffraction.
