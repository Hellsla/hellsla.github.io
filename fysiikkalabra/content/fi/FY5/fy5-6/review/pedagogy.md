VERDICT: FAIL
CONTENT-HASH: f6ae5281c5d5cf1e

## Blocking
- inquiry.json:455 — Laskutehtävä "Marsin massa" asks for e-notation, but the field is `inputmode="decimal"`: a phone keypad has no "e", so the student cannot answer, and the solution stays locked until an attempt. Fix: `"unit": "10²³ kg"`, `"answer": 6.43`, mistake value 6.89, and replace "Laske Marsin massa kilogrammoina. Kirjoita ... kirjoitetaan 5,00e23." with "Laske Marsin massa. Anna vastaus yksikössä $10^{23}\,\text{kg}$."

## Polish
- inquiry.json:306 — on a phone, Koe 2 (which reveals Ennuste 2) and Johtopäätös sit in the closed box "Lisää tutkittavaa". Consider `"core": true` on Johtopäätös.
- lesson.md:12 — at 390 px the enlarge button covers the end of the label "ilman gravitaatiota". Move the label left.
- lang/fi.json:1729 — the height menu is cut off on a phone ("400 km (kuten IS"). Suggest "400 km (ISS)".

## Checked
- Read the whole packet (all 942 lines): lesson text, inquiry, exit ticket, sim spec, capture list.
- Captures opened: contact sheets 1 and 2, lab 1280, Teoria 390 part 1, Tarkista 1280 part 4; checked the numeric inputs in preview/fy5-6.html and the number parser.
- The opening question is answered; slot goals covered; Kepler and potential energy absent.
- Predictions 1 and 2 can be refuted by the experiments; feedback repairs the misconceptions; prediction 3 opens after its theory.
- Worked example staged in seven steps.
- Draw task present; check 1 distractors are misconception based.
