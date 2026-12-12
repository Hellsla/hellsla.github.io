# D5. Vaiheistettu toteutussuunnitelma ja tiekarttaehdotus (Kiviruukki CSI, vaihe 81.0)

Tila: **ehdotus opettajan hyväksyttäväksi**; mitään ei toteuteta ennen hyväksyntää (toimeksianto kohta 21). Hyväksynnän jälkeen kullekin PR:lle oma haara,
`Varattu`-rivi ja luonnos-PR (juuren `CLAUDE.md` sääntö 2). Laajuus (2 op, 23 × 75 min), välineet, kustannukset ja opintopisteet ovat **suunniteltu / vahvistettava**;
mitään ei luvata. Lähteet: `A2`, `B1`–`B4`, `C1`–`C3`, `D1`–`D4`.

## 1. Päätökset, jotka opettajan tulee tehdä ensin
| # | Päätös | Suositus |
|---|---|---|
| 1 | Hyväksytäänkö CASE 001 Operaatio Ahjo (B1) | kyllä |
| 2 | Polku: aineblokit vai tarinan mukaan vuorotteleva (C1) | vuorotteleva, luvut kahden tunnin pareina; tilavaihto joka toinen tunti |
| 3 | Kurssimalli: `jaksot/` (A) vai `units/` (B) (D2 B1) | B (katselmointiportti, itsearviointi, tallennus); varmistetaan nollakokeella |
| 4 | Kuka lavastaa ja vastaa laboratorioturvallisuudesta; mitkä opettajat opettavat FY/KE/BI-tunnit (A2 §3) | opettajan päätös |
| 5 | Välineistön vahvistus koululta ennen pakollisten töiden lukitsemista (D4 §2.1) | tarkistuslista kierrätetään ennen vaihetta B |
| 6 | Uudet käyttöliittymätekstit (D2 A3) ja uusi teema `csi` (D2 A5) | lupa ennen jaettua PR:ää |
| 7 | Osoite `/CSI/` (nykyiset kurssit `<KOODI>.html`) | selvitetään osana jaettua PR:ää; ei vahvistettu |
| 8 | Ratkaisuavaimen säilytys (opettajan oma, ei repo, ei sivusto) | kuten nyt: koordinaattorin kautta opettajalle |
| 9 | Benchmarking-aukot: RSC, Dundee, NAS, PCAST, KRP, Aalto lukematta (A1) | opettaja voi sallia isännät tai toimittaa aineistot |

## 2. Vaiheet
| Vaihe | Sisältö | Tulos ja portti | Koko (suhteellinen, ei vahvistettu) |
|---|---|---|---|
| **A Suunnittelu** (81.0a–d, tämä) | benchmarking, kartoitus, käsikirjoitus, polku, UI, simulaatioarvio, välineistö, suunnitelma | docs-PR:t `#1347`, `#1349`, `#1350`, d; opettajan hyväksyntä | tehty |
| **B Pilotti** | CSI-etusivu, oppimispolku, luvut CSI.03 Lämpöjäljet (FY), CSI.07 Kromatografia (KE), CSI.09 Mikroskopia ja kuidut (BI) sekä CSI.01 (tarina ja tutkintataulu); tarvittavat todisteet, alustava tutkintataulu | pilotti toimii itsenäisenä (C1 §4); kolmen katselmoijan portti jokaiselle yksikölle; opettaja kokeilee ja hyväksyy | suuri |
| **C Pilotin arviointi ja korjaus** | opettajan ja 3–5 lukiolaisen koekäyttö (ei tilejä, ei seurantaa, havainnointi paperilla), pedagoginen ja tieteellinen auditointi, välineaikojen mittaus, parametrien pilotointi (B3 osa 18) | korjauslista; päätös vaiheelle D | keskikokoinen |
| **D Täysi opintojakso** | loput 8 lukua, simulaatiot (spektrofotometri, DNA-geelin analyysi, tilasto, aikajana), arviointityökalut, opettajan materiaalit, tulostettavat kortit ja vihko | luku kerrallaan; kolme katselmointia; jaetut muutokset yksin | hyvin suuri |
| **E Julkaisu** | tieteellinen ja pedagoginen auditointi, käyttäjätestaus, saavutettavuustestaus, englanti myöhemmin | opettajan julkaisupäätös (yhdistäminen) | keskikokoinen |

