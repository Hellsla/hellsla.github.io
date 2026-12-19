VERDICT: PASS
CONTENT-HASH: 575b9c99184d6d8f

## Blocking

(none)

## Polish

- inquiry.json koe-1 `intro` — "Kirjaa ainakin paksuudet 0, 20, 50, 103, 150 ja 207 nm" luettelee jo vastauksen (103 nm) kysymykseen "millä paksuudella heijastus on voimakkain"; opiskelija vain valitsee suurimman R:n valmiista riveistä. Fix: anna vain väli ja askel (esim. "0–210 nm, askel noin 25 nm") ja jätä 103 ja 207 esiin vasta kysymyksen jälkeen. Sama koe-2:n 199 nm.
- lesson.md "Kaksi heijastusta"/inquiry.json ennuste-ohut ja ennuste-pinnoite — ennusteet vaativat säännön "suuremman taitekertoimen takana aalto kääntyy", joka opetetaan vasta teoriassa; esitiedoissa on vain köysi. Fix: lisää ennusteen kehotteeseen yksi virke säännöstä (tai köysianalogia) ennen valintaa, jotta ennuste on perusteltavissa eikä arvaus.
- inquiry.json siirto, solution "Järkevyys" — näytön kaava `$$\begin{aligned}…$$` keskellä virkettä katkaisee lauseen. Fix: siirrä laskutoimitus omaksi riviksi tai kirjoita inline: $600\,\text{nm} : (2 \cdot 1{,}33) = 226\,\text{nm}$.
- inquiry.json tarkistus-2, solution "Järkevyys" — "Aallonpituus on sinivioletin valon alueella" ($443\,\text{nm}$ on sinistä); kirjoita "sinisen valon alueella".
- lesson.md Tiivistelmä — "Heijastuksen estävässä pinnoitteessa" vs termi "heijastuksenestopinnoite"; käytä lasketun sanaston muotoa: "Heijastuksenestopinnoitteessa on kaksi siirtymää".

## Checked

- Opening question (miksi väritön kalvo värjäytyy) is answered by the lesson (kaksi heijastusta, matkaero 2nd, käännös, väriraidat paksuuden mukaan); goals of the slot covered, nothing beyond.
- Predictions (ohut kalvo, pinnoite) can be refuted by koe-1/koe-2; feedback is gated by commitment and each wrong option repairs its own misconception; koe-3 measures colour.
- Sim after the graphics change (extra-ennen/jalkeen, 390 and 1280): waves 1 and 2 are drawn in antiphase where the sum is small (cropped and verified), labels, marker, colour box legible; decimal comma now consistent on the canvas.
- Figures (reflections, phase, bands, graph) legible at 390 px; theory figures come after the experiments and do not pre-empt the predictions.
- Worked example staged one step per stage, numbers verified (673,9 / 404,3 / 505 nm; 14 vahvistuvaa aallonpituutta 5 µm:ssä).
- Transfer task (öljykalvo) is a new situation with three hints and real common-mistake feedback; Etsi virhe distractors are misconception-based.
- Tarkista: concept check with misconception distractors, calculation, explain with four observable criteria that match the question; exit ticket tests the core ideas (musta laikku, ikkunalasi).
- Finnish: terms, case endings after number+unit, reading level fine; workload fits one lesson (many parts optional).
- Phone: sim 390 px readable, nothing clipped; 1280 px layout puts experiments beside the sim.
- Hash unchanged at the end.
