VERDICT: PASS
CONTENT-HASH: 07c5617143a306aa

## Blocking

## Polish
- s3 b tick 4 (tasks.json, detail): the detail describes only the fitted line, while the tick also accepts the ratio of two distant points. Add that route to the detail.
- s4 c, Hyväksytään myös: accepting $135$–$140\,\text{s}$ and about $2\,\text{min}$ names only the calculation tick; the unit and rounding tick fits too.
- The earlier s2 c remark on "hundreds of millions of kilograms" is withdrawn: with the smaller decay energy of uranium-238 (about 4.27 MeV) the mass is about 2.4e8 kg, so the wording is right.

## Checked
- Delta review: judged the change from criteria to ticks, the tick sentences in Hyväksytään myös and the reworded s5 a answer (since commit 25292cc648). answers.py and the figures are unchanged; the unchanged solution text was not reviewed again in full.
- Every tick was read against its task text and old criterion: none asks for more than the task does, and the physics is right (s1 c collisions, s2 c rejected fuels, s3 b $1/\sqrt{R}$ and net count rates, s4 a quarks and masses, s5 b moderator cycle).
- One script compared the ticks with the Finnish set: numbers, points, tags and keys are identical; each part's ticks sum to its points, 84 in all. Every quoted tick exists in the part it is named for.
- Recomputed from the task data with my own formulas:
  - s1: 559, 629 and 296 nm; 2.22 and 1.97 eV; 1193; 1107 nm; 0.83 eV.
  - s2: 5.594 MeV, 2.23e15 Bq, 3.52 kg, 83.3 %, 1791 W, 98.5 W, 5.1e7, 0.160, 2.83e-4 J, 0.566 mSv.
  - s3: d = 1.31 cm from the fit and 1.27 cm from two points, r = 36.3 cm, 0.23 and 0.275 µSv/h.
  - s4: 0.782 MeV, 7.16, 0.8575, 135 s; with 1 : 5, 271 s.
  - s5: 3.67 %, 1 : 26, 4.73e17 J, 3.49 a, 83 000 half-lives.
- practice.py check: OK.
