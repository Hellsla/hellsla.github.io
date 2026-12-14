# Etusivun evoluutio: suunnitelma (työjono 85.2, vaihe 1)

Toimeksianto: `etusivu-evoluutio-2026-12-13.md` (opettaja 2026-12-13). Tämä on vaihe 1: auditointi, uudelleenkäyttö, päällekkäisyydet,
PR-sarja ja päätöslista. **Tässä PR:ssä ei ole koodia eikä sivun muutoksia**; toteutus alkaa vasta, kun opettaja on hyväksynyt
suunnitelman ja koordinaattori on kirjannut sen B-riviksi (`docs/hyvaksynnat.md`).

Lähteet: `scripts/build.py` (`home_tile`, `start_tile`, etusivun kokoaminen rivit 1578–1830), `templates/jatka.js`, `templates/site.css`
(rivit 200–260), `scripts/local_courses.py`, `local-courses.json`, `curriculum.json`, `lang/{fi,en,fi-easy}.json`,
`scripts/test_home.py`, `content/fi/FY3/fy3-4/` (lesson, `lessons/FY3/fy3-4/figures.py`, `sim.js`), `scripts/herolib.py`;
avoimet PR:t #1394, #1390, #1360 (yhdistetty) ja työjonon rivit 81, 82, 84. Kuvat ennen: `etusivu-evoluutio-2026-12-13-kuvat/ennen-1440x1000.png`, `-768x1024.png`, `-390x844.png`
(esikatselu `build.py fy3-4`, main 00be5016, ei muutoksia).

**Mockup.** Opettajan kuvamockup ei ole repossa eikä työntekijä nähnyt sitä; kaikki alla perustuu koordinaattorin sanalliseen
kuvaukseen ja toimeksiantoon. Kohdassa 3 on lueteltu oletukset, jotka opettajan on syytä katsoa mockupista.

## 1. Nykyisen etusivun auditointi

Etusivu on jo "Bento 3" (B 287, restyle 1a/1b, 2026-12-06): yksi `<main class="home">`, jossa

| Osa | Toteutus | Huomio |
|---|---|---|
| Yläpalkki, logo, taustamuoto | sivupohja `templates/page.html`, `front_chrome()`; sage-muoto `body:has(main.home)` `site.css` r. 70 | Pysyy sellaisenaan (toimeksianto 1, 2). |
| Otsikko + alaotsikko | `section.home-intro`: `h1` `site.home_h1`, `p.lead` `site.home_sub`; `clamp(2rem…3rem)` | fi **"Tutki. Oivalla. Sovella."**, en "Explore. Understand. Apply.", **fi-easy "Tutki. Ymmärrä. Käytä."** (eri teksti kuin fi). Yksi rivi jo nyt 390 px:ssä ja 1440 px:ssä. |
| Iso laatta | `start_tile()` (build.py r. 664): staattisesti ensimmäinen julkaistu luku + **Aloita**; `jatka.js` muuttaa sen: "Olet tässä:", koodi · luku, otsikko, vaihe, palkki, **Jatka**, **Tyhjennä** | `div.tile.tile-start#jatka`, ei linkki; painikkeen `::after` venyttää linkin koko laatalle. Staattinen laatta nimeää ensimmäisen julkaistun luvun (`build.py` r. 1587). **Huom.:** ennen-kuvissa lukuna on "FY3 · Luku 5 Paine ja hydrostaattinen paine" vain siksi, että esikatselu rakennettiin komennolla `build.py fy3-4` (yksi luku); tuotannossa laatta näyttää FY1:n ensimmäisen julkaistun luvun. Mockupin "FY3 · Luku 5" on siis esimerkkitila. |
| Moduuliruudukko | `ul.tiles`, `home_tile()` joka moduulille `curriculum.json`:sta; `data-chapters` jatka.js:lle | 4 saraketta ≥1000 px, 2 ≥560 px, 1 alle. Kortti: 48 px ikoni, koodi, otsikko, koko Miksi-kysymys (`site.module_question.FYn`), edistymispalkki + "n/n lukua" tai ruksi + "Tehty" jatka.js:n lisäämänä. |
| Koulun ryhmä | `h3.mod-school` (Kiviruukin lukion logo, ei tekstiä, B 287 K5) + `ul.tiles.local-tiles` | `local_courses.load()` lajittelee koodin järjestyksessä: **FY9, FY10, FY14**, sitten koodittomat (LUMATUTOR, KILPAROBO; TSC), sitten Ahjo 1, Ahjo 2, Dronelabra (`ahjo_tiles`). Laatat: FY9 `home_tile(… uch)` (edistyminen jaksoista), FY10/FY14, `front_title`-kurssit (LUMA-tutor, Kilparobotiikka, TSC). CSI on `hidden` main:ssa. |
| Alatunniste | sivupohja | Pysyy. |

**FY9:n erityiskäsittely nyt:** FY9 on tavallinen koulun kurssilaatta (`local-courses.json` `FY9`, `coach: true`, `mixer: true`,
`translations: ["en","fi-easy"]`, `chapters`); sen ikoni `module-icons/fy9.svg` ("Ylioppilaslakki", valmis), ja sen jaksot
syötetään Jatka-laskentaan, koska `jatka.js` lukee **kaikki** `a.tile[data-chapters]` DOM-järjestyksessä (FY1…FY8, FY9, FY10…).
Kurssisivun toiminnot (Valmentaja, YO-sekoitin, minikokeet, Käsitetakomo) ovat `FY9.html`:ssä ja `FY9-valmentaja.html`:ssä ja
**eivät riipu etusivun laatasta**.

