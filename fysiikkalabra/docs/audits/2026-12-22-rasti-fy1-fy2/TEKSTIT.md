# Itsearviointi rastein, FY1 ja FY2: tekstiehdotus (työjono 50.3 ja 50.4, vaihe 1)

Pelkkä ehdotus opettajalle. Mitään sisältöä, sivua tai jaettua tiedostoa ei ole muutettu. Perusta: suunnitelma
[`../2026-12-05-itsearviointi-rastein-suunnitelma.md`](../2026-12-05-itsearviointi-rastein-suunnitelma.md) sekä B 247 ja B 253
(`docs/hyvaksynnat.md`). Lähtötekstit: `main` 2026-12-22 (commit 3af5b7bc). #1519 ja #1767 eivät muuta FY1:n eivätkä FY2:n
`sovella`- tai `koe`-tehtävätiedostoja.

## Luettava tästä

- **Säännöt:** yksi rasti = yksi teko, jonka opiskelija voi todeta omasta ratkaisustaan; minä-muoto menneessä; jokainen rasti 1 p;
  jokaisen osan ja tehtävän pistesumma on sama kuin nyt (tarkistettu koneellisesti).
- **Määrät:** FY1 119 kohtaa → 141 rastia (22 kahden pisteen kohtaa jaetaan), FY2 122 → 132 (10 jaetaan).
  Monivalintatehtäviin (fy1-k1, fy2-k1) ei tule muutoksia.
- **Jaetut avaimet** (12 käytössä FY1:ssä ja FY2:ssa) tekee 50.2 suunnitelman kohdan 3.1 sanamuodolla; taulukko alla. Sitä haaraa ei
  ollut vielä julkaistu, kun tämä kirjoitettiin. Kohdista, joiden avain ja `detail` säilyvät sellaisinaan, näkyy vain yksi rivi.
  **Poikkeukset:** `error_sources` (satunnaisella virheellä ei ole suuntaa), `graph_read` (pisteet saa myös kirjoittaa) ja `assumptions` (myös miksi) poikkeavat kohdasta 3.1 ja odottavat opettajaa.
- **`detail`** säilyy, ellei siinä ole arviointiverbiä tai ellei jako siirrä sen sisältöä toiselle rastille.
- **Ei tässä:** käyttöliittymätekstit (suunnitelman kohta 3.2) ja `### Hyväksytään myös` -rivien nimeäminen rasteihin (B 253 (11);
  tehdään kurssi-PR:ssä).

## Jaot, jotka kannattaa katsoa erikseen

Jokaisessa kahden pisteen kohdassa summa säilyy, joten yksikään ei vaadi pisteytyksen muutosta laskennallisesti. Seuraavissa
jälkimmäinen rasti vaatii kuitenkin jotain, mitä nykyinen ohje ei sano erikseen, tai on lähellä viereistä kohtaa. Jos ehdotettua
rastia ei hyväksytä, jako ei onnistu ilman pisteytyksen muutosta.

| kohta | ongelma | suositus |
|---|---|---|
| fy1-k7 b, `graph_points` 2 p | Viiden pisteen merkintä on yksi teko. | Hyväksy toiseksi rastiksi origon näkyminen: sama osa kysyy, kulkeeko suora origon kautta. |
| fy1-k4 b, `uncertainty` 2 p | Nykyinen `detail` kuvaa vain vaihteluvälin puolikkaan. | Hyväksy toiseksi rastiksi "jätin tuloksen $16{,}8\,\text{s}$ pois": se soveltaa a-kohdan päätelmää. |
| fy1-k2 b, `graph_read` 2 p | Toinen rasti (pisteiden koordinaatit näkyviin) on osin sama kuin avaimen uusi teksti ("kirjoitin tai merkitsin pisteet") ja lähellä `calculation`-kohtaa. | Hyväksy: toinen rasti vaatii koordinaatit yksiköineen; pelkkä merkintä kuvaajaan riittää vain ensimmäiseen. |
| fy1-k2 a, `graph_fit` 2 p; fy1-k7 b, `graph_fit` 2 p | Toinen rasti tarkentaa samaa suoraa (kulkee pisteiden keskeltä). | Hyväksy: ehto on jo nykyisessä `detail`-tekstissä. |
| fy1-k3 b, `equation` 2 p | Symbolinen ratkaiseminen alkaa paikkojen merkitsemisestä yhtä suuriksi, jonka b2 pisteyttää. | Hyväksy: b1:n toinen rasti koskee ratkaisemista ennen sijoitusta. |
| fy2-k3 d1, `concept` 2 p | Toiseen rastiin siirtyi d2:n nykyisestä tekstistä ehto "lisää hiilidioksidia pysyvästi". | Hyväksy: summa säilyy, ja ehto kuuluu öljyn hiilen alkuperään. |

## Avoimet kysymykset

1. **Puutteen "aiheellisuus" (fy1-s2 a).** Nykyinen kohta vaatii aiheellisen puutteen, mutta rastissa opiskelija toteaa vain, että
   nimesi puutteen ja sen haitan. Suositus: hyväksy näin; mallivastaus ja `Hyväksytään myös` näkyvät samassa laatikossa, ja rastin
   saa poistaa vertailun jälkeen.
2. **Oma raportti (fy1-s3).** "Perusteltu ennuste" ja "laskettu oikein" on kirjoitettu teoiksi (kerroin, mihin ennuste perustuu;
   laskin tuloksen). Oikeellisuutta opiskelija ei voi omasta raportistaan todeta. Suositus: hyväksy.
3. **Lukuarvot rastin tekstissä** (esim. fy1-s2 b, fy1-k3 c): rasti näkyy ennen mallivastausta (B 253 (5)) ja paljastaa
   vastauksen, kuten nykyinen ohjekin. Suositus: pidä luvut, koska ilman niitä opiskelija ei voi todeta tulostaan.
4. **Verbilista.** Ehdotuksen alkuverbit ovat: aloitin, annoin, ehdotin, erotin, jaoin, jätin, kirjoitin, käytin, laskin, luin, merkitsin,
   muunsin, nimesin, näytin, otin, piirsin, pyöristin, rajasin, ratkaisin, sijoitin, sovitin, tarkistin, valitsin, vertasin. Suositus: 50.2:n
   rastitarkistuksen listaan otetaan ainakin nämä.

## Jaetut avaimet (nykyinen → ehdotus, suunnitelman kohta 3.1; `error_sources`, `graph_read` ja `assumptions` poikkeavat siitä ja odottavat opettajaa)

| avain (kohtia FY1+FY2) | kieli | nykyinen | ehdotus |
|---|---|---|---|
| `graph_axes` (7) | fi | Akseleilla ovat oikeat suureet ja yksiköt, ja asteikot ovat tasavälisiä. | Merkitsin kuvaajan kummallekin akselille suureen ja yksikön ja valitsin tasavälisen asteikon. |
| `graph_axes` (7) | en | The axes show the correct quantities and units, and the scales are evenly spaced. | I labelled both axes of the graph with the quantity and its unit and used an evenly spaced scale. |
| `graph_axes` (7) | fi-easy | Akseleilla ovat oikeat suureet ja yksiköt, ja asteikot ovat tasavälisiä. | Kirjoitin kuvaajan kummallekin akselille suureen ja yksikön. Asteikon välit ovat yhtä pitkät. |
| `graph_points` (4) | fi | Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan kohtaan. |
| `graph_points` (4) | en | Each measurement is marked as a separate point in the right place. | I marked each measurement as its own point in the right place. |
| `graph_points` (4) | fi-easy | Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan paikkaan. |
| `graph_fit` (5) | fi | Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. | Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi. |
| `graph_fit` (5) | en | The model is fitted to the points it suits, and the points have not been joined into a broken line. | I drew a straight line or curve that fits the points and did not join the points into a broken line. |
| `graph_fit` (5) | fi-easy | Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. | Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi. |
| `graph_read` (4) | fi | Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. | Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta suoran pisteestä ja kirjoitin tai merkitsin pisteet näkyviin. |
| `graph_read` (4) | en | The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. | I read the slope or other quantity from the graph using two points on the line far apart, and wrote down or marked those points. |
| `graph_read` (4) | fi-easy | Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. | Luin kulmakertoimen tai muun suureen kuvaajasta. Käytin kahta pistettä, jotka ovat suoralla kaukana toisistaan. Kirjoitin tai merkitsin pisteet näkyviin. |
| `units_precision` (28) | fi | Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| `units_precision` (28) | en | The answer has the correct unit and a precision that matches the given data. | I wrote the unit in the answer and rounded the answer to the precision of the data. |
| `units_precision` (28) | fi-easy | Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| `uncertainty` (6) | fi | Mittauksen epävarmuus on arvioitu. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina) ja sanoin, mistä se tulee. |
| `uncertainty` (6) | en | The uncertainty of the measurement has been estimated. | I wrote a size for the uncertainty of the measurement (for example ± or a percentage) and said where it comes from. |
| `uncertainty` (6) | fi-easy | Mittauksen epävarmuus on arvioitu. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina). Sanoin myös, mistä se tulee. |
| `conclusion` (13) | fi | Johtopäätös vastaa kysymykseen ja perustuu aineistoon. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. |
| `conclusion` (13) | en | The conclusion answers the question and is based on the data. | I wrote a conclusion that answers the question and names the data or calculation it rests on. |
| `conclusion` (13) | fi-easy | Johtopäätös vastaa kysymykseen ja perustuu aineistoon. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. |
| `error_sources` (1) | fi | Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. | Nimesin tärkeimmät virhelähteet ja kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa. |
| `error_sources` (1) | en | The main sources of error are named, and it is explained how they affect the result. | I named the main sources of error and wrote for each whether it raises or lowers the result or adds scatter. |
| `error_sources` (1) | fi-easy | Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. | Nimesin tärkeimmät virhelähteet. Kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa. |
| `calculation` (26) | fi | Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| `calculation` (26) | en | The numerical values are substituted with their units, and the calculation is correct. | I substituted the values with their units and calculated the result. |
| `calculation` (26) | fi-easy | Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| `equation` (19) | fi | Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. | Kirjoitin lähtöyhtälön ja ratkaisin kysytyn suureen symbolein ennen lukuarvojen sijoittamista. |
| `equation` (19) | en | The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. | I wrote the starting equation and solved for the quantity asked in symbols before substituting any numbers. |
| `equation` (19) | fi-easy | Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. | Kirjoitin lähtöyhtälön. Ratkaisin kysytyn suureen kirjaimilla ennen kuin sijoitin lukuarvot. |
| `reasonableness` (9) | fi | Tuloksen järkevyys on arvioitu. | Tarkistin tuloksen järkevyyden vertaamalla sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| `reasonableness` (9) | en | The reasonableness of the result has been assessed. | I checked that the result is reasonable by comparing it with a familiar value or estimate, and wrote what I noticed. |
| `reasonableness` (9) | fi-easy | Tuloksen järkevyys on arvioitu. | Tarkistin, onko tulos järkevä. Vertasin sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| `assumptions` (4) | fi | Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. | Kirjoitin oletuksen sekä sen, miten ja miksi se vaikuttaa tulokseen. |
| `assumptions` (4) | en | The assumption is named, and its effect on the result is justified. | I wrote down the assumption and how and why it affects the result. |
| `assumptions` (4) | fi-easy | Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. | Kirjoitin oletuksen. Kirjoitin myös, miten ja miksi se vaikuttaa tulokseen. |

# Tehtäväkohtaiset tekstit

## fy1-s1 · Vierivä pallo videolla (FY1 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a3** · nyt 1 p, avain `graph_fit` → 1 rasti 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Malli on valittu ja sovitettu kuvaajaan näkyvästi. Pisteiden valinnan perustelu arvioidaan b-kohdassa.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A model is chosen and fitted visibly on the graph. The justification for the choice of points is assessed in part b.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Malli on valittu ja sovitettu kuvaajaan näkyvästi. Pisteiden valinnan perustelu arvioidaan b-kohdassa.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`)
  - fi: Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi. *(detail: Malli on valittu ja sovitettu kuvaajaan näkyvästi. Pisteiden valinnan syy pisteytetään b-kohdassa.)*
  - en: I drew a straight line or curve that fits the points and did not join the points into a broken line. *(detail: A model is chosen and fitted visibly on the graph. The reason for the choice of points is scored in part b.)*
  - fi-easy: Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi. *(detail: Malli on valittu ja sovitettu kuvaajaan näkyvästi. Pisteiden valinnan syy pisteytetään b-kohdassa.)*

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, miksi nopeus määritetään lattialla otetuista pisteistä ($t \geq 0{,}4\,\text{s}$ tai $t \geq 0{,}6\,\text{s}$): rampilla vauhti vasta kasvaa.
- en: Justifies why the speed is determined from the points taken on the floor ($t \geq 0.4\,\text{s}$ or $t \geq 0.6\,\text{s}$): on the ramp the speed is still increasing.
- fi-easy: Perustelee, miksi nopeus määritetään lattialla otetuista pisteistä ($t \geq 0{,}4\,\text{s}$ tai $t \geq 0{,}6\,\text{s}$): rampilla vauhti vasta kasvaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin nopeuden määrittämiseen vain pisteet, joissa pallo on jo lattialla ($t \geq 0{,}4\,\text{s}$ tai $t \geq 0{,}6\,\text{s}$), ja kirjoitin syyksi, että rampilla vauhti vasta kasvaa.
  - en: I used only the points where the ball is already on the floor ($t \geq 0.4\,\text{s}$ or $t \geq 0.6\,\text{s}$) to find the speed, and wrote that on the ramp the speed is still increasing.
  - fi-easy: Otin nopeuteen vain pisteet, joissa pallo on jo lattialla ($t \geq 0{,}4\,\text{s}$ tai $t \geq 0{,}6\,\text{s}$). Kirjoitin syyn: rampilla vauhti vasta kasvaa.

**b2** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 0{,}80\,\text{m/s}$

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Arvioi paikan epävarmuudeksi noin yhden kuvapisteen eli muutaman millimetrin ja perustelee arvion videon kuvapisteellä.
- en: Estimates the uncertainty of the position as about one pixel, that is, a few millimetres, and bases the estimate on the pixel size of the video.
- fi-easy: Arvioi paikan epävarmuudeksi noin yhden kuvapisteen eli muutaman millimetrin. Perustelee arvion videon kuvapisteellä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että paikka tunnetaan noin yhden kuvapisteen eli muutaman millimetrin tarkkuudella videon kuvapisteiden vuoksi.
  - en: I wrote that the position is known to about one pixel, that is, a few millimetres, because of the pixel size of the video.
  - fi-easy: Kirjoitin, että paikan epävarmuus on noin yksi kuvapiste eli muutama millimetri. Syy on videon kuvapisteen koko.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että näytön desimaalit syntyvät laskennasta eivätkä kerro mittauksen tarkkuutta.
- en: Explains that the decimals on the screen come from calculation and do not show the precision of the measurement.
- fi-easy: Selittää, että näytön desimaalit syntyvät laskennasta. Ne eivät kerro mittauksen tarkkuutta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että näytön desimaalit syntyvät laskennasta eivätkä kerro mittauksen tarkkuutta.
  - en: I wrote that the decimals on the screen come from calculation and do not show the precision of the measurement.
  - fi-easy: Kirjoitin, että näytön desimaalit syntyvät laskennasta. Ne eivät kerro mittauksen tarkkuutta.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Ilmoittaa nopeuden kahdella tai kolmella merkitsevällä numerolla ja perustelee määrän paikan epävarmuudella ja pisteiden sironnalla.
- en: Gives the speed with two or three significant figures and justifies the number by the uncertainty of the position and the scatter of the points.
- fi-easy: Ilmoittaa nopeuden kahdella tai kolmella merkitsevällä numerolla. Perustelee numeroiden määrän paikan epävarmuudella ja pisteiden sironnalla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Annoin nopeuden kahdella tai kolmella merkitsevällä numerolla ja kirjoitin syyksi paikan epävarmuuden ja pisteiden sironnan.
  - en: I gave the speed with two or three significant figures and named the uncertainty of the position and the scatter of the points as the reason.
  - fi-easy: Annoin nopeuden kahdella tai kolmella merkitsevällä numerolla. Kirjoitin syyksi paikan epävarmuuden ja pisteiden hajonnan.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että malli on testattu vain mittausvälillä $0{,}4\text{–}2{,}0\,\text{s}$ ja että suoran jatkaminen $10\,\text{s}$:iin on epävarmaa.
- en: States that the model has been tested only over the measurement interval $0.4\text{–}2.0\,\text{s}$ and that extending the line to $10\,\text{s}$ is uncertain.
- fi-easy: Toteaa, että malli on testattu vain mittausvälillä $0{,}4\text{–}2{,}0\,\text{s}$. Toteaa myös, että suoran jatkaminen $10\,\text{s}$:iin on epävarmaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että malli on testattu vain välillä $0{,}4\text{–}2{,}0\,\text{s}$, joten suoran jatkaminen $10\,\text{s}$:iin on epävarmaa.
  - en: I wrote that the model has been tested only between $0.4$ and $2.0\,\text{s}$, so extending the line to $10\,\text{s}$ is uncertain.
  - fi-easy: Kirjoitin, että malli on testattu vain välillä $0{,}4\text{–}2{,}0\,\text{s}$. Siksi suoran jatkaminen $10\,\text{s}$:iin on epävarmaa.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Nimeää fysikaalisen syyn, miksi liike ei jatku samanlaisena, esimerkiksi vierimisvastus hidastaa tai lattia loppuu.
- en: Names a physical reason why the motion does not continue the same way, for example rolling resistance slows the ball or the floor ends.
- fi-easy: Nimeää fysikaalisen syyn, miksi liike ei jatku samanlaisena. Syy voi olla esimerkiksi se, että vierimisvastus hidastaa palloa tai että lattia loppuu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Nimesin fysikaalisen syyn, miksi liike ei jatku samanlaisena, esimerkiksi vierimisvastuksen tai lattian loppumisen.
  - en: I named a physical reason why the motion does not continue in the same way, for example rolling resistance or the floor ending.
  - fi-easy: Nimesin fysiikan syyn, miksi liike ei jatku samanlaisena. Syy voi olla vierimisvastus tai se, että lattia loppuu.

**d3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Selittää negatiivisen vakiotermin: rampilla pallo kulki lattianopeutta hitaammin, joten lattialiikkeen suora leikkaa $s$-akselin alapuolella.
- en: Explains the negative constant term: on the ramp the ball moved more slowly than its speed on the floor, so the line of the floor motion crosses the $s$-axis below the origin.
- fi-easy: Selittää negatiivisen vakiotermin: rampilla pallo kulki hitaammin kuin lattialla. Siksi lattialiikkeen suora leikkaa $s$-akselin origon alapuolella.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että negatiivinen vakiotermi johtuu rampista: siellä pallo kulki hitaammin kuin lattialla.
  - en: I wrote that the negative constant term comes from the ramp: there the ball moved more slowly than on the floor.
  - fi-easy: Kirjoitin, että negatiivinen vakiotermi johtuu rampista. Rampilla pallo kulki hitaammin kuin lattialla.


## fy1-s2 · Kahden kuulan kilpa (FY1 Sovella itsenäisesti)

### Osa a (8 p; kohtia 8 → 8)

**a1** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Ensimmäinen aiheellinen puute nimetty, ja perusteltu, miksi se heikentää tutkimusta.
- en: The first valid weakness is named, and it is justified why it weakens the investigation.
- fi-easy: Ensimmäinen aiheellinen puute on nimetty. Vastauksessa perustellaan, miksi se heikentää tutkimusta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin ensimmäisen puutteen ja kirjoitin, miksi se heikentää tutkimusta.
  - en: I named a first weakness and wrote why it weakens the investigation.
  - fi-easy: Nimesin ensimmäisen puutteen. Kirjoitin, miksi se heikentää tutkimusta.

