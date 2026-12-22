# YO-hakemisto, FY7: ensimmäinen ja toinen lukija (työjono 47.5)

Päivä 2026-12-22. Rivit ovat tiedostossa `rivit.json` (ensimmäisen lukijan luokitus, kaikki `luonnos`). **`yo/tehtavat.json` ei muutu tässä PR:ssä;**
koonti tehdään myöhemmin. Mitään rivejä ei merkitä `tarkistettu`-tilaan ennen opettajan päätöstä.

## Menetelmä

- Kaikki 17 koekertaa (`yo/kerrat.json`) haettiin YTL:n sivuilta ja muunnettiin tekstiksi; vain Osa II (tehtävät 2–11). Sivuja ei tallennettu repoon.
- Ensimmäinen lukija luki jokaisen tehtävän ja osatehtävän alun ja rajatapaukset pidemmin. Syksyn 2018 – kevään 2021 kerroilta on vain pisteytysohje, joten aihe on päätelty siitä.
- Toinen lukija oli erillinen alitekijä, joka ei saanut lukea ensimmäisen lukijan tuloksia, `yo/tehtavat.json`:ia eikä `docs/audits/`-kansiota.
- Aiheet ovat omin sanoin; YTL:n tehtävätekstiä tai pisteytysohjeita ei ole kopioitu.
- Tarkistus: rivit yhdistettiin `tehtavat.json`:n väliaikaiskopioon; `yo_index.py`:n `validate` ja `check_online`: 0 virhettä.

## Yhteenveto

- `rivit.json`: 107 riviä, 35 tehtävää. Niistä **88 on FY7:n rivejä** ja 19 saman tehtävän muita osia (`luvut` tyhjä), jotta pisteet täsmäävät koonnissa.
- Ensimmäinen lukija 88 FY7-riviä, toinen 106. Kaikki ensimmäisen rivit ovat myös toisen listalla; vain toisella 18.
- **Täsmäys (sama lukujen joukko): 77/88 yhteisistä = 87,5 %;** kaikista jommankumman riveistä 77/106 = 72,6 %.
- Sama pääluku: 81/88 = 92,0 %. Pelkkiä järjestyseroja ei esitetä päätettäväksi (kuten B 394:ssä).

## A. Huomio koontiin: neljä riviä, jotka ovat jo FY6:lla `tarkistettu` (haara #1703)

Lohko näyttää rivin luvussa, jossa sen viimeinen tarvittava luku on. FY7-luvun lisääminen **poistaisi rivin FY6-luvun lopusta**.

