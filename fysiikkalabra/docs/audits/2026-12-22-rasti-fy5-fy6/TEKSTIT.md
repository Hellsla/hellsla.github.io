# Itsearviointi rastein, FY5 ja FY6: tekstiehdotus (työjono 50.7 ja 50.8, vaihe 1)

Pelkkä ehdotus opettajalle. Mitään sisältöä, sivua tai jaettua tiedostoa ei ole muutettu. Perusta: suunnitelma
[`../2026-12-05-itsearviointi-rastein-suunnitelma.md`](../2026-12-05-itsearviointi-rastein-suunnitelma.md) sekä B 247 ja B 253
(`docs/hyvaksynnat.md`). Sama muoto kuin FY1–FY2:n ehdotuksessa (#1789). Erillisen tarkistuksen (2026-12-22) 25 korjausta ja
lisäykset on viety tähän; jokainen korjaus on verrattu mallivastaukseen.

Lähtötekstit: koe `main`ista (2026-12-22, commit 3af5b7bc); Sovella haaroista `claude/5d-fy5` (#1756, `8a0ab54a`) ja
`claude/5d-fy6` (#1766, `3874e119`), joissa on uudempi teksti. Jos ne muuttuvat ennen yhdistämistä, kurssi-PR lukee tekstit
uudelleen.

## Luettava tästä

- **Säännöt:** yksi rasti = yksi teko, jonka opiskelija voi todeta omasta ratkaisustaan; minä-muoto menneessä; jokainen rasti 1 p; pisin suomenkielinen rasti on 23 ja fi-easy-rasti 21 sanaa; englanniksi kaksi rastia on 31–32 sanaa (kaava yhtenä sanana);
  jokaisen osan ja tehtävän pistesumma on sama kuin nyt (tarkistettu koneellisesti, taulukko alla).
- **Määrät:** FY5 156 kohtaa → 164 rastia (8 kahden pisteen kohtaa jaetaan), FY6 148 → 160 (12 jaetaan). Vapaan tekstin kohtia on
  50 + 50, kaikki kirjoitettu uudelleen. Monivalintatehtäviin (fy5-k1, fy6-k1) ei tule muutoksia.
- **Jaetut avaimet** (17 käytössä FY5:ssä ja FY6:ssa) tekee 50.2; taulukko alla. Sanamuoto on suunnitelman kohdan 3.1, paitsi
  `error_sources` (sama kuin #1789), `graph_read` ja `assumptions`: **nämä kolme poikkeavat kohdasta 3.1 ja odottavat opettajaa.**
  Kohdista, joiden avain ja `detail` säilyvät sellaisinaan, näkyy vain yksi rivi.
- **`detail`** säilyy. Poikkeukset: jaetuissa kohdissa se siirtyy yhden rastin mukaan, jaetaan tai jää pois, jos se vain toistaisi
  rastin; arviointiverbit (arvioi, päättele, totea, perusteltu) on poistettu; viiteen `calculation`-kohtaan (fy5-k2 b3 ja d2,
  fy5-k4 c3, fy6-k5 a2, fy6-k6 c3) on lisätty tulos mallivastauksesta.
- **Ei tässä:** käyttöliittymätekstit (suunnitelman kohta 3.2) ja `### Hyväksytään myös` -rivien nimeäminen rasteihin (B 253 (11);
  tehdään kurssi-PR:ssä).

## Pistesummat (tarkistettu koodilla)

Tarkistus kattaa 86 osaa ja 20 tehtävää: jokaisessa osassa rastien määrä = osan nykyiset pisteet = nykyisten kohtien pisteiden
summa. fi-, en- ja fi-easy-tiedostoissa on samat kohdat, avaimet, tagit ja pisteet.

| tehtävä | nyt p | ehdotus p | | tehtävä | nyt p | ehdotus p |
|---|---|---|---|---|---|---|
| fy5-s1 | 18 | 18 | | fy6-s1 | 15 | 15 |
| fy5-s2 | 15 | 15 | | fy6-s2 | 15 | 15 |
| fy5-s3 | 14 | 14 | | fy6-s3 | 16 | 16 |
| fy5-s4 | 17 | 17 | | fy6-s4 | 14 | 14 |
| fy5-k2 | 15 | 15 | | fy6-k2 | 15 | 15 |
| fy5-k3 | 15 | 15 | | fy6-k3 | 15 | 15 |
| fy5-k4 | 15 | 15 | | fy6-k4 | 15 | 15 |
| fy5-k5 | 15 | 15 | | fy6-k5 | 15 | 15 |
| fy5-k6 | 20 | 20 | | fy6-k6 | 20 | 20 |
| fy5-k7 | 20 | 20 | | fy6-k7 | 20 | 20 |

## Kohdat, joissa jako ei onnistu ilman pisteytyksen muutosta

Laskennallisesti yhtään ei ole: jokainen 20 kahden pisteen kohdasta on voitu jakaa niin, että summa säilyy. Seuraavissa toinen
rasti on kuitenkin lähellä toista tai tarkentaa vaatimusta, joka nykyisessä ohjeessa on vain `detail`-tekstissä tai tehtävässä.
Jos ehdotettua rastia ei hyväksytä, sen jako ei onnistu ilman pisteytyksen muutosta.

| kohta | ongelma | suositus |
|---|---|---|
| fy5-k4 b, `graph_fit` 2 p; fy5-k6 b, `graph_fit` 2 p | Toinen rasti tarkentaa samaa suoraa (pisteiden keskeltä; origon kautta). | Hyväksy: ehto on jo nykyisessä `detail`-tekstissä. |
| fy6-k2 b, `graph_read` 2 p | Toinen rasti (resistanssi suhteena $\Delta U : \Delta I$) on lähellä lukemista. | Hyväksy: rasti koskee laskutapaa, ensimmäinen lukemista. |
| fy6-k5 b, `transfer` 2 p | Toinen rasti (energiat vähennetään, ei lasketa jännite-erosta) ei ole nykyisessä ohjeessa omana tekonaan. | Hyväksy: se on kohdan varsinainen oivallus. |
| fy5-k7 e, `conclusion` 2 p | Toiseksi rastiksi huomio, että tauko ilman suojaimia moninkertaistaa annoksen; suositus saa olla muukin. | Hyväksy. |
| fy6-k6 a, `concept` 2 p | Selitys on lyhyt: hylkiminen ja vaa'an tukivoima. | Hyväksy. |

## Jaettu teksti vaihdettu omaksi tekstiksi (10 kohtaa)

Näissä kohdissa jaettu avain antaisi samaan osaan kaksi sanasta sanaan samaa rastia tai kuvaisi väärää tekoa. Pisteet eivät muutu,
ja uuden rastin tag on sama osaamisalue kuin avaimella (`competencies.json`).

| kohta | syy |
|---|---|
| fy5-s2 d3 ja d4, `assumptions` | kaksi samaa rastia samassa osassa |
| fy5-s4 e1 ja e2, `assumptions` | kaksi samaa rastia samassa osassa |
| fy6-s2 d2 ja d4, `calculation` | kaksi samaa rastia samassa osassa |
| fy6-s4 b4, `reasonableness` | tehtävä vertaa kahta osuutta, ei tulosta tuttuun arvoon |
| fy6-s3 a4, `reasonableness` | tehtävä kysyy muista voimista ja ilman läpilyönnistä |
| fy5-s1 e4, `reasonableness` | tehtävä kysyy, onko kallistumisella merkitystä |
| fy5-k3 d3, `assumptions` | tehtävä kysyy, milloin malli lakkaa pätemästä |

## Avoimet kysymykset

1. **Jaetusta avaimesta omaksi tekstiksi (yllä) ja kolme kohdasta 3.1 poikkeavaa jaettua tekstiä.** Suositus: hyväksy.
2. **Vastaus näkyy rastissa** (luvut, esim. fy5-k7, fy6-k7): rasti näkyy ennen mallivastausta (B 253 (5)), kuten nykyisen ohjeen
   `detail`. Suositus: pidä luvut, koska ilman niitä opiskelija ei voi todeta tulostaan.
3. **Oikeellisuus ja väite.** Rasti ”Kirjoitin, että …” kertoo väitteen sisällön, koska pelkkää perustelun laatua opiskelija ei voi
   itse todeta. Suositus: hyväksy.
4. **Verbilista.** Tehtäväkohtaisten rastien alkuverbit ovat: annoin, ehdotin, etsin, kirjoitin, käsittelin, käytin, laskin, luin,
   nimesin, otin, piirsin, ratkaisin, sovitin, valitsin, vertasin, vähensin (jaetuissa avaimissa lisäksi suunnitelman kohdan 3.1
   verbit). Suositus: 50.2:n rastitarkistuksen listaan otetaan nämä ja FY1–FY2:n verbit.

## Jaetut avaimet (nykyinen → ehdotus, suunnitelman kohta 3.1)

| avain (kohtia FY5 + FY6) | kieli | nykyinen | ehdotus |
|---|---|---|---|
| `graph_axes` (4 + 3) | fi | Akseleilla ovat oikeat suureet ja yksiköt, ja asteikot ovat tasavälisiä. | Merkitsin kuvaajan kummallekin akselille suureen ja yksikön ja valitsin tasavälisen asteikon. |
| `graph_axes` (4 + 3) | en | The axes show the correct quantities and units, and the scales are evenly spaced. | I labelled both axes of the graph with the quantity and its unit and used an evenly spaced scale. |
| `graph_axes` (4 + 3) | fi-easy | Akseleilla ovat oikeat suureet ja yksiköt, ja asteikot ovat tasavälisiä. | Kirjoitin kuvaajan kummallekin akselille suureen ja yksikön. Asteikon välit ovat yhtä pitkät. |
| `graph_points` (4 + 3) | fi | Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan kohtaan. |
| `graph_points` (4 + 3) | en | Each measurement is marked as a separate point in the right place. | I marked each measurement as its own point in the right place. |
| `graph_points` (4 + 3) | fi-easy | Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan paikkaan. |
| `graph_fit` (4 + 3) | fi | Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. | Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi. |
| `graph_fit` (4 + 3) | en | The model is fitted to the points it suits, and the points have not been joined into a broken line. | I drew a straight line or curve that fits the points and did not join the points into a broken line. |
| `graph_fit` (4 + 3) | fi-easy | Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. | Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi. |
| `graph_read` (5 + 3) | fi | Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. | Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta suoran pisteestä ja kirjoitin tai merkitsin pisteet näkyviin. |
| `graph_read` (5 + 3) | en | The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. | I read the slope or other quantity from the graph using two points on the line far apart, and wrote down or marked those points. |
| `graph_read` (5 + 3) | fi-easy | Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. | Luin kulmakertoimen tai muun suureen kuvaajasta. Käytin kahta pistettä, jotka ovat suoralla kaukana toisistaan. Kirjoitin tai merkitsin pisteet näkyviin. |
| `equation` (19 + 21) | fi | Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. | Kirjoitin lähtöyhtälön ja ratkaisin kysytyn suureen symbolein ennen lukuarvojen sijoittamista. |
| `equation` (19 + 21) | en | The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. | I wrote the starting equation and solved for the quantity asked in symbols before substituting any numbers. |
| `equation` (19 + 21) | fi-easy | Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. | Kirjoitin lähtöyhtälön. Ratkaisin kysytyn suureen kirjaimilla ennen kuin sijoitin lukuarvot. |
| `calculation` (18 + 21) | fi | Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| `calculation` (18 + 21) | en | The numerical values are substituted with their units, and the calculation is correct. | I substituted the values with their units and calculated the result. |
| `calculation` (18 + 21) | fi-easy | Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| `units_precision` (21 + 23) | fi | Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| `units_precision` (21 + 23) | en | The answer has the correct unit and a precision that matches the given data. | I wrote the unit in the answer and rounded the answer to the precision of the data. |
| `units_precision` (21 + 23) | fi-easy | Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| `reasonableness` (1 + 4) | fi | Tuloksen järkevyys on arvioitu. | Tarkistin tuloksen järkevyyden vertaamalla sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| `reasonableness` (1 + 4) | en | The reasonableness of the result has been assessed. | I checked that the result is reasonable by comparing it with a familiar value or estimate, and wrote what I noticed. |
| `reasonableness` (1 + 4) | fi-easy | Tuloksen järkevyys on arvioitu. | Tarkistin, onko tulos järkevä. Vertasin sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| `uncertainty` (3 + 3) | fi | Mittauksen epävarmuus on arvioitu. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina) ja sanoin, mistä se tulee. |
| `uncertainty` (3 + 3) | en | The uncertainty of the measurement has been estimated. | I wrote a size for the uncertainty of the measurement (for example ± or a percentage) and said where it comes from. |
| `uncertainty` (3 + 3) | fi-easy | Mittauksen epävarmuus on arvioitu. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina). Sanoin myös, mistä se tulee. |
| `error_sources` (2 + 1) | fi | Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. | Nimesin tärkeimmät virhelähteet ja kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa. |
| `error_sources` (2 + 1) | en | The main sources of error are named, and it is explained how they affect the result. | I named the main sources of error and wrote for each whether it raises or lowers the result or adds scatter. |
| `error_sources` (2 + 1) | fi-easy | Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. | Nimesin tärkeimmät virhelähteet. Kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa. |
| `assumptions` (6 + 1) | fi | Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. | Kirjoitin oletuksen sekä sen, miten ja miksi se vaikuttaa tulokseen. |
| `assumptions` (6 + 1) | en | The assumption is named, and its effect on the result is justified. | I wrote down the assumption and how and why it affects the result. |
| `assumptions` (6 + 1) | fi-easy | Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. | Kirjoitin oletuksen. Kirjoitin myös, miten ja miksi se vaikuttaa tulokseen. |
| `conclusion` (10 + 12) | fi | Johtopäätös vastaa kysymykseen ja perustuu aineistoon. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. |
| `conclusion` (10 + 12) | en | The conclusion answers the question and is based on the data. | I wrote a conclusion that answers the question and names the data or calculation it rests on. |
| `conclusion` (10 + 12) | fi-easy | Johtopäätös vastaa kysymykseen ja perustuu aineistoon. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. |
| `fbd_forces` (3 + 0) | fi | Kaikki kappaleeseen vaikuttavat voimat ovat mukana, eikä kuviossa ole keksittyjä voimia. | Piirsin jokaisen kappaleeseen kohdistuvan voiman enkä piirtänyt voimia, joita ei ole. |
| `fbd_forces` (3 + 0) | en | Every force acting on the object is included, and there are no invented forces. | I drew every force acting on the object and did not draw forces that are not there. |
| `fbd_forces` (3 + 0) | fi-easy | Kaikki kappaleeseen vaikuttavat voimat ovat mukana. Kuviossa ei ole keksittyjä voimia. | Piirsin jokaisen kappaleeseen vaikuttavan voiman. En piirtänyt voimia, joita ei ole. |
| `fbd_directions` (2 + 0) | fi | Jokainen voima osoittaa fysikaalisesti oikeaan suuntaan. | Piirsin jokaisen voimanuolen sen voiman suuntaan. |
| `fbd_directions` (2 + 0) | en | Every force points in the physically correct direction. | I drew each force arrow in the direction of that force. |
| `fbd_directions` (2 + 0) | fi-easy | Jokainen voima osoittaa oikeaan suuntaan. | Piirsin jokaisen voimanuolen sen voiman suuntaan. |
| `fbd_representation` (1 + 0) | fi | Voimanuolet lähtevät kappaleesta järkevästä kohdasta, ja jokaisella voimalla on oma yksiselitteinen nimi. | Aloitin jokaisen voimanuolen kappaleesta oikeasta kohdasta ja nimesin jokaisen voiman omalla symbolilla. |
| `fbd_representation` (1 + 0) | en | Each force arrow starts at a sensible point on the object, and each force has its own unambiguous name. | I started each force arrow from the right point on the object and gave each force its own symbol. |
| `fbd_representation` (1 + 0) | fi-easy | Voimanuolet lähtevät kappaleesta sopivasta kohdasta. Jokaisella voimalla on oma selvä nimi. | Aloitin jokaisen voimanuolen kappaleesta oikeasta kohdasta. Annoin jokaiselle voimalle oman symbolin. |
| `fbd_magnitudes` (1 + 0) | fi | Nuolten pituudet ovat oikeassa suhteessa, kun suuruudet tiedetään, eikä voimia ole sekoitettu komponentteihin, nopeuteen tai kiihtyvyyteen. | Piirsin nuolten pituudet suhteessa voimien suuruuksiin, kun suuruudet tiedetään, enkä piirtänyt komponentteja, nopeutta tai kiihtyvyyttä voimina. |
| `fbd_magnitudes` (1 + 0) | en | The arrow lengths are in the right proportion where the sizes are known, and forces are not mixed up with components, velocity or acceleration. | I drew the arrow lengths in proportion to the sizes of the forces where the sizes are known, and did not draw components, velocity or acceleration as forces. |
| `fbd_magnitudes` (1 + 0) | fi-easy | Nuolten pituudet ovat oikeassa suhteessa, kun suuruudet tiedetään. Voimia ei ole sekoitettu komponentteihin, nopeuteen tai kiihtyvyyteen. | Piirsin nuolten pituudet voimien suuruuksien suhteessa, kun suuruudet tiedetään. En piirtänyt komponentteja, nopeutta tai kiihtyvyyttä voimiksi. |
| `fbd_equations` (2 + 0) | fi | Liikeyhtälöt on muodostettu voimakuviosta: akselit ja positiivinen suunta on valittu, ja etumerkit ovat oikein. | Valitsin akselit ja positiivisen suunnan ja kirjoitin liikeyhtälön voimakuviosta etumerkkeineen. |
| `fbd_equations` (2 + 0) | en | The equations of motion come from the free-body diagram: the axes and the positive direction are chosen, and the signs are right. | I chose the axes and the positive direction and wrote the equation of motion from the free-body diagram, with its signs. |
| `fbd_equations` (2 + 0) | fi-easy | Liikeyhtälöt on tehty voimakuviosta. Akselit ja positiivinen suunta on valittu, ja etumerkit ovat oikein. | Valitsin akselit ja positiivisen suunnan. Kirjoitin liikeyhtälön voimakuviosta etumerkkeineen. |

# Tehtäväkohtaiset tekstit

## fy5-s1 · Torninosturi (FY5 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Laskee momentit vaakasuoran momenttiakselin A suhteen, jolloin painojen varret ovat vaakasuoria etäisyyksiä tornin akselista, ja ottaa huomioon kaikki kolme painoa: kuorman, puomin painon sen painopisteessä ja vastapainon, kunkin momentti oikeaan kiertosuuntaan.
- en: Calculates the moments about the horizontal moment axis A, so that the lever arms of the weights are horizontal distances from the axis of the tower, and takes all three weights into account: the load, the weight of the jib at its centre of mass and the counterweight, each moment in the correct direction of rotation.
- fi-easy: Laskee momentit vaakasuoran momenttiakselin A suhteen. Silloin painojen varret ovat vaakasuoria etäisyyksiä tornin akselista. Ottaa huomioon kaikki kolme painoa: kuorman, puomin painon sen painopisteessä ja vastapainon. Jokaisen momentti on oikeaan kiertosuuntaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin kuorman, puomin ja vastapainon momentit momenttiakselin A suhteen, käytin varsina vaakasuoria etäisyyksiä tornin akselista ja merkitsin kiertosuunnat etumerkeillä.
  - en: I calculated the moments of the load, jib and counterweight about axis A, with horizontal distances from the tower axis as lever arms and signs for the directions of rotation.
  - fi-easy: Laskin kuorman, puomin ja vastapainon momentit akselin A suhteen. Käytin varsina vaakasuoria etäisyyksiä tornin akselista. Merkitsin kiertosuunnat etumerkeillä.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $m_\text{p} g r_\text{p} + m g r - m_\text{v} g r_\text{v} = 0$, josta $r = \dfrac{m_\text{v} r_\text{v} - m_\text{p} r_\text{p}}{m}$; $g$ supistuu.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $r \approx 21\,\text{m}$

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kokonaismomentti kuorman suuntaan on enintään raja: $$\begin{aligned} &m g r_\text{max} + m_\text{p} g r_\text{p} - m_\text{v} g r_\text{v} \\ &= 600\,\text{kNm} \end{aligned}$$, ratkaistuna $m$:n suhteen.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Puomin momentti $471\,\text{kNm}$ ja vastapainon $883\,\text{kNm}$, joten kuorman momentti saa olla $1012\,\text{kNm}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $m \approx 2{,}5\,\text{t}$, pyöristetty alas, koska kuorma saa olla enintään $2579\,\text{kg}$

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että suurempi vastapaino kasvattaa puomin kärjen suurinta kuormaa, koska se pienentää kuorman puolelle jäävää kokonaismomenttia.
- en: States that a larger counterweight increases the greatest load at the tip of the jib, because it reduces the total moment on the side of the load.
- fi-easy: Toteaa, että suurempi vastapaino kasvattaa puomin kärjen suurinta kuormaa. Se pienentää kuorman puolelle jäävää kokonaismomenttia.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että suurempi vastapaino kasvattaa puomin kärjen suurinta kuormaa, koska se pienentää kuorman puolelle jäävää kokonaismomenttia.
  - en: I wrote that a larger counterweight increases the greatest load at the tip, because it reduces the total moment on the side of the load.
  - fi-easy: Kirjoitin, että suurempi vastapaino kasvattaa puomin kärjen suurinta kuormaa. Se pienentää kuorman puolelle jäävää kokonaismomenttia.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Huomaa, että ilman kuormaa kokonaismomentti osoittaa vastapainon suuntaan ja kasvaa vastapainon mukana: nyt se on $412\,\text{kNm}$, ja kahden tonnin lisäyksellä $608\,\text{kNm}$, mikä ylittää rajan.
- en: Notices that without a load the total moment points towards the counterweight and grows with the counterweight: now it is $412\,\text{kNm}$, and with an addition of two tonnes $608\,\text{kNm}$, which exceeds the limit.
- fi-easy: Huomaa, että ilman kuormaa kokonaismomentti osoittaa vastapainon suuntaan. Se kasvaa vastapainon mukana: nyt se on $412\,\text{kNm}$, ja kahden tonnin lisäyksellä $608\,\text{kNm}$. Se ylittää rajan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Laskin kokonaismomentin ilman kuormaa ($412\,\text{kNm}$, kahden tonnin lisäyksellä $608\,\text{kNm}$) ja kirjoitin, että lisäyksen jälkeen raja $600\,\text{kNm}$ ylittyy.
  - en: I calculated the total moment without a load ($412\,\text{kNm}$, with two tonnes added $608\,\text{kNm}$) and wrote that with the addition the limit of $600\,\text{kNm}$ is exceeded.
  - fi-easy: Laskin kokonaismomentin ilman kuormaa: $412\,\text{kNm}$, ja kahden tonnin lisäyksellä $608\,\text{kNm}$. Kirjoitin, että lisäyksen jälkeen raja $600\,\text{kNm}$ ylittyy.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee, että vastapainoa voi lisätä enintään noin $1{,}9\,\text{t}$, jolloin kärjen suurin kuorma olisi noin $3{,}0\,\text{t}$.
- en: Calculates that the counterweight can be increased by at most about $1.9\,\text{t}$, in which case the greatest load at the tip would be about $3.0\,\text{t}$.
- fi-easy: Laskee, että vastapainoa voi lisätä enintään noin $1{,}9\,\text{t}$. Silloin kärjen suurin kuorma olisi noin $3{,}0\,\text{t}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että vastapainoa voi lisätä enintään noin $1{,}9\,\text{t}$ ja että kärjen suurin kuorma olisi silloin noin $3{,}0\,\text{t}$.
  - en: I calculated that the counterweight can be increased by at most about $1.9\,\text{t}$ and that the greatest load at the tip would then be about $3.0\,\text{t}$.
  - fi-easy: Laskin, että vastapainoa voi lisätä enintään noin $1{,}9\,\text{t}$. Silloin kärjen suurin kuorma olisi noin $3{,}0\,\text{t}$.

**c4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ehdotus ei käy sellaisenaan: tehtävän mallissa vastapaino mitoitetaan niin, ettei raja ylity tyhjällä eikä täysin kuormatulla nosturilla.

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `fbd_forces`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Vain paino $\overline{G}$ ja vaijerin jännitysvoima $\overline{S}$; ei keskipakoisvoimaa eikä muuta ulospäin vaikuttavaa voimaa.

**d2** · 1 p · avain `fbd_directions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Paino suoraan alas keskipisteestä; jännitysvoima yläpinnasta vaijeria pitkin ylös ja hieman kohti tornin akselia.

**d3** · 1 p · avain `fbd_magnitudes`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Voimien summa osoittaa vaakasuoraan kohti tornin akselia; normaalikiihtyvyys on piirretty erikseen eikä voimana.

**d4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Arvioi selitystä: ulospäin vaikuttavaa voimaa ei ole. Kuorma pyrkii hitautensa vuoksi jatkamaan suoraan, joten se jää ulommas, kunnes vaijeri on kallistunut niin paljon, että jännitysvoiman vaakakomponentti pitää sen ympyräradalla.
- en: Evaluates the explanation: there is no outward force. Because of its inertia the load tends to continue straight ahead, so it stays farther out until the cable has tilted so much that the horizontal component of the tension keeps it on the circular path.
- fi-easy: Arvioi selitystä: ulospäin vaikuttavaa voimaa ei ole. Kuorma pyrkii hitautensa vuoksi jatkamaan suoraan, joten se jää ulommas. Vaijeri kallistuu niin paljon, että jännitysvoiman vaakakomponentti pitää kuorman ympyräradalla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että ulospäin vaikuttavaa voimaa ei ole: kuorma pyrkii hitautensa vuoksi jatkamaan suoraan, joten vaijeri kallistuu, kunnes jännitysvoiman vaakakomponentti pitää kuorman ympyräradalla.
  - en: I wrote that there is no outward force: by inertia the load tends to go straight, so the cable tilts until the horizontal tension component keeps the load on the circle.
  - fi-easy: Kirjoitin, että ulospäin vaikuttavaa voimaa ei ole. Kuorma pyrkii hitautensa vuoksi jatkamaan suoraan. Vaijeri kallistuu, kunnes jännitysvoiman vaakakomponentti pitää kuorman ympyräradalla.

### Osa e (4 p; kohtia 4 → 4)

**e1** · 1 p · avain `fbd_equations`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Akseli $x$ kohti tornin akselia ja $y$ ylös: $S\sin\theta = m\dfrac{v^2}{r}$ ja $S\cos\theta - mg = 0$.

**e2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\tan\theta = \dfrac{v^2}{rg}$, missä $v = \dfrac{2\pi r}{T}$; massa supistuu.

**e3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\theta \approx 0{,}60^\circ$

**e4** · nyt 1 p, avain `reasonableness` → 1 rasti 1 p

Nykyinen:
- fi: Tuloksen järkevyys on arvioitu. *(detail: Kuorma siirtyy ulospäin vain noin $15\,\text{m} \cdot \tan 0{,}60^\circ \approx 16\,\text{cm}$, joten tasainen kääntäminen ei juuri muuta tilannetta; äkillinen liikkeelle lähtö tai pysähdys sen sijaan heiluttaa kuormaa.)*
- en: The reasonableness of the result has been assessed. *(detail: The load moves outwards by only about $15\,\text{m} \cdot \tan 0.60^\circ \approx 16\,\text{cm}$, so steady turning hardly changes the situation; a sudden start or stop, on the other hand, makes the load swing.)*
- fi-easy: Tuloksen järkevyys on arvioitu. *(detail: Kuorma siirtyy ulospäin vain noin $15\,\text{m} \cdot \tan 0{,}60^\circ \approx 16\,\text{cm}$. Tasainen kääntäminen ei siis juuri muuta tilannetta. Äkillinen liikkeelle lähtö tai pysähdys sen sijaan heiluttaa kuormaa.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, onko kallistumisella merkitystä, ja käytin syynä esimerkiksi kuorman pientä siirtymää ulospäin, noin $16\,\text{cm}$. *(detail: Kuorma siirtyy ulospäin vain noin $15\,\text{m} \cdot \tan 0{,}60^\circ \approx 16\,\text{cm}$, joten tasainen kääntäminen ei juuri muuta tilannetta; äkillinen liikkeelle lähtö tai pysähdys sen sijaan heiluttaa kuormaa.)*
  - en: I wrote whether the tilt matters and used as the reason, for example, the small outward shift of the load, about $16\,\text{cm}$. *(detail: The load moves outwards by only about $15\,\text{m} \cdot \tan 0.60^\circ \approx 16\,\text{cm}$, so steady turning hardly changes the situation; a sudden start or stop, on the other hand, makes the load swing.)*
  - fi-easy: Kirjoitin, onko kallistumisella merkitystä. Käytin syynä esimerkiksi kuorman pientä siirtymää ulospäin, noin $16\,\text{cm}$. *(detail: Kuorma siirtyy ulospäin vain noin $15\,\text{m} \cdot \tan 0{,}60^\circ \approx 16\,\text{cm}$. Tasainen kääntäminen ei siis juuri muuta tilannetta. Äkillinen liikkeelle lähtö tai pysähdys sen sijaan heiluttaa kuormaa.)*

## fy5-s2 · Jupiterin kuut (FY5 Sovella itsenäisesti)

### Osa a (5 p; kohtia 5 → 5)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Johtaa mallista yhteyden $v^2 = \dfrac{\gamma M}{r}$ ehdosta $\gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}$ ja valitsee sen mukaan kuvaajan suureet, esimerkiksi $\tfrac{1}{r}$ ja $v^2$.
- en: Derives from the model the relationship $v^2 = \dfrac{\gamma M}{r}$ from the condition $\gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}$ and chooses the quantities of the graph accordingly, for example $\tfrac{1}{r}$ and $v^2$.
- fi-easy: Johtaa mallista yhteyden $v^2 = \dfrac{\gamma M}{r}$ ehdosta $\gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}$. Valitsee sen mukaan kuvaajan suureet, esimerkiksi $\tfrac{1}{r}$ ja $v^2$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin ehdon $\gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}$, johdin siitä yhteyden $v^2 = \dfrac{\gamma M}{r}$ ja valitsin kuvaajan suureet sen mukaan.
  - en: I wrote the condition $\gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}$, derived from it $v^2 = \dfrac{\gamma M}{r}$ and chose the quantities of the graph accordingly.
  - fi-easy: Kirjoitin ehdon $\gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}$. Johdin siitä yhteyden $v^2 = \dfrac{\gamma M}{r}$. Valitsin kuvaajan suureet sen mukaan.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ratanopeudet on laskettu yhtälöstä $v = \dfrac{2\pi r}{T}$ metreinä ja sekunteina, esimerkiksi Ion $v \approx 17{,}3\,\text{km/s}$.

**a3** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a4** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a5** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Origon kautta kulkeva suora sopii kaikkiin viiteen pisteeseen.

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Suoran kulmakerroin $\gamma M \approx 1{,}27 \cdot 10^{17}\,\text{m}^3/\text{s}^2$ on luettu suoran pisteestä kaukana origosta.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $M = \dfrac{k}{\gamma}$, missä $k$ on kulmakerroin.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $M \approx 1{,}9 \cdot 10^{27}\,\text{kg}$

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että luotaimen kiertoajan on oltava sama kuin Jupiterin pyörähdysaika, ja yhdistää yhtälöt $v = \dfrac{2\pi r}{T}$ ja $v^2 = \dfrac{\gamma M}{r}$.
- en: Justifies that the orbital period of the probe must equal the rotation period of Jupiter, and combines the equations $v = \dfrac{2\pi r}{T}$ and $v^2 = \dfrac{\gamma M}{r}$.
- fi-easy: Perustelee, että luotaimen kiertoajan pitää olla sama kuin Jupiterin pyörähdysaika. Yhdistää yhtälöt $v = \dfrac{2\pi r}{T}$ ja $v^2 = \dfrac{\gamma M}{r}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että luotaimen kiertoajan on oltava sama kuin Jupiterin pyörähdysaika, ja yhdistin yhtälöt $v = \dfrac{2\pi r}{T}$ ja $v^2 = \dfrac{\gamma M}{r}$.
  - en: I wrote that the orbital period of the probe must equal the rotation period of Jupiter, and combined the equations $v = \dfrac{2\pi r}{T}$ and $v^2 = \dfrac{\gamma M}{r}$.
  - fi-easy: Kirjoitin, että luotaimen kiertoajan pitää olla sama kuin Jupiterin pyörähdysaika. Yhdistin yhtälöt $v = \dfrac{2\pi r}{T}$ ja $v^2 = \dfrac{\gamma M}{r}$.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $r^3 = \dfrac{\gamma M T^2}{4\pi^2}$

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} r &\approx 1{,}6 \cdot 10^{8}\,\text{m} \\ &= 160\,000\,\text{km} \end{aligned}$$

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että suurempi massa saa suuremman gravitaatiovoiman mutta tarvitsee samassa suhteessa suuremman keskeisvoiman: kuun massa supistuu yhtälöstä, joten ratanopeus riippuu vain Jupiterin massasta ja radan säteestä.
- en: Explains that a larger mass gets a larger gravitational force but needs a correspondingly larger centripetal force: the mass of the moon cancels from the equation, so the orbital speed depends only on the mass of Jupiter and the radius of the orbit.
- fi-easy: Selittää, että suurempi massa saa suuremman gravitaatiovoiman, mutta se tarvitsee myös samassa suhteessa suuremman keskeisvoiman. Kuun massa supistuu yhtälöstä, joten ratanopeus riippuu vain Jupiterin massasta ja radan säteestä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että kuun massa supistuu yhtälöstä, joten ratanopeus riippuu vain Jupiterin massasta ja radan säteestä.
  - en: I wrote that the mass of the moon cancels from the equation, so the orbital speed depends only on the mass of Jupiter and the radius of the orbit.
  - fi-easy: Kirjoitin, että kuun massa supistuu yhtälöstä. Siksi ratanopeus riippuu vain Jupiterin massasta ja radan säteestä.

**d2** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Väite ei pidä paikkaansa: Ion radalla Ganymedes kiertäisi samalla nopeudella ja samassa ajassa kuin Io.

**d3** · nyt 1 p, avain `assumptions` → 1 rasti 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Kuu kiertää Jupiterin keskipistettä ympyrärataa; tämä edellyttää, että kuun massa on hyvin pieni Jupiterin massaan verrattuna.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: The moon moves in a circular orbit around the centre of Jupiter; this requires that the mass of the moon is very small compared with the mass of Jupiter.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Kuu kiertää ympyrärataa Jupiterin keskipisteen ympäri. Tämä vaatii, että kuun massa on hyvin pieni Jupiterin massaan verrattuna.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin oletuksen, että kuu kiertää ympyrärataa Jupiterin keskipisteen ympäri, mikä edellyttää, että kuun massa on hyvin pieni Jupiterin massaan verrattuna. *(detail: Kuu kiertää Jupiterin keskipistettä ympyrärataa; tämä edellyttää, että kuun massa on hyvin pieni Jupiterin massaan verrattuna.)*
  - en: I wrote the assumption that the moon moves in a circle about Jupiter's centre, which requires the moon's mass to be very small compared with Jupiter's. *(detail: The moon moves in a circular orbit around the centre of Jupiter; this requires that the mass of the moon is very small compared with the mass of Jupiter.)*
  - fi-easy: Kirjoitin oletuksen: kuu kiertää ympyrärataa Jupiterin keskipisteen ympäri. Tämä vaatii, että kuun massa on hyvin pieni Jupiterin massaan verrattuna. *(detail: Kuu kiertää ympyrärataa Jupiterin keskipisteen ympäri. Tämä vaatii, että kuun massa on hyvin pieni Jupiterin massaan verrattuna.)*

**d4** · nyt 1 p, avain `assumptions` → 1 rasti 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Kuuhun vaikuttaa vain Jupiterin gravitaatio: muiden kuiden ja Auringon vetovoima on siihen verrattuna pieni.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: Only the gravity of Jupiter acts on the moon: the attraction of the other moons and the Sun is small in comparison.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Kuuhun vaikuttaa vain Jupiterin gravitaatio. Muiden kuiden ja Auringon vetovoima on siihen verrattuna pieni.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin oletuksen, että muiden kuiden ja Auringon vetovoima on pieni Jupiterin vetovoimaan verrattuna. *(detail: Kuuhun vaikuttaa vain Jupiterin gravitaatio: muiden kuiden ja Auringon vetovoima on siihen verrattuna pieni.)*
  - en: I wrote the assumption that the pull of the other moons and the Sun is small compared with that of Jupiter. *(detail: Only the gravity of Jupiter acts on the moon: the attraction of the other moons and the Sun is small in comparison.)*
  - fi-easy: Kirjoitin oletuksen: muiden kuiden ja Auringon vetovoima on pieni Jupiterin vetovoimaan verrattuna. *(detail: Kuuhun vaikuttaa vain Jupiterin gravitaatio. Muiden kuiden ja Auringon vetovoima on siihen verrattuna pieni.)*

## fy5-s3 · Jousi ja punnukset (FY5 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Valitsee $(m, T^2)$-kuvaajan, koska jaksonajan yhtälöstä seuraa $T^2 = \dfrac{4\pi^2}{k}\,m$, ja laskee jaksonajat $T = t_{10} : 10$.
- en: Chooses the $(m, T^2)$ graph, because the equation of the period gives $T^2 = \dfrac{4\pi^2}{k}\,m$, and calculates the periods $T = t_{10} : 10$.
- fi-easy: Valitsee $(m, T^2)$-kuvaajan, koska jaksonajan yhtälöstä seuraa $T^2 = \dfrac{4\pi^2}{k}\,m$. Laskee jaksonajat $T = t_{10} : 10$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin kuvaajan suureiksi $m$ ja $T^2$, kirjoitin yhteyden $T^2 = \dfrac{4\pi^2}{k}\,m$ ja laskin jaksonajat $T = t_{10} : 10$.
  - en: I chose $m$ and $T^2$ as the quantities of the graph, wrote the relationship $T^2 = \dfrac{4\pi^2}{k}\,m$ and calculated the periods $T = t_{10} : 10$.
  - fi-easy: Valitsin kuvaajan suureiksi $m$ ja $T^2$. Kirjoitin yhteyden $T^2 = \dfrac{4\pi^2}{k}\,m$. Laskin jaksonajat $T = t_{10} : 10$.

**a2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a4** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Suora sovitetaan pisteisiin pakottamatta sitä origon kautta; se leikkaa pystyakselin hieman origon yläpuolella.

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin noin $1{,}98\,\text{s}^2/\text{kg}$ kahdesta kaukana toisistaan olevasta suoran pisteestä.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin on $\dfrac{4\pi^2}{k}$, joten $k = \dfrac{4\pi^2}{\text{kulmakerroin}}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $k \approx 19{,}9\,\text{N/m}$

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Käsiajanoton noin $0{,}2\,\text{s}$:n epävarmuus kymmenen jakson ajassa on jaksonajassa vain $0{,}02\,\text{s}$, ja pisteet poikkeavat suorasta enintään noin $0{,}005\,\text{s}^2$, joten satunnainen vaihtelu ei selitä pystyakselin leikkauskohtaa $0{,}028\,\text{s}^2$.

**c2** · 1 p · avain `error_sources`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Jousen oma massa liikkuu mukana, joten värähtelevä massa on punnuksen massaa suurempi. Lisämassa siirtää suoraa ylöspäin mutta ei muuta kulmakerrointa; leikkauskohdasta saadaan noin $14\,\text{g}$ eli noin kolmasosa jousen massasta.

**c3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Vertaa lepomittaukseen: $k = \dfrac{mg}{x} \approx 20{,}0\,\text{N/m}$ eroaa b-kohdan tuloksesta alle prosentin, joten kaksi eri menetelmää tukevat toisiaan.
- en: Compares with the measurement at rest: $k = \dfrac{mg}{x} \approx 20.0\,\text{N/m}$ differs from the result of part b by less than one percent, so the two different methods support each other.
- fi-easy: Vertaa lepomittaukseen: $k = \dfrac{mg}{x} \approx 20{,}0\,\text{N/m}$. Tämä eroaa b-kohdan tuloksesta alle prosentin, joten kaksi eri menetelmää tukevat toisiaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Vertasin tulosta lepomittauksesta saatavaan arvoon $k = \dfrac{mg}{x} \approx 20{,}0\,\text{N/m}$ ja kirjoitin, että kaksi menetelmää tukevat toisiaan.
  - en: I compared the result with the value from the measurement at rest, $k = \dfrac{mg}{x} \approx 20.0\,\text{N/m}$, and wrote that the two methods support each other.
  - fi-easy: Vertasin tulosta lepomittauksen arvoon $k = \dfrac{mg}{x} \approx 20{,}0\,\text{N/m}$. Kirjoitin, että kaksi menetelmää tukevat toisiaan.

**c4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Jousivakio on luotettava, koska se saadaan kulmakertoimesta; origon kautta pakotettu suora antaisi liian pienen arvon, noin $18{,}9\,\text{N/m}$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää värähtelyn energiaa: ääriasennossa energia $\tfrac{1}{2}kA^2$ on kokonaan potentiaalienergiaa ja tasapainoasemassa kokonaan liike-energiaa, ja värähtelevä massa on punnuksen massa ja c-kohdan lisämassa, mallissa $m_\text{eff} = m + \tfrac{1}{3}m_\text{j}$.
- en: Uses the energy of the oscillation: at an extreme position the energy $\tfrac{1}{2}kA^2$ is entirely potential energy, and at the equilibrium position entirely kinetic energy, and the oscillating mass is the hanging mass plus the added mass of part c, in the model $m_\text{eff} = m + \tfrac{1}{3}m_\text{s}$.
- fi-easy: Käyttää värähtelyn energiaa. Ääriasennossa energia $\tfrac{1}{2}kA^2$ on kokonaan potentiaalienergiaa. Tasapainoasemassa se on kokonaan liike-energiaa. Värähtelevä massa on punnuksen massa ja c-kohdan lisämassa. Mallissa $m_\text{eff} = m + \tfrac{1}{3}m_\text{j}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin energian säilymistä $\tfrac{1}{2}kA^2$ = suurin liike-energia ja otin värähteleväksi massaksi punnuksen massan ja c-kohdan lisämassan.
  - en: I used conservation of energy, $\tfrac{1}{2}kA^2$ = greatest kinetic energy, and took the oscillating mass to be the hanging mass plus the added mass of part c.
  - fi-easy: Käytin energian säilymistä: $\tfrac{1}{2}kA^2$ on yhtä suuri kuin suurin liike-energia. Otin värähteleväksi massaksi punnuksen massan ja c-kohdan lisämassan.

**d2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\tfrac{1}{2}m_\text{eff}v_\text{max}^2 = \tfrac{1}{2}kA^2$, josta $v_\text{max} = A\sqrt{\dfrac{k}{m_\text{eff}}}$

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v_\text{max} \approx 0{,}43\,\text{m/s}$

## fy5-s4 · Urkupilli (FY5 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Tunnistaa jaksonajaksi koko toistuvan aaltomuodon keston eikä kahden vierekkäisen huipun väliä: jakson aikana signaalissa on kaksi erikorkuista huippua.
- en: Identifies the period as the duration of the whole repeating waveform and not the distance between two adjacent peaks: during one period the signal has two peaks of different height.
- fi-easy: Tunnistaa jaksonajaksi koko toistuvan aaltomuodon keston, ei kahden vierekkäisen huipun väliä. Yhden jakson aikana signaalissa on kaksi erikorkuista huippua.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Otin jaksonajaksi koko toistuvan aaltomuodon keston, en kahden vierekkäisen huipun väliä.
  - en: I took the period to be the duration of the whole repeating waveform, not the distance between two adjacent peaks.
  - fi-easy: Otin jaksonajaksi koko toistuvan aaltomuodon keston. En käyttänyt kahden vierekkäisen huipun väliä.

**a2** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Luetaan usean jakson kesto: viisi jaksoa $20{,}0\,\text{ms}$:ssa, joten $T = 4{,}0\,\text{ms}$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $f = 250\,\text{Hz}$

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee seisovalla aallolla: avoimen putken molemmissa päissä on kupu, joten perusvärähtelyssä putken pituus on puolet aallonpituudesta.
- en: Justifies using a standing wave: an open tube has an antinode at both ends, so in the fundamental mode the length of the tube is half the wavelength.
- fi-easy: Perustelee seisovalla aallolla: avoimen putken molemmissa päissä on kupu. Siksi perusvärähtelyssä putken pituus on puolet aallonpituudesta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että avoimen putken molemmissa päissä on kupu, joten perusvärähtelyssä putken pituus on puolet aallonpituudesta.
  - en: I wrote that an open tube has an antinode at both ends, so in the fundamental mode its length is half the wavelength.
  - fi-easy: Kirjoitin, että avoimen putken molemmissa päissä on kupu. Siksi perusvärähtelyssä putken pituus on puolet aallonpituudesta.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $L = \dfrac{\lambda}{2} = \dfrac{v}{2f}$

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $L \approx 0{,}686\,\text{m}$

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että aallonpituus pysyy samana, koska sen määrää pillin pituus, mutta äänen nopeus pienenee, joten taajuus pienenee.
- en: Justifies that the wavelength stays the same, because it is determined by the length of the pipe, but the speed of sound decreases, so the frequency decreases.
- fi-easy: Perustelee, että aallonpituus pysyy samana, koska sen määrää pillin pituus. Äänen nopeus kuitenkin pienenee, joten taajuus pienenee.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että aallonpituus pysyy samana, koska pillin pituus määrää sen, mutta äänen nopeus ja siksi taajuus pienenee.
  - en: I wrote that the wavelength stays the same, because the length of the pipe determines it, but the speed of sound and therefore the frequency decrease.
  - fi-easy: Kirjoitin, että aallonpituus pysyy samana, koska pillin pituus määrää sen. Äänen nopeus pienenee, joten myös taajuus pienenee.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $f' = \dfrac{v'}{2L}$ tai $\dfrac{f'}{f} = \dfrac{v'}{v}$

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} v' &= 343\,\text{m/s} - 12 \cdot 0{,}6\,\text{m/s} \\ &= 335{,}8\,\text{m/s} \end{aligned}$$ ja $f' \approx 244{,}8\,\text{Hz}$

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Taajuus pienenee noin $5\,\text{Hz}$.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee tason kasvun: puolet pienempi etäisyys nelinkertaistaa intensiteetin $I = \dfrac{P}{4\pi r^2}$, joten taso kasvaa $10\,\text{dB} \cdot \lg 4 \approx 6\,\text{dB}$ arvoon $94\,\text{dB}$.
- en: Justifies the rise in level: halving the distance quadruples the intensity $I = \dfrac{P}{4\pi r^2}$, so the level rises by $10\,\text{dB} \cdot \lg 4 \approx 6\,\text{dB}$ to $94\,\text{dB}$.
- fi-easy: Perustelee tason kasvun: kun etäisyys puolittuu, intensiteetti $I = \dfrac{P}{4\pi r^2}$ nelinkertaistuu. Taso kasvaa siis $10\,\text{dB} \cdot \lg 4 \approx 6\,\text{dB}$ arvoon $94\,\text{dB}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että puolet pienempi etäisyys nelinkertaistaa intensiteetin, ja laskin, että taso kasvaa $10\,\text{dB} \cdot \lg 4 \approx 6\,\text{dB}$ arvoon $94\,\text{dB}$.
  - en: I wrote that halving the distance quadruples the intensity, and calculated that the level rises by $10\,\text{dB} \cdot \lg 4 \approx 6\,\text{dB}$ to $94\,\text{dB}$.
  - fi-easy: Kirjoitin, että kun etäisyys puolittuu, intensiteetti nelinkertaistuu. Laskin, että taso kasvaa $10\,\text{dB} \cdot \lg 4 \approx 6\,\text{dB}$ arvoon $94\,\text{dB}$.

**d2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $n = \dfrac{L - 85\,\text{dB}}{3\,\text{dB}}$ ja $t_\text{v} = \dfrac{8\,\text{h}}{2^{\,n}}$

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $t_\text{v} \approx 1\,\text{h}$

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ei jää: kolmen tunnin harjoitus on noin kolminkertainen vertailuaikaan nähden, joten annos on noin kolminkertainen vertailuannokseen nähden ja urkurin kannattaa käyttää kuulonsuojaimia tai harjoitella hiljaisemmin.

### Osa e (3 p; kohtia 3 → 3)

**e1** · nyt 1 p, avain `assumptions` → 1 rasti 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Urut eivät ole pistelähde: pillit ovat metrien levyisellä alueella, joten taso ei kasva $6\,\text{dB}$, kun etäisyys pilleihin puolittuu.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: The organ is not a point source: the pipes are spread over an area several metres wide, so the level does not rise by $6\,\text{dB}$ when the distance to the pipes is halved.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Urut eivät ole pistelähde. Pillit ovat usean metrin levyisellä alueella, joten taso ei kasva $6\,\text{dB}$, kun etäisyys pilleihin puolittuu.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että urut eivät ole pistelähde, joten taso ei kasva $6\,\text{dB}$, kun etäisyys pilleihin puolittuu. *(detail: Urut eivät ole pistelähde: pillit ovat metrien levyisellä alueella, joten taso ei kasva $6\,\text{dB}$, kun etäisyys pilleihin puolittuu.)*
  - en: I wrote that the organ is not a point source, so the level does not rise by $6\,\text{dB}$ when the distance to the pipes is halved. *(detail: The organ is not a point source: the pipes are spread over an area several metres wide, so the level does not rise by $6\,\text{dB}$ when the distance to the pipes is halved.)*
  - fi-easy: Kirjoitin, että urut eivät ole pistelähde. Siksi taso ei kasva $6\,\text{dB}$, kun etäisyys pilleihin puolittuu. *(detail: Urut eivät ole pistelähde. Pillit ovat usean metrin levyisellä alueella, joten taso ei kasva $6\,\text{dB}$, kun etäisyys pilleihin puolittuu.)*

**e2** · nyt 1 p, avain `assumptions` → 1 rasti 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Kirkon seinät ja holvit heijastavat ääntä, joten osa $4{,}0\,\text{m}$:n tasosta on kaikua, joka ei voimistu lähemmäs mentäessä; myös harjoituksessa soitetaan harvoin koko ajan täysillä. Kumpikin tekee arviosta todennäköisesti liian suuren.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: The walls and vaults of the church reflect sound, so part of the level at $4.0\,\text{m}$ is reverberation, which does not get louder closer up; also, during practice the organ is seldom played at full power all the time. Both make the estimate probably too large.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Kirkon seinät ja holvit heijastavat ääntä. Siksi osa $4{,}0\,\text{m}$:n tasosta on kaikua, joka ei voimistu lähemmäs mentäessä. Harjoituksessa soitetaan myös harvoin koko ajan täysillä. Kumpikin tekee arviosta todennäköisesti liian suuren.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että heijastukset tai soiton tauot ja hiljaisemmat kohdat tekevät arviosta todennäköisesti liian suuren. *(detail: Kirkon seinät ja holvit heijastavat ääntä, joten osa $4{,}0\,\text{m}$:n tasosta on kaikua, joka ei voimistu lähemmäs mentäessä; myös harjoituksessa soitetaan harvoin koko ajan täysillä. Kumpikin tekee arviosta todennäköisesti liian suuren.)*
  - en: I wrote that reflections, or pauses and quieter passages in the playing, probably make the estimate too large. *(detail: The walls and vaults of the church reflect sound, so part of the level at $4.0\,\text{m}$ is reverberation, which does not get louder closer up; also, during practice the organ is seldom played at full power all the time. Both make the estimate probably too large.)*
  - fi-easy: Kirjoitin, että kaiku tai soiton tauot ja hiljaisemmat kohdat tekevät arviosta todennäköisesti liian suuren. *(detail: Kirkon seinät ja holvit heijastavat ääntä. Siksi osa $4{,}0\,\text{m}$:n tasosta on kaikua, joka ei voimistu lähemmäs mentäessä. Harjoituksessa soitetaan myös harvoin koko ajan täysillä. Kumpikin tekee arviosta todennäköisesti liian suuren.)*

**e3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Ehdottaa mittausta: melumittarilla mitataan A-painotettu taso urkurin korvan kohdalta koko harjoituksen ajalta ja lasketaan siitä päivän melualtistus, jota verrataan toiminta-arvoihin.
- en: Suggests a measurement: a sound level meter measures the A-weighted level at the organist's ear throughout the practice, and the daily noise exposure calculated from it is compared with the action values.
- fi-easy: Ehdottaa mittausta: melumittarilla mitataan A-painotettu taso urkurin korvan kohdalta koko harjoituksen ajalta. Mittauksesta lasketaan päivän melualtistus, ja sitä verrataan toiminta-arvoihin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Ehdotin mittausta, jossa melumittarilla mitataan A-painotettu taso urkurin korvan kohdalta koko harjoituksen ajan ja päivän melualtistusta verrataan toiminta-arvoihin.
  - en: I suggested a measurement: a sound level meter measures the A-weighted level at the organist's ear throughout the practice, and the daily noise exposure is compared with the action values.
  - fi-easy: Ehdotin mittausta. Melumittari mittaa A-painotetun tason urkurin korvan kohdalta koko harjoituksen ajan. Päivän melualtistusta verrataan toiminta-arvoihin.

## fy5-k2 · Hyppylauta (FY5 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · 1 p · avain `fbd_forces`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Laudan paino, hyppääjän jalkojen lautaan kohdistama voima, tuen B tukivoima ja pultin voima; ei muita voimia.

**a2** · 1 p · avain `fbd_representation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Pultin voima lähtee laudan takapäästä, tukivoima kohdasta B, paino laudan keskeltä ja hyppääjän voima kärjestä.

**a3** · 1 p · avain `fbd_directions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tukivoima osoittaa ylös, laudan paino ja hyppääjän voima alas.

**a4** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että pultin voima osoittaa alas: tuen B suhteen laudan paino ja hyppääjän voima kiertävät lautaa samaan suuntaan, kärki alaspäin, joten pultin voiman on kierrettävä vastakkaiseen suuntaan.
- en: Explains that the force from the bolt points down: about the support B the weight of the board and the diver's force turn the board in the same direction, the tip downwards, so the force from the bolt must turn it in the opposite direction.
- fi-easy: Perustelee, että pultin voima osoittaa alas. Tuen B suhteen laudan paino ja hyppääjän voima kiertävät lautaa samaan suuntaan eli kärki alaspäin. Siksi pultin voiman on kierrettävä vastakkaiseen suuntaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että tuen B suhteen laudan paino ja hyppääjän voima kiertävät kärkeä alaspäin, joten pultin voima osoittaa alas.
  - en: I wrote that about the support B the weight of the board and the diver's force turn the tip downwards, so the force from the bolt points down.
  - fi-easy: Kirjoitin, että tuen B suhteen laudan paino ja hyppääjän voima kiertävät kärkeä alaspäin. Siksi pultin voima osoittaa alas.

### Osa b (5 p; kohtia 4 → 5)

**b1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Momenttiehto tuen B suhteen: $F_\text{A} \cdot 1{,}2\,\text{m} = G \cdot 0{,}8\,\text{m}$ $+ F_\text{h} \cdot 2{,}8\,\text{m}$, missä laudan paino vaikuttaa sen keskeltä.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: Moment condition about the support B: $F_\text{A} \cdot 1.2\,\text{m} = G \cdot 0.8\,\text{m}$ $+ F_\text{h} \cdot 2.8\,\text{m}$, where the weight of the board acts at its middle.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Momenttiehto tuen B suhteen: $F_\text{A} \cdot 1{,}2\,\text{m} = G \cdot 0{,}8\,\text{m}$ $+ F_\text{h} \cdot 2{,}8\,\text{m}$. Laudan paino vaikuttaa laudan keskeltä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin momenttiehdon tuen B suhteen niin, että mukana ovat pultin voima, laudan paino ja hyppääjän voima. *(detail: $F_\text{A} \cdot 1{,}2\,\text{m} = G \cdot 0{,}8\,\text{m}$ $+ F_\text{h} \cdot 2{,}8\,\text{m}$, missä laudan paino vaikuttaa sen keskeltä.)*
  - en: I wrote the moment condition about the support B with the force from the bolt, the weight of the board and the diver's force. *(detail: $F_\text{A} \cdot 1.2\,\text{m} = G \cdot 0.8\,\text{m}$ $+ F_\text{h} \cdot 2.8\,\text{m}$, where the weight of the board acts at its middle.)*
  - fi-easy: Kirjoitin momenttiehdon tuen B suhteen. Mukana ovat pultin voima, laudan paino ja hyppääjän voima. *(detail: $F_\text{A} \cdot 1{,}2\,\text{m} = G \cdot 0{,}8\,\text{m}$ $+ F_\text{h} \cdot 2{,}8\,\text{m}$. Laudan paino vaikuttaa laudan keskeltä.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Ratkaisin momenttiehdosta pultin voiman symbolein ennen lukuarvojen sijoittamista.
  - en: I solved the moment condition for the force from the bolt in symbols before substituting any numbers.
  - fi-easy: Ratkaisin momenttiehdosta pultin voiman kirjaimilla ennen kuin sijoitin lukuarvot.

**b2** · 1 p · avain `fbd_equations`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Pystysuunnassa $N - F_\text{A} - G - F_\text{h} = 0$.

**b3** · nyt 1 p, avain `calculation` → 1 rasti 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.
- en: The numerical values are substituted with their units, and the calculation is correct.
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.

Ehdotus:
- ☐ rasti 1 (avain `calculation`)
  - fi: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: $F_\text{A} \approx 1635\,\text{N}$ ja $N \approx 2616\,\text{N}$.)*
  - en: I substituted the values with their units and calculated the result. *(detail: $F_\text{A} \approx 1635\,\text{N}$ and $N \approx 2616\,\text{N}$.)*
  - fi-easy: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: $F_\text{A} \approx 1635\,\text{N}$ ja $N \approx 2616\,\text{N}$.)*

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F_\text{A} \approx 1{,}6\,\text{kN}$ ja $N \approx 2{,}6\,\text{kN}$.

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että pultin voima pienenee, koska hyppääjän voiman varsi tuen B suhteen lyhenee; tuen kohdallakin laudan paino vaatii vielä pultin voiman.
- en: States that the force from the bolt decreases, because the lever arm of the diver's force about the support B becomes shorter; even above the support the weight of the board still requires a force from the bolt.
- fi-easy: Toteaa, että pultin voima pienenee, koska hyppääjän voiman varsi tuen B suhteen lyhenee. Varsi on voiman etäisyys kiertopisteestä, mitattuna kohtisuoraan voiman suuntaa vastaan. Vielä tuen kohdallakin laudan paino vaatii pultin voiman.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että pultin voima pienenee, koska hyppääjän voiman varsi tuen B suhteen lyhenee, ja että tuen kohdalla laudan paino vaatii vielä pultin voiman.
  - en: I wrote that the force from the bolt decreases because the lever arm of the diver's force about B gets shorter, and that above the support the board's weight still requires it.
  - fi-easy: Kirjoitin, että pultin voima pienenee, koska hyppääjän voiman varsi tuen B suhteen lyhenee. Tuen kohdallakin laudan paino vaatii vielä pultin voiman.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kun $F_\text{A} = 0$, momenttiehto tuen B suhteen on $F_\text{h} \cdot x = G \cdot 0{,}8\,\text{m}$, missä $x$ on hyppääjän etäisyys tuesta B takapään puolella.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $x \approx 0{,}53\,\text{m}$, joten hyppääjä on noin $0{,}67\,\text{m}$:n päässä takapäästä.

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tasapainoasemassa jousivoima on hyppääjän painon suuruinen: $k = \tfrac{mg}{x}$; jaksonaika $T = 2\pi\sqrt{\tfrac{m}{k}}$.

**d2** · nyt 1 p, avain `calculation` → 1 rasti 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.
- en: The numerical values are substituted with their units, and the calculation is correct.
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.

Ehdotus:
- ☐ rasti 1 (avain `calculation`)
  - fi: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: $k \approx 6540\,\text{N/m}$ ja $T \approx 0{,}60\,\text{s}$.)*
  - en: I substituted the values with their units and calculated the result. *(detail: $k \approx 6540\,\text{N/m}$ and $T \approx 0.60\,\text{s}$.)*
  - fi-easy: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: $k \approx 6540\,\text{N/m}$ ja $T \approx 0{,}60\,\text{s}$.)*

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $k \approx 6{,}5 \cdot 10^3\,\text{N/m}$ ja $T \approx 0{,}60\,\text{s}$.

## fy5-k3 · Kuutiosatelliitti (FY5 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Gravitaatiolaki $F = \gamma\tfrac{Mm}{r^2}$.

**a2** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Ottaa etäisyydeksi radan säteen Maan keskipisteestä, $r = R + h = 6891\,\text{km}$, eikä korkeutta maanpinnasta.
- en: Takes the radius of the orbit from the centre of the Earth as the distance, $r = R + h = 6891\,\text{km}$, not the altitude above the surface.
- fi-easy: Ottaa etäisyydeksi radan säteen Maan keskipisteestä, $r = R + h = 6891\,\text{km}$. Etäisyys ei ole korkeus maanpinnasta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin etäisyytenä radan sädettä Maan keskipisteestä, $r = R + h = 6891\,\text{km}$, en korkeutta maanpinnasta.
  - en: I used the radius of the orbit from the centre of the Earth as the distance, $r = R + h = 6891\,\text{km}$, not the altitude above the surface.
  - fi-easy: Käytin etäisyytenä radan sädettä Maan keskipisteestä, $r = R + h = 6891\,\text{km}$. En käyttänyt korkeutta maanpinnasta.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F \approx 34\,\text{N}$.

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Paino maanpinnalla on $mg \approx 39{,}2\,\text{N}$, joten osuus on noin $85$–$86\,\%$.

### Osa b (4 p; kohtia 3 → 4)

**b1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Gravitaatiovoima on satelliitin ainoa voima, ja se antaa normaalikiihtyvyyden: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$, josta $v = \sqrt{\tfrac{\gamma M}{r}}$.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: The gravitational force is the only force on the satellite, and it gives the normal acceleration: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$, from which $v = \sqrt{\tfrac{\gamma M}{r}}$.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Gravitaatiovoima on satelliitin ainoa voima, ja se antaa normaalikiihtyvyyden: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$, josta $v = \sqrt{\tfrac{\gamma M}{r}}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, että gravitaatiovoima antaa satelliitin normaalikiihtyvyyden: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$. *(detail: Gravitaatiovoima on satelliitin ainoa voima, ja se antaa normaalikiihtyvyyden: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$, josta $v = \sqrt{\tfrac{\gamma M}{r}}$.)*
  - en: I wrote that the gravitational force gives the satellite its normal acceleration: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$. *(detail: The gravitational force is the only force on the satellite, and it gives the normal acceleration: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$, from which $v = \sqrt{\tfrac{\gamma M}{r}}$.)*
  - fi-easy: Kirjoitin, että gravitaatiovoima antaa satelliitille normaalikiihtyvyyden: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$. *(detail: Gravitaatiovoima on satelliitin ainoa voima, ja se antaa normaalikiihtyvyyden: $\gamma\tfrac{Mm}{r^2} = m\tfrac{v^2}{r}$, josta $v = \sqrt{\tfrac{\gamma M}{r}}$.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Ratkaisin ratanopeuden symbolein, $v = \sqrt{\tfrac{\gamma M}{r}}$, ennen lukuarvojen sijoittamista.
  - en: I solved for the orbital speed in symbols, $v = \sqrt{\tfrac{\gamma M}{r}}$, before substituting any numbers.
  - fi-easy: Ratkaisin ratanopeuden kirjaimilla, $v = \sqrt{\tfrac{\gamma M}{r}}$, ennen kuin sijoitin lukuarvot.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 7{,}60\,\text{km/s}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $T = \tfrac{2\pi r}{v} \approx 5690\,\text{s} \approx 95\,\text{min}$.

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `fbd_forces`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ainoa voima on Maan gravitaatiovoima; ei keskipakoisvoimaa eikä tukivoimaa.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Gravitaatiovoima ja kiihtyvyys osoittavat kohti Maan keskipistettä ja nopeus radan tangentin suuntaan, omina nuolinaan.
- en: The gravitational force and the acceleration point towards the centre of the Earth and the velocity along the tangent of the orbit, each as an arrow of its own.
- fi-easy: Gravitaatiovoima ja kiihtyvyys osoittavat kohti Maan keskipistettä. Nopeus osoittaa radan tangentin suuntaan. Jokainen on oma nuolensa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Piirsin gravitaatiovoiman ja kiihtyvyyden kohti Maan keskipistettä ja nopeuden radan tangentin suuntaan, jokaisen omana nuolenaan.
  - en: I drew the gravitational force and the acceleration towards the centre of the Earth and the velocity along the tangent, each as its own arrow.
  - fi-easy: Piirsin gravitaatiovoiman ja kiihtyvyyden kohti Maan keskipistettä. Piirsin nopeuden radan tangentin suuntaan. Jokainen on oma nuolensa.

**c3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Kamera ja satelliitti saavat gravitaatiosta saman kiihtyvyyden kohti Maata: ne ovat vapaassa pudotuksessa.
- en: The camera and the satellite get the same acceleration towards the Earth from gravity: they are in free fall.
- fi-easy: Kamera ja satelliitti saavat gravitaatiosta saman kiihtyvyyden kohti Maata. Ne ovat vapaassa pudotuksessa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että kamera ja satelliitti saavat gravitaatiosta saman kiihtyvyyden kohti Maata eli ovat vapaassa pudotuksessa.
  - en: I wrote that gravity gives the camera and the satellite the same acceleration towards the Earth, that is, they are in free fall.
  - fi-easy: Kirjoitin, että kamera ja satelliitti saavat gravitaatiosta saman kiihtyvyyden kohti Maata. Ne ovat vapaassa pudotuksessa.

**c4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että siksi satelliitti ei kohdista kameraan tukivoimaa ja kamera pysyy satelliitin suhteen paikallaan; painottomuus ei tarkoita, että gravitaatio olisi kadonnut.
- en: Explains that therefore the satellite exerts no support force on the camera and the camera stays at rest relative to the satellite; weightlessness does not mean that gravity has disappeared.
- fi-easy: Selittää, että siksi satelliitti ei kohdista kameraan tukivoimaa, ja kamera pysyy paikallaan satelliitin suhteen. Painottomuus ei tarkoita, että gravitaatio olisi kadonnut.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että vapaassa pudotuksessa satelliitti ei tue kameraa, joten kamera pysyy sen suhteen paikallaan, eikä painottomuus tarkoita gravitaation katoamista.
  - en: I wrote that in free fall the satellite does not support the camera, so the camera stays at rest relative to it, and weightlessness does not mean gravity has disappeared.
  - fi-easy: Kirjoitin, että vapaassa pudotuksessa satelliitti ei tue kameraa. Siksi kamera pysyy sen suhteen paikallaan. Painottomuus ei tarkoita, että gravitaatio olisi kadonnut.

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $r = 6771\,\text{km}$ ja $v \approx 7{,}67\,\text{km/s}$.

**d2** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Alemmalla radalla ratanopeus on suurempi, vaikka ilmanvastus jarruttaa, koska $v = \sqrt{\tfrac{\gamma M}{r}}$ kasvaa säteen pienetessä.

**d3** · nyt 1 p, avain `assumptions` → 1 rasti 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Malli pätee, kun ilmanvastus muuttaa rataa kierroksen aikana vain vähän; alempana ilma on tiheämpää, jarrutus kasvaa ja rata madaltuu nopeasti, jolloin liike ei ole enää tasaista ympyräliikettä.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: The model holds when air resistance changes the orbit only a little during one revolution; lower down the air is denser, the braking grows and the orbit sinks quickly, and then the motion is no longer uniform circular motion.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Malli pätee, kun ilmanvastus muuttaa rataa yhden kierroksen aikana vain vähän. Alempana ilma on tiheämpää, jarrutus kasvaa ja rata madaltuu nopeasti. Silloin liike ei ole enää tasaista ympyräliikettä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että ympyräratamalli pätee, kun ilmanvastus muuttaa rataa kierroksen aikana vain vähän, ja että alempana malli ei enää päde. *(detail: Malli pätee, kun ilmanvastus muuttaa rataa kierroksen aikana vain vähän; alempana ilma on tiheämpää, jarrutus kasvaa ja rata madaltuu nopeasti, jolloin liike ei ole enää tasaista ympyräliikettä.)*
  - en: I wrote that the circular orbit model holds while air resistance changes the orbit only a little during one revolution, and that lower down it no longer holds. *(detail: The model holds when air resistance changes the orbit only a little during one revolution; lower down the air is denser, the braking grows and the orbit sinks quickly, and then the motion is no longer uniform circular motion.)*
  - fi-easy: Kirjoitin, että ympyräratamalli pätee, kun ilmanvastus muuttaa rataa kierroksen aikana vain vähän. Alempana malli ei enää päde. *(detail: Malli pätee, kun ilmanvastus muuttaa rataa yhden kierroksen aikana vain vähän. Alempana ilma on tiheämpää, jarrutus kasvaa ja rata madaltuu nopeasti. Silloin liike ei ole enää tasaista ympyräliikettä.)*

## fy5-k4 · Heilurimittaus (FY5 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: $T = \tfrac{t_{10}}{10} \approx 1{,}14\,\text{s}$.
- en: $T = \tfrac{t_{10}}{10} \approx 1.14\,\text{s}$.
- fi-easy: $T = \tfrac{t_{10}}{10} \approx 1{,}14\,\text{s}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin jaksonajan $T = \tfrac{t_{10}}{10} \approx 1{,}14\,\text{s}$.
  - en: I calculated the period $T = \tfrac{t_{10}}{10} \approx 1.14\,\text{s}$.
  - fi-easy: Laskin jaksonajan $T = \tfrac{t_{10}}{10} \approx 1{,}14\,\text{s}$.

**a2** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ajanoton epävarmuus jakautuu kymmenelle jaksolle: $\Delta T = 0{,}2\,\text{s} : 10 = 0{,}02\,\text{s}$.

**a3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että reaktioaika aiheuttaa saman epävarmuuden kellon käynnistykseen ja pysäytykseen mitattiinpa yksi tai kymmenen jaksoa, joten jaksonajan epävarmuus pienenee kymmenesosaan.
- en: Explains that reaction time causes the same uncertainty in starting and stopping the clock whether one or ten periods are measured, so the uncertainty of the period becomes one tenth.
- fi-easy: Perustelee, että reaktioaika aiheuttaa saman epävarmuuden kellon käynnistykseen ja pysäytykseen riippumatta siitä, mitataanko yksi vai kymmenen jaksoa. Siksi jaksonajan epävarmuus pienenee kymmenesosaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että reaktioajan epävarmuus on sama yhden ja kymmenen jakson mittauksessa, joten jaksonajan epävarmuus pienenee kymmenesosaan.
  - en: I wrote that the uncertainty from reaction time is the same whether one or ten periods are timed, so the uncertainty of the period becomes one tenth.
  - fi-easy: Kirjoitin, että reaktioajan epävarmuus on sama, mitataanko yksi vai kymmenen jaksoa. Siksi jaksonajan epävarmuus pienenee kymmenesosaan.

### Osa b (5 p; kohtia 4 → 5)

**b1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee jaksonajat ja niiden neliöt, esimerkiksi $T^2 \approx 1{,}30\,\text{s}^2$ lyhimmällä ja $5{,}30\,\text{s}^2$ pisimmällä heilurilla.
- en: Calculates the periods and their squares, for example $T^2 \approx 1.30\,\text{s}^2$ for the shortest and $5.30\,\text{s}^2$ for the longest pendulum.
- fi-easy: Laskee jaksonajat ja niiden neliöt. Esimerkiksi $T^2 \approx 1{,}30\,\text{s}^2$ lyhimmällä heilurilla ja $5{,}30\,\text{s}^2$ pisimmällä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin jokaisen mittauksen jaksonajan ja sen neliön $T^2$.
  - en: I calculated the period and its square $T^2$ for every measurement.
  - fi-easy: Laskin jokaisesta mittauksesta jaksonajan ja sen neliön $T^2$.

**b2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**b4** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Suora kulkee pisteiden joukon keskeltä, eikä pisteitä ole yhdistetty murtoviivaksi.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: The line passes through the middle of the set of points, and the points have not been joined into a broken line.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Suora kulkee pisteiden joukon keskeltä. Pisteitä ei ole yhdistetty murtoviivaksi.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`)
  - fi: Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi. *(detail: Pisteitä ei ole yhdistetty murtoviivaksi.)*
  - en: I drew a straight line or curve that fits the points and did not join the points into a broken line. *(detail: The points have not been joined into a broken line.)*
  - fi-easy: Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi. *(detail: Pisteitä ei ole yhdistetty murtoviivaksi.)*
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin suoran niin, että se kulkee pisteiden joukon keskeltä. *(detail: Suora kulkee pisteiden joukon keskeltä.)*
  - en: I drew the line so that it passes through the middle of the set of points. *(detail: The line passes through the middle of the set of points.)*
  - fi-easy: Piirsin suoran niin, että se kulkee pisteiden joukon keskeltä. *(detail: Suora kulkee pisteiden joukon keskeltä.)*

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $T^2 = \tfrac{4\pi^2}{g} \cdot L$, joten suoran kulmakerroin on $\tfrac{4\pi^2}{g}$.

**c2** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi pisteistä $(0{,}10\,\text{m};\ 0{,}49\,\text{s}^2)$ ja $(1{,}30\,\text{m};\ 5{,}31\,\text{s}^2)$, kulmakerroin noin $4{,}0\,\text{s}^2/\text{m}$.

**c3** · nyt 1 p, avain `calculation` → 1 rasti 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.
- en: The numerical values are substituted with their units, and the calculation is correct.
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.

Ehdotus:
- ☐ rasti 1 (avain `calculation`)
  - fi: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: Kulmakerroin noin $4{,}02\,\text{s}^2/\text{m}$ ja $g \approx 9{,}83\,\text{m/s}^2$.)*
  - en: I substituted the values with their units and calculated the result. *(detail: Slope about $4.02\,\text{s}^2/\text{m}$ and $g \approx 9.83\,\text{m/s}^2$.)*
  - fi-easy: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: Kulmakerroin noin $4{,}02\,\text{s}^2/\text{m}$ ja $g \approx 9{,}83\,\text{m/s}^2$.)*

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $g \approx 9{,}8\,\text{m/s}^2$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Heilurin pituus on $L = l + r$, missä $r$ on pallon säde, joten $T^2 = \tfrac{4\pi^2}{g}\,(l + r)$: suora on siirtynyt ylöspäin.
- en: The length of the pendulum is $L = l + r$, where $r$ is the radius of the ball, so $T^2 = \tfrac{4\pi^2}{g}\,(l + r)$: the line has shifted upwards.
- fi-easy: Heilurin pituus on $L = l + r$, missä $r$ on pallon säde. Siksi $T^2 = \tfrac{4\pi^2}{g}\,(l + r)$. Suora on siirtynyt ylöspäin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että heilurin pituus on $L = l + r$, joten $T^2 = \tfrac{4\pi^2}{g}\,(l + r)$ ja suora on siirtynyt ylöspäin.
  - en: I wrote that the length of the pendulum is $L = l + r$, so $T^2 = \tfrac{4\pi^2}{g}\,(l + r)$ and the line has shifted upwards.
  - fi-easy: Kirjoitin, että heilurin pituus on $L = l + r$. Siksi $T^2 = \tfrac{4\pi^2}{g}\,(l + r)$, ja suora on siirtynyt ylöspäin.

