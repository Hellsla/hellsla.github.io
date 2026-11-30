VERDICT: PASS
CONTENT-HASH: e7f000af1ffe1be5

## Blocking
(none)

## Polish
- inquiry.json `johtopaatos` criteria 1-3 — begin "Vastus kertoo", while criterion 4 and check-3 say "Vastaus kertoo". "Vastus" means resistance, so the slip is misleading in a lesson on vastusvoima. Fix: "Vastaus kertoo ..." (Minor)
- lesson.md "Työ ja liike-energia", paragraph "Siirtymä Δx ei ole sama asia kuin kuljettu matka s" — about 140 words and two ideas (displacement versus path; sign of friction work), and "Kummassakin tapauksessa" has no clear referent. Fix: split in two; replace with "Molemmissa tapauksissa kokonaisvoiman työ on liike-energian muutos". (Minor)
- lesson.md "Työ ja liike-energia" — "Kun yhtälöt kerrotaan keskenään" is hard for a student to follow. Fix: name them, "kiihtyvyyden ja siirtymän yhtälöt kerrotaan keskenään". (Minor)
- lesson.md bolds **työperiaate**, a term the glossary lacks (energiaperiaate defines W_kok = ΔE_k). Fix: add the term to glossary.json or write "työ-energiaperiaate" consistently. (Minor)
- exp-2 intro makes the student compute F·s by hand although `s` and `dEm` are in the table. This is acceptable, because the student acts on the data. A third column "F·s" would cut slips on a phone. (Minor)

## Checked
- Path: the retrieval item asks about E_k and the prerequisites are met. The opening question is answered in "Vastaus alun kysymykseen" and in the conclusion.
- Predictions 1 and 2 (core) can be refuted by exp-1 and exp-2. Each wrong option's feedback repairs its misconception. Pred-3 and exp-3 are optional, so the workload is one lesson.
- Variable control is clean: one varied parameter per experiment, the rest locked, min 2 rows. The sim's ΔE emerges from integrating Newton's second law and is not the formula restated.
- The worked example has seven stages and a symbolic step before substitution. I verified the numbers (-645 J, 41 %, 27 N, 9,9 m/s).
- I verified Etsi virhe (43,6 J, 4,2 m/s, 5,4 m/s), the swing task (4,85 m/s) and check-2 (14,7 m/s). The mistake values match the feedback.
- Check-1 (three balls) tests a real misconception: whether direction matters. Check-3's criteria are observable and match the prompt.
- The exit ticket tests work signs and where the energy goes, which is the core idea.
- Finnish and terms: sisäenergia (never "lämmöksi"), konservatiivinen and the units in LaTeX are consistent. I found no case errors.
- Figure descriptions give a reader who cannot see them the same data. I did not open the captures; the carried teacher-figure PASS and the layout tests cover them.
- The exercise set is out of scope.

## Scores
- 2 Learning path and activity fit: 5. The prediction, measurement and conclusion chain suits the topic; the optional parts keep the hour manageable.
- 3 Lesson form: 4. Figures and staged example are sound; one over-long derivation paragraph.
- 4 Task and feedback quality: 5. The distractors come from real misconceptions, and the feedback names the error.
- 5 Finnish and terminology: 4. The "Vastus kertoo" slip and the undefined "työperiaate".
- 6 Phone usability: 4. Judged from the text and the passing 360 px tests, not from the captures.

Findings: no Critical, no Major, five Minor.