**a2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Ensimmäisen puutteen korjaus poistaa ongelman.
- en: The fix for the first weakness removes the problem.
- fi-easy: Ensimmäisen puutteen korjaus poistaa ongelman.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin ensimmäisen puutteen korjauksen: mitä ryhmän pitää tehdä toisin, jotta ongelma poistuu.
  - en: I wrote the fix for the first weakness: what the group must do differently so that the problem disappears.
  - fi-easy: Kirjoitin ensimmäisen puutteen korjauksen. Kerroin, mitä ryhmän pitää tehdä toisin, jotta ongelma poistuu.

**a3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Toinen aiheellinen puute nimetty, ja perusteltu, miksi se heikentää tutkimusta.
- en: The second valid weakness is named, and it is justified why it weakens the investigation.
- fi-easy: Toinen aiheellinen puute on nimetty. Vastauksessa perustellaan, miksi se heikentää tutkimusta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin toisen puutteen ja kirjoitin, miksi se heikentää tutkimusta.
  - en: I named a second weakness and wrote why it weakens the investigation.
  - fi-easy: Nimesin toisen puutteen. Kirjoitin, miksi se heikentää tutkimusta.

**a4** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Toisen puutteen korjaus poistaa ongelman.
- en: The fix for the second weakness removes the problem.
- fi-easy: Toisen puutteen korjaus poistaa ongelman.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin toisen puutteen korjauksen: mitä ryhmän pitää tehdä toisin, jotta ongelma poistuu.
  - en: I wrote the fix for the second weakness: what the group must do differently so that the problem disappears.
  - fi-easy: Kirjoitin toisen puutteen korjauksen. Kerroin, mitä ryhmän pitää tehdä toisin, jotta ongelma poistuu.

**a5** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Kolmas aiheellinen puute nimetty, ja perusteltu, miksi se heikentää tutkimusta.
- en: The third valid weakness is named, and it is justified why it weakens the investigation.
- fi-easy: Kolmas aiheellinen puute on nimetty. Vastauksessa perustellaan, miksi se heikentää tutkimusta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin kolmannen puutteen ja kirjoitin, miksi se heikentää tutkimusta.
  - en: I named a third weakness and wrote why it weakens the investigation.
  - fi-easy: Nimesin kolmannen puutteen. Kirjoitin, miksi se heikentää tutkimusta.

**a6** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Kolmannen puutteen korjaus poistaa ongelman.
- en: The fix for the third weakness removes the problem.
- fi-easy: Kolmannen puutteen korjaus poistaa ongelman.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin kolmannen puutteen korjauksen: mitä ryhmän pitää tehdä toisin, jotta ongelma poistuu.
  - en: I wrote the fix for the third weakness: what the group must do differently so that the problem disappears.
  - fi-easy: Kirjoitin kolmannen puutteen korjauksen. Kerroin, mitä ryhmän pitää tehdä toisin, jotta ongelma poistuu.

**a7** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Neljäs aiheellinen puute nimetty, ja perusteltu, miksi se heikentää tutkimusta.
- en: The fourth valid weakness is named, and it is justified why it weakens the investigation.
- fi-easy: Neljäs aiheellinen puute on nimetty. Vastauksessa perustellaan, miksi se heikentää tutkimusta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin neljännen puutteen ja kirjoitin, miksi se heikentää tutkimusta.
  - en: I named a fourth weakness and wrote why it weakens the investigation.
  - fi-easy: Nimesin neljännen puutteen. Kirjoitin, miksi se heikentää tutkimusta.

**a8** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Neljännen puutteen korjaus poistaa ongelman.
- en: The fix for the fourth weakness removes the problem.
- fi-easy: Neljännen puutteen korjaus poistaa ongelman.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin neljännen puutteen korjauksen: mitä ryhmän pitää tehdä toisin, jotta ongelma poistuu.
  - en: I wrote the fix for the fourth weakness: what the group must do differently so that the problem disappears.
  - fi-easy: Kirjoitin neljännen puutteen korjauksen. Kerroin, mitä ryhmän pitää tehdä toisin, jotta ongelma poistuu.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Keskiarvot oikein: teräs $2{,}37\,\text{s}$, muovi $2{,}40\,\text{s}$.
- en: The means are correct: steel $2.37\,\text{s}$, plastic $2.40\,\text{s}$.
- fi-easy: Keskiarvot ovat oikein: teräs $2{,}37\,\text{s}$, muovi $2{,}40\,\text{s}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin keskiarvot ja sain teräskuulalle $2{,}37\,\text{s}$ ja muovikuulalle $2{,}40\,\text{s}$.
  - en: I calculated the means and got $2.37\,\text{s}$ for the steel ball and $2.40\,\text{s}$ for the plastic ball.
  - fi-easy: Laskin keskiarvot. Sain teräskuulalle $2{,}37\,\text{s}$ ja muovikuulalle $2{,}40\,\text{s}$.

**b2** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi vaihteluvälin puolikas yksinkertaisena, varovaisena arviona: $\Delta t \approx 0{,}08\,\text{s}$ ja $0{,}07\,\text{s}$.

**b3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Vertaa keskiarvojen eroa $0{,}03\,\text{s}$ epävarmuuksiin ja päättelee, ettei eroa voi osoittaa, koska ero ei ole selvästi epävarmuuksia suurempi.
- en: Compares the difference of the means, $0.03\,\text{s}$, with the uncertainties and concludes that a difference cannot be shown, because the difference is not clearly larger than the uncertainties.
- fi-easy: Vertaa keskiarvojen eroa $0{,}03\,\text{s}$ epävarmuuksiin. Päättelee, ettei eroa voi osoittaa, koska ero ei ole selvästi epävarmuuksia suurempi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Vertasin keskiarvojen eroa $0{,}03\,\text{s}$ epävarmuuksiin ja kirjoitin, ettei eroa voi osoittaa, koska se ei ole niitä selvästi suurempi.
  - en: I compared the difference of the means, $0.03\,\text{s}$, with the uncertainties and wrote that no difference can be shown, because it is not clearly larger than them.
  - fi-easy: Vertasin keskiarvojen eroa $0{,}03\,\text{s}$ epävarmuuksiin. Kirjoitin, ettei eroa voi osoittaa, koska ero ei ole selvästi niitä suurempi.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Keskiarvot ilmoitetaan sadasosasekunnin tarkkuudella kuten mittaukset.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Vastaa kysymykseen, vaikuttaako massa vierimisaikaan.

**c2** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Kertoo tuloksen epävarmuuksineen: aikojen välillä ei havaittu eroa mittausepävarmuuden rajoissa.
- en: States the result with its uncertainties: no difference between the times was observed within the measurement uncertainty.
- fi-easy: Kertoo tuloksen ja sen epävarmuudet: aikojen välillä ei havaittu eroa mittausepävarmuuden rajoissa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin tuloksen epävarmuuksineen: aikojen välillä ei havaittu eroa mittausepävarmuuden rajoissa.
  - en: I wrote the result with its uncertainties: no difference between the times was observed within the measurement uncertainty.
  - fi-easy: Kirjoitin tuloksen ja sen epävarmuudet: aikojen välillä ei havaittu eroa mittausepävarmuuden rajoissa.

**c3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Rajaa päätelmän tutkittuihin oloihin (samankokoiset umpinaiset kuulat, tämä ramppi) eikä yleistä sitä kaikkiin kappaleisiin.
- en: Limits the conclusion to the conditions studied (solid balls of the same size, this ramp) and does not generalise it to all objects.
- fi-easy: Rajaa päätelmän tutkittuihin oloihin (samankokoiset umpinaiset kuulat, tämä ramppi). Ei yleistä päätelmää kaikkiin kappaleisiin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Rajasin johtopäätöksen tutkittuihin oloihin (samankokoiset umpinaiset kuulat, tämä ramppi) enkä yleistänyt sitä kaikkiin kappaleisiin.
  - en: I limited the conclusion to the conditions studied (solid balls of the same size, this ramp) and did not generalise it to all objects.
  - fi-easy: Rajasin johtopäätöksen tutkittuihin oloihin (samankokoiset umpinaiset kuulat, tämä ramppi). En yleistänyt sitä kaikkiin kappaleisiin.


## fy1-s3 · Arvioi oma tutkimusraporttisi (FY1 Sovella itsenäisesti)

### Osa a (14 p; kohtia 8 → 14)

**a1** · nyt 2 p, oma teksti (experiment) → 2 rastia à 1 p

Nykyinen:
- fi: Tutkimuskysymys koskee kahden mitattavan suureen yhteyttä, ja hypoteesi on perusteltu ennuste, jonka mittaus voi kumota.
- en: The research question concerns the relationship between two measurable quantities, and the hypothesis is a justified prediction that a measurement can disprove.
- fi-easy: Tutkimuskysymys koskee kahden mitattavan suureen yhteyttä. Hypoteesi on perusteltu ennuste, jonka mittaus voi kumota.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin tutkimuskysymyksen, joka koskee kahden mitattavan suureen yhteyttä.
  - en: I wrote a research question about the relationship between two measurable quantities.
  - fi-easy: Kirjoitin tutkimuskysymyksen. Se koskee kahden mitattavan suureen yhteyttä.
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Kirjoitin hypoteesiksi ennusteen, jonka mittaus voi kumota, ja kerroin, mihin ennuste perustuu.
  - en: I wrote as my hypothesis a prediction that a measurement can disprove, and said what it is based on.
  - fi-easy: Kirjoitin hypoteesiksi ennusteen, jonka mittaus voi osoittaa vääräksi. Kerroin, mihin ennuste perustuu.

**a2** · nyt 2 p, oma teksti (experiment) → 2 rastia à 1 p

Nykyinen:
- fi: Menetelmästä selviävät muutettava, mitattava ja vakiona pidetyt suureet, välineet ja mittausalue niin tarkasti, että toinen voisi toistaa kokeen.
- en: The method shows the varied quantity, the measured quantity and the quantities kept constant, the equipment and the measurement range so precisely that someone else could repeat the experiment.
- fi-easy: Menetelmästä selviävät muutettava suure, mitattava suure ja vakiona pidetyt suureet. Siitä selviävät myös välineet ja mittausalue. Kuvaus on niin tarkka, että toinen voisi toistaa kokeen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin menetelmään muutettavan, mitattavan ja vakiona pidetyt suureet.
  - en: I wrote in the method the varied quantity, the measured quantity and the quantities kept constant.
  - fi-easy: Kirjoitin menetelmään muutettavan suureen, mitattavan suureen ja vakiona pidetyt suureet.
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Kirjoitin menetelmään välineet ja mittausalueen niin tarkasti, että toinen voisi toistaa kokeen.
  - en: I wrote the equipment and the measurement range in the method so precisely that someone else could repeat the experiment.
  - fi-easy: Kirjoitin menetelmään välineet ja mittausalueen. Toinen voisi toistaa kokeen kuvauksen avulla.

**a3** · nyt 2 p, oma teksti (communication) → 2 rastia à 1 p

Nykyinen:
- fi: Mittaukset ovat taulukossa, jossa näkyvät suureet, yksiköt ja toistot.
- en: The measurements are in a table that shows the quantities, the units and the repeats.
- fi-easy: Mittaukset ovat taulukossa. Taulukosta näkyvät suureet, yksiköt ja toistot.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin mittaukset taulukkoon, jonka sarakkeissa näkyvät suureet ja yksiköt.
  - en: I wrote the measurements in a table whose columns show the quantities and units.
  - fi-easy: Kirjoitin mittaukset taulukkoon. Sarakkeissa näkyvät suureet ja yksiköt.
- ☐ rasti 2 (oma teksti, tag `communication`)
  - fi: Merkitsin taulukkoon toistomittaukset.
  - en: I recorded the repeated measurements in the table.
  - fi-easy: Merkitsin taulukkoon toistetut mittaukset.

**a4** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a5** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa.

**a6** · nyt 2 p, oma teksti (math) → 2 rastia à 1 p

Nykyinen:
- fi: Tulos (esimerkiksi keskiarvo tai kulmakerroin) on laskettu oikein, ja sen epävarmuus on arvioitu.
- en: The result (for example a mean or a slope) is calculated correctly, and its uncertainty is estimated.
- fi-easy: Tulos (esimerkiksi keskiarvo tai kulmakerroin) on laskettu oikein. Tuloksen epävarmuus on arvioitu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin mittauksista tuloksen, esimerkiksi keskiarvon tai kulmakertoimen, ja kirjoitin sen yksikköineen.
  - en: I calculated a result from the measurements, for example a mean or a slope, and wrote it with its unit.
  - fi-easy: Laskin mittauksista tuloksen, esimerkiksi keskiarvon tai kulmakertoimen. Kirjoitin sen yksikön kanssa.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Kirjoitin tuloksen epävarmuudelle suuruuden.
  - en: I wrote a size for the uncertainty of the result.
  - fi-easy: Kirjoitin, kuinka suuri tuloksen epävarmuus on.