**d2** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Arvioi säteeksi $1$–$3\,\text{cm}$, noin $2\,\text{cm}$: suora leikkaa $T^2$-akselin noin kohdassa $0{,}09\,\text{s}^2$, ja $0{,}09\,\text{s}^2 : 4{,}0\,\tfrac{\text{s}^2}{\text{m}} \approx 0{,}02\,\text{m}$.
- en: Estimates the radius as $1$–$3\,\text{cm}$, about $2\,\text{cm}$: the line crosses the $T^2$ axis at about $0.09\,\text{s}^2$, and $0.09\,\text{s}^2 : 4.0\,\tfrac{\text{s}^2}{\text{m}} \approx 0.02\,\text{m}$.
- fi-easy: Arvioi säteeksi $1$–$3\,\text{cm}$, noin $2\,\text{cm}$. Suora leikkaa $T^2$-akselin noin kohdassa $0{,}09\,\text{s}^2$, ja $0{,}09\,\text{s}^2 : 4{,}0\,\tfrac{\text{s}^2}{\text{m}} \approx 0{,}02\,\text{m}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin kuvaajasta, missä suora leikkaa $T^2$-akselin, ja laskin pallon säteeksi $1$–$3\,\text{cm}$.
  - en: I read from the graph where the line crosses the $T^2$ axis and calculated a ball radius of $1$–$3\,\text{cm}$.
  - fi-easy: Luin kuvaajasta, missä suora leikkaa $T^2$-akselin. Laskin pallon säteeksi $1$–$3\,\text{cm}$.

