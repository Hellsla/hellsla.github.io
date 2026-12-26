# AUDIT_PROGRESS: korjauslistan 272 kohdan tila

Lista: `docs/audits/2026-12-25-korjauslista/korjauslista.md` (opettaja 25.12.2026). Työtapa: `docs/audits/2026-12-25-korjauslista/README.md`.

Tilat: **korjattu** · **jo kunnossa** · **ei aihetta muutokseen** · **vaatii päätöksen**. Tekijä muuttaa vain oman osionsa rivejä. Usean kurssin kohdissa (YO, KOE, LOPS, QA) kurssin tulos kirjataan tiedostoon `docs/audits/2026-12-25-korjauslista/FYn.md`, ja koordinaattori kokoaa tilan tähän.

## Yhteenveto

272 kohtaa: **korjattu 150**, **jo kunnossa 92**, **ei aihetta muutokseen 4**, **vaatii päätöksen 26**. Kesken ei ole yhtään.

Tila ”vaatii päätöksen” sisältää myös tarkastukset, joita ei tehty kokonaan (esimerkiksi QA-03…05 ja KOE-05): rivillä sanotaan, mitä jäi tekemättä. ”Jo kunnossa” ja ”korjattu” eivät tarkoita, että kaikki sisältö olisi luettu; kattavuus on rivillä tai kurssin tiedostossa.

## FY1 (12 kohtaa; tekijä: FY1)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| FY1-01 | P1 | Suureet ja yksiköt | korjattu | fy1-2 lesson, kalvot (B 1027); audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-02 | P1 | Mittaaminen | korjattu | fy1-3 lesson, kalvot; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-03 | P1 | Mittaaminen | jo kunnossa | teoria sanoo jo karkeaksi arvioksi; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-04 | P1 | Mittaaminen | korjattu | fy1-3 lesson; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-05 | P1 | Suoran sovittaminen | korjattu | fy1-4 lesson, kalvot; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-06 | P1 | Graafinen esitys | korjattu | fy1-4 lesson; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-07 | P1 | Tasainen liike | jo kunnossa | FY4-1 selittää s ja x; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-08 | P1 | Tasainen liike, Voyager 2 | korjattu | fy1-5 lesson, kalvot; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-09 | P1 | Putoamiskiihtyvyys | korjattu | fy1-6 lesson, kalvot; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-10 | P2 | Maailmankaikkeuden mittasuhteet | korjattu | fy1-1 lesson, ydinasia/lisätieto; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-11 | P2 | Tiheys | jo kunnossa | teoria ja 7-18; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |
| FY1-12 | P2 | Oma kokeellinen tutkimus | korjattu | fy1-8 inquiry: viittaus fy1-s3:een; audits/2026-12-25-korjauslista/FY1.md | luettu, riippumaton ratkaisu |

## FY2 (11 kohtaa; tekijä: FY2)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| FY2-01 | P1 | Energialajit | korjattu | content/*/FY2/fy2-1, fy2-2: lämpö/lämpöenergia-erottelu oli jo teoriassa; poikkeavat sanamuodot korjattu | lint, check_i18n |
| FY2-02 | P0 | Energian muuntuminen, tiivistelmä | korjattu | fy2-2 (tiivistelmä, teksti, kalvot, mallivastaus), fy2-7, kortit/fy2.json (fi, en): ei enää ”joka vaiheessa” yleisenä väitteenä; myös FY2-kokeen k7 a (B 1030, B 1042) | lint, check_i18n |
| FY2-03 | P1 | Teho | korjattu | fy2-3 lesson.md, inquiry.json, kalvot.json: energian hinta ei ole koko sähkölasku | lint, check_i18n, check_latex |
| FY2-04 | P2 | Hyötysuhde | korjattu | fy2-4 lesson.md, exercises/solutions.md, kalvot.json: säteilyteho ja valovirta erotettu lyhyesti | lint, check_i18n, check_latex |
| FY2-05 | P2 | Polttoaineet ja lämpöarvo | jo kunnossa | fy2-5: teholliset lämpöarvot ja kosteus jo teoriassa ja tehtävässä (luettu) | luettu |
| FY2-06 | P2 | Energiantuotantotavat | korjattu | fy2-6 lesson.md: kapasiteettikerroin nimetty; käsitteet jo erotettu | lint, check_i18n |
| FY2-07 | P1 | Energiantuotantotavat | korjattu | fy2-6: tuonti, vienti, varastot, häviöt ja taajuus | lint, check_i18n, check_latex |
| FY2-08 | P1 | Energian siirtäminen | korjattu | fy2-7: häviöprosentin nimittäjä on verkkoon syötetty energia; tilastolähteen omaa laskutapaa ei tarkistettu (energia.fi estetty) | lint, check_i18n, check_latex |
| FY2-09 | P1 | Energiantuotanto ja ympäristö | korjattu | fy2-8 lesson.md, kalvot.json: vety hapessa → vesi, ilmassa myös typen oksideja | lint, check_i18n, check_latex |
| FY2-10 | P2 | Elinkaaripäästöt | jo kunnossa | fy2-8 ja Sovella: IPCC AR5, mediaanit, CO₂-ekv. ja biomassan rajaus sanottu; lähdettä ei luettu tänään | luettu |
| FY2-11 | P2 | Luvut 6–8 | jo kunnossa | Sovella fy2-s1 ja fy2-8 perustele-tehtävä | luettu |

## FY3 (20 kohtaa; tekijä: FY3)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| FY3-01 | P1 | Voima ja paino | jo kunnossa | fy3-1: rajaus "kun jousta ei venytetä liikaa"; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | luettu; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-02 | P1 | Työ ja energia | korjattu | fy3-2: työn merkki ja liikkeen suuntainen voima; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n, latex; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-03 | P1 | Työ ja energia | jo kunnossa | fy3-2: P=Fv:n ehto teoriassa; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | luettu; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-04 | P1 | Termodynaaminen systeemi | jo kunnossa | fy3-3 Mallin rajat; koe k6 täsmennetty; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | luettu; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-05 | P1 | Paine | korjattu | fy3-4: keskimääräinen paine; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n, latex; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-06 | P1 | Hydrostaattinen paine | korjattu | fy3-4: ρ ja g vakiot; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n, latex; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-07 | P1 | Sisäenergia | korjattu | fy3-5; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-08 | P1 | Aineen lämpeneminen | jo kunnossa | fy3-6: "olomuoto ei muutu" teoriassa, kaavassa, tiivistelmässä; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | luettu; katselmoinnit PASS (fi, en, selkosuomi) |
| FY3-09 | P1 | Olomuodon muutokset | korjattu | fy3-7 tiivistelmä; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-10 | P1 | Höyrystymislämmön määritys | korjattu | fy3-7 tiivistelmä; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-11 | P0 | Lämpölaajeneminen | korjattu | fy3-8 lesson.md ja ratkaisu, koe k1-h (3 kieltä); tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-12 | P1 | Lämpölaajeneminen | korjattu | fy3-8 lesson.md (3 kieltä); tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-13 | P1 | Boylen laki | jo kunnossa | fy3-9 teoria; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | luettu; katselmoinnit PASS (fi, en, selkosuomi) |
| FY3-14 | P1 | Ideaalikaasun tilanyhtälö | korjattu | fy3-10 tiivistelmä; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-15 | P1 | Kaasun työ ja lämpövoimakone | korjattu | fy3-11 (W ja W_k), koe k3-d; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n, practice.py; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-16 | P1 | Lämmön siirtyminen | korjattu | fy3-12; FY2-8:aa ei muutettu; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit PASS (fi, en, selkosuomi) |
| FY3-17 | P1 | Absoluuttinen nollapiste | korjattu | fy3-13 teoria ja 4-23; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n, answers.py; katselmoinnit PASS (fi, en, selkosuomi) |
| FY3-18 | P2 | Lämpötasapaino olomuodon muuttuessa | jo kunnossa | fy3-14 teoria: neljä tapausta; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | luettu; katselmoinnit FY3:n simulaatiotyön jälkeen |
| FY3-19 | P1 | Voimalaitosten hyötysuhde | korjattu | fy3-15 tiivistelmä; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit PASS (fi, en, selkosuomi) |
| FY3-20 | P1 | Soveltavat lämpöilmiöt | korjattu | fy3-16 tiivistelmä ja kalvo, koe k6-a; tiedostot: docs/audits/2026-12-25-korjauslista/FY3.md | lint, i18n; katselmoinnit PASS (fi, en, selkosuomi) |

