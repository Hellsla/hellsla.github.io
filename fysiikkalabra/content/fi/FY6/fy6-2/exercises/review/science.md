VERDICT: PASS
CONTENT-HASH: 3c2daf9527e61322

## Blocking

## Polish

## Checked
- Judged: only the wrong-answer hints (`mistakes`) of commit 91f30cc2. The diff's other changes come from the base pull request, are reviewed there and were not judged here.
- One script recomputed each answer and each hint value from the task data and figure points; all agree with the error the feedback describes.
- L1-01, L1-02, L1-05, L1-08, L2-02: the percentage part alone gives 0,0623 V; 1,463 mA; 0,007935 V; 0,0299 V; 0,000875 A.
- L2-01: the percentage part alone is 2 % (answer 10,57 %).
- L2-04: 0 V. The hint's reason is right: the current is very small and nearly all of the 9,0 V is over the meter.
- The page's own check (templates/virhe.js) with each task's real tolerance and step, plus the matching rule copied from inquiry.js: every hint fires on its value, and none fires on the answer or on the edges of its accepted range.
- Hash the same at the start and at the end.
