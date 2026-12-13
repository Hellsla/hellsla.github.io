# Edistymistietojen vienti ja tuonti: kartoitus (work queue 80.1)

Tila: kartoitus ja suunnitelma. Ei koodia. Toimeksianto: `BRIEF.md`. Luettu `main` 2026-12-12 (`ca18f1ca`).
Kohta 3 on opettajan päätettävä ennen toteutusta; kohdan 9 mockup-kuvat ovat kansiossa `mockup/`.

## 1. Tärkeimmät havainnot

1. **Kolme vientimuotoa on jo olemassa, mutta mikään ei ole "vain edistyminen".** `ruukkilabra-tyo` v1 (opintojakson
   työtiedosto, `palautus.js`; opettajalle palautettava, sisältää ratkaisut ja kuvat), `ruukkilabra-kaikki` v1 (koko työ,
   `kaikki.js`, Tietosuoja-sivulla; kaikki opintojaksot ratkaisuineen) ja `ruukkilabra-ratkaisut` v1 (vanha ratkaisujen
   varmuuskopio, `padstore.js`). Ne kantavat opiskelijan **kirjoittamaa tekstiä ja liitettyjä kuvia**. Uusi tiedosto on
   erillinen, pieni ja tekstitön: `ruukkilabra-edistyminen` (skeemaversio 1). Se ei korvaa kolmea vanhaa, eikä niihin
   kosketa.
2. **Edistymistä ei seurata uudestaan.** Uusi osa ei kirjoita eikä laske mitään itse: se lukee ja kirjoittaa samat
   avaimet, joita `lesson.js`, `tehty.js`, `inquiry.js`, `kortit.js` ja `valmentaja.js` jo ylläpitävät, ja kaikki sivujen
   laskurit (Oma eteneminen, Oma itsearvio, Jatka, kurssilaatat, FY9-valmentaja) lasketaan tuonnin jälkeen edelleen
   niistä, joten prosentit "lasketaan yhdistetyistä tiedoista uudelleen" ilman omaa laskentaa.
3. **Kolme kohtaa, jotka muuten rikkoisivat tuonnin** (kohta 4): (a) FY3:n *Tehty*-ruudut katoavat, jos tehtävän
   ratkaisua ei ole tässä selaimessa (`tehty.js` `reconcile` ja `drop`); (b) kaikilla muilla kursseilla tehtävä
   lasketaan tehdyksi vain, jos IndexedDB:ssä on ratkaisu tai `tarkistettu`-merkintä on valmis; (c) lukujen vaihetilat on
   avattu kielikohtaisesti (`ruukkilabra:en/fy3-4` ≠ `ruukkilabra:fy3-4`).
4. **Valmentajan tiedot kuuluvat edistymiseen**, mutta vain FY9-kurssilla ja vain osittain (kohta 3.3). 78.1:n
   UX-uudistus ei saa muuttaa avainten muotoa ilman päivitystä tähän: ratkaisu on rekisteri, jossa jokainen
   tietoryhmä on oma kuvaajansa (kohta 6), ja `test_edistyminen.py` hälyttää, jos avaimen muoto muuttuu.
5. **Ahjo (kohta 79) käyttää samoja osia**, jos ne rakennetaan yhdeksi ydinkomponentiksi (kohta 6); opettajan tiedot
   ja opiskelijan tiedot eivät sekoitu, koska ne ovat eri `format`-arvoja ja eri rekistereitä.

## 2. Nykyinen tietomalli (kaikki selaimeen tallentuvat avaimet)

Kaikki on tässä selaimessa; mitään ei lähetetä. Lähde: `templates/*.js` ja `assets/units/`, avainten käyttö `grep`illä.

