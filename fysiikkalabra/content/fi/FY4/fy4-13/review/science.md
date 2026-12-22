VERDICT: PASS
CONTENT-HASH: 023020a6576f84ce

## Blocking

## Polish
- lesson.md:323 and exit-ticket.json q1 — "Ne vaikuttavat eri kappaleisiin mutta kuuluvat eri vuorovaikutuksiin": the "mutta" joins two facts that do not contrast. The physics is right; "ja kuuluvat" (or "eivätkä kuulu samaan vuorovaikutukseen") reads more logically.
- inquiry.json exp-2 solution "Vastaus" — the rounding sentence ("kolme merkitsevää numeroa ... mutta erotuksella on vain kaksi") is muddled. The deciding rule is that a difference keeps the readings' decimals (hundredths), which gives 0,74 N. Say only that.
- assets/sims/fy4/fy4-13/sim.js situation() — after the run ends (done), the frozen frame still shows the v and a arrows at the bodies' final position. This is the same as before the redraw and is acceptable as "the moment the run stopped". If it ever confuses students, a short "pysäytetty" mark would make the frozen frame clear.

## Checked
- Read the whole packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, the guardrails and the force-diagram standard. Hash taken at the start and the end: unchanged.
- `git diff origin/main -- sim.js`: only the drawing changed (wall, floor, table, clamp rod, pulley with spokes, string, wheels, weights, open arrow heads). `physics()`, `tEnd`, the `simState` keys, the option lists, the adapter and the force diagrams are untouched.
- The new drawing is consistent with the motion. The pulley spokes turn by s/r, clockwise when the cart moves right or when m2 falls (dir > 0). The wheels roll by s/r without slipping. At s = 0,60 m the bodies stay above the floor and the cart stays clear of the pulley.
- v (blue) and a (orange) use open heads beside the bodies and never sit in a force diagram. Forces stay red with filled heads, every force diagram uses one scale and every body is a rectangle. I checked this in the 1280 px and exp-2 390 px screenshots.
- One Python script recomputed every number against the text: the worked example (2,80 m/s², 4,20 N, 1,68 N), pred-1/2, exp-1/2 answers and mistakes, aineisto (3,265 N, 1,63), siirto (0,3073, 0,2446, 0,2032), check-1/2/3 (3,3, 3,363, 5,61, 4,48, 5,2). All agree.
- Experiments: tapa and m2 are locked and only m1 varies. All their values are among the sim's options, and simState gives T, a and G1. At exp-2 m1 = 1,0 kg the sim's dir = −1 branch gives a = 3,27 m/s² and T = 6,54 N, which is correct.
- Every prediction has exactly one correct option, and each distractor's feedback names the right physics. In the Etsi virhe item, G2 drawn on the cart is the one error.
- The exit ticket (doubling m1 lowers a and raises T toward m2g) matches the theory, and so do the conclusion's model answer and check-3's model answer.
- The model's conditions (light inextensible string, light frictionless pulley, no friction or air resistance) are stated in the theory, the sim box and the tasks. T1 and T2 are correctly not a third-law pair.
