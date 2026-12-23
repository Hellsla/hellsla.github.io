VERDICT: PASS
CONTENT-HASH: bb7882de545f2f8e

## Blocking

## Polish
- assets/sims/fy5/fy5-5/sim.js — Ennuste 1:n arvoilla (83,4 µN, asteikko 200 µN) voimanuolet ovat lohkareiden sisään jääviä kärkiä, joten palautteen "voimanuolet ovat yhtä pitkät" (inquiry.json:66) ei juuri näy kuvasta, etenkään 390 px:llä. — Suurenna voima-asteikkoa niin, että 83 µN:n nuoli erottuu selvästi.
- content/fi-easy/FY5/fy5-5/lesson.md:10 — "Maan veto saman ihmisen kohdalla" on epäselvä, koska ihmisiä on kaksi. — "Maa taas vetää 70 kg:n ihmistä lähes 700 N:n voimalla."
- content/fi-easy/FY5/fy5-5/lesson.md:3 — "pudonnut omena syöksyy ... liikahtavankaan" on selkokieleen raskas. — "Miksi putoava omena liikkuu Maata kohti, mutta Maa ei näytä liikkuvan omenaa kohti?"
- content/fi-easy/FY5/fy5-5/inquiry.json:350 — Ratkaisu pyöristää kolmeen numeroon ja mainitsee sitten neljän numeron säteen, vaikka säde 6378 km on annettu neljällä. Tämä hämmentää. — "Vastaus: noin 2640 km (tarkemmin 2642 km)."
- content/fi-easy/FY5/fy5-5/inquiry.json (koe-2, johtopaatos) — Sivu taittaa nämä "Lisää tutkittavaa" -laatikkoon ja ennuste 2:n "Lisää ennusteita" -laatikkoon, vaikka neliölaki on ydinasia. — Pidä näkyvissä, jos renderöijä sallii.

## Checked
- Read the whole packet (fi-easy, full review, all lines); captures: contact sheets 1–3, figures 2, 4 and 6, Tutki part 2, koe 1 at 390, Tutki at 1280, theory part 5 at 390 and part 1 at 1280. Exercise set not judged; no Playwright run.
- The packet says check_lesson.py has not been run for this lesson, so inquiry and layout tests are not confirmed.
- Learning path follows from fy5-4; opening question answered; field strength is marked as enrichment.
- Predictions precede evidence; koe 1 and 2 vary one quantity and can refute both.
- Worked example staged (7 steps); arithmetic checks out.
- Checks, transfer and exit ticket test the core ideas; mistake values (18, 144, 6378, 9020) match their feedback.
- Figures legible at 390 px; glossary terms used consistently.
