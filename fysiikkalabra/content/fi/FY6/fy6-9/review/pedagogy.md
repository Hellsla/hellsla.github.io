VERDICT: PASS
CONTENT-HASH: 0db065f77da11820

## Blocking
(none)

## Polish
- inquiry.json ennuste-2, option 2 — "koska laturi ja kenno ovat kytketty toisiaan vastaan" is ungrammatical — "koska laturi ja kenno on kytketty toisiaan vastaan".
- lesson.md "Akkuun varastoitunut energia" `kaavat` label "sähkökentän tekemä työ :: W = U Q" — the label names the formula-catalogue entry, but a student reads a battery's stored energy; add a short "(akun energia)" in the prose line below, or use a label that names the battery.
- lesson.md "Energia latauksessa", "Hyötysuhde on enintään 100 %. Todellisissa laitteissa..." — the general remark is abstract before the charging case; shorten to "Latauksessa hyötysuhde on aina alle 100 %, koska virta lämmittää resistansseja R ja R_s."
- inquiry.json virhe, correct option — the formula is split mid-line with ": 0,40 Ω" on its own line in the aligned block; write it as one \frac so the solution reads cleanly on a phone.
- lesson.md "Latauspiiri" — the figure (with voltmeter V) comes after the loop derivation that refers to "kuvan latauspiirissä"; the paragraph and figure order is fine, but one sentence on what V measures (napajännite U) would tie the figure to the later U = E + R_s I.

## Checked
- Path: hook (phone charge slows, warms) -> sähköteho retrieval (optional) -> two predictions -> sim -> theory; the opening question is answered by the E-grows/U_lat−E-shrinks argument and revisited in the reflection.
- Slot goals (akku vs paristo, Ah/Wh, latauspiiri, energy storage) are all covered; real CC/CV charging is named as a model limit, not taught beyond the goal.
- Predictions are arguable before evidence and refutable: I(t) at fixed 4,5 V, and U_lat < E reversing the current. I checked the model values quoted in feedback (1,5 A at 0,5 h, 1,0 A at 1 h, 0,66 A and 4,17 V at 1,5 h, −0,88 A at 3,6 V and 80 %); all follow from the stated model.
- Variable control: koe-1 varies only t, koe-2 only U_lat, with the others locked; koe-3 is optional and the workload fits an hour.
- Wrong options' feedback repairs the misconception (constant current, charge accumulating, R_s growing, "always charges") with model evidence rather than restating the answer.
- Figures are recognisable and legible at 390 px, colour is used with labels, and the potential graph and energy-flow diagram carry their numbers; the descriptions give the data without disclosing a task answer.
- The sim at 390 px: circuit, battery fill, graph, sliders and readout are legible and unclipped; the text sits behind the Käyttöohje / Mallin oletukset / Laskennan selitys boxes.
- The worked example is staged one step per stage with a sense check; the transfer task has three hints and mistake feedback; the answer 1,68 matches the solution.
- Finnish: terms match the glossary, with one slip (above); the explain criteria are observable and match the questions.
