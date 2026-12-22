# Ahjo – opettajan työkalut: rakenne ja suunnitelma PR 1–10 (työjono 79)

> **Nimeäminen (opettaja 2026-12-13, B 400):** "Ahjo" on vain makerspace-tila ja Ahjo 1 / Ahjo 2. Opettajan työkalut ovat
> **Luokkahuonetyökalut / Classroom tools**, polku `tyokalut/luokka/` (+ `en/`), ei Ahjo-nimeä, -merkkiä eikä ristiinlinkkejä; tämän tiedoston
> polut `tyokalut/ahjo/`, `ahjo.js`, `ahjo.css`, `window.Ahjo`, `test_ahjo_tyokalut.py` ja avain `ahjo:v1:rytmitys` ovat nyt `tyokalut/luokka/`,
> `luokka.js`, `luokka.css`, `window.Luokka`, `test_luokkatyokalut.py` ja `luokka:v1:rytmitys`. Muu teksti on historiaa sellaisenaan.

Perusta: `BRIEF.md` (toimeksianto), `ANALYYSI.md` (kartoitus). Ehdotus, jonka koordinaattori ja opettaja hyväksyvät; mitään PR 2–10:stä
ei aloiteta ennen hyväksyntää. Jokainen PR on oma luonnos-PR, `Varattu`-rivi, ei yhdistetä itse, koordinaattori saa ilmoituksen kuvineen.

## Rakenne (PR 1, tehty tässä)

```
tyokalut/ahjo/
  index.html          fi-etusivu            en/index.html   en-etusivu
  ahjo.css            yhteinen tyyli (paletti, Lato/Work Sans, koot, palkki, kortit)
  ahjo.js             työkalurekisteri TOOLS + palkki + etusivun kortit + alatunniste (ei pyyntöjä, ei tallennusta)
  fonts/              Lato 400/700/900, Work Sans (woff2) + OFL-lisenssit
  brand/ahjo-merkki.svg   Ahjo-merkki (kopio assets/shared/brand/ahjo-makerspace-merkki.svg)
  <työkalu>.html, en/<työkalu>.html   tulevat PR:t, yksi sivu per työkalu ja kieli
  lib/                tulevat kirjastot lisensseineen (esim. QR)
scripts/test_ahjo_tyokalut.py   selaintesti (ei vaadi rakennettua sivustoa)
```
- **Polku `tyokalut/ahjo/`**: `build.py` kopioi koko `tyokalut/`-kansion sellaisenaan `site/tyokalut/`-kansioon, joten uusi
  alihakemisto julkaistaan ilman jaettujen tiedostojen muutosta. Osoite on `ruukkilab.fi/tyokalut/ahjo/` (en: `…/ahjo/en/`).
- **Kieli** = sivun osoite (fi juuressa, en `en/`-kansiossa), ei tallennettua asetusta. FI/EN-linkki vie saman työkalun toiselle kielelle.
  fi-easy-versiota ei tehdä (toimeksianto: fi + en).
- **Navigaatio**: jokainen Ahjon sivu lataa `ahjo.js`:n, joka piirtää palkin: Ahjo-merkki (= etusivu), linkki jokaiseen toimivaan
  työkaluun (nykyinen `aria-current`) ja FI/EN. Työkalusta toiseen pääsee yhdellä klikkauksella palaamatta etusivulle.
  Työkalu lisätään vaihtamalla sen rivi `TOOLS`-listassa (`soon` → `now`) ja lisäämällä sivu; palkkia ei kirjoiteta käsin.
- **Kortit**: etusivulla vain "Käytössä nyt" (kortit) ja "Tulossa" (rauhalliset, ei-klikattavat sirut, teksti "Pian"; ei päivämääriä,
  ei lupauksia). Puhelimella yksi sarake, 1440 px:llä kortit rinnakkain, projektorilla (1920 × 1080) koko etusivu mahtuu ilman vieritystä.
- **Visuaalinen järjestelmä**: Ahjon paletti ja kirjasimet; kuvakkeet 24 px:n ruudukossa pyöreillä viivoilla ja yhdellä pinkillä
  aksentilla (`ahjo.js` ICONS, 16 kpl; puuttuvat piirretään samalla tyylillä); koko skaalautuu juurikoolla 16 px (360 px) →
  noin 20 px (1920 px) → noin 28 px (4K); kaikki kohteet ≥ 44 px; näkyvä fokus 3 px; ei animaatiota (vain 0,15 s värinvaihto, pois
  `prefers-reduced-motion`illa); `forced-colors`-tuki; ei väriä yksin (aktiivinen työkalu: tumma tausta + `aria-current`; tuleva: katkoviiva + sana "Pian").
- **Ei ulkopuolisia riippuvuuksia**: ei CDN:ää, ei analytiikkaa, ei tallennusta (ei edes kieltä). Test varmistaa: kaikki pyynnöt `file:`/`data:`,
  `localStorage`/`sessionStorage`/eväste/IndexedDB tyhjät.
