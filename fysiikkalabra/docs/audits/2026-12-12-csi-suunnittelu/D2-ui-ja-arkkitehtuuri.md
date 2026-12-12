# D2: Kiviruukki CSI, UI-ehdotus ja tekninen arkkitehtuuri (vaihe 81.0, suunnitelma, ei toteutusta)

2026-12-12. Perustuu `BRIEF.md` kohtiin 12–15, 19, 20 ja `D1-kartoitus.md`:hen; väitteet on tarkistettu `fysiikkalabra/`-kansion lähteistä (polut
suhteessa siihen). **Ei vahvistettu** = ei tarkistettu koodista tai testattu. Tämä ei ole hyväksytty suunnitelma; ratkaisuavainta tai tapahtumakulkua
ei ole tässä eikä missään repossa olevassa tiedostossa (koordinaattorin rajaus 1). Luonnokset: `luonnokset/01…05-*.svg` (vain asettelu).
Kaikki ehdotetut uudet käyttöliittymätekstit on merkitty **[OL]** = opettajan lupa tarvitaan (`site.css` otsikko, `CLAUDE.md`: ei uutta UI-tekstiä ilman lupaa).

## Osa A: UI-ehdotus

### A1. Kurssisivu /CSI/: yksi oppimispolku (luonnokset 01 ja 05)
Sivulla on ylhäältä alas: otsikko ja slogan; yksi "Seuraavaksi"-rivi (Jatka-logiikka kuten `templates/jatka.js`); 12 lukua yhtenä numeroituna luettelona
(23 oppituntia, luvun alla oppitunnit); yksi linkki Tutkintakansioon (A4). Ei omaa valikkoa, ei välilehtiä, ei rinnakkaista rikospaikka-/aineistopolkua
kurssisivulla. Luonnoksen rivit ovat rakenteeltaan samoja kuin Ruukkilabran luku- ja yksikkökortit (`scripts/cardgrid.py`, `build.py`); sivu on pitkä
yksi sarake (`site.css`: lukusarake 38 rem, ei vaakavieritystä).

Mistä viisi pientä tietoa tulee (jokainen rivillä tai luvun alussa, ei erillisellä kortilla):

| Tieto | Lähde | Tila |
|---|---|---|
| Mitä tutkit | `unit.json` `description` (yksi lause = tutkimuskysymys) | kenttä on olemassa (`scripts/units.py` r. 20); sisältö uusi **[OL]** |
| Miksi / yhteys tapaukseen | luvun Pohdinta-vaihe (A2); kurssisivulle ei toista kenttää | ei uutta kenttää; jos halutaan riville, uusi `unit.json`-kenttä = jaettu muutos |
| Mikä tiede | `unit.json` `kind`; nykyiset arvot `physics, history, clil, french, lab, explorer, review` (`units.py` r. 58), ei kemiaa/biologiaa | uudet arvot (`chemistry`, `biology`, `common`) = **jaettu** `units.py` |
| Mitä seuraavaksi | Seuraava-linkki + "Seuraavaksi"-rivi | luvun automaattiset osat (`docs/decisions/oppituntisivun-osat.md`) koskevat FY-julkaisujärjestystä; ei vahvistettu toimiiko units-kurssilla |
| Miten liittyy tapaukseen | kaksi riviä Pohdinnassa + todistenumero (esim. E-05) | sisältö, ei mekanismi |

Vuorottelu: luvut kulkevat tarinan järjestyksessä (järjestyksen arviointi kuuluu oppimispolkuun, kohta 6, ei tähän dokumenttiin); UI ei ryhmittele aineittain vaan näyttää tieteen pienenä
tunnisteena (FY/KE/BI) rivin oikeassa reunassa, ettei polku katkea oppiainelohkoiksi.

### A2. Oppituntisivu: seitsemän vaihetta, ei uusia näkyviä osioita (luonnos 02)
Sama `templates/lesson.html` + `lesson.js` -pohja kuin FY-luvuilla (vaihepalkki Pohdinta · Ennusta · Tutki · Teoria · Esimerkit · Tehtävät · Testaa ja arvioi;
Ääneenluku-painike palkin oikeassa reunassa). Toimeksiannon 12 osiota kuvautuvat näin:

