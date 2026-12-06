# Mittausdatan vienti Graphical Analysis Prolle: suunnitelma (vaihe 2)

Päiväys 2026-12-05. Pelkkä suunnitelma, ei toteutusta. Päätökset: B 245 (+ opettajan tarkennus 2026-12-05) ja B 249
kohdat 9–12 (`docs/hyvaksynnat.md`; kirjaukset olivat PR #1106:ssa, haara `ccr-f7abda7e-h4pig6`, luettu sieltä).
Tämä tiedosto ei muuta työjonoa; valmis työjonokohta on luvussa 11.

## 0. Tiivistelmä

- **Idea.** Kokeen mittaustaulukon (`templates/inquiry.js` osa 3b) viereen tulee pieni lataa-painike. Se lataa CSV-tiedoston,
  jonka Graphical Analysis Pro (GA Pro) avaa. Opiskelija sovittaa suoran, arvioi virheen ja tekee johtopäätöksen kuin oikeasta
  mittauksesta. Kaikki tapahtuu selaimessa; mitään ei lähetetä.
- **Vienti luetaan taulukosta, ei simulaatiosta.** Siksi `sim.js`:ää ei kosketa, mikään simulaatio ei vanhene, eikä vienti
  kilpaile simulaatioiden käyttöliittymän yhtenäistämisen kanssa (luku 2.4).
- **Korjaus tehtävänantoon.** FY3:ssa ja FY4:ssä ei ole yhtään tyypin C -simulaatiota: `STATIC`-luettelossa (`templates/sim-embed.js`
  r. 92–95) ei ole fy3- eikä fy4-nimeä (25 nimeä: fy1, fy2, fy5–fy8). Suositus: kokeilu **fy3-4:llä** (paine syvyyden funktiona),
  jonka fysiikka on staattinen mutta jota luokitellaan tyyppiin B. Vienti ei välitä tyypistä (luku 2.2).
- **GA Pron tiedostomuotoa ei voitu varmistaa.** Tämän istunnon verkko estää vernier.comin (403 välityspalvelimelta). Kaikki
  Vernier-väitteet ovat OLETUS (luku 3). Siksi suunnitelman ensimmäinen vaihe on 30 minuutin käytännön koe oikealla GA Prolla
  (PR 0), ja tiedostomuoto on yksi vaihdettava vakio.
- **Hajonta on sisäänrakennettu** (opettaja, B 255: "Opiskelija ei saa tuota hajontaa valita, pitää olla sisään rakennettu"): ei valintaruutua,
  ei opiskelijan valintaa. Se on deterministinen: sama kokeen tila antaa aina saman hajonnan (hash-siemen), joten jokainen tuotettavissa oleva
  data voidaan tarkistaa kerran skriptillä (luku 6). Tiedoston nimessä lukee aina "simuloitu", ja hajonnan sisältävässä "simuloitu-hajonta".
- **Ei yhtään uutta käyttöliittymätekstiä** (luku 5.3; opettaja 2026-12-05: "Pelkkä painike"): U1 = olemassa oleva `exp_csv`, U2 ja U3 poistettu, U4 ja U5 vain tiedostonimen tunnisteita ja yksi kokonainen tehtävä (luku 7) odottavat opettajan hyväksyntää; mikään ei ole
  vielä missään tiedostossa.

## 1. Päätökset, joihin tämä nojaa (ei uudelleen auki)

| Lähde | Päätös |
|---|---|
| B 245 | pieni painike; lataa tiedoston, joka aukeaa suoraan GA Prossa; tiedoston lataus kuuluu mukaan |
| B 249 (9) | GA Pro pääohjelma, puhelin toissijainen |
| B 249 (10) → **B 255 korvaa** | B 249:n "valinnainen" korvattu: hajonta on **sisäänrakennettu**, opiskelija ei valitse sitä ("Opiskelija ei saa tuota hajontaa valita, pitää olla sisään rakennettu"); kerrotaan rehellisesti (tiedoston nimessä "simuloitu", tehtävän tekstissä) |
| B 249 (11) | kokeilu yhdellä tyypin C -simulaatiolla FY3:sta tai FY4:stä |
| B 249 (12) | selaimessa toimivaa analyysityökalua ei vielä |
| Reunaehdot | ei palvelinta, kirjautumista tai tietojen keruuta; uusi tehtävä käy kaikki katselmoinnit; ei uutta käyttöliittymätekstiä ilman lupaa (`CLAUDE.md` "General UI line") |

Aiempi "Lataa CSV" pudotettiin 2026-11-04 (`templates/inquiry.js` r. 55; `lang/fi.json` avain `inquiry.exp_csv` on yhä lang-tiedostossa).
`test_inquiry.py` r. 303 varmistaa, ettei `.exp-csv` ole sivulla; uusi painike saa eri luokan (`exp-export`) ja testi päivitetään.

## 2. Havainnot repossa (tarkistettu 2026-12-05, `main` cc8ab5c9)

### 2.1 Kokeen taulukko ja olemassa oleva vienti
- `inquiry.js` osa 3: kukin `.experiment` pitää rivit muuttujassa `rows` (`{vary, ...measure}` raakalukuina) ja tallentaa ne
  localStorageen (`ruukkilabra:<sivu>:koe<n>`). Taulukon solussa on `data-value` (desimaalipilkku) ja `data-plain` (otsikoille).
- Nykyinen vienti: **Kopioi taulukko** (kuvakepainike `.exp-copy`, `scripts/inquiry.py` r. 544, `ICON_COPY` r. 505) → TSV leikepöydälle
  desimaalipilkulla; ei tilariviä eikä virhetekstiä (opettaja 2026-12-05); palaute on kuvakkeen hetkellinen vaihto ruksiksi.
- Uusi vienti lukee `rows`-taulukon, ei DOMia: GA tarvitsee desimaalipisteen (OLETUS, luku 3) ja hajonta lisätään raakalukuihin.

### 2.2 Simulaatiotyypit ja valittu simulaatio
- Kaikki 86 simulaatiota kutsuvat `defineSimAdapter` (`docs/inquiry.md` "Simulation interface"). Vienti ei tarvitse sovittimeen mitään uutta.
- Tyyppi C = `STATIC`-luettelo, 25 nimeä: `fy1/fy1-4, fy2/fy2-2, fy5/fy5-2, fy5-5, fy5-8, fy6/fy6-2, 5, 9, 10, 11, 13, 14, fy7/fy7-4, 8–16,
  fy8/fy8-5, 6, 10`. **Ei yhtään FY3:sta tai FY4:stä.** Auditin (`docs/audits/2026-11-14-simulaatioiden-kayttoliittyma.md` kohta 3) mukaan FY3 on
  tyyppiä B ja FY4 tyyppiä A.
- Kokeita, joissa muuttuja ja mitattu suure ovat suoraan simulaation tilassa ilman ajoa: fy3-4 `exp-1/exp-2` (h, ρ → ρgh, p), fy3-1, fy3-2,
  fy3-3, fy3-9. FY4:n kokeet ovat pääosin ajoja (`t`, `x`, `v`) tai kitkan ja ajon yhdistelmiä; `fy4-4 exp-1` (F → a) olisi toiseksi paras
  (`a` luetaan ajon jälkeen), mutta ajon ajoitus tekisi kokeilusta monimutkaisemman.
- **Suositus: fy3-4.** Syyt: lineaarinen riippuvuus (p = p₀ + ρgh) jolla on kaksi tulkittavaa parametria (kulmakerroin ρg, vakiotermi p₀),
  ei ajoa, ei satunnaisuutta, lukema vain `h`, `rho`, `pOver`, `pTotal` (`sim-spec.md`). Sama kokeen rakenne siirtyy kaikkiin muihin
  kokeisiin, joten tyyppi ei rajoita laajennusta.

### 2.3 fy3-4:n nykytila
- `content/fi/FY3/fy3-4/inquiry.json`: `exp-1` (vary `h`, rho lukittu 1000, measure `pOver`, `pTotal`, min 2, numeric-kysymys kulmakertoimesta
  9,81 kPa/m) ja valinnainen `exp-2` (vary `rho`). Uusi tehtävä lisätään **valinnaiseksi `exp-3`:ksi** (ei kosketa `exp-1`:tä).
- Sovittimen parametrit: `h` 0–20 m askel 0,5; `rho` 700–1300 kg/m³ askel 5; p₀ = 101 kPa, g = 9,81 m/s² (`lessons/FY3/fy3-4/sim.js` r. 1–10).
  Huom. kaavarivi "p = p₀ + ρgh" on opettajan hyväksymä (työjono r. 185).

### 2.4 Ristiriidan välttäminen yhtenäistämisen kanssa
Audit 2026-11-14: tyypit A–C korjataan jaetuissa tiedostoissa `sim-embed.js` ja `site.css`:n simulaatiokortissa; D ja E kurssi kerrallaan `sim.js`:ssä.
Vienti koskee vain: `templates/inquiry.js` (osa 3b, uusi 3c), `scripts/inquiry.py` (`experiment_html`), `.exp-controls`-riviä `site.css`:ssä
(rivit 918–921, kokeen säätimet; ei simulaatiokortti), lang-tiedostojen `inquiry`- ja `js`-lohkoja sekä uutta skriptiä. **Ei** `sim-embed.js`:ää, ei
`sim.js`:ää, ei simulaatiokortin `site.css`-osia. Yksi päällekkäisyys: avoin PR #1107 (itsearviointi rastein) muuttaa `inquiry.js` osaa 8; osat ovat
erillisiä, mutta PR 1 on jaettu muutos ja menee **yksin**, ja se rebasoidaan #1107:n jälkeen, jos tämä yhdistetään ensin.

## 3. Vernier Graphical Analysis (Pro): mitä tiedetään (OLETUS kaikki)

**Tutkimuksen tila.** Haku onnistui vain hakuyhteenvetoina (tekoälytiivistelmät Vernierin sivuista, jotka luettiin 2026-12-05); sivuja itse ei voitu lukea:
`curl` ja `WebFetch` saivat vernier.comista, downloads.vernier.comista ja graphicalanalysis.appista 403 (CONNECT tunnel failed) / `ENOTFOUND`.
Mikään alla oleva ei siksi ole TARKISTETTU; "lähde" on sivu, jonka yhteenveto sanoi asian. Kun Vernierin hosteille on pääsy (www.vernier.com,
downloads.vernier.com, graphicalanalysis.app), tämä luku tarkistetaan lähteistä (PR 0:n vaihtoehto B).

| # | Kysymys | Tulos | Tila | Lähde (luettu 2026-12-05) |
|---|---|---|---|---|
| 1 | Aukeaako CSV? | Yhteenveto: GA avaa CSV:n (työpöytä: Uusi koe → Valitse tiedosto / Tiedosto → Avaa, tiedostotyypiksi CSV). Omat tiedostot .gambl/.ambl eivät tuo dataa suoraan; vienti CSV:nä. Tuki avautuu ilmaisessa ja Prossa. | OLETUS | https://www.vernier.com/til/17401 ; https://www.vernier.com/til/12770 ; https://www.vernier.com/til/4037 |
| 2 | CSV:n rakenne | **KUMOTTU muotokokeessa 2026-12-05 (luku 4.1):** `Data Set 1:` -otsikko ei jäsenny nimeksi ja yksiköksi. Alkuperäinen yhteenveto: "Graphical Analysis odottaa jokaiselle sarakkeelle otsikon muodossa `Data Set 1: Nimi(yksikkö)`", esim. `Data Set 1: Time(s)`, `Data Set 1: Position(m)`; yksikkö nimen jäljessä sulkeissa ilman väliä; vältä turhaa välimerkkiä; tarkista vertaamalla GA:sta vietyyn CSV:hen. Otsikkorivin ylä-metarivejä, X/Y-rooleja, kokorajoja tai esimerkkitiedostoa ei löytynyt. Artikkeli on noin 3,5 v vanha: voi koskea vanhaa versiota. | OLETUS | https://www.vernier.com/til/17401 |
| 3 | Desimaalierotin, erotinmerkki, merkistö, rivinvaihto | Ei löytynyt. Oletus: pilkkuerotin, desimaalipiste, UTF-8 ilman BOM:ia, LF. Seuraako sovellus laitteen aluetta, ei tiedossa. | OLETUS | – |
| 4 | Avaus puhelimella | Yhteenveto: iOS/iPadOS-sovellus "ei tunnista CSV-tiedostoa tuotavaksi"; Vernier kutsui sitä virheeksi, jonka korjaus tulee myöhemmin; kierto: liitä arvot taulukosta leikepöydän kautta. Artikkeli noin 6 v vanha, nykytilaa ei löytynyt. Androidista, Chromebookista, jakamisvalikosta tai tiedostokäsittelijän rekisteröinnistä ei löytynyt mitään. | OLETUS | https://www.vernier.com/til/4477 |
| 5 | Voiko sivu avata GA:n suoraan (URL-skeema, syvälinkki, URL-parametri, vedä ja pudota)? | Ei löytynyt mitään. **Ei lupailla**: oletetaan "lataa, sitten avaa itse". | OLETUS | – |
| 6 | Web-sovellus, offline, kirjautuminen, Pro vs. ilmainen | Chrome-kaupan listaus: vanhan Chrome-sovelluksen korvaaja on progressiivinen web-sovellus `graphicalanalysis.app`. Kirjautumisesta, offlinesta, curve fit / epävarmuus / manual entry -ominaisuuksien jaosta ei varmaa tietoa. | OLETUS | https://chrome.google.com/webstore/detail/vernier-graphical-analysi/dncgedbnidfkppmdgfgidcepclnokpkb ; https://www.vernier.com/til/12770 |

Seuraus tehtävänannolle: "tiedosto aukeaa suoraan GA Prossa" on tällä tiedolla **lupaus, jota ei voi vielä antaa**. Varma osa on: sivu lataa
tavallisen CSV:n; tiedoston avaaminen GA Prossa on opiskelijan oma toimi (Tiedosto → Avaa tai vastaava), ja puhelimella reitti voi vaatia
kiertotien. Opiskelijalle ei sanota "aukeaa suoraan" ennen PR 0:n tulosta (teksti U1 on kirjoitettu tämän mukaan; U2 poistettu, opettaja 2026-12-05).
Sisältö käyttää GA Proa jo nyt (esim. fy8-9 ja fy8-6: valinnat **Käyrän sovitus** ja **Lineaarinen**), joten ohjelma on opiskelijoille tuttu.

## 4. Tiedoston tarkka muoto

### 4.1 Muoto (vahvistettu muotokokeessa 2026-12-05: otsikko `h (m),p (kPa)`)

**Muotokokeen tulos 2026-12-05 (PR 0; `docs/audits/2026-12-05-mittausdata-muotokoe/`).** Erä 1: otsikko `Data Set 1: p(kPa)` aukesi, mutta ei jäsentynyt:
sarakkeen Nimi-kenttä oli kirjaimellisesti `Data Set 1: p(kPa)` ja Yksiköt-kenttä tyhjä (selainversio, suomenkielinen käyttöliittymä); luvun 3 kohdan 2 oletus oli väärä.
Erä 2: opettaja kokeili Graphical Analysis Prolla tiedoston a, otsikko `h (m),p (kPa)`, ja sanoi: **"a toimii"** (nimi ja yksikkö jäsentyvät).
Muita variantteja (b `h,p` + yksikkörivi, c `Syvyys h (m),Paine p (kPa)`, d `h,p`) ja `#`-metarivillistä tiedostoa ei kokeiltu tai tuloksia ei kerrottu. **Vientimuoto on siis
a: otsikko `<muuttuja> (<yksikkö>)`, ei `Data Set 1:` -etuliitettä, ei metariviä.** Metarivin toimivuus on tuntematon: sitä ei lisätä vientiin, ennen kuin opettaja kertoo sen toimivan (B 261).
Tiedostonimi: `ruukkilabra-fy3-4-koe3-simuloitu-hajonta.csv` (ASCII, ei välilyöntejä; ilman hajontaa `…-simuloitu.csv`).
Sisältö (todellinen esimerkki, `rho=1240`, `h` = 4, 8, 12, 16, 20 m, hajonta päällä; luvut tuotettu luvun 6 algoritmilla):

```
h (m),p (kPa)
4,151.7
8,196.8
12,246.6
16,296.2
20,345.3
```

Säännöt:
1. **Merkistö** UTF-8 ilman BOM:ia; **rivinvaihto** LF; viimeisen rivin jäljessä rivinvaihto.
2. **Erotin** pilkku, **desimaalierotin** piste, ei tuhaterotinta, ei lainausmerkkejä (otsikoissa ei pilkkua).
3. **Otsikko** yksi rivi; sarake `<nimi> (<yksikkö>)`: nimi, välilyönti, yksikkö sulkeissa (`h (m)`, `p (kPa)`), ei `Data Set 1:` -etuliitettä. Nimi ja yksikkö ovat kielineutraaleja tunnuksia, joten
   tiedosto on sama kaikilla kielillä. Ei LaTeXia, ei Unicode-ylä-indeksiä: `m/s2`, ei `m/s²`.
4. **Sarakkeet**: ensimmäinen sarake muuttuja (kokeen `vary`), perässä vain ne mitatut suureet, jotka kokeen `export.columns` nimeää
   (`pOver` jätetään pois fy3-4:ssä: se on johdettu eikä kestä hajontaa johdonmukaisesti).
5. **Luvut**: sarakkeen `decimals` mukaan (h: 0–1, p: 1), ei tieteellistä merkintää.
6. **Ei metarivejä** tiedostossa. Rehellisyysmerkintä on tiedoston nimessä (sivulla ei ole tilariviä). `#`-rivin toimivuutta ei ole kokeiltu; vasta kun opettaja kertoo sen toimivan Graphical Analysis Prolla, lisätään ensimmäiseksi riviksi
   `# simuloitu data, ruukkilab.fi, mittausvirhe: kyllä` (päätös P1, B 261).

### 4.2 Vaihtoehtoiset muodot (varalle; PR 0 ratkaisi V2:n, V3 ja V4 eivät tarvitse koetta)
| Muoto | Muutos entiseen V1:een (`Data Set 1:` -etuliite) | Milloin |
|---|---|---|
| V2 | otsikko `h (m),p (kPa)` ilman `Data Set 1:` | **valittu** (opettaja 2026-12-05: "a toimii") |
| V3 | erotin `;`, desimaalierotin `,` | jos suomenkielisen laitteen GA odottaa aluekieltä |
| V4 | V1 + TSV (`\t`) | jos CSV-avaus ei toimi mutta liittäminen leikepöydältä toimii |
Muoto on **yksi vakio** (`EXPORT_FORMAT`) skriptissä ja JS:ssä, ja `test_export.py` kattaa jokaisen vaihtoehdon, joten vaihto ei muuta koodia.

## 5. Viennin käyttöliittymä

### 5.1 Rakenne
- **Painike** `.exp-export` (vain symboli, ei tekstiä; opettaja 2026-12-05: "joku export sumboli"; **ikoni A: nuoli alas lokeroon** (opettaja 2026-12-05, "A kuitenkin"; SVG ja esikatselukuvat `docs/audits/2026-12-05-mittausdata-muotokoe/ikonit/`); yksi inline-SVG kuten `ICON_COPY` (`_SVG`: 24 × 24, viiva 2, `currentColor`)), sama koko ja tyyli kuin `.exp-copy`: 40 × 40 px, `aria-label` ja `title` U1 (olemassa oleva `exp_csv`, ei uutta tekstiä), `disabled`
  kunnes taulukossa on vähintään yksi rivi (kuten `.exp-copy`). Näkyy **vain kokeessa, jolla on `export`** `inquiry.json`:ssa. Muut sivut eivät muutu.
- **Ei valintaruutua eikä muuta säädintä**: hajonta lisätään aina, kun `export.columns`-sarakkeella on `noise` (B 255). Painikerivi pysyy yhden kuvakkeen pidempänä, joten 360 px:n riski pienenee.
- **Ei näkyvää tekstiä** (opettaja 2026-12-05: "Pitää olla painike vain ei tekstinä"): ei tilariviä latauksen jälkeen eikä virheriviä. Palaute ilman tekstiä: onnistuessa
  painikkeen kuvake vaihtuu hetkeksi ruksiksi (kuten `.exp-copy`-painikkeella, jos sillä on sama käytäntö; muuten uusi pieni CSS-luokka, ei tekstiä); virheen
  yhteydessä painike pysyy ennallaan. Varakeino on olemassa oleva **Kopioi taulukko** -polku (ei uutta tekstiä).
- **Lataus** `Blob` + `<a download>` + `URL.revokeObjectURL`; tiedostonimi U4 tai U5 (sen mukaan, onko viennissä hajontaa). Offline toimii (ei verkkoa). Epäonnistuessa painike pysyy ennallaan eikä näytä tekstiä;
  opiskelija käyttää Kopioi taulukko -painiketta (olemassa oleva polku).
- Tulostuksessa painike piiloon (`.exp-controls` on jo piilotettu `@media print`:ssä).

### 5.2 Puhelin (360 px) ja tiedoston tallennus
- **Rivi.** Nykyinen rivi: Aseta alkutila · Kirjaa · Nollaa · kopioi (kuvake). Yksi kuvake lisää ~40 px; tarkistus 360 px:ssä
  `check_layout.py` ja `test_inquiry.py` (kosketuskohde ≥ 40 px, ei vaakavieritystä). Jos rivi ei mahdu, painike siirtyy kopioinnin viereen omalle rivilleen
  (ei muuteta koetta; jaettu CSS).
- **iOS Safari**: `<a download>` Blob-osoitteesta ladataan Tiedostot-sovelluksen "Lataukset"-kansioon (OLETUS; testataan PR 0:ssa). Avaus GA:ssa: Tiedostot → jaa
  → GA, tai GA:n oma tuonti. Vernierin oman tiedon mukaan iOS-sovellus ei välttämättä tunnista CSV:tä (luku 3 kohta 4) → kierto: **Kopioi taulukko** (olemassa oleva TSV
  desimaalipilkulla) ja liitä GA:han. Tämä kierto on jo olemassa, uutta tekstiä ei tarvita.
- **Android Chrome**: lataus Lataukset-kansioon, ilmoituksesta "Avaa sovelluksella" (OLETUS: vain jos GA ilmoittautuu CSV:n käsittelijäksi).
- **Web Share API** (`navigator.canShare({files})`) antaisi puhelimessa jakovalikon, josta GA valitaan suoraan. Ei PR 1:ssä; PR 3 harkitsee sen PR 0:n tulosten perusteella
  (se muuttaisi saman painikkeen käyttäytymistä laitteen mukaan, joten siitä päätetään erikseen: P6).
- Puhelin on toissijainen (B 249 kohta 9): kriteeri on, että PR 0 löytää yhden toimivan reitin, ei että kaikki reitit toimivat.

### 5.3 Uudet näkyvät tekstit hyväksyttäväksi (fi, en, fi-easy)
Ei yhtään muuta uutta käyttöliittymätekstiä. Tekstit ovat lang-tiedostoissa; ei kirjainta koodissa.

| # | Missä | fi | en | fi-easy |
|---|---|---|---|---|
| U1 | painikkeen `aria-label` ja `title` (ei näkyvää tekstiä); **olemassa oleva avain `exp_csv`, ei uutta tekstiä** | Lataa CSV | Download CSV | Lataa CSV |
| U4 | tiedostonimen tunniste, kun viennissä ei ole hajontaa (tarkat simuloidut arvot) | simuloitu | simulated | simuloitu |
| U5 | tiedostonimen tunniste, kun viennissä on sisäänrakennettu hajonta | simuloitu-hajonta | simulated-scatter | simuloitu-hajonta |

Poistettu B 255:n takia: entinen U4 (valintaruudun teksti "Lisää simuloitu mittausvirhe"); tunnisteet U5 ja U6 on numeroitu uudelleen U4:ksi ja U5:ksi.
Poistettu opettajan vastauksella 2026-12-05 ("Pitää olla painike vain ei tekstinä"): U2 (tilarivi latauksen jälkeen) ja U3 (virhetilarivi). Numerot U2 ja U3 jäävät tyhjiksi, jotta U4 ja U5 pysyvät viitteinä.
**Tiedostonimen valinta ja perustelu.** Tunniste ei ole opiskelijan valinta vaan seuraa kokeen `export`-määrittelyä: jos jollakin sarakkeella on `noise`, nimi on `…-simuloitu-hajonta.csv`, muuten `…-simuloitu.csv`.
Perustelu: kaikki data on simuloitua, joten "simuloitu" on aina mukana; "hajonta" kertoo lisäksi, että luvut sisältävät laskennallista mittausvirhettä, jolloin tiedostoa ei voi
sekoittaa tarkkaan simulaatiodataan, kun se on irrotettu sivusta. Vaihtoehto "aina vain `simuloitu`" olisi yksinkertaisempi mutta jättäisi virheen kertomisen pelkän tehtävätekstin varaan (P9).

Huomioita (opettaja 2026-12-05: "Pelkkä painike"): **PR 1 ei lisää yhtään uutta käyttöliittymätekstiä.** U1 on olemassa oleva, jo hyväksytty `exp_csv` (fi "Lataa CSV", en "Download CSV", fi-easy "Lataa CSV";
tarkistettu `lang/fi.json`, `en.json`, `fi-easy.json` rivi 314), painikkeen `aria-label` ja `title`: esteettömyysnimi, ei näkyvää tekstiä, ei uutta `lang`-avainta. Se ei nimeä ohjelmaa (B 260 P5 on tältä osin sivuutettu opettajan sanalla).
**Painikkeessa on vain symboli** (opettaja: "joku export sumboli"), olemassa olevan ikonityylin mukaan (`inquiry.py` `_SVG`, sama koko, ääriviiva ja väri kuin Nollaa- ja Kopioi taulukko -painikkeilla); valittu ikoni A (nuoli alas lokeroon, opettaja 2026-12-05) esikatselukuvina kansiossa `docs/audits/2026-12-05-mittausdata-muotokoe/ikonit/` (1280 ja 360 px). Ruksi onnistumisen jälkeen kuten sovittu.
U4/U5 ovat tiedostonimen tunnisteita (eivät sivutekstiä) ja pysyvät suunnitelmassa.
Kieli: tiedostonimen tunniste seuraa sivun kieltä (`fl-strings` `js`-lohko), joten opiskelijan Resurssienhallinta näyttää kielensä mukaisen tunnisteen.
Käännökset en ja fi-easy kulkevat A1:n kautta, kun suomi on hyväksytty.

## 6. Hajonta

### 6.1 Periaate
Hajonta on **funktio** (kokeen tunniste, sarake, kokeen lukitut parametrit, muuttujan arvo), ei satunnaisluku. Sama tila antaa aina saman luvun, joten
a) jokainen opiskelijalle tuotettava luku on ennalta laskettavissa, b) tehtävän mallivastaus on sama kaikille ja c) kaikki mahdolliset arvot voi tarkistaa kerran.
Hajonta lisätään vain mitattuun suureeseen (y), ei muuttujaan (x), eikä johdettuihin sarakkeisiin.

