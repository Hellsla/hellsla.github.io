# Löydettävyys ja itsenäinen opiskelu: kartoitus ja PR-sarjan suunnitelma (työjono 86.0, vaihe 1)

Toimeksianto sanatarkasti: `loydettavyys-2026-12-13.md`. Tämä on vaihe 1: kartoitus, päällekkäisyydet, PR-sarja, moottorin ja kartan suunnitelma,
päätöslista ja mobiilimittaukset. **Tässä PR:ssä ei ole koodia eikä sivun muutoksia.** Toteutus alkaa vasta, kun opettaja on hyväksynyt
suunnitelman ja koordinaattori on kirjannut sen B-riviksi (`docs/hyvaksynnat.md`, sääntö 5). Jokainen uusi opiskelijalle näkyvä teksti on
ehdotus ja vaatii B-hyväksynnän (yleinen käyttöliittymälinja 2026-11-14); poikkeus on hakukentän paikkamerkki, jonka opettaja antoi toimeksiannossa.

Lähteet: koodin ja datan lukeminen (`scripts/build.py`, `scripts/inquiry.py`, `templates/*.js`, `lessons/*/*/answers.py`, `content/fi/FY*/*/inquiry.json`,
`itsearvio/`, `rutiinit/`, `kortit/`, `valmentaja.py`), työjono (rivit 11b, 25, 40, 50, 51, 53, 58, 66, 69, 70, 73, 76, 78, 80, 82, 85), avoimet PR:t
(#1409 85.2, #1394 85.1, #1407 84.0, #1387 73.3, #1385 70.1, #1389 80.2, #1397 52.1, #1331 46.8) ja `docs/audits/2026-12-12-kayttavyyskierros/AUDITOINTI.md`.
Mobiilimittaukset ajettu tässä session paikallisella esikatselurakennuksella (`build.py fy3-4`, Playwright-Chromium); kuvat `loydettavyys-kuvat/`.
**Mitä ei ole ajettu:** FY9-sivut, englanti ja fi-easy, 768/1366/1920 px, hakua ja galleriaa ei ole vielä, joten niiden testit ovat toteutuksen työtä.

## 0. Yhteenveto (10 riviä)

1. **Sivustohakua ei ole.** `simulaatiot.html` ja `kaavat.html` ovat jo olemassa, mutta staattisia luetteloita ilman kuvia, ilman JS:ää ja ilman linkkiä etusivulta tai päävalikosta. Hakuja on kolme kapeaa (YO-sekoittimen suodatin `invfilter.js`, FY10:n pankki, Käsitetakomon aihevalinta).
2. **Jatka siitä mihin jäit on valmis** (`jatka.js`, 82.1 yhdistetty: ankkuri `#vaihe`, vanhentunut tallennus ohitetaan). Ei kehitetä uudelleen; 85.2 muokkaa vain sen asettelua.
3. **Mobiilissa on mitattu neljä todellista ongelmaa** (kohta 6): itsearvioinnin viisi tasoa ovat 49–70 px leveitä värilaatikoita ilman näkyvää nimeä (320–430 px); moduulisivulla on seitsemän näkyvää hallintapainiketta (+ piilotettu Peruuta tuonti) ja Jatka-laatta ennen lukuluetteloa (ensimmäinen luku alkaa y = 689–827 px); simulaatio ei mahdu vaakanäkymässä (568×320: piirtoalue 335 px > ikkuna 320 px); vaihepalkki, vaakavieritys ja kosketuskohteet ovat kunnossa (ei ylivuotoa, palkki 58 px).
4. **Virhekäsitysmoottori on toteutettavissa deterministisesti ilman uutta tehtäväkenttää**: `lessons/<kurssi>/<id>/answers.py` sisältää jokaisen vastauksen laskulausekkeena (`a["fy3-4-L1-01"] = 720 / 0.30`). Lausekkeen syntaksipuusta johdetaan väärät arvot rakennusaikana (`/`↔`*`, puuttuva neliö/juuri, yksikkökerroin). Mitattu: 2 279 vastausta, joista 318 (14 %) on yhden kerto- tai jakolaskun kahdesta tekijästä ja 597 (26 %) 2–3 operaation tulo/osamäärä-ketju; yhteensä noin 40 % (915) on koneellisesti johdettavissa sellaisenaan. Loput (summat, kutsut, monivaiheiset, kuva- ja taulukkotehtävät) vaativat käsin kirjoitetut `mistakes` tai jäävät yleiseen vihjeeseen.
5. **Tavoite→resurssi-kartta**: tavoitteilla (`tavoite-<n>`, 340 kpl, keskim. 2,98/luku) ei ole yhteyttä tehtäviin; sellainen vaatii uutta, katselmoitua metatietoa (sivutiedosto `kertaus/tavoite-yhteydet.json`, jo päätetty B 380 kohta 5). **Heti käytettävä varapolku:** luvun vaiheankkurit (`#tutki`, `#selita`, `#sovella`, `#exercises`) antavat suosituksen jokaiselle 114 luvulle ilman keksittyä sisältöä.
6. **Päällekkäisyys on suuri**: 82.4 on jo jonossa (itsearviointi → harjoittelu, rivi 25:n kanssa), 82.3 ja 66.3a/b koskevat oppituntinavigointia, 53.2/53.8/58.x simulaatioiden mobiilia, 85.2 etusivua, 50.x rastiarviointia. PR-sarja on rakennettu niin, että mikään osa ei tee kahdesti (kohta 2 ja 7).
7. **Ehdotettu sarja 86.1–86.13** (kohta 3): haku 86.1–86.3, itsearvioinnin tasonimet 86.4, moduulisivu 86.5, simulaatiokortit 86.6–86.7, virhekäsitys 86.8–86.10, tavoitesuositukset 86.11–86.12, 86.13 myöhemmin.
8. **Kolme päätöstä lukitsee muun**: (a) kumoaako toimeksianto 40.4:n ("valitun tason nimi rivin alla, yksi väririvi") ja 2026-11-12 päätöksen (ei Seuraavaksi-linkkiä vaiheiden välillä); (b) haun paikka ja uudet tekstit; (c) virhevihjeiden yleiset vai tehtäväkohtaiset tekstit (kohta 8).
9. **Mikä voi alkaa heti** (hyväksynnän jälkeen, ei uusia tekstejä): 86.1 hakuindeksin generaattori ja testit (näkymätön), 86.8 moottorin ydin ilman näkyviä tekstejä (vain `virhe.py check` ja kattavuusraportti), esikatselukuvien generaattori (86.6).
10. **Rehellinen rajaus**: pedagoginen katselmointi on pakollinen (kohta 4.7); kattavuusluvut ovat koodin muodosta laskettuja arvioita, ei tarkistettua oikeellisuutta; FY9 ei ole mukana moottorin ensimmäisessä vaiheessa.

## 1. Nykytila ja uudelleenkäytettävä

| Alue | On jo | Tiedostot | Puuttuu |
|---|---|---|---|
| Sivustohaku | ei | – | indeksi, UI, taivutus, synonyymit, kirjoitusvirheet |
| Suodatinhaku | YO-sekoitin (`#bank-filter`, osajono, sanojen AND), FY10 | `templates/invfilter.js` (126 r.), `scripts/mixer.py` `write_shards()` (laiska JSON-osien lataus) | taivutus, painotus, kokosivuston kattavuus |
| Kaavat | `kaavat.html` (moduuleittain, MAFY-nimet, "Luvuissa:"-linkit ilman vaiheankkuria) | `scripts/kaavahakemisto.py` `collect()`, `docs/<moduuli>/kaavanimet.tsv` | haku, linkit vaiheeseen, symbolit |
| Simulaatiot | `simulaatiot.html`: laatta = luvun otsikko + linkki `<id>.html#tutki`; 97 lukua (fi), 96 (en, fi-easy) | `scripts/simulaatiogalleria.py` (57 r.), `lang` `simulaatiot.*` | kuvat, kysymys, suodatus, koko näyttö ilman lukua |
| Käsitetakomo | `kasitteet.html`, JSON `kortit/fy1…fy8.json` (~195 kB), `kortit/en/`, aiheet ja oma pakka | `scripts/concept_cards.py`, `templates/kortit.js` | vapaa tekstihaku; huom. `kortit/fy3.json` ja `kortit/en/fy3.json` ovat täsmälleen samankokoiset (28 105 t): englannin tila tarkistettava |
| Sanasto | `glossary.json` 479 termiä, `lessons[]` ja `see_also[]` | vain kirjoittajan työkalu, ei sivustolla | viedään indeksiin synonyymeiksi (fi) |
| YO | `yo/tehtavat.json` 224 riviä, kaikki `luonnos`; ei sivua | `scripts/yo_index.py` | **ei haettavaa**; YO-kertaus = FY9-kurssisivu, `yo-sekoitin.html`, `FY9-valmentaja.html` |
| Jatka | `ruukkilabra:viimeisin`, `done`-lista, `withStage()`, vanhentuneen tallennuksen suodatus | `templates/jatka.js`, `scripts/test_jatka.py` | – |
| Vaiheet | 7 vaihetta: `herata` Pohdinta, `ennusta`, `tutki`, `selita` Teoria, `sovella` Esimerkit, `exercises` Tehtävät, `tarkista`; vaihe jää pois, jos sisältöä ei ole; paikallisilla kursseilla 6 vaihetta ja ankkurit `#s-<id>` | `scripts/inquiry.py:21,1062`, `templates/lesson.js:145-300`, `templates/jakso-vaiheet.js` | – |
| Sticky-vaihepalkki | `nav.toc` kiinteä, <700 px yksi nappi "3/7 Tutki", `aria-current="step"`, 3 px edistymisviiva (51.1 yhdistetty) | `lesson.js`, `test_stagebar.py` | edellinen/seuraava vaihe (poistettu tarkoituksella 2026-11-12), aktiivinen alaosio |
| Tehtäväpalaute | `flParse/flJudge/flMistake`: ok, "Lähellä", yleiset virheet (`sign`, `magnitude`, `time`, `kelvin`), tehtävän `mistakes`, "Ei aivan", `check_give_up` toisesta väärästä; vihjelamppu `hint_1–3`; `fl:attempt`-tapahtuma | `templates/virhe.js`, `lesson.js:69-103`, `inquiry.js:433-446`, `lang/fi.json` js-lohko | kaavaan sidotut virheet (kommentti `virhe.js`:ssä "17c PR 2") |
| Satunnaistetut rutiinit | formula + `virheet[{id, kaava}]` + virhekohtainen palaute, siemen, ei toistoa | `scripts/rutiini.py`, `templates/rutiini.js`, `rutiinit/FY1` (5), `FY9` (13) | FY2–FY8:lla ei ole |
| Itsearviointi | viisi tasoa `a` Osaan opettaa, `b` Osaan, `c` Osaan osittain, `d` Harjoittelen vielä, `x` Ei vielä; avain `ruukkilabra:itsearvio:<luku>` `{v:1, items:{tavoite-n:{level, history≤50}}}`; värit `--sa-a…x` | `scripts/inquiry.py:874 sa_fieldset()`, `templates/inquiry.js` osa 8, `omaarvio.js`, `siirto.js`/`edistyminen.js` (vienti/tuonti, validointi `^[a-dx]$`, `^tavoite-\d{1,2}$`) | näkyvä nimi, suositus |
| Valmentaja (FY9) | tehtäväindeksi `<yksikkö>#<id>`, `tier`, `comp`, `review` (päätelty linkeistä), `misconceptions`-ryhmät (tyhjä `kertaus/FY9.json`), tilasanat, puhtaat funktiot | `scripts/valmentaja.py`, `templates/valmentaja.js` | FY1–FY8:lla ei vastaavaa |
| Esikatselukuvat | ei; kuvauspohja: `scripts/screenshot.py`, `kartta_shot.py`, `_browser.py`, `test_sims.py` | – | generaattori, tallennuspaikka, rakennusliitos |
| Koko näyttö | `.sim-expand` (Fullscreen API + varakerros `.sim-expanded`, Esc) vain luvun sisällä | `templates/sim-embed.js:394-425`, `site.css:1394` | polku ilman lukua (`<id>.html#sim` + automaattinen laajennus; huom. Fullscreen API tarvitsee eleen, varakerros ei) |

Rakennus: `scripts/build.py` (2 050 r.), jaetut JS-tiedostot kolmeen listaan (`SHARED`, `expected`, kopiointi `:50`, `:1993`, `:2040`); kielet fi, en, fi-easy; `built_ids` suodattaa julkaisemattomat.

## 2. Päällekkäisyydet (ettei kehitetä kahdesti)

| Toimeksiannon osa | Jo jonossa / avoinna | Päätös tässä suunnitelmassa |
|---|---|---|
| 1 Haku | ei rivejä; YO-sekoittimen suodatin (69.4) on valmis | **uutta.** `invfilter.js`:n `norm()` ja osien lataus kopioidaan malliksi, ei muuteta |
| 1 Etusivun pikalinkit, kenttä | **85.2 (#1409, suunnitelma; toteutus ei alkanut)**, 85.1 (#1394 kompaktointi), B 407 (#1411) | 86 ei koske etusivun asettelua. 86.3 lisää vain kentän ja pikalinkkirivin **85.2:n valmiiseen paikkaan**, vasta kun 85.2:n toteutus-PR on mainissa; muuten jaettu `build.py` ja `site.css` törmäävät |
| 1 Jatka | 82.1 yhdistetty, 85.2 asettelu | **ei tehdä mitään**; ei kolmatta Jatka-toteutusta. Brief pyytää "viimeisin luku ja vaihe": on jo |
| 2 Galleria | 73.3 (/luvut: sim-lukumäärä), 53.x, 58.x (sim.js-muutokset) | galleria lukee `meta.json` `sim` kuten nyt; kortit eivät riipu 58.x:n `sim.js`-muutoksista, mutta esikatselukuvat on **luotava uudelleen**, kun sim.js muuttuu (`--if-stale`, kohta 3 PR 86.6) |
| 3 Virhekäsitys | 11c (FY9-vihjeportaat, valmis), 46.x (rutiinit, 46.8 auki), FY9 `misconceptions` tyhjä, 17c PR 2 | uusi moottori **laajentaa** `virhe.js`:ää ja käyttää rutiinien `virheet`-mallia (kaava + id + teksti); FY9-vihjeet säilyvät sellaisinaan, FY9 ei mukana ensimmäisessä vaiheessa |
| 4 Itsearviointi → harjoittelu | **82.4 (B 380 kohta 5: yhdistetään riviin 25; ei ennen 50.2:ta; `kertaus/tavoite-yhteydet.json`)**, 50.x (rastit, eri komponentti: rubriikit), 76.5/78.2 (FY9) | **86.11–86.12 korvaavat ja laajentavat 82.4:n**: sama tiedosto, sama sääntö, sama pilotti FY1. 82.4 merkitään siirretyksi riville 86.11; ei kahta komponenttia |
| 5A Mobiili-itsearviointi | 40.4 (#1020, viisi tasoa yhdelle riville, nimi rivin alla), 36 (väittämät) | 50.x koskee rubriikkirasteja, **ei** `sa-rate`-komponenttia; 86.4 muuttaa vain `sa-rate`:n. **Ristiriita 40.4:n kanssa → päätös 1** |
| 5B Oppituntinavigointi | **82.3** (vasta 66.3a/b:n jälkeen), 66.3a/b (Bento 3), 51.1 valmis | **ei omaa PR:ää**; mittaus (kohta 6) siirretään 82.3:n pohjaksi. Edellinen/seuraava-vaihe on hylätty 2026-11-12 → vain opettajan uusi päätös |
| 5C Moduulisivun painikkeet | 80.x (edistymisen vienti, QR #1389), #1341 (vienti/tuonti), 66.2 (laattatyyli hylätty 2026-12-08) | 86.5 koskee vain painikkeiden **ryhmittelyä valikkoon**, ei vienti/tuonti-logiikkaa; aloitetaan vasta kun #1341 ja 80.2 ovat mainissa |
| 5D Mobiilisimulaatiot | **53.2 (`sim_mobile.py`, ei tehty), 53.8, 58.1–58.11, 82.x** | **ei omaa PR:ää**: vaakanäkymän löydös (kohta 6) kirjataan mittariksi M5 riville 53.2; toteutus 53.2:n jälkeen |
| Roadmap 70.x | `tiekartta.py` (70.1 #1385) | 86-rivit lisätään tiekarttaan vasta 70.2:n `write`-komennolla; ei käsin |
| Luokkanäyttö 84 | – | ei kosketa |

## 3. PR-sarja 86.1 … 86.13

Jaettu = `scripts/`, `templates/`, `site/site.css`, `lang/`, `build.py`; sääntö 3: jaettu muutos yksin ja ensin. "Tallenne" = vaikutus localStorageen (vanhojen tallenteiden toimivuus pakollinen).

| PR | Laajuus | Tiedostot | Jaettu? | Riippuu | Uudet tekstit | Tallenne | Testit | Heti? |
|---|---|---|---|---|---|---|---|---|
| **86.1** Hakuindeksi | rakennusaikainen generaattori: `haku/<kieli>.json`, 3 kokoa/osaa; ei UI:ta | `scripts/haku.py`, `build.py` (kutsu + `expected`), `scripts/test_haku.py` (indeksin sisältö, kielet, relevanssi-golden) | **kyllä** | – | ei | ei | golden: "paine", "paineen", "lämpö/lämmön", "nopeus", "ρ", "kiihtyvyys" ja kirjoitusvirhe "kiihtyvys"; jokainen linkki on olemassa (`ankkuri ∈ vaiheet`) | **kyllä** |
| **86.2** Hakuliittymä | `templates/haku.js` (vain native-DOM): kenttä, `role="combobox"`, `aria-activedescendant`, nuolet, Enter, Esc, `/`-pikanäppäin vain jos päätös 3; sivu `haku.html`; päävalikon linkki | `haku.js`, `page.html`, `site.css`, `build.py`, `lang/` | **kyllä** | 86.1 | paikkamerkki (annettu), tyhjä tulos, ryhmäotsikot, aria-nimi (B) | ei | `test_haku_ui.py`: näppäimistö, kosketus, 320/360/390/430/768/1366/1920, fi/en/fi-easy, ei konsolivirheitä | ei: B |
| **86.3** Etusivun kenttä + pikalinkit | kenttä ja rivi Simulaatiot · Kaavat · Käsitetakomo · YO-kertaus **85.2:n paikkaan** | `build.py` etusivun osa, `site.css` | **kyllä** | 86.2, **85.2 toteutus** | pikalinkkien nimet (3 on jo olemassa; "YO-kertaus" uusi, päätös 6) | ei | `test_home.py` laajennus | ei |
| **86.4** Itsearvioinnin tasot nimin | `sa_fieldset()`/CSS: nimi näkyviin, 320 px: 2 saraketta (3+2), valittu tila (reuna + merkki, ei pelkkä väri), `aria-checked`/`aria-live`-kuulutus | `inquiry.py`, `site.css`, `inquiry.js`, `test_itsearviointi.py`, `check_layout.py` (+320) | **kyllä** | päätös 1 | ei (nimet ovat jo `lang`issa: `sa.*`) | **ei muutu** (`level` a–d,x ja arvot ennallaan) | sisältää vanha-tallenne-testin; kontrasti; kosketusalue ≥44 px | kyllä, jos päätös 1 = kyllä |
| **86.5** Moduulisivun ryhmittely | kolme päätoimintoa näkyviin, kuusi tiedosto- ja varmuuskopiopainiketta yhteen suljettuun `details`-valikkoon; lukuluettelo ennen sitä | `build.py` moduulisivu, `edistyminen.js`, `siirto.js`, `site.css` | **kyllä** | #1341, 80.2, 85.2 | valikon otsikko (B; vaihtoehto: olemassa oleva "Tallenna työ tiedostoon"-sana?) | ei | `test_jatka.py`, `test_share.py`, `test_palautus.py` (kaikki toiminnot vielä toimivat) | ei |
| **86.6** Esikatselukuvat | generaattori `scripts/sim_esikatselu.py`: lataa `preview/<id>.html`, odottaa `simState`, kuvaa piirtoalueen alkutilassa, tallentaa `assets/pics/sim-esikatselu/<id>.webp` (arvio 97 × ~10 kB), `--if-stale`; ei ajoa simulaatioita galleriassa | `scripts/sim_esikatselu.py`, `build.py` (`assets`-lista), `test_sim_esikatselu.py` | **kyllä** | – (53.2 ja 58.x päivittävät kuvat) | ei | kuva olemassa jokaiselle `sim: true` -luvulle, ≤ 20 kB, kuvasuhde 3:2 | **kyllä** |
| **86.7** Galleria uusiksi | kortti: kuva, otsikko, moduuli · luku, kysymys (`hook.question`; lyhyt nimi vain jos päätös 5), **Avaa simulaatio**, **Koko näyttö**, **Siirry lukuun**; suodatin moduuli/aihe + haku (indeksin tyyppi `sim`) | `simulaatiogalleria.py`, `sim-embed.js` (`?koko=1` → `.sim-expanded`), `site.css`, `lang/` | **kyllä** | 86.1, 86.2, 86.6 | "Avaa simulaatio", "Koko näyttö", "Siirry lukuun", suodattimet (B) | ei | `test_galleria.py`: ei yhtään käynnissä olevaa simulaatiota galleriassa (verkkopyyntöjen lukumäärä), koko näyttö + poistumisnappi, 320–1920 px | ei: B |
| **86.8** Virhemoottorin ydin | `scripts/virhe_saannot.py`: kaava answers.py:stä, ehdokkaat, riittävän näytön tarkistus; data sivulle `data-wrong`; `virhe.js` `flDiagnose`; ei näkyviä uusia tekstejä (käyttää olemassa olevia yleisiä) | `virhe_saannot.py`, `build.py`, `virhe.js`, `lesson.js`, `rutiini.js`, `test_virhe_saannot.py` | **kyllä** | – | ei | ei | kultaiset taulukot (kohta 4.5), kattavuusraportti, väärien positiivisten testi | **kyllä** |
| **86.9** FY3-pilotti, tekstit | 8–10 virhetyyppiä × 3 vihjeporrasta, fi/en/fi-easy, FY3:n 326 vastauksesta diagnosoitavat | `lang/` + sivutiedosto `kertaus/virhevihjeet.json` (ei `exercises.json`, ettei katselmointi vanhene) | **kyllä** (lang) | 86.8, B-tekstit | kyllä (kaikki) | ei | edellä + pedagoginen katselmointi (4.7) | ei: B |
| **86.10a–h** Kurssit FY1, FY2, FY4–FY8 | kattavuus kurssi kerrallaan; vain datatiedosto + `mistakes`-täydennykset; saman kurssin työt peräkkäin | `kertaus/virhevihjeet.json`, `exercises.json` (vain käsin `mistakes`) | kurssikohtainen | 86.9 | kurssikohtaiset poikkeukset | ei | sama | ei |
| **86.11** Tavoite→resurssi-kartta, pilotti FY1 | `kertaus/tavoite-yhteydet.json` + `scripts/tavoite_yhteydet.py` (generoi varapolun kaikille luvuille, tarkistaa viitteet) | uusi sivutiedosto + skripti | kyllä (skripti) | **50.2**, päätös 7; **korvaa 82.4:n (a)–(b)** | ei | ei | `check`: jokainen viite olemassa; `tavoite-n` ↔ `learn`-pariteetti (nyt 111/114) | osin: varapolun generointi |
| **86.12** Suositus tavoitteen alle | valittu taso → yksi ehdotus + 1–2 painiketta tavoitteen alla, vanhojen laattojen tyyli | `inquiry.js`, `inquiry.py`, `site.css`, `lang/` | **kyllä** | 86.4, 86.11 | 5 ehdotusta × 3 kieltä + painikkeet (B) | **ei** (lukee `itsearvio:<luku>`, ei kirjoita uutta avainta) | golden: viisi tasoa × pilotin tavoitteet; vanha tallenne | ei |
| **86.13** Laajempi adaptiivinen harjoittelu | FY1–FY8 "seuraava tehtävä" Valmentajan mallilla | – | – | 86.8–86.12 + opettajan päätös | – | todennäköisesti uusi avain | – | **myöhemmäksi** |

Mobiilin 5B (lukunavigointi) ja 5D (simulaatio) eivät ole omia PR:iä: ne kuuluvat riveihin 82.3 ja 53.2 (kohta 2).

## 4. Virhekäsitysmoottori: suunnitelma

### 4.1 Lähtötieto ja miksi se riittää
Tehtävillä ei ole parametreja eikä siementä: annetut arvot ovat vain LaTeX-tekstissä (`exercises.json` `text`). Sen sijaan **jokainen vastaus on laskettu `answers.py`:ssä lausekkeena**
(`a["fy3-4-L1-01"] = 720 / 0.30  # p = F/A = 2400 Pa`; `a["fy1-5-L2-01"] = 54 / 3.6 * 14`). Lauseke on jo tarkistettu (lint vertaa `exercises.json`:iin), joten moottori ei lisää uutta
totuutta vaan johtaa siitä. Satunnaistetuissa rutiineissa (`rutiinit/`) kaava, muuttujat ja `virheet[{id, kaava}]` ovat valmiina; sama sääntösto toimii siellä muuttumatta.

### 4.2 Ehdokasarvojen johtaminen (rakennusaikana, ei `eval`ia selaimessa)
`virhe_saannot.py` jäsentää lausekkeen (`ast`), tuottaa ehdokasarvot ja kirjoittaa ne sivulle `data-wrong='[{"id":"kerto-jako","v":216},…]'`. Selain vertaa vain lukuja. Perheet ja sääntö:

| Perhe | Sääntö (rakenne → ehdokas) | Luotettava kun |
|---|---|---|
| `kerto-jako` | jakolasku korvataan kerto- ja päinvastoin (`F/A`→`F·A`; `s/t`→`s·t`) | lauseke on yksi `*` tai `/` kahden lehden välillä (318 kpl, 14 %) tai ketju, jossa ehdokas poikkeaa >5 % vastauksesta |
| `kaanteinen` | osamäärä väärin päin (`A/F` jne.) | sama; vain jos ehdokas ≠ `kerto-jako`-ehdokas (±4 %) |
| `yksikko` | puuttuva tai kaksinkertainen kerroin: 10^±1…±9 ja 3,6, 60, 3600, 100, 1000 vain jos tehtävän yksikkö/etuliite sitä edellyttää (`unit`, lausekkeen vakiot, `Muunnokset`) | kerroin on tarkka kymmenpotenssi **ja** yksikkö on etuliitteellinen; muuten yleinen `magnitude` |
| `potenssi` | neliö unohtuu / liikaa, juuri unohtuu (`½mv²`→`½mv`) | lausekkeessa on `**` tai `sqrt` (osa ketjuista) |
| `merkki` | `−vastaus` | jo olemassa `flMistake` (ei muutosta) |
| `suure` | lähisuureen kaava: massa ↔ paino (`m` ↔ `m·g`), voima ↔ paine, nopeus ↔ keskinopeus | vain kun lauseke sisältää vakion `g` tai sama muuttuja kahdessa kaavassa; **käsin merkittävä** `mistakes` |
| `suhde` | suhteellinen päättely: kaksinkertainen→×2 neliön sijaan | ennustetehtävät, joilla on `choices` ja optiokohtainen palaute: **jo katettu** optiopalautteella (651 valintatehtävää + 358 monivalintaa), ei moottoria |
| `ratkaisu` | kaavan ratkaisu väärin (`F=pA`→`A=pF`) | vain kun `solutions.md`:n Kaava-rivi ja lauseke on kahdesta tekijästä; tarkka lista kaavoittain, käsin |
| `suuruus` | 10^k-virhe | jo olemassa `flMistake` `magnitude` |

Mitä moottori **ei** yritä: summat ja erotukset (`620 − 380`, 250+260 vastausta), `round`/`sum`/`max`-kutsut, kuvaajan lukeminen, taulukkotehtävät, sanalliset perustelut, järjestämis- ja väitetehtävät.

### 4.3 Riittävä näyttö (tarkka sääntö)
Olkoon `b` tehtävän nykyinen hyväksymiskaista (`flJudge`: max(2 %, tol, puoli viimeistä numeroa)), `v` oppilaan arvo, `w_i` ehdokkaat.
1. **Vastaus väärä** (`state = no`; "Lähellä" ja oikea eivät saa moottoripalautetta).
2. **Täsmäys:** `|v − w_i| ≤ b_i`, missä `b_i` lasketaan samalla kaistalla kuin vastauksellekin.
3. **Yksiselitteisyys:** täsmää täsmälleen yksi perhe. Jos kaksi perhettä täsmää, tai `w_i` on toisen perheen kaistan sisällä, palaute on **yleinen** (nykyinen `check_retry`, ei perhekohtaista).
4. **Erottuvuus:** `|w_i − vastaus| / vastaus > 5 %` ja `w_i` ei ole `merkki`/`magnitude`-ehdokkaan kaistalla (näille on oma viesti).
5. **Raja kohti "riittävä näyttö":**
   - Perhe `kerto-jako`, `kaanteinen` (A-taso): **yksi yritys riittää**, jos ehdokas on yksiselitteinen (säännöt 1–4) ja tehtävässä on tasan kaksi tekijää. Satunnaisosuman todennäköisyys on pieni (ehdokas poikkeaa >5 %, kaista 2 %).
   - Perhe `yksikko` tarkalla kymmenpotenssilla ja etuliitteellisellä yksiköllä: yksi yritys riittää.
   - Perheet `potenssi`, `suure`, `ratkaisu` ja ketjut ≥3 operaatiota (B-taso): **vaaditaan sama tunniste kahdesti** tai ehdokas, jonka muut ketjun ehdokkaat eivät lähde 10 %:n sisälle; muuten yleinen vihje.
   - Kaikki muu: yleinen vihje (nykyinen).
6. **Ei koskaan:** tulostetaan ehdokasarvo, oikea vastaus tai `answer`; vihje viittaa vain suureisiin ja käsitteeseen.
7. **Rakennusaikainen kattavuusraportti** (`virhe_saannot.py report`): per tehtävä diagnosoitavat perheet, törmäävät ehdokkaat (jolloin perhe pudotetaan), tehtävät ilman perhettä. Kuuluu CI:hin; luku julkaistaan PR:ssä, ei arvata.

### 4.4 Vihjeportaat ja ratkaisusäännöt
`virhe.js`/`lesson.js` pitävät laskurin muistissa (nykyisin `tries`, ei tallenneta). Ehdotus: (1) ensimmäinen väärä, tunnistettu virhe: käsitekysymys (esimerkki toimeksiannosta); (2) toinen: täsmällisempi ("mitä tapahtuu nimittäjälle…") — **samalla** nykyinen `check_give_up` ("Vastaus ja ratkaisu löytyvät alta"); (3) kolmas: periaate/kaava, linkki luvun `#selita`-kohtaan ja `#sovella`-esimerkkiin (olemassa olevat ankkurit). Tunnistamaton virhe: nykyinen yleinen viesti, ei porrasta. "Yritä ensin" ja `exact`-tehtävät (25 kpl, ei "Lähellä"-kaistaa) säilyvät; `?ratkaisut=1` ennallaan. **Ristiriitakohta, päätös 8:** nykyinen malli avaa vastauksen toisen yrityksen jälkeen, joten porras 3 näkyisi vasta kolmannessa yrityksessä, kun vastaus on jo avoinna. Vaihtoehto A: porras 3 näytetään vain yhdessä vastauksen kanssa; B: nykyisen `check_give_up`-kynnyksen siirto kolmanteen yritykseen (muuttaa vanhaa päätöstä).

### 4.5 Golden-testit ja satunnaistetut tehtävät
- `fy3-4-L1-01` (F=720 N, A=0,30 m², vastaus 2400 Pa): ehdokkaat `kerto-jako` 216, `kaanteinen` 0,000417; arvo 216 → palaute "kerto-jako", porras 1 (toimeksiannon teksti); arvo 2000 → yleinen; arvo 2 400 000 → `magnitude`; arvo −2400 → `merkki`.
- `fy1-5-L2-01` (54 km/h · 14 s = 210 m): ehdokkaat 756 (`yksikko`, ei muunnosta, kerroin 3,6) ja 54/3,6 = 15 (`kerto-jako`-sukuinen, unohtui kertoa); sama arvo ei saa täsmätä kahteen.
- Rutiinit (`fy1-r-sijoitus`): ehdokkaat tulevat jo `virheet`-listasta; moottori vain kytkee porrastetut tekstit `virheet`-tunnisteisiin. Parametrit ovat tehtäväinstanssin omat, joten vihje toimii jokaiselle satunnaisarvolle.
- Satunnaiskoe: 10 000 satunnaista väärää arvoa per tehtävä; osuvien osuus ja kaksoisosumat raportoidaan; kaksoisosuma = bugi.

### 4.6 Otanta FY1–FY8 (mitattu, ei tarkistettu)
2 279 vastauslauseketta (FY1 162, FY2 162, FY3 326, FY4 340, FY5 329, FY6 310, FY7 325, FY8 325). Muoto:
- yksi kerto/jako kahden tekijän välillä: **318 (14 %)**; FY1 41, FY2 38, FY3 37, FY4 35, FY5 43, FY6 59, FY7 25, FY8 40;
- 2–3 operaation tulo/osamäärä (ei summia, ei kutsuja): **597 (26 %)**; FY3 100, FY7 106, FY8 99, FY6 84, FY5 82;
- loput (summat/erotukset ~25 %, `round/sum/max`-kutsut ~14 %, ≥4 operaatiota, kuva-, taulukko- ja valintatehtävät): ei koneellista johtamista.
Todellinen diagnosoitavuus on pienempi, koska osa ehdokkaista karsiutuu törmäyksissä (säännöt 3–4); **tarkka luku tulee 86.8:n raportista**. Esimerkkeinä jo valmiina: `inquiry.json`:n 226 numeerista tehtävää (kaikilla `hints` ja `mistakes`, yht. 518 virhettä), 7 `mistakes`-riviä `fy8-8`:ssa, FY1 (5) ja FY9 (13) rutiinipohjaa.
Ensimmäinen laajuus: FY3 (pilotti: toimeksiannon esimerkki on FY3-4:stä) + FY1 (rutiinit) → muut kurssit 86.10.

### 4.7 Pedagoginen katselmointitarve
- Jokainen vihjeteksti (3 porrasta × perhe × 3 kieltä) kulkee `pedagogy-reviewer`in ja `science-reviewerin` kautta; porras 1 ei saa paljastaa menetelmää, vaan kysyä.
- Perhekohtainen yleisteksti vs. tehtäväkohtainen: yleinen teksti voi olla väärä tietyssä tilanteessa (esim. "pinta-ala suurenee, joten paine…"); siksi tekstit sisältävät suureen nimen vain tehtävän `kaava`-merkinnästä (päätös 8).
- Opettajan otoskatselmointi: raportti 30 satunnaista (tehtävä, väärä arvo, perhe, teksti) -riviä per kurssi ennen yhdistämistä.
- `fi-easy`-tekstit erikseen (NOTES §12).

## 5. Tavoite→resurssi-kartta

### 5.1 Käytettävä metatieto
`learn[]` (340 tavoitetta, 114 lukua), positiivinen tunniste `tavoite-<n>`; vaiheet ja ankkurit (`#herata #ennusta #tutki #selita #sovella #exercises #tarkista`); `inquiry.json` aktiviteettien tunnisteet (`simulaatio`, `exp-n`, `theory` `sections`, `example`, `siirto`); tehtävien `id`, `level`, `core`, `kind`; `meta.json` `prerequisites`, `sim`; `esitiedot`/`prior` (kirjoitettu "(luku *…*)"); Valmentajan `review`-päättely linkeistä (`_activity_links`).
Pariteetti: `itsearvio/<kieli>.json`:n väittämien määrä = `learn`-määrä **111/114** luvussa; kolme vaatii korjauksen ennen avainta `(luku, tavoite-n)`.

### 5.2 Taso → suositus (toimeksiannon sääntö; varapolku ilman kartan rivejä)
| Taso (tallenne) | Suositus | Kohde tavoitteen riville | Varapolku (aina saatavilla) |
|---|---|---|---|
| `d` Harjoittelen vielä | palaa ilmiöön / simulaatioon | `tutki`-aktiviteetti tai `exp-n` | `#tutki` (97/114 luvussa on simulaatio); ei simulaatiota → `#herata` |
| `c` Osaan osittain | ohjattu esimerkki | `example`-vaihe | `#sovella` (114/114) |
| `b` Osaan | itsenäinen tehtävä | tavoitteen `perus`/`soveltava`-tehtävät | `#exercises` ("ydintehtävät") |
| `a` Osaan opettaa | haastava siirtotehtävä | taso 3 -tehtävä tai `siirto` | `#exercises` taso 3 -laatikko; ei sellaista → ei suositusta |
| `x` Ei vielä | teoria / esitieto | `#selita`, `prior`-lukulinkki | `#selita` |
Suositus on ehdotus, ei lukitse mitään; "osaan"-luottamus ei ole osaamista: teksti ei väitä sitä, ja kun luvun `ruukkilabra:tarkistettu`-tieto näyttää ristiriitaa (taso `a`, mutta tehtävät väärin), suosituksen ensimmäinen rivi voi olla esimerkki (**vain jos opettaja hyväksyy**, päätös 7). Ei kirjoiteta mitään uutta tallenteeseen; historia, vienti ja tuonti ennallaan.

### 5.3 Kartan tiedosto
`kertaus/tavoite-yhteydet.json` (B 380 kohta 5): `{luku: {"tavoite-1": {tutki:[id], esimerkki:[id], perus:[tehtävä-id], itsenainen:[…], siirto:[…]}}}`; ei koskaan `exercises.json`:iin (katselmointitiivisteet). Generaattori luo oletuksen kaikille 340 tavoitteelle varapolusta; vain todennetut poikkeukset (kirjoitettu käsin, katselmoitu) ohittavat sen. `tavoite_yhteydet.py check` hylkää kuolleen viitteen, tuntemattoman ankkurin ja pariteettivirheen. Valmentajasta käytetään: avainkäytäntöä `<luku>#<id>`, sivutiedostomallia, `review`-päättelyä, puhtaiden funktioiden rakennetta; ei FY9:n soluja eikä tilasanoja.
Kattavuus ennen karttatyötä: **114/114 lukua** varapolulla (taso `x`, `c`, `b`); `d` 97/114 (muuten `#herata`); `a` vain luvuissa, joissa on taso 3 -tehtävä (laskettava 86.11:ssä).

## 6. Mobiilimittaukset (ennen-tila)

Mittauspohja: `fy3-4` (luku, jossa on kaikki osat) ja `FY3.html`, `build.py fy3-4`, Chromium, `is_mobile`, kosketus. Kuvat: `loydettavyys-kuvat/`.
Kaikki neljä leveyttä: **ei vaakavieritystä** (luku ja moduulisivu: ylivuoto 0 px), **ei konsolivirheitä**.

| # | Löydös | 320 | 360 | 390 | 430 | Kuva |
|---|---|---|---|---|---|---|
| M1 | **Itsearvioinnin viisi tasoa ovat pelkkiä värilaatikoita.** `.sa-short` (nimi) on piilotettu kaikilla leveyksillä; laatikko 44 px korkea ja **49 / 57 / 62 / 70 px leveä**, ei tekstiä; nimi näkyy vasta valinnan jälkeen rivin alla. Neljä viidestä (a–d) on vihreää/keltaista/punaista, `x` harmaa; erottaa vain värillä | 49×44 | 57×44 | 62×44 | 70×44 | `itsearvio-<w>.png` |
| M2 | **Moduulisivun hallinta ennen sisältöä.** Näytä edistyminen, Tallenna työ, Avaa työ, Jatka-laatta (Tyhjennä), sitten Oppitunnit; yhteensä seitsemän näkyvää painiketta. **Ensimmäinen lukukortti alkaa y = 827 / 791 / 739 / 689 px** (viewport 568 / 800 / 844 / 932). Lisäksi kolme painiketta (Siirrä edistyminen, Lataa varmuuskopio, Tuo varmuuskopio; Peruuta tuonti piilossa) lukuluettelon jälkeen y ≈ 830–1290; koko sivu 2 936 → 2 626 px | y 827 | 791 | 739 | 689 | `moduulisivu-<w>.png` |
| M3 | **Simulaatio vaakanäkymässä ei mahdu.** 568×320: piirtoalue 335 px > ikkuna 320 px (palkki 58 px lisäksi); 844×390: piirtoalue 383 px + palkki 54 px > 390 px; liukusäätimet ovat piirtoalueen alapuolella, joten kokeessa täytyy vierittää edestakaisin. Pystyssä 320×568: piirtoalue 254×169 px, säätimien alareuna 434 px piirtoalueen yläreunasta (liimautuu palkin alle, mahtuu 568 px:iin täpärästi: 554/568). Pienin kosketuskohde 24 px (liukusäätimen kahva) | 254×169, ctl 434 | 294×196, 510 | 324×216, 508 | 364×243, 535 | `simulaatio-*.png`, `simulaatio-vaaka-*.png` |
| M4 | **Vaihepalkki on kunnossa:** sticky, 58 px (10 % 568 px:stä), nappi "Vaihe n/7 <nimi>" 44 px, ei ylivuotoa. Yläosa ennen otsikkoa 55 + 56 px (otsikko + murupolku), h1 y = 233 px (kaikilla leveyksillä). Löydös on tästä: ei toteutettavaa ilman päätöstä (82.3) | 58 | 58 | 58 | 58 | `oppitunti-ylaosa-<w>.png` |

Toimeksiannon A–D ja löydökset: A = M1 (**todennettu**); B = M4 (palkki jo olemassa; vain prev/next ja alaosion osoitin puuttuvat, molemmat vaativat päätöksen); C = M2 (**todennettu**); D = M3 (**todennettu vaakanäkymässä**, pystynäkymä täpärä). **Ei mitattu:** ylikoko-kirjasimet (selaimen suurennus), FY9-yksikkösivut, en/fi-easy-leveydet (pidemmät sanat), oikea laite.

## 7. Roadmap-yhteensovitus

| Toimeksiannon osa | Oli jo | Parannetaan | Ennestään jonossa | Uutta | Vältetty päällekkäisyys | Jää myöhemmäksi |
|---|---|---|---|---|---|---|
| Haku (1) | YO-sekoittimen suodatin, Käsitetakomon aiheet | – | – | indeksi, haku, sivu, pikanäppäin, taivutus | `invfilter.js`:ää ei muuteta; ei toista Jatkaa | YO-tehtävähakemisto (`yo/`: kaikki luonnos, ei sivua) |
| Pikalinkit, Jatka (1) | Jatka (82.1), `simulaatiot.html`, `kaavat.html`, `kasitteet.html`, FY9-kurssisivu | linkitys etusivulta | 85.2 asettelu | pikalinkkirivi **vain 85.2:n paikkaan** | Jatka-uudistus pois 86:sta | – |
| Galleria (2) | staattinen luettelo | kuvat, kysymys, suodatus, koko näyttö | 53.x/58.x (sim.js) | esikatselugeneraattori, kuvat | simulaatioiden mobiili 53.2:ssa | kuvat päivittyvät 58.x:n mukana |
| Virhepalaute (3) | virhe.js yleiset, `mistakes` (518 + 7), rutiinien `virheet`, FY9-vihjeportaat | kaavasidonnainen diagnoosi | 46.x, 11c | moottori, kattavuusraportti, FY3-pilotti | FY9:n vihjeet ja `misconceptions` eivät muutu | FY2, FY4–FY8 (86.10), FY9 |
| Itsearviointi→resurssit (4) | tallenne, vienti, Valmentajan tilasanat | tasojen nimet ja suositus | **82.4, rivi 25, 50.x** | `tavoite-yhteydet.json`, suositusrivi | **82.4 siirretään 86.11–86.12:een**, ei kahta komponenttia | taso-`a`-siirtotehtävät luvuissa ilman taso 3 -tehtävää |
| 5A mobiili-itsearviointi | 40.4 | nimet näkyviin, kaksi riviä 320 px:llä | 50.x (rubriikit, eri komponentti) | – | 50.x:n rastit eivät kosketa `sa-rate`:a | – |
| 5B lukunavigointi | vaihepalkki 51.1, `nav.toc` | – | **82.3**, 66.3a/b | – | ei omaa PR:ää | prev/next ja alaosion osoitin: päätös 2 |
| 5C moduulisivu | kaikki toiminnot | ryhmittely valikkoon | 80.x, #1341, 66.2 | – | vienti/tuonti-logiikka ei muutu | – |
| 5D mobiilisim. | `.sim-stick`, `.sim-expand` | vaakanäkymän mittari M5 | **53.2, 53.8**, 58.x, 82.x | – | ei omaa PR:ää | – |
| Testit | `check_layout` 8 leveyttä, `test_stagebar`, `test_jatka` | 320 px (82.6), hakutestit | 82.6 | `test_haku*`, `test_galleria`, `test_virhe_saannot` | 82.6:n 320/1366 px ei tehdä kahdesti | koko sivuston ajo vain viikoittain (`ci_scope.py`) |
| Loppuraportti (toimeksiannon "Final deliverable") | – | – | – | tämä dokumentti on vaihe 1; loppuraportti vasta 86.12:n jälkeen | – | adaptiivinen harjoittelu 86.13 |

## 8. Päätöslista opettajalle (suositukset)

| # | Kysymys | Suositus |
|---|---|---|
| 1 | Kumoaako toimeksianto 40.4:n ("viisi tasoa yhdelle värilliselle riville, nimi rivin alla")? Mobiilissa nimet näkyviin kaikille viidelle | **Kyllä, mobiilissa (<700 px):** kaksi riviä (3 + 2), nimi laatikon sisällä, valittu = vahva reuna + valintamerkki; työpöydällä nykyinen yksi rivi. Värit säilyvät |
| 2 | Hylättyjen vaiheiden välisten Seuraava/Edellinen-painikkeiden (2026-11-12) palautus ja alaosion osoitin | **Ei nyt**; odotetaan 66.3a/b ja 82.3. Vaihepalkki on jo tiivis (58 px) |
| 3 | Haun sijainti ja pikanäppäin | Etusivun kenttä (85.2:n paikkaan) + päävalikon suurennuslasi, joka avaa `haku.html`:n; `/`-pikanäppäin vain kun ei olla kenttään kirjoittamassa; ei `Ctrl+K` |
| 4 | Kielituki | fi, en, fi-easy kukin omalla indeksillään (jokainen kieli hakee vain omasta sisällöstään, kuten sivusto); taivutus vain suomelle; en saa yksinkertaisen muotojenkäsittelyn (monikko, -ing) |
| 5 | Simulaation lyhyt nimi ("Hydrostaattinen paine") | Käytetään luvun otsikkoa ja `hook.question`-kysymystä; ei uutta kenttää. Jos nimi halutaan lyhyemmäksi: 97 käsin kirjoitettua nimeä = uusi sisältötyö |
| 6 | Pikalinkkien nimet: "YO-kertaus" ei ole nykyinen nimi (FY9, YO-sekoitin, Valmentaja) | "Simulaatiot", "Kaavat", "Käsitetakomo" ovat jo sivujen nimiä; "YO-kertaus" → linkki `FY9.html`; nimi B-hyväksyntään |
| 7 | Suositusrivin ehto ja sävy ("Olet jo päässyt alkuun…"): saako se huomioida tehtävähistorian, vai vain tason? Ensimmäinen kurssi | Vain taso + tavoite (ei historiaa) ensin; pilotti FY1; tekstit `fi`, sitten `en`, `fi-easy` |
| 8 | Virhevihjeiden tekstit: yleiset perhekohtaiset vai tehtäväkohtaiset; ja porras 3 / `check_give_up`-aika | Yleiset perhetekstit + suureiden nimet tehtävän `kaava`-merkinnästä (halvempi, tarkistettava); porras 3 yhdessä vastauksen avautumisen kanssa (vaihtoehto A) |
| 9 | Minkä kurssin palaute ensin | FY3 (toimeksiannon esimerkki, 326 vastausta, kaava-pitoinen), sitten FY1 (rutiinit jo valmiit); FY2, FY4–FY8 kurssi kerrallaan |
| 10 | Esikatselukuvat repoon vai rakennuksessa | Repossa (webp, ~1 MB yhteensä): rakennus ei tarvitse selainta; päivitys `--if-stale` ja CI-tarkistus, ettei kuva vanhene sim.js:n muuttuessa |
| 11 | Ohjeet sanamuodoille: kuka kirjoittaa vihjeet ja itsearviointisuositukset | Opettajan antamat esimerkit (toimeksiannon kaksi) mallina; tekijä kirjoittaa, `pedagogy-reviewer` + opettajan otos hyväksyy B-rivinä |
| 12 | Hakukelpoisuus: kuuluvatko esimerkit ja yksittäiset tehtävät hakuun | Luvun osat (vaiheet) ja käsitteet kyllä; yksittäisiä tehtävätekstejä ei indeksoida (liian kohinaista, "relevantit tulokset"); YO-tehtäviä ei (tekijänoikeus, `luonnos`) |
| 13 | 82.4:n yhdistäminen 86.11–86.12:een | Kyllä (B 380 kohta 5 sanoo jo "yhdistetään riviin 25"); 86 korvaa 82.4:n |
| 14 | Hakusynonyymitiedosto (`haku-synonyymit.tsv`, ~100 riviä, käsin ylläpidetty poikkeuksille: lämpö/lämmön, nopeus/nopeuden…) | Kyllä, pieni; muu taivutus säännöin (päätteiden poisto) ja `glossary.json`:n `see_also`-kentistä |

## 9. Hakuindeksin suunnitelma (86.1–86.2 perustelut)
- **Lähteet (kaikki jo olemassa):** `curriculum.json` + `meta.json` (moduulit, luvut, teemat), `inquiry.json` (vaiheet, `learn`, aktiviteettien otsikot), `scripts/kaavahakemisto.collect()` (kaavat, nimet, symbolit, luvut), `kortit/*.json` (käsitteet, määritelmät), `glossary.json` (synonyymit `see_also`, vain fi), `simulaatiogalleria.collect()`, FY9: `valmentaja/fy9.json` (yksiköt, aiheet), Käsitetakomo ja `yo-sekoitin.html` sivuina. **Ei indeksoida:** tehtävätekstejä, YTL-aineistoa, ratkaisuja.
- **Muoto:** `haku/<kieli>.json`, rivit `{t tyyppi: luku|käsite|kaava|sim|sivu, n otsikko, m moduuli, v vaiheet[{id,label,href}], w sanat (normalisoitu), p paino}`; luku-rivi sisältää linkit vaiheisiin (`#tutki #selita #sovella #exercises`), jotka rakennetaan `inquiry.stages()`:sta (ei kovakoodattu). Arvio: 114 lukua + 479 termiä + kaavat + simulaatiot ≈ 250–400 kB raakana/kieli; ladataan laiskasti ensimmäisellä kohdistuksella (mixerin osien malli), gzip ≈ 70–110 kB. Arvio, mitataan 86.1:ssä.
- **Osuvuus:** otsikko-osuma > käsite > kaava/suure > luvun tavoite; moduuli-/luku-otsikkorivi on aina ylempänä kuin satunnainen maininta (painot dokumentoidaan ja golden-testataan); "paine" → "FY3 · Paine ja hydrostaattinen paine · Tutki · Teoria · Esimerkit · Tehtävät".
- **Taivutus (suomi):** etuliitevertailu päätteitä poistamalla (-n, -a/-ä, -ssa/-ssä, -sta/-stä, -lla/-llä, -t, -ja/-jä, -iden…) + astevaihtelun aliakset (`lämpö/lämmön`, `nopeus/nopeuden`, `kiihtyvyys/kiihtyvyyden`) taulukosta; synonyymit `haku-synonyymit.tsv` + `see_also`; symbolit (`p`, `ρ`, `F`) vastaavat kaavojen symbolilistaa; kirjoitusvirhe: Damerau-etäisyys 1, kun sana ≥ 5 merkkiä ja muita osumia ei ole. Ei ulkoisia palveluja.
- **Saavutettavuus:** WAI-ARIA combobox-malli, `aria-live="polite"` tulosmäärälle, tulokset ryhmiteltyinä (luku ensin), kosketuskohteet ≥ 44 px.

## 10. Testaus (kaikkiin toteutus-PR:iin)
Selaintesti leveyksillä 320×568, 360×800, 390×844, 430×932, 768×1024, 1366×768, 1920×1080 (nykyinen `check_layout.py` ajaa 360–1920; **320 ja 1366 lisäämisestä päätti B 380 kohta 7 / 82.6**, ei tehdä kahdesti); FY1–FY8 ja FY9; fi/en/fi-easy; vanhat tallenteet (vienti, tuonti, `viimeisin`); konsolivirheet; rikkinäiset linkit (haun ja gallerian kaikki `href` ovat rakennetussa sivustossa, `needs.json`-tyyppinen tarkistus); ennen/jälkeen-kuvat PR:ään. CI: luonnos-PR ajaa vain kevyen joukon (83.1); `ready_for_review` käynnistää täyden ajon.

## 11. Rajaukset (rehellisesti)
- Kartoitus perustuu koodin ja datan lukemiseen sekä yhteen paikalliseen esikatselurakennukseen (`fy3-4`); muut luvut, FY9, en ja fi-easy eivät ole mitattuja mobiilissa.
- Kattavuusluvut (14 % + 26 %) on laskettu lausekkeen muodosta, ei diagnoosin oikeellisuudesta. Todellinen kattavuus tulee 86.8:n raportista.
- Pedagogiset tekstit ja suositussäännöt ovat ehdotuksia; ne tarvitsevat katselmoinnin ja opettajan otoksen.
- 85.2:n toteutus ei ole alkanut, joten 86.3 on aikataulullisesti sen jälkeen.
- Alkuperäisen toimeksiannon täysi toteutus (loppuraportti) kattaa 86.1–86.12; 86.13 on tietoisesti jätetty myöhemmäksi.
