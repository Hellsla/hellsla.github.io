# YO-hakemisto, FY3 (työjono 47.5): ensimmäinen ja toinen luku

Päivä 2026-12-22. Toisen lukijan raakarivit: `toinen-lukija.json`. Kaikki 17 koekertaa (`yo/kerrat.json`), vain tehtävät 2–11. Rivit: `rivit.json`. `yo/tehtavat.json` ei muutu; koonti tehdään erillisessä PR:ssä. YTL:n tehtävä- tai pisteytystekstiä ei ole tallennettu eikä mukailtu.

## Menetelmä ja rajat

- Lähde: YTL:n koesivut ja PDF:t, luettu 2026-12-22 tekstinä. Vuosien 2018–2021 PDF:ssä näkyy pääosin vain hyvän vastauksen piirteet, joten niiden luokitus perustuu niihin.
- Pitkistä tehtävistä luettiin osin vain alku ja osatehtävien otsakkeet; toiselle lukijalle pitkät rivit olivat osin lyhennettyjä. Kumpikaan luku ei siis ole joka kohdassa koko tekstin luenta.
- Toinen lukija oli erillinen alitekijä, joka ei nähnyt ensimmäisen rivejä eikä repositoriota. Ensimmäisen rivit oli kirjoitettu ennen toisen tulosta.

## Tulos

- `rivit.json`: 133 riviä 40 tehtävästä, joista 109 riviä sisältää FY3-luvun. Muut ovat samojen tehtävien muita osia (`luvut: []`), jotta pisteet summautuvat. Kaikki `luonnos`.
- Tarkistus: `yo_index.py`:n `validate` ja `check_online` väliaikaista koontia vastaan (tehtavat.json + nämä rivit): ei virheitä; `tarkistus.kone` 2026-12-22.
- Täsmäys (osarivit, joilla kumpi tahansa lukija antoi FY3-luvun): **84 / 116 = 72 %** täsmälleen samat luvut; 107 / 116 = 92 % vähintään yksi yhteinen luku. Kaikista yhteisistä osariveistä (myös tyhjistä) 103 / 130 = 79 % täsmää. Luvut lasketaan riippumattomista lukemista (ennen kohdan 2026-03 t4 lisäystä).

`rivit.json`:ssa on **ensimmäisen lukijan luvut**; alla olevia suosituksia ei ole viety riveihin. Poikkeus: 2026-03 t4 (ensimmäiseltä puuttui; toisen löytö, 4.3 tarkistettu lähteestä) on lisätty.

## Erimielisyydet: rivit, joilla lukijoiden luvut eroavat

| Kerta | Osa | Ensimmäinen | Toinen | Suositus | Peruste |
|---|---|---|---|---|---|
| 2018-09-28 | 11.1 | fy3-7, fy3-11 | fy3-11, fy3-7, fy3-12 | ensimmäinen | laite on kylmäkone, ei erillistä lämmönsiirron laskua |
| 2018-09-28 | 11.5 | fy3-7, fy3-11 | fy3-7 | toinen | tiivistyminen riittää, kiertoprosessia ei tarvita |
| 2019-03-15 | 2.2 | fy3-12 | fy3-12, fy3-8 | toinen | tiheysero selittyy lämpölaajenemisella |
| 2019-09-26 | 2.1 | fy3-13 | fy3-13, fy3-10 | ensimmäinen | fy3-13 kattaa sovituksen |
| 2019-09-26 | 2.3 | fy3-13 | fy3-13, fy3-3 | ensimmäinen | absoluuttinen nollapiste kuuluu lukuun fy3-13 |
| 2019-09-26 | 9.2 | fy3-2, fy3-15 | fy3-15 | ensimmäinen | liike-energia tarvitaan |
| 2020-03-26 | 11.1 | fy3-7 | fy3-7, fy3-4 | ensimmäinen | faasikaavion luku on fy3-7:n asiaa |
| 2020-09-29 | 2.1 | fy3-6, fy3-7 | fy3-6, fy3-7, fy3-16 | ensimmäinen | soveltavaa lukua fy3-16 ei merkitä (kuten FY6:ssa) |
| 2020-09-29 | 2.2 | fy3-5, fy3-6 | fy3-6 | toinen | fy3-5 on sivuava |
| 2020-09-29 | 2.3 | fy3-7 | fy3-7, fy3-12, fy3-16 | ensimmäinen | sivuluvut eivät ole tarpeen |
| 2022-03-30 | 11.2 | – | fy3-12 | toinen | lämpösäteily kuuluu lukuun fy3-12, kaava annetaan |
| 2022-09-22 | 10.3 | – | fy3-7 | ensimmäinen | haihtuminen on vain sivuseikka |
| 2022-09-22 | 11.1 | fy3-6, fy3-12 | fy3-12 | ensimmäinen | aineen määrä liittyy lämpökapasiteettiin |
| 2022-09-22 | 11.2 | fy3-7 | fy3-7, fy3-12 | ensimmäinen | haihtuminen on pääasia |
| 2022-09-22 | 11.3 | fy3-7, fy3-12 | fy3-14, fy3-12 | toinen | lämpötasapaino olomuodon muuttuessa on fy3-14 |
| 2023-03-24 | 3.1 | fy3-11 | fy3-5, fy3-11 | ensimmäinen | fy3-11 riittää |
| 2023-03-24 | 3.2 | fy3-7, fy3-11 | fy3-7 | toinen | olomuodon muutos riittää |
| 2023-03-24 | 3.7 | fy3-9, fy3-11 | fy3-11, fy3-10 | ensimmäinen | kuvaajan tulkinta nojaa tilanmuutoksiin (fy3-9) |
| 2024-03-27 | 3.2 | fy3-7 | fy3-6 | ensimmäinen | sulattaminen on fy3-7 |
| 2024-03-27 | 8.4 | – | fy3-15 | ensimmäinen | ympäristöhaittojen vertailu, ei FY3:n laskuja |
| 2024-09-24 | 10.1 | fy3-6, fy3-12 | fy3-6 | toinen | lämmönsiirtymistapoja ei tarvita |
| 2025-03-21 | 3.4 | fy3-12 | fy3-12, fy3-5 | ensimmäinen | lämmön karkaaminen (fy3-12) riittää |
| 2025-03-21 | 9.2 | fy3-5, fy3-12 | fy3-5, fy3-3 | ensimmäinen | jäähtyminen on lämmön siirtymistä |
| 2025-09-17 | 3.3 | fy3-11 | fy3-11, fy3-5 | ensimmäinen | fy3-11 riittää |
| 2025-09-17 | 9.1 | fy3-4, fy3-9 | fy3-4, fy3-9, fy3-1 | ensimmäinen | voimien summa on FY1/FY4-tasoa |
| 2026-03-25 | 3.4 | fy3-5, fy3-7 | fy3-7 | ensimmäinen | sisäenergia tarvitaan selitykseen |
| 2026-09-22 | 3.2 | fy3-10, fy3-11 | fy3-11, fy3-10, fy3-5 | toinen | työn ja lämmön etumerkit nojaavat I pääsääntöön |

