# Työjono 26a, vaihe 1: pitkien tehtävien laskukohtien vastauksen tarkistus ja yleisen virheen palaute (suunnitelma)

Vain suunnitelma, ei toteutusta (koordinaattorin toimeksianto 2026-11-30). Jaettu kaista on nyt kohdalla 40.2 (#926), joten
toteutus tehdään myöhemmin yksin. Lukitut lähteet: main `1be37638` ja #926:n haara `ccr-33010687-qkygi8` (`templates/lesson.js`
40.2-lohko, `site.css`, `check_layout.py`, kolmen testin avaus). #921 (40.1) on mainissa. Luvut ovat laskettu
`content/fi/units/*/sovella/tasks.json`-tiedostoista; tarkista PR 1:ssä uudelleen ennen kuin niihin nojataan.

## 1. Nykytila

**Pitkät tehtävät.** FY9:n yksiköiden Tehtävät-vaiheessa on 131 pitkää tehtävää, joissa on 305 `calc`-, 167 `word`- ja 29 `graph`-kohtaa
(`sovella/tasks.json`; FY1–FY8:n Sovella-sivuilla 29 tehtävää, 71 `calc`-kohtaa). `scripts/practice.py` `_card` tekee kortin: tilanne,
`ol.parts` (kohdan teksti, pisteet, kuva, `choice`-kohdan valinnat, vihjeet `hints`), taidot ja yksi `details.reveal` "Mallivastaus"
(mallivastaus, pisteytys, "Yleisiä virheitä"). Yksikön sivulla kortti on `div.activity.task-card.practice-task[data-written]`, kurssin
Sovella-sivulla `section.practice-task`. **Laskukohdassa ei ole vastauskenttää.** Tulos on jo datassa: 242 yksikön `calc`-kohdalla
`answer: {value, unit, tolerance}` (61 kohdalla lista nimetyistä vastauksista), ja `answers.py` laskee jokaisen (`practice.py check`
vertaa niitä). Mitään tätä ei näytetä opiskelijalle; `choice`-kohdilla (monivalinta) on Vastaa ja pisteet.

**Lyhyen numeerisen tehtävän tarkistus** (malli): `scripts/inquiry.py` ~455 tekee `form.check`: `data-answer`, `data-tol`, `data-unit`,
`data-step` (yksi yksikkö mallivastauksen näytetyn viimeisen numeron kohdalla, `answers_shown.step`), `data-exact`,
`data-mistakes`; kenttä (`placeholder="?"`, aria-label `answer_label`), yksikkö, Tarkista, `output`. `templates/lesson.js` osa 1 kutsuu
`flJudge`:a (`templates/virhe.js`): **hyväksyy ±2 %, tehtävän oman toleranssin tai puoli yksikköä viimeisessä näytetyssä numerossa**;
**2–5 % "Lähellä"** (`check_near`: "tarkista pyöristys ja merkitsevät numerot"); muuten `no`: yleinen virhe `flMistake`
(etumerkki, suuruusluokka, aika/nopeus 3,6/60/3600, kelvin/celsius → `check_mistake_*`, `check_magnitude`), `inquiry.js` osa 4 korvaa sen
tehtävän omalla `mistakes`-listalla (`{value, feedback}`; pitkillä kohdilla ei ole yhtään), muuten `check_retry`, toisella kerralla
`check_give_up`. Tapahtuma `fl:attempt` `{id, kind: check|choice|done, state: ok|close|no, first, mistake}`.

**Lukko ("Yritä ensin")** `lesson.js` ~800–835: `lockBoxes` lukitsee laatikot ja näyttää syyn (5 s napautuksesta, 40.1). Lyhyellä tehtävällä
`form.check` avaa Vastauksen ja ratkaisun yhdellä Tarkistalla (`locked_try`). Pitkällä (`[data-written]`) `details.reveal` avautuu, kun
oma ratkaisu on kirjoitettu (`fl:written`; `locked_done`: "Avautuu, kun olet kirjoittanut oman ratkaisusi") **tai kun mikä tahansa
lapsielementti lähettää `fl:attempt`:n** (rivi 833, valinnaistehtävää varten). Tuo rivi avaisi lukon heti ensimmäisestä uudesta
kentästä.