**Mitattu lähtötila (1440 × 1000, fi, ennen):** otsikko y 107–158; iso laatta 219–347; FY1–FY8 363–726 (kaikki kahdeksan jo
näkyvissä); Kiviruukin ryhmä alkaa 800 ja päättyy 1365; sivun korkeus 1494. 768 px: FY1–FY8 päättyy y 1015, sivu 2059; 390 px: ruudukko
y 351–1651 (1 sarake, 8 korttia), sivu 3288. Kuvat ja luvut: `ennen-*`.

**Aiemmat opettajan päätökset, jotka tämä uudistus koskettaa:**
- B 287 (1) etusivulla näkyvät kaikki kurssit ja täysi edistyminen; (K1) sivu saa vierittyä 1440×900:ssa; K3 "Olet tässä:"; K4 ei "0/n lukua"; K5 koulun logo on otsikko.
- B 392/B 397 (1): kompaktointi hyväksytty (#1394): "kaikki näkyvät 100 % työpöytänäkymässä", ryhmä mukaan lukien. **Uusi toimeksianto tavoittelee eri asiaa** (kaikki kahdeksan moduulikorttia 1440×1000:ssa; muu ryhmä saa jäädä vierityksen taakse), joten opettajan on vahvistettava, että tämä korvaa B 392:n "myös ryhmä ruudulla" (päätös 1).
- Yleinen käyttöliittymälinja (2026-11-14): uutta tekstiä ei lisätä ilman lupaa; tässä ehdotetaan viisi uutta merkkijonoa (kohta 5D).
- 2026-11-13: animaatio vain, kun se näyttää jotain, mitä still ei näytä; tälle kortille opettaja sallii rauhallisen ambienttiliikkeen (päätös 6).

## 2. Mitä voi käyttää uudelleen

| Tarve | Valmis | Muutos |
|---|---|---|
| Kortin ulkoasu | `.tile` (r. 211): 16 px kulma, 1 px `--line`, 60 % valkoinen, hover-reunus; `--card-radius`, `--accent`, `--accent-soft`, `--accent-deep`, `--fig-*` | uusi `.exp`-kortti käyttää samoja tokeneita; ei uusia värejä |
| Jatka-rivi | `.tile-start` on jo vaakasuora flex (teksti · painike · Tyhjennä); jatka.js-logiikka (tallennusavaimet, `withStage`, `mend`, `plain`, `state`, `clear`, `stageText`, tulokset) | vain asettelu: CSS grid, ei logiikkamuutosta |
| Painikkeet | `.tile-start .button` (vihreä pilleri), `.button` | `Avaa simulaatio` ja `Aloita kertaus` (ääriviiva) käyttävät samaa muotoa; ääriviivavariantti on uusi pieni CSS-sääntö (ei nykyistä sivustolla etusivun tasolla) |
| FY9 | ikoni `fy9.svg` (valmis), titteli/`subtitle` `local-courses.json`:sta ja `content/<kieli>/local-courses.json`:sta, `coach`, `mixer`; edistymispalkki `a.tile[data-chapters]` | siirto ruudukosta omaan kaistaan; DOM-järjestys säilyy (FY8:n ja FY10:n välissä) |
| Moduulikortit | `home_tile()` + `.tile-prog` + `module_icons.inline()` | pienempi tiivistys; markup ennallaan |
| Kuvasanasto | `herolib.py`: `sky`, `cloud`, `hills`, `forest`/`spruce`, `grad`, paletti `WATER_LIGHT`, `WATER`, `SAND`, `ICE`, `GLASS`, `IRON`, `HEAT`; FY3-4:n `hero` ja `scene` (pato, vesi tummenee syvyyteen, sukeltaja) | uusi järvikuva piirretään samalla sanastolla (sama paletti, litteä vektori, ei tekstiä kuvan sisällä paitsi lukemat ja asteikko) |
| Fysiikka | `lessons/FY3/fy3-4/sim.js`: `P0 = 101`, `G = 9.81`, `H_MAX = 20`; kaava p₀ + ρgh | etusivun koe laskee samat luvut; sama vakio-lähde ei ole jaettavissa (sim.js on p5-sim ja yksittäinen); testi vertaa molempia samaan kultaiseen taulukkoon |
| Käännökset | `T()`/`lang/*.json` + `check_i18n.py`; `content/<kieli>/local-courses.json` | uudet avaimet `site.home_exp.*`, `site.home_fy9_cta` |
| Testit | `test_home.py` (rakenne, kolme kieltä, 360/390/768/1440/1920), `test_jatka.py`, `check_layout.py` | laajennetaan, ei korvata |

**Ei uudelleenkäytettävissä sellaisenaan:** lesson-sivun simulaatio (p5, 600×400, oma tyyli) ja `lesson.js`-vaihelogiikka. Etusivun koe
on oma pieni vanilla-skripti; se ei lataa p5:ttä (offline, paino, ei riippuvuuksia).

## 3. Mockup vs. designjärjestelmä vs. nykyinen etusivu

| Mockupin osa | Designjärjestelmä (`site.css`, B 287) | Nykytila | Arvio |
|---|---|---|---|
| Otsikko Fraunces, yksi rivi | sama | sama | ei muutosta |
| Vaakakortti kerma, ohut reunus, pyöristetty | `.tile` (16 px, `--line`) | ei ole | **uusi komponentti** `.exp` samoilla tokeneilla |
| "FY3 · PAINE" vihreä nimiö viivalla | `.mod-code`/`.eyebrow` (vihreä, kapitaali) | koodi ja otsikko erikseen | nimiö = `FY3` + `·` + aihe, CSS `text-transform: uppercase`; "viiva" = olemassa oleva `·`-erotin, ei uutta koristetta |
| Otsikko Fraunces lihavoitu | `.tile-start-title` (Fraunces 600) | sama | uudelleenkäyttö |
| Liukusäädin vihreä, arvo "10 m" | ei etusivulla; sim-paneelin `input[type=range]` | – | natiivi `input type=range` + `accent-color: var(--accent)`, kosketusalue ≥44 px (korkeus/padding), arvo vieressä |
| Painike tumma vihreä pilleri | `.tile-start .button` (`--accent`) | sama | uudelleenkäyttö |
| SVG-maisema 58 % | – | – | uusi, `herolib`-paletti; ks. 5D |
| Jatka-rivi vihreänharmaa, koodi+otsikko vasen, palkki keskellä, Jatka oikealla | `.tile-start` (`accent-soft` 60 %) | otsikko ja palkki pinottuna vasemmalla, painike oikealla | uudelleenasettelu |
| Moduuliruudukko 4×2 kerma | `.tile` | 4 saraketta, 183 px/rivi | tiivistys (#1394 tekee 5 saraketta; ks. 4) |
| FY9-nosto: hyvin vaalea salvia, ohut vihreä reunus, lakki, "Aloita kertaus" ääriviiva | `--accent-soft` #ecf5ee, `--accent`, `fy9.svg` | FY9 on tavallinen laatta ryhmän ensimmäinen | uusi kaista, ei uusia värejä |
| Salvianvihreä pyöreä muoto oikeassa yläkulmassa | `body:has(main.home)` blob | on jo | ei muutosta |

**Mockupin oletukset, joiden opettaja voi vahvistaa:** (a) lukema "199 kPa" on valkoinen suoraan veden päällä; pinnan lähellä vesi on
vaaleaa (`#bcdcf3`) ja valkoinen teksti ei täytä kontrastia → ehdotus: valkoinen teksti tummalla (`--fig-ink`) pillerillä, joka seuraa
anturia (päätös 4); (b) Jatka-rivissä ei näy "Tyhjennä" tai "Olet tässä:"; ehdotus: Tyhjennä säilyy hiljaisena tekstipainikkeena
(toiminnallisuus), "Olet tässä:" piilotetaan näkyvistä mutta jää ruudunlukijalle (päätös 5); (c) "FY3 · Luku 5" tarkoittaa lukua
**järjestysnumerolla 5 FY3:n opetusjärjestyksessä** (fy3-4 on viides slotti, koska fy3-13 on sijoitettu sen eteen): sama laskenta kuin
nykyisessä `site.chapter_n`.

## 4. Päällekkäisyys avoimiin töihin ja yhdistämisjärjestys

| Työ | Mitä koskee | Tila | Päällekkäisyys tämän kanssa | Ehdotus |
|---|---|---|---|---|
| **#1360** (82.1, `jatka.js` ankkuri) | `withStage`, vanhentunut tallennus | **yhdistetty** (HEAD 00be5016) | A rakentuu tämän päälle; `href = file#stage` on säilytettävä | ei toimenpiteitä; testit `test_jatka.py` (seitsemän vaihetta, 390/1280) säilyvät ja laajenevat |
| **#1394** (85.1, kompaktointi, CSS) | `.tiles` 5 saraketta ≥1100 px, ikoni 32 px koodin vieressä, `.home-intro` ja `.tile-start` tiiviimmät; `test_home.py` odottaa 5 saraketta | draft, opettaja hyväksyi B 392/397 | **suora**: 5 saraketta rikkoo "4×2"-vaatimuksen; sama `.tile-start` ja `.home-intro` | **yhdistetään ensin sellaisenaan** (hyväksytty, pieni); C muuttaa vain moduuliruudukon 4 sarakkeeksi (`ul.tiles:not(.local-tiles)`) ja jättää koulun ryhmän 5 sarakkeeseen (9 laattaa → 5 + 4). Vaihtoehto: pitää #1394 odottamassa ja sulauttaa C:hen; hylätty, koska #1394 on jo hyväksytty ja säästää työtä |
| **#1390** (81.2 B1, CSI-laatta, `local_courses.order`) | `CSI` sijoitetaan FY14:n jälkeen; teema, ikoni | draft, jaettu | **vähäinen**: lisää yhden laatan ryhmään; `order()` ei muutu FY9:n osalta | yhdistetään missä järjestyksessä tahansa ennen B:tä; B poistaa FY9:n ryhmästä ja käyttää samaa `order`-funktiota, ja `FY9`:n poiston jälkeen ryhmässä on 9 laattaa (FY10, FY14, CSI, TSC, LUMA, Kilparobo, Ahjo 1, Ahjo 2, Dronelabra) |
| **82.x** | 82.1 tehty; 82.2 (FY9-valmentajan jäännökset) ei koske etusivua; **82.5 etusivun ryhmittely: B 380 "ei nyt"**; 82.6 testilaajennus (320 ja 1366 px) kulkee mukana | – | **82.5 on päällekkäinen aihe**: valinnainen `group`-kenttä on hylätty; B käyttää omaa kenttää `front_band` (ei ryhmittelyä); 82.6:n 320/1366-asettelutesti on sama työ kuin E → **sulautetaan E:hen**, ei kahta kertaa | kirjataan tyojono.md:ään 82.6:n viittaus E:hen |
| **85.1** | sama kuin #1394 | – | – | ks. yllä |
| **CI-nopeutus (83.1)** | luonnos-PR:t ajavat kevyen CI:n; uusi selaintesti tarvitsee jaetut jobit (`ci_scope.py`, `ci_parallel.py`) | yhdistetty | D:n uusi `test_home_experiment.py` saa rivin `ci_scope.py`:hin ja omat jobit (ei yhtä askelta koko sivustolle, CLAUDE.md "CI tests only the changed pages") | huomioitu D:ssä |

**Ehdotettu yhdistämisjärjestys:** #1394 → (#1390 milloin tahansa) → **A → B → C → D → E**. Kaikki A–E ovat jaettuja (`site.css`, `build.py`,
`templates/`, `lang/`) ja siis **yksin ja yksi kerrallaan** (CLAUDE.md sääntö 3). D0 (kuvaehdotus, vain docs) voi kulkea
rinnakkain, koska se koskee vain `docs/briefs/`. Etusivu on `ci_scope`:ssa jaettu → PR-ajo testaa koko sivuston; main-ajo
`SMOKE`-sivut.

## 5. Toteutus PR-sarjana

Yleiset ehdot jokaiselle: ei muutosta `jatka.js`:n tallennusmuotoon (`ruukkilabra:<sivu>` `{done, of}`, `ruukkilabra:viimeisin`),
ei uutta edistymisseurantaa, ei uusia avaimia; ei evästeitä, ei pyyntöjä, ei kirjastoja; etusivu toimii ilman JavaScriptiä;
kuvakaappaukset ennen/jälkeen 390, 768, 1366, 1440 (`docs/audits/2026-12-1x-etusivu-evoluutio/`); `ci_env.py run` pakollinen paikallisesti.

### PR A – Jatka-rivi vaakariviksi (jaettu; ei uusia tekstejä)
- **Tiedostot:** `templates/site.css` (`.tile-start`), `templates/jatka.js` (vain DOM-pieni muutos, jos CSS ei riitä: ei logiikkaa), `scripts/test_home.py`, `scripts/test_jatka.py`.
- **Toteutus:** `.tile-start-text` saa `display: contents`; ruudukko `minmax(0,1.3fr) minmax(7rem,1fr) auto auto`: sarake 1 koodi (`.mod-code`) ja otsikko (`.tile-start-title`) pinottuna, sarake 2 `.tile-stage` (palkki + "vaihe 3/7 Teoria") pystykeskitettynä, sarake 3 **Jatka**, sarake 4 hiljainen **Tyhjennä**. Ilman edistymistä (Aloita): kaksi saraketta (`:not(:has(.tile-stage))`). Alle 700 px pinoutuu (koodi, otsikko, palkki, painike). Korkeus noin 56–64 px (nyt 128).
- **Teksti:** ei uutta. "Olet tässä:" (`site.home_here`) piilotetaan näkyvistä vain jos opettaja hyväksyy (päätös 5); teksti jää (`visually-hidden`) ruudunlukijalle. fi/en/fi-easy samoin.
- **Riippuvuus:** #1360 on mainissa; #1394 ensin (sama `.tile-start`-lohko).
- **Tallennus:** ei vaikutusta; `href` säilyy `file#stage`.
- **Testit:** `test_jatka.py` laajennetaan: kolme saraketta ≥1000 px; hrefit samat kuin ennen (vaihe 1:n ankkuri puuttuu edelleen); Aloita ensikävijälle; kesken/valmis/kaikki valmiit; kielet en/fi-easy.

### PR B – FY9-nosto (jaettu; yksi uusi teksti)
- **Tiedostot:** `scripts/build.py` (etusivun kokoaminen: FY9 pois `local_rows`ista, kaista moduuliruudukon jälkeen), `scripts/local_courses.py` (validointi uudelle kentälle), `local-courses.json` (`"front_band": true` FY9:lle), `templates/site.css`, `lang/{fi,en,fi-easy}.json`, `scripts/test_home.py`.
- **Toteutus:** `<a class="tile tile-band" href="FY9.html" data-chapters=…>` (yksi linkki, kuten laatat): lakki-ikoni (`module_icons.inline("FY9", 40)`), `.mod-code` "FY9", otsikko (kurssin `title`: "Fysiikan ylioppilaskertaus"; en "Physics Matriculation Examination Review"; fi-easy "Fysiikan YO-kertaus"), oikealla ääriviivapainike (`<span class="button button-outline">`, ei toista linkkiä). Tausta `--accent-soft`, reuna 1 px `--accent`, kulma `--card-radius`. DOM-järjestys säilyy: FY1…FY8, FY9, FY10… → Jatka-laskenta ennallaan. `jatka.js` lisää edistymisen (`a.tile[data-chapters]`) kaistan oikeaan reunaan painikkeen viereen. Ryhmästä FY9 pois: ei kahdesti (testi). Jakso `local_courses.label("FY9")` ja koulun luokitus (`school`, `status`, `coach`, `mixer`) säilyvät.
- **Uusi teksti (sanatarkasti):** `site.home_fy9_cta` — fi **"Aloita kertaus"**, en **"Start the review"**, fi-easy **"Aloita kertaus"**. (en: "Aloita kertaus" → toimeksiannon sana; ehdotus "Start the review".)
- **Riippuvuus:** A:n jälkeen (sama `home`-kokoonpano ja `test_home.py`-regexit); #1390 ennen tai jälkeen.
- **Tallennus:** ei vaikutusta.
- **Testit:** FY9 täsmälleen kerran etusivulla (`FY9.html`-linkki yksi); ei `local-tiles`issa; kaista heti moduuliruudukon jälkeen ja ennen koulun logoa; linkki `FY9.html`; en/fi-easy-otsikot; jatka.js laskee FY9:n luvut edelleen (`all`-järjestys testataan kiinteällä tallennuksella).

### PR C – Moduuliruudukko 4×2 ja tiivistys (jaettu; ei tekstejä)
- **Tiedostot:** `templates/site.css`, `scripts/test_home.py`, (`build.py`: `ul.tiles.modules`-luokka).
- **Toteutus:** `ul.tiles:not(.local-tiles)` 4 saraketta ≥1000 px; ikoni 32 px koodin ja otsikon vieressä (#1394:n sääntö), kysymys 13 px (jo hyväksytty); koulun ryhmä pysyy 5 sarakkeessa. 560–999 px: 2 saraketta (tabletti), alle 560 px: 1.
- **Korkeusbudjetti 1440×1000 (laskettu, tarkistetaan mittaamalla D:ssä):** yläpalkki 72; otsikko ja alaotsikko 72–215; koe 227–507 (280); Jatka 519–579 (60); ruudukko 591–821 (2 × 110 + 10); FY9-kaista 833–897 (64); koulun logo alkaa ~910. Kaikki kahdeksan korttia päättyvät ~821, kaista ~897 < 1000. Ilman C:tä (183 px/rivi) ruudukko päättyisi ~957 ja FY9 ylittäisi 1000.
- **Tallennus:** ei vaikutusta.
- **Testit:** `test_home.py`: sarakkeet 4/2/1 rajoilla 1000, 560; **1440×1000: FY8-rivin alareuna ≤ 1000 ja FY9-kaista ≤ 1000** (D:n jälkeen myös kokokorttineen); kortit samankorkuisia riveittäin; fontti ≥ 13 px.

### PR D0 – Kuvaehdotus (vain docs; ei koodia)
- **Valmis:** `docs/briefs/etusivu-evoluutio-d0/` (README, `lake.py`, SVG:t, `kuvaehdotus-<kesa|syksy>-1280.png` ja `-360.png`; v2: kaksi ilmettä, kesäjärvi ja syyskuun järvi, opettajan palautteen jälkeen). Sisältö: staattinen SVG 740 × 280 kolmella syvyydellä (0, 10, 20 m), leveä ja kapea (mobiili) versio, kolmella leveydellä. Opettaja hyväksyy kuvan (uusi kuva ei kuulu pysyvään hyväksyntään A2, CLAUDE.md "teacher-figure"). Voi kulkea rinnakkain A–C:n kanssa.

### PR D – Esiteltävä koe (jaettu; uudet tekstit ja kuva)
- **Tiedostot (uudet):** `etusivun-kokeet.json` (konfiguraatio), `scripts/home_experiment.py` (kuvan ja kortin generointi + fysiikan puhdas funktio), `templates/etusivukoe.js` (~80 riviä vanilla), `scripts/test_home_experiment.py`; **muutettavat:** `scripts/build.py` (osio ennen iso laattaa; `copy` listat r. 50, 1993, 2040), `templates/site.css`, `lang/{fi,en,fi-easy}.json`, `scripts/ci_scope.py` ja `ci_parallel.py` (uusi selaintesti), `templates/sw.js`/precache-lista tarvittaessa (offline: skripti ja JSON osana `SHARED`).
- **Konfiguraatio:**
  ```json
  {"rotate": "none", "experiments": [
    {"id": "pressure", "course": "FY3", "lesson": "fy3-4", "stage": "tutki",
     "depth": {"min": 0, "max": 20, "step": 0.5, "start": 10},
     "p0": 101, "rho": 1000, "g": 9.81}]}
  ```
  Kurssi, luku ja vaihe tarkistetaan buildissa `curriculum.json`:ia ja lukujen `data-stage`-ankkureita vastaan (virheellinen konfiguraatio kaataa buildin). Uusi koe = uusi rivi + oma `home_experiment.py`-piirtofunktio + tekstit; etusivun koodiin ei kosketa. **Viikkokierto** (päätös 3): kun `experiments` sisältää useita, `rotate: "weekly"` valitsee ISO-viikon mukaan `experiments[(viikko) % n]` (neljä riviä JS:ää, ei tallennusta); nyt vain yksi koe, joten kiertoa **ei toteuteta**, vain kenttä varataan.
- **Fysiikka:** kokonaispaine p = p₀ + ρgh. Toteutus kokonaisluvuilla (ei liukulukua): `n = round(2h)` (puolimetrejä), `p_Pa = 101000 + 4905·n`, **näytetty p = round(p_Pa / 1000) kPa**. Tarkistettu: yksikään arvo välillä 0–20 m ei osu tasan .5:een (ei pyöristyskiistaa). Odotetut: 0 → 101; 5 → 150 (150,05); 10 → 199 (199,1); 15 → 248 (248,15); 20 → 297 (297,2) kPa. Syvyyden esitys: kokonaisluku tai yksi desimaali pilkulla (`10`, `10,5`; en `10.5`), yksikkö "m" ohuella välilyönnillä.
  **Merkitsevät numerot:** p₀ = 101 kPa on annettu kolmella numerolla, ja lukema ≥ 100 kPa pyöristettynä kokonaisiin kilopascaleihin on kolme merkitsevää numeroa (sama kuin luvun esimerkki "219 kPa"). **Huom.:** lukion `sim.js` näyttää paineen yhdellä desimaalilla (`199,1`); etusivun koe näyttää kokonaisluvun, kuten toimeksianto vaatii. Eroa ei muuteta (sim.js on sidottu katselmointiin); asia kirjataan päätökseksi 7.
- **Kuva (SVG 740 × 280, viewBox):** vesipinta y = 84, mittakaava 8,5 px/m, 20 m ⇒ y = 254, pohja 270 (≈ 21,9 m; anturi ei koskaan pohjassa). Anturi on pallo (r = 9, `--fig-heat`) jonka **keskipiste** on mittauspiste y = 84 + 8,5·h; poiju (oranssi, pinnalla, x = 430); kaapeli poijusta anturille (`line`, y2 = anturin y); katkoviiva anturilta oikealle asteikolle (y = anturin y); asteikko x = 690, tikut 0, 5, 10, 15, 20 m, numerot 0 m · 10 m · 20 m; lukema pillerissä anturin vasemmalla puolella (`--fig-ink`-tausta, valkoinen teksti, ≥ 4,5:1 kaikilla syvyyksillä). Taivas `herolib.sky` (ICE→GLASS), pilvet `H.cloud`, kerroksittaiset kukkulat `H.hills`, männikkö `H.spruce`/`forest`, vesi `H.grad(WATER_LIGHT→WATER)` (tummuu syvyyden mukaan, staattinen), kivet ja vesikasvit pohjalla (`SAND`, `IRON`, `GOOD`). Kaksi asettelua samasta generaattorista: **leveä** (≥ 560 px) ja **kapea** 360 × 360 (mobiili; tekstit ≥ 14 px renderöitynä); CSS näyttää toisen, JS päivittää kaikki `.exp-lake`-elementit. Tekstikoko leveässä 17 yksikköä (≥ 12,5 px 1000 px:ssä, 17 px 1440:ssä).
- **Liike (päätös 6):** vain CSS-animaatio SVG:n ryhmillä (`transform`), ei JS-työtä liikkeen vuoksi. Vain poijun ryhmä keinuu pinnan päällä (translateY ±1,5 yksikköä, kallistus ≤ 2°, jakso 8 s; pivot pinnan tasolla); **kaapelin yläpää, anturi, mittausviiva, asteikko ja lukema ovat kiinteitä ja kulkevat vain liukusäätimestä**, joten keinunta ei voi vääristää mittausta (testi: anturin ja kaapelin koordinaatit samat animaation eri hetkillä). Pilvet ajelehtivat `translateX` 120 s lineaarisesti silmukassa, ryhmä leikattu kuvan reunoihin (ei layout-siirtymää, `overflow` SVG:n sisällä). Aaltoviiva: mukaan vain jos samalla jaksolla ja amplitudilla kuin poiju (muuten pois). `@media (prefers-reduced-motion: reduce)` ja `@media print`: ei animaatiota. Kortin ulkopuolella tai välilehden ollessa piilossa animaatio pysäytetään (`animation-play-state: paused`; ~10 riviä IntersectionObserver + `visibilitychange`, ei jatkuvaa JS:ää). Sensorin liike liukusäätimellä on heti, ilman siirtymää.
- **JS:** liukusäätimen `input` → `h` → sensorin `transform`, kaapelin `y2`, mittausviivan `y1=y2`, lukema ja pillerin sijainti, arvoteksti, `aria-valuetext` ("10 m, 199 kPa") ja kuvan `aria-label`. Ei `transition`ia arvoille (päivitys heti). Näppäimistö: natiivin sliderin nuolet ± 0,5, PageUp/PageDown, Home/End. Ei tallennusta, ei `localStorage`a, ei verkkopyyntöjä. Ilman JS:ää: kortti staattisena 10 m / 199 kPa, slider `disabled`, painike toimii (ei asettelusiirtymää; kuva ja kortti ovat buildissa valmiina).
- **Asettelu:** ≥ 1000 px kaksi saraketta 42 % / 58 %; 560–999 px pinottu (kysymys, kuva, ohjain); < 560 px kapea kuva, **slider heti kuvan alla**. Korkeus ≥ 1000 px ~ 280 px. `aspect-ratio`/`viewBox`-mitat estävät siirtymän.
- **Linkki:** `Avaa simulaatio` → `fy3-4.html#tutki` (`<section class="stage" id="tutki" data-stage="tutki">` on olemassa; suhteellinen osoite kuten Jatka, joten en/ ja fi-easy/ toimivat). **Huom.:** `#tutki` ohittaa Ennusta-vaiheen; ks. päätös 8.
- **Uudet tekstit (sanatarkasti; kaikki kolme kieltä, `T()`-avaimet `site.home_exp.*`):**

  | Avain | fi | en | fi-easy |
  |---|---|---|---|
  | `pressure.tag` (koodin perään, CSS-isoin) | Paine | Pressure | Paine |
  | `pressure.question` | Miten paine muuttuu, kun sukellat syvemmälle? | How does pressure change as you dive deeper? | Miten paine muuttuu, kun sukellat syvemmälle? |
  | `depth` (slider-nimiö) | Syvyys | Depth | Syvyys |
  | `open` (painike) | Avaa simulaatio | Open the simulation | Avaa simulaatio |
  | `pressure.alt` (kuvan nimi, `{h}`, `{p}`) | Järven poikkileikkaus: paineanturi on {h} syvyydessä ja paine on {p}. | Cross-section of a lake: the pressure sensor is at a depth of {h} and the pressure is {p}. | Järven poikkileikkaus: anturi on {h} syvyydessä. Paine on {p}. |
  | `valuetext` (`{h}`, `{p}`) | {h}, paine {p} | {h}, pressure {p} | {h}, paine {p} |

  Lukemat (`199 kPa`, `10 m`, asteikko `0 m`, `10 m`, `20 m`) ovat lukuja ja yksiköitä, eivät käännettäviä tekstejä; desimaalimerkki kielen mukaan. Aihenimiö "FY3 · PAINE" tuotetaan koodista (`FY3`) ja `pressure.tag`:sta. **A1-käännökset** (en, fi-easy) kulkevat pysyvän hyväksynnän alla vasta kun suomenkielinen teksti on hyväksytty.
- **Riippuvuus:** A, B ja C mainissa (korkeusbudjetti, `test_home.py`-regexit, `home`-kokoonpano); D0 hyväksytty.
- **Tallennus:** ei vaikutusta (slider-asentoa ei tallenneta; ei uutta avainta; ei `kaikki.js`-vientiä).
- **Testit:** ks. E.

### PR E – Testit ja viimeinen regressiokierros (jaettu, testit; ei sisältöä)
Osa testeistä kulkee A–D:n mukana (kullakin PR:llä oma osuutensa); E sulkee sarjan:
- `scripts/test_home_experiment.py`: (1) **kultainen taulukko** syvyydet 0, 0,5, 5, 10, 15, 19,5, 20 m → 101, 106, 150, 199, 248, 297 kPa Pythonissa ja selaimessa (min/keski/max); (2) konfiguraatio: kurssi, luku ja ankkuri `curriculum.json`:ssa ja sivun `data-stage`-listassa; (3) **SVG-geometria** laskettuna `home_experiment.py`:stä: anturin y = 84 + 8,5·h, kaapelin pituus = anturin y − poijun y, mittausviiva samalla y:llä, asteikon tikut 0/10/20 samassa mittakaavassa, kaikki tekstit viewBoxin sisällä, pilleri ei peitä anturia eikä asteikkoa millään syvyydellä; (4) näppäimistö (nuolet, Home/End), `aria-valuetext`, `prefers-reduced-motion` (animaatiot `none`), anturin ja kaapelin paikka muuttumaton animaation eri hetkillä, animaatio paused kortin ollessa ruudun ulkopuolella; (5) ei verkkopyyntöjä (Playwright request-lista) eikä `localStorage`-kirjoituksia koe-skriptistä.
- `test_home.py`: osioiden järjestys (otsikko → koe → Jatka → ruudukko → FY9 → logo+ryhmä → alatunniste); FY9 vain kerran; koulun ryhmässä 9 laattaa (CSI mukana, kun #1390 on mainissa); **leveydet 320, 360, 390, 640, 768, 1024, 1280, 1366, 1440, 1920**: ei vaakavieritystä, otsikko yhdellä rivillä ≥ 360 px, kosketusalueet ≥ 44 px, SVG-tekstit ≥ 12 px renderöitynä; **1440×1000: kaikki kahdeksan korttia ja FY9-kaista ruudulla**.
- `test_jatka.py`: kaikki edistymistilat (ei aloitettu, kesken, kaikki valmiit), vanhentunut tallennus, kolmella kielellä.
- Kuvakaappaukset 390/768/1366/1440 ennen/jälkeen (`screenshot.py`) ja avoimet ongelmat rehellisesti.
- 82.6:n 320/1366-laajennus tehdään täällä (ei erillistä).

## 6. Fysiikka ja kohdesivu (varmistettu)

- **Oikea luku:** `fy3-4` "Paine ja hydrostaattinen paine" kuuluu **FY3:een** (Energia ja lämpö; `curriculum.json` FY3 `lessons`, 5. slotti opetusjärjestyksessä, koska `fy3-13` on sijoitettu sen eteen; etusivun nykyinen "FY3 · Luku 5" tulee samasta numeroinnista). Koordinaattorin huomio oli oikea siinä, että FY3-moduulin nimi ei ole "Paine"; **"FY3 · PAINE" on kuitenkin oikea merkintä**: koodi on moduulin, aihe on luvun (merkintä = moduulikoodi + aihe, ei moduulin nimi). Muissa kokeissa sama kaava: FY5 · HEILURI (`fy5-9` luku 9), FY6 · OHMIN LAKI (`fy6-3`, luku 3), FY7 · INDUKTIO (`fy7-5`), FY8 · VALOSÄHKÖINEN ILMIÖ (`fy8-1`), FY2 · ENERGIAN MUUNTUMINEN (`fy2-2`). **Ei lukua** `curriculum.json`:ssa: FY1 "Mittakaavat" ja FY4 "Heittoliike" (FY4:n 17 sloteista ei yksikään ole heittoliike) → ennen näitä kokeita opettajan on nimettävä luku (päätös 9).
- **URL-käytäntö:** sivu `fy3-4.html` (ei kansiota; en: `en/fy3-4.html`, fi-easy: `fi-easy/fy3-4.html`); vaihe-ankkuri `#tutki`; sama tapa kuin Jatka (`withStage`: `file + '#' + stage`). `lesson.js` päivittää `ruukkilabra:viimeisin`:n myös avauksesta, joten koe-painikkeen jälkeen etusivun Jatka osoittaa tähän lukuun (olemassa oleva käyttäytyminen mille tahansa luvun avaukselle).
- **Esitys:** p = 101 kPa + 1000 kg/m³ · 9,81 m/s² · h. `sim.js` käyttää samoja arvoja (`P0 = 101`, `G = 9.81`, `H_MAX = 20`); sen syvyysaskel ja tiheys-liukusäädin ovat luvun sisällä, etusivun koe on kiinteä vesi (ρ = 1000). Tulokset: ks. kohta 5D. Desimaalipilkku suomeksi (`9,81`), piste englanniksi; yksiköt ohuella välilyönnillä; jos LaTeX tarvittaisiin (ei etusivulla, jossa ei ole KaTeXia), `test_notation.py` tarkistaa kuvan ja merkkijonot (ruudunlukijalle `aria-label` pysyy tavallisena tekstinä).

## 7. Päätöslista opettajalle (suositukset)

| # | Päätös | Suositus |
|---|---|---|
| 1 | Uusi tavoite (kahdeksan moduulikorttia + FY9 ruudulla 1440×1000) korvaa B 392:n "koulun ryhmä myös ruudulla"; ryhmä saa vierittyä näkyviin | **Kyllä** (ryhmä on kokeen ja FY9:n alla; sivun korkeus ~1500) |
| 2 | Yhdistetäänkö #1394 (5 saraketta) ensin sellaisenaan | **Kyllä**; C pitää ryhmän 5 sarakkeessa ja tekee moduuliruudukon 4 sarakkeeksi |
| 3 | Viikkokierto: toteutetaanko nyt | **Ei**, vain konfiguraatiokenttä; toteutus kun toinen koe on valmis (turhaa koodia ei lisätä) |
| 4 | Lukema: tumma pilleri + valkoinen teksti (kontrasti) vai suora valkoinen teksti veden päällä | **Pilleri** (pinnan lähellä vesi on vaaleaa; valkoinen teksti ei täytä 4,5:1) |
| 5 | Jatka-rivi: "Olet tässä:" piiloon näkyvistä (jää ruudunlukijalle), Tyhjennä säilyy hiljaisena painikkeena | **Kyllä** (mockupissa ei kumpaakaan; toiminnallisuus säilyy) |
| 6 | **Päätetty (opettaja, koordinaattorin välittämä 2026-12-13: "poiju ja pilvet voisi todella rauhallisesti liikkua")**: ambienttinen liike sallitaan tälle kortille (ohittaa 2026-11-13 -säännön tässä kohdassa). Poiju keinuu hyvin hitaasti ja pienellä amplitudilla (pysty- ja pieni kallistusliike, jakso 6–10 s), pilvet ajelehtivat (yksi läpikulku 90–180 s), vesipinnan aaltoviiva vain jos yhtä rauhallinen | Toteutus alla (5D "Liike"); `prefers-reduced-motion` pysäyttää kaiken |
| 7 | Lukema etusivulla kokonaisina kPa (3 merkitsevää numeroa) vaikka luvun sim näyttää `199,1` | **Kokonaisluku**; sim.js jää |
| 8 | "Avaa simulaatio" → `#tutki` (kuten toimeksianto) vai `#ennusta` (ennuste ennen havaintoa, luvun periaate "Inquiry first") | **`#tutki`** (toimeksianto; ensikävijä näkee simulaation heti); Ennusta on luvussa yhden vaiheen ylempänä |
| 9 | Tulevat kokeet: FY1 "Mittakaavat" ja FY4 "Heittoliike" eivät ole `curriculum.json`:n lukuja | opettaja nimeää luvun, kun näiden vuoro tulee |
| 10 | FY9-painikkeen teksti: fi/fi-easy "Aloita kertaus", **en "Start the review"** | hyväksyntä sellaisenaan; en on ehdotus |
| 11 | Kokeen kysymysteksti, slider-nimiö, `Avaa simulaatio`, kuvan nimi ja arvoteksti (kohta 5D, taulukko) | hyväksy fi; en ja fi-easy A1:n alla |
| 12 | Mobiilijärjestys: kysymys → kuva → slider (heti kuvan alla) → painike; Jatka-rivi koe-kortin jälkeen kuten työpöydällä | **Kyllä**; vaihtoehto "Jatka ensin" hylätty, koska uuden kävijän pitää nähdä ilmiö sekunneissa |
| 13 | Ensimmäisen PR:n aloitus: A–C ilman uusia tekstejä (paitsi B:n painike) ennen kuvahyväksyntää; D0 (pelkkä kuva) rinnalle | **Kyllä** |
| 14 | Kuva (D0) ja uusi kuvasanasto (järvi, poiju, anturi) hyväksytään ennen D:tä | pakollinen; ei A2:n piirissä |

## 8. Rajoitukset ja avoimet asiat (rehellisesti)

- Mockupia ei nähty; kohdan 3 oletukset ovat sanallisen kuvauksen varassa.
- Korkeusbudjetti (kohta 5C) on laskettu nykymittojen ja #1394:n tiivistyksen pohjalta; todellinen mitta tarkistetaan C:ssä ja D:ssä
  selaimessa, ja jos 1440×1000 ei riitä, kokokorttia (280 px) pienennetään ennen tiivistyksiä.
- Etusivun `T()`-merkkijonojen "ei lisätä tekstiä" -linja: uusia merkkijonoja on viisi (B:ssä yksi, D:ssä neljä); jokainen vaatii hyväksynnän.
- `test_notation.py`:n käytös etusivun SVG-teksteille (plain-text-arvot `199 kPa`, `10 m`) on varmistettava D:ssä; jos testi vaatii LaTeXia, etusivun kuvan arvot tehdään tavallisina `<text>`-elementteinä ja testille tehdään rajattu poikkeus (jaettu muutos, opettajan sana).
- CI: etusivu on `ci_scope.py`:n jaettu osa; D:n uusi selaintesti on lisättävä jobeihin (ei yhtä askelta koko sivustolle).
- Kuvat ennen-tilasta ovat `build.py fy3-4`-esikatselusta (preview/, ei CI:n `site/`); sisältö on sama, mutta ne eivät korvaa CI:n `site-preview`-liitettä.
