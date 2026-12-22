VERDICT: PASS
CONTENT-HASH: 1f5176e2a26d53d4

## Blocking

## Polish
- lesson.md "Yleinen virhekäsitys" (35 °C derivation and the weighted-average line) — the sentence "Viimeisen ryhmän ensimmäisellä rivillä yhtälö on jaettu puolittain kilogrammalla…" is hard to follow, and the colon used as a division sign ("&: 4,0 kg") is unfamiliar to S2 readers — fix: show the cancelling in the rows themselves and write the division as a fraction.
- inquiry.json "check-c2" (Lämpötasapaino check) — it repeats the lesson's misconception example exactly (1,0 kg 80 °C + 3,0 kg 20 °C = 35 °C), so it tests recall, not understanding — fix: change the masses and temperatures, e.g. 2,0 kg at 90 °C and 1,0 kg at 30 °C.
- inquiry.json "virhe" — the correct option is the only one that carries the full corrected solution, so it can be picked by its length — fix: move the corrected result into the feedback and keep the option to one sentence.
- Goal "kalorimetrinen mittaus" — in the investigation the student only predicts the mixing temperature. Finding an unknown c from measurements happens only in the example and the check — fix: an optional experiment where the sim hides the substance and the student calculates c from T.
- lesson.md Ydinajatus, "Siksi vesi on myös hyvä lämmönsiirtoaine" — "Siksi" does not follow from the preceding sentence about coastal temperatures — fix: "Veden suuri ominaislämpökapasiteetti tekee siitä myös hyvän lämmönsiirtoaineen."

## Checked
- Path: hook, optional retrieval, two predictions, then two experiments, a conclusion, theory, an example. The Miksi question is answered in the Ydinajatus text after the student has committed.
- Predictions: both can be refuted by the model values. The wrong options' feedback names the misconception (equal energy, averaging temperatures, hot water "active"). I recalculated the numbers (26,8; 44,0; 40,0; 63,1) and they are right.
- Variable control: koe-1 locks everything except c, koe-2 varies only the hot water mass. Both have min 2 and measured columns.
- Sim at 390 and 1280 px: readable, text sits behind Käyttöohje, Mallin oletukset and Laskennan selitys, and the speed control is present. Model assumptions are stated.
- The figures (hero, water-sand, calorimeter, c-bars) are legible. Their aria-labels carry the data without giving the answer to the task. The c-bars figure is to scale.
- Worked example: seven stages, one step each. Symbolic first, then substitution. Includes a reasonableness check and a comparison with the sim.
- Siirto and tarkistus-2: answers 29,1 and 891 are right. The mistake values (220; 21,3; 768; 501) match real error paths. Hints are progressive and the solutions are complete.
- Exit ticket: tests Q = cmΔT and the meaning of c. Explain criteria are observable and match the question.
- Finnish is clear selkokieli; terms agree with the glossary. Units are in LaTeX.
- Exercises were not judged (reviewed apart).
