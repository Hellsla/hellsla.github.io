VERDICT: PASS
CONTENT-HASH: 753940f7b6b3bd4f

## Blocking

## Polish
- lesson.md:164 — "Homogeeninen kenttä työntää jokaista varattua hiukkasta kohti levyä samalla voimalla" can be read as the same force on every particle whatever its charge — say "jokaista varattua hiukkasta koko matkan yhtä suurella voimalla" or "voimalla $qE$".
- lesson.md:197 — "Ukkospilven alla kenttä voi olla jopa kymmeniä kilovoltteja metriä kohti": at ground level, point discharges usually keep it to about 5–15 kV/m. The tens of kV/m are found aloft — "maan pinnalla jopa yli 10 kV/m" would be safer.
- inquiry.json tarkistus-2 (feedback of the correct option and of the "kaikissa kolmessa" option) — figure abc draws no field lines at all near C, so "viivat ovat harvassa / kaartuvat ja harvenevat" describes the theory picture, not this figure. Write "kohdassa $C$ ei ole kenttäviivoja lähellä, joten kenttä on heikko".

## Checked
- One script (numpy, my own strip-model solver with N = 40 and N = 400) recomputed the sim's force for koe-1 (h 0.5–3.5 cm: 100.0 µN), koe-2 (±50/100/150 µN, E = 5.0·10⁴ N/C), koe-3 (200/133/100/80/66.7 µN, Ed = 2000 V at every d) and koe-4 (100, 99.6 at 7 cm, 92 at 9 cm, 76 at 10 cm, 53, 35 µN). All agree with the feedback, the model answers and the numeric answers. N = 400 shows the 40-strip discretisation error is under 2 % even at the plate end.
- Profile figure: all 20 polyline points match the model within 0.2 kV/m (50 kV/m out to 7 cm, 38 kV/m at the end, 9 kV/m at 14 cm). The axis scales are linear, so "mittakaavassa" holds.
- sim.js: the strip potentials (∫ln r), the field integrals and E = −∇V are consistent, so the sign is right (F points down for q > 0). Readout F = |qE|; simState gives F at every initial state used. Each experiment locks everything except its varied parameter. The h clamp to d − 0.5 cm keeps koe-3 valid.
- Model box states 2D, conductors at ±U/2, ball does not disturb the plates, weight not shown, values are model values.
- Theory: E = F : q, F = qE with sign, unit identity V/m = N/C, the derivation of E = U : d from W = qEd = qU, the validity condition (wide plates, far from the ends), why the plate field does not depend on distance (C).
- Worked example: E = 1.0·10⁵ V/m, mg = 4.807·10⁻¹⁴ N, q = 4.807·10⁻¹⁹ C, n = 3.0006. The sign follows from the force pointing up toward the + plate. Two significant figures, justified.
- Electron: F = 8.0·10⁻¹⁵ N, weight 8.9·10⁻³⁰ N.
- siirto 1333 m/s² and both of its mistake values (1.33 and 2.67). Weight 0.74 % of F (stated "alle prosentti"), a ≈ 136 g (stated "noin 140").
- virhe (4.0·10⁴, 400, 36 V·m), kertaus (24 nN, 48 nN), exit ticket (3.0·10⁵ V/m). Each choice item has exactly one correct option, and every distractor's feedback is right.
- tarkistus-1: E down, F on the electron up. The option figures and the electron figure show F and a against E, in the right colours.
