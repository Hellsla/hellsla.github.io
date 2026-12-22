VERDICT: PASS
CONTENT-HASH: af26a451bcee56c7

## Blocking

## Polish
- lesson.md:43 — the text never says that the Moon has no atmosphere, the link that answers the Miksi question. — Add "Kuussa ei ole ilmakehää, joten ilmanvastusta ei ole".
- assets/sims/fy1/fy1-6/sim.js:127 — in vacuum at 4 s the velocity arrow (55 px) starts at the ball (y = 340) and ends about 35 px below the ground line (y = 360). — Shorten the arrow scale.
- inquiry.json:357 — "en mittauksia" should be "eivät mittauksia".

## Checked
- Round 1 blocker (same-fall) is fixed: measured tips are 199,0 and 198,6 units at 1 s, 382,8 and 382,4 at 2 s, all on the dashed line; arrows equally long, 1 : 2 between the moments. The aria-label is now true.
- Every number recomputed with my own formulas: exp-1 9,81; siirto 11,1; check-2 3,058 s; example 14,715 m/s = 52,97 km/h; exit ticket 4,86, 29,4 and 6,06; retrieval 1,08 m/s; listed mistake values. All agree with the texts.
- Example data: least squares through the origin 9,78 m/s², drawn line 9,81, largest deviation 0,044 m/s.
- Air model: own numerical integration gives 10,5, 27,5 and 37,5 m/s (0,1, 1 and 10 kg, 4 s), as in the sim and the model answer.
- Simulation run in the browser at the values of experiments 1–3: simState gives vA and vB as the texts say; each setup isolates its varied parameter.
- Choices: exactly one correct option each; distractors and feedback are right.
- free-fall and vt-graph: positions, gaps, arrows, points and slope triangle to scale.
- Hero, strobe photo and check-1 option graphs agree with their captions and texts.
- Conditions of v = gt (no air, from rest) and Δv = gΔt are stated where used; the drag claim has its size and speed condition; scope stays in FY1.