### 6.2 Algoritmi (identtinen JS:ssä ja Pythonissa)
1. Avain `key = "<sivun-id>|<koe-id>|<sarake>|<lukitut parametrit aakkosjärjestyksessä muodossa nimi=arvo>|<muuttuja>=<arvo>"`, esim. `fy3-4|exp-3|pTotal|rho=1240|h=4`. Luku muotoillaan lyhimmällä desimaalimuodolla (`4`, `0.5`).
2. `s = FNV-1a 32-bittinen(key)` (UTF-8-tavut).
3. Siemennetty generaattori **mulberry32**(s); otetaan kaksi tasajakautunutta lukua u₁, u₂.
4. `z = √(−2 ln u₁) · cos(2π u₂)` (Box–Muller), rajataan välille [−2, 2] (hännät pois, jotta suurin poikkeama on tiedossa).
5. `arvo = pyöristä(tosi + σ·z, decimals)`; σ on `export.columns[..].noise`.
Ei `Math.random`, ei kelloa, ei laitetta: tulos on sama puhelimella ja tietokoneella.

### 6.3 Tarkistus kerran
`scripts/test_export_noise.py` (uusi, PR 1):
1. Python-toteutus tuottaa **kultaiset arvot** (taulukko luvussa 7.3) ja vertaa niitä tiedoston numeroihin.
2. Selain (Playwright) kutsuu `window.flExport.noise(key, sigma)`:ia ja vertaa Pythonin tulokseen **kaikille** tilan arvoille: fy3-4:ssä 41 syvyyttä × 121 tiheyttä = 4 961 pistettä.
3. Jokaiselle `export`-määritellylle kokeelle: kaikkien pisteiden poikkeama ≤ 2σ; sovitus 20 000 satunnaiseen osajoukkoon (≥ 5 pistettä, väli ≥ 10 m) antaa kulmakertoimen, joka on tehtävän toleranssin sisällä.
   (Mitattu ρ = 1240 ja σ = 1,0 kPa: suurin kulmakertoimen poikkeama 0,32 kPa/m = 2,6 %, tehtävän toleranssi 4 %.)
