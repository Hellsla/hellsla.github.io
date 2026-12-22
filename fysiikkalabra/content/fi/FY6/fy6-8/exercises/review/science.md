VERDICT: PASS
CONTENT-HASH: 7061f581c7ba65d3

## Blocking

## Polish

## Checked
- Judged: only the wrong-answer hints (`mistakes`) of commit 91f30cc2. The diff's other changes come from the base pull request, are reviewed there and were not judged here.
- One script recomputed each answer and each hint value from the task data and figure points; all agree with the error the feedback describes.
- L1-01: 0,2 V and 1,78 V. L1-04: series sum 1,35 Ω. L1-08: 1,31 : 0,50 = 2,62 and 1,50 : 0,50 = 3 (load and whole circuit).
- L2-01: 21,5 and 4,625 Ω are the two loads. L2-03: 4,5² : 3,0 = 6,75 W without the internal resistance; EI = 4,5 W is the battery's power.
- L2-04: 1,25 A without internal resistance, 1,111 A with only one. L2-09 (graph): 11 : 50 = 0,22 and 7 : 250 = 0,028.
- L3-01: lamp current 1,5 A. L3-02: all cells the same way 0,9474 A, no internal resistance 0,375 A.
- The page's own check (templates/virhe.js) with each task's real tolerance and step, plus the matching rule copied from inquiry.js: every hint fires on its value, and none fires on the answer or on the edges of its accepted range.
- Hash the same at the start and at the end.
