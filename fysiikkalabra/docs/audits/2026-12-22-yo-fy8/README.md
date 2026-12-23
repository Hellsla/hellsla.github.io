# YO-hakemisto, FY8: rivit (työjono 47.5)

Päivä 2026-12-22. `rivit.json`: 89 riviä 28 tehtävästä; 75 rivillä on FY8:n luku, 14 on saman tehtävän muita osia (`luvut` tyhjä, jotta osapisteet summautuvat). Kaikki `luonnos`. `yo/tehtavat.json` ei ole muuttunut; koonti tehdään erikseen.

## Menetelmä

- 17 koekertaa haettiin YTL:n sivuilta (`yo/kerrat.json`), vain Osa II:n tehtävät (2–11).
- **Ensimmäinen luku:** tehtävät seulottiin otsikoiden ja avainsanojen perusteella, ja FY8-ehdokkaat luettiin. Pitkistä osista luettiin osa vain alusta. Kaikkia 170 tehtävää ei luettu kokonaan.
- **Toinen luku:** erillinen alitekijä, joka sai vain sivujen tekstit ja FY8:n lukukuvaukset eikä nähnyt ensimmäisen tulosta.
- Syksyn 2018 – kevään 2021 PDF:issä on vain hyvän vastauksen piirteet, joten näiden kertojen aiheet on päätelty niistä.
- `luvut`-listassa on vain FY8:n lukuja (sama käytäntö kuin FY6:n tarkistetuilla riveillä).
- Tarkistus: `yo_index.validate` ja `check_online` väliaikaiskopiolle, jossa nämä rivit korvaavat 28 tehtävätason riviä (285 riviä): ei virheitä.
- YTL:n tehtävä- tai pisteytystekstiä ei ole kopioitu. `nimi` on YTL:n otsikko vain koneelliseen vertailuun, kuten nytkin `tehtavat.json`:ssa.

## Täsmäys

Rivejä, joilla jompikumpi antoi FY8:n luvun: 83. **Sama lukujoukko 63 (76 %)**, sama pääluku mutta joukko eri tai osittain sama 12, vain toisella 7, vain ensimmäisellä 1. Molempien FY8-riveistä (75) pääluku täsmää 60:llä.

Lohko näyttää rivin vain sen `luvut`-listan viimeisimmässä luvussa, joten ero näkyy sivulla vain, jos viimeisin luku eroaa.

## Opettajalle jäävät erimielisyydet

E = ensimmäinen, T = toinen lukija. Numerot ovat FY8:n lukuja. "Riveissä" kertoo, mitä `rivit.json`:ssa nyt on.

| # | Rivi (kerta, osa) | E | T | Suositus, riveissä | Perustelu |
|---|---|---|---|---|---|
| 1 | 2021-03-26 11.1–11.5 aurinkopaneeli | – | 1 | ei lisätä | FY6:n rivit 11.1–11.4 on tarkistettu lukuun fy6-14 (B 394). FY8:n luvun lisääminen siirtäisi ne pois sieltä. |
| 2 | 2022-03-30 7.2 sumukammio | – | 12 (raja) | ei riviä | Tehtävän pääasia on varatun hiukkasen liike (FY7). |
| 3 | 2024-03-27 9.4 aurinkovoimala | – | 1 (raja) | ei riviä | Fotonin energia on vain yksi mahdollinen näkökulma; aihe on aurinkokennon hyötysuhde (FY6). |
| 4 | 2018-09-28 10.2 galaksi | 16 | – | T: ei lukua | Osa on ratamekaniikkaa; pimeä aine tulee kohdassa 10.3 (fy8-16). |
| 5 | 2022-03-30 8.1 | 8, 14 | 8, 10 | T: 8, 10 | Ydinreaktion yhtälö opitaan luvussa fy8-10; lääketieteen lukua ei tarvita. |
| 6 | 2022-09-22 8.1 | 8 | 8, 10 | T: 8, 10 | Sama peruste (neutronin aiheuttama reaktio). |
| 7 | 2026-09-22 8.1 | 8 | 8, 10 | T: 8, 10 | Sama peruste. |
| 8 | 2020-09-29 7.3 | 12 | 12, 13 | E: 12 | Heikennyslaki opetetaan luvussa fy8-12. |
| 9 | 2024-09-24 8.2 | 8 | 8, 15 | E: 8 | Hajoamisyhtälö riittää; standardimallia ei tarvita. |
| 10 | 2026-03-25 10.2 | 9, 12 | 12, 13 | E: 9, 12 | Taustasäteily on mukana jo luvuissa fy8-9 ja fy8-12. |

Erot, jotka eivät näy sivulla (riveissä E): joukko eri mutta viimeisin luku sama kohdissa 2019-03-15 7.1, 2020-03-26 8.1, 2023-03-24 9.3, 2024-09-24 8.1 ja 8.3 sekä 2025-03-21 8.3; lisäksi 12 riviä, joilla joukko on sama ja vain pääluku eri.

Rajatapaukset, joissa lukijat ovat samaa mieltä mutta jotka kannattaa vilkaista: 2020-03-26 10.2 (gravitaatioaallot, fy8-10), 2022-03-30 11.1 (absorptio ilmakehässä, fy8-2), 2023-09-13 7.3 (fuusioplasma, fy8-11), 2025-09-17 8.1 (aaltoluonne, fy8-4; riittäisi myös FY5 tai FY7).

## Luvut, joille ei tule rivejä

- **fy8-1, fy8-3, fy8-5, fy8-6, fy8-7, fy8-15:** yhtään riviä ei näytettäisi. fy8-1 esiintyy neljällä rivillä, mutta aina myöhemmän luvun rinnalla.
- **Alle kolme riviä:** fy8-2 (2) ja fy8-13 (2).
- Näytettäväksi päätyvät muuten: fy8-4 (5), fy8-8 (9), fy8-9 (13), fy8-10 (8), fy8-11 (10), fy8-12 (12), fy8-14 (7), fy8-16 (7). Lohko näyttää enintään 6 uusinta.

## Koontiin huomattavaa

Näissä tehtävissä on myös muiden kurssien osia, joten toisen kurssin tekijä voi antaa samoille riveille lukuja: 2018-09 t10, 2019-03 t10, 2020-03 t8 ja t10, 2022-03 t11, 2023-09 t7, 2024-03 t11, 2025-09 t8. Koonnissa `luvut` yhdistetään rivikohtaisesti. FY8:n luku on järjestyksessä viimeinen, joten yhdistetty rivi näkyy FY8:n sivulla.
