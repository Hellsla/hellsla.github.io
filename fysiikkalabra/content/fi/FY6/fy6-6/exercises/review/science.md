VERDICT: PASS
CONTENT-HASH: 311e0d68821ded32

## Blocking

## Polish
- content/fi/FY6/fy6-6/exercises/exercises.json:31 — L1-03: 8.679 is U : R without the change to kilowatts. A student who forgets the square but does divide by 1000 gets 0.008679 and sees no hint. — Fix, if wanted: add the same feedback with the value 0.008679.

## Checked
- Judged: only the wrong-answer hints (`mistakes`) of commit 91f30cc2. The diff's other changes come from the base pull request, are reviewed there and were not judged here.
- One script recomputed each answer and each hint value from the task data and figure points; all agree with the error the feedback describes.
- L1-02: 47·0,20 = 9,4. L1-03: 230 : 26,5 = 8,679. L1-05: 20 : 2,0 = 10. L1-08: 3·0,80 = 2,4.
- L2-02: 7,2, 1,6 and 4,8 W. L2-03: U² = 250. L2-04: minutes give 0,2983.
- L2-09 (graph): 13 kW·min; tick readings as durations give 1200 kJ (answer 780 kJ).
- L3-01: 40, 8,163 and 28,57 W. L3-02: the whole string 5750 Ω. L3-03: the whole connection 4 Ω.
- The page's own check (templates/virhe.js) with each task's real tolerance and step, plus the matching rule copied from inquiry.js: every hint fires on its value, and none fires on the answer or on the edges of its accepted range.
- Hash the same at the start and at the end.
