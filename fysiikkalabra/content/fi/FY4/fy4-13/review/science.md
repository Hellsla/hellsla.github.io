VERDICT: PASS
CONTENT-HASH: 15a6f4dcd532f172

## Blocking

## Polish
- lesson.md:14, pics/fy4/fy4-13-tilanne.webp — G₂ is drawn too long: measured G₁ : N : T₁ : T₂ : G₂ = 155 : 155 : 56 : 51 : 106 px, so the cart's diagram gives a ≈ 0,35g and the weight's a ≈ 0,5g. The order of lengths and the text are right and no scale is claimed — shorten G₂ to about 80 px.
- inquiry.json:113 (sim howto) — the diagrams and readings are shown before the start with T < m₂g, but the lesson says a cart held still has T = m₂g — say that they describe the motion after release.
- inquiry.json:428 (check-1, option g) — "kokonaisvoima on paino miinus jännitysvoima" describes the heavier body; the lighter one's net force is T − G₁, upwards — name both.
- inquiry.json:379, 438 (siirto, check-2) — the prompts call the string only light, while the solutions also use "venymätön" — add it to the prompts.

## Checked
- Full review: lesson, inquiry, lesson-answers.py, exit ticket, sim-spec and sim.js.
- All numbers recomputed by solving both equations of motion: example 2,80 m/s², 4,20 N; exp-1 T 2,45 / 3,27 / 3,68 N, net 1,635 N; exp-2 3,68 N, net 0,736 N; data 3,27 N; siirto 0,307 kg; check-2 3,36 N; check-3 3,27 m/s², 5,23 N; the mistake values agree too.
- Simulation run in the preview: all 32 combinations give my a, T and net forces; both situations end at 0,60 m with v² = 2as.
- Experiments lock the situation and m₂ and vary only m₁; simState gives the measured keys.
- Changed picture virhe.webp measured: N 171 px, G₁ 172 px, so G₂ on the cart is now the only error, as the feedback says.
- Atwood picture: T₁ = T₂ within 2 px, G₂ = 2G₁, T between the weights; pulkat and esimerkki are to scale from their coordinates.
- Force diagrams: right body, no third-law pair on one diagram, v and a never drawn as forces; equations and signs match.
- Conditions stated: light inextensible string, light frictionless fixed pulley, no friction or air resistance; equal tensions follow from these, not from the third law.
- Each choice has exactly one right option; exit ticket and model answers agree with the theory.
- Rounding and reasonableness checks sound; scope inside FY4; hash the same at the start and the end.