## FY4 (24 kohtaa; tekijä: FY4)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| FY4-01 | P1 | Paikka ja nopeus | jo kunnossa | content/{fi,fi-easy,en}/FY4/fy4-1/lesson.md: kaavalaatikko on keskinopeus, ja teksti sanoo sen komponentin Δx/Δt:stä ja tasaisesta liikkeestä | luettu |
| FY4-02 | P3 | Paikka ja nopeus, robotin mittausaineisto | korjattu | content/{fi,fi-easy,en}/FY4/fy4-1/inquiry.json: loppupaikan jakaminen ajalla nimetään virheeksi | luettu |
| FY4-03 | P0 | Kiihtyvyys, tehtävä 2-22 | korjattu | content/{fi,fi-easy,en}/FY4/fy4-2/exercises/solutions.md (L3-04): väite "todellinen matka on suurempi" poistettu; 128,3 m ennallaan | laskettu |
| FY4-04 | P1 | Vuorovaikutus ja Newtonin lait | korjattu | content/{fi,fi-easy,en}/FY4/fy4-3/lesson.md: inertiaalikoordinaatisto yhdellä virkkeellä | luettu |
| FY4-05 | P1 | Newtonin toinen laki | jo kunnossa | content/fi/FY4/fy4-4/lesson.md: ehto "kun tämä voima on yhtä suuri lastatussa ja tyhjässä autossa" on jo teoriassa | luettu |
| FY4-06 | P2 | Voimakuvio | korjattu | content/{fi,fi-easy,en}/FY4/fy4-5/lesson.md: nopeus ja kiihtyvyys myös tunnuksin, ei vain värillä; kuvia ei muutettu | luettu |
| FY4-07 | P1 | Paino ja kitka | korjattu | content/{fi,fi-easy,en}/FY4/fy4-5 ja fy4-6/lesson.md: paino painopisteestä (FY5-2 käyttää jo painopistettä) | luettu |
| FY4-08 | P1 | Paino ja kitka | korjattu | content/{fi,fi-easy,en}/FY4/fy4-6/lesson.md: kokeellinen likimalli | luettu |
| FY4-09 | P1 | Mekaaninen energia | korjattu | content/{fi,fi-easy,en}/FY4/fy4-7/lesson.md: likimain vakio g, viittaus FY5:n gravitaatioon | luettu |
| FY4-10 | P1 | Energiaperiaate | korjattu | content/{fi,fi-easy,en}/FY4/fy4-8/lesson.md: paikallaan olevan pinnan tukivoima, liikkuva alusta voi tehdä työtä | luettu |
| FY4-11 | P1 | Energiaperiaate | korjattu | content/{fi,fi-easy,en}/FY4/fy4-8/lesson.md: niiden voimien työ, joiden potentiaalienergiaa ei ole mukana | luettu |
| FY4-12 | P1 | Liikemäärä ja impulssi | korjattu | content/{fi,fi-easy,en}/FY4/fy4-9/lesson.md: keskimääräinen voima, huippuvoimaa ei luvata | luettu |
| FY4-13 | P2 | Törmäykset | korjattu | content/{fi,fi-easy,en}/FY4/fy4-10/lesson.md: yksi yhtälö, kaksi tuntematonta; esimerkkiluvuilla | laskettu |
| FY4-14 | P0 | Liikenneturvallisuus | korjattu | content/{fi,fi-easy,en}/FY4/fy4-11 lesson.md, exercises (L2-10, 16-9) ja kortit/fy4.json: a_max = μ0 g | laskettu |
| FY4-15 | P0 | Kahden kappaleen liikkeet | korjattu | content/{fi,fi-easy,en}/FY4/fy4-12/lesson.md: juuri kelpaa vain, jos paikkafunktiot pätevät | luettu |
| FY4-16 | P1 | Kytketyt kappaleet | korjattu | content/{fi,fi-easy,en}/FY4/fy4-13/lesson.md: väkipyörä paikallaan | luettu |
| FY4-17 | P1 | Ilmanvastus | korjattu | content/{fi,fi-easy,en}/FY4/fy4-14/lesson.md tiivistelmä ja kortti fy4-valiaineen-vastus: nopeus ilman suhteen | luettu |
| FY4-18 | P1 | Rajanopeus | korjattu | content/{fi,fi-easy,en}/FY4/fy4-14/lesson.md: ehto noste mitätön, viittaus Nosteeseen | luettu |
| FY4-19 | P1 | Vesi- ja tuulivoima | korjattu | content/{fi,fi-easy,en}/FY4/fy4-15/lesson.md: sama virtaama ja hyötysuhde | luettu |
| FY4-20 | P1 | Soveltava tunti | korjattu | content/{fi,fi-easy,en}/FY4/fy4-16/lesson.md tiivistelmä: ehdot | luettu |
| FY4-21 | P1 | Noste | korjattu | content/{fi,fi-easy,en}/FY4/fy4-17/lesson.md: tiheys, syrjäytetty tilavuus ja g vakioita | luettu |
| FY4-22 | P1 | Noste | korjattu | content/{fi,fi-easy,en}/FY4/fy4-17/lesson.md: levosta vapautettu kappale, neutraali noste, kiihtyvyyden suunta | luettu |
| FY4-23 | P0 | Esimerkkikoe, 1c | korjattu | content/{fi,fi-easy,en}/FY4/koe/tasks.json ja solutions.md (k1 c): nopeuden muutos, ei vauriot | luettu |
| FY4-24 | P3 | Esimerkkikokeen johdanto | korjattu | content/{fi,fi-easy,en}/FY4/koe/tasks.json: toisto poistettu johdannosta (yhteinen johdantolause sanoo sen) | luettu |

## FY5 (25 kohtaa; tekijä: FY5)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| FY5-01 | P1 | Momentti | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-02 | P1 | Kappaleen tasapaino | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-03 | P1 | Kappaleen tasapaino | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-04 | P2 | Ympyrärata | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-05 | P1 | Normaalikiihtyvyys | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-06 | P1 | Normaalikiihtyvyys | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-07 | P1 | Gravitaatiovoima | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-08 | P2 | Satelliitit | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-09 | P1 | Värähtelyn suureet | ei aihetta muutokseen | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-10 | P2 | Värähtelyn suureet | vaatii päätöksen | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-11 | P1 | Jousivoima | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-12 | P1 | Jousivärähtelijä ja heiluri | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-13 | P1 | Aaltojen synty | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-14 | P1 | Aaltojen synty | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-15 | P1 | Aalto kohtaa esteen | ei aihetta muutokseen | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-16 | P1 | Interferenssi | ei aihetta muutokseen | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-17 | P1 | Interferenssi | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-18 | P1 | Seisova aalto | korjattu | teksti korjattu; putkikuvassa merkintä "ilman siirtymä", hyväksytty (B 1047, B 1067). docs/audits/2026-12-25-korjauslista/FY5.md | lint, i18n, answers, latex |
| FY5-19 | P1 | Seisova aalto | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-20 | P1 | Ääni aaltona | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-21 | P1 | Sointiväri | korjattu | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-22 | P1 | Intensiteetti | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-23 | P1 | Melu ja akustiikka | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-24 | P1 | Ultraääni ja maanjäristysaallot | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |
| FY5-25 | P1 | Tsunami | jo kunnossa | `docs/audits/2026-12-25-korjauslista/FY5.md` | lint, i18n, answers, latex |

