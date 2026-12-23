VERDICT: PASS
CONTENT-HASH: e2a89e3d7bac1044

## Blocking

## Polish
- solutions.md:177 (L2-05 c) — the round-1 item still applies: the solution says "elektronisieppaus", but the lesson says "elektroninsieppaus". Use one form.
- lessons/FY8/fy8-8/answers.py:24-25 — the comments still say "2,2546 eV", but the value is 2,25454 eV. Correct the comments.

## Checked
- The delta is in L1-02. I recomputed it: Rn-222 (Z = 86) decays by α to A' = 222 − 4 = 218 and Z' = 84 (Po-218). The answer 218 and answers.py line 14 agree.
- The only mistake value left is 222, which means A unchanged. The new hint asks how many nucleons leave with the alpha particle. That points to the right physics (the α takes 4 nucleons) and gives no wrong claim.
- With 220 removed, that answer now gets the generic wrong-answer response. This is a loss of feedback, not a physics error.
- 222 is 1,8 % from 218, which is inside 2 %. The task is `exact: true`, so the tolerance does not accept it. The answers.py comment "each outside the 2 % tolerance" is loose for this item only, and it affects no student.
- answers.py: only the comment changed, and it matches the remaining mistake value.
- Nothing else changed since my round-1 PASS.
- The hash was e2a89e3d7bac1044 at the start and at the end.
