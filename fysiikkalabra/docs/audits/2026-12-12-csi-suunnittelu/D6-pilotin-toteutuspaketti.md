# D6. Pilotin toteutuspaketti (vaihe B; valmisteltu, EI käynnistetty)

Tila: valmis aloitettavaksi, kun (1) B 381 (opettajan päätökset 2026-12-12) ja `#1347` ovat `mainissa` ja (2) suunnitelma-PR:t `#1347`, `#1349`–`#1351` on yhdistetty
(koordinaattorin ehto). Koordinaattori käynnistää työntekijät; tämä paketti ei käynnistä ketään. Työntekijä: `model: "claude-sonnet-5-5"` (juuren `CLAUDE.md` Roles).
Päätökset: CASE 001 = Operaatio Ahjo; vuorotteleva polku kahden tunnin pareina; pilotti CSI.01 + CSI.03 + CSI.07 + CSI.09; lyhyt osoite `ruukkilab.fi/CSI`.
Yhä auki (opettaja): kurssimalli A/B (suositus B), UI-tekstit ja teema, välineistön vahvistus, lavastaja ja turvallisuusvastuu; B0 ratkaisee mallin nollakokeella.

## 1. Yhteiset säännöt kaikille pilottityöntekijöille
- Lue: juuren ja `fysiikkalabra/CLAUDE.md`, `docs/audits/2026-12-12-csi-suunnittelu/` (`BRIEF`, `B2`–`B4`, `C1`–`C3`, `D1`–`D5`). Ratkaisuavainta ei ole eikä sitä pyydetä: sisältö kirjoitetaan vain `B2`:n ja kurssin omien kokeiden varaan; mitään todellista tapahtumakulkua ei arvata eikä kirjata.
- Ei uutta käyttöliittymätekstiä ilman opettajan lupaa (D2 A3); ei tilejä, seurantaa tai opiskelijatietojen keräystä; keinotekoiset DNA-profiilit ja kuvitteelliset henkilöt; ei lupauksia rahasta, matkoista tai opintopisteistä.
- Yksi haara ja yksi luonnos-PR per tehtävä; `Varattu: <haara>` ensimmäisessä commitissa; jaettu muutos yksin ja ensin (sääntö 3); työntekijä ei yhdistä.
- Jokainen luku: kolme katselmointia; kemian ja biologian tieteellinen tarkistus ohjelistalla (C3); layout-tarkistukset 360 px:ssä ennen katselmointia.
- Mittausdata: jos data näytetään, se on opiskelijan oma mittaus tai merkitty esimerkiksi "simuloitu"; selaimeen ei ladata mitään, josta tapahtumakulku voisi päätellä.

## 2. Tehtäväjako (PR-järjestys; jaetut ensin)
| PR | Tehtävä | Tiedostot (suuntaa-antava; vahvista B0:ssa) | Jaettu? | Ennen |
|---|---|---|---|---|
| B0 | Kurssin pohja ja nollakoe | `local-courses.json` (rivi `CSI`, status `planning`, ei opintopisteitä), `scripts/units.py` (`KINDS`), `scripts/ci_scope.py`, uusi `scripts/csi.py` + testi, `test_csi_ei_avainta.py`, `.github/workflows/` rivi, tyhjä `content/fi/units/csi-00/` | kyllä, yksin | — |
| B1 | Teema `csi` | `templates/site.css`, `scripts/jaksot.py` tai `local_courses.py` | kyllä, yksin | B0; 80.1 ja TSC:n jaetut PR:t yhdistetty |
| B2 | Etusivu `/CSI` ja polku | kurssisivu, `lang/` | pieni | B0, B1 |
| B3 | Tutkintakansio | `tyokalut/csi/` (rikospaikka-SVG `pohjapiirros`, todisteluettelo, tutkintataulu, päiväkirja, JSON-vienti ja -tuonti, `csi:`-avaimet) | oma kansio | B0 |
| B4 | CSI.03 Lämpöjäljet (tunnit 6–7) + jäähtymismalli | `content/fi/units/csi-03*/`, `assets/sims/csi/jaahtyminen/`, `tests/models/`, `tests/sims/`, `lang/` | pieni | B0 |
| B5a | Kuvamittari | `assets/sims/csi/kuvamittari/`, `lang/`, `tests/sims/` | pieni | B0 |
| B5b | CSI.07 Kromatografia (tunnit 8–9) | `content/fi/units/csi-07*/` | oma | B5a |
| B5c | CSI.09 Mikroskopia ja kuidut (tunnit 10–11) | `content/fi/units/csi-09*/` | oma | B5a |
| B6 | CSI.01 Rikospaikka ja hypoteesit (tunti 1) + pilotin opiskelijalle turvalliset todistekortit | `content/fi/units/csi-01*/`, `csi/cases/case-001/` | oma | B2, B3 |

