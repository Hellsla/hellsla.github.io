VERDICT: PASS
CONTENT-HASH: e7a23a0f54113109

## Blocking

## Polish
- exercises.json:386 (L3-04) — the stored key 372.6 with ±2 % accepts 365.1 to 380.1 THz, so a value 4 % above the limit also passes — acceptable, since the key is placed so that 365 THz fails; a one-sided check would be cleaner if the checker ever gets one.

## Checked
- The key of L3-04 changed from 366 to 372.6 during the review (commit 4cde7836f5); this report is for the later version.
- L3-04 recomputed: 13.6 eV/9 gives 365.35 THz, rounded up to 366 THz because the question is a minimum. The check accepts 365.35 and 366 and does not accept 365. Text, solution and answers.py agree; the threshold is 821 nm.
- L3-01: the line 3→1 is 102.57 nm, so the corrected 103 nm is right (102 was wrong); 122 nm and 656 nm agree.
- All new `mistakes` values recomputed from the task texts (L1-02, L1-04, L1-05, L1-07, L2-01, L2-03, L2-04, L3-02, L3-03); each feedback names the error that gives its value.
- L2-10 (new): v = 2.19·10⁶ m/s, 0.73 % of c; the wrong options come from 6.9·10⁴, 4.8·10¹² and 5.5·10¹⁵ m/s as their feedback says; exactly one option and one reason are right.
- L2-02 and L3-01 are whole numbers, so `exact` is right.