**a7** · nyt 2 p, avain `conclusion` → 2 rastia à 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Johtopäätös vertaa tulosta hypoteesiin eikä yleistä mittausalueen ulkopuolelle.)*
- en: The conclusion answers the question and is based on the data. *(detail: The conclusion compares the result with the hypothesis and does not generalise outside the measurement range.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Johtopäätös vertaa tulosta hypoteesiin. Se ei yleistä mittausalueen ulkopuolelle.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu.
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on.
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu.
- ☐ rasti 2 (oma teksti, tag `communication`)
  - fi: Vertasin johtopäätöksessä tulosta hypoteesiin enkä yleistänyt mittausalueen ulkopuolelle.
  - en: I compared the result with the hypothesis in my conclusion and did not generalise outside the measurement range.
  - fi-easy: Vertasin johtopäätöksessä tulosta hypoteesiin. En yleistänyt mittausalueen ulkopuolelle.

**a8** · nyt 2 p, avain `error_sources` → 2 rastia à 1 p

Nykyinen:
- fi: Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *(detail: Raportissa kerrotaan myös, miten koetta voisi parantaa.)*
- en: The main sources of error are named, and it is explained how they affect the result. *(detail: The report also explains how the experiment could be improved.)*
- fi-easy: Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. *(detail: Raportissa kerrotaan myös, miten koetta voisi parantaa.)*

Ehdotus:
- ☐ rasti 1 (avain `error_sources` (poikkeaa suunnitelman kohdasta 3.1, odottaa opettajaa))
  - fi: Nimesin tärkeimmät virhelähteet ja kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa.
  - en: I named the main sources of error and wrote for each whether it raises or lowers the result or adds scatter.
  - fi-easy: Nimesin tärkeimmät virhelähteet. Kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa.
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Kirjoitin raporttiin, miten koetta voisi parantaa.
  - en: I wrote in the report how the experiment could be improved.
  - fi-easy: Kirjoitin raporttiin, miten koetta voisi parantaa.


## fy1-k2 · Palava kynttilä (FY1 esimerkkikoe)

### Osa a (4 p; kohtia 3 → 4)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a3** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Suora kulkee pisteiden joukon keskeltä koko mittausalueella.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: The line passes through the middle of the set of points over the whole measuring range.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Suora kulkee pisteiden joukon keskeltä koko mittausalueella.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`)
  - fi: Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi.
  - en: I drew a straight line or curve that fits the points and did not join the points into a broken line.
  - fi-easy: Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin suoran koko mittausalueelle niin, että se kulkee pisteiden joukon keskeltä.
  - en: I drew the line over the whole measuring range so that it passes through the middle of the set of points.
  - fi-easy: Piirsin suoran koko mittausalueelle. Se kulkee pisteiden joukon keskeltä.

### Osa b (5 p; kohtia 4 → 5)

**b1** · nyt 2 p, avain `graph_read` → 2 rastia à 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kulmakerroin lasketaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, ei kahdesta vierekkäisestä mittauspisteestä.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope is calculated from two points on the line that are far apart, not from two neighbouring measurement points.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kulmakerroin lasketaan suoralta kahdesta pisteestä, jotka ovat kaukana toisistaan. Kahta vierekkäistä mittauspistettä ei käytetä.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_read` (poikkeaa suunnitelman kohdasta 3.1, odottaa opettajaa))
  - fi: Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta suoran pisteestä ja kirjoitin tai merkitsin pisteet näkyviin. *(detail: Kulmakerroin lasketaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, ei kahdesta vierekkäisestä mittauspisteestä.)*
  - en: I read the slope or other quantity from the graph using two points on the line far apart, and wrote down or marked those points. *(detail: The slope is calculated from two points on the line that are far apart, not from two neighbouring measurement points.)*
  - fi-easy: Luin kulmakertoimen tai muun suureen kuvaajasta. Käytin kahta pistettä, jotka ovat suoralla kaukana toisistaan. Kirjoitin tai merkitsin pisteet näkyviin. *(detail: Kulmakerroin lasketaan suoralta kahdesta pisteestä, jotka ovat kaukana toisistaan. Kahta vierekkäistä mittauspistettä ei käytetä.)*
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Kirjoitin näkyviin kummankin suoralta lukemani pisteen koordinaatit yksiköineen.
  - en: I wrote out the coordinates, with units, of both points I read from the line.
  - fi-easy: Luin suoralta kaksi pistettä. Kirjoitin niiden koordinaatit ja yksiköt näkyviin.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $0{,}12\,\text{cm/min}$.

**b4** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Kirjoittaa mallin $L = -0{,}12\,\tfrac{\text{cm}}{\text{min}} \cdot t + 15{,}0\,\text{cm}$ ja tulkitsee kulmakertoimen negatiiviseksi, koska kynttilä lyhenee.
- en: Writes the model $L = -0.12\,\tfrac{\text{cm}}{\text{min}} \cdot t + 15.0\,\text{cm}$ and interprets the slope as negative because the candle gets shorter.
- fi-easy: Kirjoittaa mallin $L = -0{,}12\,\tfrac{\text{cm}}{\text{min}} \cdot t + 15{,}0\,\text{cm}$ ja selittää, että kulmakerroin on negatiivinen, koska kynttilä lyhenee.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Kirjoitin mallin $L = -0{,}12\,\tfrac{\text{cm}}{\text{min}} \cdot t + 15{,}0\,\text{cm}$, jossa kulmakerroin on negatiivinen, koska kynttilä lyhenee.
  - en: I wrote the model $L = -0.12\,\tfrac{\text{cm}}{\text{min}} \cdot t + 15.0\,\text{cm}$, in which the slope is negative because the candle gets shorter.
  - fi-easy: Kirjoitin mallin $L = -0{,}12\,\tfrac{\text{cm}}{\text{min}} \cdot t + 15{,}0\,\text{cm}$. Kulmakerroin on negatiivinen, koska kynttilä lyhenee.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Mallista ratkaistaan $t = \tfrac{L - b}{k}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $110\,\text{min}$ eli vajaat kaksi tuntia sytyttämisestä.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että ennuste on mittausalueen ulkopuolella (ekstrapolointi), joten mittaukset eivät osoita mallin pätevän siellä.
- en: States that the prediction lies outside the measuring range (extrapolation), so the measurements do not show that the model holds there.
- fi-easy: Toteaa, että ennuste on mittausalueen ulkopuolella (ekstrapolointi eli kuvaajan jatkaminen mitatun alueen yli). Silloin mittaukset eivät osoita, että malli pätee siellä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Kirjoitin, että ennuste on mittausalueen ulkopuolella (ekstrapolointi), joten mittaukset eivät osoita mallin pätevän siellä.
  - en: I wrote that the prediction lies outside the measuring range (extrapolation), so the measurements do not show that the model holds there.
  - fi-easy: Kirjoitin, että ennuste on mittausalueen ulkopuolella (ekstrapolointi). Mittaukset eivät osoita, että malli pätee siellä.

**d2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Nimeää ainakin yhden syyn, miksi palaminen voi muuttua, esimerkiksi kynttilän paksuuden, sydämen pituuden tai vedon muutoksen.
- en: Names at least one reason why the burning may change, for example the thickness of the candle, the length of the wick or a change in the draught.
- fi-easy: Nimeää ainakin yhden syyn, miksi palaminen voi muuttua. Syy voi olla esimerkiksi kynttilän paksuus, sydämen pituus tai vedon muutos.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin ainakin yhden syyn, miksi palaminen voi muuttua, esimerkiksi kynttilän paksuuden, sydämen pituuden tai vedon.
  - en: I named at least one reason why the burning may change, for example the thickness of the candle, the length of the wick or a draught.
  - fi-easy: Nimesin ainakin yhden syyn, miksi palaminen voi muuttua. Syy voi olla kynttilän paksuus, sydämen pituus tai veto.

**d3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ennuste on karkea arvio, ehkä kymmenien minuuttien tarkkuudella.


## fy1-k3 · Juoksija ja pyöräilijä (FY1 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Elinan kuvaaja on origosta alkava suora, jonka kulmakerroin on $3{,}2\,\text{m/s}$.
- en: Elina's graph is a line starting from the origin with slope $3.2\,\text{m/s}$.
- fi-easy: Elinan kuvaaja on origosta alkava suora, jonka kulmakerroin on $3{,}2\,\text{m/s}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Piirsin Elinan kuvaajaksi origosta alkavan suoran, jonka kulmakerroin on $3{,}2\,\text{m/s}$.
  - en: I drew Elina's graph as a line starting from the origin with slope $3.2\,\text{m/s}$.
  - fi-easy: Piirsin Elinan kuvaajaksi suoran, joka alkaa origosta. Sen kulmakerroin on $3{,}2\,\text{m/s}$.

**a3** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Aaron kuvaaja alkaa kohdasta $(5{,}0\,\text{min};\ 0\,\text{m})$ ja on jyrkempi suora.
- en: Aaro's graph starts at $(5.0\,\text{min};\ 0\,\text{m})$ and is a steeper line.
- fi-easy: Aaron kuvaaja alkaa kohdasta $(5{,}0\,\text{min};\ 0\,\text{m})$, ja se on jyrkempi suora.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Piirsin Aaron kuvaajan alkamaan kohdasta $(5{,}0\,\text{min};\ 0\,\text{m})$ jyrkempänä suorana.
  - en: I drew Aaro's graph as a steeper line starting at $(5.0\,\text{min};\ 0\,\text{m})$.
  - fi-easy: Piirsin Aaron suoran alkamaan kohdasta $(5{,}0\,\text{min};\ 0\,\text{m})$. Se on jyrkempi kuin Elinan suora.

**a4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Leikkauspiste on merkitty ja tulkittu hetkeksi, jolloin Aaro saavuttaa Elinan.
- en: The intersection point is marked and interpreted as the moment when Aaro catches up with Elina.
- fi-easy: Leikkauspiste on merkitty. Vastauksessa selitetään, että se on hetki, jolloin Aaro saavuttaa Elinan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Merkitsin leikkauspisteen ja kirjoitin, että se on hetki, jolloin Aaro saavuttaa Elinan.
  - en: I marked the intersection point and wrote that it is the moment when Aaro catches up with Elina.
  - fi-easy: Merkitsin leikkauspisteen. Kirjoitin, että silloin Aaro saavuttaa Elinan.

### Osa b (6 p; kohtia 5 → 6)

**b1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Paikat $s_\text{E} = v_\text{E}t$ ja $s_\text{A} = v_\text{A}(t - t_0)$, kun $t_0 = 300\,\text{s}$.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: The positions are $s_\text{E} = v_\text{E}t$ and $s_\text{A} = v_\text{A}(t - t_0)$, where $t_0 = 300\,\text{s}$.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Paikat ovat $s_\text{E} = v_\text{E}t$ ja $s_\text{A} = v_\text{A}(t - t_0)$, kun $t_0 = 300\,\text{s}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin kummankin paikan yhtälön, $s_\text{E} = v_\text{E}t$ ja $s_\text{A} = v_\text{A}(t - t_0)$, jossa $t_0 = 300\,\text{s}$.
  - en: I wrote both position equations, $s_\text{E} = v_\text{E}t$ and $s_\text{A} = v_\text{A}(t - t_0)$, with $t_0 = 300\,\text{s}$.
  - fi-easy: Kirjoitin yhtälöt $s_\text{E} = v_\text{E}t$ ja $s_\text{A} = v_\text{A}(t - t_0)$. Siinä $t_0 = 300\,\text{s}$.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Ratkaisin saavutushetken $t$ symbolein ennen lukuarvojen sijoittamista.
  - en: I solved for the catch-up time $t$ in symbols before substituting any numbers.
  - fi-easy: Ratkaisin ajan $t$ kirjaimilla ennen kuin sijoitin lukuarvot.

**b2** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää ehtoa, että saavutushetkellä molemmat ovat samassa paikassa.
- en: Uses the condition that at the moment of catching up both are at the same position.
- fi-easy: Käyttää ehtoa, että saavutushetkellä molemmat ovat samassa paikassa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Merkitsin Elinan ja Aaron paikat yhtä suuriksi saavutushetkellä.
  - en: I set the positions of Elina and Aaro equal at the moment of catching up.
  - fi-easy: Merkitsin, että saavutushetkellä Elinan ja Aaron paikat ovat yhtä suuret.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $t \approx 640\,\text{s} \approx 11\,\text{min}$ Elinan lähdöstä, $s \approx 2{,}1\,\text{km}$.

**b5** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tulos sopii a-kohdan kuvaajan leikkauspisteeseen.

### Osa c (5 p; kohtia 3 → 5)

**c1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Laskee kohtaamispaikan nopeuden ääriarvoilla $3{,}0\,\text{m/s}$ ja $3{,}4\,\text{m/s}$: noin $1{,}8\,\text{km}$ ja $2{,}4\,\text{km}$.)*
- en: The uncertainty of the measurement has been estimated. *(detail: Calculates the meeting place with the extreme values $3.0\,\text{m/s}$ and $3.4\,\text{m/s}$ of the speed: about $1.8\,\text{km}$ and $2.4\,\text{km}$.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Laskee kohtaamispaikan nopeuden ääriarvoilla $3{,}0\,\text{m/s}$ ja $3{,}4\,\text{m/s}$. Tulokset ovat noin $1{,}8\,\text{km}$ ja $2{,}4\,\text{km}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Laskin kohtaamispaikan Elinan pienimmällä nopeudella $3{,}0\,\text{m/s}$. *(detail: Noin $1{,}8\,\text{km}$.)*
  - en: I calculated the meeting place with Elina's smallest speed, $3.0\,\text{m/s}$. *(detail: About $1.8\,\text{km}$.)*
  - fi-easy: Laskin kohtaamispaikan Elinan pienimmällä nopeudella $3{,}0\,\text{m/s}$. *(detail: Noin $1{,}8\,\text{km}$.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Laskin kohtaamispaikan Elinan suurimmalla nopeudella $3{,}4\,\text{m/s}$. *(detail: Noin $2{,}4\,\text{km}$.)*
  - en: I calculated the meeting place with Elina's largest speed, $3.4\,\text{m/s}$. *(detail: About $2.4\,\text{km}$.)*
  - fi-easy: Laskin kohtaamispaikan Elinan suurimmalla nopeudella $3{,}4\,\text{m/s}$. *(detail: Noin $2{,}4\,\text{km}$.)*

**c2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Ilmoittaa tuloksen muodossa $s \approx (2{,}1 \pm 0{,}3)\,\text{km}$.
- en: Gives the result in the form $s \approx (2.1 \pm 0.3)\,\text{km}$.
- fi-easy: Ilmoittaa tuloksen muodossa $s \approx (2{,}1 \pm 0{,}3)\,\text{km}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin tuloksen muodossa $s \approx (2{,}1 \pm 0{,}3)\,\text{km}$.
  - en: I wrote the result in the form $s \approx (2.1 \pm 0.3)\,\text{km}$.
  - fi-easy: Kirjoitin tuloksen muodossa $s \approx (2{,}1 \pm 0{,}3)\,\text{km}$.

**c3** · nyt 2 p, oma teksti (communication) → 2 rastia à 1 p

Nykyinen:
- fi: Toteaa, että kohtaamispaikan suhteellinen epävarmuus (noin $14\,\%$) on yli kaksinkertainen Elinan nopeuden epävarmuuteen ($6\,\%$) verrattuna, ja selittää syyn: suurempi Elinan nopeus sekä pidentää etumatkaa että pienentää erotusnopeutta, joten vaikutukset summautuvat.
- en: States that the relative uncertainty of the meeting place (about $14\,\%$) is more than twice that of Elina's speed ($6\,\%$), and explains why: a greater speed of Elina both lengthens her head start and reduces the difference in speeds, so the effects add up.
- fi-easy: Toteaa, että kohtaamispaikan suhteellinen epävarmuus (noin $14\,\%$) on yli kaksinkertainen Elinan nopeuden suhteelliseen epävarmuuteen ($6\,\%$) verrattuna. Selittää syyn: suurempi nopeus pidentää Elinan etumatkaa ja pienentää erotusnopeutta, joten vaikutukset summautuvat eli laskevat yhteen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Vertasin kohtaamispaikan suhteellista epävarmuutta (noin $14\,\%$) nopeuden suhteelliseen epävarmuuteen ($6\,\%$) ja kirjoitin, että se on yli kaksinkertainen.
  - en: I compared the relative uncertainty of the meeting place (about $14\,\%$) with that of the speed ($6\,\%$) and wrote that it is more than twice as large.
  - fi-easy: Vertasin kohtaamispaikan suhteellista epävarmuutta (noin $14\,\%$) nopeuden suhteelliseen epävarmuuteen ($6\,\%$). Kirjoitin, että se on yli kaksinkertainen.
- ☐ rasti 2 (oma teksti, tag `communication`)
  - fi: Kirjoitin syyksi, että Elinan suurempi nopeus sekä pidentää etumatkaa että pienentää erotusnopeutta.
  - en: I wrote as the reason that a greater speed of Elina both lengthens her head start and reduces the difference in speeds.
  - fi-easy: Kirjoitin syyn: jos Elina on nopeampi, etumatka pitenee ja erotusnopeus pienenee.


## fy1-k4 · Heilurin heilahdukset (FY1 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Tunnistaa tuloksen karkeaksi virheeksi, koska se poikkeaa selvästi muista.
- en: Identifies the result as a gross error because it clearly differs from the others.
- fi-easy: Tunnistaa tuloksen karkeaksi virheeksi eli yksittäiseksi erehdykseksi, koska se poikkeaa selvästi muista.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että tulos $16{,}8\,\text{s}$ on karkea virhe, koska se poikkeaa selvästi muista.
  - en: I wrote that the result $16.8\,\text{s}$ is a gross error because it clearly differs from the others.
  - fi-easy: Kirjoitin, että tulos $16{,}8\,\text{s}$ on karkea virhe eli yksittäinen erehdys. Se poikkeaa selvästi muista.

**a2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Esittää todennäköisen syyn: $16{,}8\,\text{s}$ vastaa noin $12$ heilahdusta, joten heilahduksia on laskettu väärin.
- en: Gives a probable cause: $16.8\,\text{s}$ corresponds to about $12$ swings, so the swings have been counted wrongly.
- fi-easy: Esittää todennäköisen syyn: $16{,}8\,\text{s}$ vastaa noin $12$ heilahdusta, joten heilahduksia on laskettu väärin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin todennäköisen syyn: $16{,}8\,\text{s}$ vastaa noin $12$ heilahdusta, joten heilahdukset on laskettu väärin.
  - en: I wrote a probable cause: $16.8\,\text{s}$ corresponds to about $12$ swings, so the swings have been counted wrongly.
  - fi-easy: Kirjoitin todennäköisen syyn: $16{,}8\,\text{s}$ vastaa noin $12$ heilahdusta. Heilahdukset on siis laskettu väärin.

**a3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että tulos jätetään pois vasta, kun syy on varmistettu, ja poisjättö perusteluineen kirjataan.
- en: States that the result is left out only once the cause has been confirmed, and that leaving it out is recorded with the reasons.
- fi-easy: Toteaa, että tulos jätetään pois vasta, kun syy on varmistettu. Poisjättö ja sen perustelu kirjataan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että tulos jätetään pois vasta, kun syy on varmistettu, ja että poisjättö ja sen syy kirjataan.
  - en: I wrote that the result is left out only once the cause has been confirmed, and that leaving it out and the reason are recorded.
  - fi-easy: Kirjoitin, että tulos jätetään pois vasta, kun syy on varmistettu. Poisjättö ja sen syy kirjataan.

### Osa b (6 p; kohtia 4 → 6)

**b1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Viiden tuloksen keskiarvo $\bar{t}_{10} = 14{,}22\,\text{s}$.

**b2** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Vaihteluvälin puolikas $\Delta t_{10} = \tfrac{14{,}5\,\text{s} - 13{,}9\,\text{s}}{2} = 0{,}3\,\text{s}$.)*
- en: The uncertainty of the measurement has been estimated. *(detail: Half of the range is $\Delta t_{10} = \tfrac{14.5\,\text{s} - 13.9\,\text{s}}{2} = 0.3\,\text{s}$.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Epävarmuus on vaihteluvälin puolikas: $\Delta t_{10} = \tfrac{14{,}5\,\text{s} - 13{,}9\,\text{s}}{2} = 0{,}3\,\text{s}$.)*

Ehdotus:
- ☐ rasti 1 (avain `uncertainty`)
  - fi: Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina) ja sanoin, mistä se tulee. *(detail: Vaihteluvälin puolikas $\Delta t_{10} = \tfrac{14{,}5\,\text{s} - 13{,}9\,\text{s}}{2} = 0{,}3\,\text{s}$.)*
  - en: I wrote a size for the uncertainty of the measurement (for example ± or a percentage) and said where it comes from. *(detail: Half of the range is $\Delta t_{10} = \tfrac{14.5\,\text{s} - 13.9\,\text{s}}{2} = 0.3\,\text{s}$.)*
  - fi-easy: Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina). Sanoin myös, mistä se tulee. *(detail: Epävarmuus on vaihteluvälin puolikas: $\Delta t_{10} = \tfrac{14{,}5\,\text{s} - 13{,}9\,\text{s}}{2} = 0{,}3\,\text{s}$.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Jätin tuloksen $16{,}8\,\text{s}$ pois keskiarvosta ja epävarmuudesta.
  - en: I left the result $16.8\,\text{s}$ out of the mean and the uncertainty.
  - fi-easy: Jätin tuloksen $16{,}8\,\text{s}$ pois keskiarvosta ja epävarmuudesta.

**b3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Jakaa sekä keskiarvon että epävarmuuden kymmenellä: $T = \tfrac{t_{10}}{10}$.
- en: Divides both the mean and the uncertainty by ten: $T = \tfrac{t_{10}}{10}$.
- fi-easy: Jakaa sekä keskiarvon että epävarmuuden kymmenellä: $T = \tfrac{t_{10}}{10}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Jaoin sekä keskiarvon että epävarmuuden kymmenellä. *(detail: $T = \tfrac{t_{10}}{10}$)*
  - en: I divided both the mean and the uncertainty by ten. *(detail: $T = \tfrac{t_{10}}{10}$)*
  - fi-easy: Jaoin sekä keskiarvon että epävarmuuden kymmenellä. *(detail: $T = \tfrac{t_{10}}{10}$)*

**b4** · nyt 2 p, avain `units_precision` → 2 rastia à 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $T = (1{,}42 \pm 0{,}03)\,\text{s}$: epävarmuus yhdellä merkitsevällä numerolla ja tulos samaan desimaaliin.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $T = (1.42 \pm 0.03)\,\text{s}$: the uncertainty to one significant figure and the result to the same decimal place.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $T = (1{,}42 \pm 0{,}03)\,\text{s}$: epävarmuus on yhdellä merkitsevällä numerolla, ja tulos on pyöristetty samaan desimaaliin.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin epävarmuuden yhdellä merkitsevällä numerolla.
  - en: I wrote the uncertainty with one significant figure.
  - fi-easy: Kirjoitin epävarmuuden yhdellä merkitsevällä numerolla.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Pyöristin tuloksen samaan desimaaliin kuin epävarmuuden ja kirjoitin yksikön. *(detail: $T = (1{,}42 \pm 0{,}03)\,\text{s}$)*
  - en: I rounded the result to the same decimal place as the uncertainty and wrote the unit. *(detail: $T = (1.42 \pm 0.03)\,\text{s}$)*
  - fi-easy: Pyöristin tuloksen samaan desimaaliin kuin epävarmuuden. Kirjoitin myös yksikön. *(detail: $T = (1{,}42 \pm 0{,}03)\,\text{s}$)*

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Ajanoton suurin virhelähde on reaktioaika kellon käynnistyksessä ja pysäytyksessä.
- en: The biggest source of error in timing is the reaction time when starting and stopping the clock.
- fi-easy: Ajanoton suurin virhelähde on reaktioaika eli viive, jolla ihminen käynnistää ja pysäyttää kellon.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että ajanoton suurin virhelähde on reaktioaika kellon käynnistyksessä ja pysäytyksessä.
  - en: I wrote that the biggest source of error in timing is the reaction time when starting and stopping the clock.
  - fi-easy: Kirjoitin, että suurin virhelähde on reaktioaika. Se on viive, kun käynnistän ja pysäytän kellon.

**c2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Reaktioajan aiheuttama virhe on suunnilleen yhtä suuri mitattiinpa yksi tai kymmenen heilahdusta.
- en: The error caused by the reaction time is about the same whether one or ten swings are measured.
- fi-easy: Reaktioajan aiheuttama virhe on suunnilleen yhtä suuri, mitattiinpa yksi tai kymmenen heilahdusta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että reaktioajan virhe on suunnilleen yhtä suuri, mitattiinpa yksi tai kymmenen heilahdusta.
  - en: I wrote that the error from the reaction time is about the same whether one or ten swings are measured.
  - fi-easy: Kirjoitin, että reaktioajan virhe on suunnilleen sama, mitattiinpa yksi tai kymmenen heilahdusta.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Kun pidempi aika jaetaan kymmenellä, virhe yhtä heilahdusta kohti pienenee kymmenesosaan.
- en: When the longer time is divided by ten, the error per swing becomes one tenth.
- fi-easy: Kun pidempi aika jaetaan kymmenellä, virhe yhtä heilahdusta kohti pienenee kymmenesosaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, että kymmenellä jaettaessa virhe yhtä heilahdusta kohti pienenee kymmenesosaan.
  - en: I wrote that when the time is divided by ten, the error per swing becomes one tenth.
  - fi-easy: Kirjoitin, että kun aika jaetaan kymmenellä, virhe yhtä heilahdusta kohti pienenee kymmenesosaan.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Virhe on systemaattinen, koska se siirtää kaikkia tuloksia samaan suuntaan.
- en: The error is systematic because it shifts all the results in the same direction.
- fi-easy: Virhe on systemaattinen, koska se siirtää kaikkia tuloksia samaan suuntaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että virhe on systemaattinen, koska se siirtää kaikkia tuloksia samaan suuntaan.
  - en: I wrote that the error is systematic because it shifts all the results in the same direction.
  - fi-easy: Kirjoitin, että virhe on systemaattinen. Se siirtää kaikkia tuloksia samaan suuntaan.

**d2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Toistaminen ei paljasta eikä poista virhettä, sillä tulosten hajonta ei kasva.
- en: Repeating does not reveal or remove the error, because the spread of the results does not grow.
- fi-easy: Toistaminen ei paljasta eikä poista virhettä, koska tulosten hajonta ei kasva.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, ettei toistaminen paljasta eikä poista virhettä, koska tulosten hajonta ei kasva.
  - en: I wrote that repeating does not reveal or remove the error, because the spread of the results does not grow.
  - fi-easy: Kirjoitin, että toistaminen ei paljasta eikä poista virhettä. Tulosten hajonta ei kasva.

**d3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Virhe huomataan vertaamalla toiseen menetelmään tai vertailuarvoon, esimerkiksi videolta mitattuun aikaan.
- en: The error is noticed by comparing with another method or a reference value, for example a time measured from a video.
- fi-easy: Virhe huomataan vertaamalla toiseen menetelmään tai vertailuarvoon, esimerkiksi videolta mitattuun aikaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että virhe huomataan vertaamalla toiseen menetelmään tai vertailuarvoon, esimerkiksi videolta mitattuun aikaan.
  - en: I wrote that the error is noticed by comparing with another method or a reference value, for example a time measured from a video.
  - fi-easy: Kirjoitin, että virhe huomataan vertaamalla toiseen menetelmään tai vertailuarvoon, esimerkiksi videolta mitattuun aikaan.


## fy1-k5 · Mistä ruuvit on tehty? (FY1 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\rho = \tfrac{m}{V}$, ja ruuvien tilavuus on lukemien erotus.

**a2** · nyt 2 p, avain `units_precision` → 2 rastia à 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $1\,\text{ml} = 1\,\text{cm}^3$; $\rho \approx 7{,}7\,\text{g/cm}^3$.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $1\,\text{ml} = 1\,\text{cm}^3$; $\rho \approx 7.7\,\text{g/cm}^3$.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $1\,\text{ml} = 1\,\text{cm}^3$, ja $\rho \approx 7{,}7\,\text{g/cm}^3$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Muunsin tilavuuden yksikön: $1\,\text{ml} = 1\,\text{cm}^3$.
  - en: I converted the unit of volume: $1\,\text{ml} = 1\,\text{cm}^3$.
  - fi-easy: Muunsin tilavuuden yksikön: $1\,\text{ml} = 1\,\text{cm}^3$.
- ☐ rasti 2 (avain `units_precision`)
  - fi: Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: $\rho \approx 7{,}7\,\text{g/cm}^3$)*
  - en: I wrote the unit in the answer and rounded the answer to the precision of the data. *(detail: $\rho \approx 7.7\,\text{g/cm}^3$)*
  - fi-easy: Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: $\rho \approx 7{,}7\,\text{g/cm}^3$)*

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tiheys on metallien tiheyksien välillä.

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että ruuvit ovat todennäköisimmin terästä.
- en: Concludes that the screws are most probably steel.
- fi-easy: Päättelee, että ruuvit ovat todennäköisimmin terästä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ruuvit ovat todennäköisimmin terästä.
  - en: I wrote that the screws are most probably steel.
  - fi-easy: Kirjoitin, että ruuvit ovat todennäköisimmin terästä.

**b2** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee vertaamalla tulosta taulukon arvoihin: teräksen tiheys on lähimpänä.
- en: Justifies by comparing the result with the values in the table: the density of steel is the closest.
- fi-easy: Perustelee vertaamalla tulosta taulukon arvoihin: teräksen tiheys on lähimpänä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Vertasin tulosta taulukon arvoihin ja kirjoitin, että teräksen tiheys on lähimpänä.
  - en: I compared the result with the values in the table and wrote that the density of steel is the closest.
  - fi-easy: Vertasin tulosta taulukon arvoihin. Kirjoitin, että teräksen tiheys on lähimpänä.

**b3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että alumiini on selvästi poissuljettu, koska sen tiheys on noin kolmasosa.
- en: States that aluminium is clearly ruled out because its density is about a third.
- fi-easy: Toteaa, että alumiini on selvästi poissuljettu eli se ei käy, koska sen tiheys on noin kolmasosa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, että alumiini ei käy, koska sen tiheys on vain noin kolmasosa.
  - en: I wrote that aluminium is ruled out because its density is only about a third.
  - fi-easy: Kirjoitin, että alumiini ei käy, koska sen tiheys on vain noin kolmasosa.

### Osa c (4 p; kohtia 3 → 4)

**c1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Tilavuuden epävarmuus on kahden lukeman epävarmuuksien summa $1{,}0\,\text{ml}$, joten $V$ on $11{,}5$–$13{,}5\,\text{cm}^3$.)*
- en: The uncertainty of the measurement has been estimated. *(detail: The uncertainty of the volume is the sum of the uncertainties of the two readings, $1.0\,\text{ml}$, so $V$ is $11.5$–$13.5\,\text{cm}^3$.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Tilavuuden epävarmuus on kahden lukeman epävarmuuksien summa $1{,}0\,\text{ml}$, joten $V$ on $11{,}5$–$13{,}5\,\text{cm}^3$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Laskin tilavuuden epävarmuudeksi kahden lukeman epävarmuuksien summan $1{,}0\,\text{ml}$.
  - en: I calculated the uncertainty of the volume as the sum of the uncertainties of the two readings, $1.0\,\text{ml}$.
  - fi-easy: Laskin tilavuuden epävarmuuden. Se on kahden lukeman epävarmuuksien summa $1{,}0\,\text{ml}$.
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Kirjoitin tilavuuden vaihteluvälin $11{,}5$–$13{,}5\,\text{cm}^3$.
  - en: I wrote the range of the volume, $11.5$–$13.5\,\text{cm}^3$.
  - fi-easy: Kirjoitin, että tilavuus on välillä $11{,}5$–$13{,}5\,\text{cm}^3$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tiheys on todennäköisesti välillä $7{,}1$–$8{,}3\,\text{g/cm}^3$.

**c3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Messingin $8{,}5\,\text{g/cm}^3$ on juuri välin ulkopuolella: messinki on epätodennäköinen mutta niukasti, ja varma erottelu vaatisi tarkemman mittauksen.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Käytetään enemmän ruuveja, jolloin tilavuuden muutos on suurempi ja sen suhteellinen epävarmuus pienempi.
- en: Use more screws, so the change in volume is greater and its relative uncertainty smaller.
- fi-easy: Käytetään enemmän ruuveja. Silloin tilavuuden muutos on suurempi ja sen suhteellinen epävarmuus pienempi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Ehdotin, että käytetään enemmän ruuveja, jolloin tilavuuden suhteellinen epävarmuus pienenee.
  - en: I suggested using more screws, which makes the relative uncertainty of the volume smaller.
  - fi-easy: Ehdotin, että käytetään enemmän ruuveja. Silloin tilavuuden suhteellinen epävarmuus pienenee.

**d2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Käytetään kapeampaa mittalasia, jossa on tiheämpi asteikko.
- en: Use a narrower measuring cylinder with a denser scale.
- fi-easy: Käytetään kapeampaa mittalasia, jossa on tiheämpi asteikko.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Ehdotin kapeampaa mittalasia, jossa on tiheämpi asteikko.
  - en: I suggested a narrower measuring cylinder with a finer scale.
  - fi-easy: Ehdotin kapeampaa mittalasia, jossa on tiheämpi asteikko.

**d3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Huolehditaan, ettei ruuveihin jää ilmakuplia ja että ne punnitaan kuivina.
- en: Make sure that no air bubbles stay on the screws and that they are weighed dry.
- fi-easy: Huolehditaan, ettei ruuveihin jää ilmakuplia ja että ruuvit punnitaan kuivina.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että ruuveihin ei saa jäädä ilmakuplia ja että ne punnitaan kuivina.
  - en: I wrote that no air bubbles may stay on the screws and that they are weighed dry.
  - fi-easy: Kirjoitin, että ruuveihin ei saa jäädä ilmakuplia. Ruuvit punnitaan kuivina.


## fy1-k6 · Pallo ja kahvinsuodatin (FY1 esimerkkikoe)

### Osa a (6 p; kohtia 4 → 6)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · nyt 2 p, avain `graph_points` → 2 rastia à 1 p

Nykyinen:
- fi: Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. *(detail: Kahden kappaleen pisteet on erotettu toisistaan värillä tai merkillä.)*
- en: Each measurement is marked as a separate point in the right place. *(detail: The points of the two objects are distinguished by colour or marker.)*
- fi-easy: Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. *(detail: Kahden kappaleen pisteet on erotettu toisistaan värillä tai merkillä.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_points`)
  - fi: Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan kohtaan.
  - en: I marked each measurement as its own point in the right place.
  - fi-easy: Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan paikkaan.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Erotin pallon ja suodattimen pisteet toisistaan värillä tai merkillä.
  - en: I distinguished the points of the ball and the filter by colour or marker.
  - fi-easy: Erotin pallon ja suodattimen pisteet värillä tai merkillä.

