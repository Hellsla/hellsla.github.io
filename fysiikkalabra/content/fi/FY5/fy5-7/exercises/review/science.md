VERDICT: PASS
CONTENT-HASH: 8616043862b95f24

## Blocking

(none)

## Polish
- solutions.md L2-06 (Vastaus) — "T ≈ 1,51 s ± 0,03 s" follows a correct "hajonnan arvio", but ± is easily read as the uncertainty of the mean — fix: "yksittäisten mittausten hajonta noin 0,03 s", without ±.
- solutions.md L3-04 (Sijoitus) — the printed rounded frequencies give 79,0 %, the unrounded ones 79,06 % — fix: say "pyöristämättömillä arvoilla", or use p = 4,96/2,77 − 1.
- solutions.md L3-05 (Sijoitus) — the sine's argument is 19,635; the text cuts it to 19,63 — fix: 19,64 (the result 44,24 cm does not change).
- exercises.json L1-09 — the options are shown in the order B, D, C, A in the preview. Each letter stays with its own graph, so nothing is wrong, but the letters look out of order.

## Checked
- Read: the whole packet (lines 1–1375: the brief, exercises.json, solutions.md, answers.py, figure descriptions and code, guardrails).
- All 21 tasks recomputed from the task texts with my own script; the 18 in answers.py agree: 2,5; 5,10; 2,5; 1,8; 16; 25; 2,85; 2,01; 66,7; 7,50; 1,64; 1,51; 1,34; 0,10; 12,1; 1,8; 79,1; 44,2.
- The three choices (L1-06, L1-08, L1-09) have one right option each, and the distractors' feedback is right.
- Tables: peak intervals 0,59–0,62 s, crossings 0,37–0,38 s, beat intervals 0,81–0,85 s; six beats give 72,6 and 130 1/min; the L3-05 table fits D = 40, A = 6,0, T = 1,6 with small scatter.
- Counting of periods: five between six peaks, two between three upward crossings.
- Sine-model conditions (start at equilibrium in the positive direction, sinusoidal, undamped) are stated where the model is used.
- L3-02: parallel horizontal light makes the shadow's height equal to the button's height; the radian mistake 0,247 is right.
- L3-05 c: extrapolation of 3,4 s stated; T = 1,62 s gives 43,1 cm as written.
- Rounding: 2,85 and 2,9 cm, 12,1 and 12 cm, 44,2 and 44 cm all stay inside the tolerance.
- Figures drawn as described: A = 2,5 cm and T = 1,2 s; A = 3,0 cm and T = 0,50 s; the four option graphs.