**d3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että vakiosuuruinen virhe pituudessa siirtää suoraa mutta ei muuta sen kulmakerrointa, joten kulmakertoimesta määritetty $g$ ei muutu.
- en: States that a constant error in the length shifts the line but does not change its slope, so $g$ determined from the slope does not change.
- fi-easy: Toteaa, että pituuden vakiosuuruinen virhe siirtää suoraa mutta ei muuta sen kulmakerrointa. Siksi kulmakertoimesta määritetty $g$ ei muutu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että vakiosuuruinen virhe pituudessa siirtää suoraa mutta ei muuta kulmakerrointa, joten $g$ ei muutu.
  - en: I wrote that a constant error in the length shifts the line but does not change its slope, so $g$ does not change.
  - fi-easy: Kirjoitin, että pituuden vakiosuuruinen virhe siirtää suoraa. Se ei muuta kulmakerrointa, joten $g$ ei muutu.

## fy5-k5 · Kantele (FY5 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustaajuudella kielellä on solmut päissä ja yksi kupu keskellä; seuraavalla ominaistaajuudella kaksi kupua ja solmu myös keskellä.
- en: At the fundamental frequency the string has nodes at its ends and one antinode in the middle; at the next natural frequency two antinodes and a node also in the middle.
- fi-easy: Perustaajuudella kielellä on solmut päissä ja yksi kupu keskellä. Seuraavalla ominaistaajuudella kupuja on kaksi, ja solmu on myös keskellä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Piirsin perustaajuudelle solmut päihin ja yhden kuvun keskelle sekä seuraavalle ominaistaajuudelle kaksi kupua ja solmun myös keskelle.
  - en: I drew nodes at the ends and one antinode in the middle for the fundamental, and two antinodes with a node also in the middle for the next natural frequency.
  - fi-easy: Piirsin perustaajuudelle solmut päihin ja yhden kuvun keskelle. Seuraavalle ominaistaajuudelle piirsin kaksi kupua ja solmun myös keskelle.

**a2** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Solmut ja kuvut on merkitty ja nimetty kumpaankin kuvioon.
- en: The nodes and antinodes have been marked and named in both figures.
- fi-easy: Solmut ja kuvut on merkitty ja nimetty kummassakin kuviossa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Nimesin solmut ja kuvut kumpaankin kuvioon.
  - en: I labelled the nodes and antinodes in both figures.
  - fi-easy: Nimesin solmut ja kuvut kumpaankin kuvioon.

**a3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Kielessä etenevä aalto heijastuu kiinnitetyistä päistä, ja vastakkaisiin suuntiin etenevät aallot muodostavat seisovan aallon.
- en: A wave travelling along the string is reflected at the fixed ends, and waves travelling in opposite directions form a standing wave.
- fi-easy: Kielessä etenevä aalto heijastuu kiinnitetyistä päistä. Vastakkaisiin suuntiin etenevät aallot muodostavat seisovan aallon.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että aalto heijastuu kiinnitetyistä päistä ja vastakkaisiin suuntiin etenevät aallot muodostavat seisovan aallon.
  - en: I wrote that the wave is reflected at the fixed ends and that waves travelling in opposite directions form a standing wave.
  - fi-easy: Kirjoitin, että aalto heijastuu kiinnitetyistä päistä. Vastakkaisiin suuntiin etenevät aallot muodostavat seisovan aallon.

