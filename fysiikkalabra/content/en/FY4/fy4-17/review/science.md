VERDICT: PASS
CONTENT-HASH: bf859051fb19d6bb

## Blocking

## Polish
- exit-ticket.json:9 — "the weight of the balloon" does not say that the gas inside is included, while lesson.md ("Buoyant force in air") says "the balloon and the helium together" — write "the weight of the balloon and the gas in it".
- inquiry.json, siirto — the answer 282 kg assumes that the load itself displaces no water; the prompt leaves this to be inferred — add "the load stays above the water".
- lesson.md, figure "ydin" — the text says the diagrams show the moment just after release, but the sinking body's velocity arrow is about four times the rising body's; only the forces are said to be to scale — shorten it to match.

## Checked
- Every number of the text, feedback, hints, mistakes, model answers and exit ticket recomputed with my own formulas; all agree.
- Archimedes' principle, its cause (pressure difference), the constant-depth conditions, F_b = G only without other vertical forces, and the neglected added mass are stated.
- Worked example: symbolic first; 0.640 and 6.40 cm, three figures justified, the check is a real one.
- Simulation run in the English preview (held: pine, steel, aluminium at 5 cm; released: ice in water, steel in mercury): G, F_b, F_rod and the settled fractions match the feedback (4.91 N at 5 cm, 91.7 %, 57.6 %).
- Simulation code: buoyancy from the submerged volume, not the cube's density; drag opposes velocity; N = G − F_b on the bottom; limits stated in the model box.
- Experiments 1–4: each setup locks everything except the varied parameter; the measured keys exist in simState.
- Predictions, experiment questions and checks: exactly one correct option each; the wrong options' feedback is right.
- Figures: "noste" arrows proportional to depth, "ydin" 37 % and 60 %, "kaava" 60 %, "esimerkki-tulos" 64 %, all to scale.
- Force diagrams: check-a right, b, c and d one error each as their feedback says; malli-lanka T + F_b = G; no third-law pairs, velocity and acceleration never drawn as forces.
- Scope: inside FY4 and the teacher's note on buoyancy (B 321).
