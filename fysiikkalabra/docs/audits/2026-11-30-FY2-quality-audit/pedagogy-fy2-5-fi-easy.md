VERDICT: FAIL
CONTENT-HASH: 9508e2e27287c169
MODE: audit (full), round 1, as a translation (fi-easy, NOTES.md §12). No Critical, 2 Major (inherited from the Finnish lesson), 6 Minor.

## Blocking
- Same as the Finnish lesson: ennuste-2's second half is untestable and disclosed by `ruoka`; the hero (big petrol flame) cues ennuste-1's answer.

## NOTES §12 check
1 Same physics: yes — 229/229 inquiry strings, equal numbers, ids, answers; the only formula change is an added `$P = \Delta E/\Delta t$` in the Teho cross-reference (allowed addition). 2 Terms kept (lämpöarvo, polttoaine, kemiallinen energia). 3 Explained at first use: tehollinen lämpöarvo (well explained with tiivistymislämpö), höyrystäminen ("eli muuttaminen vesihöyryksi"), kemiallinen energia ("siihen, miten atomit ovat liittyneet toisiinsa"). 5 Whole sentences, plain tone, shorter than fi. 7 key_concepts: 3 terms, each one short sentence.

## Findings (Critical 0 · Major 2 · Minor 6)
- [Major] inquiry.json `ennuste-2` and hero — as in the Finnish lesson (see pedagogy-fy2-5-fi.md).
- [Minor] lesson.md Ydinajatus "suoraan verrannollinen palaneen polttoaineen massaan" — verrannollinen is on §12.3's list of words to explain and is not; `johtopaatos` and `rakenna` reuse it — "suoraan verrannollinen eli: kun massa kaksinkertaistuu, energia kaksinkertaistuu".
- [Minor] inquiry.json `ennuste-1` "Mittaukset kumoavat tämän", `taulukko` "Taulukko kumoaa tämän" — kumota is on the §12.3 list and unexplained — "Mittaukset osoittavat tämän vääräksi" (and the evidence is a table, not measurements).
- [Minor] lesson.md "ilmakuiva" (6 times in the lesson, 8 in inquiry) — never explained though it carries the physics — first use: "ilmakuiva eli ilmassa kuivunut, kosteus noin 20–25 %".
- [Minor] lesson.md / inquiry.json "samaa suuretta", "suure" — the quantity concept is used in `ennuste-2` ("samaa suuretta") without a plain gloss — "suure eli mitattava ominaisuus, esimerkiksi energia".
- [Minor] inquiry.json `prior` 2 "(luku *Energian muuntuminen ja yksikkö joule*)" for $1\,\text{kWh} = 3{,}6\,\text{MJ}$ — kWh is in *Teho*; inherited.
- [Minor] lesson.md Yleinen virhekäsitys "menee hukkaan" and the exit ticket have one question only (as in fi) — "hukkaan eli ei hyödytä".

## Checked
lesson.md prose, meta.json key_concepts, inquiry.json hook, predictions, table, ruoka, conclusion, transfer; parity of numbers, formulas and ids with fi (lesson, inquiry, exercises). Captures not opened.

## Scores
conceptual clarity 4 · pedagogical effectiveness 3 · exercise quality 4 · exam readiness 4 · experimental reasoning 3 · phone use of tasks 4 · S2 language clarity 4
