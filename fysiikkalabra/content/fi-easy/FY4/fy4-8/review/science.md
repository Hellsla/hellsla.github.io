VERDICT: PASS
CONTENT-HASH: ac3ec3da71dc3600

## Blocking

## Polish
- lesson.md:87 — "Vaunun nopeus missä tahansa kohdassa riippuu vain siitä, kuinka paljon alemmas vaunu on laskeutunut" also needs a start from rest; the figure and the quick check say so, the sentence does not — add "Kun vaunu lähtee levosta".
- lesson.md:98 — "Silloin voima lisää kappaleen energiaa": for the weight of a falling body it is the kinetic energy that grows, not the mechanical energy — "liike-energiaa" would be exact if it is the only force doing work; "siirtää energiaa kappaleeseen" fits less well here.
- lessons/FY4/fy4-8/lesson-answers.py, `run()` — still integrates the straight track with RK4 across the slope's bend, so it prints h2 = 8,368 m and v_pohja = 14,010 m/s where the simulation and the exact result give 8,370 m and 14,007 m/s. No printed number is affected — use the exact pieces as sim.js does.
- assets/sims/fy4/fy4-8/sim.js, header comment — says RK4 for every run; the straight track now uses exact constant-acceleration pieces (`stepStraight`).

## Checked
- All numbers of the text, inquiry.json and lesson-answers.py recomputed with own formulas (sim values by an independent energy balance): printed values agree.
- Simulation run in the browser: 36 runs (both tracks; h1 5, 10, 20 m; m 400, 800 kg; F 0, 200, 300 N). h2, v_pohja and s agree with the energy balance within 0,001; dEm = W within 0,04 J.
- The earlier fault (straight track, F = 0, h2 = 9,994 m) is gone: h2 = 10,000 m, dEm = 0.
- Experiments 1–3: each varies one parameter, locks the others, and simState gives the measured keys; the h2 estimate at 200 N is 7,66 m.
- Theory: work–energy theorem, sign of work, displacement against distance, weight's work counted once, and the conditions for conservation and constant force are stated.
- Figures: speed arrows in the valley 1 : √2, bars equal in sum; energy bars 160 − 64 = 96 to scale; work figure's three signs right.
- Worked example: W = −645 J, 41 %, 27 N; symbolic first, two figures justified.
- Choices: exactly one right option each, distractor feedback right; numeric mistakes match their causes.
- Model answers, exit ticket and summary agree with the theory; energy becomes internal energy.
- Hash the same at the start and the end.
