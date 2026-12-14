# Luokkanäytön (Ruukkitaulu) uudistus: kartoitus ja PR-sarja (työjono 84.0)

Laatija: Ruukkilabran työntekijä (Sonnet), 2026-12-13. Vain docs; sivuston koodia ei ole muutettu. Toimeksianto: `luokkanaytto-2026-12-13.md` (numerot 1–22 alla viittaavat sen kohtiin). Tämä on kartoitus koodista ja jonosta; kohdat, joita ei ole avattu ja tarkistettu, on merkitty **[tarkistettava]**, eikä niistä väitetä mitään.

## 0. Taaksepäin yhteensopivuus (pakollinen)

Opettajan vaatimus 2026-12-13 (koordinaattorin välittämänä), pakollinen jokaiselle 84.x-työlle: **vanhat tallennetut taulut toimivat edelleen.** Se menee kaikkien muiden kohtien edelle; PR, joka ei täytä sitä, ei mene läpi.

**(1) Inventaario nykyisistä tallennusmuodoista** (luettu koodista; tarkka skeema varmistetaan L2:ssa lukemalla `serialize`/`put`/tuontikoodi ja kirjataan testin kommenttiin)
| Paikka | Avain / rakenne | Sisältö |
|---|---|---|
| IndexedDB `kiviruukki-classroom` v1, store `boards`, keyPath `id` | `{id, name, html, strokes, created, updated}` | `html` = muistiinpanon `contenteditable`-HTML (teksti, muotoilu, MathQuill-kaavat, kuvat data-URLeina); `strokes` = piirrokset |
| localStorage `kiviruukki.cards` | `{clock|timer|calc|wheel: {x,y,w,h (% työtilasta), open}}` | widget-sijainnit ja -koot (`open` nollataan joka latauksella) |
| localStorage `kiviruukki.board` | taulun id | viimeksi avattu taulu |
| localStorage `kiviruukki.bg`, `lang`, `editorSize`, `toolbar`, `penColor`, `penSize`, `penTool`, `timerMinutes`, `calcScaled`, `wheel` | merkkijonoja/lukuja; `wheel` = `{mode,max,off,remove,sound}` | asetukset |
| localStorage `kiviruukki.note`, `kiviruukki.drawing` | vanhin muoto (ennen useita tauluja) | siirretään ensiajolla Tauluun 1 ja poistetaan; **tämä muoto pitää edelleen lukea** |
| JSON-varmuuskopio | `{app:'kiviruukki-classroom', version:1, exported, boards:[{id,name,html,strokes,created,updated}]}`, tiedosto `taulu.PP-KK.json` | Tallenna/Avaa |
Versio- ja skeemakentät: vain `version:1` varmuuskopiossa ja IndexedDB-versio 1; taulun omaa skeemaversiota ei ole.

**(2) Säännöt**
- Uusi koodi lukee **kaikki** yllä olevat muodot (myös vanhimman `note`/`drawing`-muodon ja varmuuskopion, jossa kenttiä puuttuu).
- **Ei koskaan ylikirjoiteta eikä poisteta vanhaa dataa ilman varmuuskopiota.** Migraatio on vain lisäävä: uusi kenttä lisätään taululle, kun taulu ensi kerran tallennetaan; vanhoja kenttiä ei poisteta eikä nimetä. Poistuvat vanhat avaimet (kuten `note`) poistetaan vasta, kun tieto on varmasti kirjoitettu uuteen paikkaan (nykyinen käytäntö säilytetään).
- IndexedDB pysyy versiossa 1 `boards`-storessa (uusi data omiin kantoihin, ks. 2.2); varmuuskopion `version` pysyy 1 tai nousee vain, jos uusi lukija hyväksyy myös 1:n ja vanha tiedosto tuodaan sellaisenaan.
- **Vanhat widget-sijainnit säilyvät** (`kiviruukki.cards` ei koskaan hylätä hiljaa; Telakoitu/Vapaa-kytkin ei pyyhi niitä, ja Vapaa-tilaan palatessa ne ovat ennallaan).
- Uudet ominaisuudet, jotka tallentuvat taululle (Ratkaisu, pohjat, työskentelytila), tallentuvat `html`-kenttään tai uusina valinnaisina kenttinä; vanha taulu ilman niitä avautuu samanlaisena kuin ennen.

**(3) Migraatiotesti** (`scripts/test_luokkanaytto.py`, valmistuu 84.L2:ssa, ennen kuin mikään muu PR muuttaa tallennusta)
- Kiinteät esimerkkitallenteet `scripts/testdata/luokkanaytto/` (luodaan nykyisellä `main`in koodilla ennen muutoksia): vähintään (a) vanhin `note`+`drawing`-localStorage-muoto, (b) yksi IndexedDB-taulu: teksti ja muotoilu, kaavat, kuvat, piirrokset, (c) useampi taulu, (d) `kiviruukki.cards`-sijainnit (myös vanhan kokoisen laskimen `calcScaled`-tapaus), (e) JSON-varmuuskopio `version:1` jokaisella sisältötyypillä.
- Testi lataa jokaisen uudella koodilla ja vertaa: taulun teksti, kaavat (LaTeX), kuvien lukumäärä ja koko, piirrosten pisteet ja widgetien sijainnit ovat **identtiset** (DOM- ja kuvakaappausvertailu, ei vain "latautuu").
- Kierros vienti → tuonti: nykyinen versio vie, uusi tuo ja päinvastoin (vanha varmuuskopiotiedosto tuodaan uuteen; uuden vienti avautuu, kun tarpeellinen, vanhassa kentät ohittaen).
- Testidata ei sisällä oppilaiden nimiä.

