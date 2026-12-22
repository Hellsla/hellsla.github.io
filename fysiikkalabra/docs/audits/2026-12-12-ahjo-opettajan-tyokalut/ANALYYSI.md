# Ahjo – opettajan työkalut: kartoitus (työjono 79.1, 2026-12-12)

> **Nimeäminen (opettaja 2026-12-13, B 400):** "Ahjo" on vain makerspace-tila ja Ahjo 1 / Ahjo 2. Opettajan työkalut ovat
> **Luokkahuonetyökalut / Classroom tools**, polku `tyokalut/luokka/` (+ `en/`), ei Ahjo-nimeä, -merkkiä eikä ristiinlinkkejä; tämän tiedoston
> polut `tyokalut/ahjo/`, `ahjo.js`, `ahjo.css`, `window.Ahjo`, `test_ahjo_tyokalut.py` ja avain `ahjo:v1:rytmitys` ovat nyt `tyokalut/luokka/`,
> `luokka.js`, `luokka.css`, `window.Luokka`, `test_luokkatyokalut.py` ja `luokka:v1:rytmitys`. Kehäajastin: `ahjo-kehaajastin.html` → `kehaajastin.html` (tyokalut/ ja juuri; opettaja laajensi nimeämisen osoitteisiin 2026-12-13, ei ohjausta), `luokkanaytto.html` + juurikopio viittaavat uuteen nimeen. Muu teksti on historiaa sellaisenaan.

Toimeksianto: `BRIEF.md`. Suunnitelma PR 1–10: `SUUNNITELMA.md`. Tämä tiedosto kertoo, mitä repossa jo on, mitä sitä ei
pidä tehdä uudelleen ja mihin Ahjo kytkeytyy. Kaikki on luettu tiedostoista 2026-12-12 `main`-haarasta (ca18f1ca);
mitä ei ole luettu, sanotaan erikseen.

## 1. Visuaalinen järjestelmä ja Ahjon identiteetti

**Ahjo on jo olemassa, ja se on koulun oma ilme, ei erillinen brändi.**
- Värit: yönsininen `#012169`, pinkki `#fca5c7` (pehmeä `#fde4ee`, tehosteena `#e0679f`), valkoinen ja musta; pinta
  `#f3f5f9`, teksti `#0b1638`, harmaa `#3c4563`, viiva `#dfe5eb` (`templates/site.css` `main.ahjo-page`, rivit 1710–1712;
  sama paletti `main.kr-theme` rivi 1923 ja `main.about-page` rivi 1589).
- Kirjasimet: Lato (otsikot 400/700/900) ja Work Sans (teksti), omalta palvelimelta `templates/vendor/fonts/`
  (`@font-face` `site.css`:ssä rivit 1705–1709; lisenssit `LICENSE-lato.txt`, `LICENSE-work-sans.txt`, molemmat SIL OFL).
- Logo: alkuperäinen Ahjo Makerspace -logo (`assets/shared/brand/ahjo-makerspace-logo.svg`, pieni 48 px:n merkki
  `ahjo-makerspace-merkki.svg`; PNG `ahjo-180.png`, `ahjo-32.png`; juuressa `brand/ahjo-makerspace-logo.png`). Ruukkilabran
  oma logo on erikseen (`ruukkilabra-logo*.svg`).
- Kuvitus: `scripts/ahjo_art.py` piirtää tasaiset vektorikuvat samalla paletilla (`assets/shared/ahjo/*.svg`); moduulikuvakkeet
  (`assets/shared/theme-icons/`, `module-icons/`) ovat 48 px:n ruutuja pyöreäpäisillä viivoilla (2,75 px), yksi aksenttiväri.
- Ahjon sivut: `scripts/ahjo.py` (`ahjo.html`, `ahjo-materiaalit.html`, `ahjo-turvallisuus.html`, `ahjo-1.html`, `ahjo-2.html`;
  jaksopohja `jaksot/ahjo/jakso.json`). Se on **koulun Makerspace-kokonaisuus**; "Ahjo – opettajan työkalut" on sen rinnalle
  tuleva työkalusarja, jonka on näytettävä samalta (sama logo, paletti, kirjasimet).
