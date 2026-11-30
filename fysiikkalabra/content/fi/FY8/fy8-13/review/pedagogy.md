VERDICT: PASS
CONTENT-HASH: f962c7362a12d05a

## Blocking
(none)

## Polish
- inquiry.json simulaatio/koe-1, koe-2 — the readings are computed from the formula the predictions ask about (the sim's own `calc` says so), so the experiments confirm the model's arithmetic, not an emergent result. The photons are drawn but not counted. Fix, if cheap: let the meter count photons that actually hit it over a few seconds, with visible scatter, so the 1/4 and the halving emerge from hits and students must read through noise.
- lesson.md Teoria — seven laws and quantities in one lesson (D, H_T, H_E, radon, time, r^2, half-value thickness), nine parts at 390 px. It is on the edge of one lesson's workload; the optional items (kertaus, virhe, pohdi) should stay optional, and none should be added.
- lesson.md "Suojautuminen" — "eikä ruoaksi käytetä esimerkiksi paljon cesium-137:ää kerääviä sieniä suuria määriä" is clumsy and hard to parse. Suggest: "ja esimerkiksi cesium-137:ää keräävien sienten syöntiä suuria määriä vältetään."
- inquiry.json ennuste-2 — the prompt already gives the first halving, so the options differ only in what a second layer does (a pattern prediction). It is still refutable and fair, but the "Edelleen 20" distractor has a thin rationale. Possible rewrite: "koska heikot fotonit on jo suodatettu pois" is too close to an expert idea (beam hardening); consider a simpler misconception, for example "linear: 12 mm takes off 40, so 0".
- inquiry.json hook — it mixes two questions (sources of the dose and the worker's protection). The second is answered only by the siirto task and the reflect item, so the opening question stays half-open until the end of the lesson. Consider making the worker part a separate short sentence in the Pohdinta text.

## Checked
- Goals of the slot (dose and effective dose, background and radon, time, distance, shielding) are all covered; nothing beyond them. Prerequisites are named with chapters.
- Predictions 1 and 2 can be refuted by koe-1 and koe-2 (parameters locked, min 3, each wrong option's feedback cites model values). Prediction 3 is gated until the theory is read.
- Hook discloses no answer; STUK numbers appear only after commitment.
- Worked example has seven stages with one step each. It does not repeat the later tasks and its sanity check is real (compares with 4 mSv).
- Etsi virhe targets the real Gy = Sv misconception; the siirto task's mistake values 37.5, 25, 50 and 750 are real slips and their feedback repairs them.
- Tarkistus-2 task figure (captured at 332 px) is legible, is needed for the answer, and does not state d1/2; the theory figure uses lead, not concrete.
- Figures painotus and etaisyys are uncluttered, with colour plus labels. The sim at 390 and 1280 px has little text and readable readouts; usage and assumptions sit behind boxes.
- Explain criteria are observable and match the prompts; the exit ticket tests both core ideas (dose kinds, three protections).
- Finnish checked in the text; only the sentence above needs rewording.
- Exercises were not judged (reviewed apart).