**a3** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Pallon pisteisiin on sovitettu origon kautta kulkeva suora, suodattimen pisteisiin kaareva käyrä eikä suoraa.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A line through the origin has been fitted to the points of the ball, and a curve, not a line, to the points of the filter.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Pallon pisteisiin on sovitettu origon kautta kulkeva suora. Suodattimen pisteisiin on sovitettu kaareva käyrä eikä suora.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Sovitin pallon pisteisiin origon kautta kulkevan suoran.
  - en: I fitted a straight line through the origin to the points of the ball.
  - fi-easy: Sovitin pallon pisteisiin suoran, joka kulkee origon kautta.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Sovitin suodattimen pisteisiin kaarevan käyrän enkä piirtänyt suoraa tai murtoviivaa.
  - en: I fitted a curve to the points of the filter, not a straight line or a broken line.
  - fi-easy: Sovitin suodattimen pisteisiin kaarevan käyrän. En piirtänyt suoraa enkä murtoviivaa.

**a4** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Kuvaajasta näkyy, että suodattimen nopeuden kasvu hidastuu ja nopeus lähestyy vakioarvoa.
- en: The graph shows that the increase in the filter's speed slows down and the speed approaches a constant value.
- fi-easy: Kuvaajasta näkyy, että suodattimen nopeuden kasvu hidastuu ja nopeus lähestyy vakioarvoa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Piirsin suodattimen käyrän niin, että nopeuden kasvu hidastuu ja nopeus lähestyy vakioarvoa.
  - en: I drew the filter's curve so that the increase in speed slows down and the speed approaches a constant value.
  - fi-easy: Piirsin suodattimen käyrän: nopeuden kasvu hidastuu, ja nopeus lähestyy vakioarvoa.

### Osa b (5 p; kohtia 5 → 5)

**b1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v = gt$, joten $g$ on suoran kulmakerroin.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $g \approx 9{,}7\,\text{m/s}^2$.

**b5** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ero on noin $1\,\%$: ilmanvastus on pallolle pieni, ja ero mahtuu videoanalyysin tarkkuuteen.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Syy on ilmanvastus.
- en: The cause is air resistance.
- fi-easy: Syy on ilmanvastus.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ero johtuu ilmanvastuksesta.
  - en: I wrote that the difference is caused by air resistance.
  - fi-easy: Kirjoitin, että ero johtuu ilmanvastuksesta.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Suodatin on kevyt ja leveä, joten ilmanvastus vaikuttaa siihen paljon enemmän kuin palloon (myös: kevyt pinta-alaansa nähden).
- en: The filter is light and wide, so air resistance affects it much more than the ball (also accepted: light for its area).
- fi-easy: Suodatin on kevyt ja leveä, joten ilmanvastus vaikuttaa siihen paljon enemmän kuin palloon. Vastaus voi sanoa myös, että suodatin on kevyt pinta-alaansa nähden.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ilmanvastus vaikuttaa kevyeen ja leveään suodattimeen paljon enemmän kuin palloon (tai: suodatin on kevyt pinta-alaansa nähden).
  - en: I wrote that air resistance affects the light, wide filter much more than the ball (or: the filter is light for its area).
  - fi-easy: Kirjoitin, että suodatin on kevyt ja leveä, joten ilmanvastus vaikuttaa siihen paljon enemmän kuin palloon. Tai: se on kevyt pinta-alaansa nähden.

**c3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Alussa nopeus on pieni ja kappaleet kiihtyvät lähes samoin; nopeuden kasvaessa ilmanvastus kasvaa ja suodattimen nopeuden kasvu hidastuu.
- en: At first the speed is small and the objects accelerate almost alike; as the speed grows, air resistance grows and the increase in the filter's speed slows down.
- fi-easy: Alussa nopeus on pieni ja kappaleet kiihtyvät lähes samoin. Kun nopeus kasvaa, ilmanvastus kasvaa, ja suodattimen nopeuden kasvu hidastuu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että alussa kappaleet kiihtyvät lähes samoin, mutta nopeuden kasvaessa ilmanvastus kasvaa ja suodattimen nopeuden kasvu hidastuu.
  - en: I wrote that at first the objects accelerate almost alike, but as the speed grows, air resistance grows and the filter's speed increases more slowly.
  - fi-easy: Kirjoitin, että alussa kappaleet kiihtyvät lähes samoin. Kun nopeus kasvaa, ilmanvastus kasvaa ja suodatin kiihtyy vähemmän.

**c4** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Suodattimen nopeus lähestyy vakioarvoa noin $1{,}5\,\text{m/s}$, eikä malli $v = gt$ kuvaa sen liikettä.
- en: The filter's speed approaches a constant value of about $1.5\,\text{m/s}$, and the model $v = gt$ does not describe its motion.
- fi-easy: Suodattimen nopeus lähestyy vakioarvoa noin $1{,}5\,\text{m/s}$, eikä malli $v = gt$ kuvaa sen liikettä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Kirjoitin, että suodattimen nopeus lähestyy vakioarvoa noin $1{,}5\,\text{m/s}$, joten malli $v = gt$ ei kuvaa sen liikettä.
  - en: I wrote that the filter's speed approaches a constant value of about $1.5\,\text{m/s}$, so the model $v = gt$ does not describe its motion.
  - fi-easy: Kirjoitin, että suodattimen nopeus lähestyy arvoa noin $1{,}5\,\text{m/s}$. Malli $v = gt$ ei kuvaa sen liikettä.

### Osa d (5 p; kohtia 4 → 5)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v = gt$ b-kohdan kiihtyvyydellä (myös $9{,}81\,\text{m/s}^2$ hyväksytään).

**d2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $1\,\text{m/s} = 3{,}6\,\text{km/h}$; $v \approx 42\,\text{km/h}$.

**d3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**d4** · nyt 2 p, avain `assumptions` → 2 rastia à 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Ennuste on mittausalueen ulkopuolella: kolminkertaisella nopeudella ilmanvastus on pallollekin suurempi, joten todellinen nopeus on jonkin verran pienempi.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: The prediction is outside the measuring range: at three times the speed air resistance is greater even for the ball, so the real speed is somewhat smaller.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Ennuste on mittausalueen ulkopuolella: kolminkertaisella nopeudella ilmanvastus on pallollekin suurempi, joten todellinen nopeus on jonkin verran pienempi.)*

Ehdotus:
- ☐ rasti 1 (avain `assumptions` (poikkeaa suunnitelman kohdasta 3.1, odottaa opettajaa))
  - fi: Kirjoitin oletuksen sekä sen, miten ja miksi se vaikuttaa tulokseen. *(detail: Kolminkertaisella nopeudella ilmanvastus on pallollekin suurempi, joten todellinen nopeus on jonkin verran pienempi.)*
  - en: I wrote down the assumption and how and why it affects the result. *(detail: At three times the speed air resistance is greater even for the ball, so the real speed is somewhat smaller.)*
  - fi-easy: Kirjoitin oletuksen. Kirjoitin myös, miten ja miksi se vaikuttaa tulokseen. *(detail: Kolminkertaisella nopeudella ilmanvastus on pallollekin suurempi. Siksi todellinen nopeus on jonkin verran pienempi.)*
- ☐ rasti 2 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että ennuste on mittausalueen ulkopuolella.
  - en: I wrote that the prediction is outside the measuring range.
  - fi-easy: Kirjoitin, että ennuste on mitatun alueen ulkopuolella.


## fy1-k7 · Paperiarkin paksuus (FY1 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Mitataan arkkipinon paksuus eikä yksittäisen arkin, koska viivoittimen lukematarkkuus on noin $1\,\text{mm}$ ja arkki on paljon ohuempi.
- en: Measures the thickness of a stack of sheets, not a single sheet, because the reading precision of the ruler is about $1\,\text{mm}$ and a sheet is much thinner.
- fi-easy: Mitataan arkkipinon paksuus eikä yksittäisen arkin paksuutta. Viivoittimen lukematarkkuus on noin $1\,\text{mm}$, ja arkki on paljon ohuempi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että mitataan arkkipinon paksuus, koska yksi arkki on paljon ohuempi kuin viivoittimen lukematarkkuus (noin $1\,\text{mm}$).
  - en: I wrote that the thickness of a stack is measured, because one sheet is much thinner than the reading precision of the ruler (about $1\,\text{mm}$).
  - fi-easy: Kirjoitin, että mitataan arkkipinon paksuus. Yksi arkki on paljon ohuempi kuin viivoittimen tarkkuus (noin $1\,\text{mm}$).

**a2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Pinon paksuus jaetaan arkkien määrällä, jolloin suhteellinen epävarmuus pienenee.
- en: Divides the thickness of the stack by the number of sheets, so the relative uncertainty becomes smaller.
- fi-easy: Pinon paksuus jaetaan arkkien määrällä. Silloin suhteellinen epävarmuus pienenee.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, että pinon paksuus jaetaan arkkien määrällä, jolloin suhteellinen epävarmuus pienenee.
  - en: I wrote that the thickness of the stack is divided by the number of sheets, which makes the relative uncertainty smaller.
  - fi-easy: Kirjoitin, että pinon paksuus jaetaan arkkien määrällä. Silloin suhteellinen epävarmuus pienenee.

**a3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Pino puristetaan joka kerta samalla tavalla tasaiseksi, jotta väliin jäävä ilma ei muuta tulosta.
- en: Presses the stack flat in the same way every time so that the air between the sheets does not change the result.
- fi-easy: Pino puristetaan joka kerta samalla tavalla tasaiseksi. Näin väliin jäävä ilma ei muuta tulosta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että pino puristetaan joka kerta samalla tavalla tasaiseksi. *(detail: Näin väliin jäävä ilma ei muuta tulosta.)*
  - en: I wrote that the stack is pressed flat in the same way every time. *(detail: Then the air between the sheets does not change the result.)*
  - fi-easy: Kirjoitin, että pino puristetaan joka kerta samalla tavalla tasaiseksi. *(detail: Näin väliin jäävä ilma ei muuta tulosta.)*

**a4** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Mitataan usealla arkkimäärällä ja määritetään paksuus kuvaajan kulmakertoimesta, jolloin poikkeava tulos näkyy.
- en: Measures several numbers of sheets and determines the thickness from the slope of a graph, so an outlier shows.
- fi-easy: Mitataan usealla arkkimäärällä, ja paksuus määritetään kuvaajan kulmakertoimesta. Silloin poikkeava tulos näkyy.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että mitataan usealla arkkimäärällä ja paksuus määritetään kuvaajan kulmakertoimesta. *(detail: Kuvaajasta myös poikkeava tulos näkyy.)*
  - en: I wrote that several numbers of sheets are measured and the thickness is found from the slope of a graph. *(detail: A graph also shows an outlier.)*
  - fi-easy: Kirjoitin, että mitataan usealla arkkimäärällä. Paksuus saadaan kuvaajan kulmakertoimesta. *(detail: Kuvaajasta näkyy myös poikkeava tulos.)*

### Osa b (6 p; kohtia 4 → 6)

**b1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**b2** · nyt 2 p, avain `graph_points` → 2 rastia à 1 p

Nykyinen:
- fi: Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen.
- en: Each measurement is marked as a separate point in the right place.
- fi-easy: Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen.

Ehdotus:
- ☐ rasti 1 (avain `graph_points`)
  - fi: Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan kohtaan.
  - en: I marked each measurement as its own point in the right place.
  - fi-easy: Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan paikkaan.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Aloitin molemmat akselit nollasta, joten origo näkyy kuvaajassa.
  - en: I started both axes from zero, so the origin is visible on the graph.
  - fi-easy: Aloitin molemmat akselit nollasta. Origo näkyy kuvaajassa.

