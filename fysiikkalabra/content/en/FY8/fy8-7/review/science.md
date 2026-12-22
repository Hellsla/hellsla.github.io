VERDICT: PASS
CONTENT-HASH: 35f7d503fd329a96

## Blocking

## Polish
- lesson.md:361 — "the Nobel Prize in Physics 2025 was awarded for the discovery of quantum tunnelling and the quantisation of energy in such circuits" can be read as saying tunnelling itself was discovered in 2025 — write "for the discovery of macroscopic quantum tunnelling and energy quantisation in an electric circuit".
- lesson.md:135 — "even in warm matter the lower level always has more atoms than the upper one" holds in thermal equilibrium (C at this level) — "in thermal equilibrium" would make the reason explicit.
- inquiry.json johtopaatos criteria[1] — "connected the appearance of the beam to the population inversion" — the model (and the model answer) has inversion without a beam between 1.0 and 1.22 W; the criterion could add "and enough amplification to exceed the losses".

## Checked
- Recomputed every lesson and inquiry number in one script with my own formulas (photon rates 2.04/2.68/3.27·10^15 1/s, worked example 3.18·10^15 1/s and 633 nm, CdSe 713 nm, QD energies 2.58–2.00 eV, pysahdy 1.9 keV and 2.76 eV/1.0 eV, virhe 1.34·10^16 and 5 MW, siirto 96.3 W → 97 W rounded up as an at-least value, mistakes 87.9 and 1096 W, tarkistus-2 532/397/228 nm); all agree with lesson-answers.py and the text.
- Sim model (sim.js `model`) against my own steady-state rate equations: three levels n2 = Wτ/(1+Wτ), clamped at 55 % above the threshold 0.55/0.45 = 1.22 W, P_out 12.5/35/80/125/170 mW; two levels Wτ/(1+2Wτ) = 33.3/40.0/45.5 %; no mirrors 66.7/83.3 %, no beam. Identical to lesson-answers.py.
- Experiments: initial values, locked levels/mirrors, varied P on the 0.1 W slider; simState gives n2, inv, Pout; inversion is 0 at exactly 50 % (1.0 W), consistent with the model answer.
- Predictions 1–2: exactly one correct option each, every distractor's feedback quotes the right model values and the right mechanism (two-level pump stimulates as often as it excites).
- kertaus, kvanttipisteet, virhe, tarkistus-1: one correct option each, distractors really wrong (E·d not constant, so not inversely proportional).
- Rate graph to scale: points and line end recomputed to the pixel; QD radii 5.5 px/nm to scale.
- Theory: stimulated emission (same energy, direction, phase), inversion, pumping, three-level ruby (694 nm, ms lifetime vs 10^-8 s), cavity and threshold, laser diode bands, quantum confinement as qualitative (scope note), tunnelling optional; no later-course physics.
- Sim boxes (howto, model, calc) state the model's limits (steady state, τ = 1.0 ms, 10 % loss threshold, heating ignored, model values); English sim strings use P_out consistently.
- Worked example symbolic first, conversions, two significant figures from 1.0 mW, real reasonableness check.
- Summary, exit ticket and tarkistus-3 model answer agree with the theory.