**(4) Vika- ja palautustilanteet**: tuntematon tai rikkinäinen tallenne (virheellinen JSON, puuttuva kenttä, tuntematon `version`, liian suuri, tuntematon `kiviruukki.*`-arvo) **ei kaada sivua eikä häviä**: virheellinen kohde ohitetaan ja jää koskematta talteen, näytetään selkeä viesti, muut taulut avautuvat. Tuonti ei korvaa nykyisiä tauluja, vaan lisää ne (nykyinen käytös: jo olemassa olevat id:t ohitetaan, "Kaikki taulut olivat jo täällä"). Ennen mitään migraatiota otetaan taulusta kopio muistiin ja tarjotaan Vie tiedostoon, jos kirjoitus epäonnistuu (84.L8). Testataan: rikkinäinen JSON, rikkinäinen `cards`, tallennus epäonnistuu.

**(5) Merkintä jokaiselle 84.x-PR:lle** (täytetään PR:n kuvaukseen ja tähän taulukkoon, kun työ valmistuu): "vaikuttaako tallennusmuotoon" ja migraatio/testi.
| PR | Vaikuttaa tallennusmuotoon? | Migraatio / testi |
|---|---|---|
| L1 moduulijako | ei | L2:n migraatiotesti ennen ja jälkeen |
| L2 testikehys | ei (luo testidatan) | on migraatiotesti |
| L3 koko näyttö | ei | – |
| L4 esitystila | ei (`kiviruukki.mode` vain asetus) | taulun sisältö identtinen esityksen jälkeen |
| L5a–c telakointi | **kyllä, asetus**: uusi `kiviruukki.layout`; `cards` pysyy ennallaan | vanhat `cards` säilyvät Telakoitu → Vapaa -kierroksella; testi |
| L6a/b työkalurivi | ei | – |
| L7 responsiivisuus | ei | – |
| L8 tallennustila | ei muotoa; vaikuttaa kirjoitukseen ja virhetilaan | tallennusvirheen testi, ei häviä |
| L9 ajastin | ei (`timerMinutes` ennallaan) | – |
| L10 Ratkaisu | **kyllä, `html`**: uusi lohko taulun HTML:ssä | vanha taulu avautuu entisellään; vienti ilman ratkaisuja oletuksena; testi |
| L11 pohjat/käynnistys | asetus `kiviruukki.startup`; sisäänrakennetut pohjat koodissa | vanha taulu ei muutu; testi |
| L12 työskentelytila | mahdollisesti `html` tai asetus | vanha taulu ennallaan |
| L13 taulujen hallinta | **kyllä**: järjestys/lisäkentät (`order`, poistettujen kumoamispuskuri) valinnaisina kenttinä | vanha taulu ilman kenttää lajitellaan `created`illa (nykyinen) |
| L14 kohdevalo/laser | ei (ei tallennu) | testi: ei kirjoitu `strokes`iin |
| L15–L16 | ei / nimet vain muistissa | yksityisyystesti |
| L17 vienti | **kyllä, tiedostomuoto** jos kenttiä lisätään | vanha tiedosto tuodaan; kierros |
| L18 omat pohjat | **uusi kanta** `kiviruukki-templates` | `kiviruukki-classroom` ei muutu |
| L19 teemat | asetus `kiviruukki.theme`; `bg` säilyy | – |

## 1. Nykytila (luettu `main` 00be5016:sta)

