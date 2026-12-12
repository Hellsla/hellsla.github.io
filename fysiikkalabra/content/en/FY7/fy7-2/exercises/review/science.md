VERDICT: PASS
CONTENT-HASH: 3024e90128b6c7a1

## Blocking

## Polish

## Checked
- New fy7-2-L2-11, recomputed with my own formulas: v = sqrt(2eU/m) = 1.027e7 m/s (3.4 % of c, so the non-relativistic model holds), r = sqrt(2mU/e)/B = 5.84e-2 m, mantissa 5.8 > 3 (above sqrt 10 as well), so the order of magnitude is 10^-1 m. Exactly one choice is correct.
- L2-11 distractors recomputed: B taken as 1.0 T gives 5.84e-5 m (10^-4); the proton mass gives 2.50 m (10^0); 10^-2 is 5.8e-2 rounded down. The wrong reason v = eU/m gives 5.28e13 m/s, so r = U/B = 3.0e5 m. Every feedback number agrees with mine, and r ∝ sqrt m is stated correctly.
- L2-11 solution: given data, principle (eU = ½mv², evB = mv²/r), symbols first, conversion mT → T, substitution (mv = 9.357e-24, eB = 1.602e-22), answer with its rounding rule, and a real check (the B range 0.95–1.05 mT keeps the decade; the speed is far below c). Assumptions stated: starting from rest, uniform field, v ⊥ B, gravity and relativity neglected.
- answers.py additions: `r_of`, the decade rule and the asserts implement the same physics; MAFY m_e is used.
- Redrawn pick figures (L2-08): with v up and B out of the page, q v × B for a positive charge points right (ŷ × ẑ = x̂), so on the electron it points left. pick-vasen is the one correct diagram; pick-oikea (positive-charge rule), pick-ylos (force along v) and pick-ulos (force along B) are each wrong in exactly the way their feedback says. Velocity is drawn as a non-force beside the body, and the weight is rightly omitted (8.9e-30 N against |q|vB = 2.4e-16 N, both recomputed).
- Hash the same at start and end.
