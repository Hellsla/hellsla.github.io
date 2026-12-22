VERDICT: PASS
CONTENT-HASH: 783f369a31b7a0f5

## Blocking

## Polish
- inquiry.json:296 — "Aalto kuljettaa siis energiaa, ei ainetta" lacks the condition that the Finnish model answer and the theory state — add "kuten ideaalisessa aaltomallissa".
- inquiry.json:122 — the box explains the speed for the rope only, but the tension menu also sets the spring's speed (C; no experiment varies it) — add that the spring uses the same two model speeds.

## Checked
- Every number recomputed in one script with my own formulas and compared with lesson-answers.py: kertaus 2.0 Hz; quick check 2.0 m/s; example 2.4 m/s and 0.80 m; ennuste 2 λ 2.0 → 1.0 m; siirto 4.0 s (mistakes 25, 9); tarkistus-1 1.5 → 0.75 m; tarkistus-2 2.7 m/s (mistakes 1.35, 0.833, 5.4); exit ticket λ/3. All agree.
- The simulation was run on this language's preview page (no errors): rope 5.0/0.0 cm, spring 0.0/5.0 cm, λ = 4.00, 2.00 and 1.00 m at 0.5, 1 and 2 Hz with v = 2.0 m/s, low tension v = 1.0 m/s and λ = 1.00 m, pulse length 1.00 m.
- sim.js: y = A sin(2πf(t − x/v)) behind the front, 0 ahead of it; the λ marks sit on crests and on compressions; the shading sign (−dy/dx > 0) is right; the largest strain, 0.79, lets no coils cross.
- Experiments: each locks all but its varied key, a change resets the maxima, and simState holds every measured key.
- Figures viewed: birth (front moves λ/4 per T/4, source phase right; the alt text now correctly says the rope is at rest ahead of the front), types, graphs (λ = 1.0 m, T = 0.50 s, A = 4 cm), valokuva (crests 0.5, 2.0, 3.5 m), the four option figures.
- Conditions stated in the theory: ideal model and net transport, small amplitude, dispersion, tsunami, frequency kept at a boundary.
- Each choice item has exactly one correct option; every distractor's feedback names the real error.
- Example and numeric solutions: symbols first, rounding justified, the T·v and 10·T checks are real.
- Scope: mechanical waves only; no light, no ω; reflection left to the next chapter.
- The Selkeä suomi text was read in full; the hash is the same at start and end.
