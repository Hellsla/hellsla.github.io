VERDICT: PASS
CONTENT-HASH: 18999f2b07d53ce9

## Blocking
None.

## Polish
- inquiry.json:296 — "Aalto kuljettaa siis energiaa, ei ainetta" lacks the condition that the theory and the Finnish model answer state — add "kuten ideaalisessa aaltomallissa".
- lesson.md:42 — "Samaan suuntaan kuin aalto etenee" can be read as the coils moving only forward with the wave; the next sentences correct it — write "Edestakaisin aallon etenemissuunnassa".
- inquiry.json:122 — the box explains the speed for the rope only, but the tension menu also sets the spring's speed (C; no experiment varies it) — add that the spring uses the same two model speeds.
- assets/sims/fy5/fy5-10/sim.js:159 — the propagation arrow is labelled plain $v$, while the lesson's figures now label the same arrow $\overline{v}$ — use the overline on the arrow; the readout's magnitude $v$ stays plain.

## Checked
- Round 1 Blocking corrected: inquiry.json:377 now gives 0.24 m·s and says it is not a unit of speed; the comment in lesson-answers.py is corrected too.
- Numbers recomputed and compared with lesson-answers.py, all agree: 2.0 Hz; 2.0 m/s; example 2.4 m/s, 0.80 m; siirto 4.0 s (mistakes 25, 9); tarkistus-2 2.7 m/s (1.35, 0.833, 5.4); tarkistus-1 1.5 → 0.75 m; exit ticket λ/3.
- Simulation run on this language's preview, no page errors: P 5.0/0 cm (rope), 0/5.0 cm (spring); λ = 2 and 1 m at 1 and 2 Hz with v = 2.0 m/s; low tension v = 1.0 m/s, λ = 1 m; one pulse; front at vt.
- sim.js: delay x/v, rest ahead of the front, λ marks on crests and compressions, compression shading and maximum-displacement logic are right.
- Experiments lock everything but the varied key; simState gives every measured key.
- Figures viewed: hero, types, birth (front λ/4 per T/4, source phase right), graphs, valokuva (crests 0.5, 2.0, 3.5 m), four option figures.
- One correct option per choice; every feedback names the real error.
- Conditions stated in the theory: ideal model, net transport, small amplitude, dispersion, frequency kept at a boundary.
- Solutions: symbols first, rounding justified, checks real. Scope kept: no light, no ω.
