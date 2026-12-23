VERDICT: PASS
CONTENT-HASH: b15be9d62502b9de

## Blocking

## Polish
- tests/sims/fy4-5.json, "the speed is not capped" — it sets m = '10', which the mass select does not offer; the select goes empty, m = 0 and a = ∞, so the test runs in an unphysical state — use m '20' and wait for v > 13 (about 2,6 s).
- assets/sims/fy4/fy4-5/sim.js, draw/situation — the drawn ground stops speeding up at 12 m/s and the v arrow stops growing at 5,5 m/s while the v readout goes on rising; the model box does not say so — add one sentence to `model` in inquiry.json.
- lesson.md:78, "joka kokeessa vaaditaan samaa" — only five exams were checked — "näissä kokeissa" or "yleensä".
- lessons/FY4/fy4-5/figures.py, `_glide` and `_angled` — the option diagrams of kertaus and pred-1 draw the ice surface, though the lesson says a voimakuvio holds only the object and its forces — leave out `ground()`.

## Checked
- Round 1 blocking item fixed: in the browser (100 N, 0°, 20 kg) v = 5,0, 10,3, 15,5, 20,7, 26,0 m/s after 1,0–5,2 s, so v = at with a = 5,00 m/s² and no cap.
- Recomputed in one script: the example (2,96 m/s², 71,8 N, 45,9 N, 5,5 m/s²), aineisto, siirto, check-2, check-3 and the mistake values; all agree.
- Sim in the browser at 0°, 30°, 60°: pull N = 196, 146, 110 N; push 196, 246, 283 N; a = 5,0, 4,33, 2,5 m/s²; ΣF_y = 0.
- With a control locked, |F_y| reads "?"; exp-1 still measures N, F_x and a, enough for F_y = G − N.
- exp-1 and exp-2 lock tapa, F and m; only α varies.
- F sin α ≤ 148 N < 196 N: the sled stays on the ice, as the model box says.
- Build-mode check read in the code: forces, directions (10° limit against at most 7,5° from the 15° steps) and order of lengths are judged correctly.
- Force diagrams in the captures: causes, directions, points of application and lengths right; each wrong option has its one intended error.
- Predictions, kertaus, virhe, hissi and check-1 have exactly one right option; feedback, model answers and exit ticket agree with the theory.
- Hash the same at the start and the end.
