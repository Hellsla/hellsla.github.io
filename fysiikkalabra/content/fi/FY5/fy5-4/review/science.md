VERDICT: PASS
CONTENT-HASH: 62426f57a6cb906a

## Blocking

## Polish
- lesson.md:262 (Järkevyys) — on wet asphalt with μ0 ≈ 0,50 the example needs 0,51, so the grip would just fail; "pito on rajoilla" is fair, but "pito ei aivan riitä" would match the numbers exactly — optional.
- inquiry.json pred-2 correct option — "ajautuu radan ulkoreunan yli" holds clearly above the limit; just above it (e.g. 20 m/s, r = 50 m) the sim's slide circle (51 m) stays on the asphalt. The model box and sim-spec say so; a student who tries 20 m/s in the sim could add "selvästi rajan yläpuolella" to the option — optional.

## Checked
- Recomputed in one script: worked example (15 m/s, 6000 N, μ0 = 0,5097, rounded up to 0,51 correctly as an "at least" value, a_n = 5,0 m/s², G = 11,8 kN); graph points (2,0 / 8,0 / 4,0 m/s²) and the curves' pixel scale (to scale as claimed).
- Koe 1 table (0,5–18 m/s², 750–27 000 N, Fmax 11 772 N, grip fails between 15 and 20 m/s), numeric 19,81 m/s and both mistake values (22,15; 392,4); slide radii 79,6 m and 114,7 m.
- Koe 2: ratio 0,920 for every mass; setup locks r, v and surface, varies m; simState has Ftarve, Fmax, pito.
- Siirto 15,34 m/s (mistakes 18,79, 10,85); check-2 148 N (150 N within tolerance; mistakes 47,1 and 294 N); check-3 T = 0,765 N, N = 1,67 N; exit ticket factor 9.
- sim.js: a_n = v²/r, N = mg, grip test m v²/r ≤ μ0 mg; sliding keeps speed v and turns at μ0 g/v towards the turn's centre (sign checked, CCW); velocity and acceleration arrows' screen directions correct; friction arrow length and bar scale with G. Limits (friction kept at μ0 mg while sliding, not to scale) stated in the model box.
- Force-diagram figures: kaarre, esimerkki (F_μ ≈ 0,51 G drawn), nyppylä (N ≈ 0,6 G and 1,4 G), Etsi virhe (F_kp up, N < G), four Valitse options (exactly one right, each wrong one has one error), check-1 options; only real interaction forces, a_n drawn apart in orange.
- Every prediction has exactly one correct option; all distractor feedback correct and names the mechanism (no outward force; Δv direction; mass cancels).
- Centrifugal force handled correctly (inertial frame, pseudo-force only in a rotating frame); keskeisvoima as a sum of real forces, consistent with glossary.
- Friction terms per P8 (lepokitka, täysin kehittynyt lepokitka eli lähtökitka); g = 9,81 m/s².
- Scope: no angular quantities; within FY5 "tasainen ympyräliike ja normaalikiihtyvyys".