**Tehty-laskuri.** `lesson.js` ~31–45 kirjaa `ruukkilabra:tarkistettu {id: {parts, of, done}}`, kun *kaikki* tehtävän `form.check`-, `fieldset.choice`-,
`.tf`- ja `.order`-osat on tarkistettu kerran; `tehty.js` laskee tehtävän tehdyksi tallennetulla ratkaisulla (`ruukkilabra:ratkaistu`)
**tai** tällä merkinnällä; tason otsikon "3/8 tehty" laskee vain `#exercises ol > li[id]`. Pitkän tehtävän laskuri perustuu nyt vain
tallennettuun ratkaisuun (kenttiä ei ole). Tarkistuskirjaus laskisi uuden kentän kautta tehtävän tehdyksi pelkillä luvuilla.

**Itsearviointi** (`selfassess.js`, 33.4 / #915): pisteytyskohdat ovat aluksi arvioimatta; valittu pistemäärä (myös 0) on arvio;
rivi "Itsearvioidut pisteet: x / N (y kohtaa arvioimatta)" säilyy (opettaja 2026-11-28). `fl:rubric` `{id, got, max, complete}` → valmentaja.

**Valmentajan näyttöloki** (`valmentaja.js`, avain `ruukkilabra:fy9-valmentaja`, v1): rivi `[aika, tehtävä, tapa, tulos, ensimmäinen,
vihjeitä, virhe, tila]`. `fl:attempt` → tapa `a` (tulos ok/close/no; virhe vain kokonaisluku, eli tehtävän oma `mistakes`-indeksi);
`kind: done` → tapa `s` ilman tulosta (kerran); `fl:rubric` → tapa `s` ja osuus. `firstOf` on **tehtävän** eikä kohdan mukaan; todistepaino:
`a` 1 (numeeriselle 1, muulle 0,7), 0,6 jos vihje avattu, `close` 0,5; `s` 0,6; koetilassa ×1,2. Pitkän tehtävän indeksiriviltä
puuttuu kohtakohtainen avain, joten kohdan tulosta ei voi kirjata omalla rivillään ilman formaatin muutosta.

**Koetila** (`koetila.js`): minikokeen kortit ja harjoituskoe poistavat ennen loppua `DROP`-luettelon (vihjeet, ratkaisut, palaute,
`.mc-score`, …), `form.check` muutetaan pelkäksi kentäksi ilman vertailuarvoa, ja loppuvaiheessa sivu tarkistaa luvut ja valinnat kerran
(`kind: long`: pisteet ovat opiskelijan omia). Harjoituskokeessa ei ole vihjeitä (opettaja 2026-11-25). Esimerkkikokeet (`is_exam`)
rakentuvat omalla `render_exam`illaan.

**#921 ja #926.** #921 (mainissa): vihjeet yhden hehkulamppupainikkeen takana, "Kirjoita ratkaisu" kynäpainike, "Mallivastaus", lukon
syy napautuksesta; ei uutta tekstiä. #926 (avoin, jaettu, ennen tätä): pitkät tehtävät suljettuina riveinä (`.task-closed`,
`h3 > .task-toggle`, `window.flOpenTasks`, linkki avaa tehtävän); testit avaavat tehtävän ensin. Molemmat muuttavat samoja
tiedostoja (`lesson.js`, `site.css`), joten 26a rebasoidaan #926:n päälle ja kenttä istuu suljetun tehtävän sisään (ei avaa sitä).

## 2. Ehdotus