4. Tuotettu tiedosto jäsentyy ja sisältää täsmälleen otsikon ja n riviä.
Skripti ajetaan CI:ssä `checks-N`-jobissa (ei uutta selainjobia; `ci_parallel.py` jakaa).

### 6.4 Rehellinen merkintä
- Tiedoston nimessä `simuloitu` / `simuloitu-hajonta` (U4, U5); tilariviä ei ole (U2 poistettu). Hajonta on aina mukana, joten merkintä ei riipu opiskelijan valinnasta.
- Tehtävä (luku 7) sanoo, että aineisto on simulaation tuottama ja että mittausvirhe on tietokoneen laskema.
- Tiedoston sisään ei laiteta metarivejä ennen PR 0:aa (luku 4.1 kohta 6).
- Hajontaa ei piiloteta eikä sitä esitetä oikeana mittauksena; oikea koe on edelleen mahdollinen, kun koululla on välineet.

## 7. Esimerkkitehtävä: FY3 luku "Paine ja hydrostaattinen paine" (fy3-4), uusi valinnainen `exp-3`

### 7.1 Rakenne `inquiry.json`:ssa
```json
{"id": "exp-3", "stage": "tutki", "type": "experiment", "optional": true,
 "title": "Lisätutkimus: nesteen tiheys sovituksesta",
 "initial": {"h": 4, "rho": 1240}, "locked": ["rho"], "vary": "h",
 "measure": [{"key": "pTotal", "label": "p (kPa)"}], "min": 5,
 "export": {"columns": [
   {"key": "h", "name": "h", "unit": "m", "decimals": 1},
   {"key": "pTotal", "name": "p", "unit": "kPa", "decimals": 1, "noise": 1.0}]},
 "question": {"type": "numeric", "prompt": "…", "answer": 1240, "unit": "kg/m³", "tolerance": 0.04, "mistakes": [ … ]}}
```
`exp-3` on `optional` eikä sisällä `core`-merkkiä (luku 10 P7). `export` on uusi avain (`docs/inquiry.md` taulukon `experiment`-rivi, `scripts/inquiry.py` validoi: sarakkeet ovat
`vary` tai `measure`-avaimia; `noise` ≥ 0). Lisäksi valinnainen `explain` "johtopäätös" `after: ["exp-3"]` (valinnainen, koska vaatii valinnaisen kokeen).