- Opetusmateriaalin (`site.css` juuri) paletti on eri (kerma `#f7f3ec`, vihreä, Fraunces/Plus Jakarta Sans). Ahjon työkalut
  seuraavat **Ahjon**, eivät oppituntisivun ilmettä; Ruukkilabran kuvakkeiden tyyli (pyöreät viivat, yksi aksentti) otetaan
  mukaan.

**Päätös PR 1:ssä:** `tyokalut/ahjo/ahjo.css` käyttää Ahjon paletin ja kirjasimet sellaisinaan, kirjasimet kopioituna
`tyokalut/ahjo/fonts/` (lisenssitiedostot mukana), merkki kopioituna `tyokalut/ahjo/brand/ahjo-merkki.svg`. Kopiointi
pitää hakemiston itsenäisenä (rakennus kopioi koko `tyokalut/`-kansion `site/tyokalut/`-kansioon, `build.py` rivit 1889–1890)
eikä vaadi jaettujen tiedostojen muutosta.

## 2. Nykyiset navigaatiot

- **Työkalut-sivu** (`tyokalut.html`, en: `en/tyokalut.html`): `build.py` `teacher_page_body()` (rivi ~275); tekstit
  `lang/<kieli>.json` avaimet `teacher.*` (31 kpl: `title`, `lead`, `screen_h`, `screen_open`, `grading_h` …). Sivulla on
  esittelyvideo, pedagogiikkaosio, linkki Ruukkitauluun (`tyokalut/luokkanaytto.html`) ja arviointisivun lataus. Sinne ei ole
  linkkiä Ahjoon.
- **Ahjon omat sivut** (`ahjo.py`): oma `<nav class="ahjo-nav">` (Etusivu, Materiaalit, Laitteisto, Turvallisuus) ja yhteinen
  sivuston ylätunniste. Ei kosketa.
- **Ruukkitaulu ja kehäajastin** ovat yksittäisiä tiedostoja ilman sivuston navigaatiota; paluu tapahtuu selaimen takaisin-
  napilla. Uudet Ahjon sivut saavat oman jaetun palkin (`ahjo.js`), mutta Ruukkitaulussa (koko näytön sovellus) palkkia ei
  ole eikä pidä lisätä: se rikkoisi luokkanäytön "ei tarpeetonta navigaatiota" ja vaatisi juurikopion muutoksen.
- Ruukkitauluun ei pääse Ahjosta muuten kuin linkillä; PR 5:n Ahjon oma luokkanäyttö korvaa tämän tarpeen.

## 3. Jo toteutetut työkalut: älä toteuta uudelleen

### `tyokalut/luokkanaytto.html` ("Ruukkitaulu", 158 kt, yksi tiedosto)
Luettu: rakenne, avaimet ja `scripts/test_onnenpyora.py`:n kuvaus. Sisältää:
- taulut (välilehdet, lisää/nimeä/poista, vienti/tuonti `board-io`), muistiinpano (teksti, kaavat MathQuillilla, kuvat,
  piirtotyökalut), kello (`widget-clock`), ajastin (`widget-timer`, upotettuna `ahjo-kehaajastin.html?min=N` iframessa),
  onnenpyörä (`#wheel`: tilat numero / nimi / kysymys / nimi+kysymys, Kierros ⟳, ✓/✗-pisteet vain muistissa, "Poista arvottu",
  Nollaa, äänet Web Audio, "Näytä isona", animaation ohitus `prefers-reduced-motion`illa, nimien muunto "Etunimi S"),
  laskin (`#calc`) ja kaavakortit; fi/en-kielinappi; taustat.
- Tallennus `localStorage`-avaimilla `kiviruukki.bg`, `.board`, `.cards`, `.drawing`, `.note`, `.timerMinutes`, `.lang`,
  `.penColor`/`.penSize`/`.penTool`, `.toolbar`, `.editorSize`, `.calcScaled` ja taulukohtainen `KEY` (luettu `getItem`-kutsuista).
  **Nimiä ja pisteitä ei tallenneta** (`test_onnenpyora.py` varmistaa, ei IndexedDB-, eväste- tai verkkopyyntöä).
