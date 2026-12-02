VERDICT: PASS
CONTENT-HASH: 3f82da5720546683

## Blocking

## Polish
- lesson.md:147 (aria-label of figure "birth") — "Rintaman takana naru on levossa" can be read as the disturbed part of the rope; the sim's model box says "Rintaman edellä väliaine on levossa" — write "Rintaman edellä" (or "Rintaman oikealla puolella") so the two agree.
- inquiry.json koe-2 — λ and v in the measurement table are the sim's formula values (λ = v/f), so the f·λ = v check only confirms the program's arithmetic; the intro already asks the student to check λ against the ruler, which is the real evidence. Consider making that ruler reading part of the conclusion's criteria.

## Checked
- One recompute script (own formulas vs lesson-answers.py): kertaus 2,0 Hz; pysähdy 2,0 m/s; worked example v = 2,4 m/s, λ = 0,80 m, check vT = 0,80 m; misconception 2,0 → 1,0 m; siirto 4,0 s and its mistakes 25 and 9,0; tarkistus-2 2,7 m/s and mistakes 1,35 / 0,833 / 5,4; tarkistus-1 1,5 → 0,75 m; koe values 6,0 m, 0,50 s, λ = 4,0/2,0/1,0 m. All agree.
- Model: y = A sin(2πf(t − x/v)) behind the front, zero ahead; sim.js implements exactly this; pulse = half period = one crest of length λ/2; crest (off λ/4) and compression (off λ) positions for the λ bracket are correct; spring shading uses compression where ds/dx < 0, displacement to ruler scale as stated; rope displacement enlarged, stated.
- Sampled max |y| of P at 60 frames/s is 5,0 cm (4,97 at 2 Hz), matching the feedback; dyMax/dxMax reset on every parameter change, so koe-1 gives poik 5,0/0 and pitk 0/5,0.
- Experiments: each varies one parameter with the others locked; simState has xFront, dyMax, dxMax, lambda, v, f.
- Predictions: exactly one correct option in ennuste-1, ennuste-2, kertaus, virhe, tarkistus-1, tarkistus-3; each distractor's feedback names the right reason.
- Figures: birth figure shapes match the model at T/4…T (trough near the source and crest at 3λ/4 at t = T); graphs figure λ = 1,0 m, T = 0,50 s, A = 4 cm to scale; valokuva crests at 0,5 / 2,0 / 3,5 m.
- Conditions stated: ideal-model energy without matter (Stokes drift and thermal motion mentioned), speed independent of frequency for an ideal rope and for sound in air, small amplitude, dispersion and tsunami as exceptions; frequency kept across a boundary.
- Scope: transverse and longitudinal waves and v = fλ only, no light; reflection deferred to the next chapter; formula section named after the MAFY law.
- Worked example and siirto/tarkistus-2 solutions are complete (symbolic first, units, significant figures, real check).
