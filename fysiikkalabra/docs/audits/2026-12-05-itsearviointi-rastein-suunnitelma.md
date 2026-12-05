# Itsearviointi rastein: suunnitelma (2026-12-05)

Pelkkä suunnitelma, ei toteutusta. Tekijä: suunnittelusessio, haara `claude/itsearviointi-rastein-suunnitelma`. Perusta on
opettajan tehtävänanto 2026-12-05 ja koottu hyväksyntä **B 247** (`docs/hyvaksynnat.md`, kohdat 1–4; B 247 on
pull requestissa #1106, ei vielä `main`issa). Mitään tässä ei oteta käyttöön ennen opettajan hyväksyntää koordinaattorin
kautta (repon juuren `CLAUDE.md` sääntö 5). Kaikki uudet tai muuttuvat näkyvät tekstit ovat ehdotuksia ja ne on koottu
kohtiin 3 ja 9 kolmella kielellä (fi, en, fi-easy). Tämä tiedosto ei muuta `tyojono.md`:tä; valmis työjonokohta on kohdassa 11.

## 1. Yhteenveto: viisi tärkeintä kohtaa

1. **Komponentti on jo olemassa, ja se pitää muuttaa kolmesta kohdasta, ei rakentaa uudelleen.** `templates/selfassess.js`
   ja `practice.py` `rubric_html` antavat nyt jokaiselle kohdalle painikkeet 0…n. Rastiversiossa kohdassa on yksi valintaruutu
   (arvo = kohdan pisteet), ja summa lasketaan samoin kuin nyt. Tapahtuma `fl:rubric`, `.rubric input:checked` -summa
   (koetila, kokeen kokonaispisteet) ja tallennusavain säilyvät, joten FY9-valmentaja ja koetila toimivat ilman muutosta.
2. **Pisteytysohje on jo lukossa sovellustehtävissä, mutta ei esimerkkikokeessa.** Sovella itsenäisesti -korteilla on
   `data-written` ja ohje avautuu, kun opiskelija on kirjoittanut ratkaisueditoriin (`lesson.js` osa 8). Kokeen kortit
   (`render_exam`) eivät ole lukossa, ja ohje avautuu siellä heti. Lisäksi paperivastaukselle ei ole nyt tapaa avata lukkoa:
   rasti "Olen tehnyt ratkaisun" poistettiin 2026-11-06. B 247 (4) palauttaa sen paperivastaukselle; se on uusi
   avaintila, ei vanhan paluuta sellaisenaan (kohta 4).
3. **Kohtien määrä on hallittava: 1 160 kohtaa, joista 98 on kahden pisteen kohtia.** Rasti on kaikki tai ei mitään (B 247 (1)),
   joten kahden pisteen kohta ei sellaisenaan kelpaa. Suositus: jokainen jaetaan kahdeksi yhden pisteen rastiksi; osan ja
   tehtävän pistesumma ei muutu (kohta 2.3). 1 062 kohtaa on jo yhden pisteen kohtia.
4. **Työ on tekstityötä ja kolmen kielen työtä.** 17 jaettua avainta kirjoitetaan uusiksi kerran (749 kohtaa saa uuden tekstin
   automaattisesti) ja 411 vapaan tekstin kohdasta ne, jotka eivät läpäise arviointiverbitarkistusta (arvio 150–250; verbejä
   sisältäviä kohtia on nyt 176, kohta 2.1), kullakin kolmella kielellä. Kurssit kulkevat omina PR:inään (FY1 pilotti), ja
   jokaisen kurssin katselmoinnit vanhenevat, koska `tasks.json` muuttuu (kohta 7).
5. **Suurin riski on yliarviointi, ei tekniikka.** Rasti ilman osapisteitä ja ilman "ei vielä arvioitu" -tilaa (työjono 33.4
   -linja) antaa kahdella tavalla vääristyneen kuvan: opiskelija, joka ei ole tehnyt kohtaa, voi rastittaa sen ylimielisyyttä
   tai hätäisyyttä, ja opiskelija, joka ei rastita mitään, ei näy lainkaan. Siksi kohdat ovat havaittavia tekoja, esimerkki
   näkyy `detail`-kentässä ja mallivastaus on rastituksen jälkeen (kohdat 6 ja 8). Päätettävät asiat ovat kohdassa 10.

## 2. Tietomuoto

### 2.1 Lähtötilanne (laskettu `content/fi/FY1…FY8/sovella|koe/tasks.json`:ista, tarkistettu)

| | |
|---|---|
| tehtäviä (Sovella + koe) | 85 |
| pisteytettyjä osia | 327 (lisäksi 80 monivalintaosaa, joita sivu pisteyttää itse) |
| kohtia (criteria) | 1 160 |
| jaettua avainta (`key`) | 749 kohtaa, 17 eri avainta (`competencies.json`:ssa 18; `fbd_object` ei ole käytössä) |
| vapaan tekstin kohtaa (`text` + `tag`) | 411 |
| niistä arviointiverbi (perustel-, selittä-, päättel-, arvioi-, tunnist-, ymmärtä-, totea-, tulkits-) | 176; verbiin alkavia 162 |
| kohtia, joilla on `detail` | 652 |
| yhden pisteen kohtia / kahden pisteen kohtia | 1 062 / 98 |
| FY9-yksiköiden kohtia (ei tässä työssä) | 1 796, joista vapaata tekstiä 474 |

Jakauma kursseittain (kohtia / vapaata tekstiä / verbi / kahden pisteen kohtia): FY1 119/59/22/22, FY2 122/56/12/10,
FY3 135/59/20/10, FY4 140/40/14/9, FY5 156/50/16/8, FY6 148/50/23/12, FY7 168/49/37/15, FY8 172/48/32/12. Sovella-
tehtäviä 29 (FY1 3, FY2 2, FY3 3, FY4 3, FY5 4, FY6 4, FY7 5, FY8 5) ja kokeita 8 kurssilla (7 tehtävää kussakin, 56).
Pistemaksimi on MAX_CRITERION 4, mutta käytössä on vain 1 ja 2.

Nykyinen muoto (osan `criteria[]`): `{"key": "graph_axes", "points": 1, "detail": "…"}` tai
`{"text": "Perustelee, että …", "tag": "transfer", "points": 1, "detail": "…"}`. Osan `points` on kohtien summa
(`practice.py check` vaatii).

### 2.2 Uusi muoto

Ehdotus: **ei uutta kenttää**; kentät `key`, `text`, `tag`, `points`, `detail` säilyvät, ja muuttuu vain niiden sisältösääntö:

- `key`-kohdan teksti on lang-tiedoston `criteria.<key>`; se kirjoitetaan **havaittavaksi teoksi** (kohta 3.1).
- `text` (vapaa kohta) on **yksi havaittava teko** ensimmäisessä persoonassa menneessä ajassa: "Piirsin voimakuvion, jossa on
  kolme voimaa". Sen sisältö on tehtäväkohtainen ja sen voi tarkistaa pelkästä vastauspaperista.
- `detail` säilyy sellaisenaan: tehtäväkohtainen esimerkki siitä, miltä teko näyttää ("Paino, tukivoima ja liukukitka; ei
  eteenpäin vievää voimaa."). Sen ei tarvitse olla teko. Sitä ei kirjoiteta uusiksi (652 kohtaa) muuta kuin jos se sisältää
  arviointiverbin tai ristiriidan uuden tekstin kanssa.
- `points` on aina 1 kohdassa, jolla on rasti (kohta 2.3).
- Tehtävälle uusi lippu **`"rasti": true`** (väliaikainen, kohta 7): kun se on päällä, sivu piirtää valintaruudut ja
  `practice.py check` vaatii, että jokaisen kohdan `points` on 1 ja teksti läpäisee rastitarkistuksen (kohta 2.4). Lippu kytkee
  kurssin kerrallaan, joten sivulla ei ole sekaisin vanhoja ja uusia ohjeita. Kun FY1–FY8 on tehty, lippu ja vanha
  painikehaara poistetaan.

Vaihtoehto (päätös 2): uusi kenttä `observable` rasti-tekstille ja vanha `text` jäisi opettajan/katselmoijan kuvaukseksi.
Se kaksinkertaistaisi käännettävän tekstin (jokainen kohta kolmella kielellä kahdesti), joten sitä ei suositella.

Esimerkki, osa sellaisenaan vanhasta (FY1 `fy1-s1` b):

```json
{ "text": "Perustelee, miksi nopeus määritetään lattialla otetuista pisteistä ($t \\geq 0{,}4\\,\\text{s}$ tai $t \\geq 0{,}6\\,\\text{s}$): rampilla vauhti vasta kasvaa.", "tag": "transfer", "points": 1 }
```

ja rastina:

```json
{ "text": "Valitsin nopeuden määrittämiseen vain pisteet, joissa pallo on jo lattialla ($t \\geq 0{,}4\\,\\text{s}$ tai $t \\geq 0{,}6\\,\\text{s}$), ja kirjoitin syyksi, että rampilla vauhti vasta kasvaa.", "tag": "transfer", "points": 1 }
```

### 2.3 Kahden pisteen kohdat (98)

Rasti on kaikki tai ei mitään. Kolme tapaa: (A) jaetaan kahdeksi yhden pisteen rastiksi, joilla on eri teot (suositus);
(B) kahden pisteen rasti, joka antaa 2 tai 0 (osapisteet katoavat ja tehtävän pisteet muuttuisivat käytännössä); (C) kaksiportainen
rasti. Suositus A, koska se ainoana säilyttää sekä summan että jaon tehtävän tasolla. Jako tehdään kurssi-PR:ssä, ja kohtien
`points` summa pysyy samana (tarkistus: `practice.py check` ja uusi tarkistus, joka vertaa osan ja tehtävän pistesummaa
`main`in versioon). Esimerkki: FY1:n 22 kahden pisteen kohdasta tulee 44 rastia. Kun jaettavaa tekoa ei voi osoittaa kahdeksi
havaittavaksi teoksi, kohta jää kysymykseksi opettajalle kurssi-PR:ssä (ei arvata).

### 2.4 Rastitarkistus (`practice.py check`, uusi)

Deterministinen, ajetaan vain `rasti: true` -tehtäviin (ja varoituksena muille):

1. `points` = 1 jokaisella kohdalla.
2. Kohdan teksti (`text` tai avaimen teksti kielessä `fi`) alkaa ensimmäisen persoonan menneen ajan teko­verbillä
   sallittujen verbien listasta (piirsin, merkitsin, kirjoitin, laskin, sijoitin, nimesin, luin, valitsin, vertasin, annoin,
   pyöristin, ratkaisin, tarkistin, mittasin, rajasin, sovitin, mainitsin, …; lista on `competencies.json`:ssa tai
   `practice.py`:ssä).
3. Teksti ei sisällä arviointiverbin vartaloa (ymmärtä-, osaa-, tunnist-, perustel-, selittä-, päättel-, arvioi-, hallitse-,
   "ymmärrys") eikä sanaa "oikein/oikea" ilman että kohdassa on `detail`, joka sanoo mikä on oikein.
4. Pituus enintään noin 30 sanaa; yksi teko (ei "ja … ja … ja"); luku ja yksikkö LaTeXina (talon sääntö).
5. Käännöksissä (`en`, `fi-easy`) sama rakenne (kohtien määrä, pisteet, avaimet) kuin nykyinen tarkistus vaatii; teon sisältöä
   ei voi tarkistaa koneella, joten sen katselmoi pedagogiikkakatselmoija.

Testi "havaittava teko" on kirjoittajalle ja katselmoijalle: *voisiko toinen ihminen katsoa vastauspaperia ja sanoa, onko tämä
siinä?* Jos ei, kohta kirjoitetaan uusiksi tai jaetaan.

## 3. Uudet ja muuttuvat näkyvät tekstit (kolmella kielellä, hyväksyttäväksi)

### 3.1 Jaetut avaimet `criteria.*` (17 käytössä + `fbd_object`)

Ehdotetut uudet tekstit. Nykyiset tekstit ovat `lang/<kieli>.json` `criteria`. Jokainen on teko, jonka voi tarkistaa
vastauspaperista; tehtäväkohtainen sisältö tulee `detail`-kentästä kohdan perään.

| avain | fi | en | fi-easy |
|---|---|---|---|
| graph_axes | Merkitsin kuvaajan kummallekin akselille suureen ja yksikön ja valitsin tasavälisen asteikon. | I labelled both axes of the graph with the quantity and its unit and used an evenly spaced scale. | Kirjoitin kuvaajan kummallekin akselille suureen ja yksikön. Asteikon välit ovat yhtä pitkät. |
| graph_points | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan kohtaan. | I marked each measurement as its own point in the right place. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan paikkaan. |
| graph_fit | Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi. | I drew a straight line or curve that fits the points and did not join the points into a broken line. | Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi. |
| graph_read | Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta suoran pisteestä ja merkitsin pisteet kuvaajaan. | I read the slope or other quantity from the graph using two points on the line far apart, and marked those points on the graph. | Luin kulmakertoimen tai muun suureen kuvaajasta. Käytin kahta pistettä, jotka ovat suoralla kaukana toisistaan, ja merkitsin ne kuvaajaan. |
| equation | Kirjoitin lähtöyhtälön ja ratkaisin kysytyn suureen symbolein ennen lukuarvojen sijoittamista. | I wrote the starting equation and solved for the quantity asked in symbols before substituting any numbers. | Kirjoitin lähtöyhtälön. Ratkaisin kysytyn suureen kirjaimilla ennen kuin sijoitin lukuarvot. |
| calculation | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. | I substituted the values with their units and calculated the result. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| units_precision | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. | I wrote the unit in the answer and rounded the answer to the precision of the data. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| reasonableness | Tarkistin tuloksen järkevyyden vertaamalla sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. | I checked that the result is reasonable by comparing it with a familiar value or estimate, and wrote what I noticed. | Tarkistin, onko tulos järkevä. Vertasin sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| uncertainty | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina) ja sanoin, mistä se tulee. | I wrote a size for the uncertainty of the measurement (for example ± or a percentage) and said where it comes from. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina). Sanoin myös, mistä se tulee. |
| error_sources | Nimesin tärkeimmät virhelähteet ja kirjoitin jokaisesta, kumpaan suuntaan se muuttaa tulosta. | I named the main sources of error and wrote for each which way it shifts the result. | Nimesin tärkeimmät virhelähteet. Kirjoitin jokaisesta, suurentaako vai pienentääkö se tulosta. |
| assumptions | Kirjoitin ylös oletuksen ja sanoin, miten se vaikuttaa tulokseen. | I wrote down the assumption and said how it affects the result. | Kirjoitin ylös oletuksen. Sanoin myös, miten se vaikuttaa tulokseen. |
| conclusion | Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. | I wrote a conclusion that answers the question and names the data or calculation it rests on. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. |
| fbd_object | Nimesin kappaleen, jonka voimat piirsin, ja piirsin kuvioon vain siihen kohdistuvat voimat. | I named the object whose forces I drew and drew only the forces acting on it. | Nimesin kappaleen, jonka voimat piirsin. Kuviossa on vain tähän kappaleeseen vaikuttavat voimat. |
| fbd_forces | Piirsin jokaisen kappaleeseen kohdistuvan voiman enkä piirtänyt voimia, joita ei ole. | I drew every force acting on the object and did not draw forces that are not there. | Piirsin jokaisen kappaleeseen vaikuttavan voiman. En piirtänyt voimia, joita ei ole. |
| fbd_directions | Piirsin jokaisen voimanuolen sen voiman suuntaan. | I drew each force arrow in the direction of that force. | Piirsin jokaisen voimanuolen sen voiman suuntaan. |
| fbd_representation | Aloitin jokaisen voimanuolen kappaleesta oikeasta kohdasta ja nimesin jokaisen voiman omalla symbolilla. | I started each force arrow from the right point on the object and gave each force its own symbol. | Aloitin jokaisen voimanuolen kappaleesta oikeasta kohdasta. Annoin jokaiselle voimalle oman symbolin. |
| fbd_magnitudes | Piirsin nuolten pituudet suhteessa voimien suuruuksiin, kun suuruudet tiedetään, enkä piirtänyt komponentteja, nopeutta tai kiihtyvyyttä voimina. | I drew the arrow lengths in proportion to the sizes of the forces where the sizes are known, and did not draw components, velocity or acceleration as forces. | Piirsin nuolten pituudet voimien suuruuksien suhteessa, kun suuruudet tiedetään. En piirtänyt komponentteja, nopeutta tai kiihtyvyyttä voimiksi. |
| fbd_equations | Valitsin akselit ja positiivisen suunnan ja kirjoitin liikeyhtälön voimakuviosta etumerkkeineen. | I chose the axes and the positive direction and wrote the equation of motion from the free-body diagram, with its signs. | Valitsin akselit ja positiivisen suunnan. Kirjoitin liikeyhtälön voimakuviosta etumerkkeineen. |

