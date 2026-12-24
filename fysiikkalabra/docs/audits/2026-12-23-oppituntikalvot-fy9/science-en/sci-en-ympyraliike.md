# Science review, English slides, fy9-ympyraliike

VERDICT: one fix needed (figure label overlap); physics, maths and translation PASS.

## Checked
- Recomputed: 54/3.6 = 15 m/s; a_n = 15^2/45 = 5.0 m/s^2; N = 1100(9.81 - 5.0) = 5291 N -> 5.3 kN; G = 10.79 kN -> "about 11 kN"; v = sqrt(9.81*45) = 21.01 -> 21 m/s = 75.6 -> "about 76 km/h". All as shown; decimal points throughout.
- Figures: N/G = 105/215 = 0.488 (true 0.490); beam N_A:N_B = 123:47 = 2.62 against arms 210:80 = 2.63, and N_A + N_B = G; car and astronaut N = G. Carousel radii 1:2. r = d sin(alpha) triangle correct.
- Formulas, conditions, force directions and mistake slides correct. Bucket condition v >= sqrt(gr) correct. All 15 slides compared with the Finnish: no change of meaning.
- Simulation fy5-4 (code, lang/en.json, slide capture at its starting state; not run): offers speed, radius, mass, surface; model limit v = sqrt(mu0 g r). Title and notes match.

## Findings
1. MEDIUM, `virhe-keskipako`, kalvot_figures.json, key "ei ole!": the label is about 250 units wide centred at x = 465, so it starts near x = 340 and is printed over the car, the N arrow and the N label (seen in fy9-ympyraliike-en-08.png). "none!" is about as wide as the Finnish and matches "None." in the text.
   - Current: "no such force!"
   - Replace: "none!"
2. LOW (optional), `tunnista`, kalvot_figures.json, key "vino voima vääntää": "it" has no referent, and unit.md says "slanting force".
   - Current: "a slanted force turns it"
   - Replace: "a slanting force has a turning effect"
3. LOW (optional), `ennuste`, alt text of the carousel: the slide says "carousel".
   - Current: "A merry-go-round seen from above."
   - Replace: "A carousel seen from above."