Pääluku eroaa, vaikka luvut ovat samat: 2019-09 2.2 (ensimmäinen fy3-10, toinen fy3-13; suositus fy3-10, koska se on järjestyksessä myöhempi) ja 2021-09 9.1 (ensimmäinen fy3-15, toinen fy3-6; suositus fy3-6).

## Tehtävät, jotka vain toinen lukija otti

| Tehtävä | Toinen | Suositus |
|---|---|---|
| 2020-09 t4 (4.1, 4.2) | fy3-2 | ei rivejä: mekaniikan tehtävä |
| 2023-09 t5 (5.1, 5.2) | fy3-2, fy3-15 (5.1) | ei rivejä: pääosin mekaniikan energiaa; rajatapaus |
| 2026-03 t4 (4.3) | fy3-10 | ota mukaan (on jo `rivit.json`:ssa) |

## Yksi periaatekysymys opettajalle: energiantuotannon tehtävät (lukijat täsmäävät, mutta epävarmoja)

| Ryhmä | Rivit | Suositus |
|---|---|---|
| Vesi-, tuuli- ja bioenergia | 2018-09 t9 (9.1, 9.4), 2019-09 t9, 2022-03 t9, 2023-09 t2 (2.3) | pidä fy3-15:ssä (voivat kuulua myös FY2:een) |
| Ydinvoimala, mukana vain hyötysuhteen takia | 2019-03 t7 (7.3), 2024-03 t8 (8.1, 8.2) | jätä FY8:aan, ei FY3-lukua |

## Huomioitavaa koonnissa

- Seuraavilla tunnuksilla on jo rivi `tehtavat.json`:ssa (osin FY6-luvuin, kaikki `luonnos`): 2020-03-26-t3; 2020-03-26-t11 (11.1–11.3); 2021-03-26-t3; 2021-09-15-t3; 2022-09-22-t4 (4.1–4.3); 2023-09-13-t3; 2023-09-13-t11 (11.1–11.3); 2025-03-21-t3 (3.1–3.4). Koonnissa `luvut` pitää **yhdistää** eikä korvata. `aihe` on näillä osariveillä sama kuin nykyisessä tiedostossa, jos siellä oli sellainen.
- Muiden tehtävien tehtävätason rivi (`osa: "-"`) korvautuu osariveillä.
- Muiden kurssien (FY2, FY4, FY8) rivit voivat koskea samoja tehtäviä.

## Luvut (ensimmäisen lukijan rivit)

| Luku | Rivejä | joista pääluku | Molemmat lukijat samat luvut |
|---|---|---|---|
| fy3-1 | 0 | 0 | 0 |
| fy3-2 | 3 | 0 | 2 |
| fy3-3 | 1 | 1 | 1 |
| fy3-13 | 3 | 2 | 1 |
| fy3-4 | 4 | 1 | 3 |
| fy3-5 | 10 | 0 | 7 |
| fy3-6 | 25 | 11 | 21 |
| fy3-7 | 24 | 14 | 14 |
| fy3-14 | 3 | 3 | 3 |
| fy3-8 | 2 | 2 | 2 |
| fy3-9 | 2 | 1 | 0 |
| fy3-10 | 16 | 12 | 14 |
| fy3-11 | 26 | 25 | 19 |
| fy3-15 | 17 | 17 | 16 |
| fy3-12 | 20 | 20 | 14 |
| fy3-16 | 0 | 0 | 0 |

- **Ei rivejä:** fy3-1 (voima ja paino), fy3-16 (soveltava tunti; ei merkitty tarkoituksella).
- Alle kolme täsmäävää riviä: fy3-2, fy3-3, fy3-13, fy3-8, fy3-9 (0 täsmäävää).
