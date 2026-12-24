VERDICT: PASS
CONTENT-HASH: a18c4c8cff197de4

## Blocking

## Polish
- inquiry.json:115 (howto) — "Samanväriset nuolet ovat aina samassa mittakaavassa" can be read as holding between the experiments too, but the force scale differs in koe 1 and koe 2 (bars 100 µN and 500 µN) and zooms out once in free use — "Nuolet $\overline{F}_1$ ja $\overline{F}_2$ ovat aina keskenään samassa mittakaavassa, samoin kiihtyvyysnuolet".
- sim.js `record`/`reset` — the initial state of koe 2 may still leave a graph point at r = 4 m that the student never chose (it lies on the right curve) — clear the points after the initial state is set.
- inquiry.json:350 (siirto) — the radius has four figures but the answer three — 2642 km, accepting 2640 km.
- inquiry.json:362 (tarkistus-1, right option's feedback) — "Massa kertoo aineen määrän" can be read as ainemäärä — "Massa on kappaleen ominaisuus eikä riipu paikasta".

## Checked
- The law's conditions (point masses, spherical symmetry, distance between the centres) are stated where it is used; the deepening status of field strength is said.
- Recomputed: 0,280 µN, 1,96 N, 3,3·10⁻²⁵ m/s², 8,93 m/s²; field strengths 1,62, 3,71, 9,80, 24,8, 274 m/s².
- Worked example 1,986·10²⁰ N, Moon 2,70·10⁻³ m/s²; symbols first, conversion and rounding right.
- Koe 1: 83,4, 250, 417 µN; a₂ = 41,7 nm/s² at every m₂. Koe 2: 742, 185, 82,4 µN, ratio 4,00, F r² = 6674 µN·m².
- Moon test 2,724 against 2,698 mm/s²; transfer 2641,9 km; check 2 9,0 N; the mistake values match their feedback and lie outside the accepted bands.
- Simulation run in the browser at 1280 and 390 px in six states (the packet's captures show the older drawing): forces and accelerations equal my values; F₁ and F₂ equal and opposite, each starting in the body it acts on; force scale constant within an experiment (24 and 120 px for 83,4 and 417 µN; 120, 53, 5,9 px for r = 2, 3, 9 m).
- Each experiment locks everything but its varied quantity; 0,30 mm in a minute is right.
- Figures: directions, bodies, equal lengths and third-law pairs right; F–r points and planet arrows to scale.
- Every choice has exactly one right option; distractors are wrong and their feedback right.
