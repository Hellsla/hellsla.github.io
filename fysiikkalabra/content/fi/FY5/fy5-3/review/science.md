VERDICT: PASS
CONTENT-HASH: eb9ef072c678baf2

## Blocking

## Polish
- assets/sims/fy5/fy5-3/sim.js:836 — `before` is clamped to `rel.t` after the release, so in the first T/12 after the cut the panel shows Δv̄ = 0. The real velocity T/12 earlier was still on the circle, so this contradicts the howto ("nopeuden v̄₁ kahdestoistaosakierroksen takaa"). The end state (Δv̄ = 0 on the straight line) is right. Fix: say in `calc` that after the release v̄₁ is taken no earlier than the release, or keep the label as it is.
- assets/sims/fy5/fy5-3/sim.js:836 — before Käynnistä (t = 0, puck still) the readout already shows |Δv̄| = 1,63 m/s, taken from the circle extrapolated to t < 0. This is harmless because the model is the circling state, but a student may wonder. Fix: show the panel only once t ≥ T/12, or accept as is.
- lesson.md:152 — "kokonaisvoima osoittaa ympyrän keskipisteen puolelle eli radan sisäpuolelle" is right. For uniform motion, "kohti keskipistettä" would be exact and would match the next chapter.
- lesson.md:187 aria-label — "A ja B ovat samalla säteellä" reads as "at the same radius". The meaning is "on the same radial line" ("samalla säteen suuntaisella viivalla").

## Checked
- I recomputed every number in one script with my own formulas (example 28,9 → 29 m/s, T = 0,050 s, 104 km/h; ennuste-2 1,57/3,14 m/s; siirto 29,9 km/s and the mistakes 4,76, 107 589 and 29 886; tarkistus-2 72,0 m/s and the mistakes 144 and 4320; virhe 13 → 6,6 m/s; exit 0,25 1/s, 4,0 s, ratio 3; kertaus 9,4 m). All agree with lesson-answers.py and the text.
- Definitions (ympyräliike, ratanopeus, kierrosaika, pyörimistaajuus) match the glossary. There are no angular quantities and no a_n, which is inside the FY5 scope.
- Causality: after the release no horizontal force acts, so the puck keeps the release velocity (N1). Nothing pushes outward. The friction and weight/normal-force conditions are stated.
- Sim: the position is exact on the circle and the line after the release is tangent. α (90°) and v_irti (= v) are measured from the actual displacement, not set. The boards time is correct (P_r ⟂ v̄). Model limits are stated in `model`.
- Experiments: koe-1 locks T and varies r, and simState has alpha, v and vIrti. koe-2 locks T and varies r (v, s, t). koe-3 locks r and varies T (f, v). Each setup isolates its varied parameter.
- Predictions: one correct option in each. The tangent option figure is truly tangent at the circled point, and the "vinosti" figure lies between the tangent and the radial direction. The feedback is correct.
- Figures: the tangent, release (equal spacing, release at the bottom going right for counterclockwise motion), Δv̄ (head-to-tail, v̄₂ = v̄₁ + Δv̄) and two-radii (s_B = 2s_A, v_B = 2v_A) figures are consistent.
- Worked example: solved symbolically (v = πdf) before substitution. The conversions are right, the 2 significant figures follow from d, and the reasonableness check is independent.
- Check items, the Etsi virhe distractors and the moukari model answer are consistent with the theory.
- Summary, goals and contribution agree with the theory.
