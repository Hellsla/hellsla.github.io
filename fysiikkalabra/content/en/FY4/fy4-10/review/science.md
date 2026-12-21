VERDICT: PASS
CONTENT-HASH: 2275d00242a35d74

## Blocking

## Polish
- lessons/FY4/fy4-10/lesson-answers.py:857 — the script integrates with velocity Verlet, but model.js uses RK4, so the `kimmoton` values differ in the 4th decimal (0.2959 vs 0.2957 m/s; the lesson text uses none of them) — call model.js through node, or use RK4 too, so the cross-check uses the same integrator as the sim.
- lessons/FY4/fy4-10/lesson-answers.py:923 — the comment "the boy's mass added to the boat" is right, but the feedback reads 0.706 as the relative-velocity case — use the same wording in both (the two give the same value).

## Checked
- I recomputed every number with my own formulas in one script (pred-1/2/3, exp-1/2/3 rows, the 0.42 distractor, Kaava example, worked example 1.14 m/s / 38.25 → 32.49 kJ / 15 %, kertaus, virhe 0.025 vs 0.475, siirto 1.0 and its mistakes 2.4/0.706/5.76, check-2 0.15 and its mistakes 0.6/0.2). All match lesson-answers.py and the text.
- I ran model.js in node for all four situations × m2 ∈ {0.2, 0.4, 0.6}. p_tot' = 0.240 (explosion 0), E_k' as the feedback states (0.029–0.048 J tape, 0.072 J elastic, 1.26/0.63 m/s explosion), and E_k + E_p + E_int = E0 to 1e-5 J. Max bumper overlap at the extreme settings is 0.063 m, under 2 × 0.035 m.
- In the sim, conservation of momentum emerges from equal and opposite bumper forces and is not an input. The tape case really sticks, and the bumper energy left in it becomes internal energy, as the model box says.
- exp-1/2/3 lock type, m1, v1 and v2 and vary only m2. simState gives u1, u2, pJ and EkJ. In the explosion the velocity sliders are disabled.
- The condition of the conservation law (negligible impulse of external forces) is stated in the theory, formula, summary, worked example, checks, exit ticket and glossary. Elastic, inelastic, perfectly inelastic and explosion are defined consistently.
- The third-law derivation and the vuorovaikutus figure (forces on the right carts, Δp1 = −Δp2) are correct.
- The figures marked "to scale" are to scale: tarra (½v, equal p) and tyypit (momenta). The four option figures match their option texts.
- The billiard derivation (v1' + v2' = v and v1'^2 + v2'^2 = v^2 give v1' v2' = 0) is correct, and its limits (spin, not perfectly elastic) are stated.
- Every prediction and check has exactly one correct option. Each distractor is really wrong, and its feedback names the right reason.
- The lesson stays within scope: one dimension only, matching FY4's central contents. The formula section's name matches its law.
