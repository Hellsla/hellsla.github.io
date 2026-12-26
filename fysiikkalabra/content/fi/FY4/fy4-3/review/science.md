VERDICT: PASS
CONTENT-HASH: 719070669d587c4b

## Blocking

## Polish
- inquiry.json:26 — the retrieval task gives a sliding curling stone an exactly straight (t, x) graph, and its feedback says this will tell about the forces; the theory says ice friction slows the stone slowly — write "lähes suora" and "lähes vakio", or say the slowing is too small to see in this time.
- inquiry.json:228 — "kumpikin on noin 1,4 N" at 0,07 s; the plotted readings are −1,37 N and 1,31 N — "noin 1,3–1,4 N".
- inquiry.json:314 — "kolme merkitsevää numeroa kuten annetuissa voimissa": 420 N and 260 N end in zeros, which are usually not significant — say that the zeros are read as significant here. The answer 680 N stays.
- lesson.md:189 — $F_1$ is first the engine's force on the gases (backwards) and then the thrust on the plane (forwards), a third-law pair under one symbol — say that $F_1$ is the common magnitude, or name the force on the gases separately.

## Checked
- Recomputed: 2·48 kN = 96 kN; 420 N + 260 N = 680 N; G = 98,1 N; F·s = 45 N·m gives 9,0 m; the mistake values fit their feedback.
- Sim run in the browser at 3,0 m/s: s = 1,125 / 2,25 / 4,5 m, t = 0,75 / 1,5 / 3,0 s; frictionless 12 m in 4,0 s, end speed 3,0 m/s. Pushes 130, 110, 100, 90 N. All equal my own values.
- Koe 1: v0 locked, only the surface varies, simState gives s, tl and vl after the run.
- sim.js: no forward force after release, no friction at rest; velocity is blue and off the force diagram; the minimum arrow length and the model's limits are stated.
- Collision data: readings opposite within 0,14 N, peak about 4 N, contact 0,05–0,15 s.
- Force diagrams seen (curling, skaters, systems, car, plane, cart and belt options) and the lamp's checked from its code: right forces, directions and lengths, no third-law pair on one body; each wrong option has its intended error.
- First and third law, system boundaries, weight and normal force not a pair: correct and consistent through theory, summary, feedback and exit ticket.
- Every choice task has one correct option; model answers and criteria agree with the theory.
- Hash the same at the start and the end.
