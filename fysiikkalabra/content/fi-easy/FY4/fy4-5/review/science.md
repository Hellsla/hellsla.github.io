VERDICT: PASS
CONTENT-HASH: 85c62f667652642e

## Blocking

## Polish
- assets/sims/fy4/fy4-5/sim.js:59 — the run now stops at 12 m/s, but no text says so — add one sentence to the sim activity's `howto`, for example "Ajo päättyy, kun nopeus on 12 m/s."

## Checked
- Sim change: the run halts at 12 m/s. Before, v stayed at 12 m/s while a > 0 was shown. Run in the browser: it stops at v = 12,0, and Käynnistä then starts again from rest; a = 4,33 m/s², G = 196, N = 146 N.
- Recomputed: worked example 2,96 m/s², 71,8 N, T_y 45,9 N, 5,5 m/s² without friction; exp-1 at 0/30/60° N 196/146/110 N, a 5,0/4,33/2,5 m/s²; exp-2 N 246 N at 30°.
- Recomputed: interpret 4,886 N, siirto 22,62 N, check-2 51,22 N, check-3 52 N and 148 N, and every listed mistake value.
- Lift-off: 150 N · sin 80° = 148 N < 196 N, so N > 0 at every setting.
- Force diagrams (theory, options, lift, find-the-error, worked example, model of check-3) seen: forces, directions, lengths and points of application right; each wrong one shows the error its feedback names.
- One correct option per choice; feedback, exit ticket and summary agree with the theory.
