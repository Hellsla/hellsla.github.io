# FY5–FY8: vastausrajojen korjaukset, NYT/UUSI (2026-12-23)

Raportin [FY5-8.md](FY5-8.md) tehtäväkohtaiset korjaukset valmiina paikkoina. **Mitään ei ole viety kurssihaaroihin, ja tekstimuutokset odottavat opettajan hyväksyntää.**
Mukana on 47 tehtävää: oikea vastaus hylätään, ratkaisu pyöristää väärään suuntaan, väärä menetelmä kelpaa tai `exact` puuttuu. Paikat muuttavat fi-, en- ja fi-easy-versiot sekä `answers.py`:n.

| Kurssi | Paikka | Tarkistettu haaran versiota vasten | Oppitunnit |
|---|---|---|---|
| FY5 | `patch-fy5.diff` | `44ca4bdaa` (#1892) | fy5-1, 9, 12, 14, 16 |
| FY6 | `patch-fy6.diff` | `474fe78a8` (#1894) | fy6-4, 15 |
| FY7 | `patch-fy7.diff` | `38ca0e034` (#1897) | fy7-1, 7, 8, 10, 11, 12, 14, 16 |
| FY8 | `patch-fy8.diff` | `cbdc8c176` (#1889) | fy8-3, 5, 6, 7, 12, 15, 16 |

Käyttö kurssihaarassa repon juuressa: `git apply fysiikkalabra/docs/audits/2026-12-23-vastausrajat/patch-fy5.diff`.

**Ajettu:** `git apply --check`, `answers.py`, `lint_lesson.py`, `check_i18n.py` ja `check_latex.py` 22 oppitunnille sekä `answers_shown.py` koko sivustolle. Lintissä ei ole virheitä.
Lisäksi sivun oma tarkistin (`virhe.js`) hyväksyy kaikilla kolmella kielellä oikeat arvot ja hylkää väärät: 462 vertailua, ei poikkeamia.
**Ei ajettu:** selain- ja taittotestit. fy8-6:n fi-easy-versiossa on `check_i18n.py`-virhe (L1-tehtävän palautteesta puuttuvat $c$ ja $h$), joka on haarassa jo ilman tätä paikkaa.
**Huomaa:** muutos vanhentaa näiden 22 oppitunnin tehtäväsarjojen katselmoinnit.

Merkinnät: "tol" = `tolerance`, "exact" = `"exact": true`.

## FY5

| Tehtävä | NYT | UUSI | Miksi |
|---|---|---|---|
| fy5-1-L2-04 | "Kuinka suuri voima tarvitaan?" 231 N ≈ 2,3 · 10² N | "Kuinka suuri voima **vähintään** tarvitaan?" 2,4 · 10² N, avain 235,9 (hyväksyy myös 231 N) | 230 N ei käännä venttiiliä (raja 230,94 N) |
| fy5-1-L3-01 | kampi 45° alaviistossa, 61,9 Nm | 30°, 75,8 Nm | 45°:ssa sini ja kosini antavat saman; nyt väärä on 43,8 |
| fy5-9-L3-02 | matkustaja 80 kg, auto 1200 kg, painuma 3,0 cm; 1,4 s | kolme matkustajaa, yhteensä 240 kg, auto 800 kg, painuma 9,5 cm; 1,3 s | ilman matkustajien massaa 1,13 s (ennen 1,35 s, joka hyväksyttiin) |
| fy5-12-L3-01 | 6 kpl | exact | lukumäärä |
| fy5-14-L1-04 | jäätelöauto 15,0 m/s, 397 Hz | juna 60,0 m/s, 353 Hz | kuulijan kaava 342 Hz (ennen 396,7) |
| fy5-14-L2-01 | 259 Hz | exact | ääniraudan 262 Hz hyväksyttiin |
| fy5-14-L2-03 | autoilija 90,0 km/h, 698 Hz | junan kuljettaja 180 km/h, asema, 746 Hz | lähteen kaava 762 Hz (ennen 701,6) |
| fy5-14-L2-04 | tol 0,03 | tol 0,04 | välitulos 1,07 antaa 23,8 m/s |
| fy5-14-L2-07 | auto 30,0 m/s, opiskelijan 544 Hz, oikea 548 Hz | juna 60,0 m/s, opiskelijan 588 Hz, oikea 607 Hz | tehtävän oma väärä arvo hyväksyttiin |
| fy5-14-L3-02 | 444 Hz | exact | 436 ja 440 Hz hyväksyttiin |
| fy5-16-L3-01 | tol 0,02 | tol 0,04 | 130 % on kahden numeron oikea vastaus |

Auto vaihtui junaksi, koska kaavat eroavat vasta nopeudella, jolla auto tai jäätelöauto ei aja.

## FY6

| Tehtävä | NYT | UUSI | Miksi |
|---|---|---|---|
| fy6-4-L3-02 | 4 kertaa | exact | tarkka suhde |
| fy6-4-L3-05 | "…b-kohdan poikkeama prosentteina." | "…b-kohdan **poikkeaman itseisarvo** prosentteina." (selko: "ilman etumerkkiä") | −1,3 % hylättiin |
| fy6-15-L3-02 | kengät ja lattia 100 kΩ, 2,3 mA | 30 kΩ, 7,3 mA | ilman kehoa 7,7 mA (ennen 2,30 mA) |

## FY7

| Tehtävä | NYT | UUSI | Miksi |
|---|---|---|---|
| fy7-1-L2-02 | B_y = −5,0 µT, 50 µT | −18 µT, 53 µT | ilman B_y:tä 49,5 µT |
| fy7-1-L2-06 | työpöytä B_y = 14 µT, 71 µT | 28 µT, 75 µT | ilman B_y:tä 69,3 µT |
| fy7-7-L2-06 | tol 0,05 | tol 0,02 | jako mitatulla arvolla 2,5 % hyväksyttiin |
| fy7-8-L3-05 | tol 0,05 | tol 0,10 | ratkaisun oma vaihteluväli 49–57 kW |
| fy7-10-L2-04 | tol 0,02 | tol 0,025 | 1,5 on perusteltu asteen lukemista |
| fy7-10-L2-07 | tol 0,06 | tol 0,08 | 0,035 välitulosten pyöristyksellä |
| fy7-10-L2-09 | tol 0,04 | tol 0,02 | 35° : 1,5 = 23,3° hyväksyttiin |
| fy7-11-L3-03 | tol 0,02 | tol 0,03 | ratkaisun oma 1,7° hylättiin |
| fy7-12-L2-01 | rajakulma 82,0°, 1,46 | 75,0°, 1,42 | lähtöarvo 1,47 hyväksyttiin |
| fy7-12-L3-02 | kuori 1,460, 68 ns | kuori 1,420, 2,1 · 10² ns | väärä kaava 200 ns (ennen 66,7 ns); 210 ns kelpaa |
| fy7-12-L3-04 | 17,4° | 17,3°, avain 17,04 (hyväksyy myös 17,37°) | 17,4° ylittää rajan 17,37° |
| fy7-14-L2-05 | tol 0,04 | tol 0,045 | ratkaisun hyvät arvot 1,26 ja 1,37 hylättiin |
| fy7-14-L3-02 | pinnoitetut pinnat, 1,3 %, 90 % | vanha pinnoittamaton objektiivi, 4,3 %, 70 % | yhteenlaskettu häviö antaa 66 % (ennen 89,6 %); pinnoitteen hyöty on yhä järkevyystarkistuksessa |
| fy7-14-L3-05 | tol 0,04 | tol 0,045 | ratkaisun alaraja 11,9 µm hylättiin |
| fy7-16-L3-01 | 10 vahvistinta | exact | lukumäärä; 9,55 hyväksyttiin |

## FY8

| Tehtävä | NYT | UUSI | Miksi |
|---|---|---|---|
| fy8-3-L2-06 | 3 | exact | lukumäärä |
| fy8-3-L3-04 | 365 THz | 366 THz, avain 372,6 (hyväksyy myös 365,35) | 365 THz ei riitä (raja 365,35 THz) |
| fy8-5-L2-04 | 365 nm | 364 nm, avain 357,8 (hyväksyy myös 364,7) | 365 nm ei irrota elektronia (raja 364,70 nm) |
| fy8-5-L2-08 | 10 kpl | exact | lukumäärä |
| fy8-6-L2-05 | tol 0,03 | tol 0,02 | teoreettinen 1,91 V hyväksyttiin mitatun sijasta |
| fy8-7-L3-01 | 1,8 J | 1,9 J, avain 1,855 (hyväksyy myös 1,806) | 1,8 J ei riitä, ja 1,9 J hylättiin |
| fy8-12-L3-04 | tol 0,04 | tol 0,02 | ilman taustan vähennystä 12,3 mm |
| fy8-12-L3-05 | tol 0,03 | tol 0,02 | ilman taustan vähennystä 3,08 kBq |
| fy8-15-L1-01, L1-02, L1-03, L1-08 | 2, −1, −1, 1 | exact | kolmasosavirhe hyväksyttiin |
| fy8-15-L1-10, L2-05, L2-06, L3-03 | 7, 5, 3, −1 | exact | kokonaisluku |
| fy8-16-L1-01 | havaittu 492,4 nm, 0,013 | 511,0 nm, 0,0512 | jako havaitulla aallonpituudella 0,0487 |
| fy8-16-L3-03 | H₀ = 70, 1,3 · 10² Mpc | H₀ = 70,0, 1,30 · 10² Mpc | sama virhe 126 Mpc hyväksyttiin |

## Ei paikoissa

| Tehtävä | Syy |
|---|---|
| fy5-6-L3-01, fy5-13-L1-09, fy8-4-L3-02, fy8-6-L3-05 | tarvitsee alle 2 %:n rajan, joka ei nyt vaikuta (S2, opettajan päätös) |
| fy5-14-L2-09, fy6-4-L2-05, fy6-4-L2-06, fy8-6-L3-04 | tehtävän kysymys pitäisi vaihtaa; vakavuus pieni |
| fy5-15-L2-04 | `exact` hylkäisi laskun oman tuloksen 3,98 |
| 28 muuta raja-arvotehtävää (raportin kohta 2) | ratkaisu on oikein, mutta ruutu hyväksyy väärän pyöristyksen; paras ratkaisu on yhteinen kenttä (S3) |

Jos S3 toteutetaan, siirretyt avaimet (fy5-1-L2-04, fy7-12-L3-04, fy8-3-L3-04, fy8-5-L2-04, fy8-7-L3-01) voi palauttaa tarkoiksi raja-arvoiksi.

## Vain opettajan hyväksymät kohdat (B 851 ja B 889)

Käytä kursseihin näitä paikkoja, älä `patch-fy*.diff`-tiedostoja. Paikat on tehty viimeistelyhaarojen kärkiin 23.12. klo 15 UTC.

| Paikka | B 889 (29 kohtaa) | B 851, vielä puuttuva |
|---|---|---|
| `paikka-jatko-fy5.diff` | 5 | – (on jo haarassa) |
| `paikka-jatko-fy6.diff` | 2 | – (on jo haarassa) |
| `paikka-jatko-fy7.diff` | 9 | 6: fy7-1-L2-02, L2-06, fy7-12-L2-01, L3-02, L3-04, fy7-14-L3-02 |
| `paikka-jatko-fy8.diff` | 13 | – (on jo haarassa) |

Ajettu paikoille: `lint_lesson.py`, `check_latex.py`, `answers.py`, `answers_shown.py` ja `check_i18n.py`. Tehtäväsarjojen katselmoinnit vanhenevat.
