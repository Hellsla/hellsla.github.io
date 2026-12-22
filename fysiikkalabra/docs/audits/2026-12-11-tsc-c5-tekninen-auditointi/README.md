# 75.C5 TSC: tekninen auditointi ja regressiotestit (2026-12-11)

Kohde: Mission Control, Flight Plan, Mission Projects, Book Club, Mission Log ja 16 lessonia (21 sivua; rakennettu `site/`). Mittaus: Playwright/Chromium paikallisesti, `scripts/check_tsc_audit.py` (kahdeksan leveyttä 360, 390, 412, 600, 768, 1024, 1280, 1440 px) ja `scripts/test_tsc_meta.py` (staattinen).

## Tulos lyhyesti
Ei P0- eikä P1-vikoja. Yksi AA-vika (P2) korjattu (PR #1309, jaettu CSS, rajattu TSC:hen). Kolme P3-huomiota avoinna.

## Löydökset

| # | Taso | Löydös | Tila |
|---|---|---|---|
| 1 | P2 | WCAG 2.2 SC 2.5.8: linkit listoissa (Related pages, lähdeluettelot, "Lesson N · …" -viittaukset) 20 px korkeita, vaatimus 24 px; 17 eri linkkiä, kaikilla 8 leveydellä, Book Club, Mission Projects ja lessonit 2, 8, 10, 11, 12, 14 | **Korjattu** #1309 (`templates/site.css`, `.kr-en`-rajaus; `docs/audits/2026-12-11-tsc-c5a-kohdekoko/`). Tämä PR odottaa sen yhdistämistä |
| 2 | P3 | `en/TSC.html` ja `fi-easy/TSC.html` käyttävät yleistä Ruukkilabra-jakokuvaa ja -kuvausta; TSC:n oma kuva (`tsc-jakokuva.png`) on vain juurisivuilla (`test_share.py` rajaa kurssikuvan `len(parts)==1`-sivuihin) | **Avoin**, jaettu (`build.py`, `test_share.py`); ehdotus: sama kurssikuva myös kielikansioiden TSC-sivuille |
| 3 | P3 | `og:description` on yli 200 merkkiä kolmella sivulla: Mission Control 240 (kurssin kuvaus `local-courses.json`), Flight Plan 205, lesson 12 206; osa jakopalveluista typistää | **Avoin**; Flight Planin ja lessonin 12 lead on sivun teksti, ei muutettu tässä; testi sallii ≤ 210 (Mission Control ≤ 250) |
| 4 | P3 | Mission Controlin CLS 0,031 (390 px) on korkein mitattu; raja 0,1 ei ylity | Ei toimenpidettä, seurataan |

## Mitä mitattiin ja läpäisi
- **OG ja jako (21 sivua):** `og:title` (yksilöllinen), `og:description` (= `description`), `og:url` = canonical, `og:locale` en_US, `og:image` = kurssin 1200×630 PNG (12 kB), alt, `twitter:card`. Kaikki kunnossa lukuun ottamatta kohtaa 3.
- **Suorituskyky:** vain Mission Controlin hero-kuva on eager (`fetchpriority="high"`, leveys ja korkeus annettu), kaikki muut valokuvat `loading="lazy"`; kaikki valokuvat WebP (hero 109 kB, suurin 269 kB, raja 300 kB); ei simulaatioskriptiä muilla kuin lessonsivuilla. LCP 64–208 ms ja CLS ≤ 0,031 kaikilla 21 sivulla leveyksillä 390 ja 1280 (paikallinen, ei kuristettu; raja 2500 ms / 0,1).
- **WCAG 2.2 AA:** tekstin kontrasti ≥ 4,5:1 (suuri ≥ 3:1) laskettuna tyyleistä; kohdekoot ≥ 24 px (kohta 1); saavutettavat nimet linkeille, painikkeille ja ohjaimille (label-elementin sisällä oleva liukusäädin lesson 2:ssa hyväksytty); ei tuplia id:itä; yksi h1 ja ei ohitettuja otsikkotasoja; alt kaikilla kuvilla; 25 ensimmäistä Tab-pysähdystä 390 ja 1280 px:llä näyttävät fokusrenkaan; englanninkielinen sisältö on `lang="en"`-elementissä.
- **8 leveyttä:** ei sivuttaisvieritystä, ei leikkautunutta tekstiä (KaTeXin piilotettu MathML jätetty pois) eikä näytön ulkopuolelle ulottuvaa tekstiä; kuvat eivät näy suurempina kuin oma leveytensä.
- **Linkit:** `check_tsc_links.py` (5 leveyttä) vihreä.

## Regressiotestit (laajennettu, ei kopioitu)
- `scripts/test_tsc_meta.py` (uusi, staattinen, `checks-1`): jakotiedot sivukohtaisesti, kuvaformaatit ja -koot, eager/lazy, otsikot, kieli, ei vieraita skriptejä, ei simulaatiota muilla kuin lessoneilla, ei rahasummia viidellä yksikön sivulla. Täydentää `test_share.py`:tä, joka tarkistaa vain kuvan.
- `scripts/check_tsc_audit.py` (uusi, selain, `checks-2`): kahdeksan leveyttä, kohdekoot, nimet, otsikot, kontrasti, fokus, LCP ja CLS. CI ajaa `--quick`: viisi yksikön sivua ja lessonit 1 ja 16 (noin 5 min); koko 21 sivun ajo (`--perf-all`) kestää noin 25 min ja sopii käsin ajettavaksi.
- Nykyiset `test_tsc_flightplan.py`, `check_tsc_links.py`, `test_tsc_projects.py`, `check_tsc_projects.py`, `test_tsc_missioncontrol.py` ennallaan.

## Kuvakaappaukset
Ennen/jälkeen-kuvat kohdasta 1 ovat PR #1309:n kansiossa (PNG, 256 värin paletti, yhteensä alle 80 kt).
