# TSC-kehityslogi (jaettu loki, koordinaattori)

Alkuperäinen toimeksianto: opettaja 2026-12-10 koordinaattorin chatissa ("Act as the lead development coordinator for Transatlantic Space Camp", työpaketit TSC-1…TSC-7). Tämä loki on yhteinen: työntekijät kirjaavat tänne vain koordinaattorin kautta; jonorivit ovat `docs/tyojono.md` (kohta 75).

Tila 2026-12-10 klo 22 (Suomen aikaa). Alkutilanne ennen toteutusta; kaikki toteutus odottaa opettajan hyväksyntää PR-järjestykselle.

## Nykytila (tarkistettu repositoriosta)

| Alue | Tila |
|---|---|
| Mission Control (`TSC.html`) | On: hero-kuva (ISS, NASA), pikavalikko, "What you will create", kortit, partnerit, Orlando, neljä vaihetta. Ei erillistä TSC-hero-tyyliä, ei lukuja (16 / 12 / 2) heron yhteydessä, ei kooltaan optimoitua heroa määritelty (lataus: tarkistettava). |
| Flight Plan | On: neljä vaihetta, lessonkortit; hrefit lessoneille 1 ja 3–7 yhdistetty tänään (#1256); lessonien 8, 9, 11, 12 ja uusien hrefit puuttuvat vielä (link-PR 2). Saatavuus on käsin kirjoitettua jakso.json:ssa, ei johdettu `lessons/`-kansiosta. |
| Mission Projects | On: neljä kategoriaa, 12 projektia korttina; yksi kuva (A1 habitaatti) ja yleiskuva; ei 12 omaa kuvitusta, ei vertailua/suodatinta. |
| Book Club | On: kolme kirjaa, välitavoitteet. Ristiriita: johdannossa "You read one English-language book", Book Club -sivulla "Reading the whole book is optional" (kohta 706); 60 min kotilukemista + 15 min keskustelua vs. Lesson 7:n kuuden minuutin keskustelu: tarkistettava blueprintistä. |
| Mission Log | EI erillistä sivua; Mission Log -toiminnot ovat lessoneissa. |
| Lessonit | Julkaistu (mainissa): 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12 (11/16). Työn alla: 10 (#1260), 13 (#1261), 14 (#1268). Ei aloitettu: 15, 16. Lisäksi 71.11 interaktiivinen aikajana (#1264). |
| Jakaminen (OG) | Kaikilla sivuilla yleinen Ruukkilabra-kuva (`build.py` rivi ~1921, `test_share.py`); ei TSC-kohtaista OG-kuvaa. Per-kurssi-kuva vaatii jaetun `build.py`-muutoksen. |
| Kuvien tausta | Poistettu 25 kuvan kermalaatta (#1269); uusissa kuvissa ei laattaa. |
| Testit | `test_jaksot.py`, `check_layout.py`; ei regressiotestiä lessonien saatavuudelle, navigaatiolle, puuttuville projektikuville, sisällön kielelle, OG-metatiedoille. |

## Ehdotettu PR-järjestys

Jaetut muutokset yksi kerrallaan (CLAUDE.md sääntö 3), kurssin omat sisältö-PR:t rinnakkain jaetun perustan jälkeen.

| Nro | Työpaketti | Tyyppi | Riippuvuus | Sisältö |
|---|---|---|---|---|
| J0 | (käynnissä) | TSC-own | — | Lessonit 10, 13, 14, 15, 16 ja 71.11 aikajana; kuvien tausta #1269; link-PR 2 |
| S1 | TSC-6 | jaettu | 46.1 (#1263) jälkeen | Kurssikohtainen OG-metadata (otsikko, kuvaus, kuva, alt, canonical), `build.py`, `test_share.py`; OG-kuva 1200×630 TSC:lle |
| S2 | TSC-2 | jaettu | S1 jälkeen | Yksi lähde lessonien saatavuudelle (`lessons/`-kansio + tila), Flight Plan -ratalohko (vaaka/pysty), lessonkortit, edellinen/seuraava, vaihe ja lessonnumero lessonsivuilla; regressiotestit |
| S3 | TSC-3 | jaettu | S2 jälkeen | Projektivertailu/suodatin (toimii ilman JS:ää) |
| S4 | TSC-4 | jaettu | S3 jälkeen | Mission Log -sivutuki (navigaatio, tulostettava pohja); ei tallennusta (ks. kysymys 2) |
| C1 | TSC-1 | TSC-own | S1 jälkeen | Mission Control: hero, luvut, nelikortti, kaksi työpajaa, sisältöjärjestys |
| C2 | TSC-3 | TSC-own | — | 12 projektikuvitusta (SVG, kuvat opettajalle ennen yhdistämistä), kategoriaesittelyt, 12 korttia, tarkistukset |
| C3 | TSC-4 | TSC-own | S4 jälkeen | Mission Log -sivu, 9 osiota, "Add this to your Mission Log" -rivit 16 lessoniin |
| C4 | TSC-5 | TSC-own + md | — | P0–P3-havainnot, Book Club -ristiriidan korjaus, työmääräarvio, ehdotus arviointikehykseksi (ei julkaista ennen hyväksyntää) |
| C5 | TSC-6 | TSC-own + testit | S1–S4 jälkeen | Tekninen auditointi, saavutettavuus, suorituskyky, kuvat WebP, regressiotestit |
| F | TSC-7 | arvio | kaikki yllä | Riippumaton loppuarviointi (5 persoonaa), ei yhdistämistä |

## Päätökset opettajalle

1. PR-järjestyksen hyväksyntä (yllä).
2. Mission Log: pelkkä tulostettava lista (suositus; B 355: ei tallennusta TSC:ssä) vai selaimen paikallinen suoritusmerkintä (vain tila, ei vastauksia, nollaus).
3. Uudet 12 projektikuvitusta ja OG-kuva: opettaja hyväksyy kuvat ennen yhdistämistä (sääntö: uudet kuvat).
4. Arviointikehys: vain ehdotus; ei julkaista ilman hyväksyntää.
5. Book Club: kirjan lukeminen kokonaan on vapaaehtoista (nykyinen Book Club -sivu); johdanto korjataan sen mukaan, ellei blueprintissä toisin.

## Loki

| Työpaketti | Tila | PR | Muutokset | Riippuvuudet | Katselmoinnin löydökset | Päätökset opettajalle |
|---|---|---|---|---|---|---|
| J0 | käynnissä | #1260, #1261, #1268, #1264, #1269 | Lessonit, aikajana, kuvien tausta | — | — | — |
| TSC-1…7 | odottaa hyväksyntää | — | — | yllä | — | yllä |
