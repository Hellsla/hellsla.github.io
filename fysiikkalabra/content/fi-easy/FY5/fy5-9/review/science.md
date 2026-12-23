VERDICT: FAIL
CONTENT-HASH: ea31d6087c9f42f8

## Blocking
- inquiry.json:103 (`howto`; same sentence in content/fi) — B: "Heilurilla nuolet on piirretty samassa mittakaavassa kaikilla asetuksilla" holds only for small arrows. sim.js:232 caps every pendulum arrow at 90 px, reached at a ≈ 6,9 m/s² and v ≈ 2,25 m/s. Run at l = 1,00 m, 60° (koe-5's setting): the acceleration arrow stays 90 px through the whole swing, and the velocity arrow is the same length at 2,43 and 3,13 m/s; 45° and 60° releases show equal acceleration arrows for 6,9 and 8,5 m/s². The student reads constant speed around the equilibrium position, against the lesson's own claim — add the limit, e.g. "Hyvin pitkät nuolet on lyhennetty: suurissa heilahduksissa nuolen pituus ei enää kasva, vaikka nopeus tai kiihtyvyys kasvaa." (or choose a scale that needs no cap).

## Polish
- lesson.md:237 — ten periods timed by hand stopwatch give k to three figures, while `mittaus` says hand timing is uncertain by about 0,2 s (k would be about 23,5–26,0 N/m) — let a motion sensor do the timing; numbers stay.
- lesson.md:253, figure `vaimeneva`, aria-label — "huiput pienenevät tasaisesti" suggests equal steps, but the drawn envelope is exponential — "pienenevät jakso jaksolta".
- inquiry.json:414 (`pohdi`) — equal chains do not give child and father the same pendulum length, which runs to the centre of mass — add that the swing is modelled as a mathematical pendulum of the same length.
- lessons/FY5/fy5-9/lesson-answers.py:38 — comment 2,0216 s and 2,0690 s; the periods are 2,0215 s and 2,0689 s (lesson text right).

## Checked
- All lesson and inquiry numbers, mistakes and hints recomputed with own formulas: 24,67 N/m; 0,49 s; 2,004 s; 9,83 (9,64–10,03) m/s²; 73,76 kg; 61,69 N/m.
- Large-angle table by own elliptic-integral quadrature: 1,0019; 1,0077; 1,0313; 1,0732.
- Simulation run in Chromium: T, v_max and E match experiments 1–5; energy drift under 0,01 %; T measured from the motion.
- Derivations: shadow of circular motion, hanging spring, small-angle force; no ω.
- Conditions: small swings, no friction, light string stated where used.
- Pendulum force diagram: S = G cos α, components to scale, v = 0, S and G only as forces.
- Spring figure, energy graph (0,025 J at 5 cm) and kuvaaja-k (T = 0,40 s) right.
- Choices: one correct option each, feedback right; exit ticket right.
- Hash the same at start and end.