### 7.2 Opiskelijan teksti (uusi näkyvä teksti; fi, en, fi-easy)

**Otsikko** — fi: *Lisätutkimus: nesteen tiheys sovituksesta* · en: *Extra investigation: the density of a liquid from a fit* · fi-easy: *Lisätutkimus: nesteen tiheys suoran avulla*

**Johdanto (fi).** Nesteen tiheys ei ole tiedossa, kun mittaat vain painetta. Aseta alkutila: neste on Kuolleenmeren vettä ja mittari on $4\,\text{m}$:n syvyydessä. Kirjaa paine syvyyksillä $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ ja $20\,\text{m}$. Lataa sitten tiedosto ja avaa se Graphical Analysis Prossa. Aineisto on simulaation tuottamaa, ja tietokone on lisännyt paineisiin mittausvirheen. Sovita pisteisiin suora valinnoilla **Käyrän sovitus** ja **Lineaarinen**.
**Intro (en).** The density of the liquid is not given when you only measure pressure. Set the initial state: the liquid is Dead Sea water and the gauge is at a depth of $4\,\text{m}$. Record the pressure at depths of $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ and $20\,\text{m}$. Then download the file and open it in Graphical Analysis Pro. The data come from the simulation, and the computer has added a measurement error to the pressures. Fit a straight line to the points with **Curve Fit** and **Linear**.
**Johdanto (fi-easy).** Kun mittaat vain painetta, et tiedä nesteen tiheyttä. Aseta alkutila: neste on Kuolleenmeren vettä ja mittari on $4\,\text{m}$:n syvyydessä. Kirjaa paine syvyyksillä $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ ja $20\,\text{m}$. Lataa sitten tiedosto ja avaa se Graphical Analysis Prossa. Tiedot tulevat simulaatiosta, ja tietokone on lisännyt paineisiin mittausvirheen. Sovita pisteisiin suora valinnoilla **Käyrän sovitus** ja **Lineaarinen**.

