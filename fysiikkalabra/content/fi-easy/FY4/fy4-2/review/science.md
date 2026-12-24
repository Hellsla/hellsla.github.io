VERDICT: PASS
CONTENT-HASH: 254c88633f926017

## Blocking

## Polish
- lesson.md:152 — (carried over) the theory fits x = At² + Bt + C, the data task uses s — say once that s is here the position measured downwards.
- assets/sims/fy4/fy4-2/sim.js, `road()`/`tipLabel()` — on the wide canvas, when the velocity arrow is stopped at the left edge (v₀ = 0, a = −2, t = 6 s), its label jumps to the tail, because the margin fh·1.1 + 10 is a fraction too small — add 1–2 px.
- lesson.md:145 — "Kappale on hetkellä t = 0 paikassa x₀. Sen paikka on silloin alkupaikka plus siirtymä" can be read as the position at t = 0 — write "Sen paikka hetkellä t on alkupaikka plus siirtymä".
- inquiry.json:7 — "mittaamaan putoamiskiihtyvyyden sovittamalla": the points are given and the value is determined from a fit, not measured — "määrittämään", as in the section heading.

## Checked
- The earlier blocking item is closed. Measured from canvas pixels: 8 edge settings at each of 360, 390, 768 and 1280 px on the fi-easy page (the full 845-setting sweep was run on the Finnish page; sim.js is the same file); no velocity or acceleration arrow leaves the canvas, and lengths follow v and a within the pale edge of the head.
- `howto` ("the longest arrow is always visible") is now true; near an edge the arrow slides, its length unchanged.
- Simulation x and v equal v₀t + ½at² and v₀ + at at every setting tested; tangent, signed area and scales read in the code.
- lesson.md, inquiry.json, exit ticket read in full in this language; lesson-answers.py and sim.js are identical to the Finnish packet.
- Recomputed: worked example 9.44 s, 8.72 m/s, −25.4 s; take-off 1.875 m/s²; scooter 32 m; stone 4.9 m and 14.7 m.
- Own least-squares fit: A = 4.884 m/s², B = 0.126 m/s, C = 0.001 m, so a = 9.77 m/s².
- Experiments lock v₀ and a and vary t; the tangent ends of experiment 3 are (1.8; 1.8) and (4.2; 16.2).
- One right option in each choice; every distractor is wrong for the reason given.
- Figures: labels and descriptions read in the source; pictures seen only as the Finnish captures (opening picture, strobe, fall-points, check-tv).
- Hash the same at the start and the end.
