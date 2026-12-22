VERDICT: PASS
CONTENT-HASH: f691a47c1f2aae70

## Blocking

(none)

## Polish

- inquiry.json koe-1 `intro` — "Record at least the thicknesses 0, 20, 50, 103, 150 and 207 nm" already lists the answer (103 nm) to "at which thickness is the reflection strongest?"; the student only picks the largest R from given rows. Fix: give only a range and step (for example 0–210 nm in steps of about 25 nm). Same for the 199 nm in koe-2.
- Predictions 1 and 2 need the rule "reflection from a higher-index material inverts the wave", which is taught only in the theory; the prior list has just the rope. Fix: add one sentence of the rule (or the rope analogy) to the prediction prompt so the prediction can be argued, not guessed.
- inquiry.json siirto, solution "Reasonableness" — a `$$\begin{aligned}…$$` display block sits in the middle of a sentence. Fix: write it inline: $600\,\text{nm} : (2 \cdot 1.33) = 226\,\text{nm}$.
- inquiry.json tarkistus-2, solution "Reasonableness" — "The wavelength is in the blue-violet range" for $443\,\text{nm}$; say "blue".

## Checked

- Read the whole English lesson and every inquiry.json title, option, feedback, hint, mistake and solution line by line: translations match the Finnish in meaning and in the numbers; no mistranslated experiment title; "inverted" and "half-wavelength shift" used consistently.
- Opening question answered; slot goals covered, nothing beyond.
- Predictions refutable by koe-1/koe-2; feedback gated and repairs each misconception.
- Sim after the graphics change (390 px English capture, 1280 px captures): decimal point now follows the page language ("n = 1.33", "532.0 nm"); waves 1 and 2 drawn in antiphase where the sum is small; labels and colour box legible.
- Figures legible at 390 px; theory figures come after the experiments.
- Worked example staged one step per stage; numbers verified.
- Transfer task, Find the error, concept/calculation/explain checks and exit ticket sound; criteria observable.
- Reading level and workload fit one lesson (many items optional).
- Phone: nothing clipped in the sim or the experiment panels; 1280 px layout uses the wide column.
- Hash unchanged at the end.