**a4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Seisova aalto syntyy vain, kun kielen päissä on solmut eli kielen pituus on puolen aallonpituuden monikerta, $L = n \cdot \tfrac{\lambda}{2}$; vain näitä aallonpituuksia vastaavat taajuudet säilyvät.
- en: A standing wave forms only when there are nodes at the ends of the string, that is when the length of the string is a multiple of half a wavelength, $L = n \cdot \tfrac{\lambda}{2}$; only the frequencies corresponding to these wavelengths survive.
- fi-easy: Seisova aalto syntyy vain, kun kielen päissä on solmut eli kielen pituus on puolen aallonpituuden monikerta, $L = n \cdot \tfrac{\lambda}{2}$. Vain näitä aallonpituuksia vastaavat taajuudet säilyvät.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että päissä on oltava solmut eli $L = n \cdot \tfrac{\lambda}{2}$, joten vain näitä aallonpituuksia vastaavat taajuudet säilyvät.
  - en: I wrote that there must be nodes at the ends, that is $L = n \cdot \tfrac{\lambda}{2}$, so only the frequencies of these wavelengths survive.
  - fi-easy: Kirjoitin, että päissä pitää olla solmut eli $L = n \cdot \tfrac{\lambda}{2}$. Vain näitä aallonpituuksia vastaavat taajuudet säilyvät.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Perustaajuudella $L = \tfrac{\lambda_1}{2}$, joten $\lambda_1 = 1{,}10\,\text{m}$, ja $v = f_1 \lambda_1$.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 216\,\text{m/s}$.

**b3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Ominaistaajuudet ovat perustaajuuden monikertoja $f_n = n f_1$: $392\,\text{Hz}$ ja $588\,\text{Hz}$.
- en: The natural frequencies are multiples of the fundamental frequency, $f_n = n f_1$: $392\,\text{Hz}$ and $588\,\text{Hz}$.
- fi-easy: Ominaistaajuudet ovat perustaajuuden monikertoja $f_n = n f_1$: $392\,\text{Hz}$ ja $588\,\text{Hz}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin ominaistaajuudet perustaajuuden monikertoina $f_n = n f_1$ ja sain $392\,\text{Hz}$ ja $588\,\text{Hz}$.
  - en: I calculated the natural frequencies as multiples of the fundamental, $f_n = n f_1$, and got $392\,\text{Hz}$ and $588\,\text{Hz}$.
  - fi-easy: Laskin ominaistaajuudet perustaajuuden monikertoina $f_n = n f_1$. Sain $392\,\text{Hz}$ ja $588\,\text{Hz}$.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda = \tfrac{v}{f} \approx 1{,}75\,\text{m}$.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Ääni saa taajuutensa kielestä, joten taajuus on ilmassa sama kuin kielessä.
- en: The sound gets its frequency from the string, so the frequency in air is the same as on the string.
- fi-easy: Ääni saa taajuutensa kielestä, joten taajuus on ilmassa sama kuin kielessä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ääni saa taajuutensa kielestä, joten taajuus on ilmassa sama kuin kielessä.
  - en: I wrote that the sound gets its frequency from the string, so the frequency in air is the same as on the string.
  - fi-easy: Kirjoitin, että ääni saa taajuutensa kielestä. Siksi taajuus on ilmassa sama kuin kielessä.

**c3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Aallonpituus on eri, koska aallon nopeus riippuu väliaineesta: ilmassa $343\,\text{m/s}$, kielessä noin $216\,\text{m/s}$.
- en: The wavelength is different because the speed of a wave depends on the medium: $343\,\text{m/s}$ in air, about $216\,\text{m/s}$ on the string.
- fi-easy: Aallonpituus on eri, koska aallon nopeus riippuu väliaineesta eli aineesta, jossa aalto etenee. Ilmassa nopeus on $343\,\text{m/s}$ ja kielessä noin $216\,\text{m/s}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että aallonpituus on eri, koska aallon nopeus riippuu väliaineesta.
  - en: I wrote that the wavelength is different because the speed of a wave depends on the medium.
  - fi-easy: Kirjoitin, että aallonpituus on eri, koska aallon nopeus riippuu väliaineesta.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Intensiteetti on kääntäen verrannollinen etäisyyden neliöön: $\tfrac{I_2}{I_1} = \left(\tfrac{1{,}0}{8{,}0}\right)^2 = \tfrac{1}{64}$.
- en: Intensity is inversely proportional to the square of the distance: $\tfrac{I_2}{I_1} = \left(\tfrac{1.0}{8.0}\right)^2 = \tfrac{1}{64}$.
- fi-easy: Intensiteetti on kääntäen verrannollinen etäisyyden neliöön. Kun etäisyys kasvaa, intensiteetti pienenee: $\tfrac{I_2}{I_1} = \left(\tfrac{1{,}0}{8{,}0}\right)^2 = \tfrac{1}{64}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin yhteyttä, jossa intensiteetti on kääntäen verrannollinen etäisyyden neliöön: $\tfrac{I_2}{I_1} = \tfrac{1}{64}$.
  - en: I used the fact that intensity is inversely proportional to the square of the distance: $\tfrac{I_2}{I_1} = \tfrac{1}{64}$.
  - fi-easy: Käytin tietoa, että intensiteetti on kääntäen verrannollinen etäisyyden neliöön: $\tfrac{I_2}{I_1} = \tfrac{1}{64}$.

**d2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $L_2 - L_1 = 10\,\text{dB} \cdot \lg\tfrac{I_2}{I_1}$.

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $L_2 \approx 44\,\text{dB}$.

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Luokassa seinät, katto ja lattia heijastavat ääntä kuulijalle, joten taso on suurempi kuin laskettu.

## fy5-k6 · Kaiku koulun seinästä (FY5 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Ääni kulkee seinään ja takaisin eli matkan $2d$.
- en: The sound travels to the wall and back, that is the distance $2d$.
- fi-easy: Ääni kulkee seinään ja takaisin eli matkan $2d$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Käytin äänen matkana $2d$, koska ääni kulkee seinään ja takaisin.
  - en: I used $2d$ as the distance, because the sound travels to the wall and back.
  - fi-easy: Käytin äänen matkana $2d$, koska ääni kulkee seinään ja takaisin.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v = \tfrac{2d}{t}$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 333\,\text{m/s}$.

### Osa b (5 p; kohtia 4 → 5)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Valitsee akselit niin, että kulmakerroin on nopeus: vaaka-akselilla aika $t$ ja pystyakselilla äänen kulkema matka $2d$.
- en: Chooses the axes so that the slope is the speed: time $t$ on the horizontal axis and the distance travelled by the sound, $2d$, on the vertical axis.
- fi-easy: Valitsee akselit niin, että kulmakerroin on nopeus: vaaka-akselilla on aika $t$ ja pystyakselilla äänen kulkema matka $2d$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin vaaka-akselille ajan $t$ ja pystyakselille äänen kulkeman matkan $2d$, jolloin kulmakerroin on nopeus.
  - en: I put time $t$ on the horizontal axis and the distance travelled, $2d$, on the vertical axis, so that the slope is the speed.
  - fi-easy: Valitsin vaaka-akselille ajan $t$ ja pystyakselille äänen matkan $2d$. Silloin kulmakerroin on nopeus.

