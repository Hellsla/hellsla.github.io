VERDICT: PASS
CONTENT-HASH: 754036e97372002e

## Blocking

## Polish
- inquiry.json:134, sim `calc` — "Kirkkain kohta on se piste, jossa osumia on eniten" does not say what happens in a tie, which the code settles by the pixel nearest the centre of gravity of the equally bright ones — add it in a few words.
- lessons/FY8/fy8-14/lesson-answers.py:10 and :80 — Am-241 432,2 a, while the lesson and the exercises use 433 a — use 433 (the 2 % does not change).

## Checked
- Whole lesson, inquiry, exit ticket, sim-spec and sim.js read.
- Recomputed: worked example 3,59; transfer 772 MBq and mistakes 116,6, 600, 304,8; photon 511 keV and 1,24·10²⁰ Hz; Tc-99m 6,3 % after 24 h; 0,40 ns gives 6,0 cm; 25 kGy warms water 6 K; Am-241 loses 1,6 % in 10 a.
- Energy table: 0,05, 1,7 and 3,4 % through 20 cm and half-value ratios 6,7, 3,1 and 2,2 follow from the shown values.
- Simulation run through its adapter: the brightest spot is 4,1, 1,0, 1,0 and 0 cm from the tumour at N = 10, 20, 50 and 200; shares 30, 20, 30 and 32 %, and 28 % at N = 2000. All as in the feedback and the model answer.
- The experiment varies only N; the texts say that small N depends on chance and that the model leaves out arrival times, scatter, attenuation and positron range.
- Time-of-flight PET, positron range and reconstruction from many lines are stated correctly and alike in theory, feedback and exit ticket.
- Figures viewed: X-ray, PET, radiotherapy (5 · 0,40 = 2,0 Gy), thickness gauge and the two curves are right.
- Every choice has one correct option; every wrong option's feedback is right.
- sim.js changed during the review (first hash d53501d25a96e407): only the image panel's place and scale on a narrow screen. I read the final diff and ran the simulation again: same values. The events, readout and simState are untouched; hash the same after that run.
