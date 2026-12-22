VERDICT: PASS
CONTENT-HASH: 3e3c7592f8d7c322

## Blocking

## Polish
- inquiry.json:448 (simulaatio.model) — the Jännitys menu also sets the spring's longitudinal speed (2,0 / 1,0 m/s), but the box explains the speed only for a rope (mass per length, tension). C, since no experiment varies tension for the spring. Add "Jousessa nopeudet ovat samat mallin arvot."
- lesson.md:309 — "Tulo fλ on silti edelleen 2,0 m/s" uses a speed never given. Say first "narussa, jossa v = 2,0 m/s".
- inquiry.json:710 (siirto, Järkevyys) — "kävelyvauhtia, sopii löysään pöytäjouseen" is an opinion, not a check. The 10 · T check before it is enough.

## Checked
- I recomputed every number in one script with my own formulas: kertaus, koe 1–3 (front 6,0 m in 3 s, P max 5,0 cm sampled at 60 frames/s, λ = 4,0 / 2,0 / 1,0 m, fλ = 2,0 m/s, λ = 1,0 m at low tension), graphs figure, example 2,4 m/s and 0,80 m, siirto 4,0 s with mistakes 25 and 9, tarkistus 2 2,7 m/s with mistakes 1,35, 0,833 and 5,4, tarkistus 1. All match lesson-answers.py.
- sim.js uses y = A sin(2πf(t − x/v)), zero ahead of the front, and the pulse is λ/2. The λ marker sits on true crests and compressions, and the shading sign is right. dyMax and dxMax reset on change, so koe 1 gives 5,0 / 0 cm (rope) and 0 / 5,0 cm (spring).
- Every experiment locks all but its varied key, and simState gives each measured key.
- Each prediction and check has exactly one correct option, and every distractor's feedback is right physics. The longitudinal reference in ennuste 1 appears only after koe 1.
- The graphs figure is to scale (λ = 1,0 m, T = 0,50 s, A = 4 cm). Valokuva crests are at 0,5, 2,0 and 3,5 m. In the birth figure the front moves λ/4 per T/4 with the correct source phase. The types figure's labels match the coil spacing.
- Conditions are stated: ideal model, small amplitude, dispersion and tsunami as exceptions, frequency kept at a boundary.
- Scope fits the slot. Reflection is deferred and light is absent.
- The example and the numeric tasks solve symbolically first, with justified significant figures and real checks.
- The exit ticket and the model answer agree with the theory and call the numbers model values.
- Hash is the same at start and end.
