# FY9-väliarvion havaintojen toisto (jonorivi 76.5, 2026-12-12)

Tekijä toisti havainnot koodista ja datasta ennen kirjaamista (ei verkkoa, ei oikeita opiskelijatietoja). Koko väliarvio sanatarkasti: `ARVIO.md`.
Menetelmä: A ja B ajettiin oikealla `templates/valmentaja.js`:llä ja oikealla tehtäväindeksillä (`python scripts/valmentaja.py build --lang fi`, 845 tehtävää) Playwrightilla
minisivulla, jossa on vain indeksi ja skripti; lokirivit keksittyjä (testin 24 tehtävää, 4 tai 23 oikein). C, D ja E luettiin lähdedatasta. F ja G luettiin koodista
(`scripts/valmentaja.py`, `scripts/local_courses.py`, `scripts/build.py`, `templates/site.css`); axe-ajoa ei tehty (sivustoa ei rakennettu), joten G on koodiluenta.
Haarat, joita vasten tarkistettiin: `main` ca18f1ca, `claude/78-2-fy9-valmentaja-ux-toteutus` (#1336), `claude/69-8-lampokartta-rivinimet` (#1332).

| # | Havainto | Toistettu | Lähde ja korjaus kuvaukseen |
|---|---|---|---|
| A1 | Testitulos 4/24 ja 23/24 antavat saman polun | **osittain** | `valmentaja.js:421`: `path` lukee vain lokirivit, jotka on kirjattu ennen tätä päivää (`past`, "päivän oma lista pysyy sellaisena kuin päivän alkaessa"). Kun suunnitelma tehdään samana päivänä kuin testi, tulos 4/24 ja 23/24 antaa täsmälleen saman polun (simulointi). Kun testi on tehty edellisenä päivänä, polut eroavat (4/24: alkaa luvusta Lämpö; 23/24: alkaa luvusta Moderni ja kertaa). Päivän 1 lista sisältää samana päivänä tehdyt testin tehtävät uudelleen. Vika on siis ajoituksessa, ei siinä, ettei tulosta käytettäisi. |
| A2 | Kaksi lukua per 20 min | kyllä | `path` antaa 10 tehtävää à 2 min kahdesta luvusta (monivalinta 2 min, `valmentaja.py` minuuttiarviot, P9 ennakkoarvio). |
| A3 | Harjoituskoe (360 min) tulee 20 minuutin päivän riviksi | **osittain** | Koko harjoituskoetta ei ajoiteta (`miniFor` jättää `exam`-tyypin pois). Sen Osa I:n 2 min tehtävät (`fy9-harjoituskoe#osa1-N`, luku 7.1 Harjoituskoe) tulevat kuitenkin lyhyen päivän riveille (sim: 2027-01-02). Kuvaus: "harjoituskokeen lyhyet tehtävät tulevat riveille luvun nimellä Harjoituskoe", ei "koko koe". |
| A4 | Kolme viimeistä kertaa luku 1.2 | kyllä | Ilman näyttöä viimeisen viikon kertaus (`review`, `rq`) kulkee kurssin järjestyksessä: 28 vrk, 3 pv/vk, 20 min = 12 päivää, kolme viimeistä päivää kaikki `fy9-mittaaminen`. |
| A5 | 5 pv/vk osuu la, su, ma, ke, to (myös 24.12.) | kyllä | `trainDays` (`valmentaja.js:402`): päivät lasketaan alkupäivästä (siirtymät 0, 1, 2, 4, 5), ei viikonpäivistä. Alku la 12.12. → la, su, ma, ke, to; 24.12. on to (siirtymä 5). |
| A6 | Polku ei käytä tavoitetta kuten Seuraavaksi | **osittain** | `path` ottaa tavoitteen (`valmentaja.js:418, 428, 447, 452, 465, 841`), kun se on asetettu; arviossa tavoitetta ei ollut asetettu. Tavoitteella ajoa ei tehty. |
| A7 | Yhden päivän kuorma ei mahdu minuutteihin | **ei toistettu** | Laskettu kuorma on ≤ valitut minuutit kaikissa ajetuissa yhdistelmissä (20/40/60 min, 3 ja 5 pv/vk) ja `test_valmentaja_polku.py` testaa kaikki yhdistelmät. Mahdollinen ongelma on minuuttiarvioiden realistisuus (2/4/5 min, 3 min/piste), ei kuorman summa. |
| B1 | Kartta heikolla ja vahvalla lähes sama ("Näyttöä vähän"); ero kahdessa ruudussa | kyllä | `valmentaja.js:216`: `W < 2 → few` tarkistetaan ennen osuutta `M`. Monivalinnan paino on 0,7, joten solu tarvitsee vähintään kolme vastausta. Testin jälkeen 17 solua 19:stä on `few` tuloksilla 4/24, 23/24 ja 0/24; vain kaksi solua eroaa (`practise` vs `growing`). |
| B2 | Moduulin laskuri "3/3" laskee vastatut | kyllä | `valmentaja.js:986–987`: `done = mine.filter(state)`, tilaan lasketaan `ok`, `close` ja `no`. |
| B3 | Koko testistä ei ole yhteenvetoa | **osittain** | Moduulikohtainen "Kertaa nämä" on (`:1003–1009`). Viimeisen moduulin yhteenvedon rivillä on jo linkki Valmentajaan olemassa olevalla tekstillä (`sec.dataset.coachT` = `coach.title`, `:1013`), mutta vasta kun moduuli on vastattu. Koko testin tulosta ei ole. |
| B4 | "n/m oikein" -muoto on olemassa | kyllä | `lang/fi.json` `coach.right_n` = "{n}/{m} oikein" (en, fi-easy samoin). Se kuuluu valmentajasivun `UI_KEYS`iin, ei testisivun `lt-count`-merkkiin; testisivun data-attribuutti pitää lisätä (`scripts/lahtotaso.py`), ei uutta tekstiä. |
| C1 | `fy9-minikoe-m30-aihe-2`: 3/5 tehtävää testin kohtia, otsikkona testin tunniste | kyllä | `kertaus/FY9.json`: kohdat `fy9-koe#testi-N`; indeksin otsikko "FY2 · 3/3 · Hyötysuhde", "FY3 · 1/3 · Teevesi", "FY2 · 1/3 · Teho". |
| C2 | Tarkista kaikki 12 minikoetta | tehty, **korjattu luku** | Testin kohtia on **9 minikokeessa 12:sta, yhteensä 21 paikkaa 56:sta (37,5 %)**, kaikki eri kohtia: aihe-1 (1), aihe-2 (3), aihe-3 (1), aihe-4 (2), aihe-5 (3), aihe-6 (3), osa1-1 (4), osa1-2 (3), osa2-1 (1). Ei testin kohtia: osa2-2, aineisto-1, aineisto-2. |
| D1 | 136 tehtävästä 39 ei ole 15 tai 20 p, lista | kyllä, luvut täsmäävät | `content/fi/units/fy9-*/sovella/tasks.json`: 147 tehtävää, joista harjoituskokeen 11 (kaikki 15 tai 20 p) → 136; 39 muuta, lista sama kuin arviossa kohta kohdalta. Jakauma: 11 p ×1, 12 ×7, 13 ×7, 14 ×13, 16 ×4, 17 ×5, 18 ×1, 19 ×1. |
| D2 | Seuraus | lisähavainto | `valmentaja.py:129`: tehtävän osa (II tai III) päätellään pisteistä (15 → II, 20 → III); nämä 39 tehtävää saavat `part: None` indeksissä. Ne eivät kuulu mihinkään YO-osan sekoittimen tai valmentajan ryhmään. |
| E1 | Harjoituskoe: 12 tehtävää, Osa II 4/8, 15+50+160+110+25 | kyllä | `fy9-harjoituskoe/unit.md` Rakenne ja Aikasuunnitelma (12 = Osa I 1 + II 8 + III 3; 15+50+160+110+25 = 360). |
| E2 | Koe: 11 tehtävää, Osa II 4/7, 50+60+4·35+2·55 | kyllä | `fy9-koe/unit.md` Kokeen rakenne ja Ajankäyttö (11 = 1 + 7 + 3; 50+60+140+110 = 360). Huom. koe pyöristää "noin 50 min" lukemiseen, valintaan ja tarkistukseen yhteensä, harjoituskoe 15+25 = 40 min. |
| E3 | Kahdeksas tehtävä jää (B 289) | kyllä | B 289 kohta 10: induktiotehtävä Osan II kahdeksanneksi, valitaan yhä neljä; harjoituskokeen Osa II = s1–s7 ja s11 (8 kpl). |
| F1 | "Valitse yo-tyylinen tehtävä" ja "YO-sekoitin" vievät samalle sivulle | kyllä, **jo hoidettu #1336:ssa** | `valmentaja.py:row_html` (`main`): `route_yo` ja `mixer.title` → molemmat `yo-sekoitin.html`. `#1336` (78.2) korvaa reittipainikkeet yhdellä linkkirivillä (yksi YO-sekoitin), joten tätä ei kirjata uudelleen. |
| F2 | Piirakasta puuttuu huomautus "Alustava luokittelu, ei YTL:n virallinen tilasto" | kyllä | Kurssisivun rengaskaaviolla (`local_courses.py:donut_html`) on vain lähderivi `coach.donut_src`; huomautus on `fy9-koe/unit.md:142`. **Korjaus lähteeseen:** huomautuksen hyväksyntä on B 190/191 (`docs/audits/2026-12-04-yo-hakemisto-suunnitelma.md:131`), ei "B 184 kohta 3"; B 184 jätti piirakan huomautuksen hyväksyttäväksi PR kerrallaan. Kurssisivun donitsi on eri kuva (8 moduulia, `DONUT`) kuin koe-sivun piirakka. |
| G1 | Valmentajan taulukko: 22 tyhjää th-solua | **osittain (koodista)** | 22 = 6 osaamissaraketta + 16 riviä. `valmentaja.js:657–665`: `th` sisältää `hm-full` ja `aria-hidden`-merkityn `hm-short`; `site.css:2625` (alle 40 rem) piilottaa `hm-full`, joten kapealla näytöllä (390 px) otsikoilla ei ole saavutettavaa nimeä. 1280 px:ssä `hm-full` näkyy. axe-ajoa ei toistettu. |
| G2 | Otsikkotaso `.cur > h4` | kyllä (koodista) | `valmentaja.js:625`: portaan nimi on `h4` ilman edeltävää h3:a samassa lohkossa (`#1336` ei muuta riviä); `:724` samoin `h4` paketissa. |
| G3 | Pankkisivut: h1 → h3 | kyllä (koodista) | `build.py:1324`: kortin otsikko on `<h3>`, sivulla `<h1>` ja `<section>` ilman h2:ta. |
| G4 | Pankkisivuilla kaksi header-aluetta | **ei toistettu** | Sivupohjan `<header>` ja `<header class="practice-head">` (`build.py:1344`) ovat molemmat olemassa; axe-ajo tarvitaan sen toteamiseen, onko jälkimmäinen banner-maamerkki. |
| G5 | Kaava-vain vastausvaihtoehto ilman nimeä (fy9-mittaaminen-pankki p-8) | **ei toistettu** | Mahdollinen KaTeX-väärä hälytys; ruudunlukijaa ei voi ajaa tässä ympäristössä. Tarvitsee ihmisen ruudunlukijakokeen ennen korjausta. |
| G6 | Kartan 1280 px: luvun nimi katkeaa keskeltä tavua | kyllä, **jo hoidettu #1332:ssa** | `site.css:2597`: `overflow-wrap:anywhere` ja `width:20%`. #1332 (69.8) vaihtaa `break-word` ja leveyden 26 %. Ei uutta riviä. |

## Päällekkäisyydet avoimiin PR:iin ja jonoriveihin

| Kohta | Päällekkäisyys | Ratkaisu |
|---|---|---|
| F1 (YO-sekoitin-painike) | #1336 (78.2) | Ei omaa riviä; 76.5-F jää vain piirakan huomautukseen. |
| G6 (kartan rivinimet) | #1332 (69.8) | Ei omaa riviä. |
| A, B, G1–G2 | #1336 (78.2) muuttaa `valmentaja.js`:ää (325 riviä), `site.css`:ää ja `valmentaja.py`:tä | 76.5-A, -B ja -G tehdään vasta kun #1336 on `main`issa (sama tiedosto, jaettu, yksin). #1336 ei muuta `path`/`trainDays`-logiikkaa eikä `cells`-tilasääntöä, mutta se lisää oletussuunnitelman (14 vrk, 5 pv/vk, 40 min), jolle A:n arkipäiväsääntö on tärkeä, ja ryhmittelee "Näyttöä vähän" -tilan "Ei vielä näyttöä" -ryhmään (B). |
| C, D, E | 63.2 (#1144, tehty), `tyojono.md` 69 | Ei päällekkäistä riviä. |
| A–G yleensä | rivit 44, 46, 61, 63, 66–69, 76.1–76.4 | Mikään kohta A–G ei ole jonossa tai avoimessa PR:ssä sellaisenaan. |

## Opettajan päätökset (B 375, 2026-12-12)
Koordinaattorin viesti tähän PR:ään sanatarkasti (kirjaus B 375 docs-PR:ssä #1342; hyväksyntä on voimassa vasta, kun B 375 on `docs/hyvaksynnat.md`:ssä `main`issa):

> Opettaja päätti 2026-12-12: A kyllä; B kyllä; C vaihdetaan (testin kohdat muihin tehtäviin); D kyllä (skaalaus 15/20); E koe-sivun aikasuunnitelma jää, harjoituskoe saa saman.

Kohdasta F (piirakan huomautus) viestissä ei ollut päätöstä; 76.5-F odottaa opettajan sanaa.