| Avain | Muoto | Kirjoittaja | Sisältö | Edistymistä? |
|---|---|---|---|---|
| `ruukkilabra:<kielietuliite><luku>` esim. `ruukkilabra:fy3-4`, `ruukkilabra:en/fy3-4` | `{done:[vaihetunnus], answered:[…], of:n}` | `lesson.js` osa 2 | luvun tehdyt vaiheet (Pohdinta … Testaa ja arvioi) | **Kyllä** (luku, kieli) |
| `ruukkilabra:tarkistettu` | `{tehtävätunnus: {parts:[n], of:n, done:ISO}}` | `lesson.js` | tehtävän kaikki Tarkista/Vastaa-osat tarkistettu; yksi kartta kaikille kursseille | **Kyllä** (tehtävä tehty) |
| `ruukkilabra:ratkaistu` | `{tehtävätunnus: ISO}` | `padstore.js` | ensimmäinen ratkaisun tallennusaika | **Kyllä**, vain tunnus ja aika (ei tekstiä) |
| `ruukkilabra:tehty` | `{v:1, done:{tunnus:ISO}, log:[[tunnus,ISO,1\|0]]}` (loki ≤ 3000) | `tehty.js` | FY3:n annettujen tehtävien *Tehty*-ruudut ja kuvaajan loki | **Kyllä** |
| `ruukkilabra:itsearvio:<luku>` | `{v:1, items:{"tavoite-n":{level:a–d\|x, history:[[taso,ISO]] ≤ 50}}}` | `inquiry.js` osa 8 | oppimistavoitteiden itsearvio (kielestä riippumaton `<luku>` = `fy3-4`) | **Kyllä** |
| `ruukkilabra:kortit`, `ruukkilabra:kortit-suunta` | `{kortti-id:{tila:"osasin"\|"kertaa", osasinPutki:n, muokattu:ms, porras?:0-2, era?:ms}}` / yksi sana | `kortit.js` | käsitekorttien kertausmerkinnät | **Kyllä** (kortit), suunta ei (asetus) |
| `ruukkilabra:<kurssi>-rutiinit` | `{v:1, t:{pohja:{n, ok, viimeiset:[0\|1 ×20]}}}` | `rutiini.js` | rutiinitehtävien laskurit (oikein/yritetty) | **Kyllä**, ryhmä "rutiinit" |
| `ruukkilabra:fy9-valmentaja` | `{v:1, log, cells?, steps, exams}` (loki ≤ 3000 riviä, ≤ 1,5 Mt) | `valmentaja.js` | yritysloki (tunnus, tulos, vihjeet, omat pisteet; ei tekstiä), vaikeat vaiheet, koetulokset | **Kyllä**, FY9, ryhmä "valmentaja" |
| `ruukkilabra:fy9-tavoite`, `ruukkilabra:fy9-polku` | `{v:1, goal, courses}` / `{v:1, start, days, exam, per, min}` | `valmentaja.js` | oma tavoite ja kertauspolun valinnat | **Kyllä**, FY9 (pieniä, opiskelijan omia valintoja, jotka pitävät suosituksen samana laitteesta toiseen) |
| `ruukkilabra:fy9-koetila` | koetilan tila ja vastaukset | `koetila.js` | käynnissä oleva koe (kello, vastaukset) | **Ei** (kesken oleva tila; valmiit tulokset ovat valmentajan `exams`-kentässä) |
| `ruukkilabra:viimeisin` | `{pre,file,title,stage,n,of,t}` | `lesson.js` | viimeksi avattu luku (Jatka) | **Ei** (syntyy uudelleen; laite-/istuntokohtainen) |
| `ruukkilabra:vastaukset:<sivu>` | `{v:1, items}` | `lesson.js` | oikeat valinnat, kirjoitetut perustelut ja selitykset | **Ei** (opiskelijan oma teksti; kuuluu koko työn tiedostoon `ruukkilabra-kaikki`) |
| `fl:<sivu>:<id>`, `ruukkilabra:<sivu>:koe<n>` | kenttäkohtainen tila: ennusteet, mittaukset, tehtävän oma itsearvio | `inquiry.js`, `selfassess.js` | tehtäväkohtaiset syötteet | **Ei** (syöte, ei edistyminen; koko työn tiedosto) |
| `ruukkilabra:palautus:<luku>` | satunnainen palautustunniste | `palautus.js` | palautuksen tunniste | **Ei** (tunniste) |
| `ruukkilabra:avattu` (sessionStorage) | viesti | `palautus.js`, `kaikki.js` | tuontiviesti uudelleenlatauksen jälkeen | **Ei** (istunto) |
| `fx:<sivu>:<id>` | vastaukset | `assets/units/fy14/units.js` | FY14-yksikön vastaukset | **Ei** |
| `fl-ra-neural`, `fl-ra-voice`, `fl-ra-rate`, valikon asetus | asetus | `readaloud.js`, vendor | ääneenluvun ja valikon asetukset | **Ei** (asetus) |
| `kiviruukki.wheel`, `luokkanaytto` | opettajan työkalu | `tyokalut/luokkanaytto.html` | onnenpyörän tila | **Ei** (opettajan, ei opiskelijan) |
| IndexedDB `ruukkilabra-ratkaisut` | `{id, html, page, updated}` | `padstore.js` | ratkaisut (teksti, kaavat, kuvat) | **Ei** (koko työn tiedosto; sisältää opiskelijan tekstiä ja kuvia) |
| Service worker -välimuisti | sivut | `sw.js` | offline | **Ei** |

