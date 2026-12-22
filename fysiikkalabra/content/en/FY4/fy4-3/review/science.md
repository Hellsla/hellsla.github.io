VERDICT: PASS
CONTENT-HASH: ed13143d368b650b

## Blocking

## Polish
- None.

## Checked
- Read the whole packet: course goals and scope, slot, glossary, inquiry brief, lesson.md (all figures), inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, screenshot list, physics guardrails, force-diagram standard and reviewer checklist.
- `git diff origin/main...HEAD -- sim.js`: only drawing changed (crate, shadow, hand, backdrops, cards, graph glow and marker, arrow shape). `advance`, `solveEnd`, `finish`, `params`, the F/Fmu/sumFx formulas, simState keys, adapter and controls are unchanged.
- I wrote one script that recomputes every number in lesson-answers.py with my own formulas (G = 98.1 N; push a = 9 m/s²; F = 130/110/100/90 N; s = 1.125/2.25/4.5/12 m; t = 0.75/1.5/3.0/4.0 s; 96 kN; 680 N and the 160 N mistake). All agree. exp-1 numeric: s = mv0²/(2F_μ) = 9.0 m with 5.0 N friction, and the mistakes 2.25, 4.5 and 5.625 m are what they say.
- I ran sim.js in Playwright on a minimal harness page, v0 = 3 m/s on all four surfaces. simState gives s = 1.125, 2.25, 4.5, 12 m, tl = 0.75, 1.5, 3.0, 4.0 s and vl = 3 m/s on the frictionless surface, matching the model box and exp-1. During the push on carpet: F = 130 N, F_μ = 40 N, ΣF_x = 90 N.
- Force diagram in the sim (push and slide captures): the box is a rectangle and G starts at the centre. N starts at the bottom face, beside G and not on the same line. The push ends at the rear side, and friction starts at the rear bottom corner. Every arrow uses one scale (0.7 px/N; 130 N is longer than 98.1 N). There is no forward force after the release, velocity is a thin blue arrow in the situation picture only, and the hand stays at the release point.
- Screenshots at 1280 px, 390 px and exp-1 (start state at rest: only G and N, readout 0 N): nothing in them could mislead.
- Theory and figures: the curling stone (G, N, small friction, no forward force), the skaters' third-law pair on separate diagrams, the system choice (internal pair not drawn), the car and the aircraft (ΣF_x = 0, solved symbolically first, reasonableness check). The definitions agree with the glossary.
- inquiry.json: exactly one correct option in pred-1, pred-2, kertaus, tormays, virhe, check-1 and check-2, and every distractor's feedback is right. The sensor graph has a peak of 4 N and contact from 0.05 to 0.15 s, matching the feedback. siirto: the first law on the trailer, then the third law.
- exp-1 sets v0 = 3 m/s, locks v0 and varies only the surface; measured keys s, tl, vl exist in simState.
- The explain model answers (johtopaatos, lamp force diagram with its reaction forces) and the exit ticket agree with the theory; there is no later-course physics.
