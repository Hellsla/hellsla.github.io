VERDICT: PASS
CONTENT-HASH: 36f984784ed31ab1

## Blocking

## Polish
- content/fi/FY6/fy6-7/exercises/exercises.json:443 — L3-02: 484.7 comes from adding the fees (64,20 + 8,50), but its hint is the one for ignoring them (428). It is true and leads the right way, only less exact. — Fix, if wanted: "Lisäsit perusmaksut laskun summaan. Ne sisältyvät siihen jo."

## Checked
- Judged: only the wrong-answer hints (`mistakes`) of commit 91f30cc2. The diff's other changes come from the base pull request, are reviewed there and were not judged here.
- One script recomputed each answer and each hint value from the task data and figure points; all agree with the error the feedback describes.
- L1-08: 1,0·40 = 40; the unit hint is right (energy times power is not a time).
- L2-01 (graph): tick readings as durations give 1,35 kWh (answer 0,80). L2-08: energy 2,5 kWh; tick readings give 0,612 € (answer 0,45 €).
- L2-04: 60 W lamp alone 87,6 kWh. L3-02: 64,20 : 0,15 = 428 and 72,70 : 0,15 = 484,7.
- L3-03: power 1,996 kW (answer 4,99 kWh).
- The page's own check (templates/virhe.js) with each task's real tolerance and step, plus the matching rule copied from inquiry.js: every hint fires on its value, and none fires on the answer or on the edges of its accepted range.
- Hash the same at the start and at the end.
