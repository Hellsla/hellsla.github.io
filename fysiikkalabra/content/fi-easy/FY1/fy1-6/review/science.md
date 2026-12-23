VERDICT: PASS
CONTENT-HASH: db3c60f275488c07

## Blocking

## Polish
- inquiry.json:403 — "rajanopeutta eli suurinta nopeutta, jota ilmanvastus ei enää salli kasvaa" is garbled as a definition — e.g. "rajanopeutta: sitä suuremmaksi levosta pudotetun pallon nopeus ei ilmassa kasva".
- assets/pics/fy1/fy1-6-same-fall.webp — the 1 kg arrow tips lie on the dashed line, the 5 kg tips end 2–5 px (of 1456) above it, so at t = 1 s the "equal" arrows measure about 45 and 39–42 px; the dashed line still carries the right message — extend the 5 kg arrows to the line at the next redraw.

## Checked
- Recomputed in one script: example 14,715 m/s and 52,97 km/h; Pysähdy 39,2 and 24,6 → 25 m/s; exp-1 9,81; siirto 11,1 (mistakes 29,4/22,2/3,7); check-2 3,058 s (11,0/30/0,327); exit 4,86, 29,4, ratio 6,06; retrieval 1,08 (1,82/2,7/0,93). lesson-answers.py agrees.
- Retrieval data are physical: 1,4 m on the Moon from rest takes 1,31 s.
- Example data: least-squares slope through the origin 9,78, drawn line 9,81; largest deviation 0,044 m/s ("noin 0,04"); labelled simulated.
- free-fall picture measured: 4,9/19,6/44,2 m on its ruler, arrow lengths about 1 : 2 : 3. (t,v) graph points and slope triangle within 0,5 px.
- same-fall picture (changed): both balls level at each time, fall distances 1 : 4, arrows about 1 : 2.
- Simulation run in the preview: vacuum 9,81/19,62/29,43 m/s for m_B 0,5, 3 and 8 kg; air at 4 s: 10,51 (0,1 kg), 27,53 (1 kg), 37,52 m/s (10 kg), equal to my own RK4 integration and the model answer.
- Experiments lock everything but the varied parameter; suggested values are reachable; simState gives vA and vB.
- Every choice task has exactly one correct option; distractor feedback is right.
- Conditions stated: no air resistance, start from rest for v = gt, same size and speed when masses are compared in air; model values separated from evidence.
- Scope: linear v = gt only; no forces or s = ½gt².
