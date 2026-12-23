VERDICT: FAIL
CONTENT-HASH: dac63e15f3a3c2b3

## Blocking
- A — inquiry.json:115 (`howto`: "pisin nuoli on aina tiellä näkyvissä") and assets/sims/fy4/fy4-2/sim.js, `road()`, the velocity arrow (`L = v / vmax * …`, drawn from the cart) — the claim is false: near the edge of the road the longest velocity arrow runs off the canvas and loses its head (seen in the browser). Width 390: v₀ = 0, a = 2, t = 6 s, which is where *Käynnistä* in Koe 1 ends (tip at about x = 654 of 600). Widths 1280 and 390: v₀ = 0, a = −2, t = 6 s, and v₀ = 6, a = −3, t = 6 s (tips at about x = −34 and −49 at 1280). — Keep the whole arrow on the canvas without changing its length ratio (move the tail near an edge, as `motion()` in the fy4-4 sim does, or shorten the common scale). Removing the claim alone leaves the cut arrow. The en and fi-easy texts make the same claim.

## Polish
- lesson.md, "Putoamiskiihtyvyyden määrittäminen mittauksista" — (carried over) the theory fits x = At² + Bt + C but the data task uses s — say once that s is here the position measured downwards.

## Checked
- Mode: full. lesson.md, inquiry.json, exit ticket, lesson-answers.py and sim.js read in full.
- All numbers recomputed: the worked example (9.44 s, 8.72 m/s, rejected −25.4 s), siirto 1.875 m/s², check-2 32 m, the 1 : 3 : 5 distances and every mistake value agree.
- Own least-squares fit: A = 4.884 m/s², B = 0.126 m/s, C = 0.001 m, so a = 9.77 m/s²; residuals at most 2.4 mm.
- Simulation: x and v equal v₀t + ½at² and v₀ + at at seven settings on both widths; the experiments isolate t; the tangent ends of Koe 3 are (1.8; 1.8) and (4.2; 16.2).
- Choices: one right option each, and every distractor is wrong for the reason its feedback gives.
- New opening picture measured: the arrows grow in nearly equal steps and the distances go about as 1 : 3 : 5 : 7. Earlier polish item closed.
- Strobe picture measured: gaps 1 : 3 : 5, velocity arrows 1 : 2 : 3, acceleration arrows equal. check-tv and fall-points match their data.
- Hash the same at the start and the end.
