VERDICT: PASS
CONTENT-HASH: 23d1296357805336

## Blocking

## Polish
- exit-ticket.json:2 — The question says "voimien summa on nolla, mutta momenttien summa ei ole" but does not say the body starts at rest. The answer "alkaa kiertyä, vaikka sen painopiste ei lähde liikkeelle" holds only for a body that starts at rest (a moving body keeps its centre-of-mass velocity). This is C-level, but a fix is cheap — add "Levossa olevaan kappaleeseen" to the question.
- lesson.md:173 — "Levossa oleva kappale ei kierry minkään pisteen ympäri, joten momenttiehto pätee jokaisen pisteen suhteen" is fair at this level (C). If you want the real reason, a half-sentence would give it: when ΣF = 0, the moment sum is the same about every point.
- inquiry.json `piirra` model — "$\overline{N}$ on kuvan pisin nuoli" is correct (1962 N against 1079 N, 589 N and 294 N). Giving these numbers in the model answer would let the student check the magnitudes the criterion asks for.

## Checked
- I recomputed all 41 numbers of lesson-answers.py in one script, with my own formulas (tipping plank: moments about support 2 instead of support 1; diving board: moments about the support first). Every one agrees: the worked example (588,6 / 392,4 / 196,2 N), koe-1 (98,1/98,1, 78,48/117,72, 49,05/147,15 N), koe-2 (N1 47,1 N at 3,2 m, N1 = 0 and x_pp = 3,0 m at 3,5 m, tipped at 3,6 m), the siirto answer 1079 N and its mistakes 1962, 981 and 883, check 2 (294; mistakes 188 and 235), the error task (78,5 / 117,7 N) and the review question (40 Nm, 62,5 Nm).
- Signs: anticlockwise is positive throughout. N1 turns the plank clockwise and N2 anticlockwise about the centre of mass, the worked example takes A as the moment point, and the diving board is solved about its support. The bolt pulls down, which is correct.
- Every prediction, the error task and check 1 has exactly one correct option. Each distractor's feedback gives the right reason and the right model value.
- Experiments: koe-1 locks x1, xk and mk (with no box) and varies x2; koe-2 locks x1, x2 and mk = 40 and varies xk. simState carries N1, N2, xpp and kaatuu. A negative N in the table is explained in the `model` box.
- sim.js: the moment and force-sum model matches the lesson. The tip rule (N1 < 0 means it tips over support 2) is correct. The force scale G + F_k bounds every support force. The readout values at the defaults (261,6 / 130,8 N; moments +392, −294, −98 Nm) are correct, and the model's limits (rigid plank, point supports that can only push) are stated.
- Tipping figure: on a 30° slope, b/h = 1,0 > tan 30° means the low box stays and b/h = 0,375 means the tall box tips. The plumb lines and the tipping direction are drawn correctly.
- Force diagrams "lankku", "hirsi" and "virhe": arrow lengths are roughly to scale (N1·r1 ≈ N2·r2, and the upward arrows add up to G). In the error figure the only error is the equal arrows, which is the error the task means.
- The components figure: F cos α passes through the hinge and F sin α·r gives the moment, which is correct.
- Scope: equilibrium against rotation in simple cases, with components only in the hinged-rod figure. There is no rotational dynamics or angular quantities.
- Definitions (tasapaino, momenttiehto, painopiste, tukipinta, tipping against sliding) agree with the glossary and fy5-1.
- Hash taken at the start and at the end: both 23d1296357805336.