| Toimeksiannon osio | Vaihe | Miten ilman uutta osiota |
|---|---|---|
| 1 tutkimuskysymys ja yhteys tapaukseen | Pohdinta | luvun alun kysymys + todistenumero; `herata` |
| 2 oppimistavoitteet | Pohdinta (automaattinen) | "Tällä tunnilla opit" (`scripts/objectives.py`), ei käsin kirjoitettua |
| 3 ennakkohypoteesi | Ennusta | `choice`/`reflect` + ennuste lukitaan ennen mittausta (`predict`, `hide`) |
| 4 tarvittava teoria | Teoria | tiivistelmä; Ääneenluku lukee sen |
| 5 ydintehtävät | Tehtävät | ydintehtävät ensin, heti näkyvissä |
| 6 kokeellinen tutkimus | Tutki | oikea koe ensin; simulaatio vaihtoehtona, `experiment`-aktiviteetti |
| 7 mittausdata ja havainnot | Tutki | mittaustaulukko + CSV (`inquiry.js` 3b; vienti 52.1 ei vielä mainissa); havainnot omana kohtanaan ennen tulkintaa |
| 8 tulosten analyysi | Esimerkit | mallianalyysi toisella datalla (FY10 `tvt-*`-ohjeet linkkinä, ei kopiona) |
| 9 luotettavuus | Tehtävät | epävarmuustehtävä aina mukana; sisällöllinen vaatimus, ei osio |
| 10 johtopäätökset tapauksen kannalta | Testaa ja arvioi | "mitä tämä tulos kertoo ja ei kerro" + merkintä Tutkintakansioon |
| 11 itsearviointi | Testaa ja arvioi | `templates/selfassess.js` (rastit, `ruukkilabra:itsearvio:<luku>`) |
| 12 valinnaiset syventävät | Tehtävät (loppu) | merkitty syventäviksi; Ahjon laajempi toteutus linkkinä. Merkintätapa ei vahvistettu |

Ydinsisällöt näkyvät heti, jos vaihepalkki avaa kaikki vaiheet (`jk-stagebar`-käyttäytyminen ei vahvistettu units-pohjalla). Ohjatusta itsenäiseen:
`inquiry`-tukitilat Ohjattu · Osittain ohjattu · Itsenäinen (`docs/inquiry.md`, FY10) ja niiden käyttö lukujen 2→12 edetessä. Yritä ensin ja Ääneenluku tulevat
units-pohjan mukana (`templates/lesson.js`, `readaloud.js`); CSI-termien ääntämissäännöt `lang/`-`speech`-kohtaan (jaettu).

### A3. Käyttöliittymätekstit, joihin tarvitaan lupa
Kaikki alla olevat ovat ehdotuksia, **[OL]**: "Seuraavaksi", "Tutkintakansio", "Todisteet", "Rikospaikka", "Tutkintataulu", "Tutkimuspäiväkirja", tutkintataulun kuusi kenttää
(Mitä havaittiin · Mitä tukee · Ristiriidassa · Luotettavuus · Mitä ei voi päätellä · Lisätutkimukset; ovat toimeksiannon kohdan 15 sanat), "Vie päiväkirja", "Tuo päiväkirja",
"Tulosta loppuraportti", tyhjän tilan lauseet, virheilmoitukset tuonnissa. Mikään niistä ei saa mennä sivulle ennen lupaa; pilotissa käytetään vain jo hyväksyttyjä
Ruukkilabran tekstejä (Tarkista, Kopioi taulukko, itsearvion tasot) ja yllä olevat lisätään yhtenä listana opettajalle.

### A4. Täydentävät työkalut yhdessä paikassa
Periaate: **yksi Tutkintakansio-sivu**, ei neljää työkalua eikä rinnakkaista navigaatiota. Sivu on pitkä yksi sarake ankkureineen: Rikospaikka (pohjapiirros, luonnos 03) →
Todisteet (numeroidut kortit E-01…) → Tutkintataulu (luonnos 04) → Tutkimuspäiväkirja (luku kerrallaan). Luvut linkittävät suoraan ankkuriin (`#E-05`); kurssisivulla on
yksi linkki. Todistekortti näytetään myös sisällä luvussa vain sen luvun omista todisteista (kuva + numero), jolloin kansio on koonti eikä pakollinen kierros.
Sijainti: `tyokalut/csi/` (kuten `tyokalut/ahjo/`, `jaksot/ahjo` -malli D1 §6.1), oma kansio, sivu kurssin omasta datasta. Uusi polku vaatii `ci_scope.py`-rivin (jaettu).
Sivu ei ole luvun pakollinen osa: luku toimii ilman sitä (offline, ilman tallennusta). Rikospaikka: SVG-pohjapiirros, jossa 6–12 numeroitua merkintää, jotka ovat painikkeita
(≥ 40 px) ja jokaisella tekstivastine taulukossa pohjapiirroksen alla; ei Three.js, ei vedettäviä kohteita (`flSimDrag` 58.1 ei tarvita).