**Kysymys (fi).** Mikä on nesteen tiheys sovitetun suoran kulmakertoimesta laskettuna? Vastaa yksikössä $\text{kg/m}^3$.
**Question (en).** What is the density of the liquid, calculated from the slope of the fitted line? Give the answer in $\text{kg/m}^3$.
**Kysymys (fi-easy).** Laske nesteen tiheys sovitetun suoran kulmakertoimesta. Vastaa yksikössä $\text{kg/m}^3$.
Vastaus $1240\,\text{kg/m}^3$, toleranssi $4\,\%$ (kaikki osajoukot, luku 6.3). Yleinen virhe: kulmakerroin kilopascaleina metriä kohti sellaisenaan ($12{,}2$), tai $\rho = m \cdot g$ ($119$).

**Johtopäätös (explain, fi).** Anna kulmakertoimelle ja tiheydelle virhearvio ja sano, sopiiko tulos liukusäätimen lukemaan $1240\,\text{kg/m}^3$ sekä vakiotermi tunnettuun ilmanpaineeseen $101\,\text{kPa}$. Perustele.
*(en)* Give an error estimate for the slope and the density, and say whether the result agrees with the slider reading of $1240\,\text{kg/m}^3$, and the intercept with the known air pressure of $101\,\text{kPa}$. Justify.
*(fi-easy)* Arvioi, kuinka tarkka kulmakerroin ja tiheys ovat. Sano, sopivatko tulokset liukusäätimen lukemaan $1240\,\text{kg/m}^3$ ja ilmanpaineeseen $101\,\text{kPa}$. Perustele.

