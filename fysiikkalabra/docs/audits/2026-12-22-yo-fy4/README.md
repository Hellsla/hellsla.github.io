# YO-hakemisto FY4: ensimmäinen ja toinen luku (työjono 47.5)

Luonnos. Mitään ei näy sivulla eikä `yo/tehtavat.json` muutu; koonti tehdään myöhemmin yhdessä PR:ssä.

## Menetelmä

- Kaikki `yo/kerrat.json`:n 17 koekertaa (2018-09-28 … 2026-09-22), tehtävät 2–11. Lähteenä YTL:n hyvän vastauksen piirteet (tekstinä).
- Ensimmäinen luku, ja erillinen toinen lukija, joka ei nähnyt ensimmäisen tulosta.
- Sääntö: rivi kuuluu FY4:ään, kun viimeinen tarvittava tieto opitaan FY4:ssä. FY5:n (momentti, ympyräliike, värähtely, jousivoima), FY6:n ja FY7:n tietoa vaativat osat jäävät pois.
- Riviin kirjataan vain viite, oma lyhyt aihe ja linkki. Tehtävätekstiä tai pisteytysohjetta ei ole kopioitu.

## `rivit.json`

104 riviä 34 tehtävästä, joista 85:llä on FY4:n luku. Loput 19 ovat samojen tehtävien muita osia (`luvut: []`, `aihe: null`), jotta osien pisteet täsmäävät tehtävän pisteisiin. **Koonnissa toisen kurssin luokittelu korvaa nämä tyhjät rivit**, ja tehtävän vanha `osa: '-'` -rivi poistetaan. Näissä tehtävissä `tehtavat.json`:ssa ei ole nyt yhtään FY6-riviä.

Tarkistus: `yo_index.validate` väliaikaisesti yhdistettyä tiedostoa vasten: 0 virhettä; varoitukset ovat puuttuvia vara-linkkejä (`kerrat.json`). `check_online`: ei virheitä eikä varoituksia.

## Täsmäys

| Vertailu | Tulos |
|---|---|
| FY4:ään kuuluminen (ensimmäinen 85, toinen 103 riviä) | 83/105 = 79 % |
| Sama näkyvä luku (`luvut`-listan viimeinen), yhteisistä | 71/83 = 86 % |
| Sama `paaluku`, yhteisistä | 70/83 = 84 % |
| Täsmälleen sama lukujoukko, yhteisistä | 49/83 = 59 % |

Rivit, joiden näkyvä luku on sama mutta lukujoukko eroaa, pidettiin ensimmäisen lukijan mukaisina; ero on lähinnä lisäluku, joka on opetusjärjestyksessä aiempi.

## Näkyvään lukuun vaikuttavat erimielisyydet

Luvut ovat `fy4-`-lukuja. **Rivit.json:ssa on suosituksen mukainen arvo.**

| Rivi | 1. lukija | 2. lukija | Suositus |
|---|---|---|---|
| 2020-03-26-t2-2.1 | 5, 13 | 13, 5, 6 | **toinen** (lepokitka, luku 6) |
| 2022-03-30-t5-5.1 | 4, 5 | 4, 5, 6 | ensimmäinen; 6, jos paino riittää viemään rivin painon lukuun |
| 2026-03-25-t4-4.1 | 2, 5 | 2, 6, 4 | ensimmäinen; sama periaate kuin yllä |
| 2022-09-22-t3-3.2 | 2, 13 | 2, 8, 13 | ensimmäinen |
| 2025-09-17-t4-4.3 | 6, 7 | 8, 6 | ensimmäinen |
| 2020-09-29-t4-4.1 | 7 | 8 | ensimmäinen |
| 2019-03-15-t4-4.1 | 1 | 1, 10 | ensimmäinen |
| 2019-03-15-t5-5.1 | 7 | 1, 8 | ensimmäinen |
| 2021-03-26-t5-5.2 | 5 | 5, 6 | ensimmäinen |
| 2021-09-15-t2-2.1 | 1 | 2 | ensimmäinen |
| 2023-03-24-t2-2.1 | 1 | 2 | ensimmäinen |
| 2024-03-27-t4-4.3 | 5, 17, 14 | 17, 5 | ensimmäinen (veden vastus, luku 14) |

## Vain toisen lukijan hyväksymät (jätetty pois)

| Rivit | Toisen luvut | Miksi pois |
|---|---|---|
| 2018-09-28-t8; 2020-09-29-t3 (3.1, 3.2); 2021-09-15-t4 (4.2, 4.3); 2024-09-24-t6 (6.1, 6.2) | 5, 6, 4 | sähkövoima (FY6) |
| 2024-03-27-t6-6.3 | 4, 2 | sähkövoima (FY6) |
| 2024-03-27-t7-7.3; 2026-09-22-t10 (10.1, 10.2) | 3, 4, 5, 6, 14 | sähkömagnetismi (FY7) |
| 2021-03-26-t9 (9.1, 9.2) | 5, 6 | momentti (FY5) |
| 2021-09-15-t5; 2024-03-27-t10-10.3; 2023-09-13-t9-9.2 | 8, 7, 4 | ympyräliike tai pyöriminen (FY5) |
| 2024-09-24-t9-9.6 | 4, 6 | värähtely (FY5) |
| 2022-03-30-t5-5.2 | 4 | jousivakio (FY5); harkittava, jos jousivoima katsotaan yläkoulun tiedoksi |
| 2019-09-26-t10-10.2 | 5, 6 | materiaaliaihe, rajatapaus |
| 2026-09-22-t6-6.2 | 9 | ionimoottori vaatii myös sähkötehon (FY6); rajatapaus |

## Vain ensimmäisen lukijan hyväksymät (pidetty)

| Rivi | Luku | Toisen perustelu | Suositus |
|---|---|---|---|
| 2023-03-24-t5-5.2 | 17 | rivi puuttui | pidä |
| 2019-03-15-t5-5.6 | 4 | värähtelyn käsite (FY5) | pidä, epävarma |

## Luvut ja rivimäärät (näkyvä luku)

| Luku | 1 | 2 | 12 | 3 | 4 | 5 | 13 | 6 | 17 | 14 | 7 | 8 | 15 | 9 | 10 | 11 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rivejä | 7 | 14 | 2 | 0 | 4 | 4 | 5 | 12 | 6 | 8 | 5 | 6 | 7 | 1 | 3 | 1 | 0 |

Luvuille fy4-3 ja fy4-16 ei tule rivejä. Sivu näyttää enintään 6 uusinta lukua kohti (B 232), joten lukujen 1, 2, 6, 14 ja 15 vanhimmat rivit eivät näy.

## Rajoitukset

- Kuvia, videoita, aineistoja ja simulaatioita ei katsottu.
- PDF-kerroilta (2018-09-28 … 2021-03-26) tehtävänanto puuttuu pääosin, joten aihe on päätelty ratkaisun piirteistä. Epävarmimmat: 2019-03-15-t5 ja 2021-03-26-t5.
