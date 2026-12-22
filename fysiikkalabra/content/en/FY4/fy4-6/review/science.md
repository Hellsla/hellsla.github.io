VERDICT: PASS
CONTENT-HASH: 86e517156a76c5d5

## Blocking

## Polish
- assets/sims/fy4/fy4-6/sim.js, `situation()`, velocity arrow — its length is capped at 70 px, reached at about 2.1 m/s, so late in a fast slide the arrow stops growing while the box still accelerates; the printed v is right — choose a scale that covers the fastest run (about 3.3 m/s).
- figure `kitka` — the label "static friction" lies across the red line at 30 N — move it left or up.
- inquiry.json `siirto` — a "moving walkway" carries people; the source means a luggage belt — "conveyor belt".

## Checked
- Previous blocking item fixed: the friction graph's description now says "The normal force of the floor on the box is 100 newtons", in the page and in its source; it agrees with the text, the graph and the retrieval feedback.
- Graph seen on the page: rises 1:1 to 50 N, drops to 35 N, as mu0 N and mu N give for N = 100 N.
- Recomputed with own formulas: 1.48 m/s² and 48.0 N; mu0 0.499; data mean 0.350; belt 20.3 N; tan 17° 0.306; T 113 N; Moon 97 N; the mistake values.
- Simulation driven on this page: friction 3.41 N at 10°, 8.60 N at 26° (at rest), 5.24 N at 27° (sliding); 3.22 m/s² at 35° for 2 and 4 kg.
- N = mg cos α and tan α = mu0 stand with their conditions; the limits of the friction law are stated.
- Friction opposes relative sliding; truck, walking and belt examples point the right way.
- Force diagrams: theory, example, error and option figures seen on the page; directions, dashed components and lengths right, one error in each wrong option. The rope diagram was checked from its code: T = G_x + F_mu.
- Choices have one correct option each with right feedback; experiments lock the other parameters; model answers and exit ticket agree with the theory.
- Hash the same at the start and the end.
