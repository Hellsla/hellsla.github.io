VERDICT: PASS
CONTENT-HASH: 46abba073849234b

## Blocking
(none)

## Polish
- inquiry.json, activity `virhe`, prompt — the JSON holds `\\\"`, so the student sees a literal backslash before each quotation mark (`\"Matkaero on ...\"`). Fix: use `„…”` or plain `\"` in the JSON.
- inquiry.json, `ennuste-1` — the prediction (pulses on a string) is revealed after the theory and no experiment can refute it, because the simulation has no pulses. That is acceptable for a prediction decided by theory. The reveal text could say so, e.g. "Palaute avautuu teoriaosan jälkeen", so it does not look like a missing experiment.
- inquiry.json, `koe-1` — the values of x are given, but not which ones should be recorded as "voimakas" or "heikko" before the table is read. A one-line cue such as "huomaa myös välillä olevat kohdat" would help weaker students. This is not necessary.
- lesson.md, "Fourier-analyysi" — the optional section is correctly kept apart. It contains many new terms (spektri, FFT, perustaajuus) in one paragraph. Keep it optional, or shorten it.
- inquiry.json, `tarkista-2` — it is the same type of task as the worked example (compute λ, compare Δs/λ). It is acceptable as a concept check. A non-integer ratio, such as Δs/λ = 1,5 with a different amplitude, would test more.

## Checked
- Learning path: retrieval of v = fλ, then pulses, then two sources, then Δs/λ, then the worked example. It stays within the slot's goals, and Fourier is optional as the slot says.
- The opening question (a quiet spot, and the sound growing when one speaker is covered) is answered in `tarkistus-3`, `pohdi` and the exit ticket. It is not disclosed before the prediction.
- Ennuste 2 can be refuted. The values at koe-1 x = 0, 1,4, 3,0, 4,9 and 7,4 cm give Δs = 0, 0,97, 2,0, 3,02 and 3,99 cm, which I computed by hand and which match the model answer. Ennuste 2 gives each wrong option its own feedback, citing model values.
- Variable control: koe-1 locks d and λ and varies x. koe-2 locks d and x and varies λ, so the matkaero stays 2,0 cm while Δs/λ goes 2, 1 and 0,5. This separates "Δs alone" from "Δs/λ", and the wrong options of its question map to real misconceptions.
- The simulation captures at 390 and 1280 px are readable: an LaTeX readout, the P graphs, the three boxes Käyttöohje, Mallin oletukset and Laskennan selitys, and the wide layout (simulation beside the experiments).
- Figures: the pulssit figure sits beside its paragraph at 1280 px. The pysahdy items are meaningful. The theory figures do not give away the predictions.
- The worked example has seven stages with one step each. The principle stage is explained, and the reasonableness check is physical.
- The exit ticket tests the core idea: both conditions, and the central normal being constructive at every frequency.
- Finnish: terms agree with the glossary, and the cases after number + unit are correct (`4,25 m:n päässä`). The workload fits one lesson (core plus optional items).
- The exercise set was not judged (reviewed apart).
