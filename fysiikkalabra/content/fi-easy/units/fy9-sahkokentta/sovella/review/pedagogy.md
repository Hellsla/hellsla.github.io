VERDICT: PASS
CONTENT-HASH: 00837cb641ddebd6

## Blocking
None.

## Polish
- s3 asks for two graphs (a: C(d), b: C(1/d)) for 4 + 6 points. Reading a, merge the two plots on one page or let b reuse the points of a, or say so in b. Otherwise the drawing time is large for 20 points.
- s4 b: "enintään kuinka pitkän ilmavälin yli sähkö lyö varmasti läpi" is hard to parse. The model answer treats 4 mm as a lower bound of safety. Consider "Arvioi tasaisen kentän mallilla, kuinka pitkän ilmavälin yli sähkö lyö läpi", then the solution's caveat.
- s4 a: the foot spacing (about 5 cm) is not given in the task and is only an assumption in the solution. Rubric should say that any sensible estimate (3-10 cm) is accepted, or the task should ask for the estimate.
- s7 and s8 are the most scaffolded tasks: the figure is a given graph from fy6-12 and fy6-14, and the questions follow the textbook order. They fit fi-easy, but the "Nopeat" pupils get little new from them. A short "arvioi" part would add demand.
- s8 d: both readings give U_D ≈ 2,2 V. Say in the rubric that readings within about 0,1 V are accepted, since the answer tolerance is 10 %.
- docs/coverage exists only per course (FY1–FY8), none for a unit, so no coverage judgement was possible.

## Checked
- Level: all eight tasks are authentic, unfamiliar situations (charged spheres, demo capacitor, lab data, power line, solar report, ion engine, alpha particle, LED). Titles and prompts do not name the formula. s3 a names inverse proportionality, but only as a hypothesis to test, and b asks the pupil to construct the linearising quantity.
- Rising demand within tasks: s1 a-d (force, charge, charge sharing, new equilibrium), s2 a-d, s6 a-d all rise from calculation to a justified judgement.
- Source material: s3 data with constant term interpreted (stray capacitance), s5 flawed report to criticise (open-circuit voltage times short-circuit current), s7 and s8 graphs to read.
- Rubrics: criteria are specific and awarded for relevant things (FBD, equation, units/sig. figs, reasonableness). Word-task criteria (s4, s5, s6 d) are observable. Points are 15 each and 20 for s3, total 125, consistent with teacher.md.
- Solutions: staged (Annettu, Kysytty, Periaate, Kaava, Sijoitus, Vastaus, Järkevyys). s1 has the force diagram before any equation. Real mistakes are listed (half distance in the sine, repulsion direction, 20 kV vs 12 kV, 4 mm as a "safe" distance, running with long strides).
- Variety: electrostatics, capacitor, data/graph, safety, experiment critique, mechanics link, potential graph, circuit.
- Workload: eight tasks, but teacher.md says which to do in class and which at home. Reasonable.
- The unit text diff (glossary, "Muista" bullets, "Virhe/Oikein" format) is clearer for fi-easy and consistent with the tasks.
- practice.py check OK. Hash from units.py (practice.py hash gives the empty hash for a unit).