**b2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**b4** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Origon kautta kulkeva suora, koska nollamatkan kulkemiseen kuluu nolla aikaa.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A line through the origin, because travelling zero distance takes zero time.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Suora kulkee origon kautta, koska nollamatkan kulkemiseen kuluu nolla aikaa.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`)
  - fi: Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi.
  - en: I drew a straight line or curve that fits the points and did not join the points into a broken line.
  - fi-easy: Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin suoran, joka kulkee origon kautta. *(detail: Origon kautta kulkeva suora, koska nollamatkan kulkemiseen kuluu nolla aikaa.)*
  - en: I drew the line through the origin. *(detail: A line through the origin, because travelling zero distance takes zero time.)*
  - fi-easy: Piirsin suoran, joka kulkee origon kautta. *(detail: Suora kulkee origon kautta, koska nollamatkan kulkemiseen kuluu nolla aikaa.)*

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi origo ja suoran piste $(0{,}40\,\text{s};\ 134{,}5\,\text{m})$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 336\,\text{m/s}$.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee nopeuden lämpötilassa $8{,}0\,{}^\circ\text{C}$: $$\begin{aligned} &331\,\text{m/s} + 8{,}0 \cdot 0{,}6\,\text{m/s} \\ &\approx 336\,\text{m/s} \end{aligned}$$.
- en: Calculates the speed at the temperature $8.0\,{}^\circ\text{C}$: $$\begin{aligned} &331\,\text{m/s} + 8.0 \cdot 0.6\,\text{m/s} \\ &\approx 336\,\text{m/s} \end{aligned}$$.
- fi-easy: Laskee nopeuden lämpötilassa $8{,}0\,{}^\circ\text{C}$: $$\begin{aligned} &331\,\text{m/s} + 8{,}0 \cdot 0{,}6\,\text{m/s} \\ &\approx 336\,\text{m/s} \end{aligned}$$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin äänen nopeuden lämpötilassa $8{,}0\,{}^\circ\text{C}$ ja sain noin $336\,\text{m/s}$.
  - en: I calculated the speed of sound at $8.0\,{}^\circ\text{C}$ and got about $336\,\text{m/s}$.
  - fi-easy: Laskin äänen nopeuden lämpötilassa $8{,}0\,{}^\circ\text{C}$. Sain noin $336\,\text{m/s}$.

**c4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tulokset ovat lähes samat: ero on alle $1\,\%$.

### Osa d (4 p; kohtia 3 → 4)

**d1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Suhteelliset epävarmuudet lasketaan yhteen: lyhimmällä etäisyydellä noin $3\,\%$, pisimmällä noin $0{,}7\,\%$; suurin osuus on ajan epävarmuudella.)*
- en: The uncertainty of the measurement has been estimated. *(detail: The relative uncertainties are added: at the shortest distance about $3\,\%$, at the longest about $0.7\,\%$; the uncertainty of the time has the greatest share.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Suhteelliset epävarmuudet lasketaan yhteen. Lyhimmällä etäisyydellä ne ovat yhteensä noin $3\,\%$ ja pisimmällä noin $0{,}7\,\%$. Suurin osuus on ajan epävarmuudella.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Laskin nopeuden suhteellisen epävarmuuden lyhimmällä etäisyydellä laskemalla etäisyyden ja ajan suhteelliset epävarmuudet yhteen. *(detail: Noin $3\,\%$; suurin osuus on ajan epävarmuudella.)*
  - en: I calculated the relative uncertainty of the speed at the shortest distance by adding the relative uncertainties of distance and time. *(detail: About $3\,\%$; the uncertainty of the time has the greatest share.)*
  - fi-easy: Laskin nopeuden suhteellisen epävarmuuden lyhimmällä etäisyydellä. Laskin yhteen etäisyyden ja ajan suhteelliset epävarmuudet. *(detail: Noin $3\,\%$. Suurin osuus on ajan epävarmuudella.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Laskin samalla tavalla nopeuden suhteellisen epävarmuuden pisimmällä etäisyydellä. *(detail: Noin $0{,}7\,\%$.)*
  - en: I calculated the relative uncertainty of the speed at the longest distance in the same way. *(detail: About $0.7\,\%$.)*
  - fi-easy: Laskin samalla tavalla nopeuden suhteellisen epävarmuuden pisimmällä etäisyydellä. *(detail: Noin $0{,}7\,\%$.)*

**d2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Intensiteetti on kääntäen verrannollinen matkan neliöön: $10\,\text{dB} \cdot \lg\left(\tfrac{130\,\text{m}}{30\,\text{m}}\right)^2 \approx 13\,\text{dB}$.
- en: Intensity is inversely proportional to the square of the distance: $10\,\text{dB} \cdot \lg\left(\tfrac{130\,\text{m}}{30\,\text{m}}\right)^2 \approx 13\,\text{dB}$.
- fi-easy: Intensiteetti on kääntäen verrannollinen matkan neliöön: $10\,\text{dB} \cdot \lg\left(\tfrac{130\,\text{m}}{30\,\text{m}}\right)^2 \approx 13\,\text{dB}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin kaiun tason muutoksen $10\,\text{dB} \cdot \lg\left(\tfrac{130\,\text{m}}{30\,\text{m}}\right)^2 \approx 13\,\text{dB}$.
  - en: I calculated the change in the level of the echo, $10\,\text{dB} \cdot \lg\left(\tfrac{130\,\text{m}}{30\,\text{m}}\right)^2 \approx 13\,\text{dB}$.
  - fi-easy: Laskin kaiun tason muutoksen: $10\,\text{dB} \cdot \lg\left(\tfrac{130\,\text{m}}{30\,\text{m}}\right)^2 \approx 13\,\text{dB}$.

**d3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että pitkä etäisyys pienentää suhteellista epävarmuutta, mutta heikkenevä kaiku erottuu huonommin taustamelusta, mikä rajoittaa etäisyyden kasvattamista.
- en: Concludes that a long distance reduces the relative uncertainty, but a weakening echo stands out less well from the background noise, which limits how far the distance can be increased.
- fi-easy: Päättelee, että pitkä etäisyys pienentää suhteellista epävarmuutta. Heikkenevä kaiku kuitenkin erottuu huonommin taustamelusta, joten etäisyyttä ei voi kasvattaa rajattomasti.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että pitkä etäisyys pienentää suhteellista epävarmuutta, mutta heikko kaiku erottuu huonommin taustamelusta, mikä rajoittaa etäisyyttä.
  - en: I wrote that a long distance reduces the relative uncertainty, but a weak echo stands out less from the noise, which limits the distance.
  - fi-easy: Kirjoitin, että pitkä etäisyys pienentää suhteellista epävarmuutta. Heikko kaiku kuitenkin erottuu huonommin taustamelusta, joten etäisyyttä ei voi kasvattaa rajattomasti.

### Osa e (4 p; kohtia 3 → 4)

**e1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee aallonpituudet $\lambda = \tfrac{v}{f}$: noin $0{,}11$–$1{,}1\,\text{m}$, eli pylväs on matalimpien äänten aallonpituutta kapeampi ja korkeimpienkin vain noin kolmen aallonpituuden levyinen.
- en: Calculates the wavelengths $\lambda = \tfrac{v}{f}$: about $0.11$–$1.1\,\text{m}$, so the post is narrower than the wavelength of the lowest sounds and even for the highest it is only about three wavelengths wide.
- fi-easy: Laskee aallonpituudet $\lambda = \tfrac{v}{f}$: ne ovat noin $0{,}11$–$1{,}1\,\text{m}$. Pylväs on kapeampi kuin matalimpien äänten aallonpituus. Korkeimmillakin äänillä pylväs on vain noin kolmen aallonpituuden levyinen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin aallonpituudet, noin $0{,}11$–$1{,}1\,\text{m}$, ja vertasin niitä pylvään leveyteen $0{,}30\,\text{m}$.
  - en: I calculated the wavelengths, about $0.11$–$1.1\,\text{m}$, and compared them with the width of the post, $0.30\,\text{m}$.
  - fi-easy: Laskin aallonpituudet, noin $0{,}11$–$1{,}1\,\text{m}$. Vertasin niitä pylvään leveyteen $0{,}30\,\text{m}$.

**e2** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Selittää molemmat tilanteet: pitkillä aallonpituuksilla ääni taipuu pylvään ympäri (diffraktio); lyhyillä aallonpituuksilla kapea, pyöreä pylväs heijastaa takaisin vain pienen osan äänestä ja hajottaa sen sivuille. Leveä seinä on monta aallonpituutta leveä ja heijastaa äänen heijastuslain mukaisesti takaisin.
- en: Explains both situations: at long wavelengths the sound bends around the post (diffraction); at short wavelengths a narrow, round post reflects only a small part of the sound back and scatters it sideways. A wide wall is many wavelengths wide and reflects the sound back according to the law of reflection.
- fi-easy: Selittää molemmat tilanteet. Pitkillä aallonpituuksilla ääni taipuu pylvään ympäri (diffraktio). Lyhyillä aallonpituuksilla kapea, pyöreä pylväs heijastaa takaisin vain pienen osan äänestä ja hajottaa sen sivuille. Leveä seinä on monta aallonpituutta leveä, ja se heijastaa äänen takaisin heijastuslain mukaisesti.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että pitkillä aallonpituuksilla ääni taipuu pylvään ympäri (diffraktio).
  - en: I wrote that at long wavelengths the sound bends around the post (diffraction).
  - fi-easy: Kirjoitin, että pitkillä aallonpituuksilla ääni taipuu pylvään ympäri (diffraktio).
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että lyhyillä aallonpituuksilla kapea, pyöreä pylväs hajottaa äänen sivuille, kun taas monta aallonpituutta leveä seinä heijastaa sen takaisin.
  - en: I wrote that at short wavelengths a narrow, round post scatters sound sideways, whereas a wall many wavelengths wide reflects it back.
  - fi-easy: Kirjoitin, että lyhyillä aallonpituuksilla kapea, pyöreä pylväs hajottaa äänen sivuille. Monta aallonpituutta leveä seinä heijastaa äänen takaisin.

**e3** · 1 p · avain `error_sources`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tulos poikkeaa lämpötilan mukaisesta arvosta alle prosentin, mikä on epävarmuuden rajoissa; parannuksia ovat esimerkiksi toistot, pidemmät etäisyydet hiljaisessa paikassa, tuulen ja lämpötilan tarkistus tai kahden mikrofonin menetelmä.

## fy5-k7 · Järjestyksenvalvoja konsertissa (FY5 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = I_0 \cdot 10^{\,L/(10\,\text{dB})}$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I \approx 2{,}0 \cdot 10^{-2}\,\text{W/m}^2$.

**a3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Tasoero $18\,\text{dB}$ vastaa intensiteettien suhdetta $10^{1{,}8} \approx 63$.
- en: A level difference of $18\,\text{dB}$ corresponds to an intensity ratio of $10^{1.8} \approx 63$.
- fi-easy: Tasoero $18\,\text{dB}$ vastaa intensiteettien suhdetta $10^{1{,}8} \approx 63$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että tasoero $18\,\text{dB}$ vastaa intensiteettien suhdetta $10^{1{,}8} \approx 63$.
  - en: I calculated that a level difference of $18\,\text{dB}$ corresponds to an intensity ratio of $10^{1.8} \approx 63$.
  - fi-easy: Laskin, että tasoero $18\,\text{dB}$ vastaa intensiteettien suhdetta $10^{1{,}8} \approx 63$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Laskee $3\,\text{dB}$:n askelten määrän: $103\,\text{dB}$ on kuusi askelta toiminta-arvon yläpuolella, joten vertailuaika puolittuu kuusi kertaa.
- en: Calculates the number of $3\,\text{dB}$ steps: $103\,\text{dB}$ is six steps above the action value, so the reference time halves six times.
- fi-easy: Laskee $3\,\text{dB}$:n askelten määrän: $103\,\text{dB}$ on kuusi askelta toiminta-arvon yläpuolella, joten vertailuaika puolittuu kuusi kertaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin, että $103\,\text{dB}$ on kuusi $3\,\text{dB}$:n askelta toiminta-arvon yläpuolella, ja puolitin vertailuajan kuusi kertaa.
  - en: I calculated that $103\,\text{dB}$ is six $3\,\text{dB}$ steps above the action value, and halved the reference time six times.
  - fi-easy: Laskin, että $103\,\text{dB}$ on kuusi $3\,\text{dB}$:n askelta toiminta-arvon yläpuolella. Puolitin vertailuajan kuusi kertaa.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} t &= 8\,\text{h} : 2^6 \\ &= 0{,}125\,\text{h} \\ &= 7{,}5\,\text{min} \end{aligned}$$.

**b3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Todellinen vaimennus $12\,\text{dB}$ antaa korvalle tason $91\,\text{dB}$, jolla vertailuaika on $2{,}0\,\text{h}$.
- en: The real attenuation $12\,\text{dB}$ gives the ear the level $91\,\text{dB}$, at which the reference time is $2.0\,\text{h}$.
- fi-easy: Todellinen vaimennus $12\,\text{dB}$ antaa korvalle tason $91\,\text{dB}$. Sillä tasolla vertailuaika on $2{,}0\,\text{h}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin tulppien todellisella vaimennuksella korvalle tulevan tason $91\,\text{dB}$ ja sitä vastaavan vertailuajan $2{,}0\,\text{h}$.
  - en: I calculated the level at the ear with the real attenuation of the earplugs, $91\,\text{dB}$, and the matching reference time, $2.0\,\text{h}$.
  - fi-easy: Laskin tulppien todellisella vaimennuksella korvan tason $91\,\text{dB}$. Laskin sitä vastaavan vertailuajan $2{,}0\,\text{h}$.

**b4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Annos ei jää vertailuannoksen alle: neljän tunnin vuoro on kaksi kertaa vertailuaika, joten tulpat eivät riitä.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Intensiteetti on kääntäen verrannollinen etäisyyden neliöön: taso pienenee $10\,\text{dB} \cdot \lg\left(\tfrac{25\,\text{m}}{10\,\text{m}}\right)^2 \approx 8\,\text{dB}$.
- en: Intensity is inversely proportional to the square of the distance: the level decreases by $10\,\text{dB} \cdot \lg\left(\tfrac{25\,\text{m}}{10\,\text{m}}\right)^2 \approx 8\,\text{dB}$.
- fi-easy: Intensiteetti on kääntäen verrannollinen etäisyyden neliöön. Taso pienenee $10\,\text{dB} \cdot \lg\left(\tfrac{25\,\text{m}}{10\,\text{m}}\right)^2 \approx 8\,\text{dB}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin tason pienenemisen $10\,\text{dB} \cdot \lg\left(\tfrac{25\,\text{m}}{10\,\text{m}}\right)^2 \approx 8\,\text{dB}$ käyttäen sitä, että intensiteetti on kääntäen verrannollinen etäisyyden neliöön.
  - en: I calculated the decrease in level, $10\,\text{dB} \cdot \lg\left(\tfrac{25\,\text{m}}{10\,\text{m}}\right)^2 \approx 8\,\text{dB}$, using the inverse square law of intensity.
  - fi-easy: Käytin tietoa, että intensiteetti on kääntäen verrannollinen etäisyyden neliöön. Laskin, että taso pienenee $10\,\text{dB} \cdot \lg\left(\tfrac{25\,\text{m}}{10\,\text{m}}\right)^2 \approx 8\,\text{dB}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $L \approx 95\,\text{dB}$.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Tulppien kanssa korvalle tulee $83\,\text{dB}$, jolla vertailuaika on noin $13\,\text{h}$; tai: neljän tunnin vertailutaso on $88\,\text{dB}$.
- en: With earplugs the ear receives $83\,\text{dB}$, at which the reference time is about $13\,\text{h}$; or: the reference level for four hours is $88\,\text{dB}$.
- fi-easy: Tulppien kanssa korvalle tulee $83\,\text{dB}$. Sillä tasolla vertailuaika on noin $13\,\text{h}$. Tai: neljän tunnin vertailutaso on $88\,\text{dB}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että tulppien kanssa korvalle tulee $83\,\text{dB}$, ja laskin joko vertailuajan (noin $13\,\text{h}$) tai neljän tunnin vertailutason ($88\,\text{dB}$).
  - en: I calculated that $83\,\text{dB}$ reaches the ear with earplugs, and found either the reference time (about $13\,\text{h}$) or the four-hour reference level ($88\,\text{dB}$).
  - fi-easy: Laskin, että tulppien kanssa korvalle tulee $83\,\text{dB}$. Laskin myös joko vertailuajan (noin $13\,\text{h}$) tai neljän tunnin vertailutason ($88\,\text{dB}$).

**c4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Annos jää vertailuannoksen alle, kun tulppia pidetään koko vuoron ajan.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Laskee annoksen kunkin jakson altistusajan ja sen tason vertailuajan suhteiden summana.
- en: Calculates the dose as the sum of the ratios of the exposure time of each period to the reference time of its level.
- fi-easy: Laskee annoksen: kunkin jakson altistusaika jaetaan sen tason vertailuajalla, ja osuudet lasketaan yhteen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin annoksen summana, jossa kunkin jakson altistusaika on jaettu sen tason vertailuajalla.
  - en: I calculated the dose as a sum in which the exposure time of each period is divided by the reference time of its level.
  - fi-easy: Laskin annoksen summana. Jaoin jokaisen jakson altistusajan sen tason vertailuajalla ja laskin osuudet yhteen.

**d2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tasolla $95\,\text{dB}$ vertailuaika on noin $48\,\text{min}$, joten yksi tunti ilman tulppia antaa noin $126\,\%$.

**d3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Kolme tuntia tulppien kanssa antaa $3{,}0\,\text{h} : 12{,}7\,\text{h} \approx 24\,\%$.
- en: Three hours with earplugs give $3.0\,\text{h} : 12.7\,\text{h} \approx 24\,\%$.
- fi-easy: Kolme tuntia tulppien kanssa antaa $3{,}0\,\text{h} : 12{,}7\,\text{h} \approx 24\,\%$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että kolme tuntia tulppien kanssa antaa noin $24\,\%$ vertailuannoksesta.
  - en: I calculated that three hours with earplugs give about $24\,\%$ of the reference dose.
  - fi-easy: Laskin, että kolme tuntia tulppien kanssa antaa noin $24\,\%$ vertailuannoksesta.

**d4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Annos on noin $150\,\%$ eli yli vertailuannoksen.

### Osa e (5 p; kohtia 3 → 5)

**e1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Korvalle tulee $78\,\text{dB}$, vertailuaika on noin $40\,\text{h}$ ja annos noin $10\,\%$.

**e2** · nyt 2 p, avain `conclusion` → 2 rastia à 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Suositus perustuu laskuihin: suojaimet, joita ei tarvitse ottaa pois, antavat pienimmän annoksen, koska d-kohdan mukaan lyhytkin tauko ilman suojaimia moninkertaistaa annoksen; etäisyys pienentää annosta lisää.)*
- en: The conclusion answers the question and is based on the data. *(detail: The recommendation is based on the calculations: protectors that need not be taken off give the smallest dose, because according to part d even a short break without protectors multiplies the dose; distance reduces the dose further.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Suositus perustuu laskuihin. Suojaimet, joita ei tarvitse ottaa pois, antavat pienimmän annoksen, koska d-kohdan mukaan lyhytkin tauko ilman suojaimia moninkertaistaa annoksen. Suurempi etäisyys pienentää annosta lisää.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Suositus perustuu laskuihin: suojaimet, joita ei tarvitse ottaa pois, antavat pienimmän annoksen; etäisyys pienentää annosta lisää.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: The recommendation is based on the calculations: protectors that need not be taken off give the smallest dose; distance reduces the dose further.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Suositus perustuu laskuihin. Suojaimet, joita ei tarvitse ottaa pois, antavat pienimmän annoksen. Suurempi etäisyys pienentää annosta lisää.)*
- ☐ rasti 2 (oma teksti, tag `communication`)
  - fi: Otin suosituksessani huomioon, että lyhytkin tauko ilman suojaimia moninkertaistaa annoksen.
  - en: In my recommendation I took into account that even a short break without protectors multiplies the dose.
  - fi-easy: Otin suosituksessa huomioon, että lyhytkin tauko ilman suojaimia moninkertaistaa annoksen.

**e3** · nyt 2 p, avain `assumptions` → 2 rastia à 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Ainakin kaksi rajoitusta perusteltuna: kaiutintorni ei ole pistemäinen lähde, joten taso pienenee etäisyyden kasvaessa hitaammin kuin mallissa; yleisö ja heijastukset lisäävät melua; taso vaihtelee kappaleiden mukaan; suojainten todellinen vaimennus ja ihmisten kuulon herkkyys vaihtelevat.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: At least two limitations with reasons: the loudspeaker tower is not a point source, so the level decreases more slowly with distance than in the model; the audience and reflections add noise; the level varies with the songs; the real attenuation of the protectors and the sensitivity of people's hearing vary.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Ainakin kaksi rajoitusta perusteltuna. Kaiutintorni ei ole pistemäinen lähde, joten taso pienenee etäisyyden kasvaessa hitaammin kuin mallissa. Yleisö ja heijastukset lisäävät melua. Taso vaihtelee kappaleiden mukaan. Suojainten todellinen vaimennus ja ihmisten kuulon herkkyys vaihtelevat.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin yhden mallin rajoituksen ja sanoin, miten se vaikuttaa tulokseen. *(detail: Esimerkiksi: kaiutintorni ei ole pistemäinen lähde, joten taso pienenee etäisyyden kasvaessa hitaammin kuin mallissa; yleisö ja heijastukset lisäävät melua; taso vaihtelee kappaleiden mukaan; suojainten todellinen vaimennus ja ihmisten kuulon herkkyys vaihtelevat.)*
  - en: I wrote one limitation of the model and said how it affects the result. *(detail: For example: the loudspeaker tower is not a point source, so the level decreases more slowly with distance than in the model; the audience and reflections add noise; the level varies with the songs; the real attenuation of the protectors and the sensitivity of people's hearing vary.)*
  - fi-easy: Kirjoitin yhden mallin rajoituksen. Sanoin myös, miten se vaikuttaa tulokseen. *(detail: Esimerkiksi: kaiutintorni ei ole pistemäinen lähde, joten taso pienenee etäisyyden kasvaessa hitaammin kuin mallissa. Yleisö ja heijastukset lisäävät melua. Taso vaihtelee kappaleiden mukaan. Suojainten todellinen vaimennus ja ihmisten kuulon herkkyys vaihtelevat.)*
- ☐ rasti 2 (oma teksti, tag `transfer`)
  - fi: Kirjoitin toisen, erilaisen rajoituksen ja sanoin, miten se vaikuttaa tulokseen.
  - en: I wrote a second, different limitation and said how it affects the result.
  - fi-easy: Kirjoitin toisen, erilaisen rajoituksen. Sanoin myös, miten se vaikuttaa tulokseen.

## fy6-s1 · Taskulampun paristo (FY6 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Mallintaa pariston ideaaliseksi jännitelähteeksi ja sen kanssa sarjassa olevaksi sisäiseksi resistanssiksi, jolloin napajännite on $U = E - R_\text{s} I$, ja valitsee kuvaajan suureiksi $I$ ja $U$.
- en: Models the battery as an ideal voltage source with an internal resistance in series with it, so that the terminal voltage is $U = E - R_\text{int} I$, and chooses $I$ and $U$ as the quantities of the graph.
- fi-easy: Mallintaa pariston ideaaliseksi jännitelähteeksi ja sen kanssa sarjassa olevaksi sisäiseksi resistanssiksi. Silloin napajännite on $U = E - R_\text{s} I$. Valitsee kuvaajan suureiksi $I$ ja $U$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin pariston mallin, jossa on jännitelähde ja sisäinen resistanssi ($U = E - R_\text{s} I$), ja valitsin kuvaajan suureiksi $I$ ja $U$.
  - en: I wrote a model of the battery with a voltage source and an internal resistance ($U = E - R_\text{int} I$) and chose $I$ and $U$ as the quantities of the graph.
  - fi-easy: Kirjoitin pariston mallin: jännitelähde ja sisäinen resistanssi ($U = E - R_\text{s} I$). Valitsin kuvaajan suureiksi $I$ ja $U$.

**a2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I\ (\text{A})$ vaaka-akselilla ja $U\ (\text{V})$ pystyakselilla; pystyakselin ei tarvitse alkaa nollasta, jos asteikko on merkitty.

**a3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a4** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Suora kulkee pisteiden lomitse ja sitä on jatkettu pystyakselille asti.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin $\dfrac{\Delta U}{\Delta I} \approx -1{,}2\,\text{V/A}$ on luettu piirretyn suoran kahdesta kaukana toisistaan olevasta pisteestä, esimerkiksi $(0{,}10\,\text{A};\ 4{,}48\,\text{V})$ ja $(0{,}60\,\text{A};\ 3{,}88\,\text{V})$, ei vierekkäisistä mittauspisteistä.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $U = E - R_\text{s} I$: $E$ on suoran ja pystyakselin leikkauskohta ($I = 0$) ja $R_\text{s}$ kulmakertoimen vastaluku.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $R_\text{s} = \dfrac{0{,}60\,\text{V}}{0{,}50\,\text{A}}$ ja $E = 4{,}48\,\text{V} + R_\text{s} \cdot 0{,}10\,\text{A}$ tai leikkauskohta luettuna suoralta.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E \approx 4{,}6\,\text{V}$ ja $R_\text{s} \approx 1{,}2\,\Omega$

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = \dfrac{E}{R + R_\text{s}}$, vastuksen teho $P = R I^2$ ja pariston sisällä $P_\text{s} = R_\text{s} I^2$; osuus on $\dfrac{P_\text{s}}{P + P_\text{s}}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = 0{,}50\,\text{A}$, $P = 2{,}0\,\text{W}$ ja $P_\text{s} = 0{,}30\,\text{W}$.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P \approx 2{,}0\,\text{W}$ ja osuus noin $13\,\%$

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `error_sources`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Malli on idealisoitu tässä: se olettaa, että $E$ ja $R_\text{s}$ pysyvät vakioina koko mittauksen ajan. Pariston purkautuminen laskee jännitettä sarjan aikana, joten myöhemmin mitatut jännitteet (suuremmat virrat) ovat liian pieniä: suora on liian jyrkkä ja $R_\text{s}$ tulee liian suureksi (systemaattinen virhe). Koska virtaa kasvatettiin vain yhteen suuntaan, ajan vaikutus sekoittuu kulmakertoimeen. Lämpeneminen muuttaa myös $R_\text{s}$:ää mittauksen aikana (yleensä pienentää sitä), joten sen suunta on epävarma.

**d2** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ääriviivan kulmakerroin poikkeaa sovitetun suoran kulmakertoimesta $\dfrac{2 \cdot 0{,}02\,\text{V}}{0{,}50\,\text{A}} = 0{,}08\,\Omega$, joten $R_\text{s} = (1{,}20 \pm 0{,}08)\,\Omega$ pelkän hajonnan perusteella.

**d3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Ehdottaa parannuksen, joka vähentää purkautumisen vaikutusta: virrat satunnaisessa järjestyksessä, piiri kytkettynä vain lukeman ajan tai sarja toistettuna käänteisessä järjestyksessä ja tulosten vertailu.
- en: Suggests an improvement that reduces the effect of discharging: the currents in random order, the circuit connected only for the time of the reading, or the series repeated in reverse order and the results compared.
- fi-easy: Ehdottaa parannuksen, joka vähentää purkautumisen vaikutusta. Virrat voi mitata satunnaisessa järjestyksessä. Piirin voi kytkeä päälle vain lukeman ajaksi. Sarjan voi myös toistaa käänteisessä järjestyksessä ja verrata tuloksia.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Ehdotin parannusta, joka vähentää pariston purkautumisen vaikutusta, esimerkiksi satunnaisen mittausjärjestyksen tai sarjan toistamisen käänteisessä järjestyksessä.
  - en: I suggested an improvement that reduces the effect of the battery discharging, for example a random order of measurements or repeating the series in reverse order.
  - fi-easy: Ehdotin parannusta, joka vähentää pariston purkautumisen vaikutusta. Virrat voi esimerkiksi mitata satunnaisessa järjestyksessä, tai sarjan voi toistaa käänteisessä järjestyksessä.

**d4** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Arvioi ryöminnän vaikutuksen: jännite laski sarjan aikana noin $0{,}03\,\text{V}$, joten kulmakerroin on enintään noin $\dfrac{0{,}03\,\text{V}}{0{,}50\,\text{A}} = 0{,}06\,\Omega$ liian suuri. Se on samaa suuruusluokkaa kuin hajonnan $0{,}08\,\Omega$, joten $R_\text{s}$ on noin $1{,}1\ldots1{,}2\,\Omega$ ja arvo $1{,}2\,\Omega$ on pikemmin yläraja.)*
- en: The conclusion answers the question and is based on the data. *(detail: Estimates the effect of the creep: the voltage fell by about $0.03\,\text{V}$ during the series, so the slope is too large by at most about $\dfrac{0.03\,\text{V}}{0.50\,\text{A}} = 0.06\,\Omega$. This is of the same order of magnitude as the scatter $0.08\,\Omega$, so $R_\text{int}$ is about $1.1\ldots1.2\,\Omega$ and the value $1.2\,\Omega$ is rather an upper limit.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Arvioi ryöminnän vaikutuksen. Jännite laski sarjan aikana noin $0{,}03\,\text{V}$, joten kulmakerroin on enintään noin $\dfrac{0{,}03\,\text{V}}{0{,}50\,\text{A}} = 0{,}06\,\Omega$ liian suuri. Tämä on samaa suuruusluokkaa kuin hajonta $0{,}08\,\Omega$. Siksi $R_\text{s}$ on noin $1{,}1\ldots1{,}2\,\Omega$, ja arvo $1{,}2\,\Omega$ on pikemmin yläraja.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Jännite laski sarjan aikana noin $0{,}03\,\text{V}$, joten kulmakerroin on enintään noin $\dfrac{0{,}03\,\text{V}}{0{,}50\,\text{A}} = 0{,}06\,\Omega$ liian suuri. Se on samaa suuruusluokkaa kuin hajonnan $0{,}08\,\Omega$, joten $R_\text{s}$ on noin $1{,}1\ldots1{,}2\,\Omega$ ja arvo $1{,}2\,\Omega$ on pikemmin yläraja.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: The voltage dropped by about $0.03\,\text{V}$ during the series, so the slope is at most about $\dfrac{0.03\,\text{V}}{0.50\,\text{A}} = 0.06\,\Omega$ too large. This is of the same order of magnitude as the $0.08\,\Omega$ from the scatter, so $R_\text{int}$ is about $1.1\ldots1.2\,\Omega$ and the value $1.2\,\Omega$ is rather an upper limit.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Jännite laski sarjan aikana noin $0{,}03\,\text{V}$. Siksi kulmakerroin on enintään noin $\dfrac{0{,}03\,\text{V}}{0{,}50\,\text{A}} = 0{,}06\,\Omega$ liian suuri. Se on samaa suuruusluokkaa kuin hajonnan $0{,}08\,\Omega$. $R_\text{s}$ on noin $1{,}1\ldots1{,}2\,\Omega$, ja arvo $1{,}2\,\Omega$ on pikemmin yläraja.)*

## fy6-s2 · Mökin pihavalot (FY6 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Hahmottaa piirin: kaapeli on sarjassa rinnankytkettyjen lamppujen kanssa, ja laskee lamppujen resistanssit nimellisarvoista, esimerkiksi $R = \dfrac{U^2}{P}$: $R_\text{A} = 6{,}0\,\Omega$ ja $R_\text{B} = 12\,\Omega$.
- en: Sees the structure of the circuit: the cable is in series with the lamps connected in parallel. Calculates the resistances of the lamps from the rated values, for example $R = \dfrac{U^2}{P}$: $R_\text{A} = 6.0\,\Omega$ and $R_\text{B} = 12\,\Omega$.
- fi-easy: Hahmottaa piirin: kaapeli on sarjassa rinnan kytkettyjen lamppujen kanssa. Laskee lamppujen resistanssit nimellisarvoista, esimerkiksi $R = \dfrac{U^2}{P}$: $R_\text{A} = 6{,}0\,\Omega$ ja $R_\text{B} = 12\,\Omega$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käsittelin kaapelin sarjassa rinnankytkettyjen lamppujen kanssa ja laskin lamppujen resistanssit nimellisarvoista: $R_\text{A} = 6{,}0\,\Omega$ ja $R_\text{B} = 12\,\Omega$.
  - en: I treated the cable as in series with the lamps in parallel and calculated the lamp resistances from the rated values: $R_\text{A} = 6.0\,\Omega$ and $R_\text{B} = 12\,\Omega$.
  - fi-easy: Käsittelin kaapelin sarjassa rinnan kytkettyjen lamppujen kanssa. Laskin lamppujen resistanssit nimellisarvoista: $R_\text{A} = 6{,}0\,\Omega$ ja $R_\text{B} = 12\,\Omega$.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\dfrac{1}{R_\text{r}} = \dfrac{1}{R_\text{A}} + \dfrac{1}{R_\text{B}}$, $R = R_\text{k} + R_\text{r}$ ja $I = \dfrac{E}{R}$ ratkaistuna ennen lukuarvoja.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $R_\text{r} = 4{,}0\,\Omega$ ja $R = 4{,}8\,\Omega$.

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = 2{,}5\,\text{A}$

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Silmukkasääntö $E - R_\text{k} I - U_\text{L} = 0$ antaa lamppujen jännitteen $U_\text{L} = E - R_\text{k} I$; lampun teho $P = \dfrac{U_\text{L}^2}{R_\text{A}}$.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} U_\text{L} &= 12{,}0\,\text{V} - 0{,}80\,\Omega \cdot 2{,}5\,\text{A} \\ &= 10{,}0\,\text{V} \end{aligned}$$ ja $P_\text{A} = \dfrac{(10{,}0\,\text{V})^2}{6{,}0\,\Omega} = 16{,}7\,\text{W}$.

**b3** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $17\,\text{W}$ on vähemmän kuin nimellinen $24\,\text{W}$, koska kaapelin jännitehäviö jättää lampulle alle $12\,\text{V}$. Tarkistus: akuston teho $30\,\text{W}$ on $16{,}7\,\text{W} + 8{,}3\,\text{W} + 5{,}0\,\text{W}$.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että kokonaisresistanssi kasvaa, kun toinen rinnakkainen haara poistuu, joten akuston virta pienenee: $I = \dfrac{12{,}0\,\text{V}}{6{,}8\,\Omega} \approx 1{,}8\,\text{A}$.
- en: Concludes that the total resistance increases when one parallel branch is removed, so the current from the battery bank decreases: $I = \dfrac{12.0\,\text{V}}{6.8\,\Omega} \approx 1.8\,\text{A}$.
- fi-easy: Päättelee, että kokonaisresistanssi kasvaa, kun toinen rinnakkainen haara poistuu. Siksi akuston virta pienenee: $I = \dfrac{12{,}0\,\text{V}}{6{,}8\,\Omega} \approx 1{,}8\,\text{A}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että kokonaisresistanssi kasvaa, kun toinen haara poistuu, joten akuston virta pienenee noin $1{,}8\,\text{A}$:iin.
  - en: I wrote that the total resistance increases when one branch is removed, so the current from the battery bank decreases to about $1.8\,\text{A}$.
  - fi-easy: Kirjoitin, että kokonaisresistanssi kasvaa, kun toinen haara poistuu. Siksi akuston virta pienenee noin $1{,}8\,\text{A}$:iin.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että pienempi virta pienentää jännitehäviötä kaapelissa ($R_\text{k} I$ pienenee), jolloin lampulle A jää suurempi jännite ja se palaa kirkkaammin, ja että kaapeliin siirtyvä teho $R_\text{k} I^2$ pienenee noin $5{,}0\,\text{W}$:sta $2{,}5\,\text{W}$:iin, joten kaapeli lämpenee vähemmän.
- en: Justifies that a smaller current reduces the voltage drop in the cable ($R_\text{k} I$ decreases), so a larger voltage is left for lamp A and it shines brighter, and that the power transferred to the cable, $R_\text{k} I^2$, decreases from about $5.0\,\text{W}$ to $2.5\,\text{W}$, so the cable warms up less.
- fi-easy: Perustelee, että pienempi virta pienentää jännitehäviötä kaapelissa ($R_\text{k} I$ pienenee). Silloin lampulle A jää suurempi jännite, ja se palaa kirkkaammin. Perustelee myös, että kaapeliin siirtyvä teho $R_\text{k} I^2$ pienenee noin $5{,}0\,\text{W}$:sta $2{,}5\,\text{W}$:iin, joten kaapeli lämpenee vähemmän.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että pienempi virta pienentää kaapelin jännitehäviötä, joten lamppu A saa suuremman jännitteen ja palaa kirkkaammin, ja että kaapeli lämpenee vähemmän.
  - en: I wrote that the smaller current reduces the cable's voltage drop, so lamp A gets more voltage and shines brighter, and that the cable warms less.
  - fi-easy: Kirjoitin, että pienempi virta pienentää kaapelin jännitehäviötä. Lamppu A saa suuremman jännitteen ja palaa kirkkaammin. Kaapeli lämpenee vähemmän.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee lampun A tehon: $U_\text{A} \approx 10{,}6\,\text{V}$ ja $P_\text{A} \approx 18{,}7\,\text{W}$, aiemmin $16{,}7\,\text{W}$.
- en: Calculates the power of lamp A: $U_\text{A} \approx 10.6\,\text{V}$ and $P_\text{A} \approx 18.7\,\text{W}$, previously $16.7\,\text{W}$.
- fi-easy: Laskee lampun A tehon: $U_\text{A} \approx 10{,}6\,\text{V}$ ja $P_\text{A} \approx 18{,}7\,\text{W}$. Aiemmin teho oli $16{,}7\,\text{W}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin lampun A uuden tehon, noin $18{,}7\,\text{W}$ (aiemmin $16{,}7\,\text{W}$).
  - en: I calculated the new power of lamp A, about $18.7\,\text{W}$ (previously $16.7\,\text{W}$).
  - fi-easy: Laskin lampun A uuden tehon: noin $18{,}7\,\text{W}$. Aiemmin se oli $16{,}7\,\text{W}$.

**c4** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Toteaa, että rinnankytketyt lamput eivät ole täysin toisistaan riippumattomia, kun kaapelilla on resistanssi: jos kaapelin resistanssi olisi nolla, lampun A kirkkaus ei muuttuisi.)*
- en: The conclusion answers the question and is based on the data. *(detail: States that lamps connected in parallel are not completely independent of each other when the cable has resistance: if the resistance of the cable were zero, the brightness of lamp A would not change.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Toteaa, että rinnan kytketyt lamput eivät ole täysin toisistaan riippumattomia, kun kaapelilla on resistanssi. Jos kaapelin resistanssi olisi nolla, lampun A kirkkaus ei muuttuisi.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Rinnankytketyt lamput eivät ole täysin toisistaan riippumattomia, kun kaapelilla on resistanssi: jos kaapelin resistanssi olisi nolla, lampun A kirkkaus ei muuttuisi.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: Lamps connected in parallel are not fully independent of each other when the cable has resistance: if the resistance of the cable were zero, the brightness of lamp A would not change.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Rinnan kytketyt lamput eivät ole täysin toisistaan riippumattomia, kun kaapelilla on resistanssi. Jos kaapelin resistanssi olisi nolla, lampun A kirkkaus ei muuttuisi.)*

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kolme rinnakkaista lamppua: $\dfrac{1}{R_\text{r}} = \dfrac{1}{R_\text{A}} + \dfrac{1}{R_\text{B}} + \dfrac{1}{R_\text{C}}$ ja $I = \dfrac{E}{R_\text{k} + R_\text{r}}$.

**d2** · nyt 1 p, avain `calculation` → 1 rasti 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: $R_\text{C} = \dfrac{(12\,\text{V})^2}{36\,\text{W}} = 4{,}0\,\Omega$, $R_\text{r} = 2{,}0\,\Omega$ ja $I = \dfrac{12{,}0\,\text{V}}{2{,}8\,\Omega} = 4{,}3\,\text{A}$.)*
- en: The numerical values are substituted with their units, and the calculation is correct. *(detail: $R_\text{C} = \dfrac{(12\,\text{V})^2}{36\,\text{W}} = 4.0\,\Omega$, $R_\text{par} = 2.0\,\Omega$ and $I = \dfrac{12.0\,\text{V}}{2.8\,\Omega} = 4.3\,\text{A}$.)*
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: $R_\text{C} = \dfrac{(12\,\text{V})^2}{36\,\text{W}} = 4{,}0\,\Omega$, $R_\text{r} = 2{,}0\,\Omega$ ja $I = \dfrac{12{,}0\,\text{V}}{2{,}8\,\Omega} = 4{,}3\,\text{A}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin lampun C resistanssin $4{,}0\,\Omega$ ja akustosta tulevan virran $4{,}3\,\text{A}$. *(detail: $R_\text{C} = \dfrac{(12\,\text{V})^2}{36\,\text{W}} = 4{,}0\,\Omega$, $R_\text{r} = 2{,}0\,\Omega$ ja $I = \dfrac{12{,}0\,\text{V}}{2{,}8\,\Omega} = 4{,}3\,\text{A}$.)*
  - en: I calculated the resistance of lamp C, $4.0\,\Omega$, and the current from the battery bank, $4.3\,\text{A}$. *(detail: $R_\text{C} = \dfrac{(12\,\text{V})^2}{36\,\text{W}} = 4.0\,\Omega$, $R_\text{par} = 2.0\,\Omega$ and $I = \dfrac{12.0\,\text{V}}{2.8\,\Omega} = 4.3\,\text{A}$.)*
  - fi-easy: Laskin lampun C resistanssin $4{,}0\,\Omega$. Laskin akustosta tulevan virran $4{,}3\,\text{A}$. *(detail: $R_\text{C} = \dfrac{(12\,\text{V})^2}{36\,\text{W}} = 4{,}0\,\Omega$, $R_\text{r} = 2{,}0\,\Omega$ ja $I = \dfrac{12{,}0\,\text{V}}{2{,}8\,\Omega} = 4{,}3\,\text{A}$.)*

**d3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Virta $4{,}3\,\text{A}$ ylittää sulakkeen $3{,}15\,\text{A}$ ja kaapelin sallitun $4{,}0\,\text{A}$, joten kolmatta lamppua ei pidä kytkeä. Näin pieni ylitys ei välttämättä polta sulaketta pitkään aikaan (toiminta-aika riippuu sulakkeen tyypistä). Sulake mitoitetaan suojaamaan heikointa osaa eli kaapelia, joten sen nimellisvirta on kaapelin sallittua virtaa pienempi.

**d4** · nyt 1 p, avain `calculation` → 1 rasti 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Lamppujen jännite on $R_\text{r} I = 2{,}0\,\Omega \cdot 4{,}3\,\text{A} \approx 8{,}6\,\text{V}$, joten lamput palavat himmeämmin kuin $10{,}0\,\text{V}$:n jännitteellä.)*
- en: The numerical values are substituted with their units, and the calculation is correct. *(detail: The voltage of the lamps is $R_\text{par} I = 2.0\,\Omega \cdot 4.3\,\text{A} \approx 8.6\,\text{V}$, so the lamps shine dimmer than at a voltage of $10.0\,\text{V}$.)*
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Lamppujen jännite on $R_\text{r} I = 2{,}0\,\Omega \cdot 4{,}3\,\text{A} \approx 8{,}6\,\text{V}$. Lamput palavat siksi himmeämmin kuin $10{,}0\,\text{V}$:n jännitteellä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin lamppujen uuden jännitteen, noin $8{,}6\,\text{V}$. *(detail: Lamppujen jännite on $R_\text{r} I = 2{,}0\,\Omega \cdot 4{,}3\,\text{A} \approx 8{,}6\,\text{V}$, joten lamput palavat himmeämmin kuin $10{,}0\,\text{V}$:n jännitteellä.)*
  - en: I calculated the new voltage of the lamps, about $8.6\,\text{V}$. *(detail: The voltage of the lamps is $R_\text{par} I = 2.0\,\Omega \cdot 4.3\,\text{A} \approx 8.6\,\text{V}$, so the lamps shine dimmer than at a voltage of $10.0\,\text{V}$.)*
  - fi-easy: Laskin lamppujen uuden jännitteen: noin $8{,}6\,\text{V}$. *(detail: Lamppujen jännite on $R_\text{r} I = 2{,}0\,\Omega \cdot 4{,}3\,\text{A} \approx 8{,}6\,\text{V}$. Lamput palavat siksi himmeämmin kuin $10{,}0\,\text{V}$:n jännitteellä.)*

## fy6-s3 · Ruiskumaalaus (FY6 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Homogeenisessa kentässä $E = \dfrac{U}{d}$ ja pisaraan vaikuttaa voima $F = qE$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E = \dfrac{60\,000\,\text{V}}{0{,}20\,\text{m}} = 3{,}0 \cdot 10^{5}\,\text{V/m}$

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F \approx 1{,}8 \cdot 10^{-7}\,\text{N}$

**a4** · nyt 1 p, avain `reasonableness` → 1 rasti 1 p

Nykyinen:
- fi: Tuloksen järkevyys on arvioitu. *(detail: Paino $mg \approx 3{,}9 \cdot 10^{-9}\,\text{N}$ on vain noin $2\,\%$ sähkövoimasta, joten sen voi jättää huomiotta. Ilmanvastus on lähtöhetkellä nolla, mutta se kasvaa nopeuden kasvaessa ja voi tulla merkittäväksi (c-kohta). Kenttä on noin kymmenesosa ilman läpilyöntilujuudesta, joten kipinöintiä ei synny.)*
- en: The reasonableness of the result has been assessed. *(detail: The weight $mg \approx 3.9 \cdot 10^{-9}\,\text{N}$ is only about $2\,\%$ of the electric force, so it can be ignored. Air resistance is zero at the start, but it grows with the speed and can become significant (part c). The field is about a tenth of the dielectric strength of air, so no sparking occurs.)*
- fi-easy: Tuloksen järkevyys on arvioitu. *(detail: Paino $mg \approx 3{,}9 \cdot 10^{-9}\,\text{N}$ on vain noin $2\,\%$ sähkövoimasta, joten sen voi jättää huomiotta. Ilmanvastus on lähtöhetkellä nolla. Se kuitenkin kasvaa, kun nopeus kasvaa, ja voi tulla merkittäväksi (c-kohta). Kenttä on noin kymmenesosa ilman läpilyöntilujuudesta, joten kipinöintiä ei synny.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Vertasin pisaran painoa sähkövoimaan, mainitsin ilmanvastuksen ja vertasin kentän voimakkuutta ilman läpilyöntilujuuteen. *(detail: Paino $mg \approx 3{,}9 \cdot 10^{-9}\,\text{N}$ on vain noin $2\,\%$ sähkövoimasta, joten sen voi jättää huomiotta. Ilmanvastus on lähtöhetkellä nolla, mutta se kasvaa nopeuden kasvaessa ja voi tulla merkittäväksi (c-kohta). Kenttä on noin kymmenesosa ilman läpilyöntilujuudesta, joten kipinöintiä ei synny.)*
  - en: I compared the weight of the droplet with the electric force, mentioned air resistance and compared the field strength with the dielectric strength of air. *(detail: The weight $mg \approx 3.9 \cdot 10^{-9}\,\text{N}$ is only about $2\,\%$ of the electric force, so it can be ignored. Air resistance is zero at the start, but it grows with the speed and can become significant (part c). The field is about a tenth of the dielectric strength of air, so no sparking occurs.)*
  - fi-easy: Vertasin pisaran painoa sähkövoimaan ja mainitsin ilmanvastuksen. Vertasin kentän voimakkuutta ilman läpilyöntilujuuteen. *(detail: Paino $mg \approx 3{,}9 \cdot 10^{-9}\,\text{N}$ on vain noin $2\,\%$ sähkövoimasta, joten sen voi jättää huomiotta. Ilmanvastus on lähtöhetkellä nolla. Se kuitenkin kasvaa, kun nopeus kasvaa, ja voi tulla merkittäväksi (c-kohta). Kenttä on noin kymmenesosa ilman läpilyöntilujuudesta, joten kipinöintiä ei synny.)*

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Valitsee energiaperiaatteen: sähkökentän tekemä työ $qU$ kasvattaa pisaran liike-energiaa, kun paino ja ilmanvastus jätetään pois, ja sanoo tämän oletuksen; kentän voimakkuutta tai kiihtyvyyttä ei tarvita.
- en: Chooses the principle of energy: the work done by the electric field, $qU$, increases the kinetic energy of the droplet when weight and air resistance are left out, and states this assumption; the strength of the field or the acceleration is not needed.
- fi-easy: Valitsee energiaperiaatteen. Sähkökentän tekemä työ $qU$ kasvattaa pisaran liike-energiaa, kun paino ja ilmanvastus jätetään pois. Oppilas sanoo tämän oletuksen. Kentän voimakkuutta tai kiihtyvyyttä ei tarvita.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin energiaperiaatetta, jossa sähkökentän työ $qU$ muuttuu liike-energiaksi, ja kirjoitin oletuksen, että paino ja ilmanvastus jätetään pois.
  - en: I used the principle of energy, in which the work $qU$ of the field becomes kinetic energy, and wrote the assumption that weight and air resistance are left out.
  - fi-easy: Käytin energiaperiaatetta: sähkökentän työ $qU$ muuttuu liike-energiaksi. Kirjoitin oletuksen, että paino ja ilmanvastus jätetään pois.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $q U = \dfrac{1}{2} m v^2$, josta $v = \sqrt{\dfrac{2 q U}{m}}$; $U$ on suutinlevyn ja työkappaleen potentiaaliero.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} qU &= 6{,}0 \cdot 10^{-13}\,\text{C} \cdot 6{,}0 \cdot 10^{4}\,\text{V} \\ &= 3{,}6 \cdot 10^{-8}\,\text{J} \end{aligned}$$ ja $v = \sqrt{\dfrac{2 \cdot 3{,}6 \cdot 10^{-8}\,\text{J}}{4{,}0 \cdot 10^{-10}\,\text{kg}}}$.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 13\,\text{m/s}$

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Tunnistaa, että b-kohdan malli jätti ilmanvastuksen pois: ilma vastustaa pisaran liikettä, ja nopeuden kasvaessa ilmanvastus kasvaa, kunnes se on likimain yhtä suuri kuin sähkövoima.
- en: Recognises that the model of part b left out air resistance: air resists the motion of the droplet, and as the speed increases, air resistance increases until it is approximately equal to the electric force.
- fi-easy: Tunnistaa, että b-kohdan malli jätti ilmanvastuksen pois. Ilma vastustaa pisaran liikettä. Kun nopeus kasvaa, ilmanvastus kasvaa, kunnes se on likimain yhtä suuri kuin sähkövoima.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että b-kohdan malli jätti ilmanvastuksen pois ja että ilmanvastus kasvaa nopeuden mukana, kunnes se on likimain yhtä suuri kuin sähkövoima.
  - en: I wrote that the model of part b left out air resistance, which increases with speed until it is approximately equal to the electric force.
  - fi-easy: Kirjoitin, että b-kohdan malli jätti ilmanvastuksen pois. Ilmanvastus kasvaa, kun nopeus kasvaa, kunnes se on likimain yhtä suuri kuin sähkövoima.

**c2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee todellisen liike-energian $\dfrac{1}{2} m v^2 = 5{,}0 \cdot 10^{-9}\,\text{J}$ ja vertaa sitä kentän tekemään työhön $3{,}6 \cdot 10^{-8}\,\text{J}$: se on vain noin $14\,\%$.
- en: Calculates the actual kinetic energy $\dfrac{1}{2} m v^2 = 5.0 \cdot 10^{-9}\,\text{J}$ and compares it with the work done by the field, $3.6 \cdot 10^{-8}\,\text{J}$: it is only about $14\,\%$.
- fi-easy: Laskee todellisen liike-energian $\dfrac{1}{2} m v^2 = 5{,}0 \cdot 10^{-9}\,\text{J}$ ja vertaa sitä kentän tekemään työhön $3{,}6 \cdot 10^{-8}\,\text{J}$. Liike-energia on vain noin $14\,\%$ työstä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin todellisen liike-energian $5{,}0 \cdot 10^{-9}\,\text{J}$ ja vertasin sitä kentän tekemään työhön $3{,}6 \cdot 10^{-8}\,\text{J}$.
  - en: I calculated the actual kinetic energy $5.0 \cdot 10^{-9}\,\text{J}$ and compared it with the work done by the field, $3.6 \cdot 10^{-8}\,\text{J}$.
  - fi-easy: Laskin todellisen liike-energian $5{,}0 \cdot 10^{-9}\,\text{J}$. Vertasin sitä kentän tekemään työhön $3{,}6 \cdot 10^{-8}\,\text{J}$.

**c3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että loput noin $3{,}1 \cdot 10^{-8}\,\text{J}$ siirtyy ilmaan: ilman sisäenergia kasvaa ja energia siirtyy edelleen lämpönä ympäristöön. Energia ei häviä.
- en: Concludes that the remaining about $3.1 \cdot 10^{-8}\,\text{J}$ is transferred to the air: the internal energy of the air increases and the energy is transferred further as heat to the surroundings. Energy is not lost.
- fi-easy: Päättelee, että loput noin $3{,}1 \cdot 10^{-8}\,\text{J}$ siirtyy ilmaan. Ilman sisäenergia kasvaa, ja energia siirtyy edelleen lämpönä ympäristöön. Energia ei häviä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että loput noin $3{,}1 \cdot 10^{-8}\,\text{J}$ siirtyy ilmaan ja lämpönä ympäristöön.
  - en: I wrote that the remaining about $3.1 \cdot 10^{-8}\,\text{J}$ is transferred to the air and further as heat to the surroundings.
  - fi-easy: Kirjoitin, että loput noin $3{,}1 \cdot 10^{-8}\,\text{J}$ siirtyy ilmaan ja lämpönä ympäristöön.

**c4** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Päättelee, että b-kohdan tulos on ilmanvastuksen puuttuessa suurin mahdollinen nopeus (yläraja) ja että energia ei häviä vaan siirtyy ilmaan.)*
- en: The conclusion answers the question and is based on the data. *(detail: Concludes that the result of part b is the greatest possible speed (an upper limit) in the absence of air resistance, and that the energy is not lost but transferred to the air.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Päättelee, että b-kohdan tulos on suurin mahdollinen nopeus (yläraja), kun ilmanvastusta ei ole. Päättelee myös, että energia ei häviä vaan siirtyy ilmaan.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: b-kohdan tulos on ilmanvastuksen puuttuessa suurin mahdollinen nopeus (yläraja), eikä energia häviä vaan siirtyy ilmaan.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: The result of part b is the greatest possible speed (upper limit) when there is no air resistance, and energy is not lost but transferred to the air.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: b-kohdan tulos on suurin mahdollinen nopeus (yläraja), kun ilmanvastusta ei ole. Energia ei häviä vaan siirtyy ilmaan.)*

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Coulombin laki pistemäisille varauksille: $F = k\dfrac{q_1 q_2}{r^2}$.

**d2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Muunnos $1{,}0\,\text{mm} = 1{,}0 \cdot 10^{-3}\,\text{m}$; $$\begin{aligned} F &= 8{,}988 \cdot 10^{9}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{C}^2} \\ &\cdot \dfrac{(6{,}0 \cdot 10^{-13}\,\text{C})^2}{(1{,}0 \cdot 10^{-3}\,\text{m})^2} \end{aligned}$$.

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F \approx 3{,}2 \cdot 10^{-9}\,\text{N}$

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Samanmerkkiset varaukset hylkivät toisiaan, joten pisarapilvi levenee sivusuunnassa. Voima on noin $2\,\%$ kentän voimasta mutta lähes saman suuruinen kuin pisaran paino ($0{,}8$-kertainen), joten pisarat kulkevat silti kohti työkappaletta mutta leviävät.

## fy6-s4 · Kameran salama (FY6 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kondensaattorin energia $E = \dfrac{1}{2} C U^2$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Muunnos $330\,\mu\text{F} = 330 \cdot 10^{-6}\,\text{F}$; $E = \dfrac{1}{2} \cdot 330 \cdot 10^{-6}\,\text{F} \cdot (300\,\text{V})^2$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E \approx 14{,}9\,\text{J}$ (kolme merkitsevää numeroa)

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että salamaan siirtynyt energia on kondensaattorin energian muutos: energiat lasketaan erikseen ennen ja jälkeen eikä jännitteen muutoksella $\Delta U$ yksin.
- en: Concludes that the energy transferred to the flash is the change in the energy of the capacitor: the energies are calculated separately before and after, not from the change in voltage $\Delta U$ alone.
- fi-easy: Päättelee, että salamaan siirtynyt energia on kondensaattorin energian muutos. Energiat lasketaan erikseen ennen salamaa ja sen jälkeen. Pelkkä jännitteen muutos $\Delta U$ ei riitä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin salamaan siirtyneen energian vähentämällä salaman jälkeisen energian salamaa edeltävästä, en pelkän jännitteen muutoksen $\Delta U$ avulla.
  - en: I calculated the energy transferred to the flash by subtracting the energy after the flash from the energy before it, not from the voltage change $\Delta U$ alone.
  - fi-easy: Laskin salamaan siirtyneen energian kondensaattorin energian muutoksena ennen salamaa ja sen jälkeen. En käyttänyt pelkkää jännitteen muutosta $\Delta U$.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\Delta E = \dfrac{1}{2} C U_1^2 - \dfrac{1}{2} C U_2^2$

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} E_2 &= \dfrac{1}{2} \cdot 330 \cdot 10^{-6}\,\text{F} \cdot (220\,\text{V})^2 \\ &= 7{,}99\,\text{J} \end{aligned}$$ ja $$\begin{aligned} \Delta E &= 14{,}85\,\text{J} - 7{,}99\,\text{J} \\ &= 6{,}86\,\text{J} \end{aligned}$$.

**b4** · nyt 1 p, avain `reasonableness` → 1 rasti 1 p

Nykyinen:
- fi: Tuloksen järkevyys on arvioitu. *(detail: Osuus on noin $46{,}2\,\%$, vaikka jännite pieneni vain noin $27\,\%$, koska energia riippuu jännitteen neliöstä: $1 - \left(\dfrac{220}{300}\right)^2 \approx 0{,}46$.)*
- en: The reasonableness of the result has been assessed. *(detail: The fraction is about $46.2\,\%$, although the voltage decreased by only about $27\,\%$, because energy depends on the square of the voltage: $1 - \left(\dfrac{220}{300}\right)^2 \approx 0.46$.)*
- fi-easy: Tuloksen järkevyys on arvioitu. *(detail: Osuus on noin $46{,}2\,\%$, vaikka jännite pieneni vain noin $27\,\%$. Syy on se, että energia riippuu jännitteen neliöstä: $1 - \left(\dfrac{220}{300}\right)^2 \approx 0{,}46$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Vertasin energian osuutta (noin $46\,\%$) jännitteen pienenemiseen (noin $27\,\%$) ja kirjoitin, että energia riippuu jännitteen neliöstä. *(detail: Osuus on noin $46{,}2\,\%$, vaikka jännite pieneni vain noin $27\,\%$, koska energia riippuu jännitteen neliöstä: $1 - \left(\dfrac{220}{300}\right)^2 \approx 0{,}46$.)*
  - en: I compared the share of the energy (about $46\,\%$) with the drop in voltage (about $27\,\%$) and wrote that the energy depends on the square of the voltage. *(detail: The fraction is about $46.2\,\%$, although the voltage decreased by only about $27\,\%$, because energy depends on the square of the voltage: $1 - \left(\dfrac{220}{300}\right)^2 \approx 0.46$.)*
  - fi-easy: Vertasin energian osuutta (noin $46\,\%$) jännitteen pienenemiseen (noin $27\,\%$). Kirjoitin, että energia riippuu jännitteen neliöstä. *(detail: Osuus on noin $46{,}2\,\%$, vaikka jännite pieneni vain noin $27\,\%$. Syy on se, että energia riippuu jännitteen neliöstä: $1 - \left(\dfrac{220}{300}\right)^2 \approx 0{,}46$.)*

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = \dfrac{\Delta Q}{\Delta t}$, missä siirtynyt varaus $\Delta Q = C\,\Delta U$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} \Delta Q &= 330 \cdot 10^{-6}\,\text{F} \cdot 80\,\text{V} \\ &= 0{,}0264\,\text{C} \end{aligned}$$ ja $\Delta t = 1{,}0 \cdot 10^{-3}\,\text{s}$.

**c3** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I \approx 26\,\text{A}$ ja keskiteho $\dfrac{6{,}9\,\text{J}}{1{,}0\,\text{ms}} \approx 6{,}9\,\text{kW}$ ovat paljon suurempia kuin pieni paristo voisi antaa näin lyhyessä pulssissa; siksi energia varastoidaan ensin kondensaattoriin.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Tietää, että kondensaattori säilyttää varauksensa ja energiansa, kun paristo irrotetaan: se on edelleen $300\,\text{V}$:ssa ja siinä on noin $15\,\text{J}$, vaikka laitetta syöttää pieni paristo.
- en: Knows that the capacitor keeps its charge and energy when the battery is removed: it is still at $300\,\text{V}$ and holds about $15\,\text{J}$, even though the device is supplied by a small battery.
- fi-easy: Tietää, että kondensaattori säilyttää varauksensa ja energiansa, kun paristo irrotetaan. Se on edelleen $300\,\text{V}$:ssa ja siinä on noin $15\,\text{J}$, vaikka laitetta syöttää pieni paristo.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että kondensaattori säilyttää varauksensa ja energiansa (noin $15\,\text{J}$, $300\,\text{V}$), vaikka paristo irrotetaan.
  - en: I wrote that the capacitor keeps its charge and energy (about $15\,\text{J}$, $300\,\text{V}$) even when the battery is removed.
  - fi-easy: Kirjoitin, että kondensaattori säilyttää varauksensa ja energiansa, vaikka paristo irrotetaan. Siinä on noin $15\,\text{J}$ energiaa, ja sen jännite on $300\,\text{V}$.

**d2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee idealisoidun arvion virrasta kehon läpi: $I = \dfrac{U}{R} = \dfrac{300\,\text{V}}{1{,}0 \cdot 10^{3}\,\Omega} = 0{,}30\,\text{A}$, mikä on moninkertainen verrattuna muutamaan kymmeneen milliampeeriin, jotka voivat jo olla vaarallisia.
- en: Calculates an idealised estimate of the current through the body: $I = \dfrac{U}{R} = \dfrac{300\,\text{V}}{1.0 \cdot 10^{3}\,\Omega} = 0.30\,\text{A}$, which is many times the few tens of milliamperes that can already be dangerous.
- fi-easy: Laskee idealisoidun arvion virrasta kehon läpi: $I = \dfrac{U}{R} = \dfrac{300\,\text{V}}{1{,}0 \cdot 10^{3}\,\Omega} = 0{,}30\,\text{A}$. Tämä on moninkertainen verrattuna muutamaan kymmeneen milliampeeriin, jotka voivat jo olla vaarallisia.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin virran kehon läpi, $I = \dfrac{U}{R} = 0{,}30\,\text{A}$, ja vertasin sitä vaarallisena pidettävään muutamaan kymmeneen milliampeeriin.
  - en: I calculated the current through the body, $I = \dfrac{U}{R} = 0.30\,\text{A}$, and compared it with the few tens of milliamperes that can be dangerous.
  - fi-easy: Laskin virran kehon läpi: $I = \dfrac{U}{R} = 0{,}30\,\text{A}$. Vertasin sitä muutamaan kymmeneen milliampeeriin, jotka voivat olla vaarallisia.

**d3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että turvallinen huolto edellyttää kondensaattorin varatun energian hallittua poistamista ja jännitteettömyyden luotettavaa varmistamista, eikä huoltoa saa yrittää ilman asianmukaista pätevyyttä ja välineitä.
- en: Justifies that safe servicing requires the stored energy of the capacitor to be removed in a controlled way and the absence of voltage to be reliably verified, and that servicing must not be attempted without appropriate qualifications and equipment.
- fi-easy: Perustelee, että turvallinen huolto vaatii kaksi asiaa. Kondensaattorin varattu energia poistetaan hallitusti, ja jännitteettömyys eli se, ettei jännitettä ole, varmistetaan luotettavasti. Huoltoa ei saa yrittää ilman asianmukaista pätevyyttä ja välineitä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että huollossa kondensaattorin energia poistetaan hallitusti ja jännitteettömyys varmistetaan ja että tähän tarvitaan pätevyys ja välineet.
  - en: I wrote that in servicing the capacitor's energy is removed in a controlled way and the absence of voltage is verified, which needs qualifications and equipment.
  - fi-easy: Kirjoitin, että huollossa kondensaattorin energia poistetaan hallitusti. Jännitteettömyys varmistetaan. Tähän tarvitaan pätevyys ja välineet.

**d4** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Päättelee, että laitetta ei saa avata heti: vaara johtuu varastoituneesta energiasta ja jännitteestä eikä pariston koosta. Laskettu virta on idealisoitu suuruusluokka-arvio eikä kuvaus todellisesta sähköiskusta, koska kehon resistanssi vaihtelee esimerkiksi ihon kosteuden mukaan.)*
- en: The conclusion answers the question and is based on the data. *(detail: Concludes that the device must not be opened right away: the danger comes from the stored energy and voltage, not from the size of the battery. The calculated current is an idealised order-of-magnitude estimate and not a description of a real electric shock, because the resistance of the body varies, for example with the moisture of the skin.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Päättelee, että laitetta ei saa avata heti. Vaara johtuu varastoituneesta energiasta ja jännitteestä eikä pariston koosta. Laskettu virta on idealisoitu suuruusluokka-arvio. Se ei kuvaa todellista sähköiskua, koska kehon resistanssi vaihtelee esimerkiksi ihon kosteuden mukaan.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Laitetta ei saa avata heti: vaara johtuu varastoituneesta energiasta ja jännitteestä eikä pariston koosta. Laskettu virta on idealisoitu suuruusluokka-arvio eikä kuvaus todellisesta sähköiskusta, koska kehon resistanssi vaihtelee esimerkiksi ihon kosteuden mukaan.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: The device must not be opened right away: the danger comes from the stored energy and the voltage, not from the size of the battery. The calculated current is an idealised order-of-magnitude estimate, not a description of a real electric shock, because the resistance of the body varies, for example with the moisture of the skin.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Laitetta ei saa avata heti. Vaara johtuu varastoituneesta energiasta ja jännitteestä, ei pariston koosta. Laskettu virta on idealisoitu suuruusluokka-arvio. Se ei kuvaa todellista sähköiskua, koska kehon resistanssi vaihtelee esimerkiksi ihon kosteuden mukaan.)*

## fy6-k2 · Vastus ja hehkulamppu (FY6 esimerkkikoe)

### Osa a (4 p; kohtia 3 → 4)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Vastuksen ja lampun pisteet erottuvat toisistaan, esimerkiksi eri merkkeinä tai väreinä.

**a3** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Vastuksen pisteisiin on sovitettu origon kautta kulkeva suora ja lampun pisteisiin origosta alkava, ylöspäin kaartuva sileä käyrä.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A line through the origin has been fitted to the points of the resistor, and a smooth curve that starts at the origin and curves upwards to the points of the lamp.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Vastuksen pisteisiin on sovitettu suora, joka kulkee origon kautta. Lampun pisteisiin on sovitettu sileä käyrä, joka alkaa origosta ja kaartuu ylöspäin.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Sovitin vastuksen pisteisiin suoran, joka kulkee origon kautta.
  - en: I fitted a straight line through the origin to the points of the resistor.
  - fi-easy: Sovitin vastuksen pisteisiin suoran, joka kulkee origon kautta.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Sovitin lampun pisteisiin origosta alkavan, ylöspäin kaartuvan sileän käyrän enkä yhdistänyt kummankaan komponentin pisteitä murtoviivaksi. *(detail: Sileä käyrä, ei murtoviiva.)*
  - en: I fitted a smooth upward-curving curve from the origin to the lamp points and did not join either component's points into a broken line. *(detail: A smooth curve, not a broken line.)*
  - fi-easy: Sovitin lampun pisteisiin sileän käyrän. Se alkaa origosta ja kaartuu ylöspäin. En yhdistänyt kummankaan komponentin pisteitä murtoviivaksi. *(detail: Sileä käyrä, ei murtoviiva.)*

### Osa b (3 p; kohtia 2 → 3)

**b1** · nyt 2 p, avain `graph_read` → 2 rastia à 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kulmakerroin luetaan suoralta, esimerkiksi pisteistä $(0;\ 0)$ ja $(300\,\text{mA};\ 5{,}4\,\text{V})$.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope is read from the line, for example from the points $(0;\ 0)$ and $(300\,\text{mA};\ 5.4\,\text{V})$.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kulmakerroin eli suoran jyrkkyys luetaan suoralta, esimerkiksi pisteistä $(0;\ 0)$ ja $(300\,\text{mA};\ 5{,}4\,\text{V})$.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_read`)
  - fi: Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta suoran pisteestä ja kirjoitin tai merkitsin pisteet näkyviin. *(detail: Kulmakerroin luetaan suoralta, esimerkiksi pisteistä $(0;\ 0)$ ja $(300\,\text{mA};\ 5{,}4\,\text{V})$.)*
  - en: I read the slope or other quantity from the graph using two points on the line far apart, and wrote down or marked those points. *(detail: The slope is read from the line, for example from the points $(0;\ 0)$ and $(300\,\text{mA};\ 5.4\,\text{V})$.)*
  - fi-easy: Luin kulmakertoimen tai muun suureen kuvaajasta. Käytin kahta pistettä, jotka ovat suoralla kaukana toisistaan. Kirjoitin tai merkitsin pisteet näkyviin. *(detail: Kulmakerroin eli suoran jyrkkyys luetaan suoralta, esimerkiksi pisteistä $(0;\ 0)$ ja $(300\,\text{mA};\ 5{,}4\,\text{V})$.)*
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Laskin resistanssin suoralta luettujen jännite-eron ja virtaeron suhteena $R = \Delta U : \Delta I$.
  - en: I calculated the resistance as the ratio $R = \Delta U : \Delta I$ of the voltage and current differences read from the line.
  - fi-easy: Laskin resistanssin suoralta luettujen jännite-eron ja virtaeron suhteena $R = \Delta U : \Delta I$.