| Rivi | FY6-luvut (#1703) | FY7-ehdotus | Suositus |
|---|---|---|---|
| 2022-09 t4 4.2 | fy6-6, fy6-7 | fy7-7 (molemmat lukijat) | Älä lisää: ratkeaa FY6:n tiedoin |
| 2023-09 t11 11.2 | fy6-6 | fy7-7 (molemmat, raja) | Älä lisää |
| 2026-09 t6 6.1 | fy6-12 | fy7-2 (molemmat, raja) | Älä lisää |
| 2024-03 t6 6.3 | fy6-11 | fy7-2 (vain toinen) | Älä lisää |

`rivit.json`:ssa kolme ensimmäistä ovat mukana yhdistetyillä luvuilla ja `main`:n muilla kentillä. Koonnissa niistä otetaan korkeintaan luvut, ei koko riviä. Jos suositus hyväksytään, ne jätetään pois (85 FY7-riviä).

## B. Erimielisyydet: lukujen joukko eroaa (11 riviä)

E = ensimmäinen lukija, T = toinen.

| Rivi | E | T | Suositus | Perustelu |
|---|---|---|---|---|
| 2019-09 t6 6.3 | fy7-6, fy7-2 | fy7-6, fy7-4, fy7-2 | E: fy7-6, fy7-2 | Voimaa virtajohtimeen ei tarvitse käsitellä erikseen. |
| 2020-03 t7 7.1 | fy7-5 | fy7-5, fy7-6 | E: fy7-5 | Induktiolaki riittää; suunta ei ole kysymyksen ydin. |
| 2020-09 t10 10.1 | fy7-6, fy7-5 | fy7-6, fy7-5, fy7-3 | E: fy7-6, fy7-5 | Sähkömagneetti on vain asetelma. |
| 2020-09 t10 10.5 | fy7-1 | fy7-1, fy7-6 | T: lisää fy7-6 | Selitys nojaa renkaan induktioon. |
| 2022-09 t6 6.2 | fy7-5 | fy7-5, fy7-7 | T: lisää fy7-7 | Sama asetelma kuin kohdassa 6.1 (pyörivä silmukka). |
| 2024-03 t7 7.1 | fy7-6 | fy7-6, fy7-5 | T: lisää fy7-5 | Pyörrevirrat syntyvät vuon muutoksesta, kuten rivillä 2019-09 t6 6.2. |
| 2024-03 t11 11.1 | fy7-13 | fy7-13, fy7-14 | E: fy7-13 | Ohuen kalvon lukua ei tarvita. |
| 2025-03 t7 7.3 | fy7-9 | fy7-11, fy7-9 | Ei `tarkistettu`; myös 7.1 ja 7.2 jäävät `luonnos` | YTL:n sivulla näkyvät vain vastaukset, ei väitteitä; lukua ei voi todeta. |
| 2025-09 t11 11.1 | fy7-6, fy7-5, fy7-1 | fy7-6, fy7-5 | E: fy7-6, fy7-5, fy7-1 | Magneettinen hylkiminen kuuluu selitykseen. |
| 2025-09 t11 11.2 | fy7-1 | fy7-6, fy7-1 | E: fy7-1 | Perustuu magneetin napoihin ja aineiston tietoon; pyörrevirtoja ei tarvita. |
| 2026-09 t7 7.1 | fy7-3 | fy7-3, fy7-8 | E: fy7-3 | Siirtoteho antaa vain virran (FY6); muuntajaa tai siirtohäviöitä ei tarvita. |

## C. Vain toisen lukijan rivit (18)

Suositus: yhtään ei lisätä.

| Rivi | T:n luvut | T:n aihe | Suositus |
|---|---|---|---|
| 2018-09 t9 9.1 | fy7-7 (raja) | Vesivoimalan energiamuunnokset altaalta sähköksi | Ei: energiaketju (FY2/FY3). |
| 2019-03 t2 2.3 | fy7-9, fy7-10 (raja) | Lämpökameran näkemä ilmiö ikkunan edessä | Ei: lämmön siirtyminen (FY2). |
| 2019-03 t10 10.1 | fy7-13 (raja) | Hiukkasten muodostama raitakuvio kahden aukon takana | Ei: hiukkasten aaltoluonne on FY8:aa. |
| 2019-03 t10 10.2 | fy7-13 (raja) | Molekyylien nopeus interferenssikuviosta | Ei: vaatii FY8:n aineaallon, jota FY7:n lopussa ei ole opittu. |
| 2019-03 t11 11.2 | fy7-10 (raja) | Optisten sykemittausten toimintaperiaate | Ei: kudoksen valon absorptio ei ole FY7:n sisältöä. |
| 2019-09 t9 9.1 | fy7-7 (raja) | Tuulen energian muuttuminen sähköksi voimalassa | Ei: generaattori vain mainitaan energiaketjussa. |
| 2020-03 t11 11.3 | fy7-7 (raja) | Lämmitysvastuksen ottama virta verkkojännitteellä | Ei: FY6:n teholaskua; rivi on jo FY6:lla. |
| 2021-09 t8 8.1 | fy7-2 (raja) | Fuusiovoimalan toiminta ja polttoaineen koossapito | Ei: pääosin FY8. |
| 2022-09 t4 4.3 | fy7-7 (raja) | Kudoksen resistanssi vaihtovirralla | Ei: Ohmin laki (FY6); rivi on jo FY6:lla. |
| 2024-03 t6 6.3 | fy7-2 | Varatun pölyhiukkasen liike kondensaattorin levyjen välissä | Sisällöltään FY7 (liike sähkökentässä), mutta ks. kohta A: rivi on FY6:lla `tarkistettu`. |
| 2024-03 t11 11.4 | fy7-2 (raja) | Elektronien kiihdyttämiseen tarvittava jännite | Ei: nojaa edellisen kohdan FY8-laskuun. |
| 2024-09 t6 6.1 | fy7-2 (raja) | Leijuvan öljypisaran voimat ja levyjen merkit | Ei: tasapaino sähkökentässä (FY6). |
| 2024-09 t6 6.2 | fy7-2 (raja) | Pisaran ylimääräisten elektronien lukumäärä | Ei: tasapaino sähkökentässä (FY6). |
| 2025-09 t11 11.3 | fy7-8 (raja) | Huoneenlämpöisen suprajohtavuuden tuomat hyödyt | Ei: yleispohdintaa hyödyistä. |
| 2025-09 t11 11.4 | fy7-3 (raja) | Suprajohtavan langan materiaali- ja virtarajoitukset | Ei: materiaaliominaisuudet. |
| 2026-03 t7 7.1 | fy7-1, fy7-5 (raja) | Maan magneettikentän mittaussarjan esittäminen graafisesti | Ei: pelkkä kuvaajan piirtäminen. |
| 2026-03 t9 9.2 | fy7-9 (raja) | Laavasta poistuvan lämmön siirtymistapojen tunnistaminen | Ei: lämmön siirtymistavat (FY2). |
| 2026-09 t10 10.3 | fy7-5 (raja) | Aika tietyn energian kulumiseen jarrun vastuksessa | Ei: teho vastuksessa (FY6). |

## D. Luvut ja rivimäärät

Ensimmäisen lukijan rivit sen luvun kohdalla, jossa ne näkyisivät (ennen yllä olevia päätöksiä; lohko näyttää enintään 6 uusinta).

| Luku | Rivejä |
|---|---|
| fy7-1 Magneetit, magneettinen dipoli ja magneettikenttä | 2 |
| fy7-2 Varatun hiukkasen liike sähkö- ja magneettikentässä | 9 |
| fy7-3 Virtajohtimen ja käämin magneettikenttä | 5 |
| fy7-4 Voima virtajohtimeen: sähkömoottori ja kaiutin | 3 |
| fy7-5 Sähkömagneettinen induktio | 14 |
| fy7-6 Lenzin laki ja pyörrevirrat | 14 |
| fy7-7 Generaattori ja vaihtovirta | 8 |
| fy7-8 Muuntaja ja sähköenergian siirto | 0 |
| fy7-9 Sähkömagneettinen säteily ja mustan kappaleen spektri | 6 |
| fy7-10 Valon heijastuminen ja taittuminen | 9 |
| fy7-11 Dispersio: prisma ja sateenkaari | 0 |
| fy7-12 Kokonaisheijastuminen ja valokuitu | 1 |
| fy7-13 Valon interferenssi ja diffraktio | 11 |
| fy7-14 Ohuen kalvon interferenssi | 4 |
| fy7-15 Valon polarisaatio | 1 |
| fy7-16 Soveltava luku: langaton lataus, induktioliesi ja kuituyhteys | 1 |

**Ei rivejä:** fy7-8 (muuntaja ja sähköenergian siirto) ja fy7-11 (dispersio). Alle kolme riviä: fy7-1, fy7-12, fy7-15, fy7-16 (suunnitelman kohta 9 sallii). Rivejä ei täytetä pakolla.

## E. Rajaukset ja rajoitukset

- Pois: pelkkä sähköstatiikka ja tasavirta (FY6), mekaaninen aaltoliike (FY5, mm. 2026-09 t5), fotonit, aineaallot ja ionisoiva säteily (FY8), Doppler-siirtymä (2020-09 t11).
- Rajatapauksia, jotka molemmat lukijat ottivat mukaan: mm. röntgensäteily (2020-03 t8), lämpösäteily (2022-03 t11, 2023-03 t11 11.1), auringonpurkauksen lennätinhäiriö ja suprajohde.
- 2025-03 t7 (Valo): väitteet eivät näy YTL:n sivulla; aiheet ovat yleisluontoisia ja luku arvio. Suositus: `luonnos`, kunnes joku näkee tehtävän.
- 2020-03 t4 4.2–4.6: pisteytysohjeesta ei näe, mitä koejärjestelyssä muutetaan; aiheet ovat siksi yleisiä.
- Osa I (monivalinnat) ei kuulu pilottiin.
- Muiden kurssien tekijät voivat luokitella samoja rivejä: koonnissa `luvut` yhdistetään, riviä ei korvata.
