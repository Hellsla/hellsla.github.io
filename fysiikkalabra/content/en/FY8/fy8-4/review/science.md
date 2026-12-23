VERDICT: PASS
CONTENT-HASH: 67e8481bf730c380

## Blocking

## Polish
- lesson.md:40 — $\sqrt{2000} = 44.7$, which rounds to $45$, not $44$ (the 2 % is unaffected) — write $\approx 45$.
- inquiry.json:125 (koe-1 intro) — photons followed first with *Start* stay on the screen and use up random numbers, so the recorded row is about 1003 hits, not exactly "43 of 1000" as quoted in the feedback and the model answer (the both-slits row is exact: changing the slits resets the screen) — add *Clear* before *+1000 hits*, or say "about 43".
- lesson.md (Common misconception) — "the share would stay the same as with one slit" holds because in the far field both one-slit patterns coincide (in the sim they are identical); a fair simplification (C), and "practically the same" would make it exact.

## Checked
- Recomputed in one script with my own formulas, all agree: worked example (3.138e-19 J, 3.19e5 1/s, 941 m, 0.0013 photons in the apparatus, factor 1e10); the formula section's momenta (1.33e-27 and 9.32e-24 kg·m/s, ratio 7032); the Compton table from $\tfrac{h}{m_e c}(1-\cos\theta)$; tarkistus-2 (794.9 eV; Δλ = 2.4 pm means θ ≈ 89°, physical) and its mistakes; the solar sail (290.5, 145.3, 9.08 µN, 30 mg); virhe; exit ticket (1.56).
- sim.js implements cos²·sinc² for both slits and sinc² for one slit or a measured path. My own replay of its Park–Miller draw gives 43 / 3 / 43 hits at x0 = 1.0 mm, and integration gives 4.27 % and 0.275 % expected.
- The adapter params and the simState keys N, n, osuus match both experiments. Each experiment varies one parameter and locks the rest.
- Exactly one correct option in every choice item; every distractor's feedback is correct.
- Patterns figure: the two-slit curve is ×2, so the areas are equal, and x0 is on a dark fringe. Compton figure: p = p′ + pₑ, with directions that match the motion.
- Definitions (duality, the four photon models, p = E/c = h/λ, no rest mass) and the Compton energy balance are correct and within FY8 scope; no de Broglie wavelength.
- The model box states the sim's limits (same scale for photons and electrons, ideal detector, model values).