**b2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Milliampeerit on muunnettu ampeereiksi; $R \approx 18\,\Omega$.

### Osa c (4 p; kohtia 3 → 4)

**c1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee resistanssin jännitteen ja virran suhteena $R = U : I$, ei käyrän jyrkkyydestä.
- en: Calculates the resistance as the ratio of the voltage to the current, $R = U : I$, not from the steepness of the curve.
- fi-easy: Laskee resistanssin jännitteen ja virran suhteena $R = U : I$. Hän ei käytä käyrän jyrkkyyttä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin lampun resistanssin jännitteen ja virran suhteena $R = U : I$, en käyrän jyrkkyydestä.
  - en: I calculated the resistance of the lamp as the ratio $R = U : I$, not from the steepness of the curve.
  - fi-easy: Laskin lampun resistanssin suhteena $R = U : I$. En käyttänyt käyrän jyrkkyyttä.

**c2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $1{,}0\,\text{V}$:ssa $R \approx 8{,}9\,\Omega$ ja $6{,}0\,\text{V}$:ssa $R \approx 20\,\Omega$.

**c3** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että suurempi virta kuumentaa hehkulangan, ja metallin resistanssi kasvaa lämpötilan noustessa, koska atomien voimakkaampi lämpöliike vaikeuttaa elektronien kulkua.
- en: Explains that a larger current heats the filament, and the resistance of a metal increases as the temperature rises, because the stronger thermal motion of the atoms makes it harder for the electrons to move.
- fi-easy: Selittää, että suurempi virta kuumentaa hehkulangan. Metallin resistanssi kasvaa lämpötilan noustessa, koska atomien voimakkaampi lämpöliike vaikeuttaa elektronien kulkua.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että suurempi virta kuumentaa hehkulangan.
  - en: I wrote that a larger current heats the filament.
  - fi-easy: Kirjoitin, että suurempi virta kuumentaa hehkulangan.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että metallin resistanssi kasvaa lämpötilan noustessa, koska atomien voimakkaampi lämpöliike vaikeuttaa elektronien kulkua.
  - en: I wrote that the resistance of a metal increases with temperature, because the stronger thermal motion of the atoms makes it harder for the electrons to move.
  - fi-easy: Kirjoitin, että metallin resistanssi kasvaa, kun lämpötila nousee. Atomien voimakkaampi lämpöliike vaikeuttaa elektronien kulkua.

