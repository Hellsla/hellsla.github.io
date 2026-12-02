VERDICT: PASS
CONTENT-HASH: 5eeb820de3865f63

## Blocking

## Polish
- content/fi/FY6/fy6-12/lesson.md:238 — "elektroni liikkuu kohti suurempaa" is stated without the "levosta lähtevä" condition the theory section uses carefully (an electron with initial velocity can move towards lower potential while slowing down). B, Minor. — fix: "elektroni lähtee levosta liikkeelle kohti suurempaa".
- assets/sims/fy6/fy6-12/sim.js:1727 — the comment says "E_p green", but the bars are drawn in ink (INKC), which is what the legend and lesson.md say; comment only, no physics effect. Minor. — fix: correct the comment.

## Checked
- One script recomputed every number in lesson.md, inquiry.json and exit-ticket.json from the task data with my own formulas, and all agree with lesson-answers.py: pysähdy 1,0e-7 J, E = 5000 V/m, 5 keV electron at 4,19e4 km/s ("noin 40 000"), worked example 4,806e-16 J and 3,248e7 m/s (10,8 % of c; relativistic 3,237e7, which still rounds to 3,2e7), xenon 42,0 km/s with mistakes 1,33 / 29,7 / 41 996, tarkistus-2 300 eV with mistakes, virhe ±4,806e-17 J, exit −50 eV and 4,8e-16 J, kertaus 1,0e-15 J and 4,0e-15 J.
- Experiments: E 20 000/10 000/5000 V/m, t 161,6/323,2/646,4 ns, E_k 500 eV for every gap; p/e/α 500/500/1000 eV, 309,4/13 262/219,6 km/s, ratio 42,9. Each setup locks U and either the particle or d and varies only one parameter. simState exposes E, tns, EkeV, EpeV and vkms at arrival.
- sim.js: E = U/d, constant-acceleration steps with the exact arrival time, V = E·x from the negative plate, E_p = qV with the sign, E_k from v (not from |q|U), force and velocity directions correct for ±q. The model box limits (v < 7 % c, weight ≥ 4,9e9 times smaller) check out.
- Figures: the V(x) graph and the energy-bar figure are to scale (pixel scale checked). Equipotential raster: equal spacing, 50 V per 1,0 cm. Kentta: forces in red, field in green, directions right.
- Definitions (potential, potential difference, eV, equipotential surface, conservative force) agree with the glossary and with the Kirchhoff chapter. The lightning caption follows guardrail P1 (sisäenergiaksi, joka siirtyy lämpönä).
- Predictions: exactly one correct option in each; every distractor's feedback names the physics correctly.
- Scope matches the LOPS content "potentiaalienergia ja potentiaali homogeenisessa sähkökentässä".

## Scores
- Dimension 1 (physics correctness): 5. No errors were found; every number recomputes, and the conditions (only the electric force does work, starting from rest, non-relativistic) are stated where they are used.
- Dimension 6 (internal consistency, physics): 5. Theory, summary, sim boxes, feedback and exit ticket agree; the one loose phrasing at line 238 is Minor.
- Findings: both Minor (line 238 B; the sim comment, not physics).
