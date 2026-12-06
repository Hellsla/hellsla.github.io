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

## Laatan ikonin paikka (opettajan palaute 2026-12-06)

Ensimmäisessä versiossa ikoni oli koodin yläpuolella. Opettaja: "Saisiko ikonit kurssin koodin eteen? Tai sitten koodin
ja tekstin eteen vasemmalle?" Kahdesta vaihtoehdosta (A: ikoni koodin edessä samalla rivillä; B: ikoni vasemmassa
sarakkeessa koko tekstin vieressä) opettaja valitsi A:n koordinaattorin chatissa ("tykkään tuosta A eniten").
`after-*.png` ovat valitusta asettelusta: ikoni 32 px koodin edessä, otsikko ja kysymys alla koko laatan leveydellä,
kaikilla leveyksillä.

## Läpinäkyvät laatat: kaksi tasoa (opettajan pyyntö 2026-12-06)

"the cards could be transparent so that the 'blob' in the background is visible". Kuvat koko etusivusta (fi, 1280 ja
360 px, tarkkuus 2×), tehty CSS-kokeiluna A-asettelun päälle; toteutus tehdään valinnan jälkeen.

- **0,60**: `lapinakyva-60-fi-1280.png`, `lapinakyva-60-fi-360.png` (laatan tausta valkoinen 60 %, iso laatta
  `--accent-soft` 60 %).
- **0,75**: `lapinakyva-75-fi-1280.png`, `lapinakyva-75-fi-360.png` (75 %).

Reunaviiva säilyy, ei sumennusta. Kontrasti laskettuna heikoimmassa kohdassa (laatta taustan vihreän muodon #dde8d4
päällä): kysymysteksti 7,8:1 (0,60) ja 8,1:1 (0,75), koodi 8,3:1 ja 8,6:1, otsikko yli 16:1; isossa laatassa
vähintään 7,3:1. Kaikki ylittävät WCAG AA:n rajan 4,5:1.
