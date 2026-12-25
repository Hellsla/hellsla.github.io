VERDICT: PASS
CONTENT-HASH: 626733b17a1e3727

## Blocking

## Polish
- lesson.md:14, pics/fy4/fy4-13-tilanne.webp — G₂ is drawn too long: measured G₁ : N : G₂ : T₂ = 154 : 155 : 106 : 53 px, so the cart's diagram gives a ≈ 0,36g and the weight's ≈ 0,5g. The order of lengths is right and no scale is claimed — shorten G₂ to about 77 px (m₂ = 0,50 kg, m₁ = 1,0 kg).
- pics/fy4/fy4-13-virhe.webp — N is about 8 % longer than G₁ (185 and 172 px), though the description and one feedback ("kuten kuviossa") say they are equal — make them equal, so that G₂ is the only error.
- inquiry.json:113 (sim howto) — before the start the cart stands still, and by the lesson a held cart has T = m₂g, but the visible diagrams and readings show T < m₂g — say that they describe the motion after release.
- inquiry.json:428 (check-1, option g) — "kokonaisvoima on paino miinus jännitysvoima" fits only the heavier body; the lighter one's net force is T − G₁, upwards — name both.
- inquiry.json:395 (siirto, mistake 0,2032) — "painovoiman kiihtyvyyteen" — "putoamiskiihtyvyyteen".

## Checked
- Full review; lesson, inquiry, lesson-answers.py, exit ticket, sim-spec and sim.js read in full.
- Recomputed with own equations: example 2,80 m/s², 4,20 N; exp-1 T 2,45 / 3,27 / 3,68 N, net 1,635 N; exp-2 3,68 N, net 0,736 N; data 3,27 N; siirto 0,307 kg; check-2 3,36 N; check-3 3,27 m/s², 5,23 N; every listed mistake value.
- Simulation run in the preview: all 32 combinations give my a, T and net forces; two runs end at 0,60 m with v² = 2as; equal masses stay at rest.
- Experiments lock the situation and m₂ and vary only m₁; simState gives the measured keys.
- Arrow lengths measured: atwood matches 0,30 and 0,60 kg; pulkat (T/F = m₂/(m₁+m₂)) and esimerkki are to scale from their coordinates.
- Force diagrams: only forces on the body, N = G₁, T₁ = T₂, v and a off the bodies, no third-law pair on one diagram; equations match.
- Conditions stated: light inextensible string, light frictionless fixed pulley, no friction or air resistance; equal tensions follow from these, not from the third law.
- Each choice has exactly one right option; exit ticket right (a falls, T rises towards m₂g).
- Rounding and reasonableness checks sound; scope inside FY4.
- Hash the same at the start and the end.
