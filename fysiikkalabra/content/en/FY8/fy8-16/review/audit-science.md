VERDICT: FAIL
CONTENT-HASH: e1624549825ac2a1

## Blocking
- **B, Major** — inquiry.json:40 (review question, feedback of option 3): "An ionising photon can have any energy" holds only for energies at or above the ionisation energy. The lesson itself says so (lesson.md:128 "at least 13.6 eV", lesson.md:135). Fix: "can have any energy above the ionisation energy". The Finnish has the same sentence (content/fi/FY8/fy8-16/inquiry.json:40).

## Polish
- **Minor** — lesson.md:430: "seen from any direction, galaxies recede in the same way" does not carry the no-centre argument, which needs any *place*. Fix: "seen from any galaxy, the others recede in the same way". Finnish the same.
- **Minor** — lessons/FY8/fy8-16/lesson-answers.py:29: comment gives the fit as 69,7; the value is 69.8, as in the text.

## Checked
- Read by me, every line: the whole packet (lesson.md, inquiry.json, lesson-answers.py, exit ticket, sim-spec, sim.js, guardrails), en figures.json, the English sim strings.
- Recomputed with own formulas, all agree: eight galaxies' z and v, origin fit 69.8, 1/H0 13.97 and 13.6 · 10^9 a, worked example (z 0.0350, 10 500 km/s, H0 70.0), transfer task (17 985 km/s, 257 Mpc), Wien wavelengths, photon energy 1.2 meV.
- Figures from code and alt texts: spectrum lines, binding-energy curve, Hubble plots. The check 2 line passes (250 Mpc, 18 000 km/s); own fit of its points is 72.4 against 72.
- Prediction options, feedback, numeric mistakes and hints: one correct option each; only the Blocking item is wrong.
- Simulation from code only: v = cz, H0 and 1/H0 follow the lesson's model; the exaggerated wave stretching is stated.
- Not checked: no rendered page, screenshot or running simulation; the exercise set was not opened; outside sources were not verified; check_lesson.py was not run. Only part of CLAUDE.md and of EDITORIAL_QUALITY_STANDARD.md was read.

## Scores
- 1 Physics and mathematical correctness: 3 — one unstated condition (B) in a feedback that disagrees with the theory; everything else recomputes and nothing in the theory is wrong.
- 6 Experimental reasoning (physics only): 4 — the galaxy data are labelled invented and the scatter is explained; the uncertainty of H0 is thin.