**2.1 Mitkä kohdat saavat kentän.** Säännöt, kaikki johdetaan olemassa olevasta datasta, ei uutta kenttää tehtäväriville:
1. `kind: calc` ja `answer` on **yksi** `{value, unit, tolerance}` (yksikköjen 242 kohtaa; kurssin Sovella 59, jos opettaja sallii; vaihe 3).
2. `tolerance ≤ 0,05` (≈225 / 242): kuvaajan luku- ja arviointikohdat (toleranssi 0,06–0,4, ≈17) jäävät ilman, koska "yksiselitteinen luku" ei päde.
3. Ei `graph`-, `word`-, `choice`- eikä `own`-kohtia; ei listavastauksia (61 kohtaa, useita nimettyjä suureita; mahdollinen vaihe 3).
4. **Jatkokohdat**: kohta, jonka lähtöarvo on edellisen kohdan tulos (≈17 kohtaa, joiden teksti viittaa aiempaan kohtaan), jää ilman,
   koska oikein lasketun mutta eri a-tuloksesta lähtevän b:n merkitseminen väärin on virhe. Tunnistus: PR 1:n tuloksena
   erillinen lista; jos regexp ei riitä, kohtaan tulee valinnainen `"check": false` (validoidaan `practice.py`:ssä; muuttaa vain
   niiden tehtävien `tasks.json`-riviä, kolmen kielen rakenne sama).
5. **Ei kenttää** esimerkkikokeessa, harjoituskokeessa eikä minikokeen korteissa (2.5).

**2.2 Toleranssi ja merkitsevät numerot.** Ei uutta sääntöä: sama `flJudge`. `data-tol` = kohdan `tolerance`, `data-step` lasketaan kohdan
mallivastauksen viimeisestä vastausrivistä (`answers_shown.shown/step` kuten lyhyellä tehtävällä; PR 1 selvittää, löytyykö
`solutions.md`:n kohtakohtaisesta lohkosta luotettavasti, muuten pelkkä toleranssi). `answers.py` pysyy ainoana lähteenä (`practice.py check`
tarkistaa jo `tasks.json` ↔ `answers.py`). Merkitsevien numeroiden huomautus tulee olemassa olevasta "Lähellä"-viestistä (2–5 %); mitään ei lisätä.
`exact` ei tule kysymykseen (laskukohdat). Yksikkö näkyy kentän vieressä kuten lyhyessä; opiskelija kirjoittaa vain luvun.

**2.3 Yleisen virheen palaute olemassa olevista tiedoista.** (a) `flMistake`-säännöt (etumerkki, suuruusluokka, aika/nopeus, kelvin) ja
niiden olemassa olevat tekstit; (b) "Lähellä" pyöristyksestä; (c) `check_retry`/`check_give_up`; (d) tehtävän
"Yleisiä virheitä" -lohko mallivastauksessa pysyy ennallaan. **Ei** tehtäväkohtaisia `mistakes`-arvoja ensin (242 kohtaa × 3 kieltä
uutta tekstiä; kullakin kohdalla täytyisi laskea virheellinen arvo `answers.py`:ssä). Mahdollinen myöhäisempi lisäys vain, jos
opettaja haluaa (kysymys 3): 1 yleinen virhe per kohta, `mistakes: [{value, feedback}]`, `answers.py` laskee arvon, sisältö tehdään `/practice`-komennolla.
`check_give_up` ("Vastaus ja ratkaisu löytyvät alta") on ristiriidassa lukon kanssa, jos kenttä ei avaa Mallivastausta: pitkällä
kohdalla toisen väärän yrityksen viesti jää `check_retry`:ksi (ei lupausta; ks. 2.4), tai viesti vaihdetaan (kysymys 2).