- Juurikopio `kiviruukki-classroom-screen.html` on tavu tavulta sama ja `test_onnenpyora.py` vertaa sitä (CI:ssä checks-5).
  **Tämä PR ei koske kumpaankaan.** (Jonorivi 76.4 muutti äskettäin pyörän pisteytystä; se on jo `main`issa.)
- Ei BroadcastChannelia, ei QR-koodia, ei mikrofonia, ei ryhmäjakoa, ei joukkuepisteitä, ei sekuntikelloa, ei vaiheistettua
  aikataulua (grep: `BroadcastChannel`, `QRCode`, `getUserMedia` eivät esiinny; `AudioContext` vain pyörän äänessä).

### `tyokalut/ahjo-kehaajastin.html` (89 kt; juurikopio `ahjo-kehaajastin.html` identtinen `diff`)
Kevyt iframe-ajastin: oletus 60 s, `?min=5` (myös desimaalit), välilyönti käynnistää/pysäyttää, −1/+1 minuutti, nollaus,
ääni päälle/pois. **Löydös:** sivu lataa Lato- ja Work Sans -kirjasimet Google Fontsista (`fonts.googleapis.com`,
`fonts.gstatic.com`, rivit 8–10) eli tekee ulkoisen pyynnön, vaikka muu työkalusarja ei tee. Uusille Ahjon työkaluille ei
sallita ulkopuolisia pyyntöjä (toimeksianto kohta 10); tämä on **olemassa oleva** poikkeus. Ehdotus: PR 2:ssa Ahjon oma
ajastin korvaa tämän käytön, ja erillinen pieni korjaus (kirjasimet paikallisesti tai järjestelmäkirjasimet) tehdään
`luokkanaytto.html`:n ja kehäajastimen juurikopioiden kanssa yhdessä PR:ssä. Kerrotaan koordinaattorille.
Muita juuren `ahjo-*.html`-tiedostoja (`ahjo-ajastin.html`, `matinkylan-ajastin.html` …) ei ole luettu; ne ovat vanhoja
koulun sivuja, joihin Ahjo ei linkitä.

### Muu
- `tyokalut/` sisältää myös `kuvat/` ja `video/` (Työkalut-sivun kuvat) ja `lib/` (jQuery, MathQuill, Abitti; lisenssit
  `LICENSE-*.txt`). Arviointisivu `palautus/arviointi-*.html` kopioidaan sinne CI:ssä; ei kosketa.

## 4. Kysymyskomponentit ja paikallinen tallennus (PR 7 ja 9 varten)

- **Kysymysaineisto, joka voidaan hyödyntää** (luettu rakenne, ei sisältöä): käsitekortit `kortit/fy1.json` … (kenttä
  `kortit[]`: `id`, `kasite`, `maaritelma`, `aihe`, `luku`); oppituntien `inquiry.json` (`learn` = oppimistavoitteet,
  `activities[]` jossa ennuste-, tarkistus- ja syventävät kysymykset), `exit-ticket.json`, `exercises/exercises.json` (monivalinta ja
  numerotehtävät), FY9:n `pankki/`. Tämä aineisto on opiskelijan oppimista varten ja katselmoitu; Kysymyspankki **lukee**
  sitä (linkki tai tuonti opettajan valinnasta) eikä kopioi sitä (`CLAUDE.md`: "a bank resource has one home and is linked").
  Tarkka kenttäkartta tehdään PR 7:ssä.
- **Oppimistavoitteet** (PR 6 "Oppitunnin ohjelma"): `inquiry.json` `learn` (2–3 riviä, kielioppi `scripts/objectives.py`),
  moduulien tavoitteet `curriculum.json`. Luku- ja vaihderakenne: seitsemän vaihetta (herata … tarkista).
