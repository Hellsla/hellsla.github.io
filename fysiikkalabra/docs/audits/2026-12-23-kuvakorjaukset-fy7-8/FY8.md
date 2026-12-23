# FY8: kuvien korjausluonnokset opettajan hyväksyttäväksi

Perustana kuvien fysiikan tarkistus 23.12.2026 (`FY7-9.md`, kohdat 8.x). Mitään ei ole julkaistu eikä hyväksytty: ei approve- tai carry-ajoja, ei PR:ää, ei CI:tä. Arkki (ennen, luonnos 1280 px, luonnos 360 px): [FY8-arkki.png](FY8-arkki.png). Kuvat on kuvattu rakennetulta suomenkieliseltä sivulta; englannin ja selkosuomen sivuja ei katsottu erikseen. "Ennen" on vanha kuva vaihdettuna samalle sivulle.

| Kohta | Kuva | Mitä muutettiin | Muutetut tiedostot |
|---|---|---|---|
| 8.2 | fy8-6 `ryhma` | Kuusi mittauspistettä siirretty (630, 605, 560, 490, 450, 405 nm) pois luettavista risteyksistä. Suora ja vastaukset ennallaan. Sama kuva näkyy myös FY9:n pankkitehtävässä. | `figures.py` |
| 8.1 | fy8-4 alkukuva | Raidat vaakasuoriksi, koska raot ovat päällekkäin. | `figures.py`, `fy8-4-hero.webp`, vaihtoteksti (fi, en, fi-easy) |
| 8.5 | fy8-12 `gm` | Elektronivyöry levenee kohti lankaa ja päättyy siihen; beetasäde ja ioni siirretty sen yläpuolelle; "vyöry"-nimiö siirtyi. | `figures.py`, `fy8-12-gm.webp`, `lesson.md` (nimiön paikka) |
| 8.7 | fy8-14 `sadehoito` | Kehon ellipsi kapeampi (rx 168 -> 130): kaikki keilat alkavat kehon ulkopuolelta ja jatkuvat sen läpi. | `figures.py`, `fy8-14-sadehoito.webp` |
| 8.4 | fy8-11 `reaktori` | Merivedelle tulo- ja menonuoli. Syöttövesiputki harmaa (toinen piiri, sama väri kuin höyryputket) ja nuoli höyrystimeen; raportin ehdottaman sinisen sävyn sijaan. "merivesi"-nimiö siirtyi alemmas. | `figures.py`, `fy8-11-reaktori.webp`, `lesson.md` (nimiön paikka) |
| 8.8 | fy8-15 alkukuva | Ihminen mittakaavaan (noin 0,11 ilmaisimen korkeudesta, noin 15 m:n ilmaisin). | `figures.py`, `fy8-15-hero.webp` |

## Vaihtotekstit

Vain 8.1 muuttaa vaihtotekstin totuutta. Muut ennallaan.

| Kieli | NYT | UUSI |
|---|---|---|
| fi | Kuvitus: hämärä laboratorio. Pöydällä on laser, jonka valoa himmennetään suodattimilla, kaksoisrakolevy ja varjostin. Valonsäde on niin heikko, että se on piirretty katkoviivana. Varjostimella on punaisia pisteitä, jotka tihentyvät pystysuoriksi raidoiksi. Pöydän vieressä ilmaisimen näytöllä näkyy laskuri. | Kuvitus: hämärä laboratorio. Pöydällä on laser, jonka valoa himmennetään suodattimilla, kaksoisrakolevy ja varjostin. Valonsäde on niin heikko, että se on piirretty katkoviivana. Varjostimella on punaisia pisteitä, jotka tihentyvät vaakasuoriksi raidoiksi. Pöydän vieressä ilmaisimen näytöllä näkyy laskuri. |
| en | Illustration: a dim laboratory. On the table are a laser, whose light is dimmed with filters, a double-slit plate and a screen. The beam of light is so weak that it is drawn as a dashed line. On the screen are red dots that become denser into vertical fringes. Next to the table, a counter shows on the screen of a detector. | Illustration: a dim laboratory. On the table are a laser, whose light is dimmed with filters, a double-slit plate and a screen. The beam of light is so weak that it is drawn as a dashed line. On the screen are red dots that become denser into horizontal fringes. Next to the table, a counter shows on the screen of a detector. |
| selkosuomi | Kuvitus: hämärä laboratorio. Pöydällä on laser, jonka valoa himmennetään suodattimilla. Pöydällä on myös kaksoisrakolevy ja varjostin. Valonsäde on niin heikko, että se on piirretty katkoviivana. Varjostimella on punaisia pisteitä. Pisteet tihentyvät pystysuoriksi raidoiksi. Pöydän vieressä on ilmaisin, ja sen näytöllä näkyy laskuri. | Kuvitus: hämärä laboratorio. Pöydällä on laser, jonka valoa himmennetään suodattimilla. Pöydällä on myös kaksoisrakolevy ja varjostin. Valonsäde on niin heikko, että se on piirretty katkoviivana. Varjostimella on punaisia pisteitä. Pisteet tihentyvät vaakasuoriksi raidoiksi. Pöydän vieressä on ilmaisin, ja sen näytöllä näkyy laskuri. |

## Opettajan päätettävät, ei muutettu

- **8.3** (fy8-7, simulaatio): kuvaaja näyttää koko kynnyskäyrän heti alussa, eli Ennuste 1:n vastauksen. `sim-spec.md` määrää käyrän. Raportin ehdotus: piirtää käyrä vain suurimpaan käytettyyn pumppaustehoon asti.
- **8.6** (fy8-12, alkukuva): säteiden pysähtyminen paperiin ja alumiiniin vihjaa Ennuste 1:n vastauksen. Ehdotus: säteet loppuvat ennen paperia (myös vaihtoteksti muuttuisi), tai vihje saa jäädä.

## Kesken ja huomioitavaa

- Pienet kohdat 8.9–8.35 eivät kuuluneet tähän työhön.
- Muutetut luvut näkyvät koontiajossa luonnoksina (draft), kunnes katselmoinnit tai hyväksyntä on kirjattu. Testejä (CI, figimage, asettelutarkistus) ei ajettu.
- Maalattujen WebP-kuvien muutokset on tehty pikseleitä muokkaamalla (uutta kuvagenerointia ei tehty). Kuvat on pakattu uudelleen häviöllisesti (laatu 92).
