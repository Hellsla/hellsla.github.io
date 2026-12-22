# D. Jaettu tekninen arkkitehtuuri

**Tila: valmi (suunnitelma).** Perusta: `katselmoinnit/frontend.md` (koodin luku, vertailu) ja omat mittaukset (A). Rajaukset: staattinen HTML, GitHub Pages / ruukkilab.fi, offline, olemassa olevat URL:t ja deep linkit säilyvät, ei JS-frameworkeja, ei tilejä, analytiikkaa, taustapalveluita eikä kaupallisia riippuvuuksia.

## D.1 Nykytila lyhyesti

- **Build:** `scripts/build.py:66–67` kopioi `assets/shared/esitykset/` sellaisenaan `site/esitykset/`-hakemistoon. Ei generointia, ei esitystesteja (`ci_scope.py:261` luokittelee polun "jaetuksi kaikille sivuille" ja käynnistää oppituntien smoke-testit, mutta ei testaa esityksiä; `test_offline.py:38,43` sulkee ne pois).
- **Moottorit:** `kalvot.js` + `kalvot.css` (flare, kielitietoinen, kiviruukin, reflective, tekoalyagentit; 8,4 kB + 26 kB), pedagogiikka (oma inline-skripti), kehitystyö (oma animaatiomoottori, 10 SVG-skeneä, zoom-puu), `index.html` (käsin kirjoitettu katalogi).
- **Metatieto:** jokaisen kalvot-esityksen `<html>`-elementillä on jo `data-fi-title`, `data-en-title`, `data-fi-description` ja `data-en-description` — valmis pohja generointiin.

## D.2 Esitysten metatieto generoituna buildissa

`scripts/esitykset.py` (uusi, kevyt; ajetaan `build.py`:stä ja CI:ssä) lukee jokaisen esityksen HTML:n ja kirjoittaa `site/esitykset/esitykset.json` (ja tarvittaessa `index.html`:n kortit):

| Kenttä | Lähde | Generoitu? |
|---|---|---|
| diamäärä | `section.slide`-elementtien lukumäärä (kehitystyö: `g.scene`) | kyllä |
| reveal-askeleiden määrä | `.f`-ryhmät `data-f`-säännöllä (sama kuin kalvot.js) | kyllä |
| kielet | `l-t[lang]`-parit / `.L[lang]` / `data-*-title` | kyllä |
| otsikko, kuvaus (fi/en) | `data-fi-title`, `data-en-title`, … | kyllä (jo olemassa) |
| päivitysaika | `git log -1 --format=%cs -- <tiedosto>` | kyllä (CI: kloonin syvyys riittävä; muuten tiedoston mtime ei kelpaa) |
| esikatselu | 1. dian pienoiskuva: Playwright-skripti `scripts/esitykset_esikatselut.py` (1280×720, WebP, 480 px) buildissa tai CI:ssä, ei commitoitu | kyllä |
| keskeinen kysymys, yleisö, kesto | `data-kysymys`, `data-yleisö`, `data-kesto` esityksen `<html>`-attribuutteina (fi+en) | **käsin** (esittäjän arvio; "kesto" ei ole mitattu) |
| ryhmä (portfolio-kysymys) | `data-ryhma` | **käsin** (opettajan päätös) |

Tarkistukset samassa skriptissä: jokaisella esityksellä on kaikki kentät, `l-t`-parit ovat täydelliset, diat id-uniikit, kaikki `src`/`href` olemassa, ei ulkoisia latauksia. Katalogi renderöidään staattiseksi HTML:ksi (ei ajonaikaista `fetch`-kutsua; toimii `file://`-esikatselussa). Esikatselukuvat eivät tarvitse seurantaa.

## D.3 Moottoriarkkitehtuuri (suositus: vaihtoehto C, hybridi)

Vaihtoehdot (frontend.md 4.2):

