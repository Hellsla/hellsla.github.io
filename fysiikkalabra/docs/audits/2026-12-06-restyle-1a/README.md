# Restyle 1a: bento-etusivu, kuvat

Työjono 65.1a (B 287, `docs/audits/2026-12-06-restyle-vaihe0.md`). Kuvat on otettu rakennetusta `site/`sta koko sivun
korkeudelta, vaalea teema.

- Ennen (`main` 1e504d7f): `before-fi-360.png`, `before-fi-768.png`, `before-fi-1280.png`.
- Jälkeen: `after-<kieli>-<leveys>.png`, kielet fi, en, fi-easy, leveydet 360, 390, 768, 1280 ja 1440 px.

Laattoja: fi 16 (FY1–FY8, FY9, FY10, FY14, LUMA-tutor, Kilparobotiikka, Ahjo 1, Ahjo 2, Dronelabra), en ja fi-easy 15
(ei FY10:tä). Yksi palsta alle 560 px, kaksi 560 px:stä, neljä 1000 px:stä. 1440 × 900:n ensimmäisessä näytössä ovat
iso laatta ja FY1–FY8 (K1). Uusia tekstejä ei ole.

Poikkeama suunnitelman tiedostolistasta: ikonitiedostoja (`assets/shared/module-icons/`) ei muutettu. Etusivun laatta
näyttää ikonin sivun sisäisenä SVG:nä ilman kermaneliötä (`module_icons.inline`), joten moduuli- ja Ahjo-sivujen
ikonit pysyvät ennallaan vaiheeseen 2 asti.

## Laatan ikonin paikka: kaksi vaihtoehtoa (opettajan palaute 2026-12-06 kuvaan `after-fi-1280.png`)

"Saisiko ikonit kurssin koodin eteen? Tai sitten koodin ja tekstin eteen vasemmalle?" Kuvat ovat etusivun kurssiosasta
(fi, 1280 ja 360 px, tarkkuus 2×), tehty CSS-kokeiluna rakennetusta sivusta; toteutus tehdään valinnan jälkeen.

- **A** `vaihtoehto-a-fi-1280.png`, `vaihtoehto-a-fi-360.png`: ikoni (32 px) samalla rivillä koodin edessä, otsikko ja
  kysymys sen alla koko laatan leveydellä.
- **B** `vaihtoehto-b-fi-1280.png`, `vaihtoehto-b-fi-360.png`: ikoni (40 px) vasemmassa sarakkeessa, koodi, otsikko ja
  kysymys sen vieressä.

Molemmissa: sama HTML, ei uusia tekstejä, ei vaakavieritystä 360 px:llä, mikään teksti ei leikkaudu, laatat vähintään
96 px korkeita. A:ssa teksti saa laatan koko leveyden (rivit pysyvät lyhyempinä korkeussuunnassa: 1280 px:llä
kurssiosa on noin 30 px matalampi kuin B:ssä); B:ssä teksti kapenee ikonin verran ja kysymykset rivittyvät useammin
kolmelle riville.
