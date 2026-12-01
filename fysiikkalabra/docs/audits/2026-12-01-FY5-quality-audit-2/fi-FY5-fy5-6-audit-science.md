VERDICT: PASS
CONTENT-HASH: 615a5908ca925bb6

## Blocking

## Polish
- lesson.md:35 — "Jos nopeus on suurempi … nousee kauemmas ennen paluutaan" holds only below about $\sqrt{2}$ times the circular speed. In the sim, launching from 20 200 km at 6 km/s (above the 5,5 km/s limit) sends the satellite out of view ("loittoni näkymän ulkopuolelle"), so the student sees it never come back. Escape speed is outside FY5, so this is a C simplification at the lesson's own speeds. Optional fix: "Jos nopeus on hieman suurempi" (the slower case already says "paljon liian pieni"). Minor.
- lesson.md:302 — the 0,5 % gap for the Moon has more than one cause: the Earth–Moon barycentre (√(1+1/81) gives +0,6 %), plus the orbit being elliptical and the Sun's pull. The text names only the first. That is acceptable at this level (C). Optional: "pääosin, koska". Minor.

## Checked
- One script recomputes every number from the task data with my own formulas (vis-viva for the sim's extremes) and matches lesson-answers.py. The checks: g at the ISS 8,64 m/s² (88 %), 605/687 N, worked example 7 660 m/s and 5 571 s (92,8 min), √(gR) 7,91 km/s, h-for-r error 30,8 km/s, GPS 3,874 km/s (data) vs 3,873 km/s (model), the pysähdy orbit length 4,3·10⁷ m, geostationary height 35 786 km, Hubble 544 km at 7,59 km/s, Mars 6,43·10²³ kg (mistake 6,89·10²³), exit ticket 7,54 km/s, Earth 3,3 %, Moon 11 %, Halley ×60.
- Experiment numbers (h = 400 km): 7,00 km/s crashes; 7,60 → 155 km; 7,67 → 396/400 km and 92,4 min; 7,68 → 432 km; 8,00 → 1 700 km; F = 8,69 N / 8,69 kN / 3,65 MN.
- Koe-1 locks h and m and varies only v. Koe-2 locks h and v and varies only m. simState gives hmin, hmax, T and F. The numeric answer 7,67 can be found with the slider step and fits the sim.
- sim.js is velocity Verlet with a = −γM r̄/r³, the same constants as the text. The model box states its limits (fixed Earth, no air, test body at the Moon's distance). The calc box says the force arrow does not scale with mass.
- Every prediction, retrieval, error-spotting and check item has exactly one correct option. Each distractor's feedback names the right mechanism (no centrifugal force; same acceleration means m cancels).
- Weightlessness: the definition (only gravity, normal force zero, weight still acts) is the same in the glossary, theory, ennuste-3, the exit ticket and the paino figure (F about 12 % shorter, a drawn beside the body, not as a force).
- Force diagrams: the orbit figure (only F, with a_n and v beside it), the cannon figure (slow path hits, fast path is an ellipse with its perigee at the launch point) and the tarkistus-3 model and criteria all agree.
- v(r) graph: I checked it to scale. The ISS, GPS and GEO points and the curve's ends lie on √(γM/r).
- Scope: no ω, Kepler or potential energy; γ notation; conditions of the circular model stated in their own section. Units and significant figures are justified.

## Scores
- Dimension 1 (physics accuracy): 5 — no errors. Conditions are stated where the model is used.
- Dimension 6 (consistency, physics): 5 — theory, inquiry, sim, figures and exit ticket say the same thing. Both findings: Minor, C.