## 3. Luku- ja työkohtaiset tehtävät (lähde: `C2`, `D3`, `D4`)
**B4 CSI.03, tunnit 6–7 (FY):** tutkimuskysymys ja ennakkohypoteesi; oma jäähtymiskoe (P: kuuma vesi + lämpömittari/anturi; A: Vernier/micro:bit; V: malli); τ ja mallin rajat; lämpöhistorian aikahaarukka laitteen telemetriasta ja kylmälaukun jäähtymisestä (todiste EV-03, EV-05 B2:n kuvauksen tasolla, ilman tuloksia); mitä ei voi päätellä; itsearviointi; valinnainen Newtonin laki. Simulaatio: kopioi `assets/sims/transatlantic/thermal-insulation` -mallin periaate (yksi τ), säädettävät ympäristö ja alkulämpö, aikahaarukka näkyviin, "Mallin oletukset"; fysiikka `model.js`, testi `tests/models/`. Kytkentä: `fy3-5`, `fy3-6`, `fy10-jaahtyminen`, `tvt-epavarmuus` (D1).
**B5b CSI.07, tunnit 8–9 (KE):** paperikromatografia (Rf, toistettavuus, liikkuva/stationäärinen faasi) kuuden mustekynän näytteillä (EV-12 B2:n tasolla); Rf-mittaus kuvamittarilla; lokikirjan merkintöjen ja kynien yhteensopivuus; mitä yhteensopivuus ei todista. Huom. C2:n "vahvistettava": onko mustenäyte jäljennös vai oikea näyte.
**B5c CSI.09, tunnit 10–11 (BI):** mikroskoopin käyttö ja kalibrointi, kuidun halkaisija (µm), jakaumat ja keskiarvo ± hajonta, teippinäytteet T1–T4 B2:n kuvauksen tasolla; kontaminaatio ja edustavuus; kolmen tieteen ensimmäinen katsaus tutkintataululle. Vertailukuidut R-F1–R-F6: opettajan valmisteluohje D4:stä.
**B6 CSI.01 (tunti 1):** tapauksen esittely `B2` §1–6, havainto–tulkinta–johtopäätös, ennakkohypoteesi H1–H5 ennen mittauksia, "mitä mikäkin mittaus voisi erottaa" (B4 §5–6 rakenne), tutkimusetiikka ja vinouma (lyhyt).
**B3 Tutkintakansio:** kentät `B4` §5: mitä havaittiin / tukee / vastaan / riippuvuus / luotettavuus / mitä ei voi päätellä / jatkotutkimus; ei syyllisyyspisteytystä; paikallinen tallennus, vienti ja tuonti tiedostona; liitos edistymisen vientiin (80.1) vasta vaiheessa D.

## 4. Valmiin määritelmä (pilotti)
- Pilotti toimii itsenäisenä: CSI.01, 03, 07, 09 muodostavat eheän polun (`C1` §4); muut luvut näkyvät lukittuina "tulossa" -tilassa ilman uusia selitystekstejä.
- Kaikki pilottiyksiköt ovat läpäisseet kolme katselmointia; CI (layout 360 px–1920 px, sim-testit, `ci_scope`) vihreä; `test_csi_ei_avainta.py` vihreä.
- Opettaja on kokeillut pilotin; havainnot ja ajankäyttö kirjattu vaihetta C varten (aikaylitykset ja parametrit B3 osa 18:n mukaan, vain opettajan kopiossa).

## 5. Riskit pilotin alussa
Ei vahvistettu hyväksyykö `units.py` uuden kurssikoodin ilman koodimuutosta; `/CSI`-lyhytosoite vaatii julkaisuasetuksen tai uudelleenohjauksen (nykyiset kurssit `<KOODI>.html`); välineitä ei ole vahvistettu; luvun kulutus voi ylittää 450 k:n budjetin (B 346): jaa luku tarvittaessa kahteen PR:ään.