Huomaa: tekstit ovat sisältöä (ei käyttöliittymätekstiä). Ne vaativat opettajan hyväksynnän (B), koska ne ovat kaikkien
kurssien kohtia ja `lang/` on jaettu tiedosto (juuren sääntö 3). Muutos ei sellaisenaan vanhenna katselmointeja, koska
`practice.content_hash` ei lue `lang/`-tiedostoja: katselmoinnit vanhenevat vasta, kun kurssin `tasks.json` muuttuu
(`rasti: true` ja jaetut kahden pisteen kohdat; kohta 7). B 247 (3) on tämän hyväksynyt.

### 3.2 Käyttöliittymätekstit (`lang/<kieli>.json`, `practice` ja `js`)

Mahdollisimman vähän (talon yleislinja 2026-11-14). Muutettavat ja uudet:

| avain | nyt | fi | en | fi-easy |
|---|---|---|---|---|
| `practice.rubric_lead` (muuttuu) | Vertaa ratkaisuasi mallivastaukseen ja valitse jokaisesta kohdasta pisteet, … | Rastita ne kohdat, jotka vastauksessasi ovat. Kohta on joko tehty tai ei. Myös muu fysikaalisesti oikea ratkaisutapa kelpaa. | Tick the items that are in your answer. An item is either done or not. Any other physically correct method is accepted too. | Rastita ne kohdat, jotka vastauksessasi ovat. Kohta on joko tehty tai ei tehty. Myös muu fysiikan kannalta oikea ratkaisutapa kelpaa. |
| `practice.own_rubric_lead` (muuttuu) | Valitse jokaisesta kohdasta pisteet, jotka raporttisi mielestäsi ansaitsee. | Rastita ne kohdat, jotka raportissasi ovat. | Tick the items that are in your report. | Rastita ne kohdat, jotka raportissasi ovat. |
| `js.locked_done` (muuttuu, kattaa myös paperin) | Avautuu, kun olet kirjoittanut oman ratkaisusi | Avautuu, kun olet tehnyt oman ratkaisusi | Opens once you have done your own solution | Avautuu, kun olet tehnyt oman ratkaisun |
| `practice.paper_done` (uusi, valintaruudun nimi lukon vieressä) | – | Olen tehnyt ratkaisun | I have done my solution | Olen tehnyt ratkaisun |