- **Opiskelijan tallennus** (ei sekoiteta opettajan dataan): `localStorage`-avaimet `ruukkilabra:*` (`vastaukset:`, `itsearvio:`,
  `tehty`, `kortit`, `viimeisin`, `fy9-valmentaja`, `fy9-tavoite`, `fy9-polku`, `fy9-koetila`, `readaloud:speed` …) ja
  IndexedDB (`templates/padstore.js`, formaatti `ruukkilabra-ratkaisut` v1; `templates/kaikki.js`, formaatti
  `ruukkilabra-kaikki` v1 SHA-256-tarkistussummalla `modules`/`progress`/`site`-rakenteesta, tuonti: puuttuvat lisätään,
  eroavat kysytään).
- **Yhteiset komponentit PR 9:lle:** malli (JSON, `format`+`version`+`created`+`content_sha256`, versiovirhe hylätään,
  tiedoston lataus `Blob`+`download`, tuonti `FileReader` ja validointi ennen kirjoitusta) otetaan, mutta Ahjo saa **oman
  formaatin** `ahjo-opettaja` v1 ja omat avaimet `ahjo:*`. `kaikki.js` ei ole kirjastona käytettävissä sellaisenaan
  (sidottu sivun lohkoihin `#kaikki-tyo`, `window.flPadStore`); PR 9 irrottaa ainoastaan tarvittavan pienen apufunktion
  Ahjon omaan tiedostoon, tai kopioi mallin perustellusti (ei jaettujen tiedostojen muutosta Ahjon PR:ssä).
  `SITE_KEYS` ei saa koskaan sisältää `ahjo:*`-avaimia, ja `ahjo:*` ei saa joutua opiskelijan työtiedostoon.
- Opettajan arviointisivun avain `ruukkilabra:arviointi:` (Työkalut) on opettajan tietoa ja pidetään erillään.

## 5. Tiekartta ja jono

- `docs/ROADMAP.md` on alueittain (A–D); Ahjo-työkalusarja ei ole siinä. Ehdotus: uusi alue "E. Opettajan työkalut (Ahjo)"
  tai rivi kohtaan Area B/D ja järjestysnumero 79; koordinaattori päättää. Jokaisen PR:n jälkeen päivitetään tiekartan rivi
  (toimeksianto kohta 11). Tässä PR:ssä tiekarttaa ei muuteta (jaettu dokumentti, koordinaattorin vastuulla; ehdotus alla).
- `docs/tyojono.md` on ainoa jono; rivi 79.1 on merkitty `Varattu`. PR 2–10 lisätään riveiksi 79.2–79.10, kun koordinaattori
  on kirjannut hyväksynnän (toimeksianto = B-rivi).
- Käytössä oleva rajoitus: `CLAUDE.md` Never: ei opiskelijatietojen keräystä, ei tilejä, ei seurantaa. Ahjo kerää **opettajan
  omia** valintoja vain tämän selaimen paikalliseen muistiin; opiskelijatietoja ei tallenneta (ei oletuksena nimiä).

## 6. Työnjako: mitä Ahjo tekee itse, mitä linkittää (älä kopioi)