Ahjo-jaksoilla (`jaksot/`), TSC:llä, LUMA-tutorilla ja Dronelabralla ei ole opiskelijan tallennettua edistymistä
(`ahjo.js`, `projektit.js`, `jakso-vaiheet.js`: ei `localStorage`-kutsuja). Jos sellainen tulee, se liittyy
rekisteriin omana tietoryhmänään.

Tunnisteet: opintojakso `FY1`…`FY14` (`curriculum.json`, `local-courses.json`), luku `fy3-4` (pysyvä, `courses.py`),
FY9-yksikkö `fy9-liike`, tehtävä `fy3-4-L1-01` / `fy3-s1` (`<li id>`, pysyvät, `palautus_tasks.py` lukee samoja),
tavoite `tavoite-n`, kortti `id` (pysyvä, `CLAUDE.md`). Vain vaihetilan avain on kielikohtainen.

## 3. Mitä viedään

### 3.1 Viedään (esiviritetty lista, ei muuta)
1. **Luvut**: tehdyt vaiheet per luku ja kieli (`stages`), kun `done` ei ole tyhjä.
2. **Tehtävät**: `done`-aika ja tapa per tehtävätunnus: `checked` (`tarkistettu.done`) tai `saved` (`ratkaistu`-aika). Ei ratkaisun tekstiä.
3. **FY3:n *Tehty*-ruudut** (`tehty.done` ja `log`).
4. **Itsearviot**: `itsearvio:<luku>`, taso ja aikaleima (historia vain enintään 50 viimeistä, kuten nykyisin).
5. **Käsitekortit**: pakkamerkinnät (`kortit`).
6. **Rutiinilaskurit**: `<kurssi>-rutiinit`.
7. **FY9-valmentaja** (vain jos olemassa): `fy9-valmentaja` (loki ja `steps`, `exams`), `fy9-tavoite`, `fy9-polku`.

### 3.2 Ei viedä
Ratkaisujen tekstit ja kuvat, vastaukset ja perustelut, kenttäkohtaiset syötteet, `viimeisin`, `palautus:`-tunnisteet,
ääneenluvun ja valikon asetukset, opettajan työkalujen tiedot, sessionStorage, koko localStorage. Syy: tehtävän
*opiskelijan oma teksti* ei ole edistymistä ja voi sisältää henkilötietoa; kaikki muu on joko asetus tai johdettavissa.
Opiskelija, joka haluaa myös ratkaisunsa, käyttää nykyistä **Tallenna kaikki työni tiedostoon** -toimintoa (säilyy).

### 3.3 Valmentajan tiedot
Vain edistymiseen kuuluva: yrityslokin rivit (`[tehtäväavain, aika, tulos, vihjeet, omat pisteet]`), `steps`, `exams`,
tavoite ja kurssivalinnat, kertauspolun valinnat. Kuvaajan kenttä- ja tilarajat otetaan `valmentaja.js`:stä (raja 3000
riviä, 1,5 Mt) ja `valmentaja.py`:n tehtäväindeksistä (vain tunnetut `unit#id`-avaimet hyväksytään). Yhdistäminen:
lokirivit yhdistetään (sama rivi kerran), `cells`-laskennallinen tiiviste lasketaan uudelleen sivulla (`flCoach`).

## 4. Kolme teknistä estettä ja ratkaisu