Poistuva: `js.rubric_partial` ("… N kohtaa arvioimatta"), koska kaksitilaisessa rastissa ei ole "arvioimatta"-tilaa (päätös 4).
Ennallaan: `js.rubric_start`, `js.rubric_total`, `practice.rubric_note`, `practice.rubric`, `practice.reveal`, `practice.points`,
`practice.also`, `practice.mistakes`. Valintaruudun nimi on kohdan teksti; ääneenlukijalle riittää sama nimi kuin nyt
(`criterion_points` on lisäksi käytettävissä, jos kohdan nimeäminen vaatii).

Tarkistus ennen käyttöönottoa: `js.locked_done` on käytössä myös `inquiry.js`:ssä selitystehtävien lukossa, joten muutos
lukee kaikilla sivuilla; jos opettaja haluaa pitää "kirjoittanut" selitystehtävillä, tehdään uusi avain `js.locked_paper`
vain Sovella- ja koekorteille (päätös 7).

## 4. Näkymän kulku vaihe vaiheelta

Nykyinen: kortin alla suljettu laatikko *Mallivastaus* (lukittu lukon kuvakkeella), joka avautuu, kun editoriin on kirjoitettu.
Sen sisällä: mallivastaus, *Hyväksytään myös*, *Yleisiä virheitä* ja *Pisteytys ja itsearviointi* (painikkeet 0…n).

