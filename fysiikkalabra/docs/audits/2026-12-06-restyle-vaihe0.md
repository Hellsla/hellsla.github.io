# Restyle ("Bento 3"), vaihe 0: päätökset, kumoutuvat säännöt, tekstit ja PR-jako

Suunnitelma, 2026-12-06. Ei muuta sivustoa: vain tämä dokumentti. Lähteet: koordinaattorin selvitys 2026-12-06 ja
opettajan vastaukset samassa keskustelussa (B 287, koordinaattori kirjaa `docs/hyvaksynnat.md`:hen). Tässä tarkistetut
tiedot ovat `main`ista 73fbeaf6. Kohta 3 (tekstit) ja kohta 5 (avoimet kysymykset) odottavat opettajan vastausta;
mikään teksti ei mene sivustoon ennen sitä (yleinen käyttöliittymälinja, opettaja 2026-11-14).

## 1. Opettajan päätökset (B 287, sanatarkat vastaukset lainausmerkeissä)

| # | Asia | Vastaus | Seuraus |
|---|---|---|---|
| 1 | Etusivun malli | "C"; "haluaisin että kaikki kurssit näkyvät" | Bento täydellä edistymisellä. Laatat: FY1–FY8, FY9, FY10, FY14, LUMA-tutor, Kilparobotiikka, Ahjo 1, Ahjo 2, Dronelabra (16 suomeksi). |
| 2 | Ensimmäinen vierailu | ok | Iso laatta "FY1, luku 1" ja Aloita-painike. |
| 3 | Moduuli valmis | ok | Valmis, kun kaikki julkaistut luvut on tehty; ruksi poistuu, jos uusi luku julkaistaan. |
| 4 | Ruoste | ok | Nykyinen `--copper` (#b85f2a); ei uutta tunnistetta. |
| 5 | Lukupalsta | "A" | 38 rem / 18 px säilyy. |
| 6 | Puhelimen vaihepainike pois | "ei" | "3/7 Tutki" -painike säilyy (B 267). |
| 7 | Vaiheiden johdantorivit | "ei" | Ei johdantorivejä (vaihe 4c pois). |
| 8 | Kompaktit tehtävärivit | "ei" | Ydintehtävät auki yhdessä kortissa (vaihe 4e pois). |
| 9 | Laskuesimerkin vaiheiden nimet | ok | Kaikkien vaiheiden nimet näkyvät etukäteen (vaihe 4d). |
| 10 | "Tällä tunnilla opit" kuvan alle | "ei" | Pysyy kuvan vieressä leveällä näytöllä (B 264; vaihe 4b pois). |
| 11 | Tumma sim-paneeli | ok | Vasta työjonon kohdan 53 jälkeen (vaihe 3c); kuva pysyy vaaleana. |
| 12 | Pikkukuvat vastausvaihtoehdoissa | "c, päätetään myöhemmin" | Ei nyt (vaihe 5 pois). |
| 13 | Koulun kurssit etusivulla | "suosituksin" | Dronelabra tavallinen linkitetty laatta (`dronelabra.html` on julkaistu); FY10 vain suomeksi; "Tulossa"-lista ja WIP-merkki pois. |
| 14 | Muiden jaksojen teemat | "suosituksin" | Kilparobotiikka, LUMA-tutor ja Ahjo pitävät oman teemansa sisäsivuillaan; vain etusivun laatta. |
| 15 | Luvun kuvat tiedostoina | "joo" | Luvun avauskuva julkaistaan erillisenä tiedostona. |

Pois jäävät: 4a (Käsitekortit), 4b, 4c, 4e ja vaihe 5. Jäljelle: 1a, 1b, 2, 3a, 3b, 4d; 3c myöhemmin.

## 2. Mitkä säännöt kumoutuvat ja mitkä eivät

### Kumoutuvat (korjataan samassa toteutus-PR:ssä, joka muutoksen tekee; "the step wins and the older sentence is corrected in the same pull request", `docs/decisions/design-audit-suunta-b.md`)

| Sääntö nyt | Missä | Kumoaa | PR |
|---|---|---|---|
| Etusivu mahtuu yhteen työpöytänäyttöön ("tiivistä etusivu", 2026-11-03); kaksi palstaa 700 px:stä; rivi = yksi linkki; "no counts or calls to action" | `docs/decisions/oppituntisivun-osat.md`, kappale "Every chapter gets automatically" (lause "The front page and the module pages compute…" – "…no counts or calls to action"); `build.py` l. 1694–1697 kommentti; `site.css` l. 183–200 kommentit ("no cards and no bars", "copper only a thin accent") | 1, 2 | 1a |
| "Tulossa dimmed" ja `curriculum.json` `"_front_page".coming` (lista on jo tyhjä) | sama kappale; `build.py` l. 623–625 `HOME_COMING`; `site.upcoming` etusivulla | 13 | 1a |
| WIP-merkki "Työn alla" otsikon vieressä (opettaja 2026-11-05) | `build.py` l. 1703–1704; `site.css` l. 207; avaimet `site.home_wip`, `site.home_wip_title` | 13 | 1a |
| Suunnitteilla olevat kurssit harmaina, ei linkkiä (opettaja 2026-11-04) | `build.py` `planned_row`, `plan-list`; `docs/decisions/kurssit-ja-jaksot.md`. Käytännössä lista on jo tyhjä: `_planned` = Ahjo 1, Ahjo 2, Dronelabra, ja kaikki kolme ovat `jaksot/ahjo/jakso.json`in `courses`-listassa, joten ne tulevat jo `ahjo_row`sta linkkeinä | 13 | 1a |
| "They never show a student's progress" (etusivu ja moduulisivut) | sama kappale; jo kerran rajattu Jatka-rivillä (P0-3) | 1 | 1b |
| Jatka on etusivulla **yksi rivi**; "Nothing shows before a chapter is started" | `docs/decisions/design-audit-suunta-b.md` kohta Jatka (P0-3); `templates/jatka.js`; `test_jatka.py` | 1, 2 | 1b (etusivu; moduulisivun rivi säilyy) |
| Merkki "never says a goal is reached" | sama kohta | 3 (moduulin ruksi) | 1b; ks. kysymys K2 |
| Laskuesimerkin vaiheen otsake "Vaihe i/n"; vain avatut vaiheet näkyvät | `build.py` `staged_example` l. 421–439; `lesson.example_step`; `site.css` `.step` | 9 | 4d |

`scripts/test_home.py`: kohdat, jotka toteutus-PR muuttaa (ei poisteta tarkistusta, vaan kirjoitetaan uuden päätöksen mukaiseksi):
- l. 5–9 ja 31–34 (docstring: kompakti etusivu, kaksi palstaa, "no counts", mahtuu 1440 × 900) → 1a.
- l. 110–112: kielletyt `class="bar"` ja `class="card` etusivun `<main>`issa → 1a (laatta) ja 1b (palkki). Muut kiellot (`mod-meta`, `mod-credits`, `kasitetakomo.html`, pakollinen/valinnainen) **säilyvät**.
- l. 113: "no lesson counts" → 1b: sallitaan vain selaimen kirjoittama "n/n lukua"; staattisessa HTML:ssä ei edelleenkään lukumääriä.
- l. 118–119: "no call to action" (`class="button"`) → 1b: sallitaan täsmälleen yksi painike (Aloita / Jatka); `featured`, `actions`, `quiet-link` säilyvät kiellettyinä.
- l. 120–122: johdannon regex vaatii `wip-badge`n → 1a.
- l. 236–246: `plan-list` ja ikonien lukumäärä → 1a (yksi ikoni laattaa kohti; laattoja 16 / 15).
- l. 419–421: koko etusivu ilman vieritystä 1440 × 900 ja 1920 × 1080 → 1a; ks. kysymys K1 (suositus: ensimmäinen näyttö näyttää ison laatan ja FY1–FY8; koko sivu saa vierittyä).
- l. 422–428: hover ja "Tulossa-rivi ei tummu" → 1a (Tulossa-osa pois; laatan hover ja kohdistus testataan).
- Docstringin l. 31–33 "rows at most 64 px and the question on one line" → 1a (laatan mitat kuvahyväksynnän mukaan).

`CLAUDE.md` (fysiikkalabra): kohta "Parts specified in `docs/decisions/oppituntisivun-osat.md`" säilyy; rivi "Design audit, direction B" saa lisäyksen (restyle: etusivu näyttää edistymisen, B 287); `## What this repo is` ei muutu. Juuren `CLAUDE.md` ei muutu.

### Eivät kumoudu
- **Lukupalsta ja tyyppiasteikko** (`CLAUDE.md` "Lesson page" kohta 1; `site.css` otsake): 38 rem, 18 px, tehtävät eivät rinnakkain (päätös 5).
- **Vaihepalkki**: sticky, alle 700 px yksi painike "3/7 Tutki" (B 267; `test_progress.py`). Vaihe 3b muuttaa vain ilmettä: ei uutta elementtiä, ei ruksia pilleriin.
- **Ei vaiheiden johdantorivejä** (kohta 5), **ydintehtävät yhdessä avoimessa kortissa** (kohta 8), **"Tällä tunnilla opit" kuvan vieressä** (B 264), **seitsemän vaihetta**, **Yritä ensin**.
- **Yleinen käyttöliittymälinja** (2026-11-14): jokainen uusi teksti tarvitsee luvan; siksi kohta 3.
- **Yksi teema**: tumma sim-paneeli (3c) on komponentti, ei tumma tila. **WCAG AA**, kohteet vähintään 44 px (etusivu) / 40 px (oppitunti), väri ei ainoa merkki.
- **Mitään ei lähetetä eikä tallenneta uutta**: edistyminen luetaan olemassa olevista `ruukkilabra:viimeisin` ja `ruukkilabra:<kieli><sivu>` {done, answered, of}; etusivu ei kirjoita mitään; Tyhjennä toimii kuten nyt. Tietosuojasivu ei muutu.
- **Moduulisivun rakenne**: teemarivit, Kuvalaatat (kaksi rinnakkain puhelimessa, kuusi 1280 px:llä), "3/7 vaihetta", loppulaatat; FY9, FY14 ja FY10 pitävät isot korttinsa. Vaihe 2 muuttaa vain pinnan (reunat, pyöristys, väli, ikoni).
- **Jaksojen omat teemat** (päätös 14; `jaksot/<id>/jakso.json` `theme`), **simulaatioiden oma fontti** (17 px, `site.css` otsake).
- Otsikko, `og:title`, kuvaus, ylätunnisteen linkit ja alatunniste ennallaan (`test_home.py` l. 114–125).

## 3. Uudet tekstit hyväksyttäväksi (ei lisätty sivustoon)

Haettu `lang/fi.json`, `en.json`, `fi-easy.json` (2971 avainta kussakin).

| Teksti (selvitys) | Jo olemassa? | Ehdotus fi | en | fi-easy | Huomio |
|---|---|---|---|---|---|
| "Olet tässä:" (ison laatan otsake, kun luku on kesken) | Ei. Lähin: `site.resume` "Jatka" | **Uusi** `site.home_here`: Olet tässä: | You are here: | Olet tässä: | Vaihtoehto ilman uutta tekstiä: otsaketta ei ole, painike "Jatka" riittää (K3). |
| Ison laatan sisältö "FY5 · Luku 4 · otsikko, vaihe 4/7 Teoria" | **On**: `site.chapter_n`, `site.resume_stage` (jatka.js) | ei uutta | – | – | Sama muoto kuin Jatka-rivillä. |
| Jatka-painike | **On**: `site.resume` "Jatka" / "Continue" / "Jatka" | ei uutta | – | – | `site.resume_go` "Jatka lukua" jää moduulisivulle. |
| Ensimmäisen vierailun painike "Aloita" | Ei sivustotason avainta (on vain `sims.fy2-1.aloita`, `koetila.start` "Aloita koe", `cards.ui.row_restart`) | **Uusi** `site.home_start`: Aloita | Start | Aloita | Laatan teksti "FY1 · Luku 1 · otsikko" koostuu olemassa olevista. |
| "n/n lukua" (laatan edistyminen) | Ei. Lähin: `site.state_stages` "%n/%of vaihetta", `js.ex_level_done` | **Uusi** `site.home_chapters`: %n/%of lukua | %n/%of chapters | %n/%of lukua | Selain kirjoittaa; näkyy vasta kun moduulista on tehty vähintään yksi luku (K4). en: "1/1 chapter", kun julkaistuja on yksi. |
| "Suoritettu" (moduuli valmis) | Ei. Lähin: `js.done_label` "Tehty", `cards.ui.done_title` "Valmis" | **Uusi** `site.home_done`: Tehty | Done | Tehty | Suositus "Tehty", ei "Suoritettu": sivusto ei arvioi suoritusta (K2). Ruksi + sana, väri ei yksin. |
| "Koulun omat kurssit" + lause | Otsikkona **on** `site.local_courses` "Lukiokohtaiset opintojaksot" / "School-specific courses"; nyt etusivulla otsikkona on koulun logo (alt = koulun nimi) | ei uutta; **ei lausetta** | – | – | Suositus: logolaatta pysyy otsikkona. Jos halutaan sanat: uusi `site.home_school` "Koulun omat kurssit" / "The school's own courses" / "Koulun omat kurssit" (K5). |
| "Tulostettavat vihkot" + lause | `site.booklets` "Vihkot" **on** (ylätunnisteen linkki) | **ei kuulu**: päätös 1 nimeää vain kurssit | – | – | Vihkot jää ylätunnisteeseen. Ei laattaa ilman eri päätöstä. |
| Laattojen Miksi-kysymys, koodi, otsikko | **On** (`content/<kieli>/courses.json`, `local-courses.json`) | ei uutta | – | – | |
| Laskuesimerkin vaiheiden nimet | **On sisällössä**, ei `lang/`issa: jokainen vaihe alkaa lihavoidulla nimellä. 108 lukua: Tunnetut ja kysytty, Periaate, Kaava ratkaistuna, Yksikkömuunnokset, Sijoitus, Tulos, Järkevyys; 5 lukua: lisäksi Voimakuvio (8 vaihetta). Ei yhtään vaihetta ilman nimeä | ei uutta | – | – | Build poimii nimen vaiheen alusta; ei kovakoodata seitsemää. |
| "Seuraava vaihe" | **On**: `lesson.example_next` "Näytä seuraava vaihe" / "Show the next step" | ei muutosta | – | – | |
| "Näytä koko ratkaisu" | **On** toisin sanoin: `lesson.example_all` "Näytä kaikki" / "Show all" | ei muutosta (suositus) | – | – | Muutos olisi tekstimuutos kolmeen kieleen; ei tarpeen. |
| "Vaihe i/n" | **On**: `lesson.example_step` | **poistuu näkyvistä** (numero + nimi korvaa) | – | – | Avain jää tulosteeseen, jos kuvahyväksyntä niin näyttää; muuten poistetaan. |

Yhteensä uusia avaimia enintään 4 (`home_here`, `home_start`, `home_chapters`, `home_done`), vähintään 3 (jos K3 = ei otsaketta). Etusivulta poistuvat: `site.home_wip`, `site.home_wip_title`, `site.upcoming` (etusivulla), `site.planned_courses`; avain poistetaan `lang/`ista vain, jos mikään muu sivu ei käytä sitä. Ruudunlukijalle ei erillistä aria-tekstiä: näkyvä teksti luetaan sellaisenaan.

## 4. PR-jako, järjestys ja arvio

Kaikki paitsi 0 koskevat jaettuja tiedostoja (`scripts/`, `templates/`, `lang/`): **yksi kerrallaan, yksin, yhdistetään ennen seuraavaa** (juuren `CLAUDE.md` sääntö 3). Jokainen PR: testit, kuvat `docs/audits/2026-12-..-restyle-<vaihe>/`, ja vanhan säännön korjaus samassa PR:ssä.

| PR | Sisältö | Tiedostot | Kuvahyväksyntä | Arvio |
|---|---|---|---|---|
| 0 | Tämä dokumentti | `docs/audits/` | ei | valmis |
| 1a | Etusivu staattisena ruudukkona: 16 laattaa (en ja fi-easy 15: ei FY10), logolaatta, ikonit ilman kermaneliötä (16 SVG:tä `assets/shared/module-icons/`), ison laatan paikka staattisena "FY1 · Luku 1" (ilman painiketta ja edistymistä), Tulossa ja WIP pois | `build.py` l. 620–670 ja 1694–1724, `site.css` l. 183–253, `module_icons`, `test_home.py`, päätöstiedostot | **kyllä**: 360, 390, 768, 1280, 1440 × fi, en, fi-easy; ikonit ennen/jälkeen | 1 istunto |
| 1b | Edistyminen: luvut laatan `data`-attribuuttiin (ei erillistä JSON-hakua: toimii offline ja ilman verkkopyyntöä), `jatka.js` laajennus (iso laatta: Aloita / Olet tässä + Jatka; laatan palkki ja "n/n lukua"; ruksi), uudet avaimet | `build.py`, `templates/jatka.js`, `site.css`, `lang/*.json`, `test_home.py`, `test_jatka.py` | **kyllä**: tilat tyhjä / kesken / moduuli valmis / kaikki valmiit, 360 ja 1280 | 1 istunto |
| 2 | Moduulisivut laattatyyliin (pinta; ruudukko ja sisältö ennallaan); luvun avauskuva erillisenä tiedostona (päätös 15), jota laatta käyttää | `build.py` (cardgrid), `site.css`, `test_home.py`, `test_chapter_nav.py` | **kyllä**: FY1, FY5, FY9, FY10 | 1–2 istuntoa |
| 3a | Oppituntisivu: vaiheiden ja tehtävien numeroiden ilme; ruoste vain ensimmäisen vastaamattoman tehtävän painikkeeseen | `site.css`, `templates/lesson.js` (yksi luokka), `test_inquiry.py`, `check_layout.py` | **kyllä**: fy1-1, fy5-6, yksi FY9-yksikkö; 360 ja 1280, avatut tilat | 1 istunto |
| 3b | Vaihepalkin ilme (sticky, sivupalsta 85 rem:stä, puhelimen painike säilyy) | `site.css`, `test_progress.py` | **kyllä**: 390, 768, 1280, 1690; sivunäkymä auki ja kiinni (kuten B 267) | 1 istunto |
| 4d | Laskuesimerkki numeroituna luettelona, kaikkien vaiheiden nimet näkyvissä; avaamaton vaihe näyttää vain nimen | `build.py` `staged_example`, `lesson.js`, `site.css`, testi | **kyllä**: 7 ja 8 vaiheen luku, tulostus | 1 istunto |
| 3c | Tumma sim-paneeli | – | kyllä | kohdan 53 (53.1–53.8) jälkeen |

Järjestys: 1a → 1b → 2 → 3a → 3b → 4d. Yksi PR kerrallaan, joten ilman odotuksia noin 6–8 työistuntoa; kuvahyväksynnät ja kohdan 53 jaetut PR:t (53.2, 53.8) ja 58.1 samassa jonossa ratkaisevat kalenteriajan. Malli: jaetut muutokset opettajan linjan mukaan (B 271: Fable jaetuille).

**Katselmoinnit.** 1a–3b eivät muuta oppituntien tekstiä, fysiikkaa eivätkä tehtäviä: `reviews.py` ei saa vanhentua (tarkistetaan jokaisessa PR:ssä `python scripts/reviews.py status` -ajolla ja CI:n `verify`llä); jos jokin vanhenee, PR pysähtyy. Visuaalinen ja toimituksellinen katselmointi jokaiselle; 4d muuttaa laskuesimerkin rakennetta jokaisessa 113 luvussa, joten se saa visuaalisen ja pedagogisen katselmoinnin kolmesta mallisivusta.

**Riskit.**
- **Sim-fontit**: p5 mittaa tekstinsä `body`ssa; 3a/3b eivät saa muuttaa `body`n tai `#sim`in fonttia, riviväliä tai kokoa. Testi: `sim_mobile.py`n ja simulaatiotestien kuvat ennen/jälkeen kolmesta sivusta.
- **Tulostus**: `site.css`ssä on 33 `@media print` -lohkoa. Laatat, palkit ja ruoste eivät saa tulostua taustoina; laskuesimerkki tulostuu kokonaan auki numeroituna. Jokaisessa PR:ssä PDF-kuva yhdestä sivusta.
- **Offline** (`sw.js`, `offline.js`, `test_offline.py`): 1b ei lisää verkkopyyntöä; erilliset kuvatiedostot (PR 2) kuuluvat välimuistilistaan, muuten moduulisivu on offline-tilassa ilman kuvia.
- **Saavutettavuus**: valkoinen teksti `--copper`-pohjalla on käsin laskettuna noin 4,5:1 eli rajalla; täytetyssä painikkeessa käytetään olemassa olevaa `--copper-ink`iä (noin 5,6:1) tai tummaa tekstiä. Mitataan toteutuksessa (ei uutta tunnistetta, päätös 4). Palkilla on teksti "n/n lukua", ruksilla sana; kohdistus näkyy laatassa; laatta on yksi linkki, painike ei ole linkin sisällä.
- **Kielet**: en ja fi-easy ilman FY10:tä (15 laattaa, `#unavailable-FY10` säilyy); Kilparobotiikalla ei ole fi-easy-tiedostoa (näyttää suomen). Pitkät englanninkieliset otsikot ja fi-easyn pidemmät Miksi-kysymykset: laatta ei saa leikata otsikkoa.
- **Siirtymä ilman välähdystä**: iso laatta on staattisessa HTML:ssä (FY1 · Luku 1), ja selain vaihtaa vain sen sisällön; laatan korkeus ei muutu. Ilman JavaScriptiä etusivu on täysi ja toimiva, ilman edistymistä.
- **Punainen `main`**: `site.css`-muutos testaa PR:ssä vain savutestin sivut; yhdistämisen jälkeen katsotaan `main`in ajo (sääntö 6) ja ennen 3a:ta ajetaan koko sivuston viikkoajo käsin.

**Testisuunnitelma** (jokainen PR, kolme kieltä): leveydet 360, 390, 768, 1280, 1440 (ja oppituntisivulla `check_layout.py`n omat 640, 1024, 1920); ei vaakavieritystä, otsikot leikkaamatta, kohteet ≥ 44 px, kontrasti ≥ 4,5:1. Etusivu: `test_home.py` (laattojen määrä kielittäin `site/`sta laskettuna, yksi linkki ja ikoni laattaa kohti, ei lukumääriä staattisessa HTML:ssä), `test_jatka.py` (tilat: tyhjä, kesken, luku 7/7, moduuli valmis, uusi luku julkaistu → ruksi pois, vanha tietue ilman `of`ia, Tyhjennä, estetty localStorage). Oppitunti: `test_inquiry.py`, `test_progress.py`, `check_layout.py` avatuin vihjein ja ratkaisuin; 4d: 7 ja 8 vaiheen luku, ei JavaScriptiä, tulostus. Aina: `test_offline.py`, `deploy_site.py`n tarkistus.

## 5. Avoimet kysymykset (suositus ensin)

- **K1. Saako etusivu vierittyä työpöydällä?** Suositus: **kyllä**; 1440 × 900:n ensimmäisessä näytössä näkyvät iso laatta ja FY1–FY8, koulun kurssit heti niiden alla. 16 laattaa ja iso laatta eivät mahdu yhteen näyttöön luettavina. Vaihtoehto: pakotetaan mahtumaan pienemmin laatoin (Miksi-kysymys pois laatasta).
- **K2. Valmiin moduulin sana.** Suositus: **"Tehty"** ja ruksi. "Suoritettu" kuulostaa arvioidulta suoritukselta, ja nykyinen sääntö on, ettei merkki väitä tavoitetta saavutetuksi.
- **K3. Ison laatan otsake "Olet tässä:".** Suositus: **mukaan** (yksi uusi teksti); se erottaa ison laatan kurssilaatoista. Vaihtoehto: ei otsaketta, pelkkä "Jatka".
- **K4. Näkyykö "0/12 lukua" aloittamattomassa moduulissa?** Suositus: **ei**; palkki ja luku näkyvät vasta ensimmäisen tehdyn luvun jälkeen, kuten moduulisivun "3/7 vaihetta" nyt. Koulun kurssit (FY9, FY14, FY10, jaksot): edistyminen vain niille, joilla on vaiheistettuja lukuja ja tietue; muut laatat ilman palkkia.
- **K5. Koulun kurssien otsikko.** Suositus: **koulun logo kuten nyt** (logolaatta), ei uutta otsikkoa eikä lausetta.
- **K6. Mikä on "tehty luku"?** Suositus: `done == of` (kaikki vaiheet, esim. 7/7), sama sääntö kuin moduulisivun ruksissa; vanha tietue ilman `of`ia ei ole tehty.
- **K7. Luvun kuva tiedostona (päätös 15): myös oppituntisivulle?** Suositus: **ei vielä**; tiedosto tehdään moduulisivun ja ison laatan käyttöön, ja oppituntisivun kuva pysyy sivun sisäisenä SVG:nä (kaavat `foreignObject`issa, ääneenluku ja `svgids.py` nojaavat siihen).
