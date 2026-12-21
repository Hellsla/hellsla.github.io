VERDICT: PASS
CONTENT-HASH: f2aacf5cf388e89c

## Blocking

## Polish
- lesson.md:161 — the `kaavat` fence names $f = 1/T$ "kierrostaajuus", but the text, the glossary and the summary call it pyörimistaajuus. If the MAFY name has to stay, one clause would join the two names ("pyörimistaajuus eli kierrostaajuus").
- lesson.md:175 (aria-label of two-radii) — "kaksi kohtaa A ja B ovat samalla säteellä" can be read as "same radius", which clashes with "r ja 2r" in the same label. "samalla keskipisteestä lähtevällä säteellä" would remove the doubt.
- sim.js draw — before Käynnistä (t = 0) the readout already shows $|\Delta\overline{v}| = 1{,}63\,\text{m/s}$ because v̄₁ is taken at t = −T/12. This is consistent with uniform motion, so it is not wrong, but the value could show only after the run starts.

## Checked
- Recomputed every number in one script and compared it with lesson-answers.py: example 28,90 → 29 m/s (π·0,46 m·20 1/s), T 0,050 s, 104 km/h; Earth 29,886 → 29,9 km/s, plus its mistake values 4,76, 107 589 and 29 886; grinder 71,99 → 72,0 m/s, plus 144 and 4320; bicycle 13,2 and 6,6 m/s; circumference 9,4 m; exit ticket 0,25 1/s, 4,0 s and 3,0; sim values at T = 4 s: 1,57 and 3,14 m/s. All match.
- Definitions (ympyräliike, ratanopeus, kierrosaika, pyörimistaajuus, velocity as a vector) match the glossary. There are no angular quantities and no a_n, so the lesson stays within the FY5 scope note.
- Causality: after the release no horizontal force acts, so by Newton I the puck goes on along the tangent. The text says no force pushes outward. The lesson states the needed conditions (low friction, weight cancelled by the support force).
- Δv̄ argument: Δv̄ ≠ 0 for 0 < Δt < T, so the body accelerates and the net force points to the inside of the path. Correct. The magnitude is deferred to the next chapter.
- Example and numeric solutions: symbolic first (v = πdf), conversions right, significant figures justified by d (46 cm, 125 mm, 1,50·10¹¹ m), and the reasonableness checks are real.
- Prediction 1: only the tangent option is right. Option figures checked: at the −45° release point the tangent is up-right, "between" is horizontal, radial is down-right. Prediction 2: only the ratio 2 is right, and the feedback for ratio 4 correctly names area against circumference.
- sim.js: position from exact time on the circle, v = 2πr/T. After the release the puck moves on a straight line with v̄_rel until it reaches the boards (τ = √(R²−r²)/v is right for a start point with r ⟂ v̄). α and v_irti are measured from the actual displacement (90,0° and v). Δv̄ = 0 after the release. The speed control changes only the pace.
- Experiments: koe-1 locks T and varies r (the measured α, v and vIrti are in simState once released). Koe-2 locks T and varies r (v, s, t). Koe-3 locks r and varies T (f, v). Each setup isolates its parameter, and every measured key exists.
- Etsi virhe: exactly one right option, and each distractor's feedback is correct. Tarkistus-1: exactly one right option. The moukari model answer and its criteria match the theory.
- Figures tangent, release, dv and two-radii: directions are tangent and counterclockwise, v_B = 2v_A at 2r is to scale, and the Δv̄ triangle is right.