Uusi (sama laatikko, sama paikka, ei uutta osaa):

1. **Tehtävä.** Opiskelija lukee tilanteen ja osat (a), (b), … pistemäärineen. Pisteytysohjetta ei näy. Laatikko *Mallivastaus*
   on lukossa; lukon vieressä on pieni valintaruutu *Olen tehnyt ratkaisun*.
2. **Vastaus.** Kaksi tapaa: (a) opiskelija kirjoittaa ratkaisun editoriin (`fl:written`, ennallaan) tai (b) tekee sen paperille ja
   rastittaa *Olen tehnyt ratkaisun* (luottamusehto, B 247 (4)). Kumpikin avaa lukon; mikään ei tallennu palvelimelle, ja
   rastitus on vain tässä selaimessa kuten kaikki muu (`palautus.js` ohittaa jo "Olen tehnyt ratkaisun" -rastit eikä niitä
   lasketa vastauksiksi).
3. **Lukko aukeaa.** Laatikko voidaan avata. Ensin näkyy *Pisteytys ja itsearviointi* ja vasta sen alla mallivastaus
   (päätös 5; sama sisältö, vaihdettu järjestys, ei uutta tekstiä).
4. **Rastitus.** Jokaisen osan alla on sen kohdat valintaruutuina: ruutu, kohdan teksti (teko), mahdollinen `detail`
   ("esimerkiksi…") ja pistechip (*1 p*). Opiskelija rastittaa ne teot, jotka hänen vastauksessaan ovat. Kohdan teksti on koko rivi
   napautuksen kohde. Tyhjä ruutu = kohta ei ole vastauksessa (0 p).
5. **Pisteet näkyvät heti.** Rivi *Itsearvioidut pisteet: 7 / 15* päivittyy jokaisella rastilla (`aria-live`). Ennen ensimmäistä
   rastia rivi on *Pisteytä oma vastauksesi · enintään 15 p* eikä "0 / 15" (työjono 33.4 -periaate säilyy siltä osin).
   Heikko osaaminen (kohta, jonka rasti puuttuu) avaa saman *Harjoittele lisää* -listan linkkeineen kuin nyt: kynnys on
   edelleen "kohdan pisteet enintään puolet" eli rastiton kohta.
6. **Vertailu.** Opiskelija lukee mallivastauksen, *Hyväksytään myös* ja *Yleisiä virheitä* ja voi muuttaa rastejaan. Rastit
   säilyvät selaimessa uudelleenlatauksen yli (sama `localStorage`-avain; tallennettu arvo 0 tai kohdan pisteet; aiemmin
   tallennettu osapistearvo ei ole rastia, joten ruutu jää tyhjäksi).
7. **Koe.** Esimerkkikokeessa sama kulku per tehtävä; kokeen kokonaispisteet (`.exam-total`) lasketaan kuten nyt `.rubric input:checked`
   -arvoista osan valintasäännön mukaan. Koekortit saavat lukon ja valintaruudun (nyt ohje avautuu heti; päätös 6).
8. **360 px.** Kohta on yksi sarake: ruutu (vähintään 40 × 40 px kosketuskohde), teksti rivittyy oikealle, pistechip omalle
   rivilleen tai tekstin perään; ei vaakavieritystä, ei kuvakkeita pelkkänä merkkinä. `check_layout.py` (leveydet 360, 390,
   640, 768, 1024, 1280, 1440, 1920) ajaa jo ohjeen auki; testit laajennetaan rastiruutuihin (kohta 7). Vanha rivi
   0…n-painikkeineen vei 40 px per vaihtoehto, joten rasti on kapealla ruudulla tiiviimpi.
