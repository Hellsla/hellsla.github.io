VERDICT: PASS
CONTENT-HASH: e9d415c629478094

## Blocking

## Polish
- inquiry.json `ennuste-2` and `johtopaatos` "after 20 it was 1.0 cm": in the model, (5, 4) and (6, −1) cm tie at N = 20 (5 hits each), and both are equally far from their centroid. Scan order picks the 1.0 cm pixel, so this one value is not decided by the centroid rule. The conclusion ("tens") still holds because N = 50 has a single maximum at 1.0 cm. Fix: give the N = 20 value as "a tie between the tumour and a spot 4 cm away", or leave it out.
- inquiry.json `simulaatio.calc`: the tie rule (of the equally bright points, the one nearest their centre) is stated in sim-spec but not in the box the student reads. Add one clause. In the two-tumour case, "Lines through the tumour" counts only the first tumour: say so.
- sim-spec.md and the lesson-answers.py comment give medians of 3.8 cm (N = 10) and 1.8 cm (N = 20) over seeds 1–100. With the current tie rule they come out at 3.2 and 1.4 cm (1.0 cm at N = 50, as stated). Update the numbers; students do not see them.
- lesson.md Kaava says "about 150 000 times" a visible photon (3.3 eV), while `tarkistus-2` uses 2.6·10^5 (2 eV). Use one reference.
- inquiry.json `tarkistus-3` model and criterion 2: the inverse-square law holds at distances large compared with the patient; add "at a distance".

## Checked
- One script recomputes every lesson number: the example 3.59 → 3.6, 511 keV, 1.24·10^20 Hz and its mistakes, 772 MBq and its mistakes (116.6, 600, 304.8), Tc 6 %/day, Am 1.6 %/10 a, 6.0 K, TOF 6.0 cm and 4.5 cm, 80×, 1/8, 15× lead.
- Interpret table and lead half-value thicknesses agree with NIST XCOM. The kontrasti graph is to scale.
- sim.js generator and tie rule (centroid-nearest, strict `<`, equal to Python's `(d, k)` key) match lesson-answers.py. Playwright `simState` at N = 10/20/50/200/1000 (one and two tumours) equals the Python values.
- Previous blocking finding resolved: N = 10 and N = 50 now each have a single maximum. (14, 19) cm outside the body is gone, and the tumour pixel at N = 50 has 8 hits against the maximum of 12, so the cited 1.0 cm is right.
- The tumour's tracer concentration comes out about 30–45× the background, matching "tens of times". The model box names its limits (no attenuation, scatter, positron range, randoms or TOF).
- koe-1 isolates N (kohde and ilmaisu locked). `virhe` and `osuus` are in `simState`.
- Every choice has exactly one correct option, and the distractor feedback is right.
- Theory, summary, exit ticket and model answers agree with each other and stay within FY8 scope.
