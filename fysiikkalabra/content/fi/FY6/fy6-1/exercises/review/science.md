VERDICT: PASS
CONTENT-HASH: e090e884f74da0f7

## Blocking

## Polish

## Checked
- Judged: only the wrong-answer hints (`mistakes`) of commit 91f30cc2. The diff's other changes come from the base pull request, are reviewed there and were not judged here.
- One script recomputed each answer and each hint value from the task data and figure points; all agree with the error the feedback describes.
- L2-01: 0,020·1,5 = 0,03; 20·5400 = 108000; 0,020·90 = 1,8 (answer 108 C).
- L2-04: 0,40·60 = 24 (answer 11 C from 8 + 3).
- L2-08: rectangle to 100 s gives 200 J, the triangle left out gives 80 J, the charge is 35 C (answer 140 J).
- L3-02: 0,50 : 2,5 = 0,2 and 9,0 : 1,5 = 6 (answer 1,2).
- The page's own check (templates/virhe.js) with each task's real tolerance and step, plus the matching rule copied from inquiry.js: every hint fires on its value, and none fires on the answer or on the edges of its accepted range.
- Hash the same at the start and at the end.