### A5. Visuaalinen identiteetti ja teemamekanismi
Ehdotus: grafiitinharmaa `#2b2f36` (otsake- ja tekstialueet), tummansininen `#1f3a5f` (linkit, numerot), hillitty turkoosi `#2f6f78` (aksentti, nykyinen luku), pohja Ruukkilabran
kerma `#f7f3ec`; todistenumerointi E-01… ympyränumerona (kuten `.jk-stage-n`); figuurit `--fig-*`-paletilla (`templates/site.css` r. 50–53); fontit olemassa olevat
(`templates/vendor/fonts`: Fraunces/Plus Jakarta Sans). Värit tarkistetaan kontrastiin (≥ 4,5:1 tekstille; turkoosi `#2f6f78` valkoisella ei ole mitattu, **ei vahvistettu**).

Mekanismi (tarkistettu): `scripts/jaksot.py` r. 55 `THEMES = ("ahjo", "kiviruukki", "ruukkilabra")` ja `jakso.json`:n `"theme"`; ilme tulee neljästä muuttujasta
`--jk-main, --jk-accent, --jk-soft, --jk-tint` (`site.css` r. 2923, vain `main:has(.jk-stagebar)`), `kiviruukki` = navy `#012169` + pinkki `#fca5c7` (`site.css` r. 1590, 1711).
Units-kurssin (B) sivun teemakenttä: `local-courses.json` `theme` (Kilparobotiikka käyttää `kiviruukki`-arvoa, `site.css` r. 1921); hyväksyykö `local_courses.py` uuden arvon, ei vahvistettu.