**Vihjeet (fi).** (1) Kulmakerroin kertoo, kuinka monta kilopascalia paine kasvaa metriä kohti: $\Delta p / \Delta h = \rho g$. (2) Muuta kilopascalit pascaleiksi ennen jakamista: $1\,\text{kPa} = 1000\,\text{Pa}$.
*(en)* (1) The slope tells how many kilopascals the pressure grows per metre: $\Delta p / \Delta h = \rho g$. (2) Change kilopascals to pascals before dividing: $1\,\text{kPa} = 1000\,\text{Pa}$.
*(fi-easy)* (1) Kulmakerroin kertoo, kuinka monta kilopascalia paine kasvaa yhtä metriä kohti. (2) Muuta kilopascalit pascaleiksi ennen jakamista: $1\,\text{kPa} = 1000\,\text{Pa}$.

### 7.3 Mallivastaus (fi; en ja fi-easy samat luvut A1:n mukaan hyväksynnän jälkeen)
Tiedosto (hajonta päällä), kultaiset arvot algoritmilla 6.2 (z = 2 on rajattu arvo; avain `fy3-4|exp-3|pTotal|rho=1240|h=…`):

| $h$ (m) | tosi $p$ (kPa) | $z$ | tiedoston $p$ (kPa) |
|---|---|---|---|
| 4 | 149,66 | +2,00 (rajattu) | 151,7 |
| 8 | 198,32 | −1,55 | 196,8 |
| 12 | 246,97 | −0,39 | 246,6 |
| 16 | 295,63 | +0,52 | 296,2 |
| 20 | 344,29 | +1,02 | 345,3 |

1. **Annettu ja kysytty.** Syvyydet $4$–$20\,\text{m}$, paineet yllä, $g = 9{,}81\,\text{m/s}^2$ (aineisto on simuloitu mittausvirheineen). Kysytään tiheys $\rho$ ja virhearvio.
2. **Periaate.** Nesteessä $p = p_0 + \rho g h$, joten $(h, p)$-kuvaaja on suora, jonka kulmakerroin on $m = \rho g$ ja vakiotermi $b = p_0$.
3. **Ratkaisu symbolein.** $\rho = \dfrac{m}{g}$.
4. **Yksiköt.** $m$ tulee yksikössä kPa/m: $12{,}165\,\text{kPa/m} = 12\,165\,\text{Pa/m} = 12\,165\,\text{N/m}^3$.
5. **Sijoitus.** GA Pron lineaarinen sovitus: $m = 12{,}165\,\text{kPa/m}$ ja $b = 101{,}3\,\text{kPa}$. Silloin $\rho = \dfrac{12\,165\,\text{N/m}^3}{9{,}81\,\text{m/s}^2} = 1240{,}06\,\text{kg/m}^3$.
6. **Virhearvio.** Poikkeamat sovitussuorasta ovat $+1{,}7$, $-1{,}86$, $-0{,}72$, $+0{,}22$, $+0{,}66\,\text{kPa}$; suurin $1{,}86\,\text{kPa}$. Syvyyksien keskiarvosta ($12\,\text{m}$) poikkeamien neliösumma on $\Sigma(h-\bar h)^2 = 160\,\text{m}^2$, jonka neliöjuuri on $12{,}65\,\text{m}$. Arvio $\Delta m \approx \dfrac{1{,}86\,\text{kPa}}{12{,}65\,\text{m}} = 0{,}15\,\text{kPa/m}$, joten $\Delta\rho \approx \dfrac{150\,\text{Pa/m}}{9{,}81\,\text{m/s}^2} = 15\,\text{kg/m}^3$. Vakiotermille samalla tavalla $\Delta b \approx 1{,}86\,\text{kPa}\cdot\sqrt{\tfrac15 + \tfrac{12^2}{160}} \approx 2{,}0\,\text{kPa}$.
7. **Vastaus ja järkevyys.** $\rho = (1{,}24 \pm 0{,}02)\cdot 10^{3}\,\text{kg/m}^3$ (kolme merkitsevää numeroa; paineet ovat $0{,}1\,\text{kPa}$:n tarkkuudella ja hajonta $1\,\text{kPa}$). Liukusäätimen $1240\,\text{kg/m}^3$ on tämän välin sisällä, ja $b = 101 \pm 2\,\text{kPa}$ sopii ilmanpaineeseen $101\,\text{kPa}$. Tulos on järkevä: Kuolleenmeren vesi on tiheämpää kuin vesi ($1000\,\text{kg/m}^3$). **Johtopäätös:** aineisto tukee mallia $p = p_0 + \rho g h$; mittausvirhe ei estä tiheyden määrittämistä alle $2\,\%$:n tarkkuudella.

Opiskelijan oma tulos eroaa, jos hän valitsee muut syvyydet; toleranssi 4 % kattaa kaikki sallitut osajoukot. Hajonta on aina mukana, joten kaikki opiskelijat saavat saman syvyyden samalla luvulla ja virhearviolla on sisältöä (tarkalla datalla poikkeamat olisivat nolla).

## 8. Toteutus PR:iin

