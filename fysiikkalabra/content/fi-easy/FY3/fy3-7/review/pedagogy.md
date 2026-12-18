VERDICT: PASS
CONTENT-HASH: 5ba9c840c98e91de

## Blocking

## Polish
- inquiry.json:411 (exp-1/exp-2 intro, `johtopaatos` criteria, `model`) — "tasanne" and "vakio-osa" are used but the lesson text only says "vaakasuora osa" — use one term, "vaakasuora osa", everywhere (e.g. "Kerroin, että vaakasuora osa pysyi $100\,{}^\circ\text{C}$:ssa tehosta riippumatta.").
- inquiry.json:287 (hook) — "Mutta nouseeko se tasaisesti koko ajan, kunnes kattila on tyhjä?" already hints at the answer. Neutral wording: "Miten lämpömittarin lukema muuttuu, kunnes kattila on tyhjä?"
- sim readout (sim.js, captures #2, #5) — the durations "sm/P = 167 s" and "rm/P = 1130 s" and the graph labels show on the first screen of Tutki, before any run. This is not premature (the predictions are already committed), but the experiments mainly read back $Q=sm$, $Q=rm$ (the durations are table values divided by P). Only the plateau temperature emerges from the run. Consider hiding the labels until *Lämmitä* has been pressed, or say it in `exp-1` intro: "Tämä koe tarkistaa vain, että malli laskee johdonmukaisesti; mittaus on esimerkissä."
- inquiry.json:386 (pred-3) — the key explanation prediction cannot be refuted by exp-2 (feedback admits this, which is honest). Say in `exp-2` intro that the experiment cannot choose between the explanations and that the exercises and the example give the evidence, so that the student does not expect it.
- lesson.md:263 (scene figure, lake freezing) — it sits after Tiivistelmä and teaches nothing; place it with the freezing text or drop it.

## Checked
- Learning path: hook, retrieval (fy3-6, Q = Pt), three predictions, sim, two single-variable experiments, theory, example, exercises, checks, exit; opening question answered in `johtopaatos`, `reflect` and Bea's explanation; goals "olomuodon muutokset, mikromalli, r-määritys" covered. Saturated vapour, dew point stay qualitative (scope addition).
- Predictions: pred-1 and pred-2 are refutable by the experiments (temperature emerges from the run, durations from the model); each wrong option's feedback names its misconception; model values are called model values.
- Variable control: exp-1 locks m, varies P; exp-2 locks P, varies m; `min` 2.
- Misconceptions: "energy leaks", "thermometer lag", "molecules split or grow" are real and repaired by feedback with the particle model.
- Example: seven stages, units, significance, sanity check with the table value, invented data labelled as such.
- Numbers verified: 334/419 about 0.8 (80 °C), r/s = 6.8, 264 J and 2.5 kJ per gram, 188 W, 0.597 kg.
- Figures: hero, micro-model, phase diagram, heating curve legible at 390 px; the option graphs are simple and unlabelled by colour alone; sim fits at 390 px with readout under it.
- Workload: pred-2, pred-3 reflection, error spotting, transfer and check 4 are optional; core path fits one lesson.
- Finnish: no blocking errors; reading level fits; case endings after number+unit correct.
- Exercises not judged (reviewed apart).