**Uusi teema `csi` on jaettu muutos** (`site.css` + teemalista `jaksot.py`/`local_courses.py`; CLAUDE.md sääntö 3: yksin, yhdistetään ensin). Vaihtoehdot:
(1) pilotti `ruukkilabra`- tai `kiviruukki`-teemalla + oma hero-kuva ja SVG-kuvitus (ei jaettua muutosta); (2) pieni teema-PR ennen pilottia (4 muuttujaa + yksi arvo, ~30 riviä).
**Suositus: (2)**, koska oma identiteetti on toimeksiannossa nimenomainen vaatimus ja muutos on pieni, mutta aikataulutetaan 80.1:n ja S3:n (#1326) jälkeen; siihen asti (1).

### A6. Saavutettavuus ja mobiili
- 360 px: yksi sarake, ohjaimet ≥ 40 px, teksti ≥ 17 px, ei vaakavieritystä (`check_layout.py`, kahdeksan leveyttä; `check_a11y.py`; luonnos 05).
- Pohjapiirros ei ole ainoa tietolähde: jokaisella merkinnällä tekstitaulukko ja `<title>/<desc>`; selitteet eivät nojaa pelkkään väriin (numero + muoto).
- Näppäimistö: merkinnät ja tutkintataulun kentät fokusoitavia; fokusrengas kuten `.ahjo-page a:focus-visible` (`site.css` r. 1733). Pinch-zoomaus sallittu.
- `prefers-reduced-motion` ja tulostus (`site.css` tuki, D1 §4.1): päiväkirjan tulostusasettelu osa loppuraportin vientiä (A, B4).
- Todisteiden kuvat: `alt` jokaisella (`check_a11y.py`); mikroskooppi- ja kromatogrammikuvat saavat tekstikuvauksen mitatuista suureista, ei vastauksesta.
- Lukiolaisnäkökulma: kolme klikkausta lukuun (kurssisivu → luku → vaihe); Tutkintakansio ei saa vaatia lukemista ennen luvun aloitusta.

## Osa B: Tekninen arkkitehtuuri

### B1. Kurssimalli: A (`jaksot/`) vai B (`units/`)
| Vaatimus (D1 §1.2) | A `jaksot/csi/` | B `content/fi/units/csi-*` |
|---|---|---|
| Tallennus (itsearvio, ennusteet) | ei; B 355 estää sitomisen FY:n tilaan | kyllä (`selfassess.js`, `inquiry.js`) |
| Itsearviointi (tavoitteet, rastit) | ei | kyllä |
| Yritä ensin, kokeet (`predict`, `hide`) | ei (`avattava`) | kyllä |
| Ääneenluku | ei (B 355) | kyllä (`readaloud.js`) |
| Katselmointiportti (3 katselmointia) | ei (`QUALITY.md` aukko 5) | kyllä (`units.py hash/status`, `reviews.py verify`) |
| Käännökset | `en/`, `fi-easy/` | `translations`, `content/<kieli>/units/` |
| Oma koodi tarvitaan | ei | ei, jos `units.py` sallii kurssin; `KINDS` ei sisällä kemiaa/biologiaa (jaettu) |

**Suositus: B** lukuihin (23 oppituntia = 12 yksikköä tai 23 yksikköä; jako ei vahvistettu), koska CSI:n arvo on mittaus + ennuste + itsearviointi + katselmointi: KE ja BI ovat alueita,
joilla repossa ei ole tiedeohjetta (D1 §7 kysymys 7), joten kolmen katselmoijan portti on riskinhallinnan pääkeino; A jättäisi laadun opettajan luvun varaan. TSC-mallin (A) hyvä puoli
on se, ettei jaettuja muutoksia tarvita; B vaatii: rekisteririvi (`local-courses.json`, jaettu), `KINDS`-arvot (`units.py`), mahdollisesti `concept_cards.py` ja teema.
**Riski**: ei vahvistettu hyväksyykö `units.py` uuden kurssikoodin ilman koodimuutosta (D1 §7); selvitetään ensimmäisessä jaettu-PR:ssä (nollakokeena tyhjä `csi-00`-yksikkö).
**Hybridi**: Tutkintakansio ja kurssin kuvitukset ovat A-tyylisiä omia tiedostoja (`tyokalut/csi/`, `csi/`), lukusivut B:tä.

### B2. Tiedostorakenne
```
fysiikkalabra/
  content/fi/units/csi-<NN>-<nimi>/        luvut (B); myöhemmin content/en/units/…
  csi/                                      kurssin oma data (uusi kansio; build lukee: jaettu, ks. B8)
    menetelmat/<menetelma>/                 yleiset menetelmät: spektrofotometri, kromatografia, mikroskooppi, elektroforeesi, tilasto …
      menetelma.json  ohje.md  kalibrointi/ referenssit/   (ei tapausaineistoa)
    cases/case-001/                         tapauspaketti (vain opiskelijalle turvallinen osa)
      case.json  fi/…  en/…  todisteet/  data/*.csv  pohjapiirros.svg  kuvat/
  assets/sims/csi/<nimi>/                   sim.js, model.js, sim.css; aineisto parametrina (ei kovakoodattua tapausta)
  tyokalut/csi/                             Tutkintakansio (rikospaikka, todisteet, taulu, päiväkirja)
  tests/csi/  scripts/csi.py  scripts/test_csi_*.py
```
Menetelmä ei tiedä tapauksesta: spektrofotometri-sim ottaa `?aineisto=<tapaus>/<todiste>` tai opettajan CSV:n; sama koodi palvelee CASE 002–007:ää ja muita kursseja
(`assets/sims/csi/` voi myöhemmin siirtää yleiseen kansioon; ei vahvistettu käytäntö, FY14 käyttää `assets/sims/fy14/`).

### B3. Tapauspaketin rajapinta (CASE 002–007 voi lisätä; ei toteuteta nyt)
`case.json` (kaikki kentät opiskelijalle turvallisia): `id`, `title`, `status`, `languages`; `hypoteesit[]` (`id` H1…, `nimi`; neutraalit); `henkilot[]` (`id`, kuvitteellinen nimi, rooli; huomaa B 366: aiempi rajaus
"ei henkilöitä, ei nimiä" koski toista työtä, vahvistettava opettajalta); `lausunnot[]` (viite henkilöön, teksti, ajankohta); `todisteet[]` (`id` E-NN, `tyyppi`, `kuvaus`, `menetelma` (viite
`csi/menetelmat/<id>`), `data` (CSV-polku), `sijainti` (pohjapiirros-merkintä), `luvut[]` (mitkä luvut käyttävät)); `laboratoriot[]` (mitä menetelmiä tapaus käyttää ja millä asetuksilla: pitoisuusalue,
aallonpituus, liuotinsarja jne.); `aikajana[]` (vain julkiset kellonaikaväitteet, ei todellista kulkua); `pohjapiirros`. **Ei kenttiä** `ratkaisu`, `todellinen`, `syyllinen`, parametreja joista totuus voidaan laskea.
CI-vartija `scripts/test_csi_ei_avainta.py`: kielletyt avaimet/sanat ja polut (`avain*`, `ratkaisu*`, `opettaja/`) epäonnistuvat; julkaistavat CSV:t eivät sisällä generaattoriparametreja.

### B4. Tutkintataulu ja päiväkirja: tallennus (BRIEF 15; ei kirjautumista, ei seurantaa)
- Paikallinen `localStorage` (teksti, pieni) ja tarvittaessa IndexedDB (kuvat; **ei pilotissa**, jotta `padstore.js`:n `MODULE_ID /fy\d+-/` ei tarvitse muutosta). Kaikki try/catch; sivu toimii ilman tallennusta.
- Avaimet (ehdotus, brief: `csi:`): `csi:v` (versio), `csi:taulu` (rivit: `{id, todiste, havaittu, tukee[], ristiriita[], luotettavuus, eiVoiPaatella, lisatutkimus, muokattu}`), `csi:paivakirja:<luku>`,
  `csi:ennuste:<luku>`. Huomio: muu sivusto käyttää `ruukkilabra:`-etuliitettä; `kaikki.js` poimii vain `fl:`/`ruukkilabra:` (`templates/kaikki.js` r. 20–35, tarkistettu) ja moduulitunnus on vain `fyN`,
  joten `csi:` on turvallisesti kaikki-viennin ulkopuolella. Yhdenmukaisuus vs. eristys: päätös **[OL]**.
- Vienti/tuonti: pilotissa oma JSON `ruukkilabra-csi` v1 (latauspainike, tiedostotuonti, esikatselu, yhdistäminen; ei lähetystä). Kun 80.1 (PR #1341, luonnos, **ei mainissa**) on mainissa, CSI rekisteröi `csi`-tietoryhmän
  `ruukkilabra-edistyminen`-formaattiin (kuvaaja per tietoryhmä; rekisteri-API ei vahvistettu, lähde: D1 §3.1). Loppuraportti: `window.print()` tulostusasettelulla + tekstilataus (Markdown); ei palvelinta.
- Tutkintataulussa ei pisteytystä, summia eikä "syyllisyys"-lukua (BRIEF 10, 15): rivit vain tukeva/ristiriitainen -merkintöinä, jotka opiskelija valitsee; ei automaattista johtopäätöstä.
- Jaetut muutokset tallennukselle: pilotissa **ei yhtään** (oma `templates`-ulkopuolinen skripti `tyokalut/csi/`:ssä); 80.1-liitos = jaettu (`kaikki.js`/rekisteri, `lang/`).

### B5. Ratkaisuavain
Avain ei koskaan (a) repoon, (b) selaimeen ladattavaan JavaScriptiin, (c) sivustolle (site-artefakti, PR-esikatselu). Opettajan kopio on hänen omassa tallennuksessaan (oma tiedosto). Jos opettajan tarkistustyökalu halutaan,
se avaa avaimen paikallisesti `<input type=file>`:llä eikä tallenna eikä lähetä; työkalun koodi ei sisällä avainta. Esimerkkidata on aina opiskelijalle turvallinen. Tarkistus: `test_csi_ei_avainta.py` (B3) + katselmoijalle
kielto lukea avaintiedostoa. Tämä kuuluu koordinaattorin rajaukseen 1.

### B6. Englanninkielinen versio myöhemmin
Luvut `content/en/units/…` (`translations: ["en"]`, `scripts/translate_kit.py`, FY9-malli); `case.json` kielineutraali, tekstit `fi/`, `en/` -kansioissa samoin id:in; UI-tekstit `lang/en.json`; sim-tekstit `sims.*` (`lang/`).
Numerot desimaalipilkku/-piste ja yksiköt LaTeXina (`check_i18n.py` pariteetti). Ei käännöstä ennen pyyntöä (`PORTAL_ARCHITECTURE.md`: ei uusia käännöksiä ennen pyyntöä).

### B7. CI-portit (D1 §4.3)
`units.py check`, `reviews.py verify` (kolme katselmointia), `check_lesson.py`, `test_inquiry.py`, `check_layout.py` (8 leveyttä), `check_a11y.py`, `test_sims.py`/`test_sim_text.py`/`test_models.py`
(jokaiselle uudelle simille `tests/sims/<id>.json`), `test_share.py` (og:image: yleinen jakokuva), `test_offline.py`, `local_courses.py`/`test_home.py`, `ci_scope.py`, uudet: `test_csi_manifest.py` (case.json-kentät,
viittaukset eheät), `test_csi_ei_avainta.py`. Täydentävät katselmoijat (BRIEF 18): kemia, biologia, tilasto, laboratorioturvallisuus, tarinan johdonmukaisuus: ensin `.claude/`-muutos (jaettu) tai ohjeena nykyisille kolmelle.

### B8. Jaetut muutokset (CLAUDE.md sääntö 3: yksin, yhdistetään ensin; ei samaan aikaan 80.1, 52.1, 58.1, 79.1b, S3 kanssa, D1 §6.2)
| # | Muutos | Tiedostot | Milloin |
|---|---|---|---|
| S-a | rekisteririvi `CSI` (status `planning`, ei opintopisteitä) + nollakoe `units.py` | `local-courses.json`, mahd. `scripts/local_courses.py` | pilotin alku |
| S-b | `KINDS` uudet arvot (+ mahd. `unit.json`-kenttä) | `scripts/units.py` (+ testit) | pilotin alku |
| S-c | `csi/`-datan validointi + `ci_scope.py`-rivi + workflow-rivi uusille testeille | `scripts/csi.py`, `scripts/ci_scope.py`, `.github/workflows/` | ennen kansion sisältöä |
| S-d | teema `csi` | `templates/site.css`, `scripts/jaksot.py`/`local_courses.py` | A5-suositus; 80.1 ja S3 jälkeen |
| S-e | `lang/{fi,en,fi-easy}.json` CSI-tekstit **[OL]**; sim-tekstit (tai `strings.json`, FY14-malli) | `lang/` | pilotin sim-PR |
| S-f | CSV-vienti kokeisiin (52.1, ei CSI:n oma) | `templates/inquiry.js`, `scripts/inquiry.py` | riippuvuus, ei CSI:n työ |
| S-g | liitos edistymisen vientiin | `templates/kaikki.js`, `lang/` | 80.1:n jälkeen (vaihe D) |
| S-h | käsitekortit CSI:lle, ääntämissäännöt, uusi lohkotyyppi | `kortit/`, `concept_cards.py`, `lang/` | vaihe D, ei pilotissa |
Kurssin omat (ei jaettua): `content/fi/units/csi-*`, `csi/**`, `assets/sims/csi/**` (paitsi `lang/`, `tests/sims/`, `STATIC`-rivi), `tyokalut/csi/**`. Työjonon `Varattu:`-rivi ja luonnos-PR ennen työtä (sääntö 2).

### B9. Avoimet kysymykset arkkitehtuurille
1. Hyväksyykö `units.py`/`local_courses.py`/`build.py` uuden kurssikoodin ja `theme`-arvon ilman koodia? (ei vahvistettu)
2. Osoite `ruukkilab.fi/CSI/`: nykyiset paikalliset kurssit ovat `<KOODI>.html` (`scripts/build.py`); kansiopolku `/CSI/` vaatii julkaisuasetuksen tai uudelleenohjauksen (ei vahvistettu).
3. 23 yksikköä vai 12 (katselmointikuorma 3 × yksikkö): suositus 23 oppituntia = 23 pientä yksikköä, jolloin hash- ja katselmointiyksikkö on oppitunti.
4. `csi:` vs. `ruukkilabra:csi-` avainetuliite (B4) **[OL]**.
