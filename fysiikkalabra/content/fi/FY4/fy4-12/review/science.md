VERDICT: PASS
CONTENT-HASH: 24c081b7a7d78ce1

## Blocking

## Polish
- inquiry.json, `simulaatio` `model`: "Kitkaa ja ilmanvastusta ei huomioida" can suggest that a car accelerates without friction; the model only takes the acceleration as given. Suggest "Voimia ei tarkastella: kiihtyvyys on annettu ja vakio."
- inquiry.json, `exp-1` and `exp-2` intros ask for at least three moments and `exp-1` opens its prediction after two (`min` 2); `min` 3 would match the text.

## Checked
- All meetings recomputed from the position functions with my own quadratic solver: figure 12 s / 36 m; same start 6.0 s / 36 m / 12 m/s; worked example 8.0 s / 64 m / 16 m/s (other root −2.0 s); `siirto` 8.0 s / 96 m / 24 m/s; `check-2` 6.0 s / 12 m. They agree with lesson-answers.py and the texts.
- Lead: 16 m at 0, greatest 25 m at 3.0 s, zero at 8.0 s; same-start case 9 m, equal to both areas of the (t,v) figure.
- Case 4 root −10 s; case 5 roots 1.55 s and 6.45 s, both inside 0–12 s.
- Simulation run in the browser, cases 1–5: x, v and the gap equal my values at every time tried.
- Simulation change: `meetings` now counts up to the shown time (case 5: 0 at 1.5 s, 1 at 2 and 6 s, 2 at 7 s), which is what the exp-3 table needs; the graph's rings still follow the visited time, as `howto` says.
- exp-1 to exp-3: the case is locked, only t varies, and every measured key exists in simState.
- Figures: axes, slopes, crossings and areas to scale; velocity arrows 3:2; the four lead curves each show their option, only one correct.
- Conditions are stated: constant acceleration, a positive root counts only while both functions hold, "ahead" only for motion in the positive direction.
- Options, feedback, mistakes, hints, model answers and exit ticket: one correct option each, physics right and consistent with the theory and summary.
