VERDICT: PASS
CONTENT-HASH: 755ee7fbf6e87d9d
## Blocking
- none
## Polish
- assets/sims/fy5/fy5-13/sim.js:995 — between peaks the largest |U| is at the driven end, so the sim labels the vibrator end K (f = 50 Hz, L = 0,60 m). The lesson says both string ends are nodes. That is true at the eigenfrequencies, where the sim correctly shows S. Fix: show the letters only when A > 3a, or say in the model box that the letters mark the extremes of the envelope.
- inquiry.json simulaatio.model — in the pipes the drive acts like a pressure (U(0) ≠ a), so the pipe's A in mm has no link to a 1,0 mm speaker motion. The box limits the 1,0 mm to the string (C). One clause such as "putkessa mittakaava on mallin oma" would make this clear.
## Checked
- My own script reproduces the sim model. String: peaks at 100, 200 and 300 Hz with A = 16,7 mm and 2/3/4 nodes; 50 and 150 Hz give 1,0 mm. Closed pipe: peaks at 100, 300 and 500 Hz; 200 and 400 Hz give 1,0 mm; 150 Hz gives 1,41 mm. Open pipe: peaks at 200, 400 and 600 Hz. Every number in the feedback and in the model answer matches.
- sim.js: the boundary conditions are right and no eigenfrequency is fed in. simState has A, solmut, kuvut and lambda. The experiments lock tila, L and v and vary only f. The 5 Hz step reaches every peak.
- Worked example: solved symbolically first; 143 m/s and 0,433 m; 3 significant figures; both checks are real.
- Transfer: 170 Hz (mistakes 56,7, 113 and 227). Check 2: 0,80 m (mistakes 0,40 and 2,4). Error spotting: 100 Hz. Every distractor and its feedback are right.
- Theory: nodes λ/2 apart, node to antinode λ/4, antinode amplitude 2A, no net energy flow, nv/(2L) and nv/(4L) with n odd, displacement nodes in pipes, end correction stated, octave claim.
- Superposition animation: the sum is 1, 0,707 and 0 at t = 0, T/8 and T/4; nodes are λ/2 apart with one at the wall; the waves travel in opposite directions.
- Figures solmut, kieli, putket and the option figures: right.
- Retrieval and predictions 1–2: exactly one correct option each.
- The exit ticket and check 3's model answer agree with the theory. Hash unchanged start to end.
