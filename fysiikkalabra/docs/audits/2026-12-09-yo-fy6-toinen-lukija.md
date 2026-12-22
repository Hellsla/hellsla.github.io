# YO-hakemisto, FY6: toinen lukija (työjono 47.3)

Päivä 2026-12-09. Riippumaton toinen lukija. Ensimmäisen lukijan rivit ovat `yo/tehtavat.json`:ssa (#1101, 220 riviä, kaikki `luonnos`).
**Mikään rivi ei muutu eikä mikään rivi merkitä `tarkistettu`-tilaan; opettaja päättää.** Tämä tiedosto vain vertaa.

## Menetelmä

1. Haettiin kaikki 17 koekertaa YTL:n sivuilta (`kerrat.json`:n linkit; HTML ja `pdftotext`) ja luettiin Osa II:n tehtävät. Syksyn 2018 – kevään 2021 kokeista on
   YTL:n sivulla vain pisteytysohje, joten aihe on päätelty siitä (sama rajoitus kuin ensimmäisellä lukijalla).
2. **Luokitus kirjoitettiin ylös ennen kuin avattiin ensimmäisen lukijan `aihe`- tai `luvut`-arvoja** (tiedostoon istunnon omaan työhakemistoon; ainoa
   riviin ennen sitä nähty arvo oli ensimmäisen rivin tyhjä `aihe`). Vasta sen jälkeen vertailu ohjelmallisesti.
3. Mitään tehtävänantoa, pisteytystä tai YTL:n tekstiä ei kopioida tähän; aiheet ovat omia sanojani.
4. Osa I:n monivalintakohdat jätettiin pois (pilotin päätös B 232–233); ne mainitaan vain lopussa.
5. `python scripts/yo_index.py check --online`: **PASS, 17 kertaa, 220 riviä (verkossa)**. Varoitukset: 14 kertaa, joilta `vara`-linkki puuttuu (tiedossa, ei virhe).

Varmuus: **V** = varma, **R** = rajatapaus (tehtävä koskee FY6:ta vain osin tai pääosin toista kurssia).

## Yhteenveto

| | Ensimmäinen lukija | Toinen lukija |
|---|---|---|
| FY6-tehtäviä | 25 | 25 + 9 uutta (yksi selvä, 2021-03 t11; muut rajatapauksia, ks. B) |
| FY6-rivejä | 68 | 81 (14 vain minun, 1 vain ensimmäisen) |

Rivit, jotka ovat molemmilla (67): **50 täsmää** (sama lukujen joukko), **12** samalla pääluvulla mutta eri sivuluvulla, **2** pääluku mukana mutta eri järjestyksessä,
**3 eri pääluvulla**. Kaikki 25 ensimmäisen lukijan tehtävää ovat myös minun listallani, ja kaikki niiden rivit ovat samoissa tehtävissä; erimielisyys on lukujen valinnassa ja kattavuudessa, ei siinä, mikä tehtävä on FY6:a.

## A. Rivit, joilla lukujen joukko eroaa (opettajan päätettäväksi)

Tunnus = `kerta` t`tehtävä` osa. E = ensimmäinen lukija (`luvut`), T = toinen lukija.

### A1. Eri pääluku (3 riviä)

| Rivi | E | T | Perustelu (toinen lukija) |
|---|---|---|---|
| 2018-09-28 t3 3.1 | fy6-2, fy6-3 | fy6-3 | Osa on vastuksen resistanssin laskeminen jännitteestä ja virrasta (Ohmin laki); mittareiden kytkentä on vain asetelma. Pääluku fy6-3, fy6-2 korkeintaan sivuluku. |
| 2025-03-21 t6 6.3 | fy6-4, fy6-3 | fy6-2, fy6-3, fy6-8 | Osa lukee mittarin virran säätövastuksen funktiona ja siitä tuntemattomat (lähdejännite, mittarin sisäinen resistanssi); mittari- ja lähdejännite-asiat, eivät rinnankytkentä. Rajatapaus: fy6-4 vs fy6-2 pääluvuksi. |
| 2025-09-17 t10 10.3 | fy6-6, fy6-15 | fy6-15 | **Ensimmäinen lukija on oikeassa, minä olin liian kapea:** osa kysyy laitteeseen siirtyvää sähköenergiaa E = UIt katkaisijan laukaisuajan yli, joten fy6-6 kuuluu mukaan. Suositus: pidä E:n rivi. |

### A2. Pääluku mukana, joukko tai järjestys eri (2 riviä)

| Rivi | E | T | Perustelu |
|---|---|---|---|
| 2019-03-15 t3 (ei osia) | fy6-13 | fy6-13, fy6-1 | Varaus virran kuvaajan alana on myös virran käsitettä (fy6-1); ensimmäisen lukijan yksi rivi riittää, fy6-1 valinnainen. |
| 2026-03-25 t6 6.4 | fy6-5, fy6-14 | fy6-5, fy6-3, fy6-14 | Resistanssi lasketaan Ohmin laista: fy6-3 mukaan. |

### A3. Sama pääluku, eri sivuluvut (12 riviä)

| Rivi | E | T | Huomio |
|---|---|---|---|
| 2018-09-28 t3 3.2 | fy6-8 | fy6-8, fy6-5 | Nollavirtamittaus sisältää Kirchhoffin jännitelain. |
| 2019-03-15 t9 9.2 | fy6-5, fy6-14 | fy6-14, fy6-5, fy6-4 | Sarjavastusten mitoitus; järjestys: ledin kuvaaja (fy6-14) ensin. |
| 2019-09-26 t3 3.1, 3.2 | fy6-5, fy6-14 | fy6-14, fy6-5 | Vain järjestys: pääluku fy6-14 (ledin kynnysjännite) vai fy6-5 (Kirchhoff). Kumpikin on perusteltavissa. |
| 2019-09-26 t3 3.3 | fy6-4, fy6-5, fy6-14 | fy6-4, fy6-14 | fy6-5 ei erikseen tarpeen. |
| 2020-03-26 t5 5.1, 5.2 | fy6-2, fy6-4, fy6-5 | fy6-4, fy6-2, fy6-5 | Vain pääluvun järjestys (shuntti = rinnankytkentä fy6-4 vs mittarit fy6-2). |
| 2020-03-26 t11 11.3 | fy6-6, fy6-7 | fy6-6, fy6-3 | fy6-7 (verkkojännite 230 V) perusteltu; fy6-3 minun lisäykseni. |
| 2020-09-29 t3 3.2 | fy6-10 | fy6-10, fy6-12 | Osa käyttää, että johdepallot ovat samassa potentiaalissa. |
| 2021-03-26 t4 4.1 | fy6-1, fy6-5 | fy6-5, fy6-1 | Vain järjestys. |
| 2021-03-26 t4 4.3 | fy6-3, fy6-4, fy6-5 | fy6-4, fy6-5, fy6-3 | Vain järjestys. |
| 2022-03-30 t4 4.3 | fy6-3, fy6-4, fy6-5 | fy6-4, fy6-3, fy6-5 | Vain järjestys. |
| 2022-09-22 t4 4.2 | fy6-6, fy6-7 | fy6-6 | fy6-7: osa kysyy huippuarvoa verkkojännitteen tehollisarvosta; hyväksyttävä. |
| 2023-09-13 t4 4.2 | fy6-1 | fy6-1, fy6-4 | Virta eri pisteissä päättyy haarautumiseen. |
| 2023-09-13 t4 4.7 | fy6-6, fy6-4 | fy6-6 | fy6-4 ei välttämätön. |
| 2024-03-27 t6 6.2 | fy6-11 | fy6-11, fy6-10 | Voima F = qE. |
| 2024-09-24 t6 6.2 | fy6-11, fy6-10 | fy6-10, fy6-11 | Vain järjestys (varauksen lukumäärä: fy6-10 vai kenttä fy6-11). |
| 2025-09-17 t6 6.2 | fy6-13 | fy6-13, fy6-11 | Levyjen siirto muuttaa kenttää. |
| 2026-03-25 t6 6.1 | fy6-2, fy6-14 | fy6-2 | Mittarien paikka on fy6-2; fy6-14 ei tarpeen. |

(Vain järjestyksen ero ei ole erimielisyys fysiikasta; opettaja voi ohittaa ne.)

### A4. Vain ensimmäisen lukijan rivi

| Rivi | E | T |
|---|---|---|
| 2026-09-22 t6 6.2 | fy6-6, fy6-1 | (jäi pois minulta) Osa kysyy ionivirran sähkötehoa ja ionien massavirtaa; **ensimmäinen lukija oikeassa**, minun olisi pitänyt ottaa rivi: sähköteho (fy6-6), virta (fy6-1). |

## B. Tehtävät ja osat, joita ensimmäinen lukija ei ottanut (T ehdottaa lisättäväksi tai harkittavaksi)

| Rivi | T | Varm. | Aihe (oma) | Suositus |
|---|---|---|---|---|
| **2021-03-26 t11 (Aurinkopaneeli) 11.1–11.4** | fy6-14 | V (11.1) / R (11.2–11.4) | aurinkokennon virta ja säteilyn intensiteetti; fotonin energia ja energia-aukko; häviöt | **Lisää rivit.** Selvin aukko: LOPS FY6:n aihe "aurinkokenno" on fy6-14:n nimessä; 11.1 on ytimessä, 11.2–11.4 osin FY8:aa (fotoni). |
| 2018-09-28 t8 (Nauhageneraattori) | fy6-10, fy6-12 | R | varatun pallon ja kuvun potentiaali, Coulombin voima | Harkitse: antaisi fy6-12:lle kolme riviä; tehtävä sekoittaa FY4:n voimakuvion. |
| 2020-03-26 t9 (Ionin ominaisvaraus) | fy6-11, fy6-12 | R | ionin kiihdytys sähkökentässä | Harkitse: pääosa magneettikenttää (FY7). |
| 2021-09-15 t3 (Lämmitysvastuksen teho) | fy6-6 | R | lämmitysvastuksen teho veden lämpenemisestä | **Ei lisätä**: fysiikka on kalorimetriaa ja P = E/t (FY3); sähköinen osa on vain nimessä. |
| 2021-09-15 t9 9.1 (Keittolevyt) | fy6-7, fy6-6 | R | keittolevyn energiatehokkuuden mittaus | **Ei lisätä** (FY3). |
| 2022-03-30 t9 9.4 (Maissipelto) | fy6-16, fy6-9 | R | sähköauton akun energian hyödyntäminen | Harkitse ainoana fy6-16-ehdokkaana, mutta pääosin FY2. |
| 2024-03-27 t9 9.4 (Aurinkovoimala) | fy6-14 | R | paneelin hyötysuhteeseen vaikuttavat seikat | Ei lisätä; muut osat ovat FY2-energiaa. |
| 2024-09-24 t7 7.2 (Sähkölukko) | fy6-4, fy6-3 | R | vastuksen jännite, kun resistanssi vaihdetaan | Ei lisätä; pääosin FY7 (induktio). |
| 2025-03-21 t3 3.4 (Hehkulamppu) | fy6-6 | R | hyötysuhteen häviölähteet | Ei lisätä; ensimmäisen lukijan 3.3 riittää. |
| 2026-09-22 t10 10.3 (Induktiojarru) | fy6-6 | R | vastuksessa kuluvan energian aika | Ei lisätä; FY7. |
| 2023-09-13 t11 11.3 (Kylmälaukku) | fy6-14 | R | Peltier-elementti, jäähdytystehoa heikentävät tekijät | Ei lisätä (FY3/lämpö). |

Ensimmäisen lukijan esittämät tarkistettavat tehtävät:

| Tehtävä | Toisen lukijan arvio |
|---|---|
| 2021-09 t3 | Ei FY6-rivi (ks. yllä, FY3). |
| 2024-03 t9 (Aurinkovoimala) | Ei FY6-rivi paitsi mahdollisesti 9.4 (fy6-14, R); 9.1–9.3 ovat energian tuotantoa (FY2). |
| 2018-09 t9 (Kissakosken voimalaitos) | Ei FY6: energia, generaattori ja vaihtojännite ovat FY2 ja FY7. |
| 2019-03 t11 (Sydämen sykkeen mittaus) | Ei FY6: sydämen jännitepiikki ja valo (FY7/FY8-sovellus). |
| 2020-09 t10 (Lentävä rengas) | Ei FY6: induktio (FY7); 10.3 mainitsee resistiivisyyden, mutta vain syynä. |
| 2020-03 t7 (Putoava sauvamagneetti) | Ei FY6: induktio (FY7). Virran kuvaaja ja varaus I–t-kuvaajan alana ovat reunaa (fy6-1), ei erillistä riviä. |
| 2022-03 t2, 2026-03 t2 (Tuulivoimala) | Ei FY6: teho ja energia (FY2); kWh-laskenta ei tee tehtävästä sähköoppia. |

Samalla tavoin ei-FY6: 2019-09 t6 (heiluri magneettikentässä), 2020-03 t8 (röntgen), 2020-09 t6 (sähkömagneetti), 2021-03 t10, 2022-09 t3, 2023-03 t7, 2023-09 t7 (plasma), 2024-03 t3 ja t8, 2025-03 t10, 2025-09 t3, t7 ja t11, 2026-03 t7, 2026-09 t7.

## C. Kattavuus luvuittain (rivejä, joissa luku on `luvut`-listassa)

| Luku | Ens. lukija | Toinen lukija | Huomio |
|---|---|---|---|
| fy6-1 | 6 | 6 | |
| fy6-2 | 7 | 8 | |
| fy6-3 | 7 | 10 | Toinen lukija lisäsi mm. resistanssin laskuja. |
| fy6-4 | 13 | 14 | |
| fy6-5 | 18 | 17 | |
| fy6-6 | 11 | 13 | |
| **fy6-7** | **2** | **1** | Aidosti ohut: kotitalouden sähköenergia näkyy YO:ssa vain sivuamalla (kWh, 230 V) tehtävissä, jotka ovat pääosin FY2/FY3. 3 riviä saavutetaan vain pakolla. |
| **fy6-8** | **1** | **2** | Lähdejännite ja sisäinen resistanssi: 2018-09 t3.2 (nollavirtamittaus) ja 2025-03 t6.3 (toinen lukija). Aidosti ohut (lähes ei YO-tehtäviä akun sisäisestä resistanssista). |
| fy6-9 | 4 | 5 | |
| fy6-10 | 9 | 11 | |
| fy6-11 | 5 | 7 | |
| **fy6-12** | **1** | **4** | Toinen lukija löytää 3 rajatapausta (2018-09 t8, 2020-03 t9, 2026-09 t6.1; lisäksi 2020-09 t3.2). Ei yhtään selvää potentiaaliosaa, joten ohut luku. |
| fy6-13 | 7 | 8 | |
| fy6-14 | 14 | 19 | Ero lähes kokonaan 2021-03 t11:stä (4 riviä): ks. B. |
| fy6-15 | 4 | 4 | |
| **fy6-16** | **0** | **1 (R)** | Ei YO-tehtäviä sähköautosta sähköoppina. Sovellettu luku; 0 riviä on ok. |

Johtopäätös kattavuudesta: ensimmäisen lukijan ohuet luvut (fy6-7, -8, -12, -16) ovat ohuita myös toisen lukijan mukaan. Niille ei kannata täyttää rivejä "pakolla" (suunnitelman kohta 7: alle kolme riviä sallitaan).

## D. Opettajalle päätettävää

1. **2021-03 t11 (Aurinkopaneeli)**: lisätäänkö rivit fy6-14:lle? (suositus: kyllä, 11.1 varma, 11.2–11.4 rajatapauksia).
2. **A1**: 2018-09 t3 3.1 (pääluku fy6-3) ja 2025-03 t6 6.3 (fy6-2 vai fy6-4) eri pääluvulla. Ensimmäisen lukijan 2025-09 t10 10.3 (fy6-6 + fy6-15) on oikea; ehdotan, että tämä säilyy.
3. **Rajatapaukset** (B, R-merkityt): halutaanko fy6-12:lle rivejä 2018-09 t8:sta ja 2020-03 t9:stä.
4. **A3**: pelkkä järjestys ei vaadi päätöstä, mutta pääluku vaikuttaa siihen, missä luvussa rivi näytetään (rakennus ottaa luvun viimeisen tarvittavan lukuasian); pääluvun valinta ledi-tehtävissä (fy6-14 vs fy6-5) on yhden tehtävän linjaus ja koskee noin 6 riviä.
5. Tämän tarkistuksen pohjalta yksikään rivi ei ole `tarkistettu`, kunnes opettaja on päättänyt A1, B ja D1.

## E. Rajoitukset

- Toinen lukija ei lukenut kaikkien 170 tehtävän osia yhtä tarkasti; tarkka osakohtainen luku tehtiin vain tehtäville, joissa sähköopin avainsanoja oli selvästi (haku sähköopin termeillä per tehtävä) tai jotka #1101 nimesi. Tehtävä, jossa sähköoppi on vain yksi lause, on voinut jäädä huomaamatta. Tätä ei voi pitää täydellisenä seulontana.
- Osa I (monivalinnat) ei kuulunut pilottiin. Sähköopin kohtia siellä on silti (esim. 2018-09 1.6–1.7, 2022-03 1.4–1.5, 2023-09 t4 on Osa II, 2024-09 1.5–1.6, 2025-03 1.6–1.7, 2026-03 1.12–1.14, 2026-09 1.7); ne tulevat mukaan, kun Osa I otetaan käyttöön.
- Syksyn 2018 – kevään 2021 luokitus perustuu pisteytysohjeeseen, ei tehtävänantoon.

## F. Rivit lisätty (koordinaattorin välittämä opettajan "joo lisätään fy6 toinen lukija", 2026-12-09)

`yo/tehtavat.json`, kaikki `luonnos`, ei `tarkistettu`; ensimmäisen lukijan 68 FY6-riviä ja 14 + 3 erimielisyyttä ovat koskemattomia (lista yllä jää opettajalle).

- **2021-03 t11 (Aurinkopaneeli)**: tehtävätason rivi korvattu viidellä osarivillä 11.1–11.5 (pisteet 3+3+5+5+4 = 20, pisteytysohjeen mukaan), `fy6-14`. Rivin vanha `ehdotus` (FY8) poistuu osarivien mukana.
- **2018-09 t8** ja **2020-03 t9**: tehtävätason riviin täytetty `aihe` ja `luvut` (fy6-10/fy6-12 ja fy6-11/fy6-12). Rajatapauksia (R), antavat fy6-12:lle kaksi lisäriviä.
- **fy6-7, fy6-8, fy6-16: ei lisätty.** Lukemani ei löytänyt tehtäviä, jotka kuuluvat sinne muuta kuin rajatapauksina (fy6-7: 2021-09 t9.1 ja kWh-sivut ovat FY3/FY2; fy6-16: 2022-03 t9.4 on FY2-energiaa; fy6-8: ainoa lisäys olisi 2025-03 t6.3, joka on jo rivi). Rivejä ei täytetä pakolla.
`check` ja `check --online`: PASS, 224 riviä; `test_yo_index.py` ALL PASS.