**2.4 Lukko, laskuri, itsearviointi ja loki.**
- **Lukko.** Mallivastaus avautuu kuten nyt kirjoitetulla ratkaisulla; lisäksi se avautuu, kun **tehtävän kaikki kentät on tarkistettu kerran** (oikein tai väärin; "Yritä
  ensin": yksi yritys, pedagogiikka §5). Rivi 833 muutetaan: `fl:attempt` avaa vain valinnaistehtävän (ei kentällisen); kenttien
  lukumäärä lasketaan `form.check.long-check`:llä. Näin yhden kentän tuloksella ei aukea koko mallivastaus, eikä ratkaisun kirjoittaminen ole pakollista (se ei ole nytkään pakollista vain luvulla: `locked_done`
  vaatii ratkaisun). Lukon syyteksti pysyy `locked_done`. Vaihtoehto B kysymyksessä 1 (kenttä ei vaikuta lukkoon: ainoa tapa auki on kirjoitettu ratkaisu; tarkistus on
  palautetta eikä avain).
- **Tehty-laskuri.** Pitkän tehtävän kentän tarkistus **ei** kirjaudu `ruukkilabra:tarkistettu`-merkintään (luokka `long-check` ohitetaan
  `lesson.js` ~34:ssä); tehtävä on tehty kuten nyt (tallennettu ratkaisu tai valmis pisteytys). Perustelu: kolme numeroa ilman
  ratkaisua ei ole pitkä tehtävä tehtynä; laskurin merkitys ei muutu, eikä `tehty.js` muutu.
- **Itsearviointi (33.4).** Kentän tulos ei esitäytä eikä muuta pisteytystä: pisteytyskohdat pysyvät **arvioimatta**, kunnes
  opiskelija itse valitsee (myös 0 p). Rivi "Itsearvioidut pisteet: x / N (y kohtaa arvioimatta)" ei muutu. Näin
  "tarkastettu luku oikein" ei näytä pisteiltä (rubric_note: "Pisteet ovat oma arviosi").
- **Valmentajan loki.** PR 1: kenttien `fl:attempt`-tapahtumat **eivät** mene lokiin (`valmentaja.js`: ohitetaan `det.id`, jonka kortti on
  `.practice-task` ja lähde `.long-check`), joten loki-v1, `firstOf`, todistepaino ja "uudelleen palaavat virheet" eivät muutu eikä
  pitkä tehtävä saa kahta todistetta samasta yrityksestä. Vaihtoehto (kysymys 4): kirjataan yksi `a`-rivi, kun tehtävän kaikki kentät on tarkistettu (tulos = osuus oikein,
  paino 0,7 kuten monivalinnalla, `first` ensimmäisestä yrityksestä, vihjeiden määrä kuten nyt); formaatti v1 ei muutu. Valmentajan
  näkymä (`attempt()`, `repeated`) lukee rivin ilman muutosta.
- **Vihjeet.** Ei muutosta: 40.1:n vihjepainike pysyy kohdan alla; avattujen vihjeiden määrä (`opened`) lasketaan jo `details.hint`:stä.

**2.5 Koetila ei paljasta mitään ennen loppua; harjoituskokeeseen ei vihjeitä.**
- `practice.py`: `is_exam(code)` (`<KURSSI>/koe`, esimerkkikokeet) ei tuota kenttiä; `fy9-harjoituskoe` on yksikkö (28 `calc`-kohtaa), jota `is_exam` ei tunnista, joten se jätetään pois erillisellä ehdolla (yksikön tunnus tai `unit.json`-merkintä; PR 1 valitsee ja testaa). Minikokeen kortit ovat yksikkösivun kortteja, joten niissä `koetila.js` `lock()`
  poistaa `.long-check`-lomakkeen kokonaan (lisätään `DROP`-luetteloon; ei `kt-num`-kenttää, ei vertailuarvoa) ja loppuvaiheen
  "tarkistetaan kerran" -silmukka ohittaa pitkät kortit kuten nyt (`c.kind === 'long'`: pisteet ovat omia).
- Sivun lähdekoodissa ei saa olla `data-answer`, `data-tol` eikä `data-step` ennen loppua: koetila poistaa ne jo (`removeAttribute`),
  testi `test_koetila.py` saa uuden tarkistuksen, ettei `.long-check`-lomaketta eikä niitä ole minikokeen eikä harjoituskokeen DOM:ssa
  ennen loppua.
- Harjoituskokeessa ei ole kenttiä, ei vihjeitä eikä "Lähellä"-palautetta ennen koetilan loppua; opettajan 2026-11-25 päätös ("2 no") pysyy
  ja ulottuu myös välittömään oikein/väärin-palautteeseen, koska se toimii vihjeenä. Sama koskee tulostetta: `.long-check` piilotetaan tulosteessa
  (`@media print`), joten tuloste on ennallaan.
- Saavutettavuus: kenttä on `form.check` samalla markkupilla kuin lyhyellä (aria-label, `aria-live` output, `aria-invalid`); ilman JavaScriptiä kenttä
  näkyy mutta ei tee mitään, joten lomake lisätään vain `data-written`-korttiin ja piilotetaan `no-js`-tilassa, jotta tyhjä
  Tarkista-painike ei jää (pieni CSS-sääntö).

## 3. Uudet käyttöliittymätekstit

**Ehdotus: nolla uutta tekstiä.** Kaikki käytetyt tekstit ovat jo `lang/{fi,fi-easy,en}.json`:ssa ja hyväksyttyjä:

| Paikka | Teksti (fi) | fi-easy | en | Tila |
|---|---|---|---|---|
| Painike | Tarkista | sama | Check | olemassa (`lesson.check`) |
| Kenttä | placeholder "?" ; aria-label `answer_label` (yksikkö) | sama | sama | olemassa |
| Oikein | Oikein. | sama | Correct. | olemassa (`correct`) |
| Lähellä | Lähellä – tarkista pyöristys ja merkitsevät numerot. | sama | Close – check the rounding and the significant figures. | olemassa (`check_near`) |
| Ei luku | Kirjoita luku, esimerkiksi 9,81. | sama | Type a number, for example 9.81. | olemassa (`check_number`) |
| Yleinen virhe | Tarkista etumerkki ja suunta. / Suuruusluokka on väärä. Tarkista yksikkö. / … | sama | Check the sign and the direction. / … | olemassa (`check_mistake_*`, `check_magnitude`) |
| Väärin | Ei aivan. Yritä uudelleen. | sama | Not quite. Try again. | olemassa (`check_retry`) |
| Lukko | Avautuu, kun olet kirjoittanut oman ratkaisusi | sama | Opens once you have written your own solution | olemassa (`locked_done`) |
| Itsearviointi | Itsearvioidut pisteet: x / N (y kohtaa arvioimatta) | sama | sama | olemassa, ei muutu |

Tekstikysymykset, joiden vastaus voi vaatia uutta tekstiä (hyväksyttävä vasta, jos opettaja valitsee ne; muuten ei tekstiä):

| Kohta | Nykyinen | Ehdotus A (ei uutta) | Ehdotus B (uusi) |
|---|---|---|---|
| Lukon syy, kun kentät ovat | Avautuu, kun olet kirjoittanut oman ratkaisusi | ennallaan (oletus) | fi: "Avautuu, kun olet kirjoittanut ratkaisusi tai tarkistanut luvut" · fi-easy: sama selkeästi: "Avautuu, kun olet kirjoittanut ratkaisun tai yrittänyt kaikki luvut" · en: "Opens once you have written your solution or checked your numbers" |
| Toinen väärä yritys | Ei aivan. Yritä uudelleen. (`check_retry`) | pidetään kaikilla yrityksillä; `check_give_up` jää pois pitkistä (lupaisi ratkaisun, joka on lukossa) | fi: "Ei vielä. Vertaa ratkaisuasi mallivastaukseen." · en: "Not yet. Compare your solution with the model answer." |

Suositus: A molemmissa (General UI line: ei lisätä tekstiä).

## 4. PR-jako ja riskit

1. **PR 1: jaettu runko + malliyksikkö fy9-liike** (yksin, #926:n jälkeen): `practice.py` (kenttä `_card`issa, `check_*`-validointi, sääntö 2.1),
   `lesson.js` (lukko 2.4, kirjauksen ohitus, no-js), `valmentaja.js` (ohitus), `koetila.js` (`DROP`), `site.css`, testit. Sisältö: ei
   `tasks.json`-muutosta, ellei `check: false` tarvita; `build.py`-tuotos muuttuu kaikilla FY9-yksiköillä kerralla, koska kenttä
   tulee mallista, ei sisällöstä. **Rajaus**: kentät päälle vain `fy9-liike`:ssä (yksikkölista lippuna `practice.py`:ssä) kunnes malli on hyväksytty.
2. **PR 2: loput 15 FY9-yksikköä päälle** (lista laajenee; ei tekstiä; tarvittaessa `check: false` jatkokohtiin, delta-katselmoinnit tekstilähtöisesti vain niiden tehtävien osalta).
3. **PR 3 (valinnainen, opettajan päätös): kurssien Sovella FY1–FY8** (59 kohtaa), sama lippu.
4. **PR 4 (valinnainen): tehtäväkohtaiset `mistakes`** (kysymys 3), yksikkö kerrallaan `/practice`-komennolla.

**Katselmoinnit.** Mallipohjan muutos ei muuta yksikön sisältöhajautusta (`reviews.py` sitoo katselmoinnin sisältöön), joten ilman
`tasks.json`-muutosta kolmen roolin katselmoinnit eivät vanhene; ulkoasu-delta (visuaalinen) tarvitaan fy9-liike:lle ja kuvat
`docs/audits/26a-…/` opettajalle (390 ja 1280 px, kenttä suljetussa ja avoimessa tehtävässä, Lähellä, oikein, lukko). Jos `check: false` kirjoitetaan
`tasks.json`:iin, kyseisten yksiköiden `sovella`-katselmoinnit vanhenevat (delta). Visuaalinen baseline ei laajene.
**Testit.** Uusi `test_long_check.py` (selain): kenttä on vain kelvollisissa kohdissa; ok/close/no/etumerkki; toleranssi ja `data-step`;
yksi kenttä ei avaa mallivastausta, kaikki kentät avaavat; kirjoitettu ratkaisu avaa; `ruukkilabra:tarkistettu` ei saa pitkän tehtävän
merkintää, tehty-laskuri ennallaan; loki ei saa riviä (tai yhden, jos B); koetila: minikoe ja harjoituskoe eivät sisällä `data-answer`/`data-tol`/`data-step`-attribuutteja eivätkä `.long-check`-lomaketta ennen loppua; tuloste. Päivitettävät: `test_practice.py` (säännön
2.1 lista, `answers.py`-vastaavuus), `test_valmentaja_log.py`, `test_koetila.py`, `test_itsearviointi.py` ja #926:n tapaan **koko `checks-2`-työn testilista ajetaan** (40.2:n opetus: kolmas testi löytyi vasta CI:ssä), `check_layout.py` kaikissa avoimissa tiloissa (kenttä suljetussa rivissä, `flOpenTasks`).
**Koko.** Arvio PR 1: ≈ 250 riviä koodia (practice.py 70, lesson.js 50, muut 40, css 15, kielet 0) + ≈ 250 riviä testejä; PR 2: pieni (lista, mahdolliset `check: false`).
**Riskit.** (1) Rebase #926:n ja 40.1:n päälle: sama `lesson.js`, siksi vasta kun #926 on mainissa. (2) Jatkokohdat: väärin merkitty b-kohta
turhauttaa (rajaus 2.1:ssä). (3) Tuloksen oikeellisuus: `answers.py`-arvo on ainoa totuus; `check`-testi estää eron. (4) Opiskelija voi arvata luvun
avatakseen mallivastauksen; sama kuin lyhyellä tehtävällä, ja pitkällä avaus vaatii kaikki kentät. (5) Kentän vieressä hint-painike (40.1) ja suljettu rivi (40.2): 360 px:n asettelun
tarkistus. (6) Sivuhaku ei löydä suljetun tehtävän kenttää (tunnettu 40.2:n rajaus). (7) `data-step`: jos mallivastauksen näytettyä arvoa ei saa kohtakohtaisesti, käytetään pelkkää toleranssia ja ±2 %:a (lievempi kuin
ohjeen "puoli yksikköä"); testi mittaa.

## 5. Avoimet kysymykset opettajalle (lyhyet)

1. **Avautuuko Mallivastaus kentistä?** A (suositus): kun kaikki tehtävän kentät on tarkistettu kerran, tai oma ratkaisu on kirjoitettu. B: vain kirjoitettu ratkaisu; kenttä on pelkkää palautetta.
2. **Tekstit.** A (suositus): ei uutta tekstiä, lukon teksti ennallaan, `check_give_up` pois pitkistä. B: taulukon 3 uudet tekstit.
3. **Tehtäväkohtainen yleisen virheen palaute** (`mistakes`, uutta sisältöä)? A (suositus): ei nyt; vain yleiset säännöt (etumerkki, suuruusluokka, aika, kelvin) ja "Lähellä". B: yksi tyypillinen virhe per kohta PR 4:ssä.
4. **Valmentajan loki.** A (suositus): kentät eivät kirjaudu lokiin; todiste pysyy itsearvioinnissa. B: yksi rivi, kun kaikki kentät on tarkistettu (paino 0,7).
5. **Tehty-laskuri.** A (suositus): pelkät luvut eivät merkitse pitkää tehtävää tehdyksi (kuten nyt). B: kaikki kentät tarkistettu = tehty.
6. **Laajuus.** Vain FY9:n yksiköt (PR 1–2), vai myös FY1–FY8:n Sovella-sivut (PR 3)? Listavastaukset (61 kohtaa) mukaan myöhemmin?
7. **Jatkokohdat** (≈17, edellisen kohdan tulos): ei kenttää (suositus), vai kenttä, jossa tarkistus vertaa mallin a-tulokseen?
8. **Harjoituskoe**: vahvistus, että kenttiä ei tule myöskään harjoituskokeeseen (välitön oikein/väärin toimisi vihjeenä; suositus ei).

## 6. Opettajan päätös (2026-11-30 tekijäsessiossa: "Hyväksyn kaikki")

Tulkinta: opettaja hyväksyi suunnitelman ja jokaisen kysymyksen 1–8 suositellun vaihtoehdon A (vaihtoehdot B eivät ole mukana). Päätökset:
1. Mallivastaus avautuu, kun tehtävän kaikki kentät on tarkistettu kerran tai oma ratkaisu on kirjoitettu.
2. Ei uutta käyttöliittymätekstiä (taulukon 3 kaikki rivit olemassa olevia); `check_give_up` pois pitkistä tehtävistä.
3. Ei tehtäväkohtaisia `mistakes`-arvoja (PR 4 jää pois).
4. Kentät eivät kirjaudu valmentajan lokiin.
5. Pelkät luvut eivät merkitse pitkää tehtävää tehdyksi.
6. Laajuus: vain FY9:n yksiköt (PR 1–2); kurssien Sovella-sivut (PR 3) ja listavastaukset eivät kuulu tähän, ennen kuin opettaja erikseen pyytää.
7. Jatkokohdat (≈17): ei kenttää.
8. Harjoituskokeeseen ja esimerkkikokeisiin ei kenttiä.
Toteutus (PR 1, malliyksikkö fy9-liike) tehdään yksin #926:n (40.2) jälkeen, uusi tekijäsessio, ja rebasoidaan sen päälle.