## 3. Vaihe B: PR-jako (ehdotus, jokainen oma luonnos-PR, jaetut ensin ja yksin)
Järjestys noudattaa juuren `CLAUDE.md` sääntöä 3 ja 4 (jaetut muutokset ensin, yksi kerrallaan, ei samaan aikaan 80.1, 52.1, 58.1, 79.1b, TSC:n jaettujen PR:ien kanssa; D2 B8).
| PR | Sisältö | Jaettu? | Riippuvuus |
|---|---|---|---|
| B0 | Kurssin pohja: rekisteririvi `CSI` (status `planning`), `units.py`-nollakoe (tyhjä `csi-00`), `KINDS`-arvot, `csi/`-validointi, `ci_scope.py`-rivi, CI-vartija "ei avainta" (`test_csi_ei_avainta.py`: hälyttää, jos repossa on ratkaisuavaimen tunnusmerkkejä) | kyllä, yksin, ensin | opettajan päätökset 3, 6, 7 |
| B1 | Teema `csi` (grafiitinharmaa, tummansininen, hillitty turkoosi; todistenumerointi) | kyllä, yksin | B0; 80.1:n ja TSC S3:n jälkeen |
| B2 | CSI-etusivu `/CSI/` ja oppimispolku (yksi polku, 12 lukua / 23 oppituntia, vain pilottiluvut avoinna) | oma sisältö + `lang/` | B0, B1 |
| B3 | Tutkintakansio: rikospaikka (staattinen SVG), todisteluettelo, tutkintataulu, tutkimuspäiväkirja, JSON-vienti ja -tuonti, paikallinen tallennus `csi:…`, ei kirjautumista | oma kansio (`tyokalut/csi/`); `lang/` jos tekstit sinne | B0; liitos 80.1:een myöhemmin |
| B4 | Jäähtymismalli (`assets/sims/csi/jaahtyminen`, pohjana `thermal-insulation`) + luku CSI.03 | pieni jaettu (`lang/`, `tests/sims/`) | B0 |
| B5 | Kuvamittari (Rf, kuidun halkaisija) + luvut CSI.07 ja CSI.09 | pieni jaettu (`lang/`) | B0; B3 |
| B6 | CSI.01 ja pilotin todistemateriaali (opiskelijalle turvalliset kortit; EI avainta) | oma sisältö | B2, B3 |
Jokaisessa luvussa: kolme nykyistä katselmoijaa; kemian ja biologian tieteellinen katselmointi tehdään ohjelistalla (C3), uusia agentteja ei lisätä pilotissa ennen kuin opettaja hyväksyy.

## 4. Riippuvuudet käynnissä oleviin töihin (ei häiritä)
- FY9 (76–78), TSC (75, 71), Ahjo 79, edistymisen vienti 80 jatkuvat ennallaan. CSI ei koske niiden tiedostoihin.
- CSI:n liitos edistymisen vientiin (D2 S-g) tehdään vasta 80.1:n merkitsemisen jälkeen (vaihe D).
- Mittausdatan CSV-vienti (52.1) ei ole mainissa: pilotissa käytetään TSV-kopiota; 52.1:n jälkeen CSV tulee sellaisenaan.
- Ahjo-laajennukset (micro:bit, Pi, anturit, 3D-tulostus) ovat syventäviä; Ahjon laitelista on "tuleva" eikä vahvistettu (D1 §5).

## 5. Riskit ja hallinta
| Riski | Hallinta |
|---|---|
| Avain vuotaa julkiseen repoon tai JS:ään | avain vain opettajalla; CI-vartija B0:ssa; todisteet syntyvät oikeista kokeista; data ei generoidu selaimessa (A2 §2.4) |
| Ajankäyttö ylittyy | jokaisella tunnilla pakollinen minimitulos + valinnainen; mitataan vaiheessa C (C2) |
| Välineet puuttuvat | kolme tasoa P/A/V (D4); virtuaaliset vaihtoehdot ja valmiit aineistot |
| KE ja BI jäävät pinnallisiksi | C3:n syvyysperusteet; kemian ja biologian katselmointiohje |
| Token- ja katselmointikuorma | 23 pientä yksikköä, vaiheistus, uudelleenkäyttö; B 346: yksi luku voi ylittää 450 k:n budjetin → jaa luku kahteen PR:ään |
| Jaetut muutokset jonottavat | B0 heti hyväksynnän jälkeen; B1 vasta kun avoimet jaetut PR:t on yhdistetty |
| Benchmarking osittainen | A1:n aukot; ei väitetä lukemattomasta; täydennys kun isännät sallitaan |
| Tapaus kuluu / paljastuu seuraavalle ryhmälle | vuosivariaatiot lavastusparametreina (B3 osa 18); vaihtoehtoiset CASE 002–007 myöhemmin |

## 6. Laadunvarmistus (täydennys nykyisiin agentteihin, C3)
Nykyiset science-, pedagogy- ja visual-editorial-reviewer jatkavat. Ehdotetut täydennykset (ohjelistoina ensin, agentit vasta opettajan luvalla): kemia, biologia,
matematiikka/tilasto, laboratorioturvallisuus, rikostarinan johdonmukaisuus (käyttää avainta vain opettajan koneella, ei repossa), UI/UX, saavutettavuus, lukiolaiskäyttäjätestaaja (ihminen).