9. **Ei-pisteytettävä**: monivalintaosat pisteytetään sivulla itse kuten nyt; FY9-yksiköiden ohjeet ja valmentajan loki
   toimivat ilman muutosta (kohta 6).

Tilat: lukossa → auki, ei rastia → osittain rastitettu → kaikki rastit. Jokainen rasti lähettää nykyisen `fl:rubric`-tapahtuman
(`detail.got`, `max`, `crit` arvoina 0/kohdan pisteet, `complete`). `complete` tarkoittaa nyt "ainakin yksi rasti" (päätös 4);
ennen sitä valmentajan lokiin ei kirjata mitään.

## 5. Kolme pisteytysohjetta kolmelta kurssilta: vanha ja rasti rinnakkain

Pistemäärät ovat ennallaan jokaisessa osassa. `detail` on esitetty kohdan perässä kursiivilla ja säilyy sellaisenaan.

### 5.1 FY1, `fy1-s1` Vierivä pallo videolla, osa b (3 p; laskuosa, kuvaajasta luettu nopeus)

| nyt | rastina |
|---|---|
| (transfer) Perustelee, miksi nopeus määritetään lattialla otetuista pisteistä ($t \geq 0{,}4\,\text{s}$ tai $t \geq 0{,}6\,\text{s}$): rampilla vauhti vasta kasvaa. · 1 p | ☐ Valitsin nopeuden määrittämiseen vain pisteet, joissa pallo on jo lattialla ($t \geq 0{,}4\,\text{s}$ tai $t \geq 0{,}6\,\text{s}$), ja kirjoitin syyksi, että rampilla vauhti vasta kasvaa. · 1 p |
| (`graph_read`) Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. · 1 p | ☐ Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta suoran pisteestä ja merkitsin pisteet kuvaajaan. · 1 p |
| (`units_precision`) Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *$v \approx 0{,}80\,\text{m/s}$* · 1 p | ☐ Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *$v \approx 0{,}80\,\text{m/s}$* · 1 p |

### 5.2 FY4, `fy4-s1` Suksivoiteiden vertailu, osat b (voimakuvio, 3 p) ja d (epävarmuus, 3 p)

| nyt | rastina |
|---|---|
| (`fbd_forces`) Kaikki kappaleeseen vaikuttavat voimat ovat mukana, eikä kuviossa ole keksittyjä voimia. *Paino, rinteen tukivoima ja liukukitka; ei eteenpäin vievää voimaa.* · 1 p | ☐ Piirsin jokaisen kappaleeseen kohdistuvan voiman enkä piirtänyt voimia, joita ei ole. *Paino, rinteen tukivoima ja liukukitka; ei eteenpäin vievää voimaa.* · 1 p |
| (`fbd_directions`) Jokainen voima osoittaa fysikaalisesti oikeaan suuntaan. *Paino suoraan alas, tukivoima kohtisuoraan rinteestä ulos ja kitka rinnettä ylös.* · 1 p | ☐ Piirsin jokaisen voimanuolen sen voiman suuntaan. *Paino suoraan alas, tukivoima kohtisuoraan rinteestä ulos ja kitka rinnettä ylös.* · 1 p |
| (`fbd_representation`) Voimanuolet lähtevät kappaleesta järkevästä kohdasta, ja jokaisella voimalla on oma yksiselitteinen nimi. *Hiihtäjä on rinteen suuntainen suorakulmio; …* · 1 p | ☐ Aloitin jokaisen voimanuolen kappaleesta oikeasta kohdasta ja nimesin jokaisen voiman omalla symbolilla. *Hiihtäjä on rinteen suuntainen suorakulmio; …* · 1 p |
| (`uncertainty`) Mittauksen epävarmuus on arvioitu. *Esimerkiksi kulmakertoimen lukemisen epävarmuus $\pm 0{,}02\,\text{m/s}^2$ …* · 1 p | ☐ Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina) ja sanoin, mistä se tulee. *Esimerkiksi kulmakertoimen lukemisen epävarmuus $\pm 0{,}02\,\text{m/s}^2$ …* · 1 p |
| (`error_sources`) Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *Ilmanvastus pienentää kiihtyvyyttä, …* · 1 p | ☐ Nimesin tärkeimmät virhelähteet ja kirjoitin jokaisesta, kumpaan suuntaan se muuttaa tulosta. *Ilmanvastus pienentää kiihtyvyyttä, …* · 1 p |
| (`conclusion`) Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *Ero on epävarmuutta suurempi, joten voide A liukuu paremmin; …* · 1 p | ☐ Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *Ero on epävarmuutta suurempi, joten voide A liukuu paremmin; …* · 1 p |

### 5.3 FY8, `fy8-s1` Revontulet, osa c (4 p; selitys, vapaat tekstikohdat)

| nyt | rastina |
|---|---|
| (concept) Selittää, että atomin energia voi olla vain tiettyjä arvoja, joten fotonin energia ja siksi aallonpituus on aina jonkin kahden tason erotuksen mukainen, ja spektrissä on vain näitä viivoja. · 1 p | ☐ Kirjoitin, että atomin energia voi olla vain tiettyjä arvoja, joten fotonin energia on aina kahden tason erotus ja spektrissä on vain tiettyjä viivoja. · 1 p |
| (concept) Selittää, että tiheässä ilmassa viritetty atomi törmää toiseen hiukkaseen paljon useammin kuin kerran $110\,\text{s}$:ssa, ja törmäys purkaa viritystilan, jolloin energia siirtyy toiselle hiukkaselle eikä fotonia synny. · 1 p | ☐ Kirjoitin, että tiheässä ilmassa viritetty atomi törmää ennen kuin ehtii säteillä ($110\,\text{s}$:ssa moneen kertaan), ja että törmäys purkaa viritystilan ilman fotonia. · 1 p |
| (concept) Selittää, että ylemmän tason $0{,}7\,\text{s}$:n elinaika on niin lyhyt, että moni atomi ehtii lähettää vihreän fotonin ennen törmäystä myös tiheämmässä ilmassa. · 1 p | ☐ Vertasin ylemmän tason elinaikaa ($0{,}7\,\text{s}$) törmäysten väliseen aikaan ja kirjoitin, että vihreä fotoni ehtii lähteä ennen törmäystä. · 1 p |
| (`conclusion`) Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *Punainen valo vaatii harvan ilman, jossa törmäyksiä on vähän: …* · 1 p | ☐ Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *Punainen valo vaatii harvan ilman, jossa törmäyksiä on vähän: …* · 1 p |