### Osa d (4 p; kohtia 3 → 4)

**d1** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Perustelee, että sarjaankytkennässä sama virta kulkee molempien läpi ja jännitteet summautuvat Kirchhoffin jännitelain mukaan: $U_R + U_\text{L} = 6{,}0\,\text{V}$.
- en: Justifies that in a series connection the same current flows through both and the voltages add up according to Kirchhoff's voltage law: $U_R + U_\text{L} = 6.0\,\text{V}$.
- fi-easy: Perustelee, että sarjakytkennässä molempien läpi kulkee sama virta. Kirchhoffin jännitelain mukaan jännitteet summautuvat: $U_R + U_\text{L} = 6{,}0\,\text{V}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että sarjaankytkennässä sama virta kulkee lampun ja vastuksen läpi.
  - en: I wrote that in the series connection the same current flows through the lamp and the resistor.
  - fi-easy: Kirjoitin, että sarjakytkennässä lampun ja vastuksen läpi kulkee sama virta.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin Kirchhoffin jännitelain mukaan $U_R + U_\text{L} = 6{,}0\,\text{V}$.
  - en: I wrote $U_R + U_\text{L} = 6.0\,\text{V}$ according to Kirchhoff's voltage law.
  - fi-easy: Kirjoitin Kirchhoffin jännitelain mukaan $U_R + U_\text{L} = 6{,}0\,\text{V}$.

**d2** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Etsii kuvaajista virran, jolla jännitteiden summa on $6{,}0\,\text{V}$, esimerkiksi kokeilemalla eri virtoja tai piirtämällä summakäyrän.
- en: Finds from the graphs the current at which the sum of the voltages is $6.0\,\text{V}$, for example by trying different currents or by drawing the sum curve.
- fi-easy: Etsii kuvaajista virran, jolla jännitteiden summa on $6{,}0\,\text{V}$. Hän voi kokeilla eri virtoja tai piirtää summakäyrän.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Etsin kuvaajista virran, jolla jännitteiden summa on $6{,}0\,\text{V}$, ja näytin, miten löysin sen.
  - en: I found from the graphs the current at which the voltages add up to $6.0\,\text{V}$ and showed how I found it.
  - fi-easy: Etsin kuvaajista virran, jolla jännitteiden summa on $6{,}0\,\text{V}$. Näytin, miten löysin sen.

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I \approx 0{,}19\,\text{A}$ ja $U_\text{L} \approx 2{,}6\,\text{V}$.

## fy6-k3 · LED-merkkivalo (FY6 esimerkkikoe)

### Osa a (4 p; kohtia 3 → 4)

**a1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Kirchhoffin jännitelaki $U = U_R + U_\text{D}$ ja Ohmin laki $U_R = RI$, joten $R = \tfrac{U - U_\text{D}}{I}$.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: Kirchhoff's voltage law $U = U_R + U_\text{D}$ and Ohm's law $U_R = RI$, so $R = \tfrac{U - U_\text{D}}{I}$.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Kirchhoffin jännitelaki on $U = U_R + U_\text{D}$, ja Ohmin laki on $U_R = RI$. Siksi $R = \tfrac{U - U_\text{D}}{I}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin Kirchhoffin jännitelain $U = U_R + U_\text{D}$. *(detail: Kirchhoffin jännitelaki $U = U_R + U_\text{D}$ ja Ohmin laki $U_R = RI$, joten $R = \tfrac{U - U_\text{D}}{I}$.)*
  - en: I wrote Kirchhoff's voltage law $U = U_R + U_\text{D}$. *(detail: Kirchhoff's voltage law $U = U_R + U_\text{D}$ and Ohm's law $U_R = RI$, so $R = \tfrac{U - U_\text{D}}{I}$.)*
  - fi-easy: Kirjoitin Kirchhoffin jännitelain $U = U_R + U_\text{D}$. *(detail: Kirchhoffin jännitelaki on $U = U_R + U_\text{D}$, ja Ohmin laki on $U_R = RI$. Siksi $R = \tfrac{U - U_\text{D}}{I}$.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Käytin Ohmin lakia $U_R = RI$ ja ratkaisin etuvastuksen $R = \tfrac{U - U_\text{D}}{I}$ ennen lukuarvojen sijoittamista.
  - en: I used Ohm's law $U_R = RI$ and solved for the series resistance, $R = \tfrac{U - U_\text{D}}{I}$, before substituting any numbers.
  - fi-easy: Käytin Ohmin lakia $U_R = RI$. Ratkaisin etuvastuksen $R = \tfrac{U - U_\text{D}}{I}$ ennen kuin sijoitin lukuarvot.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $R = 200\,\Omega$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $220\,\Omega$:n vastuksella $I \approx 13{,}6\,\text{mA}$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = \tfrac{U_R}{R} \approx 13{,}5\,\text{mA}$.

**b2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Laskee mittarin virherajan: $\Delta U \approx 0{,}035\,\text{V}$ eli noin $1{,}2\,\%$.
- en: Calculates the error limit of the meter: $\Delta U \approx 0.035\,\text{V}$, that is about $1.2\,\%$.
- fi-easy: Laskee mittarin virherajan: $\Delta U \approx 0{,}035\,\text{V}$ eli noin $1{,}2\,\%$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Laskin mittarin virherajan: $\Delta U \approx 0{,}035\,\text{V}$ eli noin $1{,}2\,\%$.
  - en: I calculated the error limit of the meter: $\Delta U \approx 0.035\,\text{V}$, about $1.2\,\%$.
  - fi-easy: Laskin mittarin virherajan: $\Delta U \approx 0{,}035\,\text{V}$ eli noin $1{,}2\,\%$.

**b3** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Suhteelliset epävarmuudet lasketaan yhteen, noin $6\,\%$, joten $I = (13{,}5 \pm 0{,}8)\,\text{mA}$. Myös ääriarvomenetelmä hyväksytään.

**b4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Vastuksen toleranssi $5\,\%$ vaikuttaa selvästi enemmän kuin mittarin noin $1\,\%$.

### Osa c (4 p; kohtia 3 → 4)

**c1** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Kytkennässä 1 haarojen virrat summautuvat Kirchhoffin virtalain mukaan, $I = 2 \cdot 13{,}6\,\text{mA} \approx 27\,\text{mA}$. Kytkennässä 2 sama virta $\tfrac{5{,}0\,\text{V} - 4{,}0\,\text{V}}{68\,\Omega} \approx 14{,}7\,\text{mA}$ kulkee kaikkien osien läpi.
- en: In connection 1 the currents of the branches add up according to Kirchhoff's current law, $I = 2 \cdot 13.6\,\text{mA} \approx 27\,\text{mA}$. In connection 2 the same current $\tfrac{5.0\,\text{V} - 4.0\,\text{V}}{68\,\Omega} \approx 14.7\,\text{mA}$ flows through all the components.
- fi-easy: Kytkennässä 1 haarojen virrat summautuvat Kirchhoffin virtalain mukaan: $I = 2 \cdot 13{,}6\,\text{mA} \approx 27\,\text{mA}$. Kytkennässä 2 sama virta $\tfrac{5{,}0\,\text{V} - 4{,}0\,\text{V}}{68\,\Omega} \approx 14{,}7\,\text{mA}$ kulkee kaikkien osien läpi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Laskin kytkennän 1 kokonaisvirran haarojen virtojen summana, noin $27\,\text{mA}$.
  - en: I calculated the total current of connection 1 as the sum of the branch currents, about $27\,\text{mA}$.
  - fi-easy: Laskin kytkennän 1 kokonaisvirran haarojen virtojen summana. Se on noin $27\,\text{mA}$.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Laskin kytkennän 2 virran, noin $14{,}7\,\text{mA}$, joka kulkee kaikkien osien läpi.
  - en: I calculated the current of connection 2, about $14.7\,\text{mA}$, which flows through all the components.
  - fi-easy: Laskin kytkennän 2 virran: noin $14{,}7\,\text{mA}$. Sama virta kulkee kaikkien osien läpi.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Lähteen teho $P = UI$: noin $136\,\text{mW}$ ja $74\,\text{mW}$.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: LEDien osuus tehosta on kytkennässä 1 noin $40\,\%$ ja kytkennässä 2 noin $80\,\%$.
- en: The share of the LEDs in the power is about $40\,\%$ in connection 1 and about $80\,\%$ in connection 2.
- fi-easy: LEDien osuus tehosta on kytkennässä 1 noin $40\,\%$ ja kytkennässä 2 noin $80\,\%$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin LEDien osuuden tehosta: kytkennässä 1 noin $40\,\%$ ja kytkennässä 2 noin $80\,\%$.
  - en: I calculated the share of the LEDs in the power: about $40\,\%$ in connection 1 and about $80\,\%$ in connection 2.
  - fi-easy: Laskin LEDien osuuden tehosta. Kytkennässä 1 se on noin $40\,\%$ ja kytkennässä 2 noin $80\,\%$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Kytkennässä 2 vastuksen jännite on $0{,}8\text{–}1{,}2\,\text{V}$, joten virta on noin $12\text{–}18\,\text{mA}$.
- en: In connection 2 the voltage of the resistor is $0.8\text{–}1.2\,\text{V}$, so the current is about $12\text{–}18\,\text{mA}$.
- fi-easy: Kytkennässä 2 vastuksen jännite on $0{,}8\text{–}1{,}2\,\text{V}$, joten virta on noin $12\text{–}18\,\text{mA}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin kytkennän 2 virran vaihteluvälin, noin $12\text{–}18\,\text{mA}$.
  - en: I calculated the range of the current in connection 2, about $12\text{–}18\,\text{mA}$.
  - fi-easy: Laskin, että kytkennässä 2 virta on noin $12\text{–}18\,\text{mA}$.

**d2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Kytkennässä 1 vastuksen jännite on $2{,}9\text{–}3{,}1\,\text{V}$, joten virta on noin $13{,}2\text{–}14{,}1\,\text{mA}$.
- en: In connection 1 the voltage of the resistor is $2.9\text{–}3.1\,\text{V}$, so the current is about $13.2\text{–}14.1\,\text{mA}$.
- fi-easy: Kytkennässä 1 vastuksen jännite on $2{,}9\text{–}3{,}1\,\text{V}$, joten virta on noin $13{,}2\text{–}14{,}1\,\text{mA}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin kytkennän 1 virran vaihteluvälin, noin $13{,}2\text{–}14{,}1\,\text{mA}$.
  - en: I calculated the range of the current in connection 1, about $13.2\text{–}14.1\,\text{mA}$.
  - fi-easy: Laskin, että kytkennässä 1 virta on noin $13{,}2\text{–}14{,}1\,\text{mA}$.

**d3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Perusteltu suositus: kytkentä 2 säästää energiaa, mutta kytkennässä 1 virta ja kirkkaus vaihtelevat vähemmän, koska suurempi osa jännitteestä jää vastukselle. Kumpi tahansa hyväksytään, kun valinta perustellaan.
- en: A justified recommendation: connection 2 saves energy, but in connection 1 the current and the brightness vary less, because a larger part of the voltage is left for the resistor. Either is accepted when the choice is justified.
- fi-easy: Perustelee suosituksen. Kytkentä 2 säästää energiaa. Kytkennässä 1 virta ja kirkkaus vaihtelevat vähemmän, koska suurempi osa jännitteestä jää vastukselle. Kumpi tahansa kelpaa, kun valinta on perusteltu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Annoin suosituksen ja kirjoitin sille syyn, joka liittyy energiankulutukseen tai virran ja kirkkauden vaihteluun.
  - en: I gave a recommendation and wrote a reason for it that concerns energy use or the variation of current and brightness.
  - fi-easy: Annoin suosituksen ja kirjoitin sille syyn. Syy liittyy energian kulutukseen tai virran ja kirkkauden vaihteluun.

## fy6-k4 · Ionimoottori (FY6 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että positiivinen ioni kiihtyy kentän suuntaan ja kenttä osoittaa positiivisesta negatiiviseen, joten ensimmäinen hila on positiivinen.
- en: Justifies that a positive ion accelerates in the direction of the field and the field points from positive to negative, so the first grid is positive.
- fi-easy: Perustelee, että positiivinen ioni kiihtyy kentän suuntaan. Kenttä osoittaa positiivisesta negatiiviseen, joten ensimmäinen hila on positiivinen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että positiivinen ioni kiihtyy kentän suuntaan ja kenttä osoittaa positiivisesta negatiiviseen, joten ensimmäinen hila on positiivinen.
  - en: I wrote that a positive ion accelerates along the field and the field points from positive to negative, so the first grid is positive.
  - fi-easy: Kirjoitin, että positiivinen ioni kiihtyy kentän suuntaan. Kenttä osoittaa positiivisesta negatiiviseen, joten ensimmäinen hila on positiivinen.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E = \tfrac{U}{d}$ ja $F = eE$.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $0{,}80\,\text{mm} = 8{,}0 \cdot 10^{-4}\,\text{m}$; $E \approx 1{,}4 \cdot 10^{6}\,\text{V/m}$.

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F \approx 2{,}2 \cdot 10^{-13}\,\text{N}$.

### Osa b (4 p; kohtia 3 → 4)

**b1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Sähköinen voima tekee ioniin työn $eU$, joka muuttuu liike-energiaksi: $eU = \tfrac{1}{2}mv^2$.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: The electric force does work $eU$ on the ion, which changes into kinetic energy: $eU = \tfrac{1}{2}mv^2$.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Sähköinen voima tekee ioniin työn $eU$. Työ muuttuu liike-energiaksi: $eU = \tfrac{1}{2}mv^2$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, että sähköisen voiman työ $eU$ muuttuu liike-energiaksi: $eU = \tfrac{1}{2}mv^2$. *(detail: Sähköinen voima tekee ioniin työn $eU$, joka muuttuu liike-energiaksi: $eU = \tfrac{1}{2}mv^2$.)*
  - en: I wrote that the work $eU$ of the electric force becomes kinetic energy: $eU = \tfrac{1}{2}mv^2$. *(detail: The electric force does work $eU$ on the ion, which changes into kinetic energy: $eU = \tfrac{1}{2}mv^2$.)*
  - fi-easy: Kirjoitin, että sähköisen voiman työ $eU$ muuttuu liike-energiaksi: $eU = \tfrac{1}{2}mv^2$. *(detail: Sähköinen voima tekee ioniin työn $eU$. Työ muuttuu liike-energiaksi: $eU = \tfrac{1}{2}mv^2$.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Ratkaisin nopeuden symbolein ennen lukuarvojen sijoittamista.
  - en: I solved for the speed in symbols before substituting any numbers.
  - fi-easy: Ratkaisin nopeuden kirjaimilla ennen kuin sijoitin lukuarvot.

**b2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $1{,}10\,\text{kV} = 1100\,\text{V}$; $v \approx 4{,}0 \cdot 10^{4}\,\text{m/s}$.

**b3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että suuremmalla etäisyydellä kenttä ja voima pienenevät samassa suhteessa kuin matka kasvaa, joten työ $Fd = eU$ ei muutu.
- en: Explains that at a larger distance the field and the force decrease in the same proportion as the distance increases, so the work $Fd = eU$ does not change.
- fi-easy: Selittää, että suuremmalla etäisyydellä kenttä ja voima pienenevät samassa suhteessa kuin matka kasvaa. Siksi työ $Fd = eU$ ei muutu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että suuremmalla etäisyydellä kenttä ja voima pienenevät samassa suhteessa kuin matka kasvaa, joten työ $Fd = eU$ ei muutu.
  - en: I wrote that at a larger distance the field and force decrease in the same proportion as the distance increases, so the work $Fd = eU$ does not change.
  - fi-easy: Kirjoitin, että suuremmalla etäisyydellä kenttä ja voima pienenevät samassa suhteessa kuin matka kasvaa. Siksi työ $Fd = eU$ ei muutu.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että virta on sekunnissa kulkeva varaus, joten sekunnissa lähtee $N = \tfrac{I}{e}$ ionia.
- en: Justifies that the current is the charge passing per second, so $N = \tfrac{I}{e}$ ions leave per second.
- fi-easy: Perustelee, että virta on sekunnissa kulkeva varaus. Siksi sekunnissa lähtee $N = \tfrac{I}{e}$ ionia.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin sitä, että virta on sekunnissa kulkeva varaus, ja kirjoitin ionien määräksi sekunnissa $N = \tfrac{I}{e}$.
  - en: I used the fact that current is the charge passing per second and wrote the number of ions per second as $N = \tfrac{I}{e}$.
  - fi-easy: Käytin tietoa, että virta on sekunnissa kulkeva varaus. Kirjoitin, että sekunnissa lähtee $N = \tfrac{I}{e}$ ionia.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $N \approx 1{,}1 \cdot 10^{19}$ ionia sekunnissa.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee vuorokauden massan $N \cdot m \cdot 86\,400\,\text{s}$.
- en: Calculates the mass in a day, $N \cdot m \cdot 86\,400\,\text{s}$.
- fi-easy: Laskee vuorokauden massan $N \cdot m \cdot 86\,400\,\text{s}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin vuorokauden massan tulona $N \cdot m \cdot 86\,400\,\text{s}$.
  - en: I calculated the mass in a day as $N \cdot m \cdot 86\,400\,\text{s}$.
  - fi-easy: Laskin vuorokauden massan: $N \cdot m \cdot 86\,400\,\text{s}$.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $0{,}21\,\text{kg}$ vuorokaudessa.

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P = UI$.

**d2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P \approx 1{,}9\,\text{kW}$.

**d3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Laskee ionien liike-energian sekunnissa $N \cdot \tfrac{1}{2}mv^2 \approx 1{,}9\,\text{kJ}$ ja toteaa sen samaksi, koska jokainen ioni saa energian $eU$.
- en: Calculates the kinetic energy of the ions per second, $N \cdot \tfrac{1}{2}mv^2 \approx 1.9\,\text{kJ}$, and states that it is the same, because each ion gains the energy $eU$.
- fi-easy: Laskee ionien liike-energian sekunnissa: $N \cdot \tfrac{1}{2}mv^2 \approx 1{,}9\,\text{kJ}$. Toteaa sen samaksi, koska jokainen ioni saa energian $eU$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Laskin ionien sekunnissa saaman liike-energian, noin $1{,}9\,\text{kJ}$, ja kirjoitin, että $1{,}9\,\text{kJ/s}$ on sama kuin sähköteho, koska jokainen ioni saa energian $eU$.
  - en: I calculated the kinetic energy the ions gain in one second, about $1.9\,\text{kJ}$, and wrote that $1.9\,\text{kJ/s}$ equals the electric power, because each ion gains $eU$.
  - fi-easy: Laskin ionien sekunnissa saaman liike-energian: noin $1{,}9\,\text{kJ}$. Kirjoitin, että $1{,}9\,\text{kJ/s}$ on sama kuin sähköteho, koska jokainen ioni saa energian $eU$.

## fy6-k5 · Polkupyörän seisontavalo (FY6 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q = CU$ ja $W = \tfrac{1}{2}CU^2$ tai $W = \tfrac{1}{2}QU$.

**a2** · nyt 1 p, avain `calculation` → 1 rasti 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.
- en: The numerical values are substituted with their units, and the calculation is correct.
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.

Ehdotus:
- ☐ rasti 1 (avain `calculation`)
  - fi: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: $Q \approx 2{,}1\,\text{C}$ ja $W \approx 4{,}8\,\text{J}$.)*
  - en: I substituted the values with their units and calculated the result. *(detail: $Q \approx 2.1\,\text{C}$ and $W \approx 4.8\,\text{J}$.)*
  - fi-easy: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: $Q \approx 2{,}1\,\text{C}$ ja $W \approx 4{,}8\,\text{J}$.)*

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q \approx 2{,}1\,\text{C}$ ja $W \approx 4{,}8\,\text{J}$.

### Osa b (4 p; kohtia 3 → 4)

**b1** · nyt 2 p, oma teksti (transfer) → 2 rastia à 1 p

Nykyinen:
- fi: Ottaa huomioon, että valo käyttää vain jännitteiden $4{,}5\,\text{V}$ ja $2{,}0\,\text{V}$ välisen energian, koska kondensaattoriin jää sammumishetkellä energiaa $\tfrac{1}{2}CU_2^2$.
- en: Takes into account that the light uses only the energy between the voltages $4.5\,\text{V}$ and $2.0\,\text{V}$, because the energy $\tfrac{1}{2}CU_2^2$ is left in the capacitor when the light goes out.
- fi-easy: Ottaa huomioon, että valo käyttää vain jännitteiden $4{,}5\,\text{V}$ ja $2{,}0\,\text{V}$ välisen energian. Sammumishetkellä kondensaattoriin jää energiaa $\tfrac{1}{2}CU_2^2$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että valo sammuu $2{,}0\,\text{V}$:ssa, joten kondensaattoriin jää energiaa $\tfrac{1}{2}CU_2^2$.
  - en: I wrote that the light goes out at $2.0\,\text{V}$, so the energy $\tfrac{1}{2}CU_2^2$ stays in the capacitor.
  - fi-easy: Kirjoitin, että valo sammuu $2{,}0\,\text{V}$:ssa, joten kondensaattoriin jää energiaa $\tfrac{1}{2}CU_2^2$.
- ☐ rasti 2 (oma teksti, tag `transfer`)
  - fi: Vähensin energiat toisistaan enkä laskenut energiaa jännite-erosta $4{,}5\,\text{V} - 2{,}0\,\text{V}$.
  - en: I subtracted the two energies and did not calculate the energy from the voltage difference $4.5\,\text{V} - 2.0\,\text{V}$.
  - fi-easy: Vähensin energiat toisistaan enkä laskenut energiaa jännite-erosta $4{,}5\,\text{V} - 2{,}0\,\text{V}$.

**b2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee käytettävissä olevan energian, noin $3{,}8\,\text{J}$, ja ajan $t = \tfrac{W}{P}$.
- en: Calculates the available energy, about $3.8\,\text{J}$, and the time $t = \tfrac{W}{P}$.
- fi-easy: Laskee käytettävissä olevan energian, noin $3{,}8\,\text{J}$, ja ajan $t = \tfrac{W}{P}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin paloajan $t = \tfrac{W}{P}$ käytettävissä olevasta energiasta, noin $3{,}8\,\text{J}$.
  - en: I calculated the time $t = \tfrac{W}{P}$ from the available energy, about $3.8\,\text{J}$.
  - fi-easy: Laskin paloajan $t = \tfrac{W}{P}$ käytettävissä olevasta energiasta, noin $3{,}8\,\text{J}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $t \approx 250\,\text{s}$ eli noin $4\,\text{min}$.

### Osa c (4 p; kohtia 3 → 4)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P = UI$, joten $I = \tfrac{P}{U}$.

**c2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Alussa $I \approx 3{,}3\,\text{mA}$ ja lopussa $I \approx 7{,}5\,\text{mA}$.

**c3** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että suurempi virta vie kondensaattorista enemmän varausta sekunnissa ja jännite $U = \tfrac{Q}{C}$ pienenee varauksen mukana, joten jännite laskee lopussa yli kaksi kertaa niin nopeasti kuin alussa.
- en: Explains that a larger current takes more charge from the capacitor per second and the voltage $U = \tfrac{Q}{C}$ decreases with the charge, so the voltage drops at the end more than twice as fast as at the beginning.
- fi-easy: Selittää, että suurempi virta vie kondensaattorista enemmän varausta sekunnissa. Jännite $U = \tfrac{Q}{C}$ pienenee varauksen mukana, joten jännite laskee lopussa yli kaksi kertaa niin nopeasti kuin alussa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että suurempi virta vie enemmän varausta sekunnissa ja jännite $U = \tfrac{Q}{C}$ pienenee varauksen mukana.
  - en: I wrote that a larger current takes more charge per second and that the voltage $U = \tfrac{Q}{C}$ decreases with the charge.
  - fi-easy: Kirjoitin, että suurempi virta vie enemmän varausta sekunnissa. Jännite $U = \tfrac{Q}{C}$ pienenee varauksen mukana.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Vertasin lopun ja alun virtaa ja kirjoitin, että jännite laskee lopussa yli kaksi kertaa niin nopeasti kuin alussa.
  - en: I compared the currents at the end and at the start and wrote that the voltage drops more than twice as fast at the end.
  - fi-easy: Vertasin virtaa lopussa ja alussa. Kirjoitin, että jännite laskee lopussa yli kaksi kertaa niin nopeasti kuin alussa.

### Osa d (4 p; kohtia 3 → 4)

