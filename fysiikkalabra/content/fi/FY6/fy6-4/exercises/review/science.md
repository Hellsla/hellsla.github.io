VERDICT: PASS
CONTENT-HASH: 9f3ec8651fee1f25

## Blocking

## Polish
- content/fi/FY6/fy6-4/exercises/exercises.json:121 — L1-08: the value 54 comes from 90 − 36, which is the series rule with the subtraction turned round (a true series connection would give −54 Ω). The hint still points to the right idea (same voltage, so parallel), so it does not mislead. — Fix, if wanted: "Vähensit resistanssit toisistaan. Rinnankytkennässä lasketaan yhteen käänteisluvut 1/R."

## Checked
- Judged: only the wrong-answer hints (`mistakes`) of commit 91f30cc2. The diff's other changes come from the base pull request, are reviewed there and were not judged here.
- One script recomputed each answer and each hint value from the task data and figure points; all agree with the error the feedback describes.
- L1-02, L1-05, L2-04: series sums 100, 990 and 5,5; reciprocals 0,04167, 0,009091 and 0,7576. L1-08: 1/60 = 0,01667.
- L2-01: parallel 20,74 mA, single resistors 7,5 and 13,24 mA. L2-02: 60 Ω and the lamp's 25 Ω. L2-03: the total 12 Ω.
- L2-09 (figure 9,0 V, 30 Ω ∥ 45 Ω): 120, 300 and 200 mA. L3-01 (12 V, 40 Ω, 60 Ω ∥ 120 Ω): total 150 mA, all in series 54,55 mA, which is outside the accepted and the "Lähellä" band of 50 mA.
- L3-02: inverse ratio 0,25. L3-03: smaller root 100 Ω.
- The page's own check (templates/virhe.js) with each task's real tolerance and step, plus the matching rule copied from inquiry.js: every hint fires on its value, and none fires on the answer or on the edges of its accepted range.
- Hash the same at the start and at the end.
