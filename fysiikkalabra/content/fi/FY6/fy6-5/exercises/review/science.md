VERDICT: PASS
CONTENT-HASH: 31c8c6413ad8650c

## Blocking

## Polish

## Checked
- Judged: only the wrong-answer hints (`mistakes`) of commit 91f30cc2. The diff's other changes come from the base pull request, are reviewed there and were not judged here.
- One script recomputed each answer and each hint value from the task data and figure points; all agree with the error the feedback describes.
- L1-08: 6,6 V after R₁, 15 V with the wrong sign, change 6 V. L2-01: change 5,5 V, wrong sign 14,5 V.
- L2-02: 4 V over the 200 Ω resistor. L2-04: total 180 Ω.
- L2-07: 6 V is the potential from the minus terminal (answer −3,0 V).
- L3-01: −12 V the whole source, −4 V R₃ alone (answer −9,0 V). L3-03: 7,2 → 9,0 V, change 1,8 V.
- L3-05: parallel resistance 71,43 Ω (answer 250 Ω).
- The page's own check (templates/virhe.js) with each task's real tolerance and step, plus the matching rule copied from inquiry.js: every hint fires on its value, and none fires on the answer or on the edges of its accepted range.
- Hash the same at the start and at the end.
