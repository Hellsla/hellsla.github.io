VERDICT: PASS
CONTENT-HASH: b9e2108eb8990553

## Blocking

## Polish
- content/en/FY8/fy8-5/lesson.md:17 and exit-ticket.json:8 — "each shape has its own energy" can be read as a different energy for every shape, but the lesson later says 2s and 2p of hydrogen have the same energy — write "each shape has a definite energy".

## Checked
- Full review: lesson text, inquiry.json, exit ticket, lesson-answers.py and sim.js read.
- Recomputed with my own formulas: 1s boundary 0.141 nm at 90 %, 2s 0.483 nm with the gap 0.096–0.118 nm, 2p lobe tip 0.483 nm; most common distances 0.053, 0.277 and 0.212 nm.
- Worked example 656.47 nm, check 3 10.2 eV (3.1–6.0 times visible photon energies), transfer task 2700 hits (standard deviation about 39, "a few tens"): agree.
- Simulation run in the English preview with four series: N = 10 gives 8, 9, 9, 10; N = 1000 gives 92.0, 90.1, 90.9, 90.3 %; 80 outside in the first. These are the numbers in the feedback.
- Experiment 2 at N = 5000: most common 0.05 nm (1s) in every series, 0.27–0.29 nm (2s), 0.19–0.23 nm (2p), R 0.141/0.483/0.483 nm; the model answer holds.
- Thresholds 50 and 95 %: shares 49.8–50.6 % and 95.1–95.2 %. The sampling laws and the constant-density boundary are right; the projection's limits are stated.
- Both experiments vary one parameter, lock the rest and measure keys that simState gives.
- One correct option in every choice task; the feedback of the others is right.
- Figures looked at: string nodes, nodal surfaces, dot cloud and energy levels agree with the text.
- Hash the same at the start and the end.