Esimerkeistä näkyy kaksi sääntöä: (1) arviointiverbi (*selittää*, *perustelee*) vaihtuu kirjoitettuun väitteeseen tai tehtyyn
vertailuun, jonka sisältö on kohdassa itsessään, joten toinen ihminen voi tarkistaa sen vastauspaperista; (2) teon sisältö
(luvut, ehdot) pysyy kohdassa, ei mene `detail`-kenttään, koska se on tehtäväkohtainen. Esimerkkejä ei ole kirjoitettu
`tasks.json`:iin; ne ovat opettajan luettavaksi, ennen kuin FY1:n pilotti alkaa.

## 6. Vaihtoehtoiset ratkaisutavat (`### Hyväksytään myös`)

Nykyinen sääntö (`practice.py`, `solutions.md`): kohta `### Hyväksytään myös` on osan mallivastauksen perässä ja sivu
näyttää sen otsikolla *Hyväksytään myös*. Pisteytysohje sanoo jo "myös muu fysikaalisesti oikea ratkaisutapa kelpaa".

Rastilla riski on se, että kohdan teko on kirjoitettu yhden tavan mukaan ("Käytin liikemäärän säilymistä"). Säännöt:

1. **Rastin teko on menetelmäneutraali.** "Ratkaisin kysytyn suureen symbolein ennen sijoitusta" sopii jokaiseen tapaan;
   "Kirjoitin Newtonin II lain" ei. Jos tehtävä sallii kaksi tapaa, teko kirjoitetaan siitä, mitä kummassakin on yhteistä,
   ja `detail` antaa kummankin esimerkin ("tai: …").
2. **`### Hyväksytään myös` pysyy ennallaan** (mallivastauksen perässä, ei uutta tekstiä), mutta jokainen sen kohta nimeää
   kohdan, jonka rastin se täyttää: "Täyttää rastin *Luin kulmakertoimen …*, kun …". Kurssi-PR:ssä kirjoittaja tarkistaa, että
   jokaista vaihtoehtoa vastaa vähintään yksi rasti, ja science-katselmoija kysyy sen jokaisesta tehtävästä
   (katselmointipaketin tarkistuslista saa uuden rivin).
3. **Rasti, jota vaihtoehtoinen tapa ei täytä**, on kirjoitettava uudelleen tai jaettava kahteen (ehdollinen kohta, jossa
   `detail` kertoo vaihtoehdon). Kohtaa ei jätetä sellaiseksi, että vaihtoehtoisen tavan käyttäjä menettää pisteen
   väistämättä.
4. Vaihtoehto B (päätös 11): `alt`-kenttä kohtaan itseensä, joka näkyisi rastin alla. Ei suositella nyt, koska se lisää
   rakenteen kaikkiin 1 160 kohtaan eikä tarvita ennen kuin FY1:n pilotti näyttää, että sääntö 2 ei riitä.

## 7. Toteutus PR:iin jaettuna

Rastit eivät muuta sivun rakennetta eivätkä vanhenna mitään ennen kuin kurssin `tasks.json` muuttuu. Jaetut PR:t kulkevat yksin
ja ensin (juuren sääntö 3 ja 4); kurssit omina PR:inään, FY1 pilottina; jokainen kurssi-PR on luonnos, jota koordinaattori ei
yhdistä ilman opettajan hyväksyntää.

| PR | sisältö | tiedostot | tarkistukset |
|---|---|---|---|
| 1 jaettu | rasti-komponentti, `"rasti": true` -lippu (ei vielä käytössä missään tehtävässä), luottamusrasti paperivastaukselle (Sovella ja koe), kokeen kortit lukkoon, uudet UI-tekstit (kohta 3.2) kolmella kielellä, `rubric_partial` pois | `templates/selfassess.js`, `templates/lesson.js` (osa 8), `templates/site.css`, `scripts/practice.py` (`rubric_html`, `render_exam`, `_card`), `lang/*.json` | `test_itsearviointi.py` (rasti, näppäimistö, 360/1280, fi/en/fi-easy), `test_practice.py`, `test_koetila.py`, `test_valmentaja_log.py`, `test_valmentaja_steps.py`, `test_writepad.py`, `check_layout.py` kaikilla leveyksillä auki; `ci_scope.py`: jaettu → koko ajo |
| 2 jaettu | 17 (+1) jaettua avainta uudeksi tekstiksi (kohta 3.1), rastitarkistus `practice.py check`:iin, NOTES §9 ja §11: kirjoitusohje ja "havaittava teko" -testi, README "Sovella itsenäisesti" | `lang/fi.json`, `en.json`, `fi-easy.json`, `scripts/practice.py`, `NOTES.md`, `README.md` | `practice.py check` kaikilla kursseilla ja FY9-yksiköillä, `test_practice.py`, `check_i18n.py`, `test_notation.py`; ei vanhenna katselmointeja (lang ei ole hashissa); odottaa opettajan hyväksyntää kohtaan 3.1 |
| 3 FY1 pilotti | FY1 Sovella (3 tehtävää) ja koe (7): 119 kohtaa, 59 vapaata, 22 kahden pisteen kohtaa jaetaan; `rasti: true`; en ja fi-easy | `content/{fi,en,fi-easy}/FY1/sovella|koe/tasks.json`, `solutions.md` (vain *Hyväksytään myös* -yhdistäminen) | `practice.py check FY1` ja `FY1-koe`, `coverage.py FY1 --gate`, `check_layout.py` 360 px ratkaisut auki; kolme katselmointia kummallekin (Sovella ja koe) |
| 4–10 FY2…FY8 | sama kuin 3 per kurssi (FY2 122/56/12/10, FY3 135/59/20/10, FY4 140/40/14/9, FY5 156/50/16/8, FY6 148/50/23/12, FY7 168/49/37/15, FY8 172/48/32/12: kohtia/vapaata/verbi/kahden pisteen) | kuten 3 | kuten 3 |
| 11 siivous | `rasti`-lippu, vanha painikehaara, `rubric_partial` ja vanhat tekstit pois; testit yksinkertaistuvat; README/NOTES | `templates/`, `scripts/practice.py`, `lang/` | koko CI |
| 12 FY9 (vain opettajan sanalla) | 14 yksikköä: 474 vapaata tekstikohtaa, jaetut avaimet jo uusia | `content/*/units/fy9-*/sovella/tasks.json` | kuten 3 |

