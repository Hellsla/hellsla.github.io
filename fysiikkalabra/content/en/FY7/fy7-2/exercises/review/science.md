VERDICT: PASS
CONTENT-HASH: 4b637af1a0d56663

## Blocking

## Polish

## Checked
- Delta round 2: the hash is identical at the start and the end. The diff adds exercise fy7-2-L2-11 (exercises.json:344, solutions.md:336, answers.py) and changes the pictures of fy7-2/pick-ulos, pick-oikea, pick-vasen and pick-ylos.
- I recomputed L2-11 with my own formulas: v = √(2eU/m) = 1.027·10⁷ m/s (3.4 % of c), mv = 9.357·10⁻²⁴ kg·m/s, eB = 1.602·10⁻²² C·T, r = 5.84·10⁻² m. The mantissa 5.8 > √10, so the order of magnitude is 10⁻¹ m. That is the only option marked correct.
- The distractors are each really wrong, and their numbers are right: B taken as 1.0 T gives 5.84·10⁻⁵ m → 10⁻⁴; the proton mass gives 2.50 m → 10⁰; rounding 5.8·10⁻² down gives 10⁻². The wrong reason v = eU/m gives 5.28·10¹³ m/s (> c) and r = U/B = 3.0·10⁵ m, as the feedback says. The correct reason is the energy–centripetal-force chain.
- The task states its model: from rest, a uniform field perpendicular to the velocity, m and e given. The solution adds only the neglect of gravity and relativity, with the reason (3.4 % of c; the correction is about 0.06 %). The physics is inside the lesson (eU = ½mv², r = mv/(eB)) and in the lesson's notation.
- The solution is complete. The symbols come first (r = (1/B)√(2mU/e)), then the mT → T conversion, a head estimate (2eU ≈ 10⁻¹⁶ J, v ≈ 10⁷ m/s, r ≈ 0.06 m), the closer calculation, and a real robustness check: B = 0.95…1.05 mT gives 5.6…6.1·10⁻² m, so the decade does not change.
- answers.py runs and its asserts pass (python3 -I). It uses the MAFY m_e = 9.1093837·10⁻³¹ kg against the task's 9.109·10⁻³¹ kg, a negligible difference.
- L2-11 sits at the same position in fi, en and fi-easy.
- The pick figures (L2-08, an electron moving up in a field out of the page): F = −e v×B points left, so pick-vasen is the correct option. Each wrong figure carries exactly the one error its `wrong=` names: oikea uses the rule for a positive charge, ylos draws the force along v, ulos draws it along B. The velocity is drawn beside the body, not as a force. I opened the pictures of pick-vasen and pick-ulos, and they match their descriptions.