- **A. Yksi `kalvot.js` moduuleina.** Ei rakennusvaihetta, käsin kirjoitettu HTML säilyy. Kasvaa nykyisestä 8 kB:sta arviolta 20–25 kB:aan.
- **B. Täysi generointi lähdetiedostoista.** Hylätty: esitykset ovat visuaalisesti käsintehtyjä (SVG, CSS esityskohtaisesti); malli-DSL joko rajaa suunnittelun tai paisuu (arvio L–XL); nykyisen "kopioi sellaisenaan" -build on yksinkertaisuuden etu.
- **C. Hybridi (suositus):** A:n ajonaikainen moottori + kevyt Python-tarkistus ja -katalogi (D.2). Sisältö pysyy käsin kirjoitettuna HTML:nä.

**Moduulit** (`kalvot.js`; yksi tiedosto, ei bundleria; kytketään esityksen `data-kalvot="notes timer overview read"`-attribuutilla):

| Moduuli | Tehtävä |
|---|---|
| core | dia, askel, `.f`/`data-f`-ryhmät, id-osoitteet, näppäimet, tapahtumat `kalvot:slide`, `kalvot:step` |
| keys | näppäinsäännöt yhtenäisinä (D.5), modifierisuodatus, tekstikenttien esto (myös `contenteditable`) |
| touch | pyyhkäys + vierityskonteksti (D.6) |
| lang | `?lang`, kielinappi, linkit ja iframe-osoitteet; *ei tallennusta* |
| read | lukutila (D.4) |
| overview | valopöytä (`O`) |
| notes | muistiinpanot samassa ikkunassa (`N`), esittäjäikkuna (D.8) |
| timer | ajastin (vain esittäjänäkymä; ei live-aluetta paitsi 10/5/1 min) |

**Kehitystyön animaatio** pysyy omana kohtausmoottorinaan (zoom-puu ei ole dia-malli), mutta käyttää jaettua `esitys-yhteinen.js`-ydintä: kieli, koko näyttö, näppäinsuodatus, tokenit ja fontit. **Ruukkilabran pedagoginen idea** siirretään `kalvot.js`:n päälle (sen kaksi Askel-sarjaa muuttuvat `.f`-askeliksi; M).

**Jaetut CSS-komponentit:** yksi `kalvot.css`, jossa tokenit (väri, fontti, skaala), `l-t`-säännöt, painikkeet, `.bar`, `.notes`, `.scroll`, tulostus ja kontrastitokeni `--hot-text`. Neljä `@font-face`-kopiota ja neljä `:root`-lohkoa (kalvot.css, pedagogiikka, index, kehitystyö) yhdistetään; kehitystyön vihertävän musta tumma teema korvataan neutraalilla hiilellä (opettajan päätös 2026-12-05).

**Migraatio:** vaiheittain, jokainen vaihe omana PR:nään ja jokainen esitys säilyttää URL:nsä ja `#n`-linkkinsä (E-moottori-sarja): (1) pienet korjaukset olemassa olevaan moottoriin; (2) testit; (3) uudet moduulit lisätään ilman että mikään esitys muuttuu (oletuksena pois päältä); (4) esitykset kytketään yksi kerrallaan.

## D.4 Lukutila samasta sisältölähteestä

`kalvot.css:4` kuvaa jo toimivan JS-vapaan asettelun ("every slide is shown, one under another") ja `.f` näkyvät ilman `.js`-luokkaa. **Lukutila = `.js`-luokan poisto + `inert`/`aria-hidden` -nollaus + `.bar` piiloon + muistiinpanot näkyviin dian alle** (S; frontend.md 4.4). Aktivointi: nappi, `L`, osoite `?tila=lue` (tai `#lue`). Kehitystyölle vastine: kertojan tekstit (`a.say`, 50 kpl) staattisena tekstinä + staattinen koko kaavio. Sisällysluettelo generoidaan dioista (otsikko + id). Tulostus käyttää samaa lukutilaa. Aseman säilyminen: dian id säilyy tilaa vaihdettaessa.

## D.5 Näppäinoikotiet (ehdotus)