Kaikki PR:t ovat luonnoksia, `Varattu: <haara>` merkitään ensimmäisessä commitissa; jaetut PR:t yksin ja ensin (juuren `CLAUDE.md` sääntö 3–4).

| PR | Sisältö | Tyyppi | Katselmointi / hyväksyntä |
|---|---|---|---|
| **0** | **Muotokoe (tehty 2026-12-05: otsikko `h (m),p (kPa)` toimii).** Koordinaattori tai opettaja luo GA Prossa (web, iOS, Android, työpöytä) V1–V4-tiedostot (luvun 4.2 taulukko; generoidaan käsin tai pienellä skriptillä), avaa ne ja kirjaa tuloksen `docs/audits/…-ga-pro-muotokoe.md`:hen (A3, ei hyväksyntää): mikä muoto aukeaa, miten desimaalit käyvät, miten puhelin avaa tiedoston. Vaihtoehto: sallitaan istunnon verkossa www.vernier.com, downloads.vernier.com, graphicalanalysis.app ja luku 3 tarkistetaan lähteistä. | ei koodia | – |
| **1** | **Vienti, jaettu** (otsikon muoto `<muuttuja> (<yksikkö>)`, esim. `h (m),p (kPa)`; ei `Data Set 1:` -etuliitettä eikä metariviä; tiedostonimi `…-simuloitu-hajonta.csv` säilyy). `templates/inquiry.js` osa 3c (`window.flExport`, lataus, hajonta), `scripts/inquiry.py` (`export`-validointi, painike), `.exp-export` `site.css`:ssä, ei uusia `lang`-avaimia (U1 = `exp_csv`, painikkeessa vain ikoni; ikoni A: nuoli alas lokeroon, opettaja 2026-12-05), `docs/inquiry.md`, `scripts/export_noise.py` (Python-peili) ja `test_export_noise.py`, `test_inquiry.py` laajennus (painike, tiedoston sisältö, nimi, 360 px). Ei sivua, jolla on `export`, joten ei sivumuutosta eikä katselmointeja. | jaettu, yksin, ensin | ei uusia tekstejä: ei tekstilupaa; PR 1:n kuvauksessa kolmen kielen tarkistus (`exp_csv` fi, en, fi-easy) |
| **2** | **Tehtävä fy3-4:ään.** `exp-3`, `explain`, `answers.py`/`lesson-answers.py` (kultaiset luvut), kolme kieltä, katselmoinnit (science, pedagogy, visual; fi, en, fi-easy), opettajan hyväksyntä tehtävän teksteille. | FY3, yksi kerrallaan kurssin muiden PR:ien kanssa | kaikki 9 katselmointia |
| **3** | **Arviointi pilotin jälkeen.** Puhelinreitti (Web Share, P6), toisen kokeen lisäys (fy4-4 `exp-1`), `export`-avaimen laajennus, dokumentaatio `docs/decisions/`. | jaettu/sisältö, opettajan päätöksellä | – |

Tarkistukset: `test_inquiry.py` (painike aktivoituu, tiedosto latautuu, sisältö vastaa otsikkovakiota `<muuttuja> (<yksikkö>)`, nimi `…-simuloitu-hajonta.csv`, hajonta aina mukana kun `noise` on määritelty ja tarkka vienti kun ei ole), `test_export_noise.py` (kultaiset
arvot, kaikki 4 961 pistettä, JS = Python), `check_layout.py` 360/390/768 px (painikerivi), `ci_scope.py`: `templates/inquiry.js` ja `lang/` ovat jaettuja, joten PR 1 ajaa
kaiken; PR 2:n sivu tulee `content/fi/FY3/fy3-4/` ja `lessons/FY3/fy3-4/` -poluista.

## 9. Riskit

| # | Riski | Vaikutus | Hallinta |
|---|---|---|---|
| R1 | GA Pro ei avaa tiedostoa tai tarvitsee tietyn otsikon (luku 3 on OLETUS) | koko ominaisuus ei toimi | PR 0 ennen koodia; muoto yhtenä vakiona (V1–V4); U1 on neutraali (`exp_csv`) |
| R2 | iOS-sovellus ei tunnista CSV:tä (hakuyhteenvedon mukaan) | puhelimella ei avaudu | kierto: **Kopioi taulukko** (olemassa); Web Share PR 3:ssa; puhelin toissijainen (B 249) |
| R3 | "Aukeaa suoraan" lupaa liikaa, kun URL-skeemaa ei ole | opiskelija odottaa, ettei tarvitse itse avata | Ei tilariviä (U2 poistettu); U1 ei lupaa, että tiedosto aukeaa |
| R4 | Hajonta tulkitaan oikeaksi mittaukseksi | harhaanjohtavuus | nimi "simuloitu" tai "simuloitu-hajonta" (U4, U5), tehtävän teksti (luku 6.4); hajonta on aina mukana (B 255), joten merkintä ei voi unohtua |
| R5 | Hajonta tekee tehtävästä epäoikeudenmukaisen (huono osajoukko) | väärät vastaukset | klippaus ±2σ, 20 000 osajoukon tarkistus, toleranssi 4 % |
| R6 | Päällekkäisyys simulaatioiden yhtenäistämisen kanssa | konfliktit, vanhenevat katselmoinnit | vienti vain `inquiry.js`/`inquiry.py`/`.exp-controls`; ei `sim.js`:ää (luku 2.4); PR 1 yksin |
| R7 | `inquiry.js`-konflikti PR #1107:n (itsearviointi rastein) kanssa | rebase | osat 3 ja 8 erillään; PR 1 rebasoidaan |
| R8 | Painikerivi ei mahdu 360 px:ssä | layout-virhe | `check_layout.py` PR 1:ssä; rivinvaihto jaetussa CSS:ssä |
| R9 | `.exp-csv`-testin ehto (ei CSV-painiketta) rikkoutuu | CI punainen | painike `exp-export`; testi päivitetään samassa PR:ssä |
| R10 | Uusi tehtävä vanhentaa fy3-4:n katselmoinnit | kaikki 9 katselmointia uudelleen | tietoinen kustannus (B 249); yksi luku |
| R11 | Virhearvio "suurin poikkeama / √Σ(h−h̄)²" ei ole tilastotieteen standardivirhe ($s/\sqrt{\Sigma(h-\bar h)^2}=0{,}12$) | science-katselmoija huomauttaa | kuvataan menetelmänä (yläraja); P8 |
| R12 | GA Pron versiot muuttavat sovituksen valintoja ("Käyrän sovitus", "Lineaarinen") | ohje vanhenee | samat nimet kuin fy8-9:ssä; PR 0 vahvistaa |

## 10. Päätettävät asiat (numeroituina; ensin suositus)