- **Lisenssit**: Lato ja Work Sans ovat SIL Open Font License 1.1 (kopiot `fonts/LICENSE-*.txt`); Ahjo-merkki on koulun oma. Ei kirjastoja.

## PR 1b (pieni jaettu PR, koordinaattori päättää; ajetaan yksin ja yhdistetään ensin)

Mitään näistä ei tehty PR 1:ssä, jotta PR 1 sisältää vain docs + `tyokalut/ahjo/` + testi:
1. `build.py` `teacher_page_body()` + `lang/{fi,en,fi-easy}.json` `teacher.ahjo_h`, `teacher.ahjo_open`: linkki "Ahjo – opettajan työkalut" Työkalut-sivulle (3 uutta avainta). Tarvitsee opettajan luvan uudelle käyttöliittymätekstille (`CLAUDE.md` General UI line).
2. `scripts/ci_scope.py`: rivi `tyokalut/ahjo/**, scripts/test_ahjo_tyokalut.py → nothing (itsenäinen staattinen työkalusarja; testi ajetaan joka ajossa)`.
3. `.github/workflows/fysiikkalabra-ci.yml`: `python scripts/test_ahjo_tyokalut.py` checks-5:n askeleeseen `test_onnenpyora.py`:n perään.
4. (Valinnainen, sama PR tai oma) kehäajastimen Google Fonts -pyyntö pois: `tyokalut/ahjo-kehaajastin.html` ja juurikopio, `test_onnenpyora.py` vertaa vain `luokkanaytto.html`-kopioon; kehäajastimen kopio kannattaa lisätä vertailuun.

## Tietosuojasivu (`content/{fi,en,fi-easy}/tietosuoja.md`)

Nykyinen sivu ei mainitse opettajan työkaluja eikä Ruukkitaulun `kiviruukki.*`-tallennusta. PR 1 ei muuta sivua (Ahjon sivut eivät tallenna eivätkä lähetä mitään),
mutta PR 2:n jälkeen (ensimmäinen pysyvä tallennus: ajastinpohjat) tarvitaan osio. **Ehdotus (fi, opettajan hyväksyttävä; en käännetään):**

> ## Opettajan työkalut (Ahjo ja Ruukkitaulu)
> Opettajan työkalut toimivat kokonaan selaimessa. Ne eivät vaadi kirjautumista, eivät lähetä mitään palvelimelle eivätkä käytä analytiikkaa. Valintasi (esimerkiksi ajastinpohjat, oppituntien vaiheet ja kysymyssarjat) tallentuvat vain tämän laitteen selaimeen ja vain, kun painat Tallenna. Tilapäisiä luokkatietoja, kuten ryhmäjakoa tai nimiä, ei tallenneta oletuksena. Voit viedä omat valintasi tiedostoksi ja tuoda ne toiselle laitteelle; tiedosto on tavallinen tiedosto laitteellasi. Äänitasomittari käyttää mikrofonia vasta, kun käynnistät sen, eikä ääntä tallenneta tai lähetetä. Voit poistaa tallennetut valinnat työkalun Tyhjennä-painikkeella tai poistamalla selaimen sivustotiedot.

Kamera (PR 10) lisätään osioon vasta, jos pilotti julkaistaan.

## Tiekartta

Ehdotus koordinaattorille (jaettu dokumentti, ei muutettu tässä): `docs/ROADMAP.md` saa rivin "79. Ahjo – opettajan työkalut (opettaja 2026-12-12, B-rivi): PR 1–10 yksi kerrallaan, kukin
oma luonnos-PR, tiedostot `tyokalut/ahjo/` (itsenäinen; ei jaettuja tiedostoja muulloin kuin 79.1b)"; työ ei kilpaile kurssien kanssa (eri hakemisto), mutta 79.x:n PR:t ajetaan
peräkkäin (sama `ahjo.js`/`ahjo.css`). Jokaisen PR:n lopussa päivitetään rivi ja jonon 79.x-rivi.

## PR 1–10

Yhteistä jokaiselle: staattinen, `tyokalut/ahjo/`, fi + en, ei CDN:ää/analytiikkaa/palvelinta, WCAG 2.2 AA, näppäimistö, `prefers-reduced-motion`, 360/768/1440/1920/3840 px, oma
selaintesti (`scripts/test_ahjo_*.py`), kuvakaappaukset (≤150 kt), lisenssit kirjastoille, `ahjo.js` `TOOLS`-rivin vaihto `soon` → `now`. Jokaisen jälkeen: tekniset
tarkistukset (testit + `test_ahjo_tyokalut.py`), pedagoginen katsaus (opettajan kokeilu: käynnistys ≤ 2 klikkausta, ≤ 5 s) ja käyttöliittymän tarkistus (ei sisäkkäisiä valikoita,
lyhyet ohjeet), tiekartan päivitys.