Työjärjestys: PR 1 ja 2 ennen kaikkea muuta; 2 voi olla luonnoksena samaan aikaan kuin 1 (eri tiedostot), mutta yhdistetään
1 → 2. FY1 (PR 3) odottaa 1 ja 2 yhdistämistä ja opettajan luettavaksi jäävän pilotin; FY2–FY8 saavat kulkea rinnakkain eri
kursseilla (juuren sääntö 3: enintään viisi työntekijää).

Katselmointien vanheneminen: `content_hash` kattaa `tasks.json`:in ja `solutions.md`:n, joten jokaisen kurssin Sovella- ja
koe-katselmoinnit (science, pedagogy, visual, kullakin kielellä) vanhenevat PR:ssä 3–10; B 247 (3) on hyväksynyt tämän. Mitä
katselmoidaan: science-katselmoija vain teot, joiden sisältö sisältää lukuja, yksiköitä tai ehtoja (ei uusia mallivastauksia);
pedagogy-katselmoija jokaisen kohdan tekotestin ja vaihtoehtoisten tapojen yhdistämisen; visual-katselmoija rasti-rivit 360 px:llä
(`reviews.py scope` päättää delta/full). Jaettujen avainten tekstit katselmoidaan kerran PR 2:ssa (ei kurssi kohtaan); kurssi-PR:t
lukevat ne vain osana sivua. Kustannus mitataan FY1:n pilotissa; mallireititys ja budjetit pysyvät `.claude/commands/practice.md`:n ja `lesson.md`:n mukaisina.

## 8. Riskit

1. **Yliarviointi.** Kaksitilainen rasti, ei osapisteitä ja mallivastaus lähellä saavat opiskelijan rastittamaan sen, mikä on
   "melkein" tehty. Toimenpiteet: kohta on havaittava teko (kohta 2.4), `detail` näyttää mitä rastitettava näyttää, rasti ennen
   mallivastausta (päätös 5), nykyinen `rubric_note` ("oma arvio, ei arvosana") säilyy, FY9-valmentaja painottaa jo itsearvioidun
   pisteytyksen 0,6:lla. Seuranta: pilotissa opettaja vertaa muutamaa oppilastyötä (ei datan keruuta, vain opettajan oma otanta).
2. **Aliarviointi / osapisteiden menetys.** Rastit eivät anna "melkein" -pistettä, joten tehtävän summa voi laskea, vaikka
   sama vastaus saisi nykyisellä ohjeella osapisteen. Se on päätetty (B 247 (1)); jaetut kahden pisteen kohdat (päätös 3)
   pitävät jaon hienompana.
3. **Ei-rastia ei voi erottaa nollasta.** Kaksitilainen valintaruutu poistaa "arvioimatta"-tilan (työjono 33.4). Seuraus:
   valmentajan loki kirjaa itsearvion vasta ensimmäisestä rastista (`complete` = ≥ 1 rasti); opiskelija, joka ei rastita mitään,
   ei jätä jälkeä. Toinen vaihtoehto on Kyllä/Ei-parit (päätös 4).
4. **Paperiehto on luottamuspohjainen.** Se on B 247 (4):n päätös; ei tarkisteta. Lukon vieressä oleva rasti vain avaa laatikon,
   eikä se välitä tietoa mihinkään (ei palvelinta, ei opiskelijatietojen keruuta).
5. **Kahden pisteen jako ei ole aina mahdollinen.** Jos teon ei voi jakaa kahdeksi havaittavaksi teoksi, kurssi-PR kysyy
   opettajalta (kohta 2.3).
6. **Jaettujen avainten sanamuoto.** 749 kohtaa saa uuden tekstin kerralla; yhden avaimen virhe leviää kaikkiin kursseihin.
   Siksi tekstit hyväksytään erikseen ennen PR 2:ta (kohta 3.1) ja ajetaan `test_practice.py`-ajo kaikille kursseille.
7. **Vanha tallennus.** Selaimen tallentamat vanhat osapisteet (arvo 1/2 kohdassa 2 p) eivät kuulu rastiin; ruutu jää tyhjäksi.
   Seuraus on pienempi kuin riski näyttää väärä rasti.
8. **Kokeen luku­kon uutuus.** Kokeen kortit ovat nyt auki-ohjeella; lukko ja rasti muuttaa tilannetta, jossa opiskelija aukaisi
   ohjeen ennen vastaamista. Se on tarkoitettu, mutta näkyy opiskelijoille muutoksena (päätös 6).
9. **FY9-yksiköt käyttävät samoja jaettuja avaimia** ja siksi saavat uuden tekstin heti PR 2:sta, vaikka niiden painikkeet ovat
   vielä vanhat, kunnes PR 12 tulee. Vanha kohta "Piirsin …" painikkeilla (0/1) on luettavissa, mutta lukijalle outo; vaihtoehto
   on tehdä FY9 samassa jonossa (päätös 8).
10. **Koetila** (`templates/koetila.js`) poistaa ja lukitsee `.rubric input` -kentät kokeen ajaksi ja laskee `input:checked`-
    arvoja; valintaruutu toimii niin kuin radio, mutta testi `test_koetila.py` ajetaan joka tapauksessa PR 1:ssä.

## 9. Kaikki uudet näkyvät tekstit: koonti hyväksyttäväksi

