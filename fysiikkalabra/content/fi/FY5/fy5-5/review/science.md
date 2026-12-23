VERDICT: PASS
CONTENT-HASH: cd84700621d71f1d

## Blocking

## Polish
- inquiry.json:115 (howto) — "Samanväriset nuolet ovat aina samassa mittakaavassa" does not hold for arrows drawn at the minimum length (F below about 29 µN at 1280 px and 46 µN at 390 px). At 390 px, m₁ = 1 t, m₂ = 10 t, r = 10 m, accelerations 6,67 and 0,667 nm/s² look equal — fix: add "lyhimpiä nuolia verrataan lukuarvoista".
- sim.js:45, 75 (`reset`, `record`) — the initial state of koe 2 still leaves a graph point at r = 4 m that the student never chose (it lies on the right curve) — fix: clear the points after the initial state is set.
- sim.js, `arrow` — below about 20 µN the dark rim covers the red head, so colour and direction are hard to see — fix: a thinner rim for the shortest arrows.
- lesson.md:120, inquiry.json:356 — field strength is called deepening content, yet the level 1 exercises are said to use its formula — fix: say that those tasks are deepening.
- inquiry.json:350 — the answer is given to three figures although the radius has four — fix: give 2642 km as the answer and accept 2640 km.

## Checked
- Text and table recomputed with own formulas: 0,280 µN, 686 N, 1,96 N, 3,3·10⁻²⁵ m/s², 8,93 m/s² and all five g values agree.
- Worked example 1,986·10²⁰ N, Moon 2,70·10⁻³ m/s²; symbolic first, conversion, rounding and estimate right.
- Inquiry numbers agree: koe 1, koe 2, Moon test 2,724 and 2,698 mm/s², transfer 2641,9 km, check 2 9,0 N; mistake values match their feedback.
- Every choice item has exactly one correct option; distractors are wrong and their feedback is right.
- Simulation run at 1280 and 390 px in eleven states each: F₁, F₂, a₁, a₂ match F = γm₁m₂/r² and a = F/m; scale bars stay at 200 µN and 50 nm/s².
- Longest arrows (10 t, 10 t, 2,0 m) stay on the canvas, equal and opposite, each starting at the body it acts on.
- Experiments isolate m₂ and r; spheres (radius 0,93 m at 10 t) never overlap; 0,30 mm in a minute is right.
- Figures: force directions, bodies, equal lengths and third-law pairs right; F–r points and planet arrows to scale.
- The law's conditions (point masses, spherical symmetry, centre distance) are stated where it is used.