| PR | Sisältö | Tallennus | Huomiot |
|---|---|---|---|
| 1 | Rakenne, etusivu, palkki, visuaalinen järjestelmä (tämä) | ei mitään | ks. yllä |
| 2 | **Ajastin** (1, 2, 5, 10, 15, 20, 30, 45 min, vapaa aika, aloita/tauko/nollaa, visuaalinen kuluminen, valinnainen äänimerkki, koko näyttö, +1/+5 min kesken, `Date.now()`-päättymisaika: taustavälilehti ei vääristä, `visibilitychange`-korjaus), **sekuntikello** (väliajat, CSV-vienti `Blob`, kokeellisen työn iso näkymä), **oppitunnin rytmitys** (vaiheet nimi + minuutit, aktiivinen vaihe, jäljellä, seuraava vaihe) | rytmityspohjat `ahjo:v1:rytmitys` vain Tallenna-painikkeella; ei muuta | Ei kopioi kehäajastinta; äänimerkki Web Audio vasta käyttäjän painalluksesta (kuten Ruukkitaulussa). Tietosuojaosio. |
| 3 | **Onnenpyörä**, **ryhmäjako**, **joukkueiden pisteytys** | pyörän vaihtoehtolistat vain jos opettaja tallentaa; ryhmäjako ja pisteet vain muistissa | Onnenpyörä: ensin selvitys, riittääkö linkki Ruukkitauluun (ANALYYSI §6); jos oma, **yksi** jaettu pyörälogiikka ja `test_onnenpyora.py` suojaa molempia. Ryhmäjako: numerot/tunnisteet oletuksena, ei nimiä. Pisteet: 2–8 joukkuetta, kumoa, tulostaulu, ei henkilörekisteriä. |
| 4 | **Työpistekierto**, **työskentelytilat** | pohjat (ryhmät, pisteet, ajat, linkit) vain Tallenna | Työskentely/vaihto vuorottelee `Date.now()`-pohjaisesti; tehtävälinkit opettajan syöttämiä. Tilat: 7 kuvaketta + tekstiohje. |
| 5 | **Luokkanäyttö** + **projektorinäkymä** | asettelupohjat (vain valinnat) Tallenna-painikkeella | Kuusi asettelupohjaa, ei raahattavaa työpöytää; ohjausikkuna ja puhdas projektorinäkymä, `BroadcastChannel('ahjo-v1')` saman selaimen ja originin välillä + `storage`-tapahtuman vararatkaisu; käyttöliittymä sanoo "samassa selaimessa". Palkki ja alatunniste pois projektorinäkymästä. Näytetään vain jo toteutetut työkalut. |
| 6 | **QR-generaattori** + **oppitunnin ohjelma** | ohjelmat vain Tallenna | QR: paikallinen kirjasto (Nayuki QR Code generator, MIT, tai oma toteutus), lisenssi `lib/`, PNG (`canvas`) ja SVG-vienti, koko näytön tila. Ohjelma: päivämäärä, aihe, tavoitteet (voi tuoda `inquiry.json` `learn`-rivit), vaiheet, tehtävät, kotitehtävät, linkit + QR. |
| 7 | **Kysymyspankki** + **paikalliset äänestykset** | kysymyssarjat vain Tallenna; JSON-vienti/tuonti, pienen paketin QR | Kysymystyypit: monivalinta, oikein/väärin, avoin, asteikko, keskustelu, ennuste. Ruukkilabran kysymyksiä luetaan/linkitetään (ei kopioida). Äänestys: opettaja syöttää määrät käsin; pylväs (SVG), prosentit, kaksi kierrosta; ei puhelinäänestystä. |
| 8 | **Äänitasomittari** | ei mitään (asetettu tavoitetaso vain muistissa tai pohjassa) | `getUserMedia` vasta Käynnistä-painikkeesta, Web Audio `AnalyserNode`, suhteellinen taso, ei desibeliarvoa ilman kalibrointia, ei tallennusta eikä lähetystä; testi stubaa mikrofonin; tietosuojaosio. |
| 9 | **Paikalliset tallennukset, vienti/tuonti, valmiit luokkanäyttöpohjat** | `ahjo:v1:*`-avaimet, formaatti `ahjo-opettaja` v1 + SHA-256 | Yksi vienti/tuonti kaikelle (ANALYYSI §4: oma formaatti, ei `ruukkilabra:*`, ei opiskelijan työtiedostoon); tyhjennä-painike; ei opiskelijakohtaisia tietoja. |
| 10 | **Vastauskortit, tekninen pilotti** | ei mitään | ArUco/AprilTag (lisenssi), tulostettava korttiarkki, kamera paikallisesti `getUserMedia` → `canvas`, ei kuvien tallennusta, ei kasvojentunnistusta, ei henkilöyhteyttä; arvio ensin (valaistus, etäisyys, usean kortin tunnistus); **ei julkaista** `now`-tilaan ennen käytännön testausta ja tietosuoja-arviota. |

Järjestys on opettajan (kohta 11). Mahdollinen yhdistäminen: 79.1b ennen PR 2:ta; tietosuojaosio PR 2:n kanssa.