- **P1. Tiedostomuodon varmistus.** (a) **PR 0: käytännön muotokoe oikealla GA Prolla (suositus)**; (b) sallitaan Vernierin hostit ja luetaan ohjeet; (c) julkaistaan V1 arvauksena. Lisäksi: lisätäänkö tiedostoon `#`-metarivi, jos GA ohittaa sen (suositus: kyllä, jos testi sallii).
- **P2. Kokeilun simulaatio.** (a) **fy3-4 (suositus; ei tyyppiä C, mutta staattinen)**; (b) fy4-4 `exp-1`; (c) odotetaan, että FY3/FY4:ään tulee tyypin C -sim (ei suunniteltu).
- **P3. Hajonnan valinta. PÄÄTETTY (opettaja, B 255): hajonta on sisäänrakennettu, opiskelija ei valitse; ei vaihtoehtoja.** Vaikutukset: ei valintaruutua, ei tekstiä U4(vanha), painikkeita yksi. Kokeessa, jolla on `export` mutta ei `noise`-sarakkeita, vienti on tarkka simuloitu data (nimi `…-simuloitu.csv`); `inquiry.py` varoittaa (ei virhe) kokeesta, jolla on `export` ilman `noise`-sarakkeita, koska analyysitehtävä ilman virhettä ei opeta virhearviota. Suositus: jokaisella analyysiin tarkoitetulla kokeella on `noise`.
- **P4. Hajonnan suuruus (uudelleenarvioitu, koska hajonta on pakollinen).** (a) **σ = 1,0 kPa, rajaus ±2σ (suositus: kulmakertoimen virhe noin 1,2 % ja ρ:n virhe noin 1,2 %, eli virhe näkyy mutta tehtävä onnistuu jokaisella ≥ 5 pisteen osajoukolla, tarkistettu 20 000 osajoukolla, suurin kulmakertoimen poikkeama 2,6 %)**; (b) σ = 0,5 kPa (virhe näkyy heikommin; toleranssi voisi pysyä 4 %:ssa); (c) σ = 2 kPa (osajoukkojen poikkeama kasvaa noin kaksinkertaiseksi, toleranssi 8 %). Jokaisen kokeen σ valitaan niin, että mitattavan suureen suhteellinen virhe on 1–2 % ja skripti 6.3 hyväksyy toleranssin; rajaus ±2σ ja pyöristys $0{,}1\,\text{kPa}$ pysyvät.
- **P5. Painikkeen teksti. PÄÄTETTY (opettaja 2026-12-05: "Pelkkä painike"): olemassa oleva `exp_csv` ("Lataa CSV") `aria-label`/`title`-nimenä, ei uutta tekstiä.**
- **P6. Puhelinreitti.** (a) **PR 1: pelkkä lataus + olemassa oleva Kopioi taulukko kiertotienä (suositus)**; (b) lisäksi Web Share (PR 3); (c) vain leikepöytä puhelimella.
- **P7. Tehtävän asema.** (a) **valinnainen `exp-3` (suositus; ei lisää pakollista työtä, B 249 kokeilu)**; (b) `core`-ydintehtävä.
- **P8. Virhearvion menetelmä.** (a) **suurin poikkeama / √Σ(h−h̄)² (yläraja; suositus lukion tasolle)**; (b) GA Pron RMSE ja $s/\sqrt{\Sigma(h-\bar h)^2}$; (c) graafinen ylä- ja alasuora.
- **P9. Tiedostonimi.** (a) **tunniste seuraa viennin sisältöä (`simuloitu-hajonta`, kun hajonta on mukana, muuten `simuloitu`) ja sivun kieltä (suositus; luku 5.3)**; (b) aina vain `simuloitu`; (c) aina suomenkielinen tunniste.
- **P10. Toteutuksen järjestys.** (a) **PR 0 → PR 1 → PR 2 (suositus)**; (b) PR 1 ensin ja PR 0 samaan aikaan, jos opettaja ehtii kokeilla heti.

## 11. Työjonokohta (valmis lisättäväksi `docs/tyojono.md`:ään, kun opettaja hyväksyy suunnitelman; numero koordinaattorilta)

```
## NN. Mittausdatan vienti Graphical Analysis Prolle, pilotti fy3-4 (opettaja 2026-12-05, B 245 ja B 249 kohdat 9–12; suunnitelma `docs/audits/2026-12-05-mittausdatan-vienti-suunnitelma.md`)
Koe-taulukon viereen pieni painike, joka lataa CSV-tiedoston (GA Pro pääohjelma, puhelin toissijainen); hajonta sisäänrakennettuna (opiskelija ei valitse, B 255), deterministisenä (hash-siemen) ja rehellisesti merkittynä (tiedoston nimi "simuloitu-hajonta", tehtävän teksti); ei palvelinta, ei kirjautumista, kaikki selaimessa. Päätettävät P1–P2 ja P4–P10 odottavat opettajaa (P3 päätetty B 255:ssä).
PR 0 (muotokoe, ei koodia): GA Pron avautuva CSV-muoto web, iOS, Android ja työpöytä; tulos `docs/audits/`:iin. PR 1 (jaettu, yksin, ensin): `inquiry.js` osa 3c, `inquiry.py` `export`-avain, `.exp-export`, tekstit U1–U5 (opettajan lupa), `test_export_noise.py`. PR 2 (FY3): fy3-4 `exp-3` mallivastauksineen, kolme kieltä, kaikki katselmoinnit. PR 3 (pilotin jälkeen): puhelinreitti, lisäkokeet.
Ei kosketa `sim.js`:ää, `sim-embed.js`:ää eikä simulaatiokortin `site.css`-osia. Uusi tehtävä ja sen tekstit odottavat opettajan hyväksyntää (luku 7).
```

## 12. Lähteet ja tarkistus

- Repo (tarkistettu 2026-12-05): `templates/inquiry.js` r. 52–82, 286–390; `scripts/inquiry.py` r. 505, 544; `templates/sim-embed.js` r. 92–95; `docs/inquiry.md` r. 56, 112–130;
  `docs/audits/2026-11-14-simulaatioiden-kayttoliittyma.md` kohta 3; `content/fi/FY3/fy3-4/inquiry.json`; `lessons/FY3/fy3-4/sim.js`, `sim-spec.md`; `docs/hyvaksynnat.md` B 245, 249 (PR #1106).
- Hajonnan ja mallivastauksen luvut on laskettu luvun 6.2 algoritmilla (`mulberry32` + Box–Muller + FNV-1a); sovitus: $m = 12{,}165$ kPa/m, $b = 101{,}34$ kPa, $s = 1{,}57$ kPa,
  tavallinen keskivirhe $0{,}124$ kPa/m. Toteutuksen on tuotettava samat luvut (kultaiset arvot).
- Vernier: luvun 3 OLETUKSET. Mikään ei ole TARKISTETTU Vernierin sivulta.
