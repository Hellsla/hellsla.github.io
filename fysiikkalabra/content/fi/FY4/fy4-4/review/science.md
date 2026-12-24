VERDICT: PASS
CONTENT-HASH: 9f53dce5f3381c20

## Blocking

## Polish
- assets/sims/fy4/fy4-4/sim.js, `motion()` — an arrow is never shorter than 10 px, so accelerations below about 0.83 m/s² (such as 0.5 N on 1.5 kg) are all drawn equally long — lower the limit or say that short arrows are not to scale.

## Checked
- Mode: full. lesson.md, inquiry.json, exit ticket, lesson-answers.py and sim.js read in full.
- All numbers recomputed: worked example 1.02 m/s² up, siirto 7000 N, check-2 1.0 m/s², check-3 1.7 m/s², and every mistake value.
- Simulation run in the browser with F = 0–3 N, three masses, both starts and both directions (60 runs): a = ΣF/m, v, x and the stop before the track's end all agree with my own model.
- Experiments: each isolates its varied parameter and gives the numbers the feedback quotes (1.0 and 2.0 m/s²; 2.0 and 1.0 m/s²; ±2.0 m/s²).
- Model limits (no friction or air resistance, constant pull, G long beside F) are said at the simulation.
- Force diagrams measured: kokonaisvoima T : F_μ about 3 : 1 and ΣF their difference; nosturi T = G, T = G, T > G, T < G; esimerkki T/G = 1.10; malli-kirja F : F_μ about 5 : 3 and N = G.
- valitse: only a has T > G and no invented force; b, c and d have one error each, the one their feedback names.
- Velocity and acceleration stand beside the body in their own colours; no third-law pair in a diagram.
- Net force along the acceleration, not the velocity: the same in theory, summary, options and exit ticket.
- Hash the same at the start and the end.