### 1.1 Tiedostot ja ylläpito
- Lähde: `fysiikkalabra/tyokalut/luokkanaytto.html`, **2 760 riviä yhdessä tiedostossa**: CSS rivit 14–411, HTML 415–617, JS 621–2758 (yksi `<script>`, osiot kommenttiotsikoin: kieli 631, muistiinpano 844, muotoilu 920, kaavat 1073 (MathQuill), kuvat 1309, kello 1739, ajastin 1754, kelluvat kortit 1793, onnenpyörä 1900–2287, tausta/esitys/koko näyttö 2288, kynä 2332, taulut 2528, tallenna/avaa 2639, kielinappi 2723).
- Juurikopio `kiviruukki-classroom-screen.html` on tavu tavulta sama (`cmp` = IDENT tänään). Identtisyyden vartioi `scripts/test_onnenpyora.py` rivit 46–49 (FAIL, jos eroavat); testi ajetaan CI:n `checks-5`:ssä joka ajossa (76.2). Nykyinen sääntö on siis "muokkaa tyokalut/-tiedostoa, kopioi juureen".
- Julkaisu: `scripts/build.py` (rivi 679 `TOOLS`) kopioi `tyokalut/` kansioksi `site/tyokalut/`; Työkalut-sivu linkittää `tyokalut/luokkanaytto.html`. Staattinen, ei build-vaihetta sivulle itselleen.
- `scripts/ci_scope.py` rivit 57 ja 99: `tyokalut/luokkanaytto.html` ja `test_onnenpyora.py` eivät testaa mitään sivua (yksitiedostotyökalu). Uusi tiedosto `tyokalut/luokkanaytto/...` tarvitsee oman rivinsä, muuten `ci_scope` ei tunne sitä (CLAUDE.md "A new kind of file that changes a page needs its row in ci_scope.py").
- Testit: vain `scripts/test_onnenpyora.py` (683 riviä, onnenpyörä + cmp). **Muulle sivulle (esitys, kortit, taulut, tallennus, kaavat, kuvat, kynä) ei ole selaintestiä.** `test_luokka.py` on arvosteluliittymän testi eikä liity. Ensimmäinen uudistuksen vaatimus on siis testikehys (kohta 3, 84.L2).
- Viimeisimmät muutokset: 76.4 (pisteytys, #1323), hero-metat (#1320), kierros (76.4-jatko).

### 1.2 Riippuvuudet
`tyokalut/lib/`: jQuery, MathQuill, `abitti-math-toolbar.js`, `abicus/` (laskin iframe-kortissa, kiinteä 416×616 px, skaalataan `fitCalc`illa). Lisäksi ajastin on **iframe** (`ahjo-kehaajastin.html`, `?min=`), jota jaetaan Luokkahuonetyökalut-sivujen kanssa (`tyokalut/ahjo/`, #1343/#1354/#1345). Kaikki suhteellisia polkuja, ei CDN:ää; toimii offline ja `file://`-osoitteesta (tämä rajaa moduulijakoa: ks. 2.1).

### 1.3 Tallennus ja varmuuskopiomuoto
- **IndexedDB** `kiviruukki-classroom` versio 1, store `boards` (keyPath `id`): `{id, name, html, strokes, created, updated}`. Muistiinpano on `contenteditable`-HTML, kaavat ja kuvat sen sisällä (kuvat data-URLeina FileReaderilla), piirrokset `strokes`-taulukkona. Automaattitallennus debouncella `boardStore.save`; `flush` `pagehide`/`visibilitychange`-tapahtumissa; `navigator.storage.persist()` pyydetään. Jos IndexedDB puuttuu, näytetään varoitus. Tallennusvirheestä ei ole käyttäjälle näkyvää tilaa (84.L8).
- **localStorage** (`kiviruukki.*`): `bg, board, calcScaled, cards, editorSize, lang, penColor, penSize, penTool, timerMinutes, toolbar, wheel`; vanhat `note` ja `drawing` siirretään ensiajolla Tauluun 1 ja poistetaan. Kortit: `kiviruukki.cards` = `{clock|timer|calc|wheel: {x,y,w,h (% työtilasta), open}}`; `open` nollataan joka latauksella (sivu avautuu siistinä), sijainnit säilyvät.
- **Varmuuskopio** (Tallenna/Avaa): `{app:'kiviruukki-classroom', version:1, exported, boards:[{id,name,html,strokes,created,updated}]}`, tiedostonimi `taulu.PP-KK.json`. **Tuonti on ainoa tapa palauttaa**, joten muodon pitää pysyä luettavana: uudet kentät vain lisäyksinä (`version` pysyy 1, tai 2 vain, jos lukija hyväksyy molemmat).
- **Yksityisyys**: onnenpyörän nimet, kysymykset, pisteet, kierrokset ja tiimit ovat vain muistissa; `kiviruukki.wheel` tallentaa vain `mode, max, off(numerot), remove, sound` (rivit 1952–1971). Tämä on säilytettävä ja testattava (84.L-testit; `test_onnenpyora.py` kattaa osan).

### 1.4 Koko näyttö (toimeksiannon kohta 2: bugi)
Koodi: `toggleFullscreen` kutsuu `document.documentElement.requestFullscreen()` (rivi 2301); CSS-säännöt `body:fullscreen ...` ja `body:-webkit-full-screen ...` (rivit 402–404) eivät koskaan täsmää, koska koko näytön elementti on `<html>`, ei `<body>`. Lisäksi `.presentation`-luokan CSS (rivit 398–400, yläpalkki himmenee) on määritelty, mutta **hakujen mukaan mikään JS ei aseta luokkaa**. Korjaus: `html:fullscreen`/`:fullscreen body` tai (suositus) luokka `is-fullscreen` `fullscreenchange`-tapahtumasta, joka toimii myös Safarin etuliitteellä ja tilassa, jossa käyttäjä poistuu F11/Esc:llä. Onnenpyörä pyytää koko näyttöä omalle kortilleen (rivi 2243) ja poistuu `fullscreenchange`lla; kahden koko näytön omistajan ristiriita pitää testata.

### 1.5 Mikä on jo olemassa (ei tehdä uudelleen)
Luettu koodista; "ok" = nähty koodissa, ei ajettu.
| Toimeksianto | Tila |
|---|---|
| Useita tauluja, nimeäminen (tuplaklikkaus + ✎), uusi taulu | ok |
| Ajan syöttö `5`, `2:30`, `1,5`; aikakenttä; Space, R, +, − | ok (rivit 1754–1781, 2319–2328) |
| Ajastin on aikaleimapohjainen (`endAt = Date.now()+…`) iframessa | ok `ahjo-kehaajastin.html:671,810,824` |
| Pikanäppäimet F, L, O, P, Space, R, +/−, Ctrl+E, Esc (kynä, kaava, onnenpyörä), Ctrl+Z (kynä; tyhjennetyn taulun palautus) | ok; `?`-ohje, nuolet, Ctrl+Y puuttuvat |
| Tausta vaalea/yönsininen/marjapuuro | ok (säilytettävä, kohta 15) |
| FI/EN-kielinappi, sanakirja `EN` rivillä 634 | ok; uudet tekstit lisätään samaan sanakirjaan tai moduuliin |
| Onnenpyörä: nimet/numerot/kysymykset/nimi+kysymys, kierros "kaikki vastaavat", ✓/✗-pisteet, äänet, iso näkymä | ok (76.1–76.4) |
| Taulun tyhjennys + palautus Ctrl+Z:lla | ok (osittain kohta 11 "undo deleted") |
| Tallenna/Avaa kaikki taulut tiedostoon | ok (nimet vanhat: Tallenna/Avaa) |
| Kelluvat kortit, vetäminen, koon muutos, %-sijainnit | ok = nykyinen "Vapaa"-tila |
| Laskin (Abicus) skaalautuu | ok |
| Aloitus tyhjällä taululla | ok: sivu "avautuu siistinä", käyttää tyhjää taulua tai luo uuden (rivit 2701–2706) = toimeksiannon "Avaa tyhjä taulu" oletus |
Ei vielä: esitystila (vain kuollut CSS), telakointi, toolbarin uusi rakenne ja SVG-ikonit (onnenpyörässä on `#ic-*`-sprite, uudelleenkäytettävä), ratkaisut, pohjat, työskentelytila, tunnin kulku, kohdevalo/laser, taulun kaksoiskappale/järjestys/pienoiskuvat/poiston kumoaminen, automaattitallennuksen tila, PDF/PNG/tulostus, teemat Tumma/Korkea kontrasti, ohjedialogi.

### 1.6 Avoimet työt, jotka koskevat samaa tiedostoa tai samaa aluetta (`gh`, 2026-12-13)
| PR | Sisältö | Tiedosto | Suhde uudistukseen |
|---|---|---|---|
| #1403 (76.7) | liila ja ruskea tekstiväreihin | `luokkanaytto.html` + juurikopio | pieni; muotoilupaletti (Teksti-popover, kohta 4) |
| #1405 (76.9) | Peruuta / Tee uudelleen | sama | **päällekkäinen kohdan 16 Ctrl+Z/Y kanssa**; ei tehdä uudelleen |
| #1404 (76.8) | onnenpyörän kysymyslista: Peruuta, kaavatuki | sama | onnenpyörä (kohta 13) |
| #1406 (76.10 vaihe 1) | onnenpyörä: tiimit, kierrokset, tiimipisteet; suunnitelma ja mockupit | docs (luonnos), toteutus tulee | **päällekkäinen kohdan 13 "satunnaisparit/ryhmät" kanssa**; ryhmät/tiimit tehdään siellä |
| #1345 (79.3) | Luokkahuonetyökalut: onnenpyörä, ryhmäjako, pisteet | `tyokalut/ahjo/` (erillinen sivu) | sama asia erillisenä sivuna: ryhmäjakoa ei toteuteta kolmannen kerran |
| #1354 (79.1b), #1343 (79.2) | nimeäminen `tyokalut/luokka`, ei "Ahjo"-nimeä, Työkalut-linkki; ajastin/sekuntikello/rytmitys | `tyokalut/ahjo/`, build, CI | **polku `tyokalut/` voi muuttua**; ajastin-iframe ja Tunnin kulku (kohta 9) päällekkäin `rytmitys`-sivun kanssa |

Kaikki `luokkanaytto.html`:ää muuttavat PR:t muokkaavat myös juurikopiota (cmp), joten ne konfliktoivat keskenään jo nyt.

## 2. Toteutussuunnitelma

### 2.1 Moduulijako (ehdotus)
Ehdotus: säilytä staattinen, vanilla, ei build-vaihetta sivulle.
```
tyokalut/luokkanaytto.html            ← vain runko: <head>, HTML, <link>/<script defer>
tyokalut/luokkanaytto/luokkanaytto.css      ← nykyinen CSS, osiot :root-tokeneilla (väri/väli/kortti)
tyokalut/luokkanaytto/js/00-core.js         ← $, $$, t(), kielisanakirja, asetukset (localStorage-kääre), tapahtumat
tyokalut/luokkanaytto/js/10-store.js        ← IndexedDB, boardStore, autosave-tila, tuonti/vienti
tyokalut/luokkanaytto/js/20-board.js        ← muistiinpano, muotoilu, kaavat, kuvat, taulut
tyokalut/luokkanaytto/js/30-layout.js       ← telakointi, kortit, tila (muokkaus/esitys), koko näyttö
tyokalut/luokkanaytto/js/40-timer.js, 50-wheel.js, 60-pen.js, 70-solutions.js, 80-templates.js, 90-shortcuts.js
```
- **Klassiset `<script defer>` -tiedostot yhteisellä nimiavaruudella (`window.Rt`), ei ES-moduuleita**: ES-moduulit eivät lataudu `file://`-osoitteesta, ja työkalun pitää toimia offline/USB-tikulta. Ei uusia riippuvuuksia, ei kirjastoja.
- **Juurikopio**: kun lähde on monta tiedostoa, `cmp`-identtisyys ei enää ole mahdollinen. Ehdotus: `scripts/classroom_bundle.py` rakentaa yksitiedostoisen `kiviruukki-classroom-screen.html`:n (CSS ja JS sisään, kirjastopolut `tyokalut/lib/...` pysyvät) ja `test_onnenpyora.py`:n `cmp`-testi korvataan "juurikopio = bundle(lähde)" -tarkistuksella. **Opettajan päätös D1**: tarvitaanko juurikopiota enää (mihin sitä käytetään: erillinen ladattava tiedosto?).
- Jako tehdään **ennen** uusia ominaisuuksia, koska sama 2 760 rivin tiedosto on jo nyt kolmen avoimen PR:n konfliktilähde. Jako on mekaaninen siirto (ei käyttäytymismuutosta), tarkistetaan testikehyksen lähtötilannekuvilla ja `test_onnenpyora.py`:llä.
- Älä siirrä ajastin-iframea DOM:ssa: uudelleensijoitus lataa iframen uudelleen ja nollaa ajastimen. Telakointi toteutetaan CSS:llä (grid/`order`), samat elementit pysyvät paikallaan DOM:ssa.

### 2.2 Periaatteet kaikille PR:ille
- Taaksepäin yhteensopivuus: IndexedDB pysyy versiossa 1 `boards`-storessa; uudet kentät vain lisäyksiä, lukija sietää puuttuvat. **Uusi tallennus (pohjat, asetukset) omaan tietokantaan** `kiviruukki-templates`, ei `kiviruukki-classroom`in versiopäivitys 2:ksi, koska vanha välimuistissa oleva sivu avaisi `open(DB,1)` v2-kantaan ja saisi VersionErrorin.
- localStorage: vanhat avaimet luetaan ennallaan; uudet avaimet `kiviruukki.layout`, `kiviruukki.mode`, `kiviruukki.startup`, `kiviruukki.theme`. Tallennetut kortti-sijainnit eivät koskaan häviä (kohta 3: "never silently discard").
- Käyttöliittymätekstit: jokainen uusi merkkijono fi + en samassa PR:ssä; ei uutta ohje- tai selitystekstiä ilman tarvetta (CLAUDE.md "General UI line": uusi otsikko/ohje vaatii opettajan luvan; tämän toimeksiannon tekstit ovat opettajan antamia, lisäteksteet listataan PR:n kuvaukseen hyväksyttäväksi).
- Tiedostoraja: ≤ ~600 riviä muutosta per PR; mekaaninen siirto saa ylittää rajan, jos sisältö on rivi riviltä sama (todistetaan testillä).
- Testit: jokainen PR laajentaa `scripts/test_luokkanaytto.py`:tä (luodaan 84.L2) ja pitää `test_onnenpyora.py`:n vihreänä; `ci_scope`-rivi uusille tiedostoille; CI:hin lisäys yhteen `checks-N`-jobiin (ei uutta koko sivuston askelta).
- Jokainen PR: kuvakaappaukset koossa 1366×768 ja 360×800 (inspected), konsolivirheet 0.

### 2.3 PR-sarja
Nimeäminen: `84.1` on jo koordinaattorin siivousrivi, joten sarjan numerot ovat **84.L1…84.L19** ("L" = luokkanäyttö), kunnes koordinaattori numeroi ne toisin.

**Vaihe 0: pohja (ennen kaikkea muuta)**
| PR | Sisältö | Tiedostot | Riippuu | Koko |
|---|---|---|---|---|
| 84.L0 | Avoimet pienet Ruukkitaulu-PR:t sisään (#1403, #1405, #1404, #1406 vaihe 1 ja #1354/#1345 jos ne kuuluvat polkuun) | ei meidän | – | ei tehdä tässä |
| 84.L1 | Moduulijako (2.1): runko + CSS + `js/*.js`, bundle-skripti, cmp-testin korvaus, `ci_scope`-rivit; **ei käyttäytymismuutosta** | `tyokalut/luokkanaytto.html`, `tyokalut/luokkanaytto/**`, `scripts/classroom_bundle.py`, `scripts/test_onnenpyora.py`, `scripts/ci_scope.py`, juurikopio | 84.L0; jaettu, **yksin** | siirto, jaettu kahteen jos > 1 500 rivin diff: L1a CSS+HTML, L1b JS |
| 84.L2 | Testikehys `scripts/test_luokkanaytto.py`: Playwright 8 koossa (1920×1080, 1600×900, 1366×768, 1280×720, 1024×768, 768×1024, 390×844, 360×800), vaakavierityksen/päällekkäisyyksien/konsolivirheiden tarkistus, lähtötilanteen kuvat, vanhan JSON-varmuuskopion tuonti (`version:1`), tallennus-lataus -kierros, yksityisyystesti (nimet eivät localStorageen/IndexedDB:hen/vientiin). Asettaa "nykytilan" haamurajan, jota L3–L8 saa muuttaa vain tarkoituksella | `scripts/test_luokkanaytto.py`, CI-askel `checks-N` | L1 | ~500 |

**Vaihe 1 (toimeksiannon kohta 19)**
| PR | Sisältö | Riippuu | Opettajan päätös | Voi tehdä heti? |
|---|---|---|---|---|
| 84.L3 | **Koko näytön korjaus**: `is-fullscreen`-luokka `fullscreenchange`sta, CSS `html:fullscreen`; onnenpyörän ja sivun koko näytön yhteispeli; Esc; testi. Pieni (~60 rivi). Voidaan tehdä myös ennen L1:tä, jos jako viivästyy | L2 (tai suoraan) | ei | **kyllä** |
| 84.L4 | **Esitystila**: Esitä (pinkki) / Muokkaa, `body.mode-present`: piilottaa muotoilupalkin, taulujen hallinnan, koonmuutoskahvat, vetoindikaattorit; `contenteditable=false`, widgetit lukittu; ajastimen ohjaimet säilyvät; taulun vaihto; Esc → muokkaus; toimii ikkunassa ja koko näytössä; sisältö ei muutu; **hetkellinen merkintä** (kynäkerros, ei tallennu; tallennettu piirros pysyy erillään); nuolet vaihtavat taulua; uusi `.presentation`-CSS poistetaan kuolleena. Uudet tekstit: Esitä/Muokkaa/Poistu esityksestä (fi/en) | L1, L3 | oletus: näkyykö yläpalkki himmeänä vai piiloon (D2) | kyllä |
| 84.L5a | **Telakointi 1**: Telakoitu on uusille käyttäjille oletus: taulu 70–75 %, widget-sarake 25–30 % (kello yllä, ajastin enemmän tilaa), ei widgettejä → täysi leveys; jakautuu uudelleen avattaessa/suljettaessa; teksti kiertää eikä peity; `kiviruukki.layout = {mode:'dock'|'free', side:'right'|'left', colPct}`; **vapaat sijainnit säilyvät koskemattomina** | L1, L2, L4 | D3: oletus vanhoille käyttäjille (heillä on `kiviruukki.cards`)? Suositus: vanhat saavat Vapaa, uudet Telakoitu, ja kerran näytettävä vaihtokehote | ei; tarvitsee D3 |
| 84.L5b | **Telakointi 2**: Telakoitu/Vapaa-kytkin, vasen/oikea, sarakkeen koon vedolla (`clamp`), Palauta asettelu, Vapaa-tilassa: reunaan tarttuminen, "palauta telakkaan", lukitse paikat; tallennus | L5a | D3 | kyllä L5a:n jälkeen |
| 84.L5c | **Laajennettu näkymä** laskimelle ja onnenpyörälle (tilapäinen suurennus telakasta, takaisin tallennetulle paikalle) | L5b | – | kyllä |
| 84.L6a | **Työkalurivi 1**: päärivi [Taulut][+] [Ajastin][Kello][Onnenpyörä][Laskin] [Asetukset][Esitä], SVG-sprite (uudelleenkäytä `#ic-*`), tooltipit + `aria-label` fi/en, aktiivinen tila; tausta- ja kielivalinnat Asetukset-valikkoon | L1, L4 | D4: Koko näyttö -nappi pois päärivistä (F-näppäin + Asetukset)? | kyllä |
| 84.L6b | **Työkalurivi 2**: muokkausrivi [Teksti][Kaava][Kuva][Kynä][Ratkaisu(paikka)] [A−][A+][•••] ja popoverit (Teksti: nykyinen `fmtBar`; Kaava: nykyinen Merkit-työkalurivi + viimeksi käytetyt; Kuva; Kynä: nykyiset työkalut; •••: tyhjennä (erotettu), tuonti/vienti, pikanäppäimet, ohje). Kaikki nykyiset ominaisuudet säilyvät, **id:t pysyvät** (testit) | L6a, #1403 | – | kyllä |
| 84.L7 | **Responsiivisuus**: kaikki 8 kokoa, 390/360: toissijaiset työkalut kasaan, widget-laatikko (drawer), ajastin pystyssä, `clamp()`, "Sovita näytölle", ei alle 16 px tekstiä; L2:n testit tiukennetaan vaatimukseksi | L5, L6 | – | kyllä |
| 84.L8 | **Automaattitallennus ja tiedostonimet**: tila "Tallennetaan… / Tallennettu selaimeen ✓ / Tallennus epäonnistui" (`boardStore.save`:n tulos), tallennusvirhe ei hävitä sisältöä (jää muistiin + kehote viedä tiedostoon), kiintiövaroitus; Tallenna→**Vie tiedostoon**, Avaa→**Tuo tiedostosta**; yksi lause: selaimen automaattitallennus ≠ varmuuskopio. Testi: tallennuksen epäonnistumisen simulointi | L2 (voi tehdä heti L2:n jälkeen) | tekstit | **kyllä** |
| 84.L9 | **Ajastin**: ensin kartoitus ajastinsivusta (`ahjo-kehaajastin.html`): esiasetukset 1,2,3,5,10,15,20,30,45; Aloita/Tauko/Jatka/Nollaa/±1 min/ääni; iso aika; pyöreä edistymä; ei hover-ohjaimia; valinnaiset: 1 min varoitus, 10 s, loppuääni, ylitysaika, päättymisaika. Muutos tehdään **ajastinsivulle**, joka on yhteinen Luokkahuonetyökalujen kanssa, joten samat muutokset näkyvät molemmissa ja #1354/#1343:n jälkeen; fi/en | #1343, #1354 yhdistetty; jaettu | D5: valinnaiset (varoitus, ylitys, päättymisaika) kyllä/ei, oletukset | osittain |

**Vaihe 2**
| PR | Sisältö | Riippuu | Päätös |
|---|---|---|---|
| 84.L10 | **Ratkaisu**: lohko `<div class="rt-sol" data-steps>` taulun HTML:ssä (siis tallentuu ja palautuu entisellä muodolla); muokkaustilassa näkyvä reunus ja otsikko, esityksessä `hidden`+`inert`+`aria-hidden` kunnes paljastetaan; Lisää vihje/ratkaisu/vaihe, Näytä seuraava/kaikki, Piilota; **piiloon uudelleen esityksen alussa**; vienti: oletuksena pois. Kaavat/kuvat/piirrokset sen sisällä. Riski: piirros `strokes` on taulun tasolla, ei lohkon sisällä → piirros ratkaisun päällä ei piiloudu; rajataan: ratkaisun sisällä HTML, kuvat ja kaavat, ei kynä-merkintöjä (D6) | L4, L6b | D6 |
| 84.L11 | **Tuntipohjat** (9 sisäänrakennettua, `08-templates.js`, HTML-merkkijonot fi/en) + uuden taulun valintaikkuna (valinnainen, ei pakko) + käynnistysasetus Avaa tyhjä taulu (oletus)/Jatka viimeisestä/Avaa valittu pohja | L10 | D7: pohjien sisältö/sanat (opettaja hyväksyy tekstit: ne ovat uutta sisältöä) |
| 84.L12 | **Työskentelytila-widget** (8 tilaa, SVG + iso teksti + ei pelkkä väri), kortti telakassa | L5a | D8: pidetäänkö nuo 8 |
| 84.L13 | **Taulujen hallinta**: kaksoiskappale, vetojärjestys, edellinen/seuraava (Alt+←/→; nuolet esityksessä), yleiskatsaus pienoiskuvilla, äskettäin käytetyt, poistetun/suljetun taulun kumoaminen, Tyhjennä kaikki varmistuksella | L2, L6 | – |
| 84.L14 | **Kohdevalo + laser**: peittävä canvas (himmennys, ympyrä/suorakulmio, hiiri/kosketus, koko, himmennys, Esc), häipyvä laser; ei tallennu `strokes`iin | L4 | – |

**Vaihe 3**
| PR | Sisältö | Riippuu | Päätös |
|---|---|---|---|
| 84.L15 | **Tunnin kulku**: pitkälti sama kuin `tyokalut/ahjo/rytmitys.html` (79.2) | #1343 | **D9: linkitetäänkö/upotetaanko rytmitys, vai tehdäänkö oma?** Suositus: ei rinnakkaista toteutusta; upotus kortiksi tai linkki, kunnes opettaja muuta sanoo |
| 84.L16 | **Satunnaisparit ja ryhmät**: vain jos #1345/#1406 jättävät aukon (nämä toteuttavat ryhmäjaon ja tiimit); muuten integraatio + poissaolevien poisto. Nimet vain muistissa | #1345, #1406 | tarkistetaan niiden jälkeen |
| 84.L17 | **Vienti**: nykyinen taulu / kaikki, PDF (tulostustyylit + selaimen tulostus, ei kirjastoa), PNG (SVG-`foreignObject`-renderöinti + upotetut fontit; kaavat MathQuillista voivat vaatia erillistä käsittelyä, **tämän todennus on iso riski, tehdään ensin pienellä spike-testillä**), tulostusasettelu; valinta ratkaisut mukaan/pois (oletus pois) | L10 | D10: riittääkö PDF selaimen tulostuksella |
| 84.L18 | **Omat pohjat**: tallenna taulu pohjaksi, nimeä, kaksoiskappale, poista; oma kanta `kiviruukki-templates` | L11 | – |
| 84.L19 | **Ulkoasu ja saavutettavuus**: Vaalea/Tumma/Korkea kontrasti (CSS-tokenit), projektoriystävällinen, WCAG 2.2 AA -tarkistus (kontrastit, fokus, ~44 px kohteet, kosketus), `prefers-reduced-motion`, ohjedialogi `?` ja puuttuvat pikanäppäimet (Ctrl+Y jos #1405 ei jo, nuolet, spotlight, paljasta seuraava, uusi taulu) | kaikki | D11: teemat; säilytä nykyiset taustavärit |

Pikanäppäinsääntö kaikissa: ei kirjoituksen, MathQuillin, numerokenttien, dialogien, kuvamerkintöjen eikä painikkeen aktivoinnin aikana (nykyinen `typing`-vahti rivillä 2319 on malli).

## 3. Yhdistämisjärjestys (konfliktien minimointi)
1. **Avoimet pienet Ruukkitaulu-PR:t ensin**, koska ne kaikki muokkaavat samaa 2 760 rivin tiedostoa ja sen juurikopiota (cmp): #1403 (värit) → #1405 (Peruuta/Tee uudelleen) → #1404 (onnenpyörän lista) → #1406 toteutuksineen (76.10), järjestyksessä tiedoston alkupäästä loppuun, ja jokainen yhdistää `main`in sisään (sääntö 4). #1354 ja #1345 (Luokkahuonetyökalut) ovat eri tiedostoissa, mutta #1354 voi siirtää polun `tyokalut/luokka`: yhdistettävä ennen L1:tä, jotta moduulijako ei tehdä väärälle polulle.
2. **Moduulijako 84.L1** (jaettu, yksin, ei muita luokkanäyttö-PR:iä auki), sitten testikehys **L2**.
3. **Pienet itsenäiset**: L3 (koko näyttö), L8 (tallennustila) voivat mennä missä tahansa kohtaa L2:n jälkeen.
4. **Uudet ominaisuudet** vaiheen mukaan, työ kerrallaan samassa tiedostossa (sääntö 3: sama kurssi yksi kerrallaan, tässä sama tiedosto): L4 → L5a → L5b → L5c → L6a → L6b → L7 → L9 → L10 → L11 …
5. Moduulijaon jälkeen eri osiot ovat eri tiedostoja, joten L8, L12, L14 voivat edetä rinnakkain muiden kanssa, jos ne eivät koske samaa tiedostoa; pidä silti enintään yksi PR kerrallaan `luokkanaytto.html`-rungossa ja `00-core.js`:ssä.

## 4. Riskit
- **Telakointi vs. sisältö**: piirrokset (`strokes`) ja kuvat riippuvat taulun koosta. En ole avannut piirtokoodia (rivit 2332–2527) enkä kuvien sijoitusta, joten en tiedä, ovatko koordinaatit suhteellisia vai pikseleitä. **[tarkistettava L5a:n alussa]**; jos pikseleitä, taulun leveyden muutos siirtää piirrokset tekstiin nähden → piirrokset ankkuroidaan sisältöön tai taulun sisäleveys pidetään vakiona ja vain sarake siirtyy. Tämä on koko sarjan suurin tekninen riski ja syy tehdä L5a ennen kuin muuta rakennetaan päälle.
- Ajastin-iframe latautuu uudelleen, jos DOM-solmu siirretään (aika nollautuu): telakointi vain CSS:llä.
- Kaksi koko näytön omistajaa (sivu vs. onnenpyörä): L3:n testi.
- Moduulijako rikkoo `file://`-käytön, jos käytetään ES-moduuleita: käytetään klassisia skriptejä.
- IndexedDB-versio: ei päivitetä (2.2). Vanha varmuuskopio pitää tuoda; testi L2:ssa.
- PNG-vienti ja kaavat (MathQuill DOM → kuva ilman kirjastoa): spike ennen L17:ää.
- Konfliktit: avoimet PR:t (1.6). Toimeksiannon kohdan 22 "ei pushata" tarkoittaa tässä projektissa: ei yhdistetä eikä julkaista; draft-PR:t pushataan, koordinaattori yhdistää.
- Pitkä sarja kuluttaa: pidä PR:t lyhyinä, malli Sonnet; ei Opus-orkestrointia ilman opettajan sanaa.
- Opettajan tekstit: uudet pohjat ja ohjeet ovat uutta sisältöä, vaativat hyväksynnän (`hyvaksynnat.md`).

## 5. Päätökset
**Opettajan päätöksiä tarvitaan** (suositus ensin):
- D1 Juurikopio: korvataan generoidulla paketilla (suositus) vai poistetaan? Mihin sitä käytetään?
- D2 Esitystilassa yläpalkki: piiloon vai himmeänä, joka tulee esiin hiirellä (nykyinen, kuollut CSS)?
- D3 Oletus vanhoille käyttäjille: Vapaa säilyy (suositus), uudet Telakoitu; vai kaikille Telakoitu ja siirto kertaviestillä.
- D4 Koko näyttö -nappi pois päärivistä (F-näppäin + Asetukset) vai säilyy.
- D5 Ajastimen valinnaiset ominaisuudet (varoitus, ylitys, päättymisaika) ja oletukset.
- D6 Ratkaisun sisällä kynä-merkinnät: ei tueta ensimmäisessä versiossa (suositus).
- D7 Tuntipohjien sisältö ja sanat (9 pohjaa).
- D8 Työskentelytilat: nuo kahdeksan.
- D9 Tunnin kulku: oma toteutus vai Luokkahuonetyökalujen rytmitys.
- D10 PDF = selaimen tulostus riittää.
- D11 Teemat (Tumma, Korkea kontrasti) ja projektoriystävällinen tila.
**Voidaan tehdä heti** (ei päätöstä): L1 (jako, kun avoimet on yhdistetty), L2, L3 (koko näytön korjaus), L8 (tallennustila ja nimet), L5c, L6b, L7, L13, L14 (näiden riippuvuudet ennen).

## 6. Työjonorivien luonnos (ei viety `tyojono.md`:hen)
```
- 84.L1 Luokkanäyttö: moduulijako (jaettu, yksin; `tyokalut/luokkanaytto.html`, `tyokalut/luokkanaytto/`, `scripts/classroom_bundle.py`, `test_onnenpyora.py`, `ci_scope.py`; ei käyttäytymismuutosta; vasta kun #1403/#1404/#1405/#1406 ja #1354 on yhdistetty; D1)
- 84.L2 Luokkanäyttö: testikehys `scripts/test_luokkanaytto.py` (8 kokoa, vanha varmuuskopio, tallennus, yksityisyys, konsolivirheet)
- 84.L3 Luokkanäyttö: koko näytön korjaus (`html:fullscreen`/`is-fullscreen`)
- 84.L4 Luokkanäyttö: esitystila (Esitä/Muokkaa, lukitus, hetkellinen merkintä; D2)
- 84.L5a/b/c Luokkanäyttö: telakointi (Telakoitu/Vapaa, sarake, laajennettu näkymä; D3)
- 84.L6a/b Luokkanäyttö: työkalurivi (päärivi, muokkausrivi ja popoverit, SVG-ikonit; D4)
- 84.L7 Luokkanäyttö: responsiivisuus ja Sovita näytölle
- 84.L8 Luokkanäyttö: automaattitallennuksen tila, Vie tiedostoon / Tuo tiedostosta
- 84.L9 Luokkahuonetyökalut: ajastimen parannukset (`tyokalut/…/ajastin`; D5; #1343/#1354 jälkeen)
- 84.L10 Luokkanäyttö: Ratkaisu (piilotetut ratkaisut; D6)
- 84.L11 Luokkanäyttö: tuntipohjat ja käynnistysasetus (D7)
- 84.L12 Luokkanäyttö: työskentelytila-widget (D8)
- 84.L13 Luokkanäyttö: taulujen hallinta (kaksoiskappale, järjestys, pienoiskuvat, kumoa poisto)
- 84.L14 Luokkanäyttö: kohdevalo ja laser
- 84.L15 Luokkanäyttö: tunnin kulku (D9)
- 84.L16 Luokkanäyttö: satunnaisparit/ryhmät (vain #1345/#1406:n jälkeen jäävä aukko)
- 84.L17 Luokkanäyttö: PDF/PNG/tulostus, ratkaisut pois oletuksena (D10; spike ensin)
- 84.L18 Luokkanäyttö: omat pohjat (kanta `kiviruukki-templates`)
- 84.L19 Luokkanäyttö: Tumma/Korkea kontrasti, WCAG 2.2 AA, ohjedialogi, pikanäppäimet (D11)
```
