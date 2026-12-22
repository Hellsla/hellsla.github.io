VERDICT: PASS
CONTENT-HASH: 03c4a69146d2df7f

## Blocking

## Polish
- inquiry.json johtopaatos model — "The field lines began at the positive charge … and ended at the negative charge" holds only for opposite signs; with like signs the lines run outward (or inward) away from both — add "when the charges had opposite signs".
- lesson-answers.py:808 — comment says 3,996 mN for r = 3 cm; the model gives 3.9947 mN — correct the comment.
- assets/sims/fy6/fy6-10/sim.js:862 — the header points to lessons/FY6/fy6-10/lesson-answers.py; the file lives under content/ — update the path.

## Checked
- One script recomputed every number from the task data: Q = ne (3.1·10^11 electrons, 6.24·10^18), the graph F(r) 4.0/1.0/0.44/0.25 mN, the 0.10 N self-check, the worked example 2.397·10^-4 N (24 mg, 0.96 mN at half the distance), Find the error (5.6·10^-8 vs 5.6·10^-4 N, 1.1·10^-7 N without the square), transfer 0.923 mN with mistakes 0.0461 and 9.23·10^-5 mN, the check graph q = 30.0 nC (900, 3000), koe-1 ratio 16 (0.0625), koe-2 0.499/0.999/1.998 mN, exit ticket n = 2 and ratio 1. All agree.
- Sim force formula, units (nC, cm, mN) and signs (Fx1 = −kind·F, repulsion pushes sphere 1 left); the readout rounding gives exactly the 3.99/0.999/0.250/2.00 mN quoted in feedback; 40 nC at 3 cm (16.0 mN) fits the 20 mN axis; the 1/r² axis holds 1/9 cm^-2.
- Field-line tracing: E ∝ q·d/r³, forward from positive and backward from negative, the heads point along the field, and duplicate lines are skipped.
- koe-1 and koe-2: initial values, locks and slider steps reach every distance and charge asked for; simState has F, F12 and F21.
- The model box states point charges, no induction, no force when q = 0, charge redistribution at short range, and model values.
- Predictions: exactly one correct option each; every distractor's feedback names the real error; ennuste-3 mechanism (polarisation, nearer + ends) is correct.
- Figures: hankaus (3e moved, sums zero), influenssi (+ ends toward balloon, forces toward the charged body), kentta (test-charge force along the field line), coulomb (equal third-law pairs) and check-graph points (8.99, 5.06, 3.24, 2.25, 1.0 mN) are all right.
- Conditions are stated: point charges or spherically symmetric bodies, the vacuum value of k, and near conducting spheres the model fails.
- Triboelectric directions (balloon/wool, balloon/hair, comb/hair) and contact/induction charging are correct.