**b3** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Suora kulkee pisteiden joukon keskeltä.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: The line passes through the middle of the set of points.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Suora kulkee pisteiden joukon keskeltä.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`)
  - fi: Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi.
  - en: I drew a straight line or curve that fits the points and did not join the points into a broken line.
  - fi-easy: Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin suoran pisteiden joukon keskeltä, niin että pisteitä jää sen molemmin puolin tai ne ovat suoralla.
  - en: I drew the line through the middle of the points, so that points lie on both sides of it or on it.
  - fi-easy: Piirsin suoran pisteiden joukon keskeltä. Pisteet ovat suoralla tai sen molemmin puolin.

**b4** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että suoran kuuluu kulkea origon kautta: nollan arkin pino on nollan paksuinen, ja pisteet sopivat tähän epävarmuuden rajoissa.
- en: Justifies that the line should pass through the origin: a stack of zero sheets has zero thickness, and the points fit this within the uncertainty.
- fi-easy: Perustelee, että suoran kuuluu kulkea origon kautta: nollan arkin pino on nollan paksuinen. Toteaa, että pisteet sopivat tähän epävarmuuden rajoissa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että suoran kuuluu kulkea origon kautta, koska nollan arkin pino on nollan paksuinen ja pisteet sopivat tähän epävarmuuden rajoissa.
  - en: I wrote that the line should pass through the origin, because a stack of zero sheets has zero thickness and the points fit this within the uncertainty.
  - fi-easy: Kirjoitin, että suora kulkee origon kautta. Nollan arkin pinon paksuus on nolla, ja pisteet sopivat tähän epävarmuuden rajoissa.

### Osa c (5 p; kohtia 3 → 5)

**c1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin origosta ja kaukana siitä olevasta suoran pisteestä, esimerkiksi $\tfrac{51\,\text{mm}}{500}$.

**c2** · nyt 2 p, avain `units_precision` → 2 rastia à 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $0{,}102\,\text{mm} = 102\,\mu\text{m}$.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $0.102\,\text{mm} = 102\,\mu\text{m}$.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $0{,}102\,\text{mm} = 102\,\mu\text{m}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Muunsin tuloksen mikrometreiksi. *(detail: $0{,}102\,\text{mm} = 102\,\mu\text{m}$)*
  - en: I converted the result to micrometres. *(detail: $0.102\,\text{mm} = 102\,\mu\text{m}$)*
  - fi-easy: Muunsin tuloksen mikrometreiksi. *(detail: $0{,}102\,\text{mm} = 102\,\mu\text{m}$)*
- ☐ rasti 2 (avain `units_precision`)
  - fi: Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan.
  - en: I wrote the unit in the answer and rounded the answer to the precision of the data.
  - fi-easy: Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan.

**c3** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Annettu lukeman epävarmuus $1\,\text{mm}$ jaettuna $500$ arkilla on $2\,\mu\text{m}$: $d = (102 \pm 2)\,\mu\text{m}$.)*
- en: The uncertainty of the measurement has been estimated. *(detail: The given reading uncertainty $1\,\text{mm}$ divided by $500$ sheets is $2\,\mu\text{m}$: $d = (102 \pm 2)\,\mu\text{m}$.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Annettu lukeman epävarmuus $1\,\text{mm}$ jaetaan $500$ arkilla, jolloin saadaan $2\,\mu\text{m}$. Tulos on $d = (102 \pm 2)\,\mu\text{m}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Jaoin lukeman epävarmuuden $1\,\text{mm}$ arkkien määrällä $500$. *(detail: $2\,\mu\text{m}$)*
  - en: I divided the reading uncertainty $1\,\text{mm}$ by the number of sheets, $500$. *(detail: $2\,\mu\text{m}$)*
  - fi-easy: Jaoin lukeman epävarmuuden $1\,\text{mm}$ arkkien määrällä $500$. *(detail: $2\,\mu\text{m}$)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Kirjoitin yhden arkin paksuuden epävarmuuksineen muodossa $d \pm \Delta d$. *(detail: $d = (102 \pm 2)\,\mu\text{m}$)*
  - en: I wrote the thickness of one sheet with its uncertainty in the form $d \pm \Delta d$. *(detail: $d = (102 \pm 2)\,\mu\text{m}$)*
  - fi-easy: Kirjoitin yhden arkin paksuuden epävarmuuksineen muodossa $d \pm \Delta d$. *(detail: $d = (102 \pm 2)\,\mu\text{m}$)*

### Osa d (5 p; kohtia 5 → 5)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Yhden neliömetrin arkin tilavuus on $V = 1\,\text{m}^2 \cdot d$.
- en: The volume of a sheet of one square metre is $V = 1\,\text{m}^2 \cdot d$.
- fi-easy: Yhden neliömetrin kokoisen arkin tilavuus on $V = 1\,\text{m}^2 \cdot d$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin yhden neliömetrin arkin tilavuudeksi $V = 1\,\text{m}^2 \cdot d$.
  - en: I wrote the volume of a sheet of one square metre as $V = 1\,\text{m}^2 \cdot d$.
  - fi-easy: Kirjoitin yhden neliömetrin arkin tilavuudeksi $V = 1\,\text{m}^2 \cdot d$.

**d2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\rho = \tfrac{m}{V}$.

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $102\,\mu\text{m} = 1{,}02 \cdot 10^{-4}\,\text{m}$ ja $80\,\text{g} = 0{,}080\,\text{kg}$; $\rho \approx 780\,\text{kg/m}^3$.

**d4** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**d5** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tiheys on pienempi kuin veden $1000\,\text{kg/m}^3$, koska paperin kuitujen välissä on ilmaa.


## fy2-s1 · Kaupunki luopuu hiilivoimasta (FY2 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Yhden voimalan vuosienergia $E_1 = k \cdot P_\text{n} \cdot t$ ja voimaloiden määrä $N = E : E_1$. Päästö $m = e \cdot E$, ja energia on muunnettu kilowattitunneiksi: $380\,\text{GWh} = 380 \cdot 10^{6}\,\text{kWh}$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$
\begin{aligned}
E_1 &= 0{,}32 \cdot 5{,}0\,\text{MW} \\
&\cdot 8760\,\text{h} \\
&\approx 14{,}0\,\text{GWh}
\end{aligned}
$$ ja $N \approx 27{,}1$, joka pyöristetään ylöspäin $28$ voimalaan: $27$ voimalaa tuottaisi liian vähän.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kivihiili $3{,}1 \cdot 10^{5}\,\text{t}$, maakaasu $1{,}9 \cdot 10^{5}\,\text{t}$ ja tuulivoima $4{,}2 \cdot 10^{3}\,\text{t}$ vuodessa, tonneina tai kilogrammoina.

**a4** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Vertaa vaihtoehtoja: maakaasu pienentää päästöä noin $40\,\%$, tuulivoima noin $99\,\%$.
- en: Compares the alternatives: natural gas reduces the emission by about $40\,\%$, wind power by about $99\,\%$.
- fi-easy: Vertaa vaihtoehtoja: maakaasu pienentää päästöä noin $40\,\%$, tuulivoima noin $99\,\%$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Vertasin vaihtoehtoja ja kirjoitin, että maakaasu pienentää päästöä noin $40\,\%$ ja tuulivoima noin $99\,\%$.
  - en: I compared the alternatives and wrote that natural gas reduces the emission by about $40\,\%$ and wind power by about $99\,\%$.
  - fi-easy: Vertasin vaihtoehtoja. Kirjoitin, että maakaasu pienentää päästöä noin $40\,\%$ ja tuulivoima noin $99\,\%$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää vuodenaikataulukkoa: talven energia on $32\,\%$ tuulivoimaloiden vuosienergiasta ja $31\,\%$ kaupungin vuosikulutuksesta.
- en: Uses the seasonal table: the winter energy is $32\,\%$ of the annual energy of the wind turbines and $31\,\%$ of the city's annual consumption.
- fi-easy: Käyttää vuodenaikataulukkoa: talven energia on $32\,\%$ tuulivoimaloiden vuosienergiasta ja $31\,\%$ kaupungin vuosikulutuksesta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Luin vuodenaikataulukosta talven osuudet: $32\,\%$ tuulivoiman vuosienergiasta ja $31\,\%$ kaupungin vuosikulutuksesta.
  - en: I read the winter shares from the seasonal table: $32\,\%$ of the annual wind energy and $31\,\%$ of the city's annual consumption.
  - fi-easy: Luin vuodenaikataulukosta talven osuudet: $32\,\%$ tuulivoiman vuosienergiasta ja $31\,\%$ kaupungin kulutuksesta.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Keskiteho $P = E : t$, missä $t = 90 \cdot 24\,\text{h} = 2160\,\text{h}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tuulivoimaloiden keskiteho talvella $\approx 58\,\text{MW}$ ja kaupungin keskimääräinen tarve $\approx 55\,\text{MW}$.

**b4** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että talven energia riittää keskimäärin, mutta tyynenä pakkasiltana tuulivoimaloiden yhteisteho voi jäädä alle $7\,\text{MW}$:n, kun tarve on $80\,\text{MW}$, joten muualta tarvitaan yli $73\,\text{MW}$.
- en: Concludes that the winter energy is enough on average, but on a calm, frosty evening the combined output of the wind turbines can fall below $7\,\text{MW}$ when the demand is $80\,\text{MW}$, so more than $73\,\text{MW}$ is needed from elsewhere.
- fi-easy: Päättelee, että talven energia riittää keskimäärin. Tyynenä pakkasiltana tuulivoimaloiden yhteisteho voi jäädä alle $7\,\text{MW}$:n, vaikka tarve on $80\,\text{MW}$. Silloin muualta tarvitaan yli $73\,\text{MW}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että talven energia riittää keskimäärin, mutta tyynenä pakkasiltana tarvitaan muualta yli $73\,\text{MW}$. *(detail: Tyynenä pakkasiltana tuulivoimaloiden yhteisteho voi jäädä alle $7\,\text{MW}$:n, kun tarve on $80\,\text{MW}$.)*
  - en: I wrote that the winter energy is enough on average, but on a calm, frosty evening more than $73\,\text{MW}$ is needed from elsewhere. *(detail: On a calm, frosty evening the combined output of the turbines can fall below $7\,\text{MW}$ when the demand is $80\,\text{MW}$.)*
  - fi-easy: Kirjoitin, että talven energia riittää keskimäärin. Tyynenä pakkasiltana tarvitaan muualta yli $73\,\text{MW}$. *(detail: Tyynenä pakkasiltana tuulivoimaloiden yhteisteho voi jäädä alle $7\,\text{MW}$:n, vaikka tarve on $80\,\text{MW}$.)*

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää aineistoa: talvella aurinkovoimasta tulee vain noin $4\,\%$ vuoden energiasta (keskimäärin noin $7\,\text{MW}$), ja pimeänä iltana teho on nolla.
- en: Uses the material: in winter solar power gives only about $4\,\%$ of the annual energy (about $7\,\text{MW}$ on average), and on a dark evening the power is zero.
- fi-easy: Käyttää aineistoa: talvella aurinkovoimasta tulee vain noin $4\,\%$ vuoden energiasta (keskimäärin noin $7\,\text{MW}$). Pimeänä iltana teho on nolla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Käytin aineistoa ja kirjoitin, että talvella aurinko tuottaa vain noin $4\,\%$ vuoden energiasta (keskimäärin noin $7\,\text{MW}$) ja pimeänä iltana ei mitään.
  - en: I used the material and wrote that in winter solar power gives only about $4\,\%$ of the annual energy (about $7\,\text{MW}$ on average) and nothing on a dark evening.
  - fi-easy: Käytin aineistoa. Kirjoitin, että talvella aurinko tuottaa vain noin $4\,\%$ vuoden energiasta (keskimäärin noin $7\,\text{MW}$). Pimeänä iltana se ei tuota mitään.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Nimeää vähintään kaksi säädettävää tai tasaisesti tuottavaa vaihtoehtoa (maakaasu, biomassa, vesivoima, ydinvoima, verkosta ostettu sähkö).
- en: Names at least two controllable or steadily producing alternatives (natural gas, biomass, hydropower, nuclear power, electricity bought from the grid).
- fi-easy: Nimeää vähintään kaksi vaihtoehtoa, joiden tehoa voi säätää tai jotka tuottavat tasaisesti (maakaasu, biomassa, vesivoima, ydinvoima, verkosta ostettu sähkö).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Nimesin vähintään kaksi säädettävää tai tasaisesti tuottavaa vaihtoehtoa. *(detail: Esimerkiksi maakaasu, biomassa, vesivoima, ydinvoima tai verkosta ostettu sähkö.)*
  - en: I named at least two controllable or steadily producing alternatives. *(detail: For example natural gas, biomass, hydropower, nuclear power or electricity bought from the grid.)*
  - fi-easy: Nimesin vähintään kaksi vaihtoehtoa, joiden tehoa voi säätää tai jotka tuottavat tasaisesti. *(detail: Esimerkiksi maakaasu, biomassa, vesivoima, ydinvoima tai verkosta ostettu sähkö.)*

**c3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Kuvaa niiden rajoitukset ominaisuuksina eikä ehdottomina luokkina: esimerkiksi vesivoiman energia riippuu sateista, ydinvoimala käy tasaisesti mutta sen tehoa ei voi nostaa nimellistehoa suuremmaksi, ja verkosta ostettu sähkö riippuu muiden tuotannosta.
- en: Describes their limitations as properties rather than absolute categories: for example, the energy of hydropower depends on rainfall, a nuclear plant runs steadily but its power cannot be raised above the rated power, and electricity bought from the grid depends on the production of others.
- fi-easy: Kuvaa rajoitukset ominaisuuksina, ei ehdottomina luokkina. Esimerkiksi vesivoiman energia riippuu sateista. Ydinvoimala käy tasaisesti, mutta sen tehoa ei voi nostaa nimellistehoa suuremmaksi. Verkosta ostettu sähkö riippuu siitä, mitä muut tuottavat.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin kustakin nimeämästäni vaihtoehdosta, mikä sitä rajoittaa, enkä väittänyt sen säädön olevan rajatonta tai mahdotonta. *(detail: Esimerkiksi vesivoiman energia riippuu sateista, ydinvoimalan tehoa ei voi nostaa nimellistehoa suuremmaksi ja ostosähkö riippuu muiden tuotannosta.)*
  - en: For each alternative I named, I wrote what limits it, without claiming that its control is unlimited or impossible. *(detail: For example, the energy of hydropower depends on rainfall, the power of a nuclear plant cannot be raised above the rated power and bought electricity depends on others' production.)*
  - fi-easy: Kirjoitin jokaisesta nimeämästäni vaihtoehdosta, mikä rajoittaa sitä. En väittänyt, että sen säätö on rajatonta tai mahdotonta. *(detail: Esimerkiksi vesivoiman energia riippuu sateista. Ydinvoimalan tehoa ei voi nostaa nimellistehoa suuremmaksi. Ostosähkö riippuu muiden tuotannosta.)*

### Osa d (5 p; kohtia 5 → 5)

**d1** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Selvä suositus, joka kattaa vuoden energian ja joko kattaa talven huipputehon tai arvioi puuttuvan tehon ja kertoo, miten se hoidetaan. Pisteen saa perusteluista, ei valitusta tuotantotavasta.)*
- en: The conclusion answers the question and is based on the data. *(detail: A clear recommendation that covers the annual energy and either covers the winter peak power or estimates the missing power and says how it is handled. The point comes from the reasoning, not from the production method chosen.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Selvä suositus, joka kattaa vuoden energian. Suositus joko kattaa talven huipputehon tai arvioi puuttuvan tehon ja kertoo, miten se hoidetaan. Pisteen saa perusteluista, ei valitusta tuotantotavasta.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Selvä suositus, joka kattaa vuoden energian ja joko kattaa talven huipputehon tai kertoo puuttuvan tehon arvion ja sen, miten se hoidetaan. Valittu tuotantotapa ei vaikuta pisteeseen.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: A clear recommendation that covers the annual energy and either covers the winter peak power or gives an estimate of the missing power and how it is handled. The production method chosen does not affect the point.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Selvä suositus, joka kattaa vuoden energian. Se kattaa myös talven huipputehon, tai siinä on arvio puuttuvasta tehosta ja siitä, miten se hoidetaan. Valittu tuotantotapa ei vaikuta pisteeseen.)*

**d2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Osoittaa laskemalla, että suosituksen vuosienergia kattaa kulutuksen, ja laskee sen vuotuisen päästön ja vertaa sitä ainakin yhteen toiseen vaihtoehtoon.
- en: Shows by calculation that the annual energy of the recommendation covers the consumption, calculates its annual emission and compares it with at least one other alternative.
- fi-easy: Osoittaa laskemalla, että suosituksen vuosienergia kattaa kulutuksen. Laskee suosituksen vuotuisen päästön ja vertaa sitä ainakin yhteen toiseen vaihtoehtoon.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Näytin laskulla, että suosituksen vuosienergia kattaa kulutuksen, laskin sen päästön ja vertasin sitä ainakin yhteen toiseen vaihtoehtoon.
  - en: I showed by calculation that the annual energy of my recommendation covers the consumption, calculated its emission and compared it with at least one other alternative.
  - fi-easy: Näytin laskulla, että suosituksen energia riittää vuoden kulutukseen. Laskin sen päästön. Vertasin päästöä ainakin yhteen toiseen vaihtoehtoon.

**d3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää päästöjen lisäksi vähintään kahta muuta aineiston perustetta oikein (säädettävyys tai sääriippuvuus, maankäyttö, polttoaineen saatavuus, jäte, turvallisuus, rakentamisaika).
- en: Uses at least two other arguments from the material correctly besides emissions (controllability or weather dependence, land use, fuel availability, waste, safety, construction time).
- fi-easy: Käyttää päästöjen lisäksi vähintään kahta muuta aineiston perustetta oikein (tehon säätö tai sääriippuvuus, maankäyttö, polttoaineen saatavuus, jäte, turvallisuus, rakentamisaika).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Käytin päästöjen lisäksi vähintään kahta muuta aineiston tietoa suosituksen tukena. *(detail: Esimerkiksi säädettävyys tai sääriippuvuus, maankäyttö, polttoaineen saatavuus, jäte, turvallisuus tai rakentamisaika.)*
  - en: Besides emissions, I used at least two other facts from the material to support the recommendation. *(detail: For example controllability or weather dependence, land use, fuel availability, waste, safety or construction time.)*
  - fi-easy: Käytin päästöjen lisäksi vähintään kahta muuta aineiston tietoa suosituksen tukena. *(detail: Esimerkiksi tehon säätö tai sääriippuvuus, maankäyttö, polttoaineen saatavuus, jäte, turvallisuus tai rakentamisaika.)*

**d4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Esittää suosituksen vahvimman vastaperusteen ja vastaa siihen asiallisesti eikä väitä mitään tuotantotapaa päästöttömäksi.
- en: Presents the strongest counterargument to the recommendation and answers it properly, without claiming that any production method is emission-free.
- fi-easy: Esittää suosituksen vahvimman vastaperusteen ja vastaa siihen asiallisesti. Ei väitä mitään tuotantotapaa päästöttömäksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin suosituksen vahvimman vastaperusteen ja vastasin siihen väittämättä mitään tuotantotapaa päästöttömäksi.
  - en: I wrote the strongest counterargument to my recommendation and answered it without claiming that any production method is emission-free.
  - fi-easy: Kirjoitin suosituksen vahvimman vastaperusteen ja vastasin siihen. En väittänyt mitään tuotantotapaa päästöttömäksi.

**d5** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi käyttöaste ja vesivoiman energia ovat joka vuosi samat, kulutus pysyy ennallaan tai sähköä saa verkosta, ja oletuksen vaikutus suositukseen on kerrottu.


## fy2-s2 · Kaksi lähdettä samasta kysymyksestä (FY2 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Molemmista lähteistä on lähdemerkintä, josta julkaisun voi löytää (tekijä tai julkaisija, otsikko, julkaisuvuosi, verkko-osoite ja lukupäivä), ja kummankin lähteen luku on kirjoitettu suureineen ja yksiköineen.
- en: Both sources have a reference from which the publication can be found (author or publisher, title, year of publication, web address and date of reading), and the figure of each source has been written with its quantity and unit.
- fi-easy: Molemmista lähteistä on lähdemerkintä. Sen avulla julkaisun voi löytää. Siinä ovat tekijä tai julkaisija, otsikko, julkaisuvuosi, verkko-osoite ja lukupäivä. Kummankin lähteen luku on kirjoitettu suureineen ja yksiköineen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin kummastakin lähteestä lähdemerkinnän, jolla julkaisun voi löytää, sekä lähteen luvun suureineen ja yksiköineen. *(detail: Tekijä tai julkaisija, otsikko, julkaisuvuosi, verkko-osoite ja lukupäivä.)*
  - en: For both sources I wrote a reference from which the publication can be found, and the figure with its quantity and unit. *(detail: Author or publisher, title, year, web address and date of reading.)*
  - fi-easy: Kirjoitin kummastakin lähteestä lähdemerkinnän, jolla julkaisun voi löytää. Kirjoitin myös luvun, suureen ja yksikön. *(detail: Tekijä tai julkaisija, otsikko, julkaisuvuosi, verkko-osoite ja lukupäivä.)*

**a2** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Lähteillä on eri julkaisija, ja ne vastaavat samaan kysymykseen, johon vastataan luvulla.
- en: The sources have different publishers, and they answer the same question, which is answered with a number.
- fi-easy: Lähteillä on eri julkaisija. Lähteet vastaavat samaan kysymykseen. Kysymykseen vastataan luvulla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin kaksi eri julkaisijan lähdettä, jotka vastaavat lukuna samaan kysymykseen.
  - en: I chose two sources from different publishers that answer the same question with a number.
  - fi-easy: Valitsin kaksi lähdettä, joilla on eri julkaisija. Ne vastaavat samaan kysymykseen luvulla.

**a3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Kummankin lähteen tarkoitus on nimetty (esimerkiksi tilasto, tutkimus, tiedote, mainos tai kannanotto), ja sen mahdollinen vaikutus lukujen valintaan tai esitystapaan on arvioitu. Lähdettä ei hylätä pelkän julkaisijan perusteella.
- en: The purpose of each source has been named (for example statistics, research, press release, advertisement or position statement), and its possible effect on the choice or presentation of the figures has been assessed. A source is not rejected on the basis of its publisher alone.
- fi-easy: Kummankin lähteen tarkoitus on nimetty, esimerkiksi tilasto, tutkimus, tiedote, mainos tai kannanotto. On arvioitu, miten tarkoitus voi vaikuttaa siihen, mitä lukuja valitaan tai miten ne esitetään. Lähdettä ei hylätä vain julkaisijan takia.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin kummankin lähteen tarkoituksen ja sen, miten se voi näkyä luvuissa, enkä hylännyt lähdettä pelkän julkaisijan takia. *(detail: Tarkoitus voi olla esimerkiksi tilasto, tutkimus, tiedote, mainos tai kannanotto.)*
  - en: I wrote the purpose of each source and how it may show in the figures, and did not reject a source because of its publisher alone. *(detail: The purpose may be, for example, statistics, research, a press release, an advertisement or a position statement.)*
  - fi-easy: Kirjoitin kummankin lähteen tarkoituksen ja sen, miten se voi näkyä luvuissa. En hylännyt lähdettä vain julkaisijan takia. *(detail: Tarkoitus voi olla esimerkiksi tilasto, tutkimus, tiedote, mainos tai kannanotto.)*

### Osa b (2 p; kohtia 2 → 2)

**b1** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Kummankin lähteen julkaisuaika ja aineiston ajanjakso on kerrottu, ja niiden ero on otettu huomioon. Jos ajanjaksoa ei kerrota, se todetaan.
- en: The time of publication and the period of the data have been given for each source, and the difference between them has been taken into account. If the period is not given, this is stated.
- fi-easy: Kummastakin lähteestä on kerrottu julkaisuaika ja aineiston ajanjakso. Niiden ero on otettu huomioon. Jos lähde ei kerro ajanjaksoa, se on todettu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin kummankin lähteen julkaisuajan ja aineiston ajanjakson (tai että sitä ei kerrota) ja sen, miten ne eroavat.
  - en: I wrote the publication time and data period of each source (or that it is not given) and how they differ.
  - fi-easy: Kirjoitin kummankin lähteen julkaisuajan ja aineiston ajanjakson. Jos jaksoa ei kerrota, kirjoitin sen. Kirjoitin, miten ne eroavat.

**b2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Luvut on muunnettu samaan yksikköön oikein, tai on perusteltu, että yksiköt ovat jo samat tai että lukuja ei voi muuntaa toisikseen.
- en: The figures have been converted correctly to the same unit, or it has been justified that the units are already the same or that the figures cannot be converted into each other.
- fi-easy: Luvut on muunnettu oikein samaan yksikköön. Toinen hyväksytty tapa on perustella, että yksiköt ovat jo samat. Voi myös perustella, että lukuja ei voi muuntaa samaan yksikköön.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Muunsin luvut samaan yksikköön tai kirjoitin, miksi muunnosta ei tarvita tai sitä ei voi tehdä.
  - en: I converted the figures to the same unit or wrote why no conversion is needed or possible.
  - fi-easy: Muunsin luvut samaan yksikköön. Tai kirjoitin, miksi muunnosta ei tarvita tai miksi sitä ei voi tehdä.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Kummastakin lähteestä on kerrottu, koskeeko luku sähköä vai kokonaisenergiaa, tai että lähde ei sitä kerro.
- en: For each source it has been stated whether the figure concerns electricity or total energy, or that the source does not say.
- fi-easy: Kummastakin lähteestä on kerrottu, koskeeko luku sähköä vai kaikkea energiaa. Jos lähde ei kerro sitä, se on todettu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin kummastakin lähteestä, koskeeko luku sähköä vai kaikkea energiaa, tai että lähde ei kerro sitä.
  - en: For each source I wrote whether the figure concerns electricity or all energy, or that the source does not say.
  - fi-easy: Kirjoitin kummastakin lähteestä, koskeeko luku sähköä vai kaikkea energiaa. Tai kirjoitin, ettei lähde kerro sitä.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Päästölukujen kohdalla on kerrottu, ovatko ne käytönaikaisia vai elinkaaren päästöjä. Muissa kysymyksissä on kerrottu vastaava rajaus, esimerkiksi mitkä tuotantotavat lasketaan uusiutuviksi tai koskeeko luku nimellistehoa vai tuotettua energiaa.
- en: For emission figures it has been stated whether they are operational or life-cycle emissions. For other questions the corresponding boundary has been stated, for example which production methods are counted as renewable or whether the figure concerns rated power or energy produced.
- fi-easy: Päästölukujen kohdalla on kerrottu, ovatko päästöt käytönaikaisia vai elinkaaren päästöjä. Muissa kysymyksissä on kerrottu vastaava rajaus. Esimerkiksi: mitkä tuotantotavat lasketaan uusiutuviksi? Koskeeko luku nimellistehoa vai tuotettua energiaa?

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin kummastakin luvusta, mitä se kattaa: päästöluvussa käytönaikaiset vai elinkaaren päästöt, muussa kysymyksessä vastaava rajaus. *(detail: Muu rajaus on esimerkiksi se, mitkä tuotantotavat lasketaan uusiutuviksi tai koskeeko luku nimellistehoa vai tuotettua energiaa.)*
  - en: For each figure I wrote what it covers: operational or life-cycle emissions, or for other questions the corresponding boundary. *(detail: Another boundary is, for example, which methods count as renewable or whether the figure concerns rated power or energy produced.)*
  - fi-easy: Kirjoitin kummastakin luvusta, mitä siihen lasketaan. Päästöissä: käytönaikaiset vai elinkaaren päästöt. Muissa kysymyksissä vastaava rajaus. *(detail: Muu rajaus on esimerkiksi: mitkä tuotantotavat ovat uusiutuvia, tai koskeeko luku nimellistehoa vai tuotettua energiaa.)*

**c3** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi tarkasteltu maa tai alue, laitostyyppi, sähkön ja lämmön yhteistuotannon jakotapa tai ajanjakson sääolot, ja oletuksen vaikutus lukuun on kerrottu.

**c4** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Luvun epävarmuus on arvioitu: lähteen ilmoittama vaihteluväli, pyöristys tai se, että lähde ei kerro epävarmuutta.
- en: The uncertainty of the figure has been assessed: the range given by the source, the rounding, or the fact that the source does not give the uncertainty.
- fi-easy: Luvun epävarmuus on arvioitu. Lähde voi ilmoittaa vaihteluvälin, eli pienimmän ja suurimman arvon. Luku voi olla pyöristetty. Lähde ei ehkä kerro epävarmuutta ollenkaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin luvun epävarmuudesta lähteen vaihteluvälin, pyöristyksen tai sen, että lähde ei kerro epävarmuutta.
  - en: About the uncertainty of the figure I wrote the source's range, the rounding, or that the source does not give it.
  - fi-easy: Kirjoitin luvun epävarmuudesta yhden näistä: lähteen vaihteluväli, pyöristys tai se, että lähde ei kerro epävarmuutta.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Vertailukelpoisuus on arvioitu kohta kohdalta: ajanjakso, suure ja yksikkö, tarkasteluraja ja oletukset.
- en: Comparability has been assessed item by item: period, quantity and unit, system boundary and assumptions.
- fi-easy: Vertailukelpoisuus on arvioitu kohta kohdalta: ajanjakso, suure ja yksikkö, tarkasteluraja ja oletukset.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Vertasin lähteitä kohta kohdalta: ajanjakso, suure ja yksikkö, tarkasteluraja ja oletukset.
  - en: I compared the sources item by item: period, quantity and unit, system boundary and assumptions.
  - fi-easy: Vertasin lähteitä kohta kohdalta: ajanjakso, suure ja yksikkö, tarkasteluraja ja oletukset.

**d2** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Lukujen ero on selitetty a)–c)-kohtien havainnoilla, tai on perusteltu, miksi ero jää selittämättä.
- en: The difference between the figures has been explained with the findings of parts a)–c), or it has been justified why the difference remains unexplained.
- fi-easy: Lukujen ero on selitetty sillä, mitä a)–c)-kohdissa havaittiin. Toinen hyväksytty tapa on perustella, miksi ero jää selittämättä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, mikä a–c-kohtien havainto aiheuttaa lukujen eron, tai miksi ero jää avoimeksi.
  - en: I wrote which finding of parts a–c causes the difference between the figures, or why the difference remains open.
  - fi-easy: Kirjoitin, mikä a–c-kohtien havainto aiheuttaa lukujen eron. Tai kirjoitin, miksi ero jää avoimeksi.

**d3** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Johtopäätös vastaa valittuun kysymykseen tai perustelee, miksi lähteet eivät riitä vastaukseen. Perusteltu toteamus, että luvut eivät ole vertailukelpoisia, on hyväksyttävä johtopäätös.)*
- en: The conclusion answers the question and is based on the data. *(detail: The conclusion answers the chosen question or justifies why the sources are not enough for an answer. A justified statement that the figures are not comparable is an acceptable conclusion.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Johtopäätös vastaa valittuun kysymykseen. Toinen hyväksytty tapa on perustella, miksi lähteet eivät riitä vastaukseen. Perusteltu johtopäätös voi olla myös se, että lukuja ei voi verrata.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Johtopäätös vastaa valittuun kysymykseen tai kertoo, miksi lähteet eivät riitä vastaukseen. Myös toteamus, että lukuja ei voi verrata, kelpaa, kun sen syy on kirjoitettu.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: The conclusion answers the chosen question or says why the sources are not enough for an answer. A statement that the figures cannot be compared is also acceptable when the reason is written.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Johtopäätös vastaa valittuun kysymykseen, tai siinä kerrotaan, miksi lähteet eivät riitä. Myös se kelpaa, että lukuja ei voi verrata, kun syy on kirjoitettu.)*

**d4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös erottaa lähteen esittämän luvun ja oman tulkinnan, eikä se väitä enempää kuin lähteet tukevat.
- en: The conclusion distinguishes the figure presented by the source from one's own interpretation, and it does not claim more than the sources support.
- fi-easy: Johtopäätöksessä on erotettu kaksi asiaa: luku, jonka lähde esittää, ja oma tulkinta. Johtopäätös ei väitä enempää kuin lähteet tukevat.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin erikseen, mitä lähde esittää ja mitä itse tulkitsen, enkä väittänyt enempää kuin lähteet tukevat.
  - en: I wrote separately what the source states and what I interpret, and claimed no more than the sources support.
  - fi-easy: Kirjoitin erikseen lähteen luvun ja oman tulkintani. En väittänyt enempää kuin lähteet tukevat.

### Osa e (3 p; kohtia 3 → 3)

**e1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Laskukaava ($m = e \cdot E$ tai vastaava) on valittu ja ratkaistu ennen sijoitusta, ja luvun ja energian yksiköt on muunnettu yhteensopiviksi.

**e2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tulos on laskettu kummallakin luvulla yksiköineen ja tulosten erotus on esitetty.

**e3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Arvioi, kuinka suuri erotus on tulokseen, vertailuarvoon tai lähteen omaan vaihteluväliin verrattuna (tai toteaa, ettei lähde kerro epävarmuutta), ja päättelee, muuttaako ero johtopäätöstä.
- en: Assesses how large the difference is compared with the result, a reference value or the source's own range (or states that the source gives no uncertainty), and concludes whether the difference changes the conclusion.
- fi-easy: Arvioi, kuinka suuri erotus on tulokseen, vertailuarvoon tai lähteen omaan vaihteluväliin verrattuna. Tai toteaa, ettei lähde kerro epävarmuutta. Päättelee, muuttaako ero johtopäätöstä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Vertasin tulosten erotusta tulokseen, vertailuarvoon tai lähteen vaihteluväliin ja kirjoitin, muuttaako ero johtopäätöstä. *(detail: Jos lähde ei kerro epävarmuutta, sen voi todeta.)*
  - en: I compared the difference of the results with a result, the reference value or the source's range, and wrote whether it changes the conclusion. *(detail: If the source gives no uncertainty, you may state that.)*
  - fi-easy: Vertasin tulosten eroa tulokseen, vertailuarvoon tai lähteen vaihteluväliin. Kirjoitin, muuttaako ero johtopäätöstä. *(detail: Jos lähde ei kerro epävarmuutta, sen voi kirjoittaa.)*


## fy2-k2 · Sähköauton lataus (FY2 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Akkuun ladataan $60\,\%$ sen kapasiteetista: $0{,}60 \cdot 64\,\text{kWh}$.
- en: $60\,\%$ of the capacity is charged into the battery: $0.60 \cdot 64\,\text{kWh}$.
- fi-easy: Akkuun ladataan $60\,\%$ sen kapasiteetista eli akkuun mahtuvasta energiasta: $0{,}60 \cdot 64\,\text{kWh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin akkuun ladattavan energian muodossa $0{,}60 \cdot 64\,\text{kWh}$.
  - en: I wrote the energy charged into the battery as $0.60 \cdot 64\,\text{kWh}$.
  - fi-easy: Kirjoitin akkuun ladattavan energian: $0{,}60 \cdot 64\,\text{kWh}$.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Hyötysuhde $\eta = \tfrac{E_\text{hyöty}}{E_\text{otettu}}$, josta $E_\text{otettu} = \tfrac{E_\text{hyöty}}{\eta}$.

**a3** · nyt 2 p, avain `calculation` → 2 rastia à 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: $38{,}4\,\text{kWh}$ ja $42{,}7\,\text{kWh}$.)*
- en: The numerical values are substituted with their units, and the calculation is correct. *(detail: $38.4\,\text{kWh}$ and $42.7\,\text{kWh}$.)*
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: $38{,}4\,\text{kWh}$ ja $42{,}7\,\text{kWh}$.)*

Ehdotus:
- ☐ rasti 1 (avain `calculation`)
  - fi: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: Akkuun $38{,}4\,\text{kWh}$.)*
  - en: I substituted the values with their units and calculated the result. *(detail: Into the battery $38.4\,\text{kWh}$.)*
  - fi-easy: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: Akkuun $38{,}4\,\text{kWh}$.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Laskin verkosta otetun energian hyötysuhteen avulla. *(detail: Verkosta $42{,}7\,\text{kWh}$.)*
  - en: I calculated the energy taken from the grid using the efficiency. *(detail: From the grid $42.7\,\text{kWh}$.)*
  - fi-easy: Laskin hyötysuhteen avulla, kuinka paljon energiaa otetaan verkosta. *(detail: Verkosta $42{,}7\,\text{kWh}$.)*

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P = \tfrac{E}{t}$, josta $t = \tfrac{E}{P}$; teho on verkosta otettu teho.

**b2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää verkosta otettua energiaa eikä akkuun ladattua.
- en: Uses the energy taken from the grid, not the energy charged into the battery.
- fi-easy: Käyttää verkosta otettua energiaa, ei akkuun ladattua energiaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Käytin laskussa verkosta otettua energiaa enkä akkuun ladattua.
  - en: I used the energy taken from the grid, not the energy charged into the battery.
  - fi-easy: Käytin laskussa verkosta otettua energiaa, en akkuun ladattua.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $3{,}9\,\text{h}$ eli noin $3\,\text{h}\ 50\,\text{min}$.

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Hinta lasketaan verkosta otetusta energiasta.
- en: The price is calculated from the energy taken from the grid.
- fi-easy: Hinta lasketaan verkosta otetusta energiasta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Laskin hinnan verkosta otetusta energiasta.
  - en: I calculated the price from the energy taken from the grid.
  - fi-easy: Laskin hinnan verkosta otetusta energiasta.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $5{,}1\,€$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Noin $4{,}3\,\text{kWh}$ muuttuu lämmöksi latauslaitteessa, johdoissa ja akussa.
- en: About $4.3\,\text{kWh}$ becomes heat in the charger, the cables and the battery.
- fi-easy: Noin $4{,}3\,\text{kWh}$ muuttuu lämmöksi latauslaitteessa, johdoissa ja akussa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että noin $4{,}3\,\text{kWh}$ muuttuu lämmöksi latauslaitteessa, johdoissa ja akussa.
  - en: I wrote that about $4.3\,\text{kWh}$ becomes heat in the charger, the cables and the battery.
  - fi-easy: Kirjoitin, että noin $4{,}3\,\text{kWh}$ muuttuu lämmöksi latauslaitteessa, johdoissa ja akussa.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Energia säilyy: hukka ei häviä vaan muuttuu vähemmän hyödylliseen muotoon ja siirtyy ympäristöön.
- en: Energy is conserved: the waste does not disappear but becomes a less useful form and is transferred to the surroundings.
- fi-easy: Energia säilyy. Hukkaenergia ei häviä, vaan muuttuu vähemmän hyödylliseen muotoon ja siirtyy ympäristöön.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että energia säilyy: hukka ei häviä vaan muuttuu vähemmän hyödylliseen muotoon ja siirtyy ympäristöön.
  - en: I wrote that energy is conserved: the waste does not disappear but becomes a less useful form and is transferred to the surroundings.
  - fi-easy: Kirjoitin, että energia säilyy. Hukka ei häviä, vaan muuttuu vähemmän hyödylliseksi ja siirtyy ympäristöön.

**d3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Hyötysuhde kertoo hyödyllisen osuuden, ei sitä, että energiaa katoaisi.


## fy2-k3 · Pellettiä vai öljyä? (FY2 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Polttoaineen energia $E = \tfrac{E_\text{hyöty}}{\eta}$ ja $E = Hm$, josta $m = \tfrac{E}{H}$.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: The energy of the fuel is $E = \tfrac{E_\text{useful}}{\eta}$ and $E = Hm$, from which $m = \tfrac{E}{H}$.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Polttoaineen energia $E = \tfrac{E_\text{hyöty}}{\eta}$ ja $E = Hm$, josta $m = \tfrac{E}{H}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin polttoaineen energian muodossa $E = \tfrac{E_\text{hyöty}}{\eta}$.
  - en: I wrote the energy of the fuel as $E = \tfrac{E_\text{useful}}{\eta}$.
  - fi-easy: Kirjoitin polttoaineen energian muodossa $E = \tfrac{E_\text{hyöty}}{\eta}$.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Ratkaisin pellettien massan yhtälöstä $E = Hm$ muodossa $m = \tfrac{E}{H}$.
  - en: I solved the mass of the pellets from $E = Hm$ as $m = \tfrac{E}{H}$.
  - fi-easy: Ratkaisin pellettien massan: yhtälöstä $E = Hm$ saadaan $m = \tfrac{E}{H}$.

**a2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $1\,\text{kWh} = 3{,}6\,\text{MJ}$; tulos noin $4500\,\text{kg} = 4{,}5\,\text{t}$.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Muutama tonni vuodessa on omakotitalolle uskottava.

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $1700\,\text{kg}$.

**b2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa.

**b3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Selittää eron pääosin lämpöarvoilla: öljyn lämpöarvo on noin $2{,}5$-kertainen; hyötysuhteiden ero on pieni.
- en: Explains the difference mainly by the heating values: the heating value of oil is about $2.5$ times as large; the difference in efficiencies is small.
- fi-easy: Selittää eron pääosin lämpöarvoilla: öljyn lämpöarvo on noin $2{,}5$-kertainen. Hyötysuhteiden ero on pieni.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että massojen ero johtuu pääosin lämpöarvoista: öljyn lämpöarvo on noin $2{,}5$-kertainen ja hyötysuhteiden ero on pieni.
  - en: I wrote that the difference in masses comes mainly from the heating values: that of oil is about $2.5$ times as large and the efficiencies differ little.
  - fi-easy: Kirjoitin, että ero johtuu pääosin lämpöarvoista. Öljyn lämpöarvo on noin $2{,}5$-kertainen. Hyötysuhteiden ero on pieni.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Päästö $m = e E_\text{pa}$, jossa $E_\text{pa}$ on polttoaineen energia, ei talon saama lämpö.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $8500\,\text{kg}$ ja $5300\,\text{kg}$; polttoaineen energiat $76\,200\,\text{MJ}$ ja $72\,000\,\text{MJ}$.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\text{g} \to \text{kg}$; noin $8{,}5\,\text{t}$ ja $5{,}3\,\text{t}$.

### Osa d (4 p; kohtia 3 → 4)

**d1** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Erottaa hiilen alkuperän: pellettien hiili on peräisin ilmakehästä lähivuosikymmeninä kasvaneesta puusta, öljyn hiili miljoonia vuosia maassa olleesta fossiilisesta varastosta.
- en: Distinguishes the origin of the carbon: the carbon of pellets comes from wood that has grown from the atmosphere over recent decades, the carbon of oil from a fossil store that has been underground for millions of years.
- fi-easy: Erottaa hiilen alkuperän: pellettien hiili on peräisin puusta, joka on ottanut hiilensä ilmakehästä viime vuosikymmeninä. Öljyn hiili on fossiilista hiiltä, joka on ollut maassa miljoonia vuosia.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että pellettien hiili on peräisin ilmakehästä lähivuosikymmeninä kasvaneesta puusta.
  - en: I wrote that the carbon in pellets comes from wood that has grown from the atmosphere over recent decades.
  - fi-easy: Kirjoitin, että pellettien hiili on puusta, joka on ottanut hiilensä ilmakehästä viime vuosikymmeninä.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että öljyn hiili on ollut maassa miljoonia vuosia, joten sen poltto lisää ilmakehän hiilidioksidia pysyvästi.
  - en: I wrote that the carbon in oil has been underground for millions of years, so burning it increases atmospheric carbon dioxide permanently.
  - fi-easy: Kirjoitin, että öljyn hiili on ollut maassa miljoonia vuosia. Sen poltto lisää ilmakehän hiilidioksidia pysyvästi.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Kertoo, että etu edellyttää metsän kasvua: puun hiili voi sitoutua takaisin vain, jos hakatun tilalle kasvaa uutta puuta eikä metsän hiilivarasto pienene; fossiilisen hiilen vapauttaminen lisää ilmakehän hiilidioksidia pysyvästi.
- en: States that the benefit requires the forest to grow: the carbon of wood can be bound back only if new trees grow in place of those felled and the carbon store of the forest does not decrease; releasing fossil carbon increases the carbon dioxide of the atmosphere permanently.
- fi-easy: Kertoo, että etu edellyttää metsän kasvua: puun hiili voi sitoutua eli varastoitua takaisin vain, jos hakatun puun tilalle kasvaa uutta puuta eikä metsän hiilivarasto pienene. Fossiilisen hiilen vapauttaminen lisää ilmakehän hiilidioksidia pysyvästi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että etu edellyttää uuden puun kasvua hakatun tilalle niin, ettei metsän hiilivarasto pienene.
  - en: I wrote that the benefit requires new trees to grow in place of those felled so that the forest's carbon store does not decrease.
  - fi-easy: Kirjoitin, että etu vaatii uuden puun kasvua hakatun tilalle. Metsän hiilivarasto ei saa pienentyä.

**d3** · nyt 1 p, avain `assumptions` → 1 rasti 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Pohtii tarkastelujaksoa: sitoutuminen kestää vuosikymmeniä, joten lyhyellä aikavälillä pellettien poltto lisää ilmakehän hiilidioksidia enemmän kuin öljyn; etu voi syntyä vasta pitkällä aikavälillä. Johtopäätös voi olla kumpi tahansa, kun se on perusteltu, eikä puun uusiutuvuutta pidetä automaattisena ilmastohyötynä.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: Considers the time span: binding takes decades, so in the short term burning pellets adds more carbon dioxide to the atmosphere than burning oil; the benefit may arise only in the long term. The conclusion may be either one when it is justified, and the renewability of wood is not taken as an automatic climate benefit.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Pohtii tarkastelujaksoa eli sitä, kuinka pitkää aikaa vertailu koskee. Hiilen sitoutuminen takaisin kestää vuosikymmeniä. Siksi lyhyellä aikavälillä pellettien poltto lisää ilmakehän hiilidioksidia enemmän kuin öljyn poltto. Etu voi syntyä vasta pitkällä aikavälillä. Johtopäätös voi olla kumpi tahansa, kun se on perusteltu. Puun uusiutuvuutta ei pidetä automaattisena ilmastohyötynä.)*

Ehdotus:
- ☐ rasti 1 (avain `assumptions` (poikkeaa suunnitelman kohdasta 3.1, odottaa opettajaa))
  - fi: Kirjoitin oletuksen sekä sen, miten ja miksi se vaikuttaa tulokseen. *(detail: Tarkastelujakso: sitoutuminen kestää vuosikymmeniä, joten lyhyellä aikavälillä pellettien poltto lisää ilmakehän hiilidioksidia enemmän kuin öljyn poltto. Johtopäätös voi olla kumpi tahansa, kun syy on kirjoitettu; puun uusiutuvuus ei yksin ole ilmastohyöty.)*
  - en: I wrote down the assumption and how and why it affects the result. *(detail: Time span: binding takes decades, so in the short term burning pellets adds more carbon dioxide than burning oil. Either conclusion is fine when the reason is written; renewability alone is not a climate benefit.)*
  - fi-easy: Kirjoitin oletuksen. Kirjoitin myös, miten ja miksi se vaikuttaa tulokseen. *(detail: Tarkastelujakso: hiilen sitoutuminen kestää vuosikymmeniä. Siksi lyhyellä aikavälillä pelletit lisäävät hiilidioksidia enemmän kuin öljy. Kumpi tahansa johtopäätös käy, kun syy on kirjoitettu. Uusiutuvuus ei yksin ole ilmastohyöty.)*


## fy2-k4 · Aurinkopaneelit katolla (FY2 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Vaaka-akselilla kuukaudet, pystyakselilla energia yksikköineen.

**a2** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Pylväskuvaaja (tai pisteet), jossa jokainen kuukausi on oikealla korkeudella.
- en: A bar chart (or points) where each month has the right height.
- fi-easy: Pylväskuvaaja (tai pisteet), jossa jokainen kuukausi on oikealla korkeudella.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Piirsin pylväät tai pisteet niin, että kunkin kuukauden pylvään tai pisteen korkeus vastaa sen lukemaa. *(detail: Vertaa korkeuksia tehtävän lukuihin.)*
  - en: I drew bars or points so that the height of each month's bar or point matches its reading. *(detail: Compare the heights with the numbers in the task.)*
  - fi-easy: Piirsin pylväät tai pisteet. Jokaisen pylvään tai pisteen korkeus vastaa kuukauden lukemaa. *(detail: Vertaa korkeuksia tehtävän lukuihin.)*

**a3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Pylväskuvaajan valinta perustellaan: kuukaudet ovat erillisiä jaksoja, joten pisteitä ei yhdistetä eikä niihin sovitettu suora kerro mitään.
- en: The choice of a bar chart is justified: the months are separate periods, so the points are not joined and a line fitted to them tells nothing.
- fi-easy: Pylväskuvaajan valinta perustellaan: kuukaudet ovat erillisiä jaksoja. Siksi pisteitä ei yhdistetä, eikä niihin sovitettu suora kerro mitään.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että kuukaudet ovat erillisiä jaksoja, joten valitsin pylväät (tai erilliset pisteet) enkä yhdistänyt niitä.
  - en: I wrote that the months are separate periods, so I chose bars (or separate points) and did not join them.
  - fi-easy: Kirjoitin, että kuukaudet ovat erillisiä jaksoja. Siksi valitsin pylväät tai erilliset pisteet enkä yhdistänyt niitä.

### Osa b (3 p; kohtia 2 → 3)

**b1** · nyt 2 p, avain `calculation` → 2 rastia à 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Vuosituotanto $5325\,\text{kWh}$ ja osuus $\tfrac{5325}{15\,000}$.)*
- en: The numerical values are substituted with their units, and the calculation is correct. *(detail: The annual production is $5325\,\text{kWh}$ and the share is $\tfrac{5325}{15\,000}$.)*
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Vuosituotanto on $5325\,\text{kWh}$ ja osuus on $\tfrac{5325}{15\,000}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin vuosituotannon ja sain $5325\,\text{kWh}$.
  - en: I calculated the annual production and got $5325\,\text{kWh}$.
  - fi-easy: Laskin vuosituotannon. Sain $5325\,\text{kWh}$.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Jaoin paneelien vuosituotannon talon vuosikulutuksella. *(detail: $\tfrac{5325}{15\,000}$)*
  - en: I divided the panels' annual production by the house's annual consumption. *(detail: $\tfrac{5325}{15\,000}$)*
  - fi-easy: Jaoin paneelien vuosituotannon talon vuoden kulutuksella. *(detail: $\tfrac{5325}{15\,000}$)*

**b2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Osuus noin $36\,\%$.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Keskiteho $P = \tfrac{E}{t}$ koko vuoden ajalle; vuodessa on $365 \cdot 24\,\text{h} = 8760\,\text{h}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P \approx 0{,}61\,\text{kW}$, noin $10\,\%$ huipputehosta.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Huipputeho saavutetaan vain kirkkaana päivänä Auringon ollessa korkealla; yöllä tuotanto on nolla ja talvella päivät ovat lyhyitä, juuri silloin kun sähköä ja lämpöä tarvitaan eniten.
- en: The peak power is reached only on a clear day when the Sun is high; at night the production is zero, and in winter the days are short, just when the most electricity and heat are needed.
- fi-easy: Huipputeho saavutetaan vain kirkkaana päivänä, kun Aurinko on korkealla. Yöllä tuotanto on nolla. Talvella päivät ovat lyhyitä, ja juuri silloin sähköä ja lämpöä tarvitaan eniten.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että huipputeho saadaan vain kirkkaalla säällä Auringon ollessa korkealla, yöllä tuotanto on nolla ja talvella vähäistä. *(detail: Talvella sähköä ja lämpöä tarvitaan eniten.)*
  - en: I wrote that peak power is reached only on a clear day with the Sun high, production is zero at night and small in winter. *(detail: In winter the most electricity and heat are needed.)*
  - fi-easy: Kirjoitin, että huipputeho saadaan vain kirkkaalla säällä, kun Aurinko on korkealla. Yöllä tuotanto on nolla ja talvella vähäistä. *(detail: Talvella sähköä ja lämpöä tarvitaan eniten.)*

**d2** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Aurinkosähkö on käytön aikana päästötöntä ja vähentää fossiilisen sähkön tarvetta kesällä.
- en: Solar electricity produces no emissions during use and reduces the need for fossil electricity in summer.
- fi-easy: Aurinkosähkö ei aiheuta päästöjä käytön aikana. Se vähentää fossiilisen sähkön tarvetta kesällä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että aurinkosähkö on käytön aikana päästötöntä ja vähentää fossiilisen sähkön tarvetta kesällä.
  - en: I wrote that solar electricity produces no emissions during use and reduces the need for fossil electricity in summer.
  - fi-easy: Kirjoitin, että aurinkosähkö ei aiheuta päästöjä käytön aikana. Se vähentää fossiilisen sähkön tarvetta kesällä.

**d3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Yksin se ei riitä: talvella tarvitaan muuta tuotantoa, säätövoimaa tai varastointia.

### Osa e (3 p; kohtia 3 → 3)

**e1** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Lukemien epävarmuusvälit ovat $860\ldots 900\,\text{kWh}$ ja $840\ldots 880\,\text{kWh}$; erotuksen epävarmuus on enintään $40\,\text{kWh}$.

**e2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Kesä- ja heinäkuun ero $20\,\text{kWh}$ on pienempi kuin epävarmuus, joten eroa ei voi pitää todellisena.
- en: The difference of $20\,\text{kWh}$ between June and July is smaller than the uncertainty, so the difference cannot be considered real.
- fi-easy: Kesä- ja heinäkuun ero $20\,\text{kWh}$ on pienempi kuin epävarmuus, joten ei voi olla varma, että ero on todellinen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Vertasin kesä- ja heinäkuun eroa $20\,\text{kWh}$ epävarmuuteen ja kirjoitin, ettei eroa voi pitää todellisena.
  - en: I compared the difference of $20\,\text{kWh}$ between June and July with the uncertainty and wrote that it cannot be considered real.
  - fi-easy: Vertasin kesä- ja heinäkuun eroa $20\,\text{kWh}$ epävarmuuteen. Kirjoitin, ettei voi olla varma, että ero on todellinen.

**e3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kesä- ja syyskuun ero $440\,\text{kWh}$ on moninkertainen epävarmuuteen nähden, joten kesäkuun tuotanto oli varmasti suurempi.


## fy2-k5 · Datakeskuksen hukkalämpö (FY2 esimerkkikoe)

### Osa a (4 p; kohtia 3 → 4)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E = Pt$.

**a2** · nyt 2 p, avain `units_precision` → 2 rastia à 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $t = 8760\,\text{h}$; $\text{MWh} \to \text{GWh}$; noin $180\,\text{GWh} = 1{,}8 \cdot 10^{2}\,\text{GWh}$, kaksi merkitsevää numeroa, koska teho $20\,\text{MW}$ on annettu kahdella; myös laskettu $175{,}2\,\text{GWh}$ hyväksytään.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $t = 8760\,\text{h}$; $\text{MWh} \to \text{GWh}$; about $180\,\text{GWh} = 1.8 \cdot 10^{2}\,\text{GWh}$, two significant figures, because the power $20\,\text{MW}$ is given with two; the calculated $175.2\,\text{GWh}$ is also accepted.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $t = 8760\,\text{h}$ ja $\text{MWh} \to \text{GWh}$. Tulos on noin $180\,\text{GWh} = 1{,}8 \cdot 10^{2}\,\text{GWh}$ kahdella merkitsevällä numerolla, koska teho $20\,\text{MW}$ on annettu kahdella merkitsevällä numerolla. Myös laskettu $175{,}2\,\text{GWh}$ hyväksytään.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Muunsin yksiköt: $t = 8760\,\text{h}$ ja $\text{MWh} \to \text{GWh}$.
  - en: I converted the units: $t = 8760\,\text{h}$ and $\text{MWh} \to \text{GWh}$.
  - fi-easy: Muunsin yksiköt: $t = 8760\,\text{h}$ ja $\text{MWh} \to \text{GWh}$.
- ☐ rasti 2 (avain `units_precision`)
  - fi: Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: Noin $180\,\text{GWh}$ (kaksi merkitsevää numeroa, koska teho $20\,\text{MW}$ on annettu kahdella); myös $175{,}2\,\text{GWh}$ kelpaa.)*
  - en: I wrote the unit in the answer and rounded the answer to the precision of the data. *(detail: About $180\,\text{GWh}$ (two significant figures, because $20\,\text{MW}$ is given with two); $175.2\,\text{GWh}$ is also accepted.)*
  - fi-easy: Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: Noin $180\,\text{GWh}$ (kaksi merkitsevää numeroa, koska teho $20\,\text{MW}$ on annettu kahdella). Myös $175{,}2\,\text{GWh}$ kelpaa.)*

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

### Osa b (4 p; kohtia 3 → 4)

**b1** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Lähes kaikki sähköenergia muuttuu lopulta lämmöksi; laskenta ei varastoi merkittävästi energiaa.
- en: Almost all of the electrical energy finally becomes heat; the computing does not store a significant amount of energy.
- fi-easy: Lähes kaikki sähköenergia muuttuu lopulta lämmöksi. Laskenta ei varastoi merkittävästi energiaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että lähes kaikki sähköenergia muuttuu lopulta lämmöksi.
  - en: I wrote that almost all of the electrical energy finally becomes heat.
  - fi-easy: Kirjoitin, että lähes kaikki sähköenergia muuttuu lopulta lämmöksi.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, ettei laskenta varastoi merkittävästi energiaa.
  - en: I wrote that computing does not store a significant amount of energy.
  - fi-easy: Kirjoitin, että laskenta ei varastoi paljon energiaa.

**b2** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee energian säilymisellä: energia ei häviä, vaan se siirtyy palvelinten kautta ympäristöön lämpönä.
- en: Justifies it with conservation of energy: the energy does not disappear but is transferred through the servers to the surroundings as heat.
- fi-easy: Perustelee energian säilymisellä: energia ei häviä. Se siirtyy palvelinten kautta ympäristöön lämpönä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että energia ei häviä vaan siirtyy palvelinten kautta ympäristöön lämpönä.
  - en: I wrote that energy does not disappear but is transferred through the servers to the surroundings as heat.
  - fi-easy: Kirjoitin, että energia ei häviä. Se siirtyy palvelinten kautta ympäristöön lämpönä.

**b3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Osa lämmöstä karkaa ympäristöön, joten kaikkea ei saada talteen.
- en: Part of the heat escapes to the surroundings, so not all of it can be recovered.
- fi-easy: Osa lämmöstä karkaa ympäristöön, joten kaikkea ei saada talteen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että osa lämmöstä karkaa ympäristöön eikä kaikkea saada talteen.
  - en: I wrote that part of the heat escapes to the surroundings and not all of it can be recovered.
  - fi-easy: Kirjoitin, että osa lämmöstä karkaa ympäristöön. Kaikkea ei saada talteen.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Talteen saatu lämpö on $0{,}70 \cdot 175{,}2\,\text{GWh} \approx 123\,\text{GWh}$ (tai pyöristetystä $180\,\text{GWh}$ saadaan $126\,\text{GWh}$).
- en: The heat recovered is $0.70 \cdot 175.2\,\text{GWh} \approx 123\,\text{GWh}$ (or from the rounded $180\,\text{GWh}$ you get $126\,\text{GWh}$).
- fi-easy: Talteen saatu lämpö on $0{,}70 \cdot 175{,}2\,\text{GWh} \approx 123\,\text{GWh}$. Jos käytetään pyöristettyä arvoa $180\,\text{GWh}$, saadaan $126\,\text{GWh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin talteen saatavan lämmön kertomalla vuosienergian luvulla $0{,}70$. *(detail: $0{,}70 \cdot 175{,}2\,\text{GWh} \approx 123\,\text{GWh}$ (pyöristetystä $180\,\text{GWh}$:sta $126\,\text{GWh}$))*
  - en: I calculated the recoverable heat by multiplying the annual energy by $0.70$. *(detail: $0.70 \cdot 175.2\,\text{GWh} \approx 123\,\text{GWh}$ (from the rounded $180\,\text{GWh}$: $126\,\text{GWh}$))*
  - fi-easy: Laskin talteen saatavan lämmön. Kerroin vuosienergian luvulla $0{,}70$. *(detail: $0{,}70 \cdot 175{,}2\,\text{GWh} \approx 123\,\text{GWh}$ (pyöristetystä $180\,\text{GWh}$:sta $126\,\text{GWh}$))*

**c2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\text{GWh} = 10^{6}\,\text{kWh}$.

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $8200$ taloa (kaksi merkitsevää numeroa), pienen kaupungin verran.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Päästöt riippuvat siitä, miten keskuksen käyttämä sähkö tuotetaan.
- en: The emissions depend on how the electricity used by the centre is produced.
- fi-easy: Päästöt riippuvat siitä, miten keskuksen käyttämä sähkö tuotetaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että päästöt riippuvat siitä, miten keskuksen käyttämä sähkö tuotetaan.
  - en: I wrote that the emissions depend on how the electricity used by the centre is produced.
  - fi-easy: Kirjoitin, että päästöt riippuvat siitä, miten keskuksen sähkö tuotetaan.

**d2** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Hukkalämmön käyttö korvaa muuta lämmöntuotantoa ja vähentää sen päästöjä, mutta ei poista sähköntuotannon päästöjä.
- en: Using the waste heat replaces other heat production and reduces its emissions, but it does not remove the emissions of electricity production.
- fi-easy: Hukkalämmön käyttö korvaa muuta lämmöntuotantoa ja vähentää sen päästöjä, mutta ei poista sähköntuotannon päästöjä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että hukkalämpö korvaa muuta lämmöntuotantoa mutta ei poista sähköntuotannon päästöjä.
  - en: I wrote that waste heat replaces other heat production but does not remove the emissions of electricity production.
  - fi-easy: Kirjoitin, että hukkalämpö korvaa muuta lämmöntuotantoa. Se ei poista sähköntuotannon päästöjä.

**d3** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Päättelee perustellusti, että väite on liioiteltu. Kumpi tahansa perustelu riittää: käyttösähkön tuotanto aiheuttaa päästöjä, ellei sähkö ole päästötöntä, tai hukkalämmön hyödyntäminen voi pienentää lämmitysjärjestelmän päästöjä, mutta datakeskuksen koko elinkaaren päästöt eivät välttämättä ole nolla edes silloin, kun käyttösähkö on hyvin vähäpäästöistä.)*
- en: The conclusion answers the question and is based on the data. *(detail: Concludes with justification that the claim is exaggerated. Either justification is enough: producing the electricity used causes emissions unless the electricity is emission-free, or using the waste heat can reduce the emissions of the heating system, but the emissions of the whole life cycle of the data centre are not necessarily zero even when the electricity used is very low in emissions.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Päättelee perustellusti, että väite on liioiteltu. Kumpi tahansa perustelu riittää. Ensimmäinen: käyttösähkön tuotanto aiheuttaa päästöjä, ellei sähkö ole päästötöntä. Toinen: hukkalämmön hyödyntäminen voi pienentää lämmitysjärjestelmän päästöjä, mutta datakeskuksen päästöt koko elinkaaren ajalta (rakentaminen, laitteiden valmistus, käyttö ja purkaminen) eivät välttämättä ole nolla edes silloin, kun käyttösähkö on hyvin vähäpäästöistä.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Väite on liioiteltu. Kumpi tahansa syy riittää: käyttösähkön tuotanto aiheuttaa päästöjä, ellei sähkö ole päästötöntä, tai datakeskuksen koko elinkaaren päästöt eivät välttämättä ole nolla edes hyvin vähäpäästöisellä sähköllä.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: The claim is exaggerated. Either reason is enough: producing the electricity causes emissions unless it is emission-free, or the whole life-cycle emissions of the data centre are not necessarily zero even with very low-emission electricity.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Väite on liioiteltu. Toinen näistä syistä riittää: sähkön tuotanto aiheuttaa päästöjä, ellei sähkö ole päästötöntä. Tai datakeskuksen koko elinkaaren päästöt eivät välttämättä ole nolla.)*


## fy2-k6 · Sähköä talvipäivänä (FY2 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee kotimaisen tuotannon summan: $13\,700\,\text{MW}$ ja $11\,600\,\text{MW}$.
- en: Calculates the sum of domestic production: $13\,700\,\text{MW}$ and $11\,600\,\text{MW}$.
- fi-easy: Laskee kotimaisen tuotannon summan: $13\,700\,\text{MW}$ ja $11\,600\,\text{MW}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin kotimaisen tuotannon summat: $13\,700\,\text{MW}$ ja $11\,600\,\text{MW}$.
  - en: I calculated the sums of domestic production: $13\,700\,\text{MW}$ and $11\,600\,\text{MW}$.
  - fi-easy: Laskin kotimaisen tuotannon summat: $13\,700\,\text{MW}$ ja $11\,600\,\text{MW}$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $41\,\%$ ja $8\,\%$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa.

**a4** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Kello $3$ tuotanto ylitti kulutuksen $3500\,\text{MW}$, joten sähköä vietiin.
- en: At $3$ o'clock production exceeded consumption by $3500\,\text{MW}$, so electricity was exported.
- fi-easy: Kello $3$ tuotanto ylitti kulutuksen $3500\,\text{MW}$, joten sähköä vietiin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Kirjoitin, että kello $3$ tuotanto ylitti kulutuksen $3500\,\text{MW}$, joten sähköä vietiin.
  - en: I wrote that at $3$ o'clock production exceeded consumption by $3500\,\text{MW}$, so electricity was exported.
  - fi-easy: Kirjoitin, että kello $3$ tuotanto oli $3500\,\text{MW}$ kulutusta suurempi. Siksi sähköä vietiin.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E = Pt$.

**b2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $69\,600\,\text{MWh} \approx 70\,\text{GWh}$.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $4600$ talon vuoden tarve.

### Osa c (5 p; kohtia 4 → 5)

**c1** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Tuulivoiman teho laski kello $3$:n $5600\,\text{MW}$:sta kello $18$:n $900\,\text{MW}$:iin samalla, kun kulutus kasvoi.
- en: The power of wind power fell from $5600\,\text{MW}$ at $3$ o'clock to $900\,\text{MW}$ at $18$ o'clock while consumption grew.
- fi-easy: Tuulivoiman teho laski kello $3$ arvosta $5600\,\text{MW}$ kello $18$ arvoon $900\,\text{MW}$, ja samalla kulutus kasvoi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Kirjoitin, että tuulivoiman teho laski $5600\,\text{MW}$:sta $900\,\text{MW}$:iin kello $3$–$18$ samalla, kun kulutus kasvoi.
  - en: I wrote that wind power fell from $5600\,\text{MW}$ to $900\,\text{MW}$ between $3$ and $18$ o'clock while consumption grew.
  - fi-easy: Kirjoitin, että tuulivoiman teho laski $5600\,\text{MW}$:sta $900\,\text{MW}$:iin kello $3$–$18$. Samaan aikaan kulutus kasvoi.

**c2** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Vesivoiman tuotanto yli kaksinkertaistui: vesivoimaa voidaan säätää nopeasti, koska vettä voidaan varastoida altaisiin.
- en: The production of hydropower more than doubled: hydropower can be regulated quickly because water can be stored in reservoirs.
- fi-easy: Vesivoiman tuotanto yli kaksinkertaistui. Vesivoimaa voidaan säätää nopeasti, koska vettä voidaan varastoida altaisiin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että vesivoiman tuotanto yli kaksinkertaistui.
  - en: I wrote that hydropower production more than doubled.
  - fi-easy: Kirjoitin, että vesivoiman tuotanto yli kaksinkertaistui.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että vesivoimaa voidaan säätää nopeasti, koska vettä voidaan varastoida altaisiin.
  - en: I wrote that hydropower can be regulated quickly because water can be stored in reservoirs.
  - fi-easy: Kirjoitin, että vesivoimaa voi säätää nopeasti, koska vettä voi varastoida altaisiin.

**c3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Ydinvoiman teho pysyi samana: se tuottaa tasaista perusvoimaa eikä sitä säädetä tuulen mukaan.
- en: The power of nuclear power stayed the same: it produces steady base load power and is not regulated according to the wind.
- fi-easy: Ydinvoiman teho pysyi samana. Ydinvoima tuottaa tasaista perusvoimaa, eikä sitä säädetä tuulen mukaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ydinvoiman teho pysyi samana, koska se on perusvoimaa, jota ei säädetä tuulen mukaan.
  - en: I wrote that nuclear power stayed the same because it is base load power that is not regulated according to the wind.
  - fi-easy: Kirjoitin, että ydinvoiman teho pysyi samana. Se on perusvoimaa, jota ei säädetä tuulen mukaan.

**c4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Loppu vaje katettiin muulla tuotannolla ja tuonnilla: vienti kääntyi tuonniksi.
- en: The remaining shortfall was covered by other production and imports: exports turned into imports.
- fi-easy: Loppu vaje eli puuttuva sähkö katettiin muulla tuotannolla ja tuonnilla. Vienti kääntyi tuonniksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että loppu vaje katettiin muulla tuotannolla ja tuonnilla, jolloin vienti kääntyi tuonniksi.
  - en: I wrote that the remaining shortfall was covered by other production and imports, so exports turned into imports.
  - fi-easy: Kirjoitin, että puuttuva sähkö katettiin muulla tuotannolla ja tuonnilla. Vienti muuttui tuonniksi.

### Osa d (7 p; kohtia 6 → 7)

**d1** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Erottaa tehon ja energian: väite vertaa tehoja, mutta korvaamiseen tarvitaan sama energia ja sopiva ajoitus.
- en: Distinguishes power from energy: the claim compares powers, but replacing requires the same energy and suitable timing.
- fi-easy: Erottaa tehon ja energian toisistaan. Väite vertaa tehoja, mutta korvaamiseen tarvitaan sama energia ja sopiva ajoitus.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että väite vertaa tehoja, mutta ydinvoiman korvaamiseen tarvitaan sama energia.
  - en: I wrote that the claim compares powers, but replacing nuclear power requires the same energy.
  - fi-easy: Kirjoitin, että väite vertaa tehoja. Ydinvoiman korvaamiseen tarvitaan sama energia.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että korvaamiseen tarvitaan myös sopiva ajoitus: sähköä on saatava silloin, kun sitä kulutetaan.
  - en: I wrote that replacement also needs suitable timing: electricity must be available when it is used.
  - fi-easy: Kirjoitin, että tarvitaan myös sopiva ajoitus. Sähköä pitää saada silloin, kun sitä käytetään.

**d2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E = $ osuus $\cdot P \cdot 8760\,\text{h}$.

**d3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $24\,\text{TWh}$ ja $35\,\text{TWh}$.

**d4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\text{MWh} \to \text{TWh}$.

**d5** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että tuuli ei tuota tasaisesti: tyynellä säällä tarvitaan säätövoimaa, varastointia tai tuontia.
- en: States that wind does not produce steadily: in calm weather regulating power, storage or imports are needed.
- fi-easy: Toteaa, että tuulivoima ei tuota tasaisesti. Tyynellä säällä tarvitaan säätövoimaa, varastointia tai tuontia.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että tuuli ei tuota tasaisesti, joten tyynellä tarvitaan säätövoimaa, varastointia tai tuontia.
  - en: I wrote that wind does not produce steadily, so in calm weather regulating power, storage or imports are needed.
  - fi-easy: Kirjoitin, että tuulivoima ei tuota tasaisesti. Tyynellä tarvitaan säätövoimaa, varastointia tai tuontia.

**d6** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Väite ei pidä sellaisenaan: tuulivoima tuottaa vähemmän energiaa ja vaihtelevasti.


## fy2-k7 · Lihasvoimaa vai sähköä? (FY2 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Ravinnon kemiallinen energia muuttuu lihaksissa liike-energiaksi ja lämmöksi.
- en: The chemical energy of food becomes kinetic energy and heat in the muscles.
- fi-easy: Ravinnon kemiallinen energia muuttuu lihaksissa liike-energiaksi ja lämmöksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ravinnon kemiallinen energia muuttuu lihaksissa liike-energiaksi ja lämmöksi.
  - en: I wrote that the chemical energy of food becomes kinetic energy and heat in the muscles.
  - fi-easy: Kirjoitin, että ravinnon kemiallinen energia muuttuu lihaksissa liike-energiaksi ja lämmöksi.

**a2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Pyörän liike-energia muuttuu ilmanvastuksen ja vierimisvastuksen takia lämmöksi; ylämäessä osa varastoituu potentiaalienergiaksi.
- en: The kinetic energy of the bicycle becomes heat because of air resistance and rolling resistance; uphill, part of it is stored as potential energy.
- fi-easy: Pyörän liike-energia muuttuu ilmanvastuksen ja vierimisvastuksen takia lämmöksi. Ylämäessä osa energiasta varastoituu potentiaalienergiaksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että pyörän liike-energia muuttuu ilmanvastuksen ja vierimisvastuksen takia lämmöksi ja ylämäessä osin potentiaalienergiaksi.
  - en: I wrote that the bicycle's kinetic energy becomes heat through air and rolling resistance, and uphill partly potential energy.
  - fi-easy: Kirjoitin, että pyörän liike-energia muuttuu vastusten takia lämmöksi. Ylämäessä osa muuttuu potentiaalienergiaksi.

**a3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Suurin osa ravinnon energiasta muuttuu jo lihaksissa lämmöksi (siksi pyöräilijälle tulee kuuma).
- en: Most of the energy of the food already becomes heat in the muscles (which is why the cyclist gets hot).
- fi-easy: Suurin osa ravinnon energiasta muuttuu jo lihaksissa lämmöksi. Siksi pyöräilijälle tulee kuuma.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että suurin osa ravinnon energiasta muuttuu jo lihaksissa lämmöksi. *(detail: Siksi pyöräilijälle tulee kuuma.)*
  - en: I wrote that most of the food energy already becomes heat in the muscles. *(detail: That is why the cyclist gets hot.)*
  - fi-easy: Kirjoitin, että suurin osa ravinnon energiasta muuttuu jo lihaksissa lämmöksi. *(detail: Siksi pyöräilijälle tulee kuuma.)*

**a4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Lopulta energia päätyy ympäristön lämmöksi; kokonaisenergia säilyy.

### Osa b (5 p; kohtia 4 → 5)

**b1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Hyötyenergia $E = Pt$ ja ravintoenergia $\tfrac{E}{\eta}$.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: The useful energy is $E = Pt$ and the food energy is $\tfrac{E}{\eta}$.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Hyötyenergia $E = Pt$ ja ravintoenergia $\tfrac{E}{\eta}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin hyötyenergian yhtälön $E = Pt$.
  - en: I wrote the equation of the useful energy, $E = Pt$.
  - fi-easy: Kirjoitin hyötyenergian yhtälön $E = Pt$.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Kirjoitin ravintoenergian muodossa $\tfrac{E}{\eta}$.
  - en: I wrote the food energy as $\tfrac{E}{\eta}$.
  - fi-easy: Kirjoitin ravintoenergian muodossa $\tfrac{E}{\eta}$.

**b2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $1\,\text{h} = 3600\,\text{s}$; $2{,}2\,\text{MJ}$.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin viisi banaania.

### Osa c (5 p; kohtia 5 → 5)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $t = \tfrac{\eta E}{P}$.

**c2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Hyödyksi saadaan $0{,}80 \cdot 500\,\text{Wh} = 400\,\text{Wh}$.
- en: The useful energy obtained is $0.80 \cdot 500\,\text{Wh} = 400\,\text{Wh}$.
- fi-easy: Hyödyksi saadaan $0{,}80 \cdot 500\,\text{Wh} = 400\,\text{Wh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin hyödyksi saatavan energian $0{,}80 \cdot 500\,\text{Wh} = 400\,\text{Wh}$.
  - en: I calculated the useful energy $0.80 \cdot 500\,\text{Wh} = 400\,\text{Wh}$.
  - fi-easy: Laskin hyötyenergian: $0{,}80 \cdot 500\,\text{Wh} = 400\,\text{Wh}$.

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $2{,}7\,\text{h}$ eli $2\,\text{h}\ 40\,\text{min}$.

**c5** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Todellisuudessa avustus on usein pienempi ja matka pidempi.

### Osa d (6 p; kohtia 5 → 6)

**d1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Moottorin hyötysuhde $80\,\%$ on yli kolminkertainen lihasten $25\,\%$:iin verrattuna.
- en: The efficiency of the motor, $80\,\%$, is more than three times that of the muscles, $25\,\%$.
- fi-easy: Moottorin hyötysuhde $80\,\%$ on yli kolminkertainen lihasten $25\,\%$:iin verrattuna.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Vertasin hyötysuhteita ja kirjoitin, että moottorin $80\,\%$ on yli kolminkertainen lihasten $25\,\%$:iin nähden.
  - en: I compared the efficiencies and wrote that the motor's $80\,\%$ is more than three times the muscles' $25\,\%$.
  - fi-easy: Vertasin hyötysuhteita. Kirjoitin, että moottorin $80\,\%$ on yli kolminkertainen lihasten $25\,\%$:iin verrattuna.

**d2** · nyt 2 p, oma teksti (transfer) → 2 rastia à 1 p

Nykyinen:
- fi: Ravinnon ja sähkön tuotannossa on omat hyötysuhteensa ja päästönsä, joten koko ketju pitää ottaa huomioon.
- en: The production of food and of electricity have their own efficiencies and emissions, so the whole chain must be taken into account.
- fi-easy: Ravinnon ja sähkön tuotannossa on omat hyötysuhteensa ja päästönsä, joten koko ketju pitää ottaa huomioon.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että ravinnon ja sähkön tuotannossa on omat hyötysuhteensa ja päästönsä.
  - en: I wrote that producing food and producing electricity have their own efficiencies and emissions.
  - fi-easy: Kirjoitin, että ravinnon ja sähkön tuotannossa on omat hyötysuhteensa ja päästönsä.
- ☐ rasti 2 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että vertailussa pitää ottaa huomioon koko ketju, ei vain lihasten ja moottorin hyötysuhteita.
  - en: I wrote that the comparison must take the whole chain into account, not only the efficiencies of the muscles and the motor.
  - fi-easy: Kirjoitin, että koko ketju pitää ottaa huomioon. Pelkät lihasten ja moottorin hyötysuhteet eivät riitä.

**d3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Sähkön tuotantotapa ratkaisee sähköpyörän päästöt; ruoan tuotanto vaatii myös energiaa.
- en: The way the electricity is produced decides the emissions of the electric bicycle; producing food also needs energy.
- fi-easy: Sähkön tuotantotapa ratkaisee sähköpyörän päästöt; ruoan tuotanto vaatii myös energiaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että sähkön tuotantotapa ratkaisee sähköpyörän päästöt ja että myös ruoan tuotanto vaatii energiaa.
  - en: I wrote that the way electricity is produced decides the e-bike's emissions, and that producing food also needs energy.
  - fi-easy: Kirjoitin, että sähkön tuotantotapa ratkaisee sähköpyörän päästöt. Myös ruoan tuotanto vaatii energiaa.

**d4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että pyöräilijä syö joka tapauksessa, joten vertailun tulos riippuu siitä, mitä energiankulutukseen lasketaan.
- en: Notes that the cyclist eats anyway, so the result of the comparison depends on what is counted as energy consumption.
- fi-easy: Toteaa, että pyöräilijä syö joka tapauksessa, joten vertailun tulos riippuu siitä, mitä energiankulutukseen lasketaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että pyöräilijä syö joka tapauksessa, joten tulos riippuu siitä, mitä energiankulutukseen lasketaan.
  - en: I wrote that the cyclist eats anyway, so the result depends on what is counted as energy consumption.
  - fi-easy: Kirjoitin, että pyöräilijä syö joka tapauksessa. Tulos riippuu siitä, mitä energiankulutukseen lasketaan.

**d5** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Perusteltu kokonaisarvio, ei vain yhden luvun vertailu.)*
- en: The conclusion answers the question and is based on the data. *(detail: A justified overall assessment, not just a comparison of one number.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Perusteltu kokonaisarvio, ei vain yhden luvun vertailu.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Kokonaisarvio, jonka syyt on kirjoitettu, ei vain yhden luvun vertailu.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: An overall assessment with its reasons written, not just a comparison of one number.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Kokonaisarvio, jonka syyt on kirjoitettu. Se ei ole vain yhden luvun vertailu.)*