| Näppäin | Toiminto | Nyt |
|---|---|---|
| → ↓ PageDown Space | seuraava askel / dia | kyllä |
| ← ↑ PageUp Shift+Space | edellinen | osittain (Shift+Space nyt eteenpäin) |
| Shift+→ / Shift+← | seuraava / edellinen **dia** (ohi askeleiden) | ei |
| Home / End | ensimmäinen / viimeinen dia | kyllä |
| F | koko näyttö | kyllä |
| A | näytä koko dia (kaikki askeleet) | ei |
| O | yleiskatsaus | ei |
| R | aloita dian reveal alusta | ei (**päätös**: tai R = tilanvaihto; ehdotus: R = reveal alusta) |
| L | lukutila päälle/pois | ei |
| N | muistiinpanot | ei |
| ? | ohje (näppäimet) | ei |
| Esc | sulje yleiskatsaus/ohje; koko näytöstä selain | vain selain |

Säännöt: Ctrl/Alt/Meta-yhdistelmät eivät koskaan käsitellä (korjaa pedagogiikan Ctrl+F ja Alt+←/→ sekä kehitystyön Alt+←); tekstikentissä ja `contenteditable`-alueilla ei toimintoa; kun tila on lukutila tai alle 760 px:n kortti ja sisältö vierittyy, Space/PageDown/↑/↓ vierittävät natiivisti ennen diaa (WCAG 2.1.1, 1.4.4).

## D.6 Kosketuseleet ja vieritettävät alueet

Nykyinen virhe: `kalvot.js:110–115` pelkkä `touchstart/touchend` ilman vierityskontekstia. Korjaus: (1) `touchstart`: jos kohde on vierittyvän esivanhemman sisällä (`closest('.scroll,table,[data-noswipe]')` jolla `scrollWidth > clientWidth`), pyyhkäisyä ei tulkita diaksi; (2) `.scroll{touch-action: pan-x pan-y}` (taulukot, kaaviot, simulaatiot, zoomattavat kuvat: `data-noswipe`); (3) vieritettävä alue saa `tabindex="0"`, `role="region"` ja nimen (WCAG 2.1.1, 4.1.2); (4) iframe: `pointer-events:none` kunnes käyttäjä aktivoi; (5) mittaus ennen/jälkeen samalla `swipe.js`-testillä (liite: testiskripti kuvataan E-testaus-1:ssä).

## D.7 Dia- ja skeneosoitteet, kieli, assetit

- **Osoitteet:** `section.slide[id="agentti"]` → `#agentti`; askel `#agentti/3`; nykyiset `#7` ja `#7.3` säilyvät yhteensopivina; `hashchange` hoitaa; **ei `pushState`** (selaimen "takaisin" lähtee esityksestä; säilytetään). Kehitystyö: `#skene-jono`, `#skene-jono/2` (`data-i` ja `order` olemassa). Testi: id:t uniikit; kaikki vanhat `#n` toimivat.
- **Kieli:** yksi sääntö kaikille: `?lang=fi|en` voittaa; muuten sivun oma kieli; **ei `localStorage`-tallennusta** (kehitystyön `rl-lang` poistetaan tai kirjataan tietosuojasivulle; suositus: poistetaan) eikä selaimen kielen luentaa (ennustettavuus); kielenvaihto päivittää osoitteen (`?lang=en#agentti/3`) ja säilyttää dian ja askeleen kaikissa moottoreissa; takaisin-linkki, katalogilinkit ja iframe-osoitteet kantavat kielen.
- **Assetit:** esityksen kuvat ja SVG:t vain `esitykset/`-alihakemistoissa; kuvien `alt` fi+en `data-*-alt`; esikatselukuvat generoidaan. Esitysten tiedostolista esilataus-/offline-käyttöön (`offline.js`:n tarkistus; frontend.md löydös 14): ainakin iframe-diat ja niiden sivut precacheen.
- **Erikoisanimaatiot** (kehitystyö, tekoalyagentit): pause-/reduced-motion-tuki kaikille päättymättömille animaatioille (WCAG 2.2.2); animaation toisto lukutilassa vain pyydettäessä.

## D.8 Puhujan muistiinpanot: tekninen vaativuus ja suositus

Nykytila: muistiinpanot vain **tekoalyagentit**-esityksessä (18 `<aside class="notes">`, fi+en, ≈ 490 sanaa suomeksi; `display:none`). Kehitystyössä 50 kerrontalausetta. Muissa 0.

