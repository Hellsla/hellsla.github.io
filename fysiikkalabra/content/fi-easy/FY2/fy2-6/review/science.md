VERDICT: FAIL
CONTENT-HASH: 6dc8a4f60b24d716

## Blocking
- inquiry.json:170 (data-viikko, solution, last sentence) — A, error: "joten muiden voimaloiden piti perjantaina nostaa tehoaan moninkertaiseksi. Syy on se, että tuuli tyyntyi." The sentence was true of Thursday; only the day was changed. By the table and the figure beside it, wind power rose on Friday (0.4 → 1.1 GW) and the other production fell (8.4 → 7.3 GW). Only the comparison with Monday holds (0.6 → 7.3 GW, about 12 times). — New: "joten perjantaina muiden voimaloiden tehon piti olla moninkertainen maanantaihin verrattuna. Syy on se, että tuuli oli paljon heikompi."

## Polish
- inquiry.json:158–159 — 8.4 is also the right result for the Thursday row (13.1 − 4.3 − 0.4), so a student who read the wrong row is told that wind power was forgotten. The feedback is right for the mistake it names. — add "Saman luvun saat myös torstain riviltä. Tarkista siis päivä."

## Checked
- Full review: read lesson.md, inquiry.json, exit-ticket.json, lesson-answers.py and the figures' texts; the code of the week and fi-bars figures. The exercise set was not judged.
- Recomputed with own formulas: 7.3 GW; wrong answers 8.4 (nuclear only), 11.6 (wind only), 0.6 (Monday); 2.30 GW; 320; 14.0 TWh; 8.76 GWh; worked example 1598 kW, 0.32, 43.8 GWh. All agree with the texts and lesson-answers.py.
- Table, lesson-answers.py and week figure hold the same 21 numbers. Figure drawn and looked at (Finnish labels): other production 0.6, 2.5, 6.1, 8.4, 7.3, 3.5, 0.7 GW, Friday 7.3.
- Old day: no text names Thursday except the figure's description, which rightly says other production is largest then. The conclusion's model answer (0.4–6.4 GW, wind died down while consumption grew) holds for the week.
- Yearly energy of a single wind turbine: gigawatt-hours is right for 1.0 MW, and no longer contradicts Olkiluoto 3 (14 TWh).
- Production 2024: rows sum to 79.9 TWh; wind 25 %, nuclear 39 %, fossil and peat 4 %. The statistics were not checked against the source.
- One correct option in every choice item; distractors and feedback right. Exit ticket agrees with the theory.
- Numbers and correct options are the same as in Finnish; the easy-Finnish says the same in the changed texts, and the figure texts in figures.json carry the same numbers.
- Hash the same at the start and at the end.