**d1** · nyt 2 p, avain `calculation` → 2 rastia à 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Vaihtoehto 1: käytettävissä noin $6{,}2\,\text{J}$, paloaika noin $410\,\text{s}$; vaihtoehto 2: noin $8{,}1\,\text{J}$, paloaika noin $540\,\text{s}$.)*
- en: The numerical values are substituted with their units, and the calculation is correct. *(detail: Option 1: about $6.2\,\text{J}$ available, burning time about $410\,\text{s}$; option 2: about $8.1\,\text{J}$, burning time about $540\,\text{s}$.)*
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Vaihtoehto 1: käytettävissä on noin $6{,}2\,\text{J}$, ja paloaika on noin $410\,\text{s}$. Vaihtoehto 2: käytettävissä on noin $8{,}1\,\text{J}$, ja paloaika on noin $540\,\text{s}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin vaihtoehdon 1 paloajan, noin $410\,\text{s}$. *(detail: Käytettävissä noin $6{,}2\,\text{J}$.)*
  - en: I calculated the burning time of option 1, about $410\,\text{s}$. *(detail: About $6.2\,\text{J}$ available.)*
  - fi-easy: Laskin vaihtoehdon 1 paloajan: noin $410\,\text{s}$. *(detail: Käytettävissä on noin $6{,}2\,\text{J}$.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Laskin vaihtoehdon 2 paloajan, noin $540\,\text{s}$. *(detail: Käytettävissä noin $8{,}1\,\text{J}$.)*
  - en: I calculated the burning time of option 2, about $540\,\text{s}$. *(detail: About $8.1\,\text{J}$ available.)*
  - fi-easy: Laskin vaihtoehdon 2 paloajan: noin $540\,\text{s}$. *(detail: Käytettävissä on noin $8{,}1\,\text{J}$.)*

**d2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee tulokset: energia on verrannollinen kapasitanssiin ja jännitteen neliöön, ja kumpikin vaihtoehto käyttää energian $2{,}0\,\text{V}$:iin asti.
- en: Justifies the results: the energy is proportional to the capacitance and to the square of the voltage, and both options use the energy down to $2.0\,\text{V}$.
- fi-easy: Perustelee tulokset. Energia on verrannollinen kapasitanssiin ja jännitteen neliöön. Kummassakin vaihtoehdossa energiaa käytetään, kunnes jännite on $2{,}0\,\text{V}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, että energia on verrannollinen kapasitanssiin ja jännitteen neliöön ja että kummassakin vaihtoehdossa sitä käytetään $2{,}0\,\text{V}$:iin asti.
  - en: I wrote that the energy is proportional to the capacitance and the square of the voltage, and that both options use it down to $2.0\,\text{V}$.
  - fi-easy: Kirjoitin, että energia on verrannollinen kapasitanssiin ja jännitteen neliöön. Kummassakin vaihtoehdossa energiaa käytetään, kunnes jännite on $2{,}0\,\text{V}$.

**d3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Vaihtoehto 2 on parempi: paloaika on pidempi, eikä kondensaattoria ladata suurimpaan sallittuun jännitteeseensä, jonka ylittyminen dynamon jännitteen vaihdellessa voisi vaurioittaa kondensaattoria.

## fy6-k6 · Coulombin laki vaa'alla (FY6 esimerkkikoe)

### Osa a (3 p; kohtia 2 → 3)

**a1** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että samanmerkkiset varaukset hylkivät toisiaan, joten alempaan palloon kohdistuu sähköinen voima alaspäin ja vaaka tukee painon lisäksi tätä voimaa.
- en: Explains that charges of the same sign repel each other, so a downward electric force acts on the lower sphere, and the balance supports this force in addition to the weight.
- fi-easy: Selittää, että samanmerkkiset varaukset hylkivät toisiaan. Siksi alempaan palloon kohdistuu sähköinen voima alaspäin, ja vaaka tukee painon lisäksi tätä voimaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että samanmerkkiset varaukset hylkivät toisiaan, joten alempaan palloon kohdistuu sähköinen voima alaspäin.
  - en: I wrote that charges of the same sign repel each other, so a downward electric force acts on the lower sphere.
  - fi-easy: Kirjoitin, että samanmerkkiset varaukset hylkivät toisiaan. Siksi alempaan palloon kohdistuu sähköinen voima alaspäin.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että vaaka tukee painon lisäksi tätä sähköistä voimaa.
  - en: I wrote that the balance supports this electric force in addition to the weight.
  - fi-easy: Kirjoitin, että vaaka tukee painon lisäksi tätä sähköistä voimaa.

**a2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F = mg \approx 2{,}2\,\text{mN}$.

### Osa b (5 p; kohtia 5 → 5)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Valitsee muuttujat, joilla riippuvuus on suora: voima $F$ suureen $\tfrac{1}{r^2}$ funktiona. Myös muu perusteltu suoraksi oikaiseva valinta hyväksytään.
- en: Chooses variables for which the dependence is a line: the force $F$ as a function of the quantity $\tfrac{1}{r^2}$. Any other justified choice that straightens the dependence is also accepted.
- fi-easy: Valitsee muuttujat, joilla riippuvuus on suora: voima $F$ suureen $\tfrac{1}{r^2}$ funktiona. Myös muu perusteltu valinta kelpaa, jos se tekee kuvaajasta suoran.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin muuttujat, joilla riippuvuus näkyy suorana, esimerkiksi voiman $F$ suureen $\tfrac{1}{r^2}$ funktiona.
  - en: I chose variables that make the dependence a straight line, for example the force $F$ as a function of $\tfrac{1}{r^2}$.
  - fi-easy: Valitsin muuttujat, joilla kuvaajasta tulee suora. Esimerkiksi voima $F$ suureen $\tfrac{1}{r^2}$ funktiona.

**b2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**b4** · nyt 1 p, avain `graph_fit` → 1 rasti 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Origon kautta kulkeva suora sopii pisteisiin $r \ge 5\,\text{cm}$; kaksi lyhimmän etäisyyden pistettä jäävät suoran alapuolelle. Opiskelijan oma perusteltu sovitus hyväksytään.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A line through the origin fits the points $r \ge 5\,\text{cm}$; the two points of the shortest distances remain below the line. The student's own justified fit is accepted.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Suora, joka kulkee origon kautta, sopii pisteisiin $r \ge 5\,\text{cm}$. Kaksi lyhimmän etäisyyden pistettä jää suoran alapuolelle. Opiskelijan oma perusteltu sovitus kelpaa.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`)
  - fi: Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi. *(detail: Origon kautta kulkeva suora sopii pisteisiin $r \ge 5\,\text{cm}$; kaksi lyhimmän etäisyyden pistettä jäävät suoran alapuolelle. Myös opiskelijan oma sovitus, jonka syy on kirjoitettu, hyväksytään.)*
  - en: I drew a straight line or curve that fits the points and did not join the points into a broken line. *(detail: A line through the origin fits the points with $r \ge 5\,\text{cm}$; the two points of the shortest distances lie below the line. The student's own fit is also accepted when the reason for it is written.)*
  - fi-easy: Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi. *(detail: Origon kautta kulkeva suora sopii pisteisiin, joissa $r \ge 5\,\text{cm}$. Kaksi lyhimmän etäisyyden pistettä jää suoran alapuolelle. Myös oma sovitus kelpaa, kun sen syy on kirjoitettu.)*

**b5** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Voima on kääntäen verrannollinen etäisyyden neliöön, kun $r$ on vähintään noin $5\,\text{cm}$; lähempänä voima on mallin ennustetta pienempi.

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin $\approx 5{,}6 \cdot 10^{-6}\,\text{N} \cdot \text{m}^2$, esimerkiksi suoran pisteestä $(400\,\text{m}^{-2};\ 2{,}24\,\text{mN})$.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Coulombin lain $F = \tfrac{kq^2}{r^2}$ mukaan kulmakerroin on $kq^2$.

**c3** · nyt 1 p, avain `calculation` → 1 rasti 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.
- en: The numerical values are substituted with their units, and the calculation is correct.
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein.

Ehdotus:
- ☐ rasti 1 (avain `calculation`)
  - fi: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: $q \approx 2{,}5 \cdot 10^{-8}\,\text{C}$.)*
  - en: I substituted the values with their units and calculated the result. *(detail: $q \approx 2.5 \cdot 10^{-8}\,\text{C}$.)*
  - fi-easy: Sijoitin lukuarvot yksiköineen ja laskin tuloksen. *(detail: $q \approx 2{,}5 \cdot 10^{-8}\,\text{C}$.)*

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $q \approx 25\,\text{nC}$.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että $F \propto \tfrac{1}{r^2}$, joten etäisyyden suhteellinen epävarmuus kaksinkertaistuu voimassa.
- en: Justifies that $F \propto \tfrac{1}{r^2}$, so the relative uncertainty of the distance doubles in the force.
- fi-easy: Perustelee, että $F \propto \tfrac{1}{r^2}$. Siksi etäisyyden suhteellinen epävarmuus kaksinkertaistuu voimassa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, että $F \propto \tfrac{1}{r^2}$, joten etäisyyden suhteellinen epävarmuus kaksinkertaistuu voimassa.
  - en: I wrote that $F \propto \tfrac{1}{r^2}$, so the relative uncertainty of the distance doubles in the force.
  - fi-easy: Kirjoitin, että $F \propto \tfrac{1}{r^2}$. Siksi etäisyyden suhteellinen epävarmuus kaksinkertaistuu voimassa.

**d2** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Etäisyyden vaikutus voimaan on $3{,}0\,\text{cm}$:ssä noin $7\,\%$ ja $12\,\text{cm}$:ssä noin $2\,\%$.

**d3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Vaa'an resoluutio $0{,}001\,\text{g}$ on $3{,}0\,\text{cm}$:ssä alle $0{,}2\,\%$ mutta $12\,\text{cm}$:ssä noin $2\,\%$ lukemasta.
- en: The resolution of the balance, $0.001\,\text{g}$, is less than $0.2\,\%$ of the reading at $3.0\,\text{cm}$ but about $2\,\%$ at $12\,\text{cm}$.
- fi-easy: Vaa'an resoluutio $0{,}001\,\text{g}$ on $3{,}0\,\text{cm}$:n etäisyydellä alle $0{,}2\,\%$ lukemasta. $12\,\text{cm}$:n etäisyydellä se on noin $2\,\%$ lukemasta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Laskin vaa'an resoluution osuuden lukemasta lyhimmällä ja pisimmällä etäisyydellä (alle $0{,}2\,\%$ ja noin $2\,\%$).
  - en: I calculated the share of the balance resolution in the reading at the shortest and longest distance (less than $0.2\,\%$ and about $2\,\%$).
  - fi-easy: Laskin, kuinka suuri osa lukemasta vaa'an resoluutio on. Lyhimmällä etäisyydellä se on alle $0{,}2\,\%$ ja pisimmällä noin $2\,\%$.

**d4** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Etäisyydet noin $5\text{–}12\,\text{cm}$ ovat luotettavimpia, kokonaisepävarmuus noin $4\,\%$; lyhimmillä etäisyyksillä etäisyyden epävarmuus kasvattaa suhteellista epävarmuutta. Myös perusteltu rajaus $6\text{–}10\,\text{cm}$ hyväksytään.)*
- en: The conclusion answers the question and is based on the data. *(detail: The distances of about $5\text{–}12\,\text{cm}$ are the most reliable, with a total uncertainty of about $4\,\%$; at the shortest distances the uncertainty of the distance increases the relative uncertainty. A justified limit of $6\text{–}10\,\text{cm}$ is also accepted.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Etäisyydet noin $5\text{–}12\,\text{cm}$ ovat luotettavimpia, ja kokonaisepävarmuus on noin $4\,\%$. Lyhimmillä etäisyyksillä etäisyyden epävarmuus kasvattaa suhteellista epävarmuutta. Myös perusteltu rajaus $6\text{–}10\,\text{cm}$ kelpaa.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`)
  - fi: Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. *(detail: Etäisyydet noin $5\text{–}12\,\text{cm}$ ovat luotettavimpia, kokonaisepävarmuus noin $4\,\%$; lyhimmillä etäisyyksillä etäisyyden epävarmuus kasvattaa suhteellista epävarmuutta. Myös rajaus $6\text{–}10\,\text{cm}$ hyväksytään, kun sen syy on kirjoitettu.)*
  - en: I wrote a conclusion that answers the question and names the data or calculation it rests on. *(detail: Distances of about $5\text{–}12\,\text{cm}$ are the most reliable, with a total uncertainty of about $4\,\%$; at the shortest distances the uncertainty of the distance increases the relative uncertainty. The range $6\text{–}10\,\text{cm}$ is also accepted when the reason for it is written.)*
  - fi-easy: Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. *(detail: Etäisyydet noin $5\text{–}12\,\text{cm}$ ovat luotettavimpia. Kokonaisepävarmuus on noin $4\,\%$. Lyhimmillä etäisyyksillä etäisyyden epävarmuus kasvattaa suhteellista epävarmuutta. Myös rajaus $6\text{–}10\,\text{cm}$ kelpaa, kun sen syy on kirjoitettu.)*

### Osa e (4 p; kohtia 3 → 4)

**e1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee eron, noin $12\,\%$ tai oman sovituksen mukaisen arvon, ja toteaa sen suuremmaksi kuin etäisyyden epävarmuuden vaikutus, noin $7\,\%$.
- en: Calculates the difference, about $12\,\%$ or the value given by the student's own fit, and states that it is greater than the effect of the uncertainty of the distance, about $7\,\%$.
- fi-easy: Laskee eron, noin $12\,\%$ tai oman sovituksen mukaisen arvon. Toteaa eron suuremmaksi kuin etäisyyden epävarmuuden vaikutus, noin $7\,\%$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin eron suoran ennusteeseen (noin $12\,\%$ tai oman sovitukseni arvo) ja kirjoitin, että se on suurempi kuin etäisyyden epävarmuuden vaikutus, noin $7\,\%$.
  - en: I calculated the difference from the line (about $12\,\%$ or my own fit's value) and wrote that it exceeds the effect of the distance uncertainty, about $7\,\%$.
  - fi-easy: Laskin eron suoran ennusteeseen (noin $12\,\%$ tai oman sovitukseni arvo). Kirjoitin, että ero on suurempi kuin etäisyyden epävarmuuden vaikutus, noin $7\,\%$.

**e2** · nyt 2 p, oma teksti (concept) → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että pallot ovat johteita: samanmerkkiset varaukset hylkivät toisiaan pallojen kauimmaisille puolille, joten varausten etäisyys on suurempi kuin $r$ ja voima pienempi.
- en: Explains that the spheres are conductors: charges of the same sign repel each other to the far sides of the spheres, so the distance between the charges is greater than $r$ and the force is smaller.
- fi-easy: Selittää, että pallot ovat johteita. Samanmerkkiset varaukset hylkivät toisiaan pallojen kauimmaisille puolille, joten varausten etäisyys on suurempi kuin $r$ ja voima on pienempi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että pallot ovat johteita, joten samanmerkkiset varaukset hylkivät toisiaan pallojen kauimmaisille puolille.
  - en: I wrote that the spheres are conductors, so the like charges push each other to the far sides of the spheres.
  - fi-easy: Kirjoitin, että pallot ovat johteita. Samanmerkkiset varaukset hylkivät toisiaan pallojen kauimmaisille puolille.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että siksi varausten etäisyys on suurempi kuin $r$ ja voima pienempi.
  - en: I wrote that the distance between the charges is therefore greater than $r$ and the force smaller.
  - fi-easy: Kirjoitin, että siksi varausten etäisyys on suurempi kuin $r$ ja voima on pienempi.

**e3** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Coulombin laki pätee täsmällisesti pistevarauksille ja pallosymmetrisesti varatuille palloille; lähellä toisiaan johtavien pallojen varausjakaumat muuttuvat, joten tässä kokeessa pistevarausmalli kelpaa, kun $r$ on monta kertaa pallon säde, noin $r \ge 5\,\text{cm}$.

## fy6-k7 · Kotiakusto (FY6 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että sarjaan kytkettyjen kennojen jännitteet summautuvat, mutta akuston kapasiteetti on yhden kennon kapasiteetti $200\,\text{Ah}$.
- en: Justifies that the voltages of cells connected in series add up, but the capacity of the battery pack is the capacity of one cell, $200\,\text{Ah}$.
- fi-easy: Perustelee, että sarjaan kytkettyjen kennojen jännitteet summautuvat. Akuston kapasiteetti on kuitenkin yhden kennon kapasiteetti $200\,\text{Ah}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Laskin akuston jännitteen kennojen jännitteiden summana ja käytin kapasiteettina yhden kennon kapasiteettia $200\,\text{Ah}$.
  - en: I calculated the voltage of the battery pack as the sum of the cell voltages and used the capacity of one cell, $200\,\text{Ah}$.
  - fi-easy: Laskin akuston jännitteen kennojen jännitteiden summana. Käytin kapasiteettina yhden kennon kapasiteettia $200\,\text{Ah}$.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $W = UQ$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $U = 51{,}2\,\text{V}$ ja $W \approx 10{,}2\,\text{kWh}$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee talon käyttämän energian $1{,}2\,\text{kW} \cdot 6{,}0\,\text{h} = 7{,}2\,\text{kWh}$.
- en: Calculates the energy used by the house, $1.2\,\text{kW} \cdot 6.0\,\text{h} = 7.2\,\text{kWh}$.
- fi-easy: Laskee talon käyttämän energian: $1{,}2\,\text{kW} \cdot 6{,}0\,\text{h} = 7{,}2\,\text{kWh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin talon käyttämän energian $1{,}2\,\text{kW} \cdot 6{,}0\,\text{h} = 7{,}2\,\text{kWh}$.
  - en: I calculated the energy used by the house, $1.2\,\text{kW} \cdot 6.0\,\text{h} = 7.2\,\text{kWh}$.
  - fi-easy: Laskin talon käyttämän energian: $1{,}2\,\text{kW} \cdot 6{,}0\,\text{h} = 7{,}2\,\text{kWh}$.

**b2** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Ottaa huomioon vaihtosuuntaajan hyötysuhteen: akustosta tarvitaan $\tfrac{7{,}2\,\text{kWh}}{0{,}95} \approx 7{,}6\,\text{kWh}$.
- en: Takes the efficiency of the inverter into account: $\tfrac{7.2\,\text{kWh}}{0.95} \approx 7.6\,\text{kWh}$ is needed from the battery pack.
- fi-easy: Ottaa huomioon vaihtosuuntaajan hyötysuhteen. Akustosta tarvitaan $\tfrac{7{,}2\,\text{kWh}}{0{,}95} \approx 7{,}6\,\text{kWh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Otin huomioon vaihtosuuntaajan hyötysuhteen ja laskin, että akustosta tarvitaan noin $7{,}6\,\text{kWh}$.
  - en: I took the efficiency of the inverter into account and calculated that about $7.6\,\text{kWh}$ is needed from the battery pack.
  - fi-easy: Otin huomioon vaihtosuuntaajan hyötysuhteen. Laskin, että akustosta tarvitaan noin $7{,}6\,\text{kWh}$.

**b3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee käytettävissä olevan energian $0{,}90 \cdot 10{,}24\,\text{kWh} \approx 9{,}2\,\text{kWh}$.
- en: Calculates the available energy, $0.90 \cdot 10.24\,\text{kWh} \approx 9.2\,\text{kWh}$.
- fi-easy: Laskee käytettävissä olevan energian: $0{,}90 \cdot 10{,}24\,\text{kWh} \approx 9{,}2\,\text{kWh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin käytettävissä olevan energian $0{,}90 \cdot 10{,}24\,\text{kWh} \approx 9{,}2\,\text{kWh}$.
  - en: I calculated the available energy, $0.90 \cdot 10.24\,\text{kWh} \approx 9.2\,\text{kWh}$.
  - fi-easy: Laskin käytettävissä olevan energian: $0{,}90 \cdot 10{,}24\,\text{kWh} \approx 9{,}2\,\text{kWh}$.

**b4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Akusto riittää, ja varaa jää noin $1{,}6\,\text{kWh}$.

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = \tfrac{P}{U}$ ja lämpöteho $P_\text{h} = RI^2$.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Laskee akuston sisäisen resistanssin $16 \cdot 0{,}50\,\text{m}\Omega = 8{,}0\,\text{m}\Omega$, joka on sarjassa kaapelin kanssa.
- en: Calculates the internal resistance of the battery pack, $16 \cdot 0.50\,\text{m}\Omega = 8.0\,\text{m}\Omega$, which is in series with the cable.
- fi-easy: Laskee akuston sisäisen resistanssin: $16 \cdot 0{,}50\,\text{m}\Omega = 8{,}0\,\text{m}\Omega$. Se on sarjassa kaapelin kanssa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Laskin akuston sisäisen resistanssin $8{,}0\,\text{m}\Omega$ ja otin sen sarjaan kaapelin resistanssin kanssa.
  - en: I calculated the internal resistance of the battery pack, $8.0\,\text{m}\Omega$, and put it in series with the resistance of the cable.
  - fi-easy: Laskin akuston sisäisen resistanssin $8{,}0\,\text{m}\Omega$. Otin sen sarjaan kaapelin resistanssin kanssa.

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I \approx 98\,\text{A}$.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P_\text{h} \approx 110\,\text{W}$ eli noin $2\,\%$ siirrettävästä tehosta.

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I_\text{k} = \tfrac{E}{R_\text{s}}$, koska jakoavaimen resistanssi on hyvin pieni.

**d2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I_\text{k} \approx 6\,\text{kA}$.

**d3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Oikosulkuvirta kuumentaa jakoavaimen ja navat hetkessä: valokaaren, palovammojen, sulan metallin roiskeiden ja tulipalon vaara. Siksi sulake on aivan akuston navan vieressä ja akuston lähellä käytetään eristettyjä työkaluja.
- en: The short-circuit current heats the spanner and the terminals in an instant: there is a danger of an arc, burns, splashes of molten metal and fire. That is why the fuse is right next to the terminal of the battery pack and insulated tools are used near the battery pack.
- fi-easy: Oikosulkuvirta kuumentaa jakoavaimen ja navat hetkessä. Vaarana ovat valokaari, palovammat, sulan metallin roiskeet ja tulipalo. Siksi sulake on aivan akuston navan vieressä, ja akuston lähellä käytetään eristettyjä työkaluja.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että oikosulkuvirta kuumentaa jakoavaimen ja navat ja aiheuttaa valokaaren tai tulipalon vaaran, minkä vuoksi akuston lähellä käytetään eristettyjä työkaluja.
  - en: I wrote that the short-circuit current heats the spanner and terminals and risks an arc or fire, so insulated tools are used near the pack.
  - fi-easy: Kirjoitin, että oikosulkuvirta kuumentaa jakoavaimen ja navat. Vaarana on valokaari tai tulipalo. Siksi akuston lähellä käytetään eristettyjä työkaluja.

**d4** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että suojajänniteraja ei tarkoita, että akuston paljaisiin napoihin olisi turvallista koskea: sähköiskun riski riippuu muun muassa kosketusolosuhteista ja virtatiestä, ja suuren energiamäärän akustossa oikosulku on erityisen vaarallinen. Paljaita johtavia osia käsitellään vain asianmukaisin suojauksin ja osaamisella valmistajan ohjeiden ja sähköturvallisuusmenettelyjen mukaan.
- en: Justifies that the protective voltage limit does not mean it is safe to touch the bare terminals of the battery pack: the risk of electric shock depends among other things on the contact conditions and the current path, and in a battery pack with a large amount of energy a short circuit is especially dangerous. Bare conducting parts are handled only with appropriate protection and skill, following the manufacturer's instructions and electrical safety procedures.
- fi-easy: Perustelee, että suojajänniteraja ei tarkoita, että akuston paljaisiin napoihin olisi turvallista koskea. Sähköiskun riski riippuu muun muassa kosketusolosuhteista ja virran reitistä. Lisäksi akustossa on paljon energiaa, joten oikosulku on erityisen vaarallinen. Paljaita johtavia osia käsitellään vain asianmukaisin suojauksin ja osaamisella valmistajan ohjeiden ja sähköturvallisuusmenettelyjen mukaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että suojajänniteraja ei tee paljaiden napojen koskettamisesta turvallista, koska sähköiskun riski riippuu myös kosketusolosuhteista ja virran reitistä.
  - en: I wrote that the protective voltage limit does not make touching bare terminals safe, because the shock risk also depends on contact conditions and the current path.
  - fi-easy: Kirjoitin, että suojajänniteraja ei tee paljaiden napojen koskettamisesta turvallista. Sähköiskun riski riippuu myös kosketusolosuhteista ja virran reitistä.

### Osa e (5 p; kohtia 5 → 5)

**e1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee virran $\tfrac{5{,}0\,\text{kW}}{12{,}8\,\text{V}} \approx 390\,\text{A}$, nelinkertaisen, ja toteaa sen ylittävän sulakkeen nimellisvirran $125\,\text{A}$.
- en: Calculates the current $\tfrac{5.0\,\text{kW}}{12.8\,\text{V}} \approx 390\,\text{A}$, four times as large, and states that it exceeds the rated current of the fuse, $125\,\text{A}$.
- fi-easy: Laskee virran $\tfrac{5{,}0\,\text{kW}}{12{,}8\,\text{V}} \approx 390\,\text{A}$. Virta on nelinkertainen, ja se ylittää sulakkeen nimellisvirran $125\,\text{A}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin virran $12{,}8\,\text{V}$:n akustossa, noin $390\,\text{A}$, ja kirjoitin, että se ylittää sulakkeen nimellisvirran $125\,\text{A}$.
  - en: I calculated the current in the $12.8\,\text{V}$ pack, about $390\,\text{A}$, and wrote that it exceeds the fuse rating, $125\,\text{A}$.
  - fi-easy: Laskin virran $12{,}8\,\text{V}$:n akustossa: noin $390\,\text{A}$. Kirjoitin, että se ylittää sulakkeen nimellisvirran $125\,\text{A}$.

**e2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Kaapelin lämpöteho $RI^2$ kasvaa $16$-kertaiseksi, noin $610\,\text{W}$:iin.
- en: The heating power of the cable, $RI^2$, becomes $16$ times as large, about $610\,\text{W}$.
- fi-easy: Kaapelin lämpöteho $RI^2$ kasvaa $16$-kertaiseksi, noin $610\,\text{W}$:iin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että kaapelin lämpöteho kasvaa $16$-kertaiseksi, noin $610\,\text{W}$:iin.
  - en: I calculated that the heating power of the cable becomes $16$ times as large, about $610\,\text{W}$.
  - fi-easy: Laskin, että kaapelin lämpöteho kasvaa $16$-kertaiseksi, noin $610\,\text{W}$:iin.

**e3** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Akuston sisäinen resistanssi on $\tfrac{4 \cdot 0{,}50\,\text{m}\Omega}{4} = 0{,}50\,\text{m}\Omega$, joten akuston lämpöteho pysyy samana, noin $76\,\text{W}$.
- en: The internal resistance of the battery pack is $\tfrac{4 \cdot 0.50\,\text{m}\Omega}{4} = 0.50\,\text{m}\Omega$, so the heating power of the battery pack stays the same, about $76\,\text{W}$.
- fi-easy: Akuston sisäinen resistanssi on $\tfrac{4 \cdot 0{,}50\,\text{m}\Omega}{4} = 0{,}50\,\text{m}\Omega$, joten akuston lämpöteho pysyy samana, noin $76\,\text{W}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin akuston sisäisen resistanssin $0{,}50\,\text{m}\Omega$ ja kirjoitin, että akuston lämpöteho pysyy samana, noin $76\,\text{W}$.
  - en: I calculated the internal resistance of the pack, $0.50\,\text{m}\Omega$, and wrote that its heating power stays the same, about $76\,\text{W}$.
  - fi-easy: Laskin akuston sisäisen resistanssin $0{,}50\,\text{m}\Omega$. Kirjoitin, että akuston lämpöteho pysyy samana, noin $76\,\text{W}$.

**e4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $51{,}2\,\text{V}$:n akusto on parempi: pienempi virta, pienemmät häviöt ja ohuempi kaapeli samalla teholla.

**e5** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Jännitteen noustessa yli tasajännitteen suojajänniterajan $120\,\text{V}$ sähköiskun vaara kasvaa, joten tarvitaan parempi eristys ja kosketussuojaus.
- en: When the voltage rises above the protective limit of DC voltage, $120\,\text{V}$, the danger of electric shock increases, so better insulation and protection against contact are needed.
- fi-easy: Jos jännite nousee tasajännitteen suojajänniterajan $120\,\text{V}$ yli, sähköiskun vaara kasvaa. Siksi tarvitaan parempi eristys ja kosketussuojaus.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että jos jännite ylittää tasajännitteen $120\,\text{V}$:n suojajänniterajan, sähköiskun vaara kasvaa ja tarvitaan parempi eristys ja kosketussuojaus.
  - en: I wrote that above the $120\,\text{V}$ DC protective limit the danger of electric shock increases and better insulation and contact protection are needed.
  - fi-easy: Kirjoitin, että yli $120\,\text{V}$:n tasajännitteellä sähköiskun vaara kasvaa. Silloin tarvitaan parempi eristys ja kosketussuojaus.