| Vaihe | Sisältö | Vaativuus | Riskit |
|---|---|---|---|
| 1 | `N` näyttää muistiinpanot samassa ikkunassa; lukutilassa muistiinpanot näkyvät selitystekstinä | S | yleisö näkee jos ikkuna jaetaan |
| 2 | **Esittäjäikkuna:** `P` avaa `?esittaja#id` käyttäjän eleestä; **BroadcastChannel**(`kalvot:`+polku) synkronoi dian ja askeleen, varalla `window.opener.postMessage` (sama origin); näyttää nykyisen ja seuraavan dian, muistiinpanot ja ajastimen; ei tallennusta | L | popup-esto (vain käyttäjän eleestä); projektori/toinen näyttö: käyttäjä vetää ikkunan, Window Management API vain Chromiumissa; tilan synkka uudelleenlatauksessa (`hello`-viesti); `file://`-käyttö rajoitettu, https ok |
| 3 | Kaukosäädin puhelimesta | – | vaatisi palvelimen tai WebRTC:n: **ei toteuteta** (rikkoo staattisen, offline, ei taustapalvelua) |

**Suositus:** tee vaihe 1 heti moottorin yhteydessä ja vaihe 2 omana PR:nään vasta kun muistiinpanoja on vähintään kolmessa esityksessä (muuten työ menee hukkaan); aloita sisällöstä (kirjoita fi+en-muistiinpanot lippulaivalle ja reflektiiviselle), koska moottori on halpa ja sisältö on kallista.

## D.9 Testaus

`scripts/test_esitykset.py` (E-testaus-1; Playwright on CI:ssä jo; **ci_scope-rivi**, ettei esityskorjaus laukaise oppituntien smoke-testejä; oma jobi, ei yli kaksi selainta per ajaja, noudata `ci_parallel.py`-ohjetta):

1. **Staattinen:** jokaisella diaalla otsikko tai `aria-label`; `l-t`-parit täydet; `data-f`-ryhmät; id:t uniikit; paikalliset `src`/`href` olemassa; ei `http`-latauksia; jokainen esitys katalogissa; `img` jolla `alt`; metatiedot täydet.
2. **Selain** (1280×720, 1920×1080, 390×844 × fi/en × vaalea/tumma): kaikki diat ja askeleet näppäimillä **molempiin suuntiin**; ei konsolivirheitä; ei rikkinäisiä kuvia (`naturalWidth>0`); ei ylivuotoa (`scrollWidth<=clientWidth`, `scrollHeight<=clientHeight` — ylivuoto leikkautuu nyt hiljaa `overflow:hidden`-säännöllä); pienin renderöity teksti ≥ raja (14 px mobiili, 18 px projisoitu); leikkautuneet kaavat (KaTeX/SVG `foreignObject`: bounding-box dian sisällä); fokus ei piilotettuun sisältöön ennen paljastusta; pyyhkäisytesti vieritysalueen yli; kielen säilyminen, `?lang=en#5`, takaisin katalogiin samalla kielellä; lukutila/esitystila/koko näyttö; reduced-motion; tulostus (`page.pdf`, sivumäärä = diamäärä).
3. **Kontaktilehdet** (fi+en) generoidaan samalla ajolla artefaktina (`site-preview`-tyyli), ei commitoida.
4. **Saavutettavuus:** kontrastilaskenta tokeneista; axe-core vain jos lisäys on riippuvuudeton (muuten oma tarkistus).

## D.10 Ylläpitokuorman minimointi

Yksi moottori ja yksi tyylitiedosto; metatieto ja katalogi generoitu; testi estää rakenteelliset regressiot; muistiinpanot ja lukutila samasta HTML:stä (ei toista sisältölähdettä); käsin kirjoitettavaa jää vain sisältö ja kolme–neljä `data-`-kenttää. Uusi esitys = yksi HTML + yksi rivi ei mitään (katalogi generoituu). Kaikki säännöt kirjataan `esitykset/README.md`:hen (puuttuu nyt).