Ei muuta uutta tekstiä kuin kohdissa 3.1 ja 3.2 (17 + 1 avainta ja neljä käyttöliittymätekstiä). Tehtäväkohtaiset tekstit
(vapaat kohdat, 411 kpl) ovat sisältöä, ja ne tulevat kurssi-PR:ssä katselmoitavina; kohdan 5 esimerkit ovat luettavaksi.
Hyväksyntä B:llä: jaetut avaimet (3.1) ja UI-tekstit (3.2) yhtenä kirjauksena; esimerkit (5) erillisenä.

## 10. Päätettävät asiat (numeroituna; suositus ensin)

1. **Rastitekstin muoto.** A (suositus): ensimmäinen persoona, menneessä: "Piirsin voimakuvion, jossa on kolme voimaa"
   (opettajan oma esimerkki). B: "Vastauksessa on …" (persoonaton, toimii kaikilla kielillä ja ikäryhmillä). C: nykyinen
   kolmas persoona ("Piirtää …"). Perustelu: A on ainoa, jossa opiskelija tunnistaa tehneensä teon; B kuulostaa raportilta.
2. **Kenttä.** A (suositus): ei uutta kenttää, `text` saa uuden sisältösäännön. B: uusi `observable` ja vanha `text` pysyy
   kuvauksena (kaksinkertainen käännettävä).
3. **Kahden pisteen kohdat (98).** A (suositus): jaetaan kahdeksi yhden pisteen rastiksi. B: kahden pisteen rasti (2 tai 0).
   C: kaksiportainen rasti.
4. **Ei-rasti vs. nolla ja valmentajan loki.** A (suositus): kaksitilainen valintaruutu; pisteet näkyvät ensimmäisestä rastista;
   loki ensimmäisestä rastista. B: jokaiselle kohdalle Kyllä/Ei -pari (säilyttää työjono 33.4:n; kaksi napautusta per kohta,
   kaksi kertaa enemmän tilaa 360 px:llä).
5. **Järjestys laatikossa.** A: ohje mallivastauksen jälkeen (nyt). B (suositus): *Pisteytys ja itsearviointi* ensin ja
   mallivastaus sen alla, jotta opiskelija rastittaa oman vastauksensa eikä mallin kirjoitusasua.
6. **Kokeen kortit.** A (suositus): kokeen korteille sama lukko ja luottamusrasti kuin Sovellalle (nyt ohje avautuu heti).
   B: kokeet jäävät auki.
7. **Luottamusrasti ja lukon teksti.** A (suositus): rasti *Olen tehnyt ratkaisun* kaikille Sovella- ja koekorteille lukon
   vieressä ja `js.locked_done` muutetaan "tehnyt"-muotoon (kaikilla sivuilla, mukaan lukien selitystehtävät). B: uusi
   avain `js.locked_paper` vain Sovella- ja koekorteille ja `locked_done` ennalleen. Muistutus: rasti poistettiin 2026-11-06;
   tämä on B 247 (4):n mukainen paluu vain paperivastaukselle.
8. **FY9-yksiköt.** A (suositus): jaetut avaimet muuttuvat kaikille, FY9:n vapaat 474 kohtaa ja rastiin siirto vasta opettajan
   erillisellä sanalla (PR 12). B: FY9 samaan jonoon heti FY8:n perään.
9. **Kuka katselmoi rastitekstit.** A (suositus): normaali kolmen katselmoijan portti kurssi kohtia; opettaja lukee FY1:n pilotin
   ja jaetut avaimet (PR 2) ennen kuin FY2–FY8 aloitetaan. B: opettaja lukee kaikki ennen yhdistämistä (hidas).
10. **Rastitarkistuksen kovuus.** A (suositus): virhe vain `rasti: true` -tehtävälle, varoitus muille. B: virhe kaikille jo PR 2:ssa
    (rikkoisi kaikki kurssit, kunnes ne on tehty).
11. **Vaihtoehtoisen tavan merkintä.** A (suositus): `### Hyväksytään myös` nimeää rastin (kohta 6). B: `alt`-kenttä kohtaan.

## 11. Valmis työjonokohta (`docs/tyojono.md`:n muodossa; ei lisätty jonoon tässä PR:ssä)

```markdown
## 50. Itsearviointi rastein (opettaja 2026-12-05, B 247; suunnitelma `docs/audits/2026-12-05-itsearviointi-rastein-suunnitelma.md`)
Pisteytysohjeen kohdat rastitetaan: yksi valintaruutu per kohta (kaikki tai ei mitään), ohje avautuu vasta kun opiskelija on tehnyt ratkaisunsa
(editori tai paperi, luottamusehto *Olen tehnyt ratkaisun*, B 247 (4)); pisteiden summa ja jako eivät muutu. Kohta on havaittava teko ("piirsin voimakuvion, jossa on
kolme voimaa"), ei arvio. Päätökset ja tekstit hyväksyttävä B:llä ennen PR 2:ta ja kurssi-PR:iä (suunnitelman kohdat 3, 5 ja 10).
50.1 Jaettu, yksin, ensin: rasti-komponentti, `"rasti": true`, luottamusrasti ja kokeen kortit lukkoon (`selfassess.js`, `lesson.js`, `practice.py`, `site.css`, `lang/`). Testit: `test_itsearviointi`, `test_practice`, `test_koetila`, `test_valmentaja_*`, `check_layout.py`.
50.2 Jaettu, yksin, 50.1:n jälkeen: 17 (+1) jaettua avainta uudeksi tekstiksi kolmella kielellä, rastitarkistus `practice.py check`:iin, NOTES §9 ja §11.
50.3 FY1 pilotti (Sovella 3 + koe 7; 119 kohtaa, 59 vapaata, 22 kahden pisteen kohtaa): `rasti: true`, en ja fi-easy, `### Hyväksytään myös` -yhdistäminen.
50.4–50.10 FY2…FY8 samoin, kurssi kerrallaan, eri kurssit saavat kulkea rinnakkain; jokaisen kurssin Sovella- ja koe-katselmoinnit vanhenevat (hyväksytty).
50.11 Siivous: `rasti`-lippu, vanha painikehaara ja `rubric_partial` pois.
50.12 FY9-yksiköt (vain opettajan erillisellä sanalla).
```
