VERDICT: PASS
CONTENT-HASH: 7c087d0b9f80e0e1

## Blocking

## Polish
- content/fi/FY7/fy7-3/inquiry.json (tarkistus-1) — the correct option repeats the theory figure wire-field, so it tests recall — let the current flow downwards and make clockwise correct.
- content/fi/FY7/fy7-3/inquiry.json (mittaus) — the measurement the slot asks for sits in the closed "Lisää tutkittavaa" box — mark it "core": true.
- content/fi/FY7/fy7-3/inquiry.json (ennuste-1, correct feedback) — "Kentän keskellä suurimman osan tuottavat lähellä olevat kierrokset" — "Keskellä suurimman osan kentästä tuottavat lähellä olevat kierrokset".
- content/fi/FY7/fy7-3/inquiry.json (hook) — two "kun" clauses in one sentence — "Kun aivan neulan yläpuolella olevaan johtimeen kytketään virta $3\,\text{A}$, neula kääntyy lähes poikittain johtimeen nähden."
- content/fi/FY7/fy7-3/lesson.md (Esimerkki, stage 3) — bare fraction B : B_Maa in the second row — write what it equals.

## Checked
- Delta: inquiry.json:326 model answer now gives $B_\text{h}$ for each measurement (14, 15, 14, 15 µT; recomputed), which meets the first criterion it previously left unmet.
- The new table row follows from the formula stated above it; the graph method and the value 15 µT agree with it.
- Return-wire bullet: the 4 % now states its condition $r = 2{,}0$ cm and the trend with larger $r$; correct and readable.
- lesson-answers.py addition matches the table.
- Disclosure unchanged: the model answer follows the student's own answer.