| Este | Ratkaisu (ehdotus) |
|---|---|
| FY3: `tehty.js` poistaa ruudun, jos ratkaisua ei ole IndexedDB:ssä | Uusi, tarkoituksellisen pieni avain `ruukkilabra:tuotu` = `{v:1, done:{tehtävä: ISO}}`: tuonti kirjoittaa sinne tehdyt tehtävät, joiden ratkaisu ei ole tässä selaimessa. `tehty.js` ja `lesson.js` (`done()`-laskuri) tulkitsevat sen tehdyksi samoin kuin `tarkistettu`-merkinnän. Muutos on jaettu ja pieni (2 riviä kumpaankin). |
| Muut kurssit: laskuri lukee ratkaisun IndexedDB:stä | Sama `tuotu`-kartta (`tehty.js` EVERY-haara: `out[id]`). |
| Vaihetilat kielikohtaisia | Tiedostossa `stages:{fi:…, en:…}`; tuonti kirjoittaa vain kielet, joita tiedostossa on. Kielten välille ei luoda tietoa. |

`tuotu` on näkyvä, selitettävä ja poistettavissa: se on tuonnin kirjanpito ("nämä tehtävät on merkitty toiselta
laitteelta"), ei rinnakkainen seuranta. Vaihtoehto A: ei `tuotu`-karttaa, tuonti ei vie FY3:n ruutuja eikä ratkaisuun
perustuvia merkintöjä (vain `tarkistettu`, vaiheet, itsearviot, kortit). Vaihtoehto B: ruudut viedään vain koko työn
tiedostolla (nykytila). **Suositus: `tuotu`** (kysymys 1).

## 5. Tiedostomuoto `ruukkilabra-edistyminen` v1

```json
{ "format": "ruukkilabra-edistyminen", "schema": 1,
  "created": "2026-12-12T09:30:00Z", "site": "ruukkilab.fi",
  "scope": "all" | ["FY3","FY9"],
  "courses": { "FY3": {
      "chapters": { "fy3-4": { "stages": { "fi": { "done": ["s0","s1"], "of": 7 } },
                               "self": { "tavoite-1": { "level": "b", "t": "2026-12-11T..", "history": [["c","…"],["b","…"]] } } } },
      "tasks":    { "fy3-4-L1-01": { "t": "2026-12-11T..", "how": "checked" | "saved" | "ticked" } },
      "ticks":    { "done": {"fy3-4-L1-02": "…"}, "log": [["fy3-4-L1-02","…",1]] },
      "routines": { "<pohja>": { "n": 12, "ok": 9, "last": [1,0,1] } } } },
  "cards":  { "<kortti-id>": { "tila": "kertaa", "streak": 1, "t": "ISO", "step": 0, "due": "2026-12-20" } },
  "coach":  { "log": [...], "steps": {...}, "exams": {...}, "goal": "BA", "courses": [1,2], "path": {...} },
  "sha256": "<tiiviste edellisistä kentistä>" }
```
- Ei nimeä, ei sähköpostia, ei laitetunnistetta, ei selainta. `created` on ainoa ajankohta, joka ei ole tehtävän oma.
- Tiedostonimi `ruukkilabra-edistyminen-VVVV-KK-PP.json`; `scope` kertoo, mitkä opintojaksot tiedosto kattaa.
- `schema`: vain kokonaisluku; uudempi kuin tämän sivun tuntema → "tiedosto on uudemmalta versiolta"; vanhempi (jos joskus
  tulee) siirretään `migrate[n]`-funktioilla. Tuntematon kenttä ohitetaan, mutta ei kirjoiteta.
- `sha256` on vain rikkoutumisen tunnistamiseen, ei suojaus (kuten `kaikki.js`). Tiedosto **ei ole salattu**; se sanotaan käyttäjälle.
- Kokorajat: tiedosto ≤ 2 Mt, ≤ 14 opintojaksoa, ≤ 400 lukua/jakso, ≤ 5000 tehtävää/jakso, lokit ≤ 3000 riviä,
  tunnisteet `^[a-z0-9][a-z0-9-]{0,60}$` ja merkkijonot ≤ 64 merkkiä; ISO-aika tarkistetaan.

## 6. Yhdistämissäännöt (oletus: yhdistä, ei korvaa)

| Tieto | Sääntö |
|---|---|
| Vaihe tehty | unioni; tehtyä vaihetta ei palauteta; `of` = suurempi |
| Tehtävä tehty | unioni; aika = aikaisempi; `tuotu` vain jos tehtävä ei ole jo tehty tässä selaimessa |
| `tarkistettu` | `parts` unioni, `done` = aikaisempi tai lasketaan (`parts` ≥ `of`) |
| Itsearvio | sama taso → ei ristiriitaa (historia yhdistetään aikajärjestykseen, ≤ 50). Eri taso → **ristiriita**: esikatselu näyttää rivin (tavoite, tässä laitteessa, tiedostossa, aika), oletus **uudempi aikaleima voittaa**, käyttäjä voi valita rivi kerrallaan |
| Kortit | per kortti uudempi `muokattu` voittaa (ristiriitaa ei kysytä); `era`-päivä ja `porras` kulkevat samalta puolelta; `osasinPutki` suurempi. Muoto `kortit.js`:n otsikkokommentista |
| Rutiinit | `n` ja `ok` suurempi, `viimeiset` uudempi 20 |
| Valmentajan loki | rivit unioniin (täsmälleen sama rivi kerran), aikajärjestys, katto 3000 |
| Valmentajan asetukset | tämän laitteen arvo jää, jos se on asetettu (ei ristiriitaa luoda); tyhjä täytetään |
| **Korvaa kokonaan** | oma, erillinen valinta ("Korvaa nykyiset tiedot"), vaatii nimenomaisen vahvistuksen, jossa kirjoitetaan sana tai valitaan ruutu; vaikuttaa vain tiedoston `scope`-opintojaksoihin |
| Palautuspiste | ennen jokaista kirjoitusta nykyisten tietojen tiedosto yhteen avaimeen `ruukkilabra:palautuspiste` (vain viimeisin); "Peruuta viimeisin tuonti" palauttaa sen. Ei viedä |
| Virheellinen tai uudempi tiedosto | validointi koko tiedostolle ennen ensimmäistä kirjoitusta; kirjoitus yhdessä vaiheessa kuvaajittain; virhe → ei muutu mikään |

Kaikki tuonnin jälkeinen näkymä päivittyy sivun uudelleenlatauksella (kuten `kaikki.js`), jolloin laskurit
lasketaan yhdistetyistä tiedoista, ei erillisinä prosentteina.

## 7. Turvallisuus ja tietosuoja

- **Ei mielivaltaisia avaimia.** Tiedosto ei sisällä avainten nimiä. Avaimet rakennetaan koodissa rekisterin kuvaajista
  (`ruukkilabra:itsearvio:` + tarkistettu luku-tunniste jne.), joten tiedosto ei voi osoittaa muuhun avaimeen.
- **Ei HTML:ää eikä koodia.** Kaikki kentät ovat lukuja, ISO-aikoja, tunnuksia (`^[a-z0-9-]…$`), taso-kirjaimia tai
  lyhyitä merkkijonoja kiinteästä luettelosta; mitään ei aseteta `innerHTML`-ominaisuuteen (esikatselu `textContent`).
- **Haitalliset rakenteet:** `JSON.parse` ja sen jälkeen rakenteellinen läpikäynti; avaimet `__proto__`, `constructor`,
  `prototype` hylätään; objektit luodaan `Object.create(null)`-pohjalta; syvyys ja kokorajat (kohta 5).
- **Ei verkkoa.** Ei `fetch`iä, ei uusia palveluita, ei analytiikkaa. `Blob`-lataus ja `<input type=file>` (kuten `kaikki.js`).
- **Salaamaton:** tiedoston ja (PR B:n) QR:n vieressä lyhyt lause: ei salattu, sisältää omat tietosi, säilytä huolella.
- **Tietosuojakuvaus** (`content/fi|en|fi-easy/tietosuoja.md`) päivitetään samassa PR:ssä (uusi kappale "Edistymistietojen
  siirto": mitä viedään, mitä ei, ei salattu, ei lähetetä minnekään, `ruukkilabra:tuotu` ja `ruukkilabra:palautuspiste`).

## 8. Ydinkomponentti ja Ahjo (kohta 79)

Yksi tiedosto, `templates/siirto.js` (`window.flTransfer`), kolme kerrosta:
1. **Ydin (ei opiskelijatietoa):** `safeParse(text, limits)`, `shape` (tarkistusfunktiot: id, ISO-aika, kokonaisluku,
   luettelo), `sha256`, `readFile(file, maxBytes)`, `download(name, text)`, `preview` (taulukko `textContent`illä), yhteinen
   viesti- ja tilarivi (`aria-live`), `confirmReplace`, palautuspiste. Ei tunne avaimia eikä muotoa.
2. **Rekisteri:** `flTransfer.register({group, keys, read(), validate(part), plan(part), apply(plan, choices)})`. Jokainen
   tietoryhmä (luvut, tehtävät, itsearviot, kortit, rutiinit, valmentaja) on oma kuvaaja samassa tiedostossa kuin sen
   kirjoittava skripti (`inquiry.js` rekisteröi itsearviot, `valmentaja.js` valmentajan jne.), jolloin avaimen muoto ja
   sen vientimuoto muuttuvat samassa PR:ssä; `test_edistyminen.py` ajaa kultaiset tiedostot kaikilla kuvaajilla.
3. **Opiskelijan käyttöliittymä:** `templates/edistyminen.js` käyttää ydintä ja rekisteriä.

Kohdan 79 opettajan työkalu käyttää kerrosta 1 (ja haluttaessa 2:ta omalla rekisterillään ja omalla `format`illaan, esim.
`ruukkilabra-opettaja-…`). Opettajan ja opiskelijan tiedot eivät kulje saman tiedoston läpi: `format` tarkistetaan ensin,
ja opiskelijan tiedosto hylätään opettajan työkalussa ja päinvastoin (kuten `kaikki.js` hylkää `ruukkilabra-tyo`n).

## 9. Käyttöliittymä (mockup: `mockup/`)

Nykytila (kuva `mockup/nykytila-*.png`): opintojakson sivulla rivi *Näytä edistyminen · Tallenna työ tiedostoon · Avaa
tallennettu työ* ja sen alla Oma eteneminen ja Oma itsearvio. Etusivulla ei ole edistymisen hallintaa; sinne ei lisätä.

Ehdotus: **sama paikka**. Rivin perään kolmas elementti *Siirrä edistyminen* (kuvake + teksti), joka avaa pienen paneelin
(`<details>`, ei modaalia) Oma eteneminen -alueen alle: lyhyt lause (opettajan antama teksti), valinta *Tämä opintojakso /
Kaikki opintojaksot* ja neljä toimintoa kuvakkeineen: **Lataa varmuuskopio**, **Tuo varmuuskopio**, *Siirrä QR-koodilla*
ja *Skannaa QR-koodi* (kaksi viimeistä näkyvät vasta PR B:ssä). Sama paneeli (kaikki opintojaksot) Tietosuoja-sivulla
nykyisen *Mitä selaimeesi tallentuu?* -osan alla, jossa myös nykyinen koko työn varmuuskopio on. Tuonnin esikatselu
avautuu samaan paneeliin: opintojaksot ja lukumäärät, "N uutta, M jo tehtyä, K ristiriitaa", ristiriitarivit
(valintapainikkeet), *Yhdistä* (ensisijainen), *Korvaa nykyiset tiedot* (erillinen, toissijainen) ja *Peruuta*.
360 px: kaikki toiminnot yhdessä sarakkeessa, painikkeet ≥ 44 px, ei vaakavieritystä.

Uusi käyttöliittymäteksti vaatii opettajan luvan (`CLAUDE.md` "General UI line"); luonnostekstit on mockupissa ja
kysymyksessä 3.

## 10. Kysymykset opettajalle (koordinaattorin kautta)

1. **`ruukkilabra:tuotu`** (kohta 4): suositus A (tuotu-kartta) / B (ei FY3-ruutuja) / C (viedään ratkaisuun sidotut merkinnät vain koko työn tiedostolla).
2. **Itsearvioristiriita:** oletus "uudempi voittaa, voi vaihtaa riveittäin" (suositus) vai aina kysy.
3. **Tekstit ja nimet:** *Siirrä edistyminen*, *Lataa varmuuskopio*, *Tuo varmuuskopio*, esikatselun rivit, salaamattomuusvaroitus, `fi`/`en`/`fi-easy` (mockup `mockup/`).
4. **Paikka:** opintojakson sivun edistymisalue + Tietosuoja (suositus) vai vain Tietosuoja.
5. **Valmentaja:** onko "vie FY9-valmentajan loki ja asetukset" oikea laajuus (suositus: kyllä; sama kuin koko työn tiedoston `fy9-…`-avaimet).

## 11. Toteutus (PR A) ja testit

Uudet: `templates/siirto.js`, `templates/edistyminen.js`; muutokset: `lesson.js`/`tehty.js` (`tuotu`), `inquiry.js`/`kortit.js`/`rutiini.js`/`valmentaja.js`
(rekisteröinti), `build.py` (`edistyminen_block`, lohko Tietosuoja- ja opintojaksosivulle), `site.css`, `lang/{fi,en,fi-easy}.json`,
`content/*/tietosuoja.md`, `ci_scope.py`-rivi, `docs/QUALITY.md`-rivi, ROADMAP. Testit (`scripts/test_edistyminen.py`,
selain CI:ssä): tyhjä historia; yhden ja kaikkien jaksojen vienti/tuonti; kaksi laitetta yhdistettynä (kaksi selainkontekstia);
ristiriitainen itsearvio (valinta); virheellinen, vanhentunut, uudempi, väärä `format`, väärä tiiviste; haitallinen
tiedosto (`__proto__`, HTML, ylisuuri, tuntematon avain) ei muuta mitään; korvaa vahvistuksella; palautuspiste; 360 px;
näppäimistö ja `aria-live`; regressio: `test_kaikki.py`, `test_jatka.py`, `test_valmentaja_*`, `test_home.py`.
Rajoite: iOS Safari ja Android Chrome oikeilla laitteilla ei ole testattavissa tässä ympäristössä (vain Chromium ja
WebKit-emulaatio); `<input type=file>` ja Blob-lataus ovat samat kuin `kaikki.js`:ssä, joka on tuotannossa.

## 12. QR-siirto (80.2, PR B) – alustava

Vain suunnittelun tueksi, toteutus vasta PR A:n jälkeen. QR sisältää kompaktin paketin (valitut opintojaksot, ilman
lokeja ja `history`-rivejä), pakkaus `CompressionStream('deflate-raw')` (Chromium, Safari 16.4+, Firefox 113+; muuten
pakkaamaton), enintään noin 1 000 tavua yhteen koodiin (versio 20 vaikeustaso L, luotettava puhelimen kameralla), muuten
jaetaan useaan koodiin tai ohjataan tiedostoon. QR paikallisesti: pieni MIT-lisenssinen generaattori (esim. Nayuki
`qrcodegen`, MIT) `templates/vendor/`; skannaus `BarcodeDetector` (Chromium) ja paikallinen `jsQR` (Apache-2.0) tai zxing-wasm
(Apache-2.0) tukemattomissa; lisenssit tarkistetaan ja kopioidaan `templates/vendor/<kirjasto>/LICENSE`-tiedostoksi (kuten katex ja digabi). Kamera aukeaa vasta
napista, `getUserMedia` ilman tallennusta, kuvaa ei lähetetä. Tämä ei ole sitoumus: kirjastovalinta tehdään PR B:ssä.

## 13. Toteutus (PR A): poikkeamat suunnitelmasta
- Tiedoston `data` on ryhmittäin (`stages`, `tasks`, `self`, `cards`, `routines`, `coach`), ei kurssipuuna kohdan 5 luonnoksen mukaan; kurssi päätellään tunnisteen alusta (`fy3-…`). Rajaus kurssiin on `scope`.
- Tehtävätunnus on `<li id>`, jossa on isoja kirjaimia (`fy3-4-L1-01`): tunnistemalli `is.tid`; luku- ja tavoitetunnisteet ovat pienillä.
- Rekisteröinti on yhdessä paikassa (`templates/edistyminen.js`), ei jokaisen kirjoittavan skriptin omassa tiedostossa; `test_edistyminen.py` vartioi avainten ja valmentajan rivimuodon (`valmentaja.js` `isRow`) yhteensopivuutta.
- Palautuspiste (`ruukkilabra:palautuspiste`) on raakateksti jokaisesta avaimesta, jonka tuonti voi muuttaa; "Peruuta viimeisin tuonti" palauttaa ne täsmälleen. Virhe kirjoituksen aikana palauttaa saman pisteen itse.
- Valmentajan `cells` (laskennallinen tiiviste vanhoista lokiriveistä) ei kulje mukana; vain loki, `steps`, `exams`, tavoite, kurssit ja polku. Yli 3 000 rivin lokin vanhimmat on jo tiivistetty `cells`iin, joten ne eivät siirry.
- Tarkistamatta: iOS Safari ja Android Chrome oikeilla laitteilla (tässä vain Chromium).
