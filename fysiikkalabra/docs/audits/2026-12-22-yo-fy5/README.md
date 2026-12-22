# YO-hakemisto, FY5: ensimmäinen ja toinen luku (työjono 47.5)

Päivä 2026-12-22. `yo/tehtavat.json` ei muutu; koonti tehdään myöhemmin. Mitään tehtävä- tai pisteytystekstiä ei ole kopioitu.

## Tiedostot

- `rivit.json`: ensimmäisen lukijan rivit, samat kentät kuin `tehtavat.json`:n FY6-riveillä. 115 riviä, 33 tehtävää; 97 riviä kuuluu FY5:n lukuihin ja 18 on saman tehtävän muita osia (`luvut: []`, jotta osien pisteet täsmäävät). Kaikki `luonnos`.
- `toinen-lukija.json`: toisen lukijan 113 FY5-riviä sellaisinaan. Huom: sen `huom`-kentissä magneettikentän tehtävien kurssiksi on merkitty FY6; oikea on FY7.

Koonti: korvaa tehtävätason rivit (`osa: "-"`) samoilla `kerta`+`tehtava` -pareilla `rivit.json`:n riveillä. Näissä tehtävissä ei nyt ole muiden kurssien osarivejä eikä lukuja. Jos toinen 47.5-tekijä koskee samaa tehtävää, `luvut` yhdistetään.

## Menetelmä ja rajaukset

- Kaikki 17 koekertaa (`yo/kerrat.json`) luettu YTL:n sivuilta, vain tehtävät 2–11. Ensimmäinen lukija kävi läpi tehtävien alut ja FY5:n hakusanat ja luki ehdokkaat tarkemmin (ei jokaista tehtävää kokonaan).
- Toinen lukija oli erillinen alitekijä, joka ei nähnyt ensimmäisen tulosta.
- Syksy 2018 – kevät 2021 on luokiteltu pisteytysohjeista (PDF), koska tehtävänantoa ei ole sivulla.
- Tarkistus: `yo_index.py` `validate` ja `check_online` väliaikaisesti yhdistettyä listaa vastaan (306 riviä): 0 virhettä.

## Täsmäys

| Mittari | Riviä | Osuus |
|---|---|---|
| Molemmat ottivat rivin FY5:een (113 riviä jommallakummalla) | 97 | 86 % |
| Sama `paaluku` | 86 / 113 | 76 % |
| Sama `luvut`-joukko | 60 / 113 | 53 % |
| Yhteisistä 97 rivistä sama `paaluku` | 86 / 97 | 89 % |

Kaikki ensimmäisen lukijan FY5-rivit ovat myös toisen listalla.

## A. Eri pääluku (11 riviä, opettajalle)

E = ensimmäinen, T = toinen lukija (luvut ilman `fy5-`-alkua, lihavoitu pääluku). `rivit.json`:ssa on E:n arvo.

| Rivi | E | T | Suositus |
|---|---|---|---|
| 2019-03-15 t5 5.4 | **9** | **8** | T: voima ja jousimainen köysi, fy5-8 |
| 2019-09-26 t11 11.2 | **7** | 7, **9** | E |
| 2020-09-29 t9 9.2 | 10, **14** | 7, **10** | E: ultraääni on fy5-14 |
| 2021-03-26 t6 6.1 | 10, **17** | 7, **10** | E: aihe on järistysaallot |
| 2022-03-30 t6 6.1 | **10** | **7** | E, sivuluku 7 mukaan |
| 2022-03-30 t6 6.2 | **10** | **7** | E, sivuluku 7 mukaan |
| 2022-03-30 t6 6.7 | 10, **11** | **10** | T: taittuminen ei ole fy5-11:n sisältöä |
| 2023-03-24 t11 11.3 | 5, **6** | **5** | T: pelkät gravitaatiovoimat |
| 2023-09-13 t9 9.3 | **1** | 1, **2** | E |
| 2025-09-17 t5 5.1 | **12** | 12, **14** | E |
| 2025-09-17 t9 9.3 | 13, **14** | 10, **13** | T: seisova aalto, fy5-13 |

## B. Sama pääluku, eri sivuluvut (26 riviä)

Sivu näyttää rivin viimeisessä luvussa, joten nämä eivät vaikuta näkyvyyteen. **Suositus:** pidä E:n joukko; lisää vain 2018-09 t10 10.1–10.2 → fy5-3 ja 10.3 → fy5-3, 4, 5.

Rivit: 2018-09 t5 5.1, t10 10.1–10.3; 2019-03 t5 5.3, 5.5, 5.7; 2019-09 t5 5.1; 2020-09 t5 5.2, t9 9.1; 2021-03 t6 6.2; 2021-09 t5, t6 6.1; 2024-03 t5 5.3, t10 10.1; 2024-09 t9 9.2, 9.4, 9.6; 2025-03 t10 10.2, 10.3, 10.5, t11 11.2; 2026-03 t5 5.1–5.4.

## C. Vain toisen lukijan rivit (16, kaikki `R`)

| Rivit | T | Suositus |
|---|---|---|
| 2019-03 t5 5.1, 5.2, 5.6 (benjihyppy) | 7–8 | Ei: kuvaajan lukua ja FY4:n voimia |
| 2019-03 t11 11.1, 11.4 (sykkeen mittaus) | 7, 10 | Ei: vain sivuaa taajuutta ja pulssia |
| 2019-09 t6 6.1 (heiluri magneettikentässä) | 9 | Ei: pääaihe induktio (FY7) |
| 2020-03 t9; 2022-03 t7 7.1, 7.2; 2023-09 t7 7.1, 7.2 (hiukkasen ympyrärata magneettikentässä) | 3–4 | Ei FY5-lukuun: vaatii FY7:n voiman. FY7:n koonnissa fy5-4 voidaan lisätä sivuluvuksi |
| 2021-09 t7 7.2 (silmukan momentti) | 1 | Ei, sama peruste (FY7) |
| 2021-09 t11 11.4 (gravitaatiomittaukset) | 5 | Ei: aineistokysymys |
| 2022-03 t6 6.6 (pyyhkäisymatka) | 10 | Ei: käsite luetaan aineistosta |
| 2026-09 t4 4.1, 4.3 (lankku ja punnus) | 2 | Ei: ratkeaa FY4:n voimaehdoilla; rajatapaus |

## D. Molempien ulkopuolelle jätetyt rajatapaukset (ensimmäisen lukijan huomio)

2020-09 t4 (pitkäjousi: työ kuvaajasta, ei harmoninen voima), 2020-09 t11 11.3 (valon Dopplerin ilmiö), 2026-09 t11 (leija: voimakuvio ilman momenttia).

## Kattavuus

Kaikille luvuille fy5-1 … fy5-17 tulee vähintään yksi rivi (`rivit.json`, pääluvun mukaan):

| Luku | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rivejä | 1 | 7 | 2 | 4 | 2 | 12 | 3 | 8 | 14 | 6 | 3 | 5 | 10 | 11 | 6 | 1 | 2 |

Alle kolme: fy5-1, 3, 5, 16, 17 (suunnitelma sallii). Sivu näyttää enintään 6 uusinta lukua kohti.
