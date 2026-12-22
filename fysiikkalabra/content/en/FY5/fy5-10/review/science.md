VERDICT: PASS
CONTENT-HASH: 561b8056eab150c6
## Blocking
- none
## Polish
- assets/sims/fy5/fy5-10/sim.js:978-980 — dyMax/dxMax are the largest |y| over drawn frames, so the reading depends on the frame step (60 fps: 4.99 cm; capped 100 ms step: 4.76 cm, which shows as 4.8 against the feedback's 5.0 cm) — optionally also evaluate y at the peak times τ = (k + 1/4)/f that fall inside the step, or clamp the step smaller for the maximum.
- inquiry.json:450 (simulaatio.model) — the Tension menu also acts on the coil spring, but the sentence speaks only of the rope ("mass per unit length of the rope … depends only on the tension"); optionally add that for the spring the menu stands for a more or less stretched spring. C-level; no experiment varies tension with the spring.
## Checked
- One script recomputed every number from the task text: kertaus 2.0 Hz; quick checks 2.0 Hz, 2.0 m/s; worked example 2.4 m/s → 0.80 m (symbolic λ = s/(ft), real T·v check); misconception and ennuste-2 2.0 → 1.0 m at 2.0 m/s; virhe f = 2.0 Hz; siirto 4.0 s, mistakes 25 and 9; tarkistus-1 1.5 → 0.75 m; tarkistus-2 2.7 m/s, mistakes 1.35, 0.833, 5.4; exit λ/3. All match.
- Sim implements y = A sin(2πf(t − x/v)) behind the front, pulse = half period (crest λ/2); crest marks at x = vt − λ(k+¼), compressions at vt − kλ, compression shading where −ds/dx > 0: all correct. Model, limits (no reflection, no damping, enlarged transverse displacement, model values) stated.
- Experiments: koe-1 locks source/tension/f, varies wave type; switching fires input/change (sim-embed.js fire), so restart zeroes dyMax/dxMax per row: transverse 5.0/0, longitudinal 0/5.0, xFront 6.0 m at 3 s. koe-2 λ = 4.0, 2.0, 1.0 m, fλ = 2.0; the 0.5 Hz remark (two crests only at times in a 4.6 m picture) is right. koe-3 λ 2.0 / 1.0 m. simState holds every measured key.
- Predictions: exactly one correct option each; every distractor's feedback names the right physics and the model values.
- Figures: graphs (λ = 1.0 m, T = 0.50 s, A = 4 cm) agree with their pixel scales; birth figure shows the right rope shape at T/4…T (front at λ/4…λ, source phase right); valokuva crests at 0.5, 2.0, 3.5 m; option arrows at P match their texts.
- Theory: definitions (wave, λ, transverse/longitudinal) match the glossary; speed set by medium (tension and mass per length), frequency by source, dispersion and tsunami caveats, ideal model carries energy not matter with Stokes-drift remark; frequency kept across a boundary. Scope: mechanical waves only, no light, no ω.
- Conclusion model answer, criteria, tarkistus-3 and exit ticket say the same as the theory.