| Toiminto | Nyt | Ahjo |
|---|---|---|
| Onnenpyörä (nimet, numerot, kysymykset, kierros, ✓/✗) | Ruukkitaulussa, testattu, valmis | **Ahjo linkittää Ruukkitauluun** ("Onnenpyörä" avaa taulun pyörä edellä, tai sen sivun, jossa pyörä on). Ahjon oma onnenpyörä (PR 3) tehdään vain, jos opettaja haluaa pyörän ilman taulua; silloin se on **yksi koodi** (koodi jaetaan, ei kopioida): pyörälogiikka erotetaan Ruukkitaulusta vasta, kun `test_onnenpyora.py` suojaa molempia. Suositus: PR 3 tarkistaa ensin, riittääkö linkki + "pyörä erillisenä näkymänä" (`?` parametri Ruukkitaulussa, jaettu muutos). |
| Ajastin | Ruukkitaulun kortti + `ahjo-kehaajastin.html` | PR 2: Ahjon oma ajastin (valmiit ajat, todellinen päättymisaika, lisää aikaa, koko näyttö) **korvaa** kehäajastimen käytön Ahjossa; kehäajastin jää Ruukkitaulun kortin sisään, kunnes PR 5 tuo ajastimen luokkanäytölle. |
| Kello | Ruukkitaulussa | Ei uutta; Ahjon luokkanäyttö (PR 5) näyttää kellon omalla yksinkertaisella komponentilla vain jos tarvitaan. |
| Laskin, kaavat, muistiinpano, piirto | Ruukkitaulussa | Ei Ahjoon; linkki. |
| Sekuntikello, rytmitys, ryhmäjako, joukkuepisteet, työpistekierto, työskentelytila, QR, ohjelma, kysymyspankki, äänestys, äänitaso, vastauskortit | Ei ole | Uudet, PR 2–10 |
| Luokkanäyttö usealla työkalulla + ohjausikkuna | Ruukkitaulu on yksi korttinäkymä, ei ohjausikkunaa | PR 5: Ahjon oma `luokkanaytto`, valmiit asettelupohjat; Ruukkitaulu pysyy opettajan "vapaana työpöytänä" ja muistiinpanotauluna. |

Periaate: yksi koti jokaiselle toiminnolle; kun Ahjon versio valmistuu ja on parempi, vanha pysyy ennallaan (juurikopiot ja
testit), ja linkki osoittaa uuteen vasta opettajan hyväksynnällä.

## 7. Riskit ja avoimet kysymykset (koordinaattorille / opettajalle)

1. **Nimi**: "Ahjo" tarkoittaa jo Makerspace-kokonaisuutta (`ahjo.html`). Käyttäjälle sivu on "Ahjo – opettajan työkalut";
   etusivun logo on sama Ahjo-merkki. Sekaannus vältetään pitämällä työkalusarja polussa `tyokalut/ahjo/` eikä Makerspace-sivujen
   joukossa. Opettajan päätettävä, halutaanko Makerspace-sivuilta linkki.
2. **Kehäajastimen Google Fonts** (kohta 3): ulkoinen pyyntö, korjaus ehdotettu.
3. **Mikrofoni (PR 8)**: `getUserMedia` vaatii suojatun yhteyden (https tai localhost; `file:` toimii Chromessa vaihtelevasti);
   GitHub Pages / ruukkilab.fi on https, joten käyttö on mahdollista. Lupa pyydetään vasta käynnistyksessä.
4. **BroadcastChannel (PR 5)**: toimii saman selaimen ja saman originin välillä; ei eri laitteiden välillä; käyttöliittymän teksti
   sanoo sen suoraan. Vararatkaisu `storage`-tapahtuma vaatisi `localStorage`-kirjoituksen; jos sellainen tarvitaan, viestit
   eivät sisällä opiskelijatietoja ja tyhjennetään heti.
5. **QR-generaattori (PR 6)**: tarvitaan oma, MIT/BSD-lisenssinen, paikallinen kirjasto tai oma toteutus (Nayuki QR Code
   generator, MIT, tai kirjoitettu itse); lisenssi tarkistetaan ja liitetään `tyokalut/ahjo/lib/` ennen käyttöönottoa.
6. **Vastauskortit (PR 10)**: vain pilotti, ei julkaisua ilman käytännön testausta ja tietosuoja-arviota (toimeksianto 8).
7. **CI**: uusi hakemisto `tyokalut/ahjo/` ei ole `ci_scope.py`:n taulukossa (rivi 57 listaa vain `tyokalut/luokkanaytto.html`),
   joten PR:n ajo luokittelee muutoksen jaetuksi ja ajaa SMOKE-sivut; `scripts/test_ahjo_tyokalut.py` ei ole vielä CI:ssä.
   Molemmat ovat jaettuja tiedostoja (`ci_scope.py`, `.github/workflows/`) ja kuuluvat PR 79.1b:hen (SUUNNITELMA.md).
