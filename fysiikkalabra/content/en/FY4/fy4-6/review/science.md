VERDICT: FAIL
CONTENT-HASH: 5c617dc7fdf227e0

## Blocking
- lesson.md:25 — A (error): the friction graph's description (aria-label) says "A normal force of 100 newtons presses the box against the floor". The normal force acts on the box from the floor and pushes it away from the surface; what presses the box down here is its weight. It contradicts the lesson's own retrieval feedback on the normal force, and a screen-reader student gets only this sentence. The error is older than this change. — "The normal force of the floor on the box is 100 newtons." Source: figures.json:3 (key from lessons/FY4/fy4-6/figures.py:125).

## Polish

## Checked
- Recomputed: worked example 1.48 m/s² and 48.0 N; mu0 0.499; data mean 0.350; conveyor 20.3 N; tan 17° = 0.306; T = 113 N; Moon 97 N; every mistake value.
- Model values 3.41, 6.71 and 8.60 N at 10°, 20° and 26°; 5.24 N at 27°; 3.22 m/s² at 35°; slipping starts at 26.6°.
- Sim code: static friction G_x up to mu0 N, then mu N; experiments lock the other parameters and record existing simState keys.
- N = mg cos α and tan α = mu0 are stated with their conditions; the model limits of the friction law are given.
- Force diagrams: directions, points of application, dashed components and equations agree; model diagram for the rope has four forces and T = G_x + F_mu.
- Choices: exactly one correct option each, distractor feedback right.
- Numbers in the inquiry and exit ticket equal the Finnish set; the lesson text differs only in figure label coordinates.
- No English captures exist; the figures were judged from the shared drawing code and the Finnish captures.
- New "(below on a phone)" matches the sim's stacked layout; hint 3 now leaves the division to the student.
