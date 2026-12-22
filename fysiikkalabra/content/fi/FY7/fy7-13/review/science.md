VERDICT: FAIL
CONTENT-HASH: 3254f37c5cafe90e

## Blocking
- inquiry.json:105 (`model`) — **B.** The slit modes' intensity curve is normalised: its central peak is always 1, whatever the slit width b (sim.js, `intensity()`). The box says only that the graph shows the intensity the model computes. A student who narrows the slit sees the peak keep its height, although check-1's feedback says, rightly, that the pattern dims. — State the condition, e.g. "Intensiteetti on ilmoitettu suhteessa kuvion suurimpaan arvoon, joten kuvaaja ei näytä, että kapeampi rako himmentää kuviota."

## Polish
- inquiry.json:105 — "Kuva on mittakaavassa", but the slits in the slide are drawn far larger than micrometres — say that the slits are not to scale.
- inquiry.json:106 (`calc`) — covers only the grating — add one sentence on the slit modes: d is the slit separation, and the slit width sets the envelope.
- sim.js:182 — the screen's light is drawn as I^0,6, so faint maxima look brighter than the curve says — mention it in `model`.
- sim.js:93 and sim-spec.md — "an experiment cannot record them" is false: `inquiry.js` checks only that the key exists, so null rows are recorded. The lock now prevents this — correct the comment.
- lesson-answers.py:46, 50 — comments say 42,34 and 28,05 cm; the values are 42,35 and 28,04.

## Checked
- The lesson was edited during the review (86c2ba6195a89f39 → 3254f37c5cafe90e). The diff touches only `raot` in the three experiments' `initial`, `locked` and `names`; judged and retested on a rebuilt preview.
- Experiments: started from both slit modes, all three return to the grating, lock *Raot* and record real values. Before the edit they recorded null rows.
- Lesson and inquiry numbers, `mistakes` included, recomputed with own formulas: all agree.
- Worked example: 11,20°, 647 nm; symbolic first.
- Mittaus: 533 nm (530–536 nm); first order 531 nm (526–536 nm).
- Choices: one correct each, feedback physics right.
- Sim: grating d, θ, x, kmax; slit modes sinc² and cos², first minimum 34,4 cm at b = 2 µm.
- Figures: path-difference triangle, setup scale, white-light angles, 8-slit curve.
- Conditions stated: perpendicular incidence, kλ < d, coherence.
- Scope: within FY7.