## FY6 (29 kohtaa; tekijä: FY6)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| FY6-01 | P1 | Virtapiiri | korjattu | content/{fi,fi-easy,en}/FY6/fy6-1/lesson.md · kortit fi, en | lint, check_i18n, check_latex · concept_cards check ok |
| FY6-02 | P1 | Virtapiiri | korjattu | fy6-1 lesson.md, exit-ticket.json, kalvot.json (fi, en) · content/*/FY6/fy6-10/lesson.md: "Eristeessä elektronit eivät pääse liikkumaan vapaasti paikasta toiseen, mutta jokaisen molekyylin varaukset siirtyvät hieman: molekyyli **polarisoituu**." fy6-1:n muotoilu (toinen ryhmä) yhtenäistettävä tähän | sama · luettu |
| FY6-03 | P1 | Mittaukset virtapiirissä | korjattu | fy6-2 lesson.md, inquiry.json · kokeessa ja korteissa ei ristiriitaisia mittariväitteitä | sama · luettu |
| FY6-04 | P1 | Mittaukset virtapiirissä | korjattu | fy6-2 lesson.md (tiivistelmä); teoria erottaa jo ihanteellisen ja todellisen mittarin; turvaohje ennallaan | sama |
| FY6-05 | P1 | Resistanssi ja Ohmin laki | jo kunnossa | fy6-3 lesson.md: R = U : I on määritelmä jokaisessa pisteessä (Ominaiskäyrä-alaluku), Ohmin laki ehdolla "lämpötila pysyy samana", "Etsi virhe" erottaa tangentin; differentiaalista resistanssia ei lisätä | luettu |
| FY6-06 | P2 | Resistanssi | jo kunnossa | fy6-3 inquiry.json koe-4 (valinnainen) tutkii poikkipinta-alan vaikutusta avoimella kysymyksellä, simulaatiossa A-säädin | luettu, simulaatiota ei ajettu |
| FY6-07 | P0 | Sarjaankytkentä | korjattu | fy6-4 lesson, fy6-6 lesson, inquiry, meta, exercises, fy6-1 exercises ja inquiry. Jännite on energiaa varausyksikköä kohti (B 1030; fy6-1 B 1042). fy6-1:n luvulliset ”jokainen coulombi” -esimerkit pitävät paikkansa. | science, pedagogy ja visual PASS kaikilla kolmella kielellä; check_lesson OK |
| FY6-08 | P1 | Vastusten kytkennät, tehtävä 4-13 | korjattu | fy6-4 exercises/solutions.md (3 kieltä), L2-05 | answers.py, lint, i18n, latex, check_solutions |
| FY6-09 | P1 | Sekakytkennät | korjattu | fy6-4 lesson.md (teoria, tiivistelmä), solutions.md L2-08 (3 kieltä) | lint, i18n, latex |
| FY6-10 | P1 | Kirchhoffin lait | jo kunnossa | fy6-5 teoria, kaavalaatikko (ΔV = 0 johtimessa) ja tiivistelmä sanovat, että resistanssittoman johtimen eri kohdissa on sama potentiaali | luettu |
| FY6-11 | P1 | Kirchhoffin lait | korjattu | fy6-5/lesson.md, 3 kieltä; induktiota ei mainita | lint, i18n |
| FY6-12 | P1 | Sähköteho | korjattu | fy6-6 lesson.md, kalvot.json; fy6-7 sanoo vakiotehon teoriassa, Ydinajatuksessa ja tiivistelmässä · koe, sovella, rutiinit | lint, i18n · luettu |
| FY6-13 | P1 | Sähköteho | korjattu | fy6-6/lesson.md, 3 kieltä | lint, i18n |
| FY6-14 | P1 | Sähköenergia kotona | korjattu | fy6-7/lesson.md, 3 kieltä; fy6-6 sanoo jo, että merkitty teho on teho nimellisjännitteellä · sama | lint, i18n · sama |
| FY6-15 | P1 | Lähdejännite | jo kunnossa | content/*/FY6/fy6-8/lesson.md (Kaava: E ja Rs oletetaan vakioiksi, todellisella muuttuvat; oikosulkuvirtaa ei mitata) ja inquiry.json model; yhtään oikosulkukoetta ei ohjeisteta (haku tehtävistä, inquirysta) | haku |
| FY6-16 | P1 | Lähdejännite | korjattu | lesson.md 3 kieltä; rinnankytkennän "vain samanlaisia ja yhtä täysiä" on jo teoriassa ja kalvoissa; valmistajan ohjeista ks. kysymys | lint, i18n, latex |
| FY6-17 | P1 | Akut | korjattu | fy6-9 lesson.md 3 kieltä; kortti fy6-nimellisjannite jo "likiarvo"; valmistajan Wh-arvoa ei lisätty (ei välttämätön) | lint, i18n, latex |
| FY6-18 | P1 | Coulombin laki | korjattu | fy6-10 lesson.md (3 kieltä), kalvot.json (fi, en) | lint 0 err, i18n 0 err, LaTeX ok |
| FY6-19 | P1 | Homogeeninen sähkökenttä | korjattu | fy6-11 lesson.md (3 kieltä), kalvot.json (fi, en) | sama |
| FY6-20 | P1 | Potentiaalienergia | korjattu | fy6-12 lesson.md (3 kieltä) | sama |
| FY6-21 | P1 | Potentiaalienergia | korjattu | fy6-12 lesson.md (3 kieltä), kalvot.json (fi, en) | sama |
| FY6-22 | P1 | Kondensaattori | jo kunnossa | content/*/FY6/fy6-13/lesson.md "Levykondensaattori": ehto (pieni etäisyys, homogeeninen kenttä, ei reunoja, eriste täyttää välin) on kaavan vieressä, samoin kalvoissa ja simulaation Mallin oletuksissa. Tiivistelmään ei lisätty (B: lukiotasolla ei johda väärään soveltamiseen). | luettu |
| FY6-23 | P1 | Kondensaattorin lataus | korjattu | content/{fi,fi-easy,en}/FY6/fy6-13/lesson.md Tiivistelmä; teoriassa vastus jo mainittu | lint, i18n, latex |
| FY6-24 | P1 | Puolijohteet ja diodi | korjattu | content/*/FY6/fy6-14/lesson.md teoria ja Tiivistelmä. FY8-6-yhtenäistys kuuluu FY8:lle. | lint, i18n, latex |
| FY6-25 | P1 | Diodi, tiivistelmä | korjattu | content/*/FY6/fy6-14/lesson.md Tiivistelmä; teorian läpilyöntirajaus säilytetty | lint, i18n, latex |
| FY6-26 | P1 | Sähköturvallisuus | korjattu | fy6-15 lesson.md Kaava: moottoreissa ja elektroniikassa todellinen virta voi olla suurempi kuin P:U; fy6-16 Kaava: teho lasketaan kuten tasajännitteellä · k1 j, rutiini sulake | luettu; ei muutosta · rutiini.py check ok |
| FY6-27 | P2 | Sähköturvallisuus | vaatii päätöksen | Tukesin sivuja ei voitu lukea (HTTP 403, 2026-12-25), joten sivuja ei muutettu eikä tarkistuspäivää merkitty. Ihmisen pitää lukea lähde. | ei testattu |
| FY6-28 | P1 | Sähköauto | jo kunnossa | fy6-16 Kaava: tasainen kuorma, P = 3UI, U vaihe–nolla 230 V; 400 V -vaihtoehtokaavaa ei lisätty (ei tarvita soveltamiseen); kortti fy6-kolmivaihesahko mainitsee jo tehollisarvon ja tehokertoimen | luettu |
| FY6-29 | P1 | Sähköauto | korjattu | fy6-16 lesson.md fi, fi-easy, en (yksi lause + tiivistelmän ehto) | check_i18n |

## FY7 (25 kohtaa; tekijä: FY7)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| FY7-01 | P2 | Magneetit | jo kunnossa | fy7-1: navat erotettu johdonmukaisesti (luettu; kuvia ei katsottu selaimessa) | lint, check_solutions, check_i18n |
| FY7-02 | P1 | Varattu hiukkanen kentässä | korjattu | fy7-2 lesson.md (3 kieltä), kalvot (fi, en): magneettinen voima, levossa oleva pistemäinen varaus | lint, check_solutions, check_i18n |
| FY7-03 | P1 | Varattu hiukkanen kentässä | korjattu | ∣q∣ kaavoissa: fy7-2 inquiry, tehtävät, ratkaisut, kalvot; rutiini fy7-r-ympyrarata | lint, check_solutions, check_i18n |
| FY7-04 | P1 | Virtajohtimen magneettikenttä | korjattu | fy7-3 teoria jo kunnossa; käsitekortit (kortit/fy7.json, en) sanovat nyt "pitkä" | lint, check_solutions, check_i18n |
| FY7-05 | P1 | Voima virtajohtimeen | korjattu | fy7-4 teoria jo kunnossa; käsitekortti: suora johdin, tasainen kenttä, kulman määritelmä | lint, check_solutions, check_i18n |
| FY7-06 | P2 | Sähkömagneettinen induktio | korjattu | fy7-5: vuo Φ ja vuon tiheys B erotettu | lint, check_solutions, check_i18n |
| FY7-07 | P1 | Lenzin laki | korjattu | fy7-6: Q = mgh − ½mv² rajattu (lähtee levosta, muut häviöt pois) | lint, check_solutions, check_i18n |
| FY7-08 | P1 | Lenzin laki | korjattu | fy7-6: P = Fv:n F ja P itseisarvoina | lint, check_solutions, check_i18n |
| FY7-09 | P1 | Generaattori | korjattu | fy7-7: taajuus = pyörimistaajuus yhden napaparin mallissa, muuten p·f | lint, check_solutions, check_i18n |
| FY7-10 | P2 | Generaattori | jo kunnossa | U = U0/√2 sinimuotoiselle (tiivistelmä, koe, rutiini) | lint, check_solutions, check_i18n |
| FY7-11 | P1 | Muuntaja | korjattu | fy7-8 tiivistelmä ja kokeen k4 d: tasavirta, kytkentä- ja katkaisuhetki | lint, check_solutions, check_i18n |
| FY7-12 | P2 | Sähköenergian siirto | jo kunnossa | yksinkertaistus sanottu (FY6-16:ta ei tarkistettu) | lint, check_solutions, check_i18n |
| FY7-13 | P1 | Sähkömagneettinen säteily | korjattu | fy7-9: kohtisuoruus ja samavaiheisuus vapaasti etenevälle tasoaallolle | lint, check_solutions, check_i18n |
| FY7-14 | P1 | Sähkömagneettinen säteily | korjattu | fy7-9: röntgen- ja gamma-alueet osittain päällekkäiset | lint, check_solutions, check_i18n |
| FY7-15 | P1 | Mustan kappaleen spektri | korjattu | fy7-9: Wienin laki koskee aallonpituusspektrin huippua (FY8-16 yhteensopiva, vain luettu) | lint, check_solutions, check_i18n |
| FY7-16 | P1 | Valon taittuminen | korjattu | fy7-10: n = c : v käyttää vaihenopeutta; fy7-12: pulssin huomautus | lint, check_solutions, check_i18n |
| FY7-17 | P0 | Dispersio ja sateenkaari | korjattu | fy7-11 lesson tiivistelmä. 42 asteen ehto rajattu pääsateenkaareen tasaisella maalla (B 1030). | science, pedagogy ja visual PASS kaikilla kolmella kielellä; check_lesson OK |
| FY7-18 | P1 | Kokonaisheijastuminen ja valokuitu | korjattu | fy7-12 teoria ja kalvon muistiinpanot: t = ns/c yksinkertainen malli, ryhmänopeus ja pulssin venyminen | lint, check_solutions, check_i18n |
| FY7-19 | P1 | Interferenssi ja diffraktio | jo kunnossa | fy7-13: kohtisuora tulo ja θ määritelty kaavan yhteydessä | lint, check_solutions, check_i18n |
| FY7-20 | P1 | Hilavakio | korjattu | fy7-13 L2-10 ratkaisu: d = 1 mm : N, N viivaa/mm (3 kieltä) | lint, check_solutions, check_i18n |
| FY7-21 | P1 | Ohuen kalvon interferenssi | jo kunnossa | fy7-14: amplitudiehto, vaiheenkäännökset ja aallonpituus ilmassa sanotaan | lint, check_solutions, check_i18n |
| FY7-22 | P0 | Polarisaatio | korjattu | fy7-15 lesson, inquiry, kalvot. Äänen polarisoimattomuus rajattu ilmassa etenevään ääneen (B 1030). | science, pedagogy ja visual PASS kaikilla kolmella kielellä; check_lesson OK |
| FY7-23 | P1 | Polarisaatio | korjattu | fy7-15: läpinäkyvän aineen rajapinta (teoria, Brewsterin laki, tiivistelmä, kalvo, avainkäsite) | lint, check_solutions, check_i18n |
| FY7-24 | P1 | Induktioliesi | korjattu | fy7-16 tiivistelmä: "tavallisella induktioliedellä" | lint, check_solutions, check_i18n |
| FY7-25 | P1 | Langaton lataus | jo kunnossa | fy7-16: ferriittilevy kuvattu, simulaation oletus sanottu | lint, check_solutions, check_i18n |

## FY8 (32 kohtaa; tekijä: FY8)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| FY8-01 | P0 | Valosähköinen ilmiö, aaltomalli | korjattu | fy8-1 lesson.md: I = P/A, kohtisuora pinta-ala (fi, en, selko) | lint, i18n |
| FY8-02 | P1 | Valosähköinen ilmiö | korjattu | fy8-1 teoria, sovella s1 d: rajaus tavalliseen valoon | lint, i18n |
| FY8-03 | P1 | Valosähköinen ilmiö | korjattu | fy8-1 teoria, tehtävät, kalvot, koe k1 a: samanvärinen valo, sekunnissa | lint, i18n |
| FY8-04 | P2 | Valosähköinen ilmiö | korjattu | fy8-1: elektronivoltti määritellään ensimmäisellä käytöllä | lint, i18n |
| FY8-05 | P1 | Spektrit | korjattu | fy8-2: atomikaasu, molekyylikaasulla voi olla kaistoja | lint, i18n |
| FY8-06 | P1 | Fluoresenssi | korjattu | fy8-2: fluoresenssivalon aallonpituus yleensä pidempi | lint, i18n |
| FY8-07 | P1 | Vetyatomi | korjattu | fy8-3: fotonin energia vastaa mahdollisen siirtymän energiaeroa | lint, i18n |
| FY8-08 | P1 | Aalto-hiukkasdualismi | korjattu | fy8-4, koe k5 d: \|ψ\|² todennäköisyystiheys, eri kuin intensiteetti | lint, i18n |
| FY8-09 | P1 | Comptonin ilmiö | korjattu | fy8-4: elektroni mallissa aluksi levossa | lint, i18n |
| FY8-10 | P1 | Fotonien lukumäärä | korjattu | fy8-4: sama taajuus ja keskimääräinen teho | lint, i18n |
| FY8-11 | P1 | Aaltomekaaninen atomimalli | jo kunnossa | fy8-5: solmuja yhteensä n − 1 | luettu |
| FY8-12 | P1 | LED ja Planckin vakio | korjattu | fy8-6, koe k2 d: kynnys ei ole tarkka raja | lint, i18n |
| FY8-13 | P2 | Planckin vakion mittaaminen | jo kunnossa | fy8-6 teoria: likimääräisyys ja poikkeamat mainittu | luettu |
| FY8-14 | P1 | Laser | korjattu | fy8-7, koe k1 f, kortti: polarisaatio; fotonin vaiheen kopiointi pois | lint, i18n |
| FY8-15 | P1 | Populaatioinversio | korjattu | fy8-7: ehto rajattu luvun malliin | lint, i18n |
| FY8-16 | P2 | Atomiydin | jo kunnossa | fy8-8 teoria: energian jako ja kvantittuneet tasot | luettu |
| FY8-17 | P1 | Hajoamislaki | korjattu | fy8-9, koe k3 b, kortti: keskimäärin puolet | lint, i18n |
| FY8-18 | P1 | Hajoamislaki | korjattu | fy8-9, rutiini, kortti: todennäköisyys aikayksikköä kohti | lint, i18n |
| FY8-19 | P0 | Hajoamislaki, tehtävä 9-25 | korjattu | fy8-9 tehtävä 9-25: jäljelle jäävät osuudet kerrotaan (fi, en, selko) | lint, i18n, latex |
| FY8-20 | P1 | Hajoamislaki, tehtävä 9-16 | korjattu | fy8-9 tehtävä 9-16: keskihajonta √N, N ± √N | check_solutions |
| FY8-21 | P1 | Massavaje ja sidosenergia | jo kunnossa | fy8-10 teoria erottaa atomi- ja ydinmassat | luettu |
| FY8-22 | P1 | Fissio ja fuusio | korjattu | fy8-10, fy8-11: nikkeli-62 suurin, rauta-56 lähellä (tekstit ja tekstivastineet) | lint, i18n |
| FY8-23 | P1 | Ionisoiva säteily | korjattu | fy8-12: väite koskee yksittäistä fotonia | lint, i18n |
| FY8-24 | P1 | Vaimenemislaki | korjattu | fy8-12, kortit: kapea keila, aine ja fotonien energia | lint, i18n |
| FY8-25 | P1 | Säteilyannos | korjattu | fy8-13: 1 Gy -lause (B 1084; fi, en, selko) | lint, i18n |
| FY8-26 | P1 | Säteilyannos | korjattu | koe k6, sovella s3 d, kortti: pieni lähde, ei vaimennusta; fy8-13 teoria jo kunnossa | luettu |
| FY8-27 | P1 | Säteily lääketieteessä, PET | korjattu | fy8-14: havaintolinja ja laskennallinen rekonstruktio | lint, i18n |
| FY8-28 | P1 | Säteily lääketieteessä | korjattu | fy8-14: potilaan annos tiivistelmään (B 1084; fi, en, selko) | lint, i18n |
| FY8-29 | P1 | Standardimalli | korjattu | fy8-15: valenssikvarkit, gluonit ja merikvarkit | lint, i18n |
| FY8-30 | P1 | Standardimalli | korjattu | fy8-15: gravitaatio ei kuulu standardimalliin, gravitoni hypoteettinen | lint, i18n |
| FY8-31 | P1 | Maailmankaikkeuden kehitys | korjattu | fy8-16: tavallisen (baryonisen) aineen massasta | lint, i18n |
| FY8-32 | P1 | Kosminen taustasäteily | ei aihetta muutokseen | fy8-16: b/2,725 K = 1,06 mm, ei ristiriitaa | laskettu |

## PED (18 kohtaa; tekijä: J1)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| PED-01 | – | Jokaiselle oppitunnille 2–4 konkreettista, opiskelijalle ymmärrettävää oppimistavoitetta, … | jo kunnossa | `content/fi/*/*/inquiry.json` `learn`: 112 luvussa 3 tavoitetta, 2 luvussa 2; muoto tarkistetaan (`objectives.py`). Todennettavuutta tehtävillä ei ole käyty luku kerrallaan. | objectives.py |
| PED-02 | – | Liitä ydintehtävät vähintään yhteen oppimistavoitteeseen. Tee kytkentä ylläpidettävästi … | vaatii päätöksen | Tehtävällä ei ole kenttää, joka kytkisi sen tavoitteeseen. Ehdotus: valinnainen `goals: [1]` ydintehtäviin (tasot 1–2, 2 091 kpl) ja tarkistus, että jokaisella tavoitteella on tehtävä; iso käsityö, ei näkyvää muutosta. Päätös: tehdäänkö. |  |
| PED-03 | – | Arvioi ydinpolun työmäärä. Opiskelijan ja opettajan on voitava valita esimerkiksi 75 … | vaatii päätöksen | Oppitunnilla ei ole työmääräarviota (minuutteja on vain FY9:n valmentajassa ja kokeissa). Ehdotus: build laskee arvion (teorian sanamäärä, tehtävät tasoittain) ja näyttää sen opettajan sivulla/vihkossa; uusi käyttöliittymäteksti vaatii luvan. |  |
| PED-04 | – | Erota syventävät osiot ydinteoriasta ja ydintehtävistä johdonmukaisesti. Säilytä hyvä … | jo kunnossa | Ydintehtävä-merkki ja tasot Perus/Soveltava, muut tehtävät suljetuissa tasolaatikoissa, Syventävä tehtävä -merkki, Lisää tutkittavaa (`scripts/build.py exercise_html`). | test_inquiry.py |
| PED-05 | – | Täydennä numeerisesti painottuvia ydintehtäväpolkuja tarkoituksenmukaisilla … | jo kunnossa | Jokaisen 114 luvun tasojen 1–2 tehtävissä on vähintään yksi ei-numeerinen tai perustelua pyytävä (408/2 091). Tasapainoa ei ole arvioitu luvuittain. | laskettu skriptillä 2026-12-25 |
| PED-06 | – | Kohdenna Ennusta-osio tunnettuja virhekäsityksiä ja tutkimuskysymyksiä käsitteleviin … | jo kunnossa | Ennusta näyttää yhden ennusteen, muut suljetussa laatikossa; mikään ei ole pakollinen (vain sitoutuminen ennen palautetta). | test_inquiry.py |
| PED-07 | – | Ennusteen jälkeen opiskelija voi selittää, mikä havainto muutti tai vahvisti alkuperäistä … | jo kunnossa | Ennuste näkyy kokeen kohdalla (`templates/inquiry.js` 5b) ja Palaa ennusteisiisi -laatikossa, jossa kysytään muuttaako ennustetta ja otetaan oma teksti (kohta 6). | test_inquiry.py |
| PED-08 | – | Oppitunnin lopun Testaa ja arvioi -osion kysymykset vastaavat alun oppimistavoitteita. | vaatii päätöksen | Kaksi lukukierrosta (FY1–FY8, suomeksi) vertasi lopun kysymyksiä tavoitteisiin. Puutteisiin on valmiit kysymysehdotukset kurssien FYn.md-tiedostoissa; uudet kysymykset ovat uusia tehtäviä. | luettu |
| PED-09 | – | Anna tarvittaessa tavoitekohtainen tehtäväsuositus opiskelijalle, joka tarvitsee vielä … | vaatii päätöksen | Kirjoitetun vastauksen puuttuvat kriteerit ja harjoittelupaikka näytetään (`templates/inquiry.js`), mutta tavoitekohtaista suositusta ei ole (vain FY9:n valmentaja). Riippuu PED-02:sta. |  |
| PED-10 | – | Opettajalle näkyvä ydinpolku, valinnaiset harjoitukset ja realistinen työmääräarvio. | vaatii päätöksen | Ydinpolku näkyy merkeistä (PED-04); opettajan työmääräarvio puuttuu (PED-03). |  |
| PED-11 | – | Erota tehtävä avattu, vastaus tarkistettu, oma ratkaisu tehty ja numeerisesti oikein. … | jo kunnossa | Erilliset tiedot: `ruukkilabra:avattu`, `tarkistettu`, `ratkaistu` (oma ratkaisu) ja `tehty` (annetut: vain tallennetulla ratkaisulla) (`templates/tehty.js`, `lesson.js`). Huom: ilman annettuja tehtäviä moduulin laskuri lukee tehdyksi myös tehtävän, jonka kaikki Tarkista-kohdat on kokeiltu (dokumentoitu, opettajan päätös). | test_tehty.py, test_edistyminen.py |
| PED-12 | – | Älä päättele kokonaisen oppimistavoitteen hallintaa yhdestä oikeasta lukuarvosta. Nimeä … | jo kunnossa | Laskurit sanovat 'tehtävää tehty' ja 'Oma eteneminen', eivät osaamista; itsearviointi on erillinen (`ruukkilabra:itsearvio`). FY9:n valmentaja ei anna Vahva-tilaa pelkästä itsearvioinnista. | lang/fi.json progress_* |
| PED-13 | – | Valikoituihin vaativiin tehtäviin kriteeriperustainen itsearviointi: periaate, yhtälö, … | jo kunnossa | Sovella- ja koetehtävillä pisterubriikki ja rastit (`omaarvio.js`), kirjoitetuilla tehtävillä kriteerilista. | test_rasti.py, test_practice.py |
| PED-14 | – | Monivalintojen väärien vaihtoehtojen palaute selittää virhekäsityksen eikä pelkästään … | jo kunnossa | Oppituntien ja tehtäväpankin kaikilla 3 007 väärällä vaihtoehdolla on oma palaute; palautteiden laatua ei luettu. | laskettu skriptillä 2026-12-25 |
| PED-15 | – | Asteittain tarkentuvat vihjeet valikoituihin laskutehtäviin: periaate, lähtöyhtälö, … | vaatii päätöksen | Vihjeitä on 59/2 264 numeerisessa tehtävässä (siirtotehtävissä on), virhepalautteita 858:ssa. Lisääminen on sisältötyötä ja työjonon 86.10 luonnos-PR:t (#1831, #1836, #2112–#2113) ovat jo auki. Ei lisätty tässä. |  |
| PED-16 | – | Älä paljasta lopullista vastausta automaattisesti liian aikaisin. Malliratkaisun ja … | jo kunnossa | Vastaus ja ratkaisu ovat suljettuina napin takana; numeerinen tehtävä lukittu kunnes yksi yritys (Yritä ensin). | test_inquiry.py |
| PED-17 | – | Hyväksy perustellut vaihtoehtoiset numeeriset tulokset aineisto- ja kuvaajatehtävissä. … | jo kunnossa | ±2 % tai puoli yksikköä, yksikön muunnos luetaan, kuvaajatehtävissä väljempi toleranssi (`templates/virhe.js`, `answers_shown.py`). Näkyvä 'hyväksytään noin ±4 %' kertoo opiskelijalle lukeman sallitun vaihtelun ja jää (koordinaattori 2026-12-25). | test_virhe.py, answers_shown.py |
| PED-18 | – | Ohjaa vertaamaan omaa ratkaisuprosessia malliratkaisuun, ei vain lopputulosta. Lyhyissä … | jo kunnossa | Jokaisessa tehtävässä vaiheistettu malliratkaisu (`check_solutions.py`), kirjoitetuissa kriteerit; FY9:ssä lisäksi 'Mikä vaihe oli vaikein'. Lyhyiden rutiinien pituutta ei muutettu. | check_solutions.py |

## SIM (10 kohtaa; tekijä: J2)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| SIM-01 | – | Tarkista kunkin simulaation fysikaalinen laskentamalli, suureet, yksiköt, etumerkit ja … | korjattu | `docs/audits/2026-12-25-korjauslista/selain.md`: 6 vikaa korjattu; katselmoinnit puuttuvat | ks. selain.md |
| SIM-02 | – | Kerro mallin olennaiset oletukset opiskelijalle, jos ne vaikuttavat tulkintaan. | vaatii päätöksen | `docs/audits/2026-12-25-korjauslista/selain.md`: fy4-14, fy5-12, fy6-12, fy7-8 | ks. selain.md |
| SIM-03 | – | Erota oikea mittausaineisto, muokattu mittausaineisto, simuloitu aineisto ja … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: otos fy1-3, fy1-4, fy5-7, fy8-16 | ks. selain.md |
| SIM-04 | – | Valikoituihin simulaatioihin avoin tutkimus, jossa opiskelija muuttaa itse muuttujia, … | vaatii päätöksen | `docs/audits/2026-12-25-korjauslista/selain.md`: 237 ohjattua koetta; avoin muuttujan valinta puuttuu | ks. selain.md |
| SIM-05 | – | Mahdollista tarkoituksenmukainen aineiston kopiointi/lataaminen CSV- tai … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: Kopioi taulukko joka koetaulukossa | ks. selain.md |
| SIM-06 | – | Varmista, ettei simulaatiotehtävä jää lukuarvojen kopioimiseksi. Opiskelija tulkitsee … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: ennuste ja oma johtopäätös tai tulkinta joka sivulla | ks. selain.md |
| SIM-07 | – | Nosta näkyviin todellisia kokeellisia tutkimuksia simulaatioiden rinnalla. Simulaatio ei … | vaatii päätöksen | `docs/audits/2026-12-25-korjauslista/selain.md`: linkki FY10-tutkimukseen vain fy5-8 ja fy6-8 | ks. selain.md |
| SIM-08 | – | Testaa simulaatioiden ääriarvot, nollatilanteet, rajatilat, reset, yksiköt, mahdolliset … | korjattu | `docs/audits/2026-12-25-korjauslista/selain.md`: 97 sivun ajo | ks. selain.md |
| SIM-09 | – | Testaa kosketusnäyttö ja näppäimistö. Jos hiiren raahaus on ainoa tapa toimia, lisää … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: näppäimistö ja kosketus; ei oikealla laitteella | ks. selain.md |
| SIM-10 | – | Testaa, että kuvaajat, asteikot, suureet, yksiköt ja tulokset pysyvät johdonmukaisina … | korjattu | `docs/audits/2026-12-25-korjauslista/selain.md`: fy5-6, fy8-5 | ks. selain.md |

## YO (10 kohtaa; tekijä: kurssit)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| YO-01 | – | Symbolinen ratkaiseminen, kun se on tarkoituksenmukaista; ratkaise kysytty suure ennen … | jo kunnossa | Kokeissa ja Sovellassa suure ratkaistaan ennen sijoitusta. Lukujen harjoitustehtäviä luettiin vain otoksina (FY4–FY7). FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |
| YO-02 | – | Yksikölliset sijoitukset, näkyvät yksikkömuunnokset, oikeat lopputuloksen yksiköt ja … | korjattu | Yksikkö- ja pyöristyspuutteet korjattu (FY3 k4 d ja k7 a, FY6 k3, B 1027–1028). Avoinna pieni: FY1:n kokeen 6 d sijoituksesta puuttuu yksikkö. Ei käyty joka ratkaisua läpi. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu, check_latex |
| YO-03 | – | Opiskelija tuottaa itse kuvaajan annetusta aineistosta, käyttää akseleilla suureita … | jo kunnossa | Kokeissa ja Sovellassa opiskelija piirtää kuvaajan itse aineistosta (FY1–FY7; FY2 vain kokeen k4 a). FY8:n lukujen tehtäviä ei luokiteltu. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |
| YO-04 | – | Malli ja sovitustapa perustellaan fysikaalisesti, ei pelkän sovituksen hyvyyden … | jo kunnossa | Sovitustehtävissä malli perustellaan ja kertoimet tulkitaan (FY3–FY7). FY2:n kokeessa ja Sovellassa ei ole sovitusta. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |
| YO-05 | – | Voimakuvio tuotetaan itsenäisesti; tarkista kohdekappale, voimien aiheuttajat, suunnat, … | vaatii päätöksen | FY5:ssä voimakuvio tuotetaan itse (k2, k3, s1) ja FY4:n Sovellassa; FY6:n ja FY7:n kokeissa sitä ei vaadita. Päätös: lisätäänkö piirtämistehtävä. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |
| YO-06 | – | Johtopäätös perustellaan fysiikan lailla, mallilla tai aineistolla, ei vain … | jo kunnossa | Johtopäätöskriteerit nojaavat lakiin, malliin tai aineistoon (kokeet ja Sovella). Otos, ei joka tehtävää. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |
| YO-07 | – | Mittausepävarmuus ja tuloksen luotettavuus arvioidaan suhteessa menetelmään. | jo kunnossa | Epävarmuus arvioidaan jokaisen tarkastetun kurssin kokeessa tai Sovellassa. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |
| YO-08 | – | Monivaiheiset tehtävät, joissa opiskelija valitsee ratkaisuperiaatteen ilman valmiiksi … | jo kunnossa | Monivaiheisia tehtäviä ilman annettua kaavaa on kokeissa ja Sovellassa. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |
| YO-09 | – | Yhdistäviä tehtäviä (esimerkiksi mekaniikka, sähkö ja energia) valikoidusti erityisesti … | jo kunnossa | Moduulin sisäistä yhdistämistä on (FY3, FY4, FY6, FY7). Moduulien rajat ylittävää kertaustehtävää ei ole (FY2, FY5); sellainen olisi uusi tehtävä. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |
| YO-10 | – | Tehtäviä, joissa arvioidaan mallia, oletuksia, väitteitä, mittauksia ja johtopäätöksiä … | jo kunnossa | Mallin, oletusten ja väitteiden arviointia on kokeissa ja Sovellassa. YTL:n tehtäviin ei verrattu. FY1–FY8.md (osio YO, KOE, LOPS, QA). FY8:aa ei arvioitu tästä näkökulmasta kohta kohdalta. | luettu |

## KOE (10 kohtaa; tekijä: kurssit)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| KOE-01 | – | Tee jokaisen olemassa olevan esimerkkikokeen tehtävä- ja tavoitekohtainen … | vaatii päätöksen | Kattavuus tarkastettu. Aukkoja: FY1 (mittasuhteet, tiedonhankinta, koesuunnittelu), FY4 (johdannon rajaus, korjattu; laajuus avoin), FY7 (Snell ja käämi), FY8 (kosmologia, dualismi). Uudet koekohdat vaativat päätöksen. FY1–FY8.md (osio YO, KOE, LOPS, QA) | luettu |
| KOE-02 | – | Ratkaise kaikki kokeiden laskut riippumattomasti. Vertaa tulokset tehtäväpankin … | jo kunnossa | Kokeiden numeeriset kohdat laskettu riippumattomasti ja verrattu (FY1–FY8); ei eroja vastausarvoissa. FY1–FY8.md (osio YO, KOE, LOPS, QA) | laskettu, practice.py check |
| KOE-03 | – | Tehtävänanto, maksimipisteet, valintarakenne, malliratkaisu ja osapisteytys vastaavat … | korjattu | FY2:n k6:n ristiriita poistettu; muissa pisteet, valintarakenne ja rastit täsmäävät (70 p). FY1–FY8.md (osio YO, KOE, LOPS, QA) | practice.py check |
| KOE-04 | – | Hyväksy vaihtoehtoiset oikeat ratkaisumenetelmät ja perustellut kuvaajatulkinnat. | korjattu | ”Hyväksytään myös” -kohdat ovat kokeissa; FY6 k3:een lisätty vaihtoehtoiset tarkkuudet. FY1:ssä vain tehtävä 3 luettelee vaihtoehdot (pieni). Muita menetelmiä ei haettu kattavasti. FY1–FY8.md (osio YO, KOE, LOPS, QA) | luettu |
| KOE-05 | – | Tarkista kuvat, kuvaajat, aineistot ja yksiköt fysikaalisesti ja visuaalisesti. | vaatii päätöksen | Osittain tarkastettu: FY2, FY3, FY5 ja FY8 kuvina (FY5 ja FY8 ilman KaTeXia tai selainta); FY4:n kokeen kuvia ei katsottu, FY6 osin, FY7 vain lähteestä. Päätös: tehdäänkö selainkierros kaikille kokeille. FY1–FY8.md (osio YO, KOE, LOPS, QA) | osittain katsottu |
| KOE-06 | – | Älä vaadi piileviä tai epäselviä oletuksia; kerro tarvittavat lähtötiedot. | korjattu | Puuttuneet lähtötiedot lisätty (FY1 k7, FY6 k1 j ja k7 d, FY8 k6). FY1–FY8.md (osio YO, KOE, LOPS, QA) | laskettu, luettu |
| KOE-07 | – | Arvioi työmäärä suhteessa kokeen suoritusaikaan. Älä väitä tehtävien vastaavan suoraan … | vaatii päätöksen | 120 min / 70 p, sivut eivät väitä YTL-vastaavuutta. Työmäärää ei testattu opiskelijoilla; FY6:ssa kysymys opettajalle. FY1–FY8.md (osio YO, KOE, LOPS, QA) | arvio |
| KOE-08 | – | Mukana on laskujen lisäksi laadullista fysikaalista päättelyä, kokeellisuutta ja … | jo kunnossa | Kokeissa on laadullista päättelyä, aineiston tulkintaa ja kokeellisuutta (FY2:ssa kokeellisuutta niukasti). FY1–FY8.md (osio YO, KOE, LOPS, QA) | luettu |
| KOE-09 | – | Vältä perusteetonta saman virheen moninkertaista rankaisemista; huomioi johdonmukainen … | jo kunnossa | Johdannossa sanotaan, että sama virhe vähentää pisteitä vain kerran. FY1–FY8.md (osio YO, KOE, LOPS, QA) | luettu |
| KOE-10 | – | Kokeen palaute auttaa opiskelijaa tunnistamaan, mitä hänen kannattaa kerrata. | vaatii päätöksen | Rubriikkitehtävistä on linkit lukuihin. Monivalinnasta (tehtävä 1) ei näy ”kertaa”-linkkejä (FY1, FY2): korjaus on jaetun koesivun muutos. FY1–FY8.md (osio YO, KOE, LOPS, QA) | luettu |

## LOPS (8 kohtaa; tekijä: kurssit)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| LOPS-01 | – | FY1: Oman kokeellisen tutkimuksen suunnittelu, toteutus, tulosten tulkinta ja raportointi. | jo kunnossa | fy1-8 (suunnittelu, pöytäkirja, raportti) ja fy1-s3; toteutus arvioidaan vain itsearviolla. docs/audits/2026-12-25-korjauslista/FY1.md | luettu |
| LOPS-02 | – | FY2: Energiantuotannon yhteiskunnallisten ja ympäristövaikutusten perusteltu arviointi. | jo kunnossa | matriisi tiedostossa docs/audits/2026-12-25-korjauslista/FY2.md | luettu |
| LOPS-03 | – | FY3: Lämpöilmiöiden kokeellinen tutkiminen ja termodynaamisten mallien käyttö. | vaatii päätöksen | mallit ja aineistot katettu; yksikään tarkastettu tehtävä ei vaadi omaa mittausta. docs/audits/2026-12-25-korjauslista/FY3.md | haku ja luku |
| LOPS-04 | – | FY4: Liikkeen ja voimien kokeellinen tutkiminen ja säilymislakien soveltaminen. | jo kunnossa | simulaatiot, tehtäväpolut ja säilymislait (fy4-7, -8, -10); luettu rakenteesta. docs/audits/2026-12-25-korjauslista/FY4.md | luettu |
| LOPS-05 | – | FY5: Jaksolliset ilmiöt, värähtely ja resonanssi sekä kokeellisuus. | jo kunnossa | matriisi tiedostossa docs/audits/2026-12-25-korjauslista/FY5.md | luettu |
| LOPS-06 | – | FY6: Todellisten virtapiirien rakentaminen, mittaaminen ja turvallinen työskentely. | vaatii päätöksen | mittaaminen ja turvallisuus katettu; oikean piirin rakentamista ei harjoitella (uusi työ ja turvallisuusohje). docs/audits/2026-12-25-korjauslista/FY6.md | sanahaku ja luku |
| LOPS-07 | – | FY7: Induktion, magnetismin ja valon kokeellinen tutkiminen. | vaatii päätöksen | matriisi tiedostossa docs/audits/2026-12-25-korjauslista/FY7.md; koesuunnittelutehtävä induktiosta/magnetismista puuttuu (ehdotus) | luettu avainsanoilla |
| LOPS-08 | – | FY8: Modernin fysiikan mallit, säteilyturvallisuus ja teknologiset sovellukset. | vaatii päätöksen | tehtävätaulukko tiedostossa docs/audits/2026-12-25-korjauslista/FY8.md; kokeesta puuttuvat kosmologia ja dualismi, spektrin mittaaminen ei ole kokeellisena tehtävänä (ehdotuksia). Virallisia LOPS-tekstejä ei luettu. | luettu osin |

## STYLE (17 kohtaa; tekijä: J1)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| STYLE-01 | – | Paikka x, siirtymä Δx ja kuljettu matka s; etenkin FY1, FY3, FY4, FY5. | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | check_i18n, check_latex, lint |
| STYLE-02 | – | Nopeus v, vauhti eli nopeuden suuruus, keskinopeus ja hetkellinen nopeus; FY1, FY4, FY5. | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | check_i18n, check_latex, lint |, MAFY:n keskivauhti). | test_physics_phrases.py |
| STYLE-03 | – | Paino, massa, painopiste, tukivoima ja gravitaatio; FY3, FY4, FY5. | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | check_i18n, check_latex, lint |
| STYLE-04 | – | Työn, tehon, energian muutoksen ja lämpömäärän etumerkit; FY2, FY3, FY4, FY6, FY7. | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | check_i18n, check_latex, lint |
| STYLE-05 | – | Lämpö (energian siirtymistapa), lämpöenergia ja sisäenergia; FY2, FY3, FY4, FY6. | jo kunnossa | Guardrails 'Energy, heat and efficiency' ja `physics_phrases.py` (lämmöksi). |  |
| STYLE-06 | – | Mittausepävarmuus, merkitsevät numerot, tarkat luvut, laskutarkkuus ja pyöristyssääntö; … | jo kunnossa | NOTES §2 ja guardrails 'Values and significant figures' (B 1027–1028). Perustelulauseiden korjaus kursseilla (arvion kohta 21). |  |
| STYLE-07 | – | Vektorimerkinnät, voimakuviot, komponentit ja etumerkkisopimukset; FY4–FY7. | jo kunnossa | Vektorit `test_notation.py`; voimakuviot `docs/force-diagrams.md`. |  |
| STYLE-08 | – | Intensiteetti, säteilyteho, energia, valovirta ja mahdolliset desibelisuureet; FY5, FY7, … | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | check_i18n, check_latex, lint |
| STYLE-09 | – | Aallonpituus, vaihe, taajuus, amplitudi ja etenemisnopeus; FY5, FY7, FY8. | jo kunnossa | Lukukierrokset eivät kirjanneet löydöksiä. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | luettu |
| STYLE-10 | – | Jännite, potentiaali, potentiaaliero, varaus ja potentiaalienergia; FY6, FY7, FY8. | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | check_i18n, check_latex, lint |
| STYLE-11 | – | Elektronivoltti ja sen muunnos jouleiksi; FY6, FY7, FY8. | jo kunnossa | Lukukierrokset eivät kirjanneet löydöksiä. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | luettu |
| STYLE-12 | – | Hajoamisvakio, hajoamistodennäköisyys, puoliintumisaika, aktiivisuus ja lukumäärä; FY8. | jo kunnossa | Lukukierrokset eivät kirjanneet löydöksiä. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | luettu |
| STYLE-13 | – | Ideaalimallien olennaiset pätevyysalueet, myös tiivistelmissä ja kaavakorteissa; FY1–FY8. | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | check_i18n, check_latex, lint |
| STYLE-14 | – | Tarkista, että teoria, kaavalaatikko, tiivistelmä, esimerkki, muistikortti ja tehtävän … | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) | check_i18n, check_latex, lint |
| STYLE-15 | – | Käytä suuretunnuksia ja yksiköitä johdonmukaisesti. Tarkista alaindeksit, … | jo kunnossa | `check_latex.py`, `test_notation.py`, `units.py check`, lint vaatii yksiköt LaTeXiin. Ei kata kaikkea (esim. yhtäsuuruusketjut). |  |
| STYLE-16 | – | Säilytä asiallinen, selkeä suomen kieli. Korjaa kirjoitusvirheet ja epäselvät … | korjattu | Lukukierrosten löydökset korjattu; hylkäykset perusteltu kurssien tiedostoissa. Luettu suomeksi (kattavuus raporttien lopussa; kuvia, rutiineja ja kalvoja ei kattavasti). STYLE-FY1-4.md, STYLE-FY5-8.md ja FY1–FY8.md (STYLE-osiot) FY7:n suomenkieliset muutokset odottavat opettajan hyväksyntää. | check_i18n, check_latex, lint |
| STYLE-17 | – | Tarkista muistikorttien, monivalintojen, automaattisten vastauksien, toleranssien ja … | jo kunnossa | Katselmointien tiiviste ja `reviews.py` pakottavat muuttuneen luvun uudelleenkatseluun; `answers_shown.py` pitää näytetyn vastauksen ja avaimen yhdessä. Muistikorttien ajantasaisuus on tekijän vastuulla. |  |

## UX (15 kohtaa; tekijä: J2)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| UX-01 | – | Pitkät kaavat eivät aiheuta koko sivun hallitsematonta vaakavieritystä puhelimella. … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: CI:n check_layout.py | ks. selain.md |
| UX-02 | – | Kuvaajien akselien tunnukset, yksiköt, asteikot, pisteet ja selitteet ovat luettavissa … | vaatii päätöksen | `docs/audits/2026-12-25-korjauslista/selain.md`: simulaationimiöt 9,4–12,5 px puhelimella | ks. selain.md |
| UX-03 | – | Voimakuviot ja muut fysikaaliset kuvat ovat ymmärrettäviä ilman pelkkää värikoodausta. … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: otos kolmesta simulaatiosta | ks. selain.md |
| UX-04 | – | Kaavojen ja leipätekstin fonttikoot muodostavat yhtenäisen kokonaisuuden. Vältä ylisuuria … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: CI:n check_layout.py | ks. selain.md |
| UX-05 | – | Taulukot toimivat pienillä näytöillä ilman tietojen leikkautumista. Käytä tarvittaessa … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: CI:n check_layout.py | ks. selain.md |
| UX-06 | – | Tarkista WCAG 2.2 AA:n soveltuvat kontrasti- ja muut saavutettavuusvaatimukset. Älä väitä … | vaatii päätöksen | `docs/audits/2026-12-25-korjauslista/selain.md`: axe, reflow ja simulaatiotekstien kontrasti mitattu; WCAG AA:ta ei väitetä | ks. selain.md |
| UX-07 | – | Keskeiset toiminnot toimivat näppäimistöllä ilman hiirtä; esimerkiksi tehtävät, … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: Tab-kierros ja test_inquiry.py; valikkoa ei erikseen | ks. selain.md |
| UX-08 | – | Näppäimistökohdistus näkyy selvästi ja kohdistusjärjestys on looginen. Ei … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: haun ja valikon dialogeja ei testattu | ks. selain.md |
| UX-09 | – | Sisällöllisillä kuvilla, kuvaajilla ja kaavioilla on tarkoituksenmukainen tekstivastine … | jo kunnossa | `docs/audits/2026-12-25-korjauslista/selain.md`: CI:n check_a11y.py | ks. selain.md |
| UX-10 | – | Opiskelija ymmärtää, mitä tallentuu paikallisesti, mitä varmuuskopio sisältää ja mitä … | jo kunnossa | Siirrä edistyminen -sivu: tiedot tallennetaan laitteelle, ja 'Siinä ei ole kirjoittamiasi ratkaisuja' (`lang/fi.json` siirto_lead, siirto_note); ratkaisut kuuluvat moduulin työtiedostoon. | test_edistyminen.py |
| UX-11 | – | Testaa tallennuksen, viennin, tuonnin, palautuksen ja mahdollisen versiopäivityksen … | jo kunnossa | Vienti, tuonti, palautus, työtiedosto ja poisto ajettu koko sivuston rakennuksella; tämä PR ei muuta tallennusmuotoa. | test_edistyminen.py, test_kaikki.py, test_poista.py, test_tehty.py, test_jatka.py: läpi |
| UX-12 | – | Navigaatio toimii etusivulta moduuliin, oppitunnille, seuraavaan/edelliseen tuntiin ja … | jo kunnossa | Luvun navigointi ja moduulilinkit 390 sivulla, rikkinäiset suhteelliset linkit (`deploy_site.py`); ankkurit pistokokeena: vain JavaScriptin ohjaamia. | test_chapter_nav.py, test_home.py: läpi |
| UX-13 | – | Haku löytää olennaisia käsitteitä, vaikka opiskelija ei tiedä oppitunnin otsikkoa. … | jo kunnossa | Haku (`haku.py`), synonyymitaulu `haku-synonyymit.tsv`, yhden virheen sietävyys; kultaiset haut `haku_golden.json`. | test_haku.py, test_haku_js.py, test_haku_ui.py: läpi |
| UX-14 | – | Tarkista latausnopeus ja suorituskyky etenkin mobiilissa: raskaat kuvat, simulaatiot, … | vaatii päätöksen | Luvun HTML mediaani 63 kB (suurin 102 kB) pakattuna; `vendor/p5.min.js` ladataan heti simulaatiosivulla. Ehdotus: p5 ja sim.js vasta Tutki-vaiheen lähestyessä (arkkitehtuurimuutos `sim-embed.js`). Latausaikaa ei mitattu oikealla laitteella. |  |
| UX-15 | – | Keskeiset tavoitteet, ydinpolku, tiivistelmät, kaavat ja kertausmateriaalit löytyvät … | jo kunnossa | Tavoitteet luvun alussa, vaihepalkki, Tiivistelmä, `kaavat`, Käsitetakomo ja haku. Käytettävyyttä opiskelijoilla ei testattu. | test_chapter_nav.py |

## QA (6 kohtaa; tekijä: J1 ja kurssit)

| Tunnus | Luokka | Aihe | Tila | Tiedostot ja perustelu | Testi |
|---|---|---|---|---|---|
| QA-01 | – | Luo luettelo kaikista oppitunneista, tehtävistä, esimerkeistä, kokeista, muistikorteista … | korjattu | `scripts/inventory.py --list` tulostaa luvut, esimerkit, tehtävät, aktiviteetit, Sovella- ja koetehtävät, kortit ja simulaatiot tunnuksineen (114 / 114 / 2 680 / 2 242 / 29 / 56 / 692 / 85); ei tallennettua luetteloa. | inventory.py CI:ssä |
| QA-02 | – | Tarkista automaattisesti mahdollisuuksien mukaan numeeriset vastaukset, yksiköt, … | korjattu | Ennestään: vastaukset, yksiköt, LaTeX, ratkaisut, linkit ja kuvat, pisteet. Lisätty: uniikit tunnukset ja pakolliset kentät (`inventory.py`), näytetty vastaus = kysytty kohta (`answers_shown.py`), sisäiset merkinnät (`internal_marks.py`). Ei korvaa sisällön lukemista. | CI |
| QA-03 | – | Ratkaise tehtävät riippumattomasti moduuli kerrallaan. Tarkista myös graafiset ja … | vaatii päätöksen | Ei tehty kokonaan. Kokeet ja Sovellat sekä muutetut kohdat ratkaistu riippumattomasti; FY1:n lukujen tehtävät lähes kaikki; muiden kurssien lukutehtävät vain osin (laajimmin FY7). Löydetyt virheet korjattu. Päätös: tilataanko loput. FY1–FY8.md (osio YO, KOE, LOPS, QA) | osittain laskettu |
| QA-04 | – | Tarkista kuvat ja kuvaajat silmämääräisesti. Vertaile kuvaa tehtävänantoon, kuvatekstiin, … | vaatii päätöksen | Ei tehty kokonaan: kuvat katsottu vain osin (ks. KOE-05 ja kurssien kattavuus). Päätös: tilataanko järjestelmällinen kuvakierros. FY1–FY8.md (osio YO, KOE, LOPS, QA) | osittain katsottu |
| QA-05 | – | Tarkista kaikkien numeeristen vastauskenttien toiminta ja mahdollisten hyväksyttävien … | vaatii päätöksen | Avaimet ja toleranssit tarkistettu (answers.py, answers_shown.py); kurssikierroksilla vastauskenttiä ei kokeiltu käsin selaimessa. Päätös: tilataanko selaintesti kaikille numeerisille kentille. FY1–FY8.md (osio YO, KOE, LOPS, QA) | answers_shown.py |
| QA-06 | – | Jos sama kaava tai määritelmä esiintyy useassa moduulissa, tarkista myös mahdolliset … | jo kunnossa | `concepts.py` kerää käsitteen kaikki kohdat moduuleista ja `changed` nimeää muutetut; käännösten vastaavuus `check_i18n.py`. Kaavojen regressio moduulien yli on tekijän tehtävä. | concepts.py, check_i18n.py |
