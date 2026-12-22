# Itsearviointi rastein, FY3 ja FY4: tekstiehdotus (työjono 50.5 ja 50.6, vaihe 1)

Pelkkä ehdotus opettajalle. Mitään sisältöä, sivua tai jaettua tiedostoa ei ole muutettu. Perusta: suunnitelma
[`../2026-12-05-itsearviointi-rastein-suunnitelma.md`](../2026-12-05-itsearviointi-rastein-suunnitelma.md) sekä B 247 ja B 253
(`docs/hyvaksynnat.md`). Muoto on sama kuin FY1–FY2:n ehdotuksessa (`claude/50-3-rasti-fy1-fy2`). Lähtötekstit: `main`
2026-12-22 (commit 3af5b7bc), paitsi FY3:n koe haarasta `claude/5d-clipped-fy3` (#1769): se muuttaa vain kaksi `detail`-lukua
(fy3-k4 a: $922\,\text{kJ}$; fy3-k6 d: $7{,}61\,\text{min}$). #1755 ei muuta FY4:n `sovella`- eikä `koe`-tiedostoja.

## Luettava tästä

- **Säännöt:** yksi rasti = yksi teko, jonka opiskelija voi todeta omasta ratkaisustaan; minä-muoto menneessä; jokainen rasti
  1 p; jokaisen osan ja tehtävän pistesumma on sama kuin nyt.
- **Määrät:** 18 tehtävää (kaksi monivalintatehtävää, fy3-k1 ja fy4-k1, ei muutu). FY3 135 kohtaa → 145 rastia (10 kahden
  pisteen kohtaa jaetaan), FY4 140 → 149 (9 jaetaan).
- **Jaetut avaimet:** kohdista, joiden avain ja `detail` säilyvät sellaisinaan, näkyy vain yksi rivi.
- **`detail`** säilyy, ellei siinä ole arviointiverbiä tai ellei jako siirrä sen sisältöä toiselle rastille.
- **Ei tässä:** käyttöliittymätekstit (suunnitelman kohta 3.2) ja `### Hyväksytään myös` -rivien nimeäminen rasteihin
  (B 253 (11); tehdään kurssi-PR:ssä).

## Jaot, jotka kannattaa katsoa erikseen

Yksikään 19 jaosta ei vaadi pistemäärän muutosta. Seuraavissa jälkimmäinen rasti vaatii kuitenkin jotain, mitä nykyinen ohje ei
sano erikseen, tai on lähellä viereistä kohtaa. Jos rastia ei hyväksytä, jako ei onnistu ilman pisteytyksen muutosta.

| kohta | ongelma | suositus |
|---|---|---|
| fy3-k2 a, `graph_fit` 2 p | Toinen rasti tarkentaa samaa suoraa (kulkee pisteiden keskeltä). | Hyväksy: ehto on nykyisessä `detail`-tekstissä. |
| fy3-k6 e, `error_sources` 2 p | Ohje ei sano kahta virhelähdettä, vaikka `detail` luettelee kolme. | Hyväksy kaksi lähdettä, yksi rasti kummastakin (omat tekstit, avain jää pois). |
| fy3-k7 e, `conclusion` 2 p | Toinen rasti (Suomen sähkön tuotanto) on nyt vain `detail`-tekstin lisähuomio. | Hyväksy; muuten sama 2 p menee yhdestä päätelmästä. |
| fy3-k7 d, `conclusion` 2 p | Ensimmäinen rasti (takaisinmaksuaika) on laskua, ei johtopäätöstä. | Hyväksy: aika on `detail`-tekstin ensimmäinen lause. |
| fy4-k2 b, `graph_read` 2 p | Toinen rasti on lähellä saman osan `calculation`-kohtaa. | Hyväksy: rasti koskee kulmakertoimen lauseketta, `calculation` tulosta. |
| fy4-k2 c, alue 2 p | Toinen rasti (kolmio ja suorakulmio) on lähellä `calculation`-kohtaa. | Hyväksy: rasti koskee alueen jakamista, `calculation` lukuarvoja. |
| fy4-k5 c, impulssi 2 p | Toinen rasti (liikemäärän muutos luvuin) on laskua, lähellä `calculation`-kohtaa. | Hyväksy. |

## Kohdat, joissa jaetun avaimen teksti ei sovi

Näissä jaetun avaimen uutta tekstiä ei voi todeta omasta ratkaisusta (esimerkiksi yksikkö dimensiottomalle luvulle, yksikön
muunnos, käyrän leikkauskohta, yksi virhelähde monikon sijaan). Ehdotus: avain vaihdetaan omaksi tekstiksi ja tagiksi (pisteet
eivät muutu). Tagi on avaimen oma osaamisalue (`competencies.json`), joten kattavuus ei muutu, ja sama koskee
jaettujen kahden pisteen kohtien omia tekstejä. Kurssi-PR:ssä tämä muuttaa `tasks.json`:ssa avaimen kentiksi `text` ja `tag`. **Suositus: hyväksy.**
Kohdat: fy3-s1 b2, c2, d3; fy3-k2 b1; fy3-k4 b4; fy3-k5 c4; fy3-k7 b4; fy4-s1 c5, d2, e4, e5; fy4-s2 d3; fy4-k3 c1; fy4-k4 a4,
d3; fy4-k7 b1. Lisäksi jaetuissa 2 p -kohdissa fy3-k6 e, fy4-k3 a, fy4-k4 a ja b, fy4-k7 c sekä fy3-k7 d ja e avain jää pois yhdeltä tai molemmilta
rasteilta.

## Poikkeamat suunnitelman kohdasta 3.1 (odottavat opettajaa)

- `assumptions`: ehdotus säilyttää nykyisen ohjeen vaatiman perustelun (”miten ja miksi”).
- `error_sources`: sama teksti kuin FY1–FY2:n ehdotuksessa (#1789); satunnaisella virheellä ei ole suuntaa.
- `graph_read`: loppuosa on ”kirjoitin tai merkitsin pisteet näkyviin”, koska nykyinen ohje ei vaadi merkintää kuvaajaan.

## Avoimet kysymykset

1. **Lukuarvot rastin tekstissä** näkyvät ennen mallivastausta (B 253 (5)), kuten nykyisessä ohjeessa. Suositus: pidä, koska
   ilman lukuja opiskelija ei voi todeta tulostaan.
2. **Verbilista.** Omien tekstien alkuverbit: annoin, erottelin, jaoin, jatkoin, kirjoitin, käytin, laskin, luin, lisäsin,
   muunsin, määritin, nimesin, näytin, otin, piirsin, ratkaisin, sain, sovitin, vertasin, vähensin, ehdotin. Suositus: 50.2:n
   rastitarkistuksen listaan nämä FY1–FY2:n verbien lisäksi.

## Jaetut avaimet (nykyinen → ehdotus, suunnitelman kohta 3.1 poikkeuksin)

Jaetut avaimet tekee 50.2; poikkeamat suunnitelmasta on lueteltu yllä. Luku kertoo, montako FY3:n ja FY4:n kohtaa käyttää avainta tämän ehdotuksen jälkeen (yhteensä 154).

| avain (kohtia FY3+FY4) | kieli | nykyinen | ehdotus |
|---|---|---|---|
| `graph_axes` (7) | fi | Akseleilla ovat oikeat suureet ja yksiköt, ja asteikot ovat tasavälisiä. | Merkitsin kuvaajan kummallekin akselille suureen ja yksikön ja valitsin tasavälisen asteikon. |
| `graph_axes` (7) | en | The axes show the correct quantities and units, and the scales are evenly spaced. | I labelled both axes of the graph with the quantity and its unit and used an evenly spaced scale. |
| `graph_axes` (7) | fi-easy | Akseleilla ovat oikeat suureet ja yksiköt, ja asteikot ovat tasavälisiä. | Kirjoitin kuvaajan kummallekin akselille suureen ja yksikön. Asteikon välit ovat yhtä pitkät. |
| `graph_points` (7) | fi | Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan kohtaan. |
| `graph_points` (7) | en | Each measurement is marked as a separate point in the right place. | I marked each measurement as its own point in the right place. |
| `graph_points` (7) | fi-easy | Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan paikkaan. |
| `graph_fit` (7) | fi | Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. | Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi. |
| `graph_fit` (7) | en | The model is fitted to the points it suits, and the points have not been joined into a broken line. | I drew a straight line or curve that fits the points and did not join the points into a broken line. |
| `graph_fit` (7) | fi-easy | Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. | Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi. |
| `equation` (27) | fi | Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. | Kirjoitin lähtöyhtälön ja ratkaisin kysytyn suureen symbolein ennen lukuarvojen sijoittamista. |
| `equation` (27) | en | The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. | I wrote the starting equation and solved for the quantity asked in symbols before substituting any numbers. |
| `equation` (27) | fi-easy | Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. | Kirjoitin lähtöyhtälön. Ratkaisin kysytyn suureen kirjaimilla ennen kuin sijoitin lukuarvot. |
| `units_precision` (40) | fi | Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| `units_precision` (40) | en | The answer has the correct unit and a precision that matches the given data. | I wrote the unit in the answer and rounded the answer to the precision of the data. |
| `units_precision` (40) | fi-easy | Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| `calculation` (32) | fi | Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| `calculation` (32) | en | The numerical values are substituted with their units, and the calculation is correct. | I substituted the values with their units and calculated the result. |
| `calculation` (32) | fi-easy | Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| `reasonableness` (4) | fi | Tuloksen järkevyys on arvioitu. | Tarkistin tuloksen järkevyyden vertaamalla sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| `reasonableness` (4) | en | The reasonableness of the result has been assessed. | I checked that the result is reasonable by comparing it with a familiar value or estimate, and wrote what I noticed. |
| `reasonableness` (4) | fi-easy | Tuloksen järkevyys on arvioitu. | Tarkistin, onko tulos järkevä. Vertasin sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| `assumptions` (7) | fi | Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. | Kirjoitin oletuksen sekä sen, miten ja miksi se vaikuttaa tulokseen. |
| `assumptions` (7) | en | The assumption is named, and its effect on the result is justified. | I wrote down the assumption and how and why it affects the result. |
| `assumptions` (7) | fi-easy | Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. | Kirjoitin oletuksen. Kirjoitin myös, miten ja miksi se vaikuttaa tulokseen. |
| `conclusion` (8) | fi | Johtopäätös vastaa kysymykseen ja perustuu aineistoon. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. |
| `conclusion` (8) | en | The conclusion answers the question and is based on the data. | I wrote a conclusion that answers the question and names the data or calculation it rests on. |
| `conclusion` (8) | fi-easy | Johtopäätös vastaa kysymykseen ja perustuu aineistoon. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. |
| `uncertainty` (3) | fi | Mittauksen epävarmuus on arvioitu. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina) ja sanoin, mistä se tulee. |
| `uncertainty` (3) | en | The uncertainty of the measurement has been estimated. | I wrote a size for the uncertainty of the measurement (for example ± or a percentage) and said where it comes from. |
| `uncertainty` (3) | fi-easy | Mittauksen epävarmuus on arvioitu. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina). Sanoin myös, mistä se tulee. |
| `graph_read` (3) | fi | Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. | Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta suoran pisteestä ja kirjoitin tai merkitsin pisteet näkyviin. |
| `graph_read` (3) | en | The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. | I read the slope or other quantity from the graph using two points on the line far apart, and wrote down or marked those points. |
| `graph_read` (3) | fi-easy | Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. | Luin kulmakertoimen tai muun suureen kuvaajasta. Käytin kahta pistettä, jotka ovat suoralla kaukana toisistaan. Kirjoitin tai merkitsin pisteet näkyviin. |
| `fbd_forces` (2) | fi | Kaikki kappaleeseen vaikuttavat voimat ovat mukana, eikä kuviossa ole keksittyjä voimia. | Piirsin jokaisen kappaleeseen kohdistuvan voiman enkä piirtänyt voimia, joita ei ole. |
| `fbd_forces` (2) | en | Every force acting on the object is included, and there are no invented forces. | I drew every force acting on the object and did not draw forces that are not there. |
| `fbd_forces` (2) | fi-easy | Kaikki kappaleeseen vaikuttavat voimat ovat mukana. Kuviossa ei ole keksittyjä voimia. | Piirsin jokaisen kappaleeseen vaikuttavan voiman. En piirtänyt voimia, joita ei ole. |
| `fbd_directions` (1) | fi | Jokainen voima osoittaa fysikaalisesti oikeaan suuntaan. | Piirsin jokaisen voimanuolen sen voiman suuntaan. |
| `fbd_directions` (1) | en | Every force points in the physically correct direction. | I drew each force arrow in the direction of that force. |
| `fbd_directions` (1) | fi-easy | Jokainen voima osoittaa oikeaan suuntaan. | Piirsin jokaisen voimanuolen sen voiman suuntaan. |
| `fbd_representation` (1) | fi | Voimanuolet lähtevät kappaleesta järkevästä kohdasta, ja jokaisella voimalla on oma yksiselitteinen nimi. | Aloitin jokaisen voimanuolen kappaleesta oikeasta kohdasta ja nimesin jokaisen voiman omalla symbolilla. |
| `fbd_representation` (1) | en | Each force arrow starts at a sensible point on the object, and each force has its own unambiguous name. | I started each force arrow from the right point on the object and gave each force its own symbol. |
| `fbd_representation` (1) | fi-easy | Voimanuolet lähtevät kappaleesta sopivasta kohdasta. Jokaisella voimalla on oma selvä nimi. | Aloitin jokaisen voimanuolen kappaleesta oikeasta kohdasta. Annoin jokaiselle voimalle oman symbolin. |
| `fbd_equations` (3) | fi | Liikeyhtälöt on muodostettu voimakuviosta: akselit ja positiivinen suunta on valittu, ja etumerkit ovat oikein. | Valitsin akselit ja positiivisen suunnan ja kirjoitin liikeyhtälön voimakuviosta etumerkkeineen. |
| `fbd_equations` (3) | en | The equations of motion come from the free-body diagram: the axes and the positive direction are chosen, and the signs are right. | I chose the axes and the positive direction and wrote the equation of motion from the free-body diagram, with its signs. |
| `fbd_equations` (3) | fi-easy | Liikeyhtälöt on tehty voimakuviosta. Akselit ja positiivinen suunta on valittu, ja etumerkit ovat oikein. | Valitsin akselit ja positiivisen suunnan. Kirjoitin liikeyhtälön voimakuviosta etumerkkeineen. |
| `fbd_magnitudes` (1) | fi | Nuolten pituudet ovat oikeassa suhteessa, kun suuruudet tiedetään, eikä voimia ole sekoitettu komponentteihin, nopeuteen tai kiihtyvyyteen. | Piirsin nuolten pituudet suhteessa voimien suuruuksiin, kun suuruudet tiedetään, enkä piirtänyt komponentteja, nopeutta tai kiihtyvyyttä voimina. |
| `fbd_magnitudes` (1) | en | The arrow lengths are in the right proportion where the sizes are known, and forces are not mixed up with components, velocity or acceleration. | I drew the arrow lengths in proportion to the sizes of the forces where the sizes are known, and did not draw components, velocity or acceleration as forces. |
| `fbd_magnitudes` (1) | fi-easy | Nuolten pituudet ovat oikeassa suhteessa, kun suuruudet tiedetään. Voimia ei ole sekoitettu komponentteihin, nopeuteen tai kiihtyvyyteen. | Piirsin nuolten pituudet voimien suuruuksien suhteessa, kun suuruudet tiedetään. En piirtänyt komponentteja, nopeutta tai kiihtyvyyttä voimiksi. |
| `error_sources` (1) | fi | Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. | Nimesin tärkeimmät virhelähteet ja kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa. |
| `error_sources` (1) | en | The main sources of error are named, and it is explained how they affect the result. | I named the main sources of error and wrote for each whether it raises or lowers the result or adds scatter. |
| `error_sources` (1) | fi-easy | Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. | Nimesin tärkeimmät virhelähteet. Kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa. |

## Summat (koneellinen tarkistus)

Jokaisen osan rastien määrä on sama kuin osan pistemäärä, ja kolmen kielen avaimet, pisteet ja tagit vastaavat toisiaan.

| tehtävä | nyt p | rasteina p |
|---|---|---|
| fy3-s1 | 15 | 15 |
| fy3-s2 | 15 | 15 |
| fy3-s3 | 15 | 15 |
| fy3-k2 | 15 | 15 |
| fy3-k3 | 15 | 15 |
| fy3-k4 | 15 | 15 |
| fy3-k5 | 15 | 15 |
| fy3-k6 | 20 | 20 |
| fy3-k7 | 20 | 20 |
| fy4-s1 | 19 | 19 |
| fy4-s2 | 14 | 14 |
| fy4-s3 | 16 | 16 |
| fy4-k2 | 15 | 15 |
| fy4-k3 | 15 | 15 |
| fy4-k4 | 15 | 15 |
| fy4-k5 | 15 | 15 |
| fy4-k6 | 20 | 20 |
| fy4-k7 | 20 | 20 |

# Tehtäväkohtaiset tekstit

## fy3-s1 · Aurinkokeräin (FY3 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Pisteiden kautta kulkee tasainen, loiveneva käyrä.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Määrittää lämpenemisnopeuden mittauksen alusta ja perustelee: kun vesi on ilman lämpöistä, lämpöä ei juuri siirry ympäristöön.
- en: Determines the rate of warming from the start of the measurement and justifies it: when the water is at air temperature, almost no heat is transferred to the surroundings.
- fi-easy: Määrittää lämpenemisnopeuden mittauksen alusta ja perustelee: kun vesi on ilman lämpöistä, lämpöä ei juuri siirry ympäristöön.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Määritin lämpenemisnopeuden mittauksen alusta ja kirjoitin syyksi, että ilman lämpöisestä vedestä ei juuri siirry lämpöä ympäristöön.
  - en: I determined the warming rate from the start of the measurement and wrote that water at air temperature transfers almost no heat to the surroundings.
  - fi-easy: Määritin lämpenemisnopeuden mittauksen alusta. Kirjoitin syyn: ilman lämpöisestä vedestä ei juuri siirry lämpöä ympäristöön.

**b2** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Alun kulmakerroin tangentista tai ensimmäisistä pisteistä, noin $0{,}8\text{–}0{,}9\,\text{K/min}$.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope at the start from the tangent or the first points, about $0.8\text{–}0.9\,\text{K/min}$.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Alun kulmakerroin tangentista tai ensimmäisistä pisteistä, noin $0{,}8\text{–}0{,}9\,\text{K/min}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin mittauksen alun kulmakertoimen näkyvästi kuvaajalta, tangentista tai ensimmäisistä pisteistä.
  - en: I read the slope at the start visibly from the graph, using a tangent or the first points.
  - fi-easy: Luin mittauksen alun kulmakertoimen kuvaajasta niin, että lukeminen näkyy. Käytin tangenttia tai ensimmäisiä pisteitä.
  - detail ennallaan: Alun kulmakerroin tangentista tai ensimmäisistä pisteistä, noin $0{,}8\text{–}0{,}9\,\text{K/min}$.

**b3** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q = cm\Delta T$ ja $P = Q : t$ eli $P = cm \cdot \dfrac{\Delta T}{\Delta t}$

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P \approx 240\,\text{W}$; alun tangentista tai ensimmäisten $5\text{–}10\,\text{min}$:n pisteistä saatu $220\text{–}250\,\text{W}$ hyväksytään.

### Osa c (2 p; kohtia 2 → 2)

**c1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee keräimeen tulevan säteilytehon $800\,\text{W/m}^2 \cdot 0{,}50\,\text{m}^2 = 400\,\text{W}$ ja hyötysuhteen hyödyllisen ja tulevan tehon suhteena.
- en: Calculates the radiation power arriving at the collector, $800\,\text{W/m}^2 \cdot 0.50\,\text{m}^2 = 400\,\text{W}$, and the efficiency as the ratio of useful power to incoming power.
- fi-easy: Laskee keräimeen tulevan säteilytehon $800\,\text{W/m}^2 \cdot 0{,}50\,\text{m}^2 = 400\,\text{W}$. Laskee hyötysuhteen hyödyllisen tehon ja tulevan tehon suhteena.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin keräimeen tulevan säteilytehon $800\,\text{W/m}^2 \cdot 0{,}50\,\text{m}^2 = 400\,\text{W}$ ja jaoin hyödyllisen tehon sillä.
  - en: I calculated the radiation power entering the collector, $800\,\text{W/m}^2 \cdot 0.50\,\text{m}^2 = 400\,\text{W}$, and divided the useful power by it.
  - fi-easy: Laskin keräimeen tulevan säteilytehon $800\,\text{W/m}^2 \cdot 0{,}50\,\text{m}^2 = 400\,\text{W}$. Jaoin hyödyllisen tehon tällä teholla.

**c2** · nyt 1 p, avain `units_precision` → 1 rasti 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $\eta \approx 0{,}59$ eli noin $60\,\%$ (b-kohdan tuloksen mukaan))*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $\eta \approx 0.59$, that is, about $60\,\%$ (using the result of part b))*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $\eta \approx 0{,}59$ eli noin $60\,\%$ (b-kohdan tuloksen mukaan))*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Annoin hyötysuhteen ilman yksikköä tai prosentteina ja pyöristin sen lähtötietojen tarkkuuden mukaan.
  - en: I gave the efficiency without a unit or as a percentage and rounded it to the precision of the data.
  - fi-easy: Annoin hyötysuhteen ilman yksikköä tai prosentteina. Pyöristin sen lähtötietojen tarkkuuden mukaan.
  - detail ennallaan: $\eta \approx 0{,}59$ eli noin $60\,\%$ (b-kohdan tuloksen mukaan)

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että lämpöä johtuu ja säteilee ympäristöön sitä enemmän, mitä suurempi veden ja ilman lämpötilaero on.
- en: Explains that the greater the temperature difference between the water and the air, the more heat is conducted and radiated to the surroundings.
- fi-easy: Selittää: mitä suurempi veden ja ilman lämpötilaero on, sitä enemmän lämpöä johtuu ja säteilee ympäristöön.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ympäristöön siirtyy lämpöä sitä enemmän, mitä suurempi veden ja ilman lämpötilaero on.
  - en: I wrote that the larger the temperature difference between the water and the air, the more heat is transferred to the surroundings.
  - fi-easy: Kirjoitin, että mitä suurempi veden ja ilman lämpötilaero on, sitä enemmän lämpöä siirtyy ympäristöön.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että veteen jäävä teho pienenee, joten lämpötila nousee yhä hitaammin.
- en: Concludes that the power left for the water decreases, so the temperature rises more and more slowly.
- fi-easy: Päättelee, että veteen jäävä teho pienenee. Siksi lämpötila nousee yhä hitaammin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että veteen jäävä teho pienenee, joten lämpötila nousee yhä hitaammin.
  - en: I wrote that the power that stays in the water decreases, so the temperature rises more and more slowly.
  - fi-easy: Kirjoitin, että veteen jäävä teho pienenee. Siksi lämpötila nousee yhä hitaammin.

**d3** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kulmakerroin hetkellä $50\,\text{min}$, noin $0{,}42\,\text{K/min}$.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope at $50\,\text{min}$, about $0.42\,\text{K/min}$.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kulmakerroin hetkellä $50\,\text{min}$, noin $0{,}42\,\text{K/min}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin kulmakertoimen hetkellä $50\,\text{min}$ näkyvästi kuvaajalta, tangentin tai apusuoran kahdesta kaukana toisistaan olevasta pisteestä.
  - en: I read the slope at $50\,\text{min}$ visibly from the graph, from two points far apart on a tangent or helper line.
  - fi-easy: Luin kuvaajasta kulmakertoimen hetkellä $50\,\text{min}$ niin, että lukeminen näkyy. Käytin kahta kaukana toisistaan olevaa tangentin tai apusuoran pistettä.
  - detail ennallaan: Kulmakerroin hetkellä $50\,\text{min}$, noin $0{,}42\,\text{K/min}$.

**d4** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee häviön auringosta saadun tehon ja veteen jäävän tehon erotuksena, noin $120\,\text{W}$.
- en: Calculates the loss as the difference between the power received from the Sun and the power left for the water, about $120\,\text{W}$.
- fi-easy: Laskee häviön erotuksena: auringosta saatu teho miinus veteen jäävä teho. Tulos on noin $120\,\text{W}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin häviön auringosta saadun tehon ja veteen jäävän tehon erotuksena ja sain noin $120\,\text{W}$.
  - en: I calculated the loss as the difference between the power received from the sun and the power that stays in the water, and got about $120\,\text{W}$.
  - fi-easy: Laskin häviön: auringosta saatu teho miinus veteen jäävä teho. Sain noin $120\,\text{W}$.

### Osa e (2 p; kohtia 2 → 2)

**e1** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Nimeää ensimmäisen mittauksen tai mallin oletuksen ja perustelee, kumpaan suuntaan se muuttaa tulosta.
- en: Names the first assumption of the measurement or the model and justifies in which direction it changes the result.
- fi-easy: Nimeää ensimmäisen oletuksen (mittauksen tai mallin) ja perustelee, mihin suuntaan se muuttaa tulosta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin mittauksen tai mallin oletuksen ja kirjoitin, kumpaan suuntaan se muuttaa tulosta ja miksi.
  - en: I named one assumption of the measurement or the model and wrote which way it shifts the result and why.
  - fi-easy: Nimesin yhden mittauksen tai mallin oletuksen. Kirjoitin, suurentaako vai pienentääkö se tulosta ja miksi.

**e2** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Nimeää toisen oletuksen ja perustelee, kumpaan suuntaan se muuttaa tulosta.
- en: Names the second assumption and justifies in which direction it changes the result.
- fi-easy: Nimeää toisen oletuksen ja perustelee, mihin suuntaan se muuttaa tulosta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin toisen oletuksen ja kirjoitin, kumpaan suuntaan se muuttaa tulosta ja miksi.
  - en: I named a second assumption and wrote which way it shifts the result and why.
  - fi-easy: Nimesin toisen oletuksen. Kirjoitin, suurentaako vai pienentääkö se tulosta ja miksi.


## fy3-s2 · Painekattila (FY3 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää kattilan kokonaispainetta $101\,\text{kPa} + 80\,\text{kPa} = 181\,\text{kPa}$ eikä pelkkää ylipainetta.
- en: Uses the total pressure in the cooker, $101\,\text{kPa} + 80\,\text{kPa} = 181\,\text{kPa}$, and not just the gauge pressure.
- fi-easy: Käyttää kattilan kokonaispainetta $101\,\text{kPa} + 80\,\text{kPa} = 181\,\text{kPa}$. Ei käytä pelkkää ylipainetta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin laskussa kattilan kokonaispainetta $101\,\text{kPa} + 80\,\text{kPa} = 181\,\text{kPa}$ enkä pelkkää ylipainetta.
  - en: I used the total pressure in the pot, $101\,\text{kPa} + 80\,\text{kPa} = 181\,\text{kPa}$, not just the gauge pressure.
  - fi-easy: Käytin kattilan kokonaispainetta $101\,\text{kPa} + 80\,\text{kPa} = 181\,\text{kPa}$. En käyttänyt pelkkää ylipainetta.

**a2** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Lukee kiehumislämpötilan taulukon kahden arvon välistä interpoloimalla tai taulukosta piirretyltä kuvaajalta.
- en: Reads the boiling temperature by interpolating between two values in the table or from a graph drawn from the table.
- fi-easy: Lukee kiehumislämpötilan interpoloimalla taulukon kahden arvon välistä. Voi myös lukea sen taulukosta piirretyltä kuvaajalta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin kiehumislämpötilan taulukon kahden arvon välistä interpoloimalla tai taulukosta piirtämältäni kuvaajalta.
  - en: I read the boiling temperature by interpolating between two table values or from a graph I drew from the table.
  - fi-easy: Luin kiehumislämpötilan taulukon kahden arvon väliltä tai taulukosta piirtämästäni kuvaajasta.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $T \approx 117\,{}^\circ\text{C}$

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Kytkee kiehumislämpötilan paineeseen: taulukon mukaan suuremmassa paineessa vesi kiehuu korkeammassa lämpötilassa.
- en: Links the boiling temperature to pressure: according to the table, at a higher pressure water boils at a higher temperature.
- fi-easy: Kytkee kiehumislämpötilan paineeseen. Taulukon mukaan vesi kiehuu sitä korkeammassa lämpötilassa, mitä suurempi paine on.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että taulukon mukaan suuremmassa paineessa vesi kiehuu korkeammassa lämpötilassa.
  - en: I wrote that, according to the table, water boils at a higher temperature when the pressure is higher.
  - fi-easy: Kirjoitin, että taulukon mukaan vesi kiehuu korkeammassa lämpötilassa, kun paine on suurempi.

**b2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, miksi paine vaikuttaa, esimerkiksi hiukkasmallilla: höyrykupla pysyy auki vain, jos sen höyryn paine on yhtä suuri kuin ympäröivä paine, ja höyryn paine kasvaa lämpötilan mukana.
- en: Explains why pressure matters, for example with the particle model: a vapour bubble stays open only if the pressure of its vapour is equal to the surrounding pressure, and the vapour pressure increases with temperature.
- fi-easy: Perustelee, miksi paine vaikuttaa, esimerkiksi hiukkasmallilla: höyrykupla pysyy auki vain, jos sen höyryn paine on yhtä suuri kuin ympäröivä paine. Höyryn paine kasvaa lämpötilan mukana.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin syyn, miksi paine vaikuttaa, esimerkiksi: höyrykupla pysyy auki vain, jos sen höyryn paine on ympäröivän paineen suuruinen, ja höyryn paine kasvaa lämpötilan mukana.
  - en: I wrote why the pressure matters, for example: a vapour bubble stays open only if its vapour pressure equals the surrounding pressure, and vapour pressure rises with temperature.
  - fi-easy: Kirjoitin, miksi paine vaikuttaa. Esimerkiksi: höyrykupla pysyy auki vain, jos höyryn paine on yhtä suuri kuin ympärillä oleva paine. Höyryn paine kasvaa lämpötilan noustessa.

**b3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Selittää nopeamman kypsymisen korkeammalla lämpötilalla: lämpö siirtyy ruoan sisään nopeammin ja kypsyminen etenee nopeammin.
- en: Explains the faster cooking by the higher temperature: heat moves into the food faster and the cooking proceeds faster.
- fi-easy: Selittää nopeamman kypsymisen korkeammalla lämpötilalla: lämpö siirtyy ruoan sisään nopeammin, ja kypsyminen etenee nopeammin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että ruoka kypsyy nopeammin, koska korkeammassa lämpötilassa lämpö siirtyy ruoan sisään nopeammin.
  - en: I wrote that the food cooks faster because at a higher temperature heat is transferred into it faster.
  - fi-easy: Kirjoitin, että ruoka kypsyy nopeammin, koska lämpö siirtyy ruoan sisään nopeammin korkeammassa lämpötilassa.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että paine ja lämpötila pysyvät vakioina ja perunat ovat jo kattilan lämpötilassa, joten kattilan sisältöön siirtyvä energia kuluu veden höyrystämiseen.
- en: Justifies that the pressure and temperature stay constant and the potatoes are already at the temperature of the cooker, so the energy transferred to the contents of the cooker is used to vaporise water.
- fi-easy: Perustelee: paine ja lämpötila pysyvät vakioina ja perunat ovat jo kattilan lämpötilassa. Siksi kattilan sisältöön siirtyvä energia kuluu kokonaan veden höyrystämiseen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että paine ja lämpötila pysyvät vakioina ja perunat ovat jo kattilan lämpötilassa, joten sisältöön siirtyvä energia höyrystää vettä.
  - en: I wrote that the pressure and temperature stay constant and the potatoes are already at the pot's temperature, so the energy transferred to the contents vaporises water.
  - fi-easy: Kirjoitin, että paine ja lämpötila eivät muutu ja perunat ovat jo yhtä kuumia kuin kattila. Siksi energia höyrystää vettä.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\eta P t = rm$ ratkaistuna $m = \dfrac{\eta P t}{r}$

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $0{,}80 \cdot 300\,\text{W} \cdot 1200\,\text{s} = 288\,\text{kJ}$

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $m \approx 0{,}13\,\text{kg}$

### Osa d (5 p; kohtia 5 → 5)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Paine laskee ulkoilman paineeseen, jolloin kiehumislämpötila laskee $100\,{}^\circ\text{C}$:seen.
- en: The pressure drops to the outside air pressure, so the boiling temperature drops to $100\,{}^\circ\text{C}$.
- fi-easy: Paine laskee ulkoilman paineeseen. Silloin kiehumislämpötila laskee $100\,{}^\circ\text{C}$:seen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että paine laskee ulkoilman paineeseen, jolloin kiehumislämpötila laskee $100\,{}^\circ\text{C}$:seen.
  - en: I wrote that the pressure drops to atmospheric pressure, so the boiling temperature drops to $100\,{}^\circ\text{C}$.
  - fi-easy: Kirjoitin, että paine laskee ulkoilman paineeksi. Silloin kiehumislämpötila laskee $100\,{}^\circ\text{C}$:seen.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Vesi on kiehumislämpötilaansa kuumempaa, joten se kiehuu rajusti, kunnes se on jäähtynyt $100\,{}^\circ\text{C}$:seen.
- en: The water is hotter than its boiling temperature, so it boils violently until it has cooled to $100\,{}^\circ\text{C}$.
- fi-easy: Vesi on kuumempaa kuin kiehumislämpötilansa. Siksi se kiehuu rajusti, kunnes se on jäähtynyt $100\,{}^\circ\text{C}$:seen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että vesi on nyt kiehumislämpötilaansa kuumempaa, joten se kiehuu rajusti, kunnes on jäähtynyt $100\,{}^\circ\text{C}$:seen.
  - en: I wrote that the water is now hotter than its boiling temperature, so it boils violently until it has cooled to $100\,{}^\circ\text{C}$.
  - fi-easy: Kirjoitin, että vesi on kiehumislämpötilaa kuumempaa. Siksi se kiehuu rajusti, kunnes se on jäähtynyt $100\,{}^\circ\text{C}$:seen.

**d3** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Energian säilyminen: veden jäähtyessä vapautuva lämpö höyrystää osan vedestä, $c m \Delta T = r m_\text{h}$.
- en: Conservation of energy: the heat released as the water cools vaporises part of the water, $c m \Delta T = r m_\text{v}$.
- fi-easy: Energian säilyminen: veden jäähtyessä vapautuva lämpö höyrystää osan vedestä, $c m \Delta T = r m_\text{h}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin energian säilymisen yhtälön $cm\Delta T = rm_\text{h}$: veden jäähtyessä vapautuva lämpö höyrystää osan vedestä.
  - en: I wrote the energy conservation equation $cm\Delta T = rm_\text{h}$: the heat released as the water cools vaporises part of it.
  - fi-easy: Kirjoitin yhtälön $cm\Delta T = rm_\text{h}$. Veden jäähtyessä vapautuva lämpö höyrystää osan vedestä.

**d4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\dfrac{m_\text{h}}{m} \approx 0{,}03$ eli noin $3\,\%$

**d5** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Nimeää vaaran (höyry ja roiskuva kiehuva vesi polttavat) tai laskun oletuksen (perunoiden ja kattilan lämpö jätetään pois).
- en: Names the danger (steam and splashing boiling water burn) or an assumption of the calculation (the heat of the potatoes and the cooker is left out).
- fi-easy: Nimeää vaaran (höyry ja roiskuva kiehuva vesi polttavat) tai laskun oletuksen (perunoiden ja kattilan lämpö jätetään pois).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Nimesin vaaran (höyry ja roiskuva kiehuva vesi polttavat) tai laskun oletuksen (perunoiden ja kattilan lämpö jätetään pois).
  - en: I named the hazard (steam and splashing boiling water burn) or an assumption of the calculation (the heat of the potatoes and pot is left out).
  - fi-easy: Nimesin vaaran (höyry ja roiskuva kuuma vesi polttavat) tai laskun oletuksen (perunoiden ja kattilan lämpö jätetään pois).


## fy3-s3 · Sukellus (FY3 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee mallin: kuplan ilmamäärä pysyy samana, ja kupla on ympäröivän veden lämpöinen, joten $\dfrac{pV}{T}$ pysyy vakiona.
- en: Justifies the model: the amount of air in the bubble stays the same, and the bubble is at the temperature of the surrounding water, so $\dfrac{pV}{T}$ stays constant.
- fi-easy: Perustelee mallin: kuplan ilmamäärä pysyy samana, ja kupla on saman lämpöinen kuin ympäröivä vesi. Siksi $\dfrac{pV}{T}$ pysyy vakiona.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että kuplan ilmamäärä pysyy samana ja kupla on veden lämpöinen, joten $\dfrac{pV}{T}$ pysyy vakiona.
  - en: I wrote that the amount of air in the bubble stays the same and the bubble is at the water's temperature, so $\dfrac{pV}{T}$ stays constant.
  - fi-easy: Kirjoitin, että kuplassa on koko ajan sama määrä ilmaa ja kupla on veden lämpöinen. Siksi $\dfrac{pV}{T}$ ei muutu.

**a2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee paineen syvyydessä: $p = p_0 + \rho g h \approx 248\,\text{kPa}$.
- en: Calculates the pressure at depth: $p = p_0 + \rho g h \approx 248\,\text{kPa}$.
- fi-easy: Laskee paineen syvyydessä: $p = p_0 + \rho g h \approx 248\,\text{kPa}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin paineen syvyydessä: $p = p_0 + \rho g h \approx 248\,\text{kPa}$.
  - en: I calculated the pressure at depth: $p = p_0 + \rho g h \approx 248\,\text{kPa}$.
  - fi-easy: Laskin paineen syvällä: $p = p_0 + \rho g h \approx 248\,\text{kPa}$.

**a3** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $V_2 = V_1 \cdot \dfrac{p_1}{p_2} \cdot \dfrac{T_2}{T_1}$ kelvinlämpötiloilla

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $V_2 \approx 10\,\text{cm}^3$

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Valitsee vakiolämpötilan ja perustelee sen: ilma on keuhkoissa ruumiinlämpöistä syvyydestä riippumatta.
- en: Chooses a constant temperature and justifies it: the air in the lungs is at body temperature regardless of depth.
- fi-easy: Valitsee vakiolämpötilan ja perustelee sen: keuhkoissa ilma on ruumiinlämpöistä syvyydestä riippumatta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin vakiolämpötilaa ja kirjoitin syyksi, että ilma on keuhkoissa ruumiinlämpöistä syvyydestä riippumatta.
  - en: I used a constant temperature and wrote that the air in the lungs is at body temperature at any depth.
  - fi-easy: Käytin vakiolämpötilaa. Kirjoitin syyn: keuhkoissa ilma on aina ruumiinlämpöistä, myös syvällä.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $V_2 = 6{,}0\,\textsf{l} \cdot \dfrac{248\,\text{kPa}}{101\,\text{kPa}} \approx 15\,\textsf{l}$

**b3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Selittää vaaran: keuhkot eivät voi laajeta näin paljon, joten ilma vahingoittaa niitä; noustessa hengitetään normaalisti eikä hengitystä koskaan pidätetä, jolloin laajeneva ilma pääsee ulos keuhkoista.
- en: Explains the danger: the lungs cannot expand this much, so the air damages them; while rising you breathe normally and never hold your breath, so that the expanding air can escape from the lungs.
- fi-easy: Selittää vaaran: keuhkot eivät voi laajeta näin paljon, joten ilma vahingoittaa niitä. Noustessa hengitetään normaalisti, eikä hengitystä koskaan pidätetä. Silloin laajeneva ilma pääsee ulos keuhkoista.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että keuhkot eivät voi laajeta näin paljon ja ilma vahingoittaa niitä, joten noustessa hengitetään koko ajan normaalisti eikä hengitystä pidätetä.
  - en: I wrote that the lungs cannot expand this much and the air damages them, so on the way up you breathe normally and never hold your breath.
  - fi-easy: Kirjoitin, että keuhkot eivät voi laajentua näin paljon ja ilma vahingoittaa niitä. Siksi noustessa hengitetään normaalisti eikä hengitystä pidätetä.

### Osa c (5 p; kohtia 5 → 5)

**c1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää annettua oletusta: kun lämpötila on sama, ilmamäärä on verrannollinen paineen ja tilavuuden tuloon (Boylen laki).
- en: Uses the given assumption: when the temperature is the same, the amount of air is proportional to the product of pressure and volume (Boyle's law).
- fi-easy: Käyttää annettua oletusta: kun lämpötila on sama, ilmamäärä on verrannollinen paineen ja tilavuuden tuloon (Boylen laki).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että samassa lämpötilassa ilmamäärä on verrannollinen paineen ja tilavuuden tuloon (Boylen laki).
  - en: I wrote that at the same temperature the amount of air is proportional to the product of pressure and volume (Boyle's law).
  - fi-easy: Kirjoitin, että kun lämpötila on sama, ilmamäärä on verrannollinen paineen ja tilavuuden tuloon (Boylen laki).

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää kokonaispaineita tai perustelee, miksi ylipaineiden erotus $150\,\text{bar}$ on sama kuin kokonaispaineiden erotus.
- en: Uses total pressures or justifies why the difference of the gauge pressures, $150\,\text{bar}$, is the same as the difference of the total pressures.
- fi-easy: Käyttää kokonaispaineita tai perustelee, miksi ylipaineiden erotus $150\,\text{bar}$ on sama kuin kokonaispaineiden erotus.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Käytin kokonaispaineita tai kirjoitin, miksi ylipaineiden erotus $150\,\text{bar}$ on sama kuin kokonaispaineiden erotus.
  - en: I used total pressures, or wrote why the difference of the gauge pressures, $150\,\text{bar}$, equals the difference of the total pressures.
  - fi-easy: Käytin kokonaispaineita tai kirjoitin, miksi ylipaineiden erotus $150\,\text{bar}$ on sama kuin kokonaispaineiden erotus.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee käytettävän ilman tilavuuden syvyyden paineessa, noin $725\,\textsf{l}$.
- en: Calculates the volume of usable air at the pressure of the depth, about $725\,\textsf{l}$.
- fi-easy: Laskee käytettävän ilman tilavuuden syvyyden paineessa. Tulos on noin $725\,\textsf{l}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin käytettävän ilman tilavuuden syvyyden paineessa ja sain noin $725\,\textsf{l}$.
  - en: I calculated the volume of usable air at the pressure of that depth and got about $725\,\textsf{l}$.
  - fi-easy: Laskin, kuinka paljon ilmaa on käytettävissä syvyyden paineessa. Sain noin $725\,\textsf{l}$.

**c4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi: pinnalla sama ilma riittäisi noin $2{,}5$ kertaa pidempään, koska syvyydessä paine on noin $2{,}5$-kertainen.

**c5** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $t \approx 36\,\text{min}$

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ensimmäinen oletus ja sen vaikutuksen suunta.

**d2** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Toinen oletus ja sen vaikutuksen suunta.

**d3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Laskettu aika on suuntaa antava arvio, ja suunnitelmaan jätetään varaa.


## fy3-k2 · Ilmapatsas lasiputkessa (FY3 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Vaaka-akseli ulottuu vähintään lämpötilaan $-300\,{}^\circ\text{C}$, ja pystyakseli alkaa nollasta.

**a2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a3** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Suora kulkee pisteiden joukon keskeltä koko mittausalueella.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: The line passes through the middle of the set of points over the whole measuring range.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Suora kulkee pisteiden joukon keskeltä koko mittausalueella.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: Pisteisiin on sovitettu yksi suora viivaimella.)*
  - en: *(detail: One straight line is fitted to the points with a ruler.)*
  - fi-easy: *(detail: Pisteisiin on sovitettu yksi suora viivaimella.)*
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin suoran niin, että se kulkee pisteiden joukon keskeltä koko mittausalueella.
  - en: I drew the line so that it runs through the middle of the points over the whole measurement range.
  - fi-easy: Piirsin suoran niin, että se kulkee pisteiden keskeltä koko mittausalueella.

**a4** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Suora on jatkettu näkyvästi mittausalueen ulkopuolelle pituuteen nolla asti.
- en: The line has been extended visibly outside the measuring range to zero length.
- fi-easy: Suora on jatkettu näkyvästi mittausalueen ulkopuolelle pituuteen nolla asti.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Jatkoin suoraa näkyvästi mittausalueen ulkopuolelle pituuteen nolla asti.
  - en: I visibly extended the line beyond the measurement range down to zero length.
  - fi-easy: Jatkoin suoraa näkyvästi mittausalueen ulkopuolelle pituuteen nolla asti.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, tai suoran ja vaaka-akselin leikkauskohta luetaan jatketulta suoralta.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope is read from the line from two points far apart, or the intersection of the line and the horizontal axis is read from the extended line.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kulmakerroin luetaan suoralta kahdesta pisteestä, jotka ovat kaukana toisistaan. Vaihtoehtoisesti suoran ja vaaka-akselin leikkauskohta luetaan jatketulta suoralta.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin suoralta kulmakertoimen kahdesta kaukana olevasta pisteestä tai suoran ja vaaka-akselin leikkauskohdan jatketulta suoralta.
  - en: I read the slope from two points far apart on the line, or the intercept with the horizontal axis from the extended line.
  - fi-easy: Luin suoralta kulmakertoimen kahdesta kaukana olevasta pisteestä tai vaaka-akselin leikkauskohdan jatketulta suoralta.
  - detail ennallaan: Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, tai suoran ja vaaka-akselin leikkauskohta luetaan jatketulta suoralta.

**b2** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää ehtoa, että absoluuttisessa nollapisteessä ilmapatsaan pituus olisi nolla: $\theta_0 = -\tfrac{L(0)}{k}$.
- en: Uses the condition that at absolute zero the length of the air column would be zero: $\theta_0 = -\tfrac{L(0)}{k}$.
- fi-easy: Käyttää ehtoa, että absoluuttisessa nollapisteessä ilmapatsaan pituus olisi nolla: $\theta_0 = -\tfrac{L(0)}{k}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin ehtoa, että absoluuttisessa nollapisteessä ilmapatsaan pituus olisi nolla: $\theta_0 = -\tfrac{L(0)}{k}$.
  - en: I used the condition that at absolute zero the length of the air column would be zero: $\theta_0 = -\tfrac{L(0)}{k}$.
  - fi-easy: Käytin ehtoa, että absoluuttisessa nollapisteessä ilmapatsaan pituus olisi nolla: $\theta_0 = -\tfrac{L(0)}{k}$.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\theta_0 \approx -270\,{}^\circ\text{C}$, kahdella tai kolmella merkitsevällä numerolla.

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että tulppa liikkuu vapaasti, joten ilman paine pysyy vakiona (ulkoilman paine ja tulpan pieni lisäpaine).
- en: States that the plug moves freely, so the pressure of the air stays constant (the pressure of the outside air and the small extra pressure of the plug).
- fi-easy: Toteaa, että tulppa liikkuu vapaasti, joten ilman paine pysyy vakiona. Paine on ulkoilman paine ja tulpan pieni lisäpaine.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että tulppa liikkuu vapaasti, joten ilman paine pysyy vakiona (ulkoilman paine ja tulpan pieni lisäpaine).
  - en: I wrote that the plug moves freely, so the air pressure stays constant (atmospheric pressure plus the small pressure from the plug).
  - fi-easy: Kirjoitin, että tulppa liikkuu vapaasti. Siksi ilman paine ei muutu (ulkoilman paine ja tulpan pieni lisäpaine).

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Putken poikkipinta-ala on vakio, joten tilavuus $V = AL$ on verrannollinen pituuteen, ja vakiopaineessa ideaalikaasun tilavuus on verrannollinen absoluuttiseen lämpötilaan.
- en: The cross-sectional area of the tube is constant, so the volume $V = AL$ is proportional to the length, and at constant pressure the volume of an ideal gas is proportional to the absolute temperature.
- fi-easy: Putken poikkipinta-ala on vakio, joten tilavuus $V = AL$ on verrannollinen pituuteen. Vakiopaineessa ideaalikaasun tilavuus on verrannollinen absoluuttiseen lämpötilaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että vakiopoikkipinnan vuoksi $V = AL$ on verrannollinen pituuteen ja että vakiopaineessa ideaalikaasun tilavuus on verrannollinen absoluuttiseen lämpötilaan.
  - en: I wrote that with a constant cross-section $V = AL$ is proportional to the length, and that at constant pressure an ideal gas's volume is proportional to absolute temperature.
  - fi-easy: Kirjoitin, että putken poikkipinta-ala on sama, joten $V = AL$ on verrannollinen pituuteen. Vakiopaineessa ideaalikaasun tilavuus on verrannollinen absoluuttiseen lämpötilaan.

**c3** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Jatkaminen olettaa, että ilma käyttäytyy ideaalikaasun tavoin myös kaukana mittausalueen ulkopuolella. Todellisuudessa ilma nesteytyy ennen kuin tilavuus pienenisi nollaan.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että suoran kulmakerroin ei muutu mutta pituus lämpötilassa $0\,{}^\circ\text{C}$ kasvaa $2{,}0\,\text{mm}$.
- en: States that the slope of the line does not change but the length at $0\,{}^\circ\text{C}$ increases by $2.0\,\text{mm}$.
- fi-easy: Toteaa, että suoran kulmakerroin ei muutu, mutta pituus lämpötilassa $0\,{}^\circ\text{C}$ kasvaa $2{,}0\,\text{mm}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Kirjoitin, että suoran kulmakerroin ei muutu mutta pituus lämpötilassa $0\,{}^\circ\text{C}$ kasvaa $2{,}0\,\text{mm}$.
  - en: I wrote that the slope of the line does not change but the length at $0\,{}^\circ\text{C}$ increases by $2.0\,\text{mm}$.
  - fi-easy: Kirjoitin, että suoran kulmakerroin ei muutu. Pituus lämpötilassa $0\,{}^\circ\text{C}$ kasvaa $2{,}0\,\text{mm}$.

**d2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\theta_0 = -\tfrac{60{,}0\,\text{mm}}{0{,}2125\,\text{mm}/{}^\circ\text{C}} \approx -282\,{}^\circ\text{C}$.

**d3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Nimeää virheen systemaattiseksi ja toteaa, että jo $2\,\text{mm}$:n siirtymä muuttaa tulosta noin $10\,{}^\circ\text{C}$, koska suora jatketaan kauas mittausalueen ulkopuolelle.
- en: Names the error as systematic and states that a shift of just $2\,\text{mm}$ changes the result by about $10\,{}^\circ\text{C}$, because the line is extended far outside the measuring range.
- fi-easy: Nimeää virheen systemaattiseksi (se siirtää kaikkia lukemia samaan suuntaan). Toteaa, että jo $2\,\text{mm}$:n siirtymä muuttaa tulosta noin $10\,{}^\circ\text{C}$, koska suora jatketaan kauas mittausalueen ulkopuolelle.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että virhe on systemaattinen ja että jo $2\,\text{mm}$:n siirtymä muuttaa tulosta noin $9\,{}^\circ\text{C}$, koska suora jatketaan kauas mittausalueen ulkopuolelle.
  - en: I wrote that the error is systematic and that a shift of just $2\,\text{mm}$ changes the result by about $9\,{}^\circ\text{C}$ because the line is extended far beyond the measuring range.
  - fi-easy: Kirjoitin, että virhe on systemaattinen. Jo $2\,\text{mm}$:n siirtymä muuttaa tulosta noin $9\,{}^\circ\text{C}$, koska suora jatketaan kauas mittausalueen ulkopuolelle.
  - uusi detail:
    - fi: Pyöristettynä noin $10\,{}^\circ\text{C}$ hyväksytään.
    - en: A rounded value of about $10\,{}^\circ\text{C}$ is accepted.
    - fi-easy: Myös pyöristetty arvo, noin $10\,{}^\circ\text{C}$, hyväksytään.


## fy3-k3 · Mäntä ja punnus (FY3 esimerkkikoe)

### Osa a (5 p; kohtia 3 → 5)

**a1** · nyt 2 p, oma teksti (math) → 2 rastia à 1 p

Nykyinen:
- fi: Laskee painon $G = mg$ ja sen aiheuttaman paineen $\tfrac{G}{A} \approx 29{,}4\,\text{kPa}$, ja lisää siihen ulkoilman paineen.
- en: Calculates the weight $G = mg$ and the pressure it causes, $\tfrac{G}{A} \approx 29.4\,\text{kPa}$, and adds the pressure of the outside air to it.
- fi-easy: Laskee painon $G = mg$ ja sen aiheuttaman paineen $\tfrac{G}{A} \approx 29{,}4\,\text{kPa}$. Lisää siihen ulkoilman paineen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin männän ja punnuksen painon $G = mg$ ja sen aiheuttaman paineen $\tfrac{G}{A} \approx 29{,}4\,\text{kPa}$.
  - en: I calculated the weight $G = mg$ of the piston and weight, and the pressure it causes, $\tfrac{G}{A} \approx 29.4\,\text{kPa}$.
  - fi-easy: Laskin männän ja punnuksen painon $G = mg$. Laskin sen aiheuttaman paineen $\tfrac{G}{A} \approx 29{,}4\,\text{kPa}$.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Lisäsin tähän paineeseen ulkoilman paineen.
  - en: I added the atmospheric pressure to this pressure.
  - fi-easy: Lisäsin tähän paineeseen ulkoilman paineen.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $pV = nRT$ ratkaistuna muotoon $n = \tfrac{pV}{RT}$, kun $V = Ah$.

**a3** · nyt 2 p, avain `units_precision` → 2 rastia à 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $40{,}0\,\text{cm}^2 = 4{,}00 \cdot 10^{-3}\,\text{m}^2$ ja $T$ kelvineinä; $p \approx 130\,\text{kPa}$ ja $n \approx 0{,}0535\,\text{mol}$.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $40.0\,\text{cm}^2 = 4.00 \cdot 10^{-3}\,\text{m}^2$ and $T$ in kelvins; $p \approx 130\,\text{kPa}$ and $n \approx 0.0535\,\text{mol}$.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $40{,}0\,\text{cm}^2 = 4{,}00 \cdot 10^{-3}\,\text{m}^2$ ja $T$ on kelvineinä. Tulokset ovat $p \approx 130\,\text{kPa}$ ja $n \approx 0{,}0535\,\text{mol}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Muunsin pinta-alan neliömetreiksi ($40{,}0\,\text{cm}^2 = 4{,}00 \cdot 10^{-3}\,\text{m}^2$) ja lämpötilan kelvineiksi.
  - en: I converted the area to square metres ($40.0\,\text{cm}^2 = 4.00 \cdot 10^{-3}\,\text{m}^2$) and the temperature to kelvins.
  - fi-easy: Muunsin pinta-alan neliömetreiksi ($40{,}0\,\text{cm}^2 = 4{,}00 \cdot 10^{-3}\,\text{m}^2$) ja lämpötilan kelvineiksi.
- ☐ rasti 2 (avain `units_precision`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: $p \approx 130\,\text{kPa}$ ja $n \approx 0{,}0535\,\text{mol}$.)*
  - en: *(detail: $p \approx 130\,\text{kPa}$ and $n \approx 0.0535\,\text{mol}$.)*
  - fi-easy: *(detail: $p \approx 130\,\text{kPa}$ ja $n \approx 0{,}0535\,\text{mol}$.)*

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että paine pysyy vakiona, koska männän ja punnuksen paino ja ulkoilman paine eivät muutu.
- en: States that the pressure stays constant, because the weight of the piston and the mass and the pressure of the outside air do not change.
- fi-easy: Toteaa, että paine pysyy vakiona, koska männän ja punnuksen paino ja ulkoilman paine eivät muutu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että paine pysyy vakiona, koska männän ja punnuksen paino ja ulkoilman paine eivät muutu.
  - en: I wrote that the pressure stays constant because the weight of the piston and weight and the atmospheric pressure do not change.
  - fi-easy: Kirjoitin, että paine ei muutu, koska männän ja punnuksen paino ja ulkoilman paine eivät muutu.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\tfrac{V_1}{T_1} = \tfrac{V_2}{T_2}$ ja $V = Ah$, joten $h_2 = h_1 \cdot \tfrac{T_2}{T_1}$.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Lämpötilat kelvineinä; $h_2 \approx 30{,}1\,\text{cm}$.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Mäntä nousee noin $5{,}1\,\text{cm}$.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $W = Fs$, kun $F = pA$ ja $s = \Delta h$, eli $W = p\,\Delta V$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $W \approx 27\,\text{J}$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\Delta U = Q - W$, kun $W$ on ilman tekemä työ.

**d2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\Delta U \approx 66\,\text{J}$.

**d3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että osa saadusta energiasta siirtyi työnä ympäristöön: ilma nosti mäntää ja punnusta ja työnsi ulkoilmaa, ja vain loput kasvatti ilman sisäenergiaa ja lämpötilaa.
- en: Explains that part of the energy received was transferred to the surroundings as work: the air lifted the piston and the mass and pushed the outside air, and only the rest increased the internal energy and the temperature of the air.
- fi-easy: Selittää, että osa saadusta energiasta siirtyi työnä ympäristöön. Ilma nosti mäntää ja punnusta ja työnsi ulkoilmaa. Vain loppu energiasta kasvatti ilman sisäenergiaa ja lämpötilaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että osa lämmöstä siirtyi työnä ympäristöön (mäntä, punnus ja ulkoilma), ja vain loput kasvatti ilman sisäenergiaa ja lämpötilaa.
  - en: I wrote that part of the heat was transferred to the surroundings as work (piston, weight, outside air), and only the rest increased the air's internal energy and temperature.
  - fi-easy: Kirjoitin, että osa lämmöstä siirtyi työnä ympäristöön: ilma nosti mäntää ja punnusta ja työnsi ulkoilmaa. Vain loput kasvatti ilman sisäenergiaa ja lämpötilaa.


## fy3-k4 · Lumesta juomavettä (FY3 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · nyt 2 p, oma teksti (transfer) → 2 rastia à 1 p

Nykyinen:
- fi: Tunnistaa kolme vaihetta: lumi lämpenee $0\,{}^\circ\text{C}$:een, lumi sulaa ja vesi lämpenee $100\,{}^\circ\text{C}$:een.
- en: Identifies three stages: the snow warms to $0\,{}^\circ\text{C}$, the snow melts and the water warms to $100\,{}^\circ\text{C}$.
- fi-easy: Tunnistaa kolme vaihetta: lumi lämpenee $0\,{}^\circ\text{C}$:een, lumi sulaa ja vesi lämpenee $100\,{}^\circ\text{C}$:een.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Otin laskuun kaksi lämpenemistä: lumi lämpenee $0\,{}^\circ\text{C}$:een ja sulamisvesi $100\,{}^\circ\text{C}$:een.
  - en: I included two warming stages: the snow warming to $0\,{}^\circ\text{C}$ and the meltwater warming to $100\,{}^\circ\text{C}$.
  - fi-easy: Otin laskuun kaksi lämpenemistä: lumi lämpenee $0\,{}^\circ\text{C}$:een ja sulamisvesi $100\,{}^\circ\text{C}$:een.
- ☐ rasti 2 (oma teksti, tag `transfer`)
  - fi: Otin laskuun lisäksi sulamisen omana vaiheenaan, jossa lämpötila ei muutu.
  - en: I also included melting as a stage of its own, during which the temperature does not change.
  - fi-easy: Otin laskuun myös sulamisen omana vaiheena. Sulamisen aikana lämpötila ei muutu.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q = c_\text{j}m\,\Delta T_1 + sm + c_\text{v}m\,\Delta T_2$.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $20\,\text{kJ} + 400\,\text{kJ} + 503\,\text{kJ}$.

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q \approx 922\,\text{kJ}$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\eta = \tfrac{Q}{E}$, kun $E = mH$ on palaneen kaasun energia.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kaasua paloi $42\,\text{g}$, ja sen energia on $E \approx 1{,}93\,\text{MJ}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\eta \approx 48\,\%$.

**b4** · nyt 1 p, avain `reasonableness` → 1 rasti 1 p

Nykyinen:
- fi: Tuloksen järkevyys on arvioitu. *(detail: Loput energiasta lämmitti kattilaa ja ympäröivää ilmaa; pakkasessa ja tuulessa häviöt ovat suuria.)*
- en: The reasonableness of the result has been assessed. *(detail: The rest of the energy heated the pot and the surrounding air; in frost and wind the losses are large.)*
- fi-easy: Tuloksen järkevyys on arvioitu. *(detail: Loput energiasta lämmitti kattilaa ja ympäröivää ilmaa. Pakkasessa ja tuulessa häviöt ovat suuria.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, mihin loppuosa energiasta meni, esimerkiksi kattilan ja ilman lämmittämiseen.
  - en: I wrote where the rest of the energy went, for example into warming the pot and the air.
  - fi-easy: Kirjoitin, mihin loput energiasta meni, esimerkiksi kattilan ja ilman lämmittämiseen.
  - detail ennallaan: Loput energiasta lämmitti kattilaa ja ympäröivää ilmaa; pakkasessa ja tuulessa häviöt ovat suuria.

### Osa c (3 p; kohtia 2 → 3)

**c1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Palaneen kaasun massan epävarmuus on kahden lukeman epävarmuuksien summa $2\,\text{g}$, joten massa on $40$–$44\,\text{g}$ ja hyötysuhde noin $46$–$50\,\%$.)*
- en: The uncertainty of the measurement has been estimated. *(detail: The uncertainty of the mass of the gas that burned is the sum of the uncertainties of the two readings, $2\,\text{g}$, so the mass is $40$–$44\,\text{g}$ and the efficiency about $46$–$50\,\%$.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Palaneen kaasun massan epävarmuus on kahden lukeman epävarmuuksien summa $2\,\text{g}$. Siksi massa on $40$–$44\,\text{g}$ ja hyötysuhde noin $46$–$50\,\%$.)*

Ehdotus:
- ☐ rasti 1 (avain `uncertainty`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: Palaneen kaasun massan epävarmuus on kahden lukeman epävarmuuksien summa $2\,\text{g}$, joten massa on $40$–$44\,\text{g}$.)*
  - en: *(detail: The uncertainty of the burnt gas's mass is the sum of the two reading uncertainties, $2\,\text{g}$, so the mass is $40$–$44\,\text{g}$.)*
  - fi-easy: *(detail: Palaneen kaasun massan epävarmuus on kahden lukeman epävarmuuksien summa $2\,\text{g}$, joten massa on $40$–$44\,\text{g}$.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Laskin hyötysuhteen pienimmällä ja suurimmalla massalla ja sain noin $46$–$50\,\%$.
  - en: I calculated the efficiency with the smallest and largest mass and got about $46$–$50\,\%$.
  - fi-easy: Laskin hyötysuhteen pienimmällä ja suurimmalla massalla. Sain noin $46$–$50\,\%$.

**c2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Ilmoittaa tuloksen muodossa $\eta \approx (48 \pm 2)\,\%$.
- en: Gives the result in the form $\eta \approx (48 \pm 2)\,\%$.
- fi-easy: Ilmoittaa tuloksen muodossa $\eta \approx (48 \pm 2)\,\%$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Annoin tuloksen muodossa $\eta \approx (48 \pm 2)\,\%$.
  - en: I gave the result as $\eta \approx (48 \pm 2)\,\%$.
  - fi-easy: Annoin tuloksen muodossa $\eta \approx (48 \pm 2)\,\%$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Elimistö joutuu antamaan energian, joka lämmittää lumen, sulattaa sen ja lämmittää veden ruumiinlämpöön.
- en: The body has to give the energy that warms the snow, melts it and warms the water to body temperature.
- fi-easy: Elimistön pitää antaa energiaa, joka lämmittää lumen, sulattaa sen ja lämmittää veden ruumiinlämpöön.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että elimistö antaa energian, jolla lumi lämpenee ja sulaa ja vesi lämpenee ruumiinlämpöön.
  - en: I wrote that the body supplies the energy that warms and melts the snow and warms the water to body temperature.
  - fi-easy: Kirjoitin, että keho antaa energian: lumi lämpenee ja sulaa, ja vesi lämpenee ruumiinlämpöiseksi.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Sulaminen vaatii näistä eniten energiaa, vaikka lumen lämpötila ei sen aikana muutu.
- en: Melting requires the most energy of these, although the temperature of the snow does not change during it.
- fi-easy: Sulaminen vaatii näistä vaiheista eniten energiaa, vaikka lumen lämpötila ei muutu sulamisen aikana.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että sulaminen vaatii näistä vaiheista eniten energiaa, vaikka lumen lämpötila ei sen aikana muutu.
  - en: I wrote that melting takes the most energy of these stages even though the snow's temperature does not change during it.
  - fi-easy: Kirjoitin, että sulaminen vaatii eniten energiaa, vaikka lumen lämpötila ei silloin muutu.

**d3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Arvioi energian: noin $250\,\text{kJ}$, ja toteaa, että keho jäähtyy ja kuluttaa energiaa, jota se tarvitsee pakkasessa lämpimänä pysymiseen.
- en: Estimates the energy: about $250\,\text{kJ}$, and states that the body cools and uses energy that it needs to stay warm in the frost.
- fi-easy: Arvioi energian noin $250\,\text{kJ}$. Toteaa, että keho jäähtyy ja kuluttaa energiaa, jota se tarvitsee pakkasessa lämpimänä pysymiseen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Sain energiaksi noin $250\,\text{kJ}$ ja kirjoitin, että keho jäähtyy ja kuluttaa energiaa, jota se tarvitsee pakkasessa lämpimänä pysymiseen.
  - en: I got about $250\,\text{kJ}$ and wrote that the body cools and uses energy it needs to stay warm in the frost.
  - fi-easy: Sain energiaksi noin $250\,\text{kJ}$. Kirjoitin, että keho jäähtyy ja kuluttaa energiaa, jota se tarvitsee pakkasessa.


## fy3-k5 · Kaukolämpöputki (FY3 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\Delta l = \alpha l_0 \Delta T$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\Delta T = 105\,\text{K}$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\Delta l \approx 0{,}15\,\text{m} = 15\,\text{cm}$.

**a4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Suhteellinen muutos on noin $0{,}1\,\%$, mikä on metallille tavallinen.

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Putki pitenee lämmetessä ja lyhenee jäähtyessä, esimerkiksi kun veden lämpötila vaihtelee vuodenaikojen mukaan.
- en: The pipe becomes longer when it warms and shorter when it cools, for example when the temperature of the water varies with the seasons.
- fi-easy: Putki pitenee, kun se lämpenee, ja lyhenee, kun se jäähtyy. Näin käy esimerkiksi silloin, kun veden lämpötila vaihtelee vuodenaikojen mukaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että putki pitenee lämmetessä ja lyhenee jäähtyessä, esimerkiksi veden lämpötilan vaihdellessa vuodenaikojen mukaan.
  - en: I wrote that the pipe lengthens when it warms and shortens when it cools, for example as the water temperature changes with the seasons.
  - fi-easy: Kirjoitin, että putki pitenee, kun se lämpenee, ja lyhenee, kun se jäähtyy.

**b2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Mutka joustaa, joten pituuden muutos ei siirry putken kiinnityksiin.
- en: The bend is flexible, so the change in length is not transferred to the supports of the pipe.
- fi-easy: Mutka joustaa, joten pituuden muutos ei siirry putken kiinnityksiin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että mutka joustaa, joten pituuden muutos ei siirry putken kiinnityksiin.
  - en: I wrote that the bend flexes, so the change in length is not passed to the pipe's supports.
  - fi-easy: Kirjoitin, että mutka joustaa. Siksi pituuden muutos ei mene putken kiinnityksiin.

**b3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Jos putki olisi kiinnitetty jäykästi suoraksi, lämpölaajeneminen synnyttäisi suuret voimat, jotka voisivat taivuttaa putken tai rikkoa sen kiinnitykset tai liitokset.
- en: If the pipe were fixed rigidly straight, thermal expansion would create large forces that could bend the pipe or break its supports or joints.
- fi-easy: Jos putki olisi kiinnitetty jäykästi suoraksi, lämpölaajeneminen synnyttäisi suuret voimat. Ne voisivat taivuttaa putken tai rikkoa sen kiinnitykset tai liitokset.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että jäykästi suorana kiinnitetyssä putkessa lämpölaajeneminen synnyttäisi suuret voimat, jotka voisivat taivuttaa putken tai rikkoa kiinnitykset tai liitokset.
  - en: I wrote that in a rigidly fixed straight pipe, thermal expansion would create large forces that could bend the pipe or break its supports or joints.
  - fi-easy: Kirjoitin, että jos putki olisi kiinni suorana, lämpölaajeneminen aiheuttaisi suuria voimia. Ne voisivat taivuttaa putken tai rikkoa kiinnitykset tai liitokset.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että paine pienenee ylöspäin mentäessä hydrostaattisen paineen verran: $p = p_1 - \rho g h$.
- en: States that the pressure decreases going upwards by the hydrostatic pressure: $p = p_1 - \rho g h$.
- fi-easy: Toteaa, että paine pienenee ylöspäin mentäessä hydrostaattisen paineen verran: $p = p_1 - \rho g h$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että paine pienenee ylöspäin mentäessä hydrostaattisen paineen verran: $p = p_1 - \rho g h$.
  - en: I wrote that going up the pressure decreases by the hydrostatic pressure: $p = p_1 - \rho g h$.
  - fi-easy: Kirjoitin, että ylös mentäessä paine pienenee: $p = p_1 - \rho g h$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\rho g h \approx 325\,\text{kPa}$.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $p \approx 325\,\text{kPa}$.

**c4** · nyt 1 p, avain `reasonableness` → 1 rasti 1 p

Nykyinen:
- fi: Tuloksen järkevyys on arvioitu. *(detail: Paine on yhä selvästi suurempi kuin $169\,\text{kPa}$, joten vesi ei kiehu.)*
- en: The reasonableness of the result has been assessed. *(detail: The pressure is still clearly greater than $169\,\text{kPa}$, so the water does not boil.)*
- fi-easy: Tuloksen järkevyys on arvioitu. *(detail: Paine on yhä selvästi suurempi kuin $169\,\text{kPa}$, joten vesi ei kiehu.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Vertasin painetta arvoon $169\,\text{kPa}$ ja kirjoitin, että vesi ei kiehu.
  - en: I compared the pressure with $169\,\text{kPa}$ and wrote that the water does not boil.
  - fi-easy: Vertasin painetta arvoon $169\,\text{kPa}$. Kirjoitin, että vesi ei kiehu.
  - detail ennallaan: Paine on yhä selvästi suurempi kuin $169\,\text{kPa}$, joten vesi ei kiehu.

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $p_1 - \rho g h = 169\,\text{kPa}$, joten $h = \tfrac{p_1 - 169\,\text{kPa}}{\rho g}$.

**d2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $h \approx 51{,}8\,\text{m}$, enintään noin $51\,\text{m}$.

**d4** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Virtaus menettää painetta putken kitkaan, joten paine on mäellä vielä pienempi ja todellinen raja on matalampi; siksi verkossa pidetään varmuusmarginaali.


## fy3-k6 · Jään sulamislämpö (FY3 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Alussa vastuksen antama energia kuluu jään sulamiseen, ja jään ja veden seos pysyy sulamispisteessä.
- en: At first the energy given by the heating element is used in melting the ice, and the mixture of ice and water stays at the melting point.
- fi-easy: Alussa vastuksen antama energia kuluu jään sulamiseen, ja jään ja veden seos pysyy sulamispisteessä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että alussa vastuksen antama energia sulattaa jäätä ja että jään ja veden seos pysyy sulamispisteessä.
  - en: I wrote that at first the energy from the resistor melts ice and that the ice–water mixture stays at the melting point.
  - fi-easy: Kirjoitin, että alussa vastuksen energia sulattaa jäätä. Jään ja veden seos pysyy sulamispisteessä.

**a2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Sulamisessa energia kasvattaa molekyylien välistä vuorovaikutusenergiaa irrottamalla molekyylejä jään säännöllisestä rakenteesta; lämpötila, joka kuvaa hiukkasten keskimääräistä liike-energiaa, ei muutu.
- en: In melting, the energy increases the interaction energy between the molecules by detaching molecules from the regular structure of the ice; the temperature, which describes the mean kinetic energy of the particles, does not change.
- fi-easy: Sulamisessa energia kasvattaa molekyylien välistä vuorovaikutusenergiaa, koska molekyylejä irtoaa jään säännöllisestä rakenteesta. Lämpötila kuvaa hiukkasten keskimääräistä liike-energiaa, eikä se muutu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että sulaessa energia irrottaa molekyylejä jään rakenteesta, joten niiden vuorovaikutusenergia kasvaa mutta keskimääräinen liike-energia ja siksi lämpötila eivät muutu.
  - en: I wrote that in melting the energy frees molecules from the ice structure, so their interaction energy grows but their mean kinetic energy, and so temperature, does not.
  - fi-easy: Kirjoitin, että sulaessa energia irrottaa molekyylejä jään rakenteesta. Vuorovaikutusenergia kasvaa, mutta molekyylien keskimääräinen liike-energia ja lämpötila eivät muutu.

**a3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Kun kaikki jää on sulanut, energia lämmittää vettä, ja lämpötila alkaa nousta.
- en: When all the ice has melted, the energy warms the water, and the temperature starts to rise.
- fi-easy: Kun kaikki jää on sulanut, energia lämmittää vettä, ja lämpötila alkaa nousta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että kun kaikki jää on sulanut, energia lämmittää vettä ja lämpötila alkaa nousta.
  - en: I wrote that once all the ice has melted, the energy warms the water and the temperature starts to rise.
  - fi-easy: Kirjoitin, että kun kaikki jää on sulanut, energia lämmittää vettä. Silloin lämpötila alkaa nousta.

### Osa b (5 p; kohtia 4 → 5)

**b1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**b2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**b3** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Alun pisteisiin ($0$–$6\,\text{min}$) on sovitettu vaakasuora suora ja pelkän veden lämpenemisen pisteisiin ($8$–$13$ tai $9$–$13\,\text{min}$) nouseva suora; siirtymävaiheen piste $7\,\text{min}$ ei kuulu kumpaankaan.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A horizontal line has been fitted to the first points ($0$–$6\,\text{min}$) and a rising line to the points of the warming of pure water ($8$–$13$ or $9$–$13\,\text{min}$); the transition point at $7\,\text{min}$ belongs to neither.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Alun pisteisiin ($0$–$6\,\text{min}$) on sovitettu vaakasuora suora. Pelkän veden lämpenemisen pisteisiin ($8$–$13$ tai $9$–$13\,\text{min}$) on sovitettu nouseva suora. Siirtymävaiheen piste $7\,\text{min}$ ei kuulu kumpaankaan suoraan.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: Alun pisteisiin ($0$–$6\,\text{min}$) on sovitettu vaakasuora suora.)*
  - en: *(detail: A horizontal line is fitted to the first points ($0$–$6\,\text{min}$).)*
  - fi-easy: *(detail: Alun pisteisiin ($0$–$6\,\text{min}$) on sovitettu vaakasuora suora.)*
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Sovitin pelkän veden lämpenemisen pisteisiin ($8$–$13$ tai $9$–$13\,\text{min}$) oman nousevan suoran enkä ottanut $7\,\text{min}$:n pistettä kumpaankaan suoraan.
  - en: I fitted a separate rising line to the water-only points ($8$–$13$ or $9$–$13\,\text{min}$) and left the $7\,\text{min}$ point out of both lines.
  - fi-easy: Sovitin pelkän veden lämpenemisen pisteisiin ($8$–$13$ tai $9$–$13\,\text{min}$) nousevan suoran. En ottanut $7\,\text{min}$:n pistettä kumpaankaan suoraan.

**b4** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Lukee suorien leikkauskohdasta hetken $t \approx 7{,}6\,\text{min}$.
- en: Reads from the intersection of the lines the moment $t \approx 7.6\,\text{min}$.
- fi-easy: Lukee suorien leikkauskohdasta hetken $t \approx 7{,}6\,\text{min}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin suorien leikkauskohdasta hetken $t \approx 7{,}6\,\text{min}$.
  - en: I read the time $t \approx 7.6\,\text{min}$ from the intersection of the lines.
  - fi-easy: Luin suorien leikkauskohdasta ajan $t \approx 7{,}6\,\text{min}$.

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Nousevan suoran kulmakerroin noin $7{,}9\,\tfrac{{}^\circ\text{C}}{\text{min}}$ kahdesta kaukana toisistaan olevasta suoran pisteestä.

**c2** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää koko vesimäärää $0{,}500\,\text{kg}$ ja yhteyttä $P = \tfrac{Q}{t} = cm\,\tfrac{\Delta T}{\Delta t}$.
- en: Uses the whole amount of water $0.500\,\text{kg}$ and the relation $P = \tfrac{Q}{t} = cm\,\tfrac{\Delta T}{\Delta t}$.
- fi-easy: Käyttää koko vesimäärää $0{,}500\,\text{kg}$ ja yhteyttä $P = \tfrac{Q}{t} = cm\,\tfrac{\Delta T}{\Delta t}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin koko vesimäärää $0{,}500\,\text{kg}$ ja yhteyttä $P = \tfrac{Q}{t} = cm\,\tfrac{\Delta T}{\Delta t}$.
  - en: I used the whole amount of water, $0.500\,\text{kg}$, and the relation $P = \tfrac{Q}{t} = cm\,\tfrac{\Delta T}{\Delta t}$.
  - fi-easy: Käytin koko vesimäärää $0{,}500\,\text{kg}$ ja yhtälöä $P = \tfrac{Q}{t} = cm\,\tfrac{\Delta T}{\Delta t}$.

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Minuutit muutetaan sekunneiksi.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P \approx 280\,\text{W}$.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Jään sulattamiseen kulunut energia on $Q = P\,\Delta t$, kun $\Delta t$ on b-kohdassa luettu sulamisaika.
- en: The energy used in melting the ice is $Q = P\,\Delta t$, where $\Delta t$ is the melting time read in part b.
- fi-easy: Jään sulattamiseen kulunut energia on $Q = P\,\Delta t$, kun $\Delta t$ on b-kohdassa luettu sulamisaika.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin jään sulattamiseen kuluneeksi energiaksi $Q = P\,\Delta t$, jossa $\Delta t$ on b-kohdassa luettu sulamisaika.
  - en: I wrote the energy used to melt the ice as $Q = P\,\Delta t$, where $\Delta t$ is the melting time read in part b.
  - fi-easy: Kirjoitin, että jään sulattamiseen kului energia $Q = P\,\Delta t$. Siinä $\Delta t$ on b-kohdassa luettu sulamisaika.

**d2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q = sm$, joten $s = \tfrac{P\,\Delta t}{m_\text{jää}}$.

**d3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\Delta t \approx 7{,}61\,\text{min} \approx 457\,\text{s}$ ja $m_\text{jää} = 0{,}400\,\text{kg}$.

**d4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $s \approx 320\,\tfrac{\text{kJ}}{\text{kg}}$.

### Osa e (4 p; kohtia 3 → 4)

**e1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee eron: tulos on noin $5\,\%$ taulukkoarvoa pienempi.
- en: Calculates the difference: the result is about $5\,\%$ smaller than the data-book value.
- fi-easy: Laskee eron: tulos on noin $5\,\%$ pienempi kuin taulukkoarvo.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että tulos on noin $5\,\%$ taulukkoarvoa pienempi.
  - en: I calculated that the result is about $5\,\%$ lower than the table value.
  - fi-easy: Laskin, että tulos on noin $5\,\%$ pienempi kuin taulukkoarvo.

**e2** · nyt 2 p, avain `error_sources` → 2 rastia à 1 p

Nykyinen:
- fi: Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *(detail: Esimerkiksi: sulamisen aikana $0\,{}^\circ\text{C}$:n seos sai lämpöä myös huoneilmasta, joten sulamiseen kului enemmän energiaa kuin $P\,\Delta t$, ja tulos jää liian pieneksi. Lämpenemisvaiheessa osa energiasta lämmitti astiaa ja vastusta ja yli $21\,{}^\circ\text{C}$:n vesi luovutti lämpöä huoneeseen, joten kulmakertoimesta saatu teho on todellista pienempi, ja tulos jää liian pieneksi. Jos jäässä oli sulamisvettä, sulanut jäämäärä oli pienempi kuin punnittu, ja tulos jää liian pieneksi.)*
- en: The main sources of error are named, and it is explained how they affect the result. *(detail: For example: during melting the mixture at $0\,{}^\circ\text{C}$ also received heat from the room air, so melting took more energy than $P\,\Delta t$, and the result is too small. In the warming phase part of the energy heated the container and the heating element, and water above $21\,{}^\circ\text{C}$ gave heat to the room, so the power obtained from the slope is smaller than the true power, and the result is too small. If the ice contained meltwater, the amount of ice melted was smaller than the amount weighed, and the result is too small.)*
- fi-easy: Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. *(detail: Esimerkiksi: sulamisen aikana $0\,{}^\circ\text{C}$:n seos sai lämpöä myös huoneilmasta. Siksi sulamiseen kului enemmän energiaa kuin $P\,\Delta t$, ja tulos jää liian pieneksi. Lämpenemisvaiheessa osa energiasta lämmitti astiaa ja vastusta. Lisäksi yli $21\,{}^\circ\text{C}$:n vesi luovutti lämpöä huoneeseen. Siksi kulmakertoimesta saatu teho on todellista pienempi, ja tulos jää liian pieneksi. Jos jäässä oli sulamisvettä, sulanut jäämäärä oli pienempi kuin punnittu, ja tulos jää liian pieneksi.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin yhden virhelähteen ja kirjoitin, kumpaan suuntaan se muuttaa tulosta, esimerkiksi: huoneilma lämmitti jääseosta, joten tulos jää liian pieneksi.
  - en: I named one source of error and wrote which way it shifts the result, for example: room air warmed the ice mixture, so the result is too small.
  - fi-easy: Nimesin yhden virhelähteen ja kirjoitin, mihin suuntaan se muuttaa tulosta. Esimerkiksi: huoneilma lämmitti jääseosta, joten tulos on liian pieni.
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Nimesin toisen virhelähteen, esimerkiksi astian lämpenemisen tai jään sulamisveden, ja kirjoitin, kumpaan suuntaan se muuttaa tulosta.
  - en: I named a second source of error, for example the vessel warming or meltwater on the ice, and wrote which way it shifts the result.
  - fi-easy: Nimesin toisen virhelähteen, esimerkiksi astian lämpenemisen tai jään sulamisveden. Kirjoitin, mihin suuntaan se muuttaa tulosta.

**e3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Virhelähteet pienentävät tulosta samaan suuntaan, mikä sopii havaittuun eroon. Mittaus on hyvä määritys muutaman prosentin tarkkuudella; sitä parantaisi esimerkiksi astian kansi, alkulämpötila yhtä paljon huoneen lämpötilan ala- ja yläpuolella tai jään kuivaaminen.


## fy3-k7 · Vanhan omakotitalon lämmitys (FY3 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} &P \\ &= (U_1A_1 + U_2A_2 + U_3A_3)\,\Delta T \end{aligned}$$, kun $\Delta T = 20\,\text{K}$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $UA$-arvot $56$, $25$ ja $40\,\tfrac{\text{W}}{\text{K}}$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P \approx 2{,}4\,\text{kW}$.

**a4** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Eniten lämpöä johtuu ulkoseinien kautta, mutta ikkunoiden kautta lähes yhtä paljon, vaikka niiden pinta-ala on vain seitsemäsosa seinien alasta: niiden U-arvo on viisinkertainen.
- en: The most heat is conducted through the external walls, but almost as much through the windows, although their area is only a seventh of the area of the walls: their U-value is five times as great.
- fi-easy: Eniten lämpöä johtuu ulkoseinien kautta. Ikkunoiden kautta johtuu lähes yhtä paljon, vaikka ikkunoiden pinta-ala on vain seitsemäsosa seinien alasta. Syy on se, että ikkunoiden U-arvo on viisinkertainen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että eniten lämpöä johtuu seinien kautta mutta ikkunoista lähes yhtä paljon, koska niiden U-arvo on viisinkertainen, vaikka ala on vain seitsemäsosa.
  - en: I wrote that the walls conduct the most heat but the windows almost as much, since their U-value is five times larger although their area is only a seventh.
  - fi-easy: Kirjoitin, että eniten lämpöä johtuu seinistä. Ikkunoista johtuu lähes yhtä paljon, koska niiden U-arvo on viisinkertainen, vaikka pinta-ala on vain seitsemäsosa.

### Osa b (5 p; kohtia 4 → 5)

**b1** · nyt 2 p, oma teksti (math) → 2 rastia à 1 p

Nykyinen:
- fi: Rakenteiden läpi johtuva energia on $E = Pt \approx 12{,}3\,\text{MWh}$, ja siihen lisätään ilmanvaihdon ja käyttöveden $8{,}0\,\text{MWh}$.
- en: The energy conducted through the structures is $E = Pt \approx 12.3\,\text{MWh}$, and the $8.0\,\text{MWh}$ for ventilation and hot water is added to it.
- fi-easy: Rakenteiden läpi johtuva energia on $E = Pt \approx 12{,}3\,\text{MWh}$. Siihen lisätään ilmanvaihdon ja käyttöveden $8{,}0\,\text{MWh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin rakenteiden läpi vuodessa johtuvan energian $E = Pt \approx 12{,}3\,\text{MWh}$.
  - en: I calculated the energy conducted through the structures in a year, $E = Pt \approx 12.3\,\text{MWh}$.
  - fi-easy: Laskin, kuinka paljon energiaa johtuu rakenteiden läpi vuodessa: $E = Pt \approx 12{,}3\,\text{MWh}$.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Lisäsin siihen ilmanvaihdon ja käyttöveden $8{,}0\,\text{MWh}$.
  - en: I added the $8.0\,\text{MWh}$ for ventilation and domestic hot water.
  - fi-easy: Lisäsin siihen ilmanvaihdon ja käyttöveden $8{,}0\,\text{MWh}$.

**b2** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Lämpöpumpun sähkö on $W = \tfrac{Q_1}{\varepsilon} \approx 6{,}8\,\text{MWh}$.
- en: The electricity of the heat pump is $W = \tfrac{Q_1}{\varepsilon} \approx 6.8\,\text{MWh}$.
- fi-easy: Lämpöpumpun sähkö on $W = \tfrac{Q_1}{\varepsilon} \approx 6{,}8\,\text{MWh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin lämpöpumpun sähkön jakamalla lämmön lämpökertoimella: $W = \tfrac{Q_1}{\varepsilon} \approx 6{,}8\,\text{MWh}$.
  - en: I calculated the heat pump's electricity by dividing the heat by the coefficient of performance: $W = \tfrac{Q_1}{\varepsilon} \approx 6.8\,\text{MWh}$.
  - fi-easy: Laskin lämpöpumpun sähkön. Jaoin lämmön lämpökertoimella: $W = \tfrac{Q_1}{\varepsilon} \approx 6{,}8\,\text{MWh}$.

**b3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Suorassa sähkölämmityksessä sähköä kuluu yhtä paljon kuin lämpöä tarvitaan, noin $20\,\text{MWh}$.
- en: In direct electric heating the electricity used is as much as the heat needed, about $20\,\text{MWh}$.
- fi-easy: Suorassa sähkölämmityksessä sähköä kuluu yhtä paljon kuin lämpöä tarvitaan, noin $20\,\text{MWh}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että suorassa sähkölämmityksessä sähköä kuluu yhtä paljon kuin lämpöä tarvitaan, noin $20\,\text{MWh}$.
  - en: I wrote that direct electric heating uses as much electricity as heat is needed, about $20\,\text{MWh}$.
  - fi-easy: Kirjoitin, että suorassa sähkölämmityksessä sähköä kuluu yhtä paljon kuin lämpöä tarvitaan, noin $20\,\text{MWh}$.

**b4** · nyt 1 p, avain `units_precision` → 1 rasti 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: Yksiköt $\text{W} \cdot \text{h}$ muunnetaan megawattitunneiksi.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: The units $\text{W} \cdot \text{h}$ are converted to megawatt-hours.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: Yksiköt $\text{W} \cdot \text{h}$ muunnetaan megawattitunneiksi.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Muunsin energiat megawattitunneiksi ja pyöristin tulokset lähtötietojen tarkkuuden mukaan.
  - en: I converted the energies to megawatt-hours and rounded the results to the precision of the data.
  - fi-easy: Muunsin energiat megawattitunneiksi ja pyöristin tulokset lähtötietojen tarkkuuden mukaan.
  - detail ennallaan: Yksiköt $\text{W} \cdot \text{h}$ muunnetaan megawattitunneiksi.

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Lämpöpumppu ei tuota lämpöä sähköstä vaan siirtää sitä kylmästä maaperästä lämpimään taloon.
- en: A heat pump does not produce heat from electricity but transfers it from the cold ground to the warm house.
- fi-easy: Lämpöpumppu ei tuota lämpöä sähköstä, vaan se siirtää lämpöä kylmästä maaperästä lämpimään taloon.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että lämpöpumppu ei tee lämpöä sähköstä vaan siirtää sitä kylmästä maaperästä lämpimään taloon.
  - en: I wrote that the heat pump does not make heat from electricity but transfers it from the cold ground into the warm house.
  - fi-easy: Kirjoitin, että lämpöpumppu ei tee lämpöä sähköstä. Se siirtää lämpöä kylmästä maasta lämpimään taloon.

**c2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Energia säilyy: taloon annettu lämpö on maasta otetun lämmön ja pumpun käyttämän sähköenergian summa, $Q_1 = Q_2 + W$.
- en: Energy is conserved: the heat given to the house is the sum of the heat taken from the ground and the electrical energy used by the pump, $Q_1 = Q_2 + W$.
- fi-easy: Energia säilyy: taloon annettu lämpö on maasta otetun lämmön ja pumpun käyttämän sähköenergian summa, $Q_1 = Q_2 + W$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että taloon annettu lämpö on maasta otetun lämmön ja pumpun sähköenergian summa, $Q_1 = Q_2 + W$, joten energia säilyy.
  - en: I wrote that the heat given to the house is the sum of the heat taken from the ground and the pump's electrical energy, $Q_1 = Q_2 + W$, so energy is conserved.
  - fi-easy: Kirjoitin, että talo saa maasta otetun lämmön ja sähköenergian yhteensä: $Q_1 = Q_2 + W$. Energia säilyy.

**c3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Lämpökerroin ei siis ole hyötysuhde, joten se voi olla yli yksi.
- en: The coefficient of performance is therefore not an efficiency, so it can be greater than one.
- fi-easy: Lämpökerroin ei siis ole hyötysuhde, joten se voi olla yli yksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että lämpökerroin ei ole hyötysuhde, joten se voi olla suurempi kuin yksi.
  - en: I wrote that the coefficient of performance is not an efficiency, so it can be greater than one.
  - fi-easy: Kirjoitin, että lämpökerroin ei ole hyötysuhde. Siksi se voi olla suurempi kuin yksi.

### Osa d (4 p; kohtia 3 → 4)

**d1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Johtumisteho pienenee $20\,\text{m}^2 \cdot 1{,}1\,\tfrac{\text{W}}{\text{m}^2 \cdot \text{K}} \cdot 20\,\text{K} = 440\,\text{W}$, mikä on vuodessa noin $2{,}2\,\text{MWh}$ lämpöä.
- en: The conducted power decreases by $20\,\text{m}^2 \cdot 1.1\,\tfrac{\text{W}}{\text{m}^2 \cdot \text{K}} \cdot 20\,\text{K} = 440\,\text{W}$, which is about $2.2\,\text{MWh}$ of heat in a year.
- fi-easy: Johtumisteho pienenee $20\,\text{m}^2 \cdot 1{,}1\,\tfrac{\text{W}}{\text{m}^2 \cdot \text{K}} \cdot 20\,\text{K} = 440\,\text{W}$. Vuodessa se on noin $2{,}2\,\text{MWh}$ lämpöä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että johtumisteho pienenee $440\,\text{W}$ eli lämpöä säästyy vuodessa noin $2{,}2\,\text{MWh}$.
  - en: I calculated that the conduction power decreases by $440\,\text{W}$, so about $2.2\,\text{MWh}$ of heat is saved per year.
  - fi-easy: Laskin, että johtumisteho pienenee $440\,\text{W}$. Lämpöä säästyy vuodessa noin $2{,}2\,\text{MWh}$.

**d2** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Jakaa säästyvän lämmön lämpökertoimella: sähköä säästyy noin $750\,\text{kWh}$ eli noin $110$ euroa vuodessa.
- en: Divides the heat saved by the coefficient of performance: about $750\,\text{kWh}$ of electricity, or about $110$ euros, is saved a year.
- fi-easy: Jakaa säästyvän lämmön lämpökertoimella: sähköä säästyy noin $750\,\text{kWh}$ eli noin $110$ euroa vuodessa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Jaoin säästyvän lämmön lämpökertoimella ja sain säästyväksi sähköksi noin $750\,\text{kWh}$ eli noin $110$ euroa vuodessa.
  - en: I divided the saved heat by the coefficient of performance and got about $750\,\text{kWh}$ of electricity, about $110$ euros a year.
  - fi-easy: Jaoin säästyvän lämmön lämpökertoimella. Sähköä säästyy noin $750\,\text{kWh}$ eli noin $110$ euroa vuodessa.

**d3** · nyt 2 p, avain `conclusion` → 2 rastia à 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Vaihto maksaisi itsensä takaisin noin $80$ vuodessa, mikä on pidempi kuin ikkunoiden käyttöikä. Pelkkä energiansäästö ei riitä perusteeksi lämpöpumpputalossa; suoralla sähkölämmityksellä säästö olisi kolminkertainen, ja vaihto voi kannattaa myös vedon, kosteuden tai kunnon vuoksi.)*
- en: The conclusion answers the question and is based on the data. *(detail: The replacement would pay for itself in about $80$ years, which is longer than the service life of the windows. Energy saving alone is not enough of a reason in a house with a heat pump; with direct electric heating the saving would be three times as great, and the replacement may be worthwhile also because of draughts, moisture or condition.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Vaihto maksaisi itsensä takaisin noin $80$ vuodessa, mikä on pidempi aika kuin ikkunoiden käyttöikä. Pelkkä energiansäästö ei riitä perusteeksi lämpöpumpputalossa. Suoralla sähkölämmityksellä säästö olisi kolminkertainen. Vaihto voi kannattaa myös vedon, kosteuden tai kunnon vuoksi.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Laskin takaisinmaksuajaksi noin $80$ vuotta ja vertasin sitä ikkunoiden käyttöikään.
  - en: I calculated a payback time of about $80$ years and compared it with the lifetime of windows.
  - fi-easy: Laskin takaisinmaksuajaksi noin $80$ vuotta. Vertasin sitä ikkunoiden käyttöikään.
- ☐ rasti 2 (oma teksti, tag `communication`)
  - fi: Kirjoitin johtopäätöksen, että pelkkä energiansäästö ei riitä perusteeksi vaihtaa ikkunoita tässä lämpöpumpputalossa.
  - en: I concluded that energy savings alone do not justify replacing the windows in this heat-pump house.
  - fi-easy: Kirjoitin, että tässä lämpöpumpputalossa pelkkä energiansäästö ei riitä syyksi vaihtaa ikkunoita.

### Osa e (4 p; kohtia 3 → 4)

**e1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Lämpöpumppu tarvitsee $\tfrac{1}{3{,}0}\,\text{MWh}$ sähköä, ja sen tuottamiseen kuluu polttoainetta $$\begin{aligned} \tfrac{0{,}333\,\text{MWh}}{0{,}40} &\approx 0{,}83\,\text{MWh} = 3000\,\text{MJ}$; öljykattila tarvitsee $\tfrac{1{,}0\,\text{MWh}}{0{,}90} \approx 1{,}1\,\text{MWh} = 4000\,\text{MJ}$.
- en: The heat pump needs $\tfrac{1}{3.0}\,\text{MWh}$ of electricity, and producing it takes fuel $$\begin{aligned} \tfrac{0.333\,\text{MWh}}{0.40} &\approx 0.83\,\text{MWh} = 3000\,\text{MJ}$; the oil boiler needs $\tfrac{1.0\,\text{MWh}}{0.90} \approx 1.1\,\text{MWh} = 4000\,\text{MJ}$.
- fi-easy: Lämpöpumppu tarvitsee $\tfrac{1}{3{,}0}\,\text{MWh}$ sähköä. Sen tuottamiseen kuluu polttoainetta $$\begin{aligned} \tfrac{0{,}333\,\text{MWh}}{0{,}40} &\approx 0{,}83\,\text{MWh} = 3000\,\text{MJ}$. Öljykattila tarvitsee $\tfrac{1{,}0\,\text{MWh}}{0{,}90} \approx 1{,}1\,\text{MWh} = 4000\,\text{MJ}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin polttoaineen määrän kummallekin: lämpöpumpulle noin $3000\,\text{MJ}$ ja öljykattilalle noin $4000\,\text{MJ}$ yhtä lämpö-MWh:a kohti.
  - en: I calculated the fuel for each: about $3000\,\text{MJ}$ for the heat pump and about $4000\,\text{MJ}$ for the oil boiler per MWh of heat.
  - fi-easy: Laskin polttoaineen määrän molemmille: lämpöpumpulle noin $3000\,\text{MJ}$ ja öljykattilalle noin $4000\,\text{MJ}$ yhtä lämpö-MWh:a kohti.

**e2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Päästöt noin $284\,\text{kg}$ ja $296\,\text{kg}$ hiilidioksidia.

**e3** · nyt 2 p, avain `conclusion` → 2 rastia à 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Väite ei pidä: pahimmassakin tapauksessa lämpöpumpun päästöt ovat suunnilleen samat kuin öljykattilan. Suomessa suurin osa sähköstä tuotetaan ydin-, vesi- ja tuulivoimalla, joten todellisuudessa lämpöpumpun päästöt ovat paljon pienemmät.)*
- en: The conclusion answers the question and is based on the data. *(detail: The claim does not hold: even in the worst case the emissions of the heat pump are about the same as those of the oil boiler. In Finland most electricity is produced with nuclear, hydro and wind power, so in reality the emissions of the heat pump are much smaller.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Väite ei pidä paikkaansa: pahimmassakin tapauksessa lämpöpumpun päästöt ovat suunnilleen samat kuin öljykattilan. Suomessa suurin osa sähköstä tuotetaan ydin-, vesi- ja tuulivoimalla. Siksi lämpöpumpun päästöt ovat todellisuudessa paljon pienemmät.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Vertasin päästöjä (noin $284\,\text{kg}$ ja $296\,\text{kg}$) ja kirjoitin, että väite ei pidä, koska pahimmassakin tapauksessa päästöt ovat suunnilleen samat.
  - en: I compared the emissions (about $284\,\text{kg}$ and $296\,\text{kg}$) and wrote that the claim does not hold: even in the worst case they are about equal.
  - fi-easy: Vertasin päästöjä (noin $284\,\text{kg}$ ja $296\,\text{kg}$). Kirjoitin, että väite ei pidä, koska pahimmassakin tapauksessa päästöt ovat suunnilleen samat.
- ☐ rasti 2 (oma teksti, tag `communication`)
  - fi: Kirjoitin lisäksi, että Suomessa suurin osa sähköstä tuotetaan ydin-, vesi- ja tuulivoimalla, joten lämpöpumpun todelliset päästöt ovat paljon pienemmät.
  - en: I also wrote that most electricity in Finland comes from nuclear, hydro and wind power, so the heat pump's real emissions are much lower.
  - fi-easy: Kirjoitin myös, että Suomessa suurin osa sähköstä tulee ydin-, vesi- ja tuulivoimasta. Siksi lämpöpumpun päästöt ovat paljon pienemmät.


## fy4-s1 · Suksivoiteiden vertailu (FY4 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Laskujen pisteet erottuvat toisistaan, esimerkiksi eri merkein.

**a3** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kumpaankin pisteistöön on sovitettu oma suora.

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `fbd_forces`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Paino, rinteen tukivoima ja liukukitka; ei eteenpäin vievää voimaa.

**b2** · 1 p · avain `fbd_directions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Paino suoraan alas, tukivoima kohtisuoraan rinteestä ulos ja kitka rinnettä ylös.

**b3** · 1 p · avain `fbd_representation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Hiihtäjä on rinteen suuntainen suorakulmio; paino lähtee keskipisteestä, tukivoima ja kitka kosketuspinnasta, ja jokaisella voimalla on oma symboli.

### Osa c (5 p; kohtia 5 → 5)

**c1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kiihtyvyydet suorien kulmakertoimina: $a_\text{A} \approx 0{,}39\,\text{m/s}^2$ ja $a_\text{B} \approx 0{,}245\,\text{m/s}^2$.

**c2** · 1 p · avain `fbd_equations`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $x$-akseli rinnettä alas: $mg\sin\alpha - \mu N = ma$, ja $y$: $N - mg\cos\alpha = 0$.

**c3** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\mu = \dfrac{g\sin\alpha - a}{g\cos\alpha}$; massa supistuu.

**c4** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Molempien voiteiden kertoimet on laskettu samalla tavalla.

**c5** · nyt 1 p, avain `units_precision` → 1 rasti 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $\mu_\text{A} \approx 0{,}030$ ja $\mu_\text{B} \approx 0{,}045$, ilman yksikköä.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $\mu_\text{A} \approx 0.030$ and $\mu_\text{B} \approx 0.045$, without a unit.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $\mu_\text{A} \approx 0{,}030$ ja $\mu_\text{B} \approx 0{,}045$. Kitkakertoimella ei ole yksikköä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Annoin kitkakertoimet ilman yksikköä ja pyöristin ne lähtötietojen tarkkuuden mukaan.
  - en: I gave the friction coefficients without a unit and rounded them to the precision of the data.
  - fi-easy: Annoin kitkakertoimet ilman yksikköä. Pyöristin ne lähtötietojen tarkkuuden mukaan.
  - detail ennallaan: $\mu_\text{A} \approx 0{,}030$ ja $\mu_\text{B} \approx 0{,}045$, ilman yksikköä.

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi kulmakertoimen lukemisen epävarmuus $\pm 0{,}02\,\text{m/s}^2$ muuttaa kitkakerrointa vain noin $\pm 0{,}002$, mikä on paljon vähemmän kuin voiteiden ero $0{,}015$.

**d2** · nyt 1 p, avain `error_sources` → 1 rasti 1 p

Nykyinen:
- fi: Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *(detail: Ilmanvastus pienentää kiihtyvyyttä, joten laskettu kitkakerroin on todellista suurempi; nopeammassa laskussa A vaikutus on suurempi.)*
- en: The main sources of error are named, and it is explained how they affect the result. *(detail: Air resistance reduces the acceleration, so the calculated coefficient of friction is larger than the true one; in the faster run A the effect is larger.)*
- fi-easy: Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. *(detail: Ilmanvastus pienentää kiihtyvyyttä, joten laskettu kitkakerroin on todellista suurempi. Nopeammassa laskussa A vaikutus on suurempi.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin ilmanvastuksen virhelähteeksi ja kirjoitin, että se tekee lasketusta kitkakertoimesta todellista suuremman.
  - en: I named air resistance as a source of error and wrote that it makes the calculated friction coefficient too large.
  - fi-easy: Nimesin ilmanvastuksen virhelähteeksi. Kirjoitin, että sen takia laskettu kitkakerroin on liian suuri.
  - detail ennallaan: Ilmanvastus pienentää kiihtyvyyttä, joten laskettu kitkakerroin on todellista suurempi; nopeammassa laskussa A vaikutus on suurempi.

**d3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ero on epävarmuutta suurempi, joten voide A liukuu paremmin; varmuuden saa toistamalla laskut.

### Osa e (5 p; kohtia 5 → 5)

**e1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**e2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**e3** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Pisteisiin on sovitettu kaareva käyrä, joka loivenee pienillä nopeuksilla; suora ei sovi pisteistöön.

**e4** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Käyrää on jatkettu nopeuteen $v = 0$, ja sen leikkauskohta pystyakselilla on luettu: $a_0 \approx 0{,}45\,\text{m/s}^2$.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The curve is extended to the speed $v = 0$, and the point where it meets the vertical axis is read: $a_0 \approx 0.45\,\text{m/s}^2$.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Käyrää on jatkettu nopeuteen $v = 0$. Käyrän ja pystyakselin leikkauskohta on luettu: $a_0 \approx 0{,}45\,\text{m/s}^2$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Jatkoin käyrää nopeuteen $v = 0$ ja luin kiihtyvyyden $a_0$ pystyakselilta.
  - en: I extended the curve to $v = 0$ and read the acceleration $a_0$ from the vertical axis.
  - fi-easy: Jatkoin käyrää nopeuteen $v = 0$. Luin kiihtyvyyden $a_0$ pystyakselilta.
  - detail ennallaan: Käyrää on jatkettu nopeuteen $v = 0$, ja sen leikkauskohta pystyakselilla on luettu: $a_0 \approx 0{,}45\,\text{m/s}^2$.

**e5** · nyt 1 p, avain `error_sources` → 1 rasti 1 p

Nykyinen:
- fi: Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *(detail: $\mu_\text{A} \approx 0{,}024$. Ilmanvastus on systemaattinen virhe: se suurensi c-kohdan arvoa noin $0{,}006$:lla, mikä on enemmän kuin lukemisen epävarmuus $0{,}002$ mutta vähemmän kuin voiteiden ero $0{,}015$, eikä toistaminen poista sitä.)*
- en: The main sources of error are named, and it is explained how they affect the result. *(detail: $\mu_\text{A} \approx 0.024$. Air resistance is a systematic error: it made the value of part c larger by about $0.006$, which is more than the reading uncertainty $0.002$ but less than the difference between the waxes $0.015$, and repeating the runs does not remove it.)*
- fi-easy: Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. *(detail: $\mu_\text{A} \approx 0{,}024$. Ilmanvastus on systemaattinen virhe. Se suurensi c-kohdan arvoa noin $0{,}006$:lla. Se on enemmän kuin lukemisen epävarmuus $0{,}002$ mutta vähemmän kuin voiteiden ero $0{,}015$. Toistaminen ei poista sitä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Laskin $a_0$:n avulla, että $\mu_\text{A} \approx 0{,}024$, eli ilmanvastus suurensi c-kohdan arvoa noin $0{,}006$:lla, eikä toistaminen poista tätä virhettä.
  - en: Using $a_0$ I calculated $\mu_\text{A} \approx 0.024$, so air resistance made the part c value about $0.006$ too large, and repeating the runs does not remove this error.
  - fi-easy: Laskin $a_0$:n avulla, että $\mu_\text{A} \approx 0{,}024$. Ilmanvastus suurensi c-kohdan arvoa noin $0{,}006$:lla. Toistaminen ei poista virhettä.
  - detail ennallaan: $\mu_\text{A} \approx 0{,}024$. Ilmanvastus on systemaattinen virhe: se suurensi c-kohdan arvoa noin $0{,}006$:lla, mikä on enemmän kuin lukemisen epävarmuus $0{,}002$ mutta vähemmän kuin voiteiden ero $0{,}015$, eikä toistaminen poista sitä.


## fy4-s2 · Vaijeriliuku (FY4 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Valitsee mekaanisen energian säilymisen ja perustelee sen: kun kitka ja ilmanvastus jätetään pois, vain paino tekee työtä, koska vaijerin voima on kohtisuorassa liikettä vastaan.
- en: Chooses conservation of mechanical energy and justifies it: when friction and air resistance are left out, only the weight does work, because the force of the cable is perpendicular to the motion.
- fi-easy: Valitsee mekaanisen energian säilymisen ja perustelee sen. Kun kitka ja ilmanvastus jätetään pois, vain paino tekee työtä, koska vaijerin voima on kohtisuorassa liikettä vastaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin mekaanisen energian säilymistä ja kirjoitin syyksi, että ilman kitkaa ja ilmanvastusta vain paino tekee työtä, koska vaijerin voima on kohtisuorassa liikettä vastaan.
  - en: I used conservation of mechanical energy and wrote that without friction and air resistance only gravity does work, because the cable's force is perpendicular to the motion.
  - fi-easy: Käytin mekaanisen energian säilymistä. Kirjoitin syyn: ilman kitkaa ja ilmanvastusta vain paino tekee työtä, koska vaijerin voima on kohtisuorassa liikettä vastaan.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $mgh = \tfrac{1}{2}mv^2$, josta $v = \sqrt{2gh}$

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 17{,}2\,\text{m/s} \approx 62\,\text{km/h}$

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Selittää eron: kitka ja ilmanvastus tekevät negatiivista työtä, joten mekaaninen energia pienenee, ja käyttää siksi mekaniikan energiaperiaatetta.
- en: Explains the difference: friction and air resistance do negative work, so the mechanical energy decreases, and therefore uses the work–energy principle.
- fi-easy: Selittää eron: kitka ja ilmanvastus tekevät negatiivista työtä, joten mekaaninen energia pienenee. Siksi hän käyttää mekaniikan energiaperiaatetta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että kitka ja ilmanvastus tekevät negatiivista työtä, joten mekaaninen energia pienenee, ja käytin siksi mekaniikan energiaperiaatetta.
  - en: I wrote that friction and air resistance do negative work, so mechanical energy decreases, and therefore used the work–energy principle.
  - fi-easy: Kirjoitin, että kitka ja ilmanvastus tekevät negatiivista työtä. Siksi mekaaninen energia pienenee. Käytin mekaniikan energiaperiaatetta.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $mgh - F_\text{vast}\,s = \tfrac{1}{2}mv^2$ ratkaistuna $F_\text{vast}$:n suhteen

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E_\text{p} \approx 9{,}12\,\text{kJ}$ ja $E_\text{k} \approx 3{,}89\,\text{kJ}$

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F_\text{vast} \approx 29\,\text{N}$

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Sama energiayhtälö uudella massalla, ratkaistuna $v$:n suhteen

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $$\begin{aligned} &E_\text{k} \approx 13{,}98\,\text{kJ} - 5{,}23\,\text{kJ} \\ &\approx 8{,}74\,\text{kJ} \end{aligned}$$

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 14\,\text{m/s}$ kahdella merkitsevällä numerolla kuten massa ja vastusvoima; myös $13{,}6\,\text{m/s}$ hyväksytään.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Osoittaa, että jos koko vastusvoima olisi verrannollinen massaan, massa supistuisi energiayhtälöstä ja nopeus olisi sama $11{,}2\,\text{m/s}$ kuin kevyellä laskijalla.
- en: Shows that if the whole resisting force were proportional to the mass, the mass would cancel from the energy equation and the speed would be the same $11.2\,\text{m/s}$ as for the light rider.
- fi-easy: Osoittaa, että jos koko vastusvoima olisi verrannollinen massaan, massa supistuisi pois energiayhtälöstä. Silloin nopeus olisi sama $11{,}2\,\text{m/s}$ kuin kevyellä laskijalla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Näytin, että jos koko vastusvoima olisi verrannollinen massaan, massa supistuisi ja nopeus olisi sama $11{,}2\,\text{m/s}$ kuin kevyellä laskijalla.
  - en: I showed that if the whole resisting force were proportional to mass, mass would cancel and the speed would equal the light rider's $11.2\,\text{m/s}$.
  - fi-easy: Näytin laskulla: jos koko vastusvoima olisi verrannollinen massaan, massa supistuisi. Nopeus olisi sama $11{,}2\,\text{m/s}$ kuin kevyellä laskijalla.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Erittelee vastusvoimat: vaunun pyörien kitka kasvaa tukivoiman ja siten massan mukana, mutta ilmanvastus riippuu nopeudesta ja laskijan koosta eikä massasta.
- en: Separates the resisting forces: the friction of the trolley wheels grows with the normal force and thus with the mass, but air resistance depends on the speed and the size of the rider, not on the mass.
- fi-easy: Erittelee vastusvoimat: vaunun pyörien kitka kasvaa tukivoiman ja siten massan mukana. Ilmanvastus riippuu nopeudesta ja laskijan koosta, ei massasta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Erottelin vastusvoimat: pyörien kitka kasvaa massan mukana, mutta ilmanvastus riippuu nopeudesta ja laskijan koosta eikä massasta.
  - en: I separated the resisting forces: wheel friction grows with mass, but air resistance depends on speed and the rider's size, not on mass.
  - fi-easy: Erottelin vastusvoimat: pyörien kitka kasvaa massan mukana. Ilmanvastus riippuu nopeudesta ja laskijan koosta, ei massasta.

**d3** · nyt 1 p, avain `assumptions` → 1 rasti 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Todellinen nopeus on arvioiden välissä: c-kohdan arvio on liian suuri, koska kitka kasvaa massan mukana, ja toisen ohjaajan arvio liian pieni, koska ilmanvastus ei kasva massan mukana.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: The true speed is between the estimates: the estimate of part c is too large, because friction grows with the mass, and the other instructor's estimate is too small, because air resistance does not grow with the mass.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Todellinen nopeus on arvioiden välissä. C-kohdan arvio on liian suuri, koska kitka kasvaa massan mukana. Toisen ohjaajan arvio on liian pieni, koska ilmanvastus ei kasva massan mukana.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että todellinen nopeus on kahden arvion välissä, ja miksi kumpikin arvio poikkeaa siitä.
  - en: I wrote that the real speed lies between the two estimates, and why each estimate differs from it.
  - fi-easy: Kirjoitin, että todellinen nopeus on kahden arvion välissä. Kirjoitin, miksi kumpikin arvio poikkeaa siitä.
  - detail ennallaan: Todellinen nopeus on arvioiden välissä: c-kohdan arvio on liian suuri, koska kitka kasvaa massan mukana, ja toisen ohjaajan arvio liian pieni, koska ilmanvastus ei kasva massan mukana.

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Mallien vertailussa varaudutaan suurempaan nopeuteen (c-kohdan arvio tai kitkattoman mallin vertailuarvo $17{,}2\,\text{m/s}$), koska liian pienelle nopeudelle mitoitettu jarru voisi pettää.


## fy4-s3 · Peräänajo liikennevaloissa (FY4 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee mallin: liukuessa autoja hidastaa vain kitka $\mu (m_\text{A} + m_\text{B}) g$, koska tukivoima on vaakasuoralla tiellä yhtä suuri kuin paino.
- en: Justifies the model: while sliding, the cars are slowed only by friction $\mu (m_\text{A} + m_\text{B}) g$, because on a horizontal road the normal force is equal to the weight.
- fi-easy: Perustelee mallin: kun autot liukuvat, niitä hidastaa vain kitka $\mu (m_\text{A} + m_\text{B}) g$. Vaakasuoralla tiellä tukivoima on yhtä suuri kuin paino.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että liukuessa autoja hidastaa vain kitka $\mu (m_\text{A} + m_\text{B}) g$, koska vaakasuoralla tiellä tukivoima on painon suuruinen.
  - en: I wrote that during the slide only friction $\mu (m_\text{A} + m_\text{B}) g$ slows the cars, because on a level road the normal force equals the weight.
  - fi-easy: Kirjoitin, että liukuessa autoja hidastaa vain kitka $\mu (m_\text{A} + m_\text{B}) g$. Vaakasuoralla tiellä tukivoima on yhtä suuri kuin paino.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\tfrac{1}{2}mv'^2 = \mu mgs$, josta $v' = \sqrt{2\mu gs}$; massa supistuu.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v' \approx 7{,}9\,\text{m/s}$

**a4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi hidastuvuus $\mu g \approx 7{,}4\,\text{m/s}^2$ sopii jarrutukseen kuivalla asfaltilla, ja $7{,}9\,\text{m/s} \approx 28\,\text{km/h}$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, miksi liikemäärä säilyy lähes: törmäys on lyhyt ja autojen väliset voimat ovat paljon suurempia kuin kitka, joten kitkan impulssi törmäyksen aikana on pieni.
- en: Justifies why momentum is almost conserved: the collision is short and the forces between the cars are much larger than friction, so the impulse of friction during the collision is small.
- fi-easy: Perustelee, miksi liikemäärä säilyy lähes: törmäys on lyhyt, ja autojen väliset voimat ovat paljon suurempia kuin kitka. Siksi kitkan impulssi törmäyksen aikana on pieni.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että törmäys on lyhyt ja autojen väliset voimat ovat paljon kitkaa suuremmat, joten kitkan impulssi on pieni ja liikemäärä säilyy lähes.
  - en: I wrote that the collision is short and the forces between the cars are much larger than friction, so the impulse of friction is small and momentum is nearly conserved.
  - fi-easy: Kirjoitin, että törmäys on lyhyt ja autojen väliset voimat ovat paljon suurempia kuin kitka. Siksi kitkan impulssi on pieni ja liikemäärä säilyy lähes.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $m_\text{B}v_\text{B} = (m_\text{A} + m_\text{B})v'$ ratkaistuna $v_\text{B}$:n suhteen

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v_\text{B} \approx 14\,\text{m/s} \approx 50\,\text{km/h}$ kahdella merkitsevällä numerolla kuten liukumamatka ja kitkakerroin; myös $13{,}6\,\text{m/s} \approx 49\,\text{km/h}$ hyväksytään.

**b4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kertomus ei pidä paikkaansa: mallin mukaan nopeus oli juuri ennen törmäystä noin $49\,\text{km/h}$ eli selvästi yli $40\,\text{km/h}$.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F_\text{ka}\,\Delta t = m\,\Delta v$, josta $F_\text{ka} = \dfrac{m\,\Delta v}{\Delta t}$

**c2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F_\text{ka} \approx 4{,}5\,\text{kN}$

**c3** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Voima on noin $6{,}7$-kertainen kuljettajan painoon verrattuna.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Selittää hitaudella: selkänoja työntää vartaloa eteenpäin, mutta pää pyrkii jatkamaan entisellä nopeudellaan, kunnes niska vetää sen mukaan, jolloin niska taipuu taaksepäin.
- en: Explains with inertia: the seat back pushes the torso forward, but the head tends to keep its old velocity until the neck pulls it along, so the neck bends backwards.
- fi-easy: Selittää hitaudella: selkänoja työntää vartaloa eteenpäin, mutta pää pyrkii jatkamaan entisellä nopeudellaan, kunnes niska vetää sen mukaan. Silloin niska taipuu taaksepäin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että selkänoja työntää vartaloa eteenpäin, mutta pää jatkaa hitautensa vuoksi entisellä nopeudellaan, joten niska taipuu taaksepäin, kunnes se vetää pään mukaan.
  - en: I wrote that the seat back pushes the torso forward, but inertia keeps the head at its old speed, so the neck bends backwards until it pulls the head along.
  - fi-easy: Kirjoitin, että selkänoja työntää vartaloa. Pää jatkaa hitautensa takia entisellä nopeudella. Siksi niska taipuu taaksepäin, kunnes se vetää pään mukaan.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että lähellä oleva niskatuki antaa päälle saman nopeuden muutoksen yhtä aikaa vartalon kanssa, joten niskan ei tarvitse välittää suurta voimaa.
- en: Explains that a head restraint close by gives the head the same change in velocity at the same time as the torso, so the neck does not have to transmit a large force.
- fi-easy: Selittää, että lähellä oleva niskatuki antaa päälle saman nopeuden muutoksen yhtä aikaa vartalon kanssa. Silloin niskan ei tarvitse välittää suurta voimaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että lähellä oleva niskatuki antaa päälle saman nopeuden muutoksen yhtä aikaa vartalon kanssa, joten niskan ei tarvitse välittää suurta voimaa.
  - en: I wrote that a close head restraint gives the head the same change in speed at the same time as the torso, so the neck need not transmit a large force.
  - fi-easy: Kirjoitin, että lähellä oleva niskatuki muuttaa pään nopeutta samaan aikaan kuin vartalon. Siksi niskan ei tarvitse välittää suurta voimaa.

**d3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee impulssilla: nopeuden muutos on sama, mutta joustava selkänoja pidentää aikaa $\Delta t$, joten keskimääräinen voima $F_\text{ka} = m\,\Delta v : \Delta t$ pienenee.
- en: Justifies with impulse: the change in velocity is the same, but a flexible seat back lengthens the time $\Delta t$, so the average force $F_\text{avg} = m\,\Delta v : \Delta t$ becomes smaller.
- fi-easy: Perustelee impulssilla: nopeuden muutos on sama, mutta joustava selkänoja pidentää aikaa $\Delta t$. Siksi keskimääräinen voima $F_\text{ka} = m\,\Delta v : \Delta t$ pienenee.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että nopeuden muutos on sama mutta joustava selkänoja pidentää aikaa $\Delta t$, joten keskimääräinen voima $F_\text{ka} = m\,\Delta v : \Delta t$ pienenee.
  - en: I wrote that the change in speed is the same but a flexible seat back lengthens the time $\Delta t$, so the average force $F_\text{ka} = m\,\Delta v : \Delta t$ decreases.
  - fi-easy: Kirjoitin, että nopeuden muutos on sama, mutta joustava selkänoja pidentää aikaa $\Delta t$. Siksi keskimääräinen voima $F_\text{ka} = m\,\Delta v : \Delta t$ pienenee.

### Osa e (2 p; kohtia 2 → 2)

**e1** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Esimerkiksi kitka vaikuttaa jo törmäyksen aikana ja pienentää autojen yhteistä liikemäärää, joten todellinen $v_\text{B}$ on laskettua suurempi.

**e2** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Toinen oletus, esimerkiksi kitkakertoimen arvo tai pyörien lukkiutuminen koko matkan ajan, ja sen vaikutuksen suunta.


## fy4-k2 · Raitiovaunu lähtee pysäkiltä (FY4 esimerkkikoe)

### Osa a (4 p; kohtia 3 → 4)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a3** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Pisteisiin $0$–$8\,\text{s}$ on sovitettu origon kautta kulkeva nouseva suora ja pisteisiin $8$–$14\,\text{s}$ vaakasuora suora.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A rising line through the origin has been fitted to the points $0$–$8\,\text{s}$ and a horizontal line to the points $8$–$14\,\text{s}$.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Pisteisiin $0$–$8\,\text{s}$ on sovitettu origon kautta kulkeva nouseva suora. Pisteisiin $8$–$14\,\text{s}$ on sovitettu vaakasuora suora.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_fit`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: Pisteisiin $0$–$8\,\text{s}$ on sovitettu origon kautta kulkeva nouseva suora.)*
  - en: *(detail: A rising line through the origin is fitted to the points $0$–$8\,\text{s}$.)*
  - fi-easy: *(detail: Pisteisiin $0$–$8\,\text{s}$ on sovitettu nouseva suora, joka kulkee origon kautta.)*
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Sovitin pisteisiin $8$–$14\,\text{s}$ erikseen vaakasuoran suoran.
  - en: I fitted a separate horizontal line to the points $8$–$14\,\text{s}$.
  - fi-easy: Sovitin pisteisiin $8$–$14\,\text{s}$ oman vaakasuoran suoran.

### Osa b (4 p; kohtia 3 → 4)

**b1** · nyt 2 p, avain `graph_read` → 2 rastia à 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kulmakerroin luetaan nousevalta suoralta, esimerkiksi pisteistä $(0\,\text{s};\ 0\,\text{m/s})$ ja $(8{,}0\,\text{s};\ 7{,}6\,\text{m/s})$.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope is read from the rising line, for example from the points $(0\,\text{s};\ 0\,\text{m/s})$ and $(8.0\,\text{s};\ 7.6\,\text{m/s})$.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kulmakerroin eli suoran jyrkkyys luetaan nousevalta suoralta, esimerkiksi pisteistä $(0\,\text{s};\ 0\,\text{m/s})$ ja $(8{,}0\,\text{s};\ 7{,}6\,\text{m/s})$.)*

Ehdotus:
- ☐ rasti 1 (avain `graph_read`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: Pisteet ovat nousevalta suoralta, esimerkiksi $(0\,\text{s};\ 0\,\text{m/s})$ ja $(8{,}0\,\text{s};\ 7{,}6\,\text{m/s})$.)*
  - en: *(detail: The points are on the rising line, for example $(0\,\text{s};\ 0\,\text{m/s})$ and $(8.0\,\text{s};\ 7.6\,\text{m/s})$.)*
  - fi-easy: *(detail: Pisteet ovat nousevalta suoralta, esimerkiksi $(0\,\text{s};\ 0\,\text{m/s})$ ja $(8{,}0\,\text{s};\ 7{,}6\,\text{m/s})$.)*
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Kirjoitin kiihtyvyyden kulmakertoimena $a = \dfrac{\Delta v}{\Delta t}$ lukemistani arvoista.
  - en: I wrote the acceleration as the slope $a = \dfrac{\Delta v}{\Delta t}$ from the values I read.
  - fi-easy: Kirjoitin, että kiihtyvyys on kulmakerroin $a = \dfrac{\Delta v}{\Delta t}$. Käytin lukemiani arvoja.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $a \approx 0{,}95\,\text{m/s}^2$.

### Osa c (4 p; kohtia 3 → 4)

**c1** · nyt 2 p, oma teksti (graph) → 2 rastia à 1 p

Nykyinen:
- fi: Tunnistaa kuljetun matkan $(t, v)$-kuvaajan ja aika-akselin väliin jäävän alueen pinta-alaksi.
- en: Recognises that the distance travelled is the area between the $(t, v)$ graph and the time axis.
- fi-easy: Tunnistaa, että kuljettu matka on $(t, v)$-kuvaajan ja aika-akselin väliin jäävän alueen pinta-ala.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Kirjoitin, että kuljettu matka on $(t, v)$-kuvaajan ja aika-akselin väliin jäävän alueen pinta-ala.
  - en: I wrote that the distance travelled is the area between the $(t, v)$ graph and the time axis.
  - fi-easy: Kirjoitin, että matka on $(t, v)$-kuvaajan ja aika-akselin väliin jäävän alueen pinta-ala.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Jaoin alueen kolmioon ($0$–$8\,\text{s}$) ja suorakulmioon ($8$–$14\,\text{s}$) tai käytin puolisuunnikkaan pinta-alaa.
  - en: I split the area into a triangle ($0$–$8\,\text{s}$) and a rectangle ($8$–$14\,\text{s}$), or used the area of a trapezoid.
  - fi-easy: Jaoin alueen kolmioksi ($0$–$8\,\text{s}$) ja suorakulmioksi ($8$–$14\,\text{s}$) tai käytin puolisuunnikkaan pinta-alaa.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kolmio $\tfrac{1}{2} \cdot 8{,}0\,\text{s} \cdot 7{,}6\,\tfrac{\text{m}}{\text{s}} = 30{,}4\,\text{m}$ ja suorakulmio $6{,}0\,\text{s} \cdot 7{,}6\,\tfrac{\text{m}}{\text{s}} = 45{,}6\,\text{m}$.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $s \approx 76\,\text{m}$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Newtonin II laki $\Sigma F = ma$.

**d2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $32\,\text{t} = 32\,000\,\text{kg}$; $\Sigma F \approx 30\,\text{kN}$.

**d3** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että kokonaisvoima on eteenpäin vievän voiman ja liikettä vastustavien voimien, kuten vierimisvastuksen ja ilmanvastuksen, erotus.
- en: Justifies that the net force is the difference between the forward driving force and the forces opposing the motion, such as rolling resistance and air resistance.
- fi-easy: Perustelee, että kokonaisvoima on eteenpäin vievän voiman ja liikettä vastustavien voimien erotus. Vastustavia voimia ovat esimerkiksi vierimisvastus ja ilmanvastus.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että kokonaisvoima on eteenpäin vievän voiman ja vastustavien voimien, kuten vierimisvastuksen ja ilmanvastuksen, erotus.
  - en: I wrote that the net force is the driving force minus the resisting forces, such as rolling resistance and air resistance.
  - fi-easy: Kirjoitin, että kokonaisvoima on eteenpäin vievä voima miinus vastustavat voimat, kuten vierimisvastus ja ilmanvastus.


## fy4-k3 · Laatikko lava-autossa (FY4 esimerkkikoe)

### Osa a (4 p; kohtia 3 → 4)

**a1** · 1 p · avain `fbd_forces`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Paino, lavan tukivoima ja lepokitka; ei eteenpäin vievää ”liikevoimaa”.

**a2** · nyt 2 p, avain `fbd_directions` → 2 rastia à 1 p

Nykyinen:
- fi: Jokainen voima osoittaa fysikaalisesti oikeaan suuntaan. *(detail: Lepokitka osoittaa eteenpäin, auton kiihtyvyyden suuntaan, koska juuri se kiihdyttää laatikkoa.)*
- en: Every force points in the physically correct direction. *(detail: Static friction points forwards, in the direction of the acceleration of the truck, because it is exactly this force that accelerates the crate.)*
- fi-easy: Jokainen voima osoittaa oikeaan suuntaan. *(detail: Lepokitka osoittaa eteenpäin, auton kiihtyvyyden suuntaan, koska juuri lepokitka kiihdyttää laatikkoa.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Piirsin lepokitkan eteenpäin, auton kiihtyvyyden suuntaan.
  - en: I drew static friction forwards, in the direction of the truck's acceleration.
  - fi-easy: Piirsin lepokitkan eteenpäin, auton kiihtyvyyden suuntaan.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Piirsin painon suoraan alas ja lavan tukivoiman suoraan ylös.
  - en: I drew the weight straight down and the normal force from the bed straight up.
  - fi-easy: Piirsin painon suoraan alas ja lavan tukivoiman suoraan ylös.

**a3** · 1 p · avain `fbd_magnitudes`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Paino ja tukivoima ovat yhtä pitkät; jos kiihtyvyys on piirretty, se on erillinen nuoli eikä voima.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `fbd_equations`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Pystysuunnassa $N - G = 0$ ja vaakasuunnassa $F_{\mu 0} = ma$.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ehdosta $F_{\mu 0} \le \mu_0 N$ saadaan $a \le \mu_0 g$.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $a_\text{max} \approx 3{,}9\,\text{m/s}^2$; massa ei vaikuta tulokseen.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, avain `units_precision` → 1 rasti 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $54\,\text{km/h} = 15\,\text{m/s}$.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $54\,\text{km/h} = 15\,\text{m/s}$.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $54\,\text{km/h} = 15\,\text{m/s}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Muunsin nopeuden yksikköön $\text{m/s}$ ($54\,\text{km/h} = 15\,\text{m/s}$) ja annoin hidastuvuuden yksikössä $\text{m/s}^2$ lähtötietojen tarkkuudella.
  - en: I converted the speed to $\text{m/s}$ ($54\,\text{km/h} = 15\,\text{m/s}$) and gave the deceleration in $\text{m/s}^2$ to the precision of the data.
  - fi-easy: Muunsin nopeuden yksikköön $\text{m/s}$ ($54\,\text{km/h} = 15\,\text{m/s}$) ja annoin hidastuvuuden yksikössä $\text{m/s}^2$ lähtötietojen tarkkuudella.
  - detail ennallaan: $54\,\text{km/h} = 15\,\text{m/s}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Auton hidastuvuus on $5{,}0\,\text{m/s}^2$.

**c3** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Vertaa hidastuvuutta b-kohdan suurimpaan arvoon: lepokitka ei riitä hidastamaan laatikkoa yhtä paljon kuin autoa.
- en: Compares the deceleration with the greatest value of part b: static friction is not enough to slow the crate down as much as the truck.
- fi-easy: Vertaa hidastuvuutta b-kohdan suurimpaan arvoon. Toteaa, että lepokitka ei riitä hidastamaan laatikkoa yhtä paljon kuin autoa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Vertasin hidastuvuutta b-kohdan suurimpaan arvoon ja kirjoitin, että lepokitka ei riitä hidastamaan laatikkoa yhtä paljon kuin autoa.
  - en: I compared the deceleration with the maximum from part b and wrote that static friction cannot slow the box as much as the truck.
  - fi-easy: Vertasin hidastuvuutta b-kohdan suurimpaan arvoon. Kirjoitin, että lepokitka ei riitä hidastamaan laatikkoa yhtä paljon kuin autoa.

**c4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Laatikko liukuu lavan suhteen eteenpäin eli kohti ohjaamoa.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Nimeää voimat: paino, tukivoima ja taaksepäin osoittava liukukitka; eteenpäin osoittavaa voimaa ei ole.
- en: Names the forces: weight, normal force and sliding friction pointing backwards; there is no force pointing forwards.
- fi-easy: Nimeää voimat: paino, tukivoima ja taaksepäin osoittava liukukitka. Eteenpäin osoittavaa voimaa ei ole.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Nimesin voimat: paino, tukivoima ja taaksepäin osoittava liukukitka, eikä listassani ole eteenpäin osoittavaa voimaa.
  - en: I named the forces: weight, normal force and sliding friction pointing backwards, with no forward force in my list.
  - fi-easy: Nimesin voimat: paino, tukivoima ja taaksepäin osoittava liukukitka. Eteenpäin osoittavaa voimaa ei ole.

**d2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Laskee hidastuvuuden $a = \mu g \approx 2{,}9\,\text{m/s}^2$.
- en: Calculates the deceleration $a = \mu g \approx 2.9\,\text{m/s}^2$.
- fi-easy: Laskee hidastuvuuden $a = \mu g \approx 2{,}9\,\text{m/s}^2$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin hidastuvuuden $a = \mu g \approx 2{,}9\,\text{m/s}^2$.
  - en: I calculated the deceleration $a = \mu g \approx 2.9\,\text{m/s}^2$.
  - fi-easy: Laskin hidastuvuuden $a = \mu g \approx 2{,}9\,\text{m/s}^2$.

**d3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että laatikko hidastuu vähemmän kuin auto ja jatkaa hitautensa vuoksi liikettään (Newtonin I laki), joten se liikkuu lavan suhteen eteenpäin, vaikka mikään voima ei työnnä sitä eteenpäin.
- en: Explains that the crate decelerates less than the truck and, because of its inertia, keeps on moving (Newton's first law), so it moves forwards relative to the flatbed even though no force pushes it forwards.
- fi-easy: Selittää, että laatikko hidastuu vähemmän kuin auto ja jatkaa hitautensa vuoksi liikettään eli pyrkii pitämään nopeutensa (Newtonin I laki). Siksi se liikkuu lavan suhteen eteenpäin, vaikka mikään voima ei työnnä sitä eteenpäin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että laatikko hidastuu autoa vähemmän ja liikkuu hitautensa vuoksi (Newtonin I laki) lavan suhteen eteenpäin, vaikka mikään voima ei työnnä sitä.
  - en: I wrote that the box slows less than the truck and by inertia (Newton's first law) moves forwards relative to the bed, though no force pushes it.
  - fi-easy: Kirjoitin, että laatikko hidastuu vähemmän kuin auto. Hitauden takia (Newtonin I laki) se liikkuu lavalla eteenpäin, vaikka mikään voima ei työnnä sitä.


## fy4-k4 · Liukuva puupalikka (FY4 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Kitkan negatiivinen työ kuluttaa liike-energian: $\tfrac{1}{2}mv^2 - \mu mgs = 0$, josta $\mu = \tfrac{v^2}{2gs}$. Myös liikeyhtälö ja tasaisesti kiihtyvän liikkeen yhtälöt hyväksytään.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: The negative work of friction uses up the kinetic energy: $\tfrac{1}{2}mv^2 - \mu mgs = 0$, so $\mu = \tfrac{v^2}{2gs}$. The equation of motion and the equations of uniformly accelerated motion are also accepted.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Kitkan tekemä työ on negatiivinen, ja se kuluttaa liike-energian: $\tfrac{1}{2}mv^2 - \mu mgs = 0$, josta $\mu = \tfrac{v^2}{2gs}$. Myös liikeyhtälö ja tasaisesti kiihtyvän liikkeen yhtälöt kelpaavat.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin lähtöyhtälön, jossa kitka kuluttaa liike-energian ($\tfrac{1}{2}mv^2 - \mu mgs = 0$), tai vastaavat liikeyhtälöt.
  - en: I wrote the starting equation in which friction uses up the kinetic energy ($\tfrac{1}{2}mv^2 - \mu mgs = 0$), or the equivalent equations of motion.
  - fi-easy: Kirjoitin lähtöyhtälön: kitka kuluttaa liike-energian ($\tfrac{1}{2}mv^2 - \mu mgs = 0$). Myös liikeyhtälöt käyvät.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Ratkaisin kertoimen symbolein ennen lukuarvojen sijoittamista: $\mu = \tfrac{v^2}{2gs}$.
  - en: I solved for the coefficient in symbols before substituting numbers: $\mu = \tfrac{v^2}{2gs}$.
  - fi-easy: Ratkaisin kertoimen kirjaimilla ennen kuin sijoitin lukuarvot: $\mu = \tfrac{v^2}{2gs}$.

**a2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että vaakasuoralla pinnalla tukivoima on painon suuruinen, joten $F_\mu = \mu mg$.
- en: Justifies that on a horizontal surface the normal force equals the weight, so $F_\mu = \mu mg$.
- fi-easy: Perustelee, että vaakasuoralla pinnalla tukivoima on painon suuruinen, joten $F_\mu = \mu mg$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että vaakasuoralla pinnalla tukivoima on painon suuruinen, joten $F_\mu = \mu mg$.
  - en: I wrote that on a level surface the normal force equals the weight, so $F_\mu = \mu mg$.
  - fi-easy: Kirjoitin, että vaakasuoralla pinnalla tukivoima on yhtä suuri kuin paino. Siksi $F_\mu = \mu mg$.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a4** · nyt 1 p, avain `units_precision` → 1 rasti 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $\mu \approx 0{,}25$, ei yksikköä.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $\mu \approx 0.25$, no unit.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $\mu \approx 0{,}25$. Sillä ei ole yksikköä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Annoin kitkakertoimen ilman yksikköä ja pyöristin sen lähtötietojen tarkkuuden mukaan.
  - en: I gave the friction coefficient without a unit and rounded it to the precision of the data.
  - fi-easy: Annoin kitkakertoimen ilman yksikköä. Pyöristin sen lähtötietojen tarkkuuden mukaan.
  - detail ennallaan: $\mu \approx 0{,}25$, ei yksikköä.

### Osa b (4 p; kohtia 3 → 4)

**b1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Suurin nopeus ja pienin matka antavat suurimman kertoimen, pienin nopeus ja suurin matka pienimmän.)*
- en: The uncertainty of the measurement has been estimated. *(detail: The greatest speed and the shortest distance give the greatest coefficient, the smallest speed and the greatest distance the smallest.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Suurin nopeus ja pienin matka antavat suurimman kertoimen. Pienin nopeus ja suurin matka antavat pienimmän kertoimen.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että suurin nopeus ja pienin matka antavat suurimman kertoimen.
  - en: I wrote that the largest speed and shortest distance give the largest coefficient.
  - fi-easy: Kirjoitin, että suurin nopeus ja pienin matka antavat suurimman kertoimen.
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, että pienin nopeus ja suurin matka antavat pienimmän kertoimen.
  - en: I wrote that the smallest speed and longest distance give the smallest coefficient.
  - fi-easy: Kirjoitin, että pienin nopeus ja suurin matka antavat pienimmän kertoimen.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ääriarvot $0{,}234$ ja $0{,}265$.

**b3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Ilmoittaa tuloksen muodossa $\mu = 0{,}25 \pm 0{,}02$.
- en: Gives the result in the form $\mu = 0.25 \pm 0.02$.
- fi-easy: Ilmoittaa tuloksen muodossa $\mu = 0{,}25 \pm 0{,}02$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Annoin tuloksen muodossa $\mu = 0{,}25 \pm 0{,}02$.
  - en: I gave the result as $\mu = 0.25 \pm 0.02$.
  - fi-easy: Annoin tuloksen muodossa $\mu = 0{,}25 \pm 0{,}02$.

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Vertaa suhteellisia epävarmuuksia: nopeuden $2\,\%$ ja matkan noin $2\,\%$.
- en: Compares the relative uncertainties: $2\,\%$ for the speed and about $2\,\%$ for the distance.
- fi-easy: Vertaa suhteellisia epävarmuuksia eli epävarmuuksia verrattuna mitattuihin arvoihin: nopeuden $2\,\%$ ja matkan noin $2\,\%$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Vertasin suhteellisia epävarmuuksia: nopeuden $2\,\%$ ja matkan noin $2\,\%$.
  - en: I compared the relative uncertainties: speed $2\,\%$ and distance about $2\,\%$.
  - fi-easy: Vertasin suhteellisia epävarmuuksia: nopeuden $2\,\%$ ja matkan noin $2\,\%$.

**c2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että nopeus on lausekkeessa toisessa potenssissa, joten sen vaikutus kaksinkertaistuu noin $4\,\%$:iin: nopeuden epävarmuus vaikuttaa enemmän.
- en: States that the speed is squared in the expression, so its effect doubles to about $4\,\%$: the uncertainty of the speed affects the result more.
- fi-easy: Toteaa, että nopeus on lausekkeessa toisessa potenssissa, joten sen vaikutus kaksinkertaistuu noin $4\,\%$:iin. Nopeuden epävarmuus vaikuttaa siis enemmän.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin, että nopeus on toisessa potenssissa, joten sen vaikutus on noin $4\,\%$ ja nopeuden epävarmuus vaikuttaa enemmän.
  - en: I wrote that speed appears squared, so its effect is about $4\,\%$ and the speed uncertainty matters more.
  - fi-easy: Kirjoitin, että nopeus on toisessa potenssissa. Siksi sen vaikutus on noin $4\,\%$, ja nopeuden epävarmuus vaikuttaa enemmän.

**c3** · nyt 1 p, oma teksti (experiment) → 1 rasti 1 p

Nykyinen:
- fi: Ehdottaa nopeuden mittauksen parantamista, esimerkiksi valoportin katkaisijan pituuden tarkempaa mittausta, toistoja tai videoanalyysiä.
- en: Suggests improving the measurement of the speed, for example by measuring the length of the interrupter of the light gate more accurately, by repeating the measurement or by video analysis.
- fi-easy: Ehdottaa nopeuden mittauksen parantamista. Esimerkiksi valoportin katkaisijan (valoportin ohi kulkevan levyn) pituuden tarkempi mittaus, toistot tai videoanalyysi käyvät.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Ehdotin tavan mitata nopeus tarkemmin, esimerkiksi valoportin katkaisijan tarkemman pituusmittauksen, toistot tai videoanalyysin.
  - en: I suggested a way to measure the speed more precisely, for example measuring the light-gate flag more accurately, repeats or video analysis.
  - fi-easy: Ehdotin, miten nopeuden voisi mitata tarkemmin, esimerkiksi mittaamalla valoportin katkaisijan pituuden tarkemmin, toistamalla mittauksen tai videoanalyysillä.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Ennustaa saman liukumismatkan, noin $0{,}46\,\text{m}$.
- en: Predicts the same sliding distance, about $0.46\,\text{m}$.
- fi-easy: Ennustaa saman liukumismatkan, noin $0{,}46\,\text{m}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin ennusteeksi saman liukumismatkan, noin $0{,}46\,\text{m}$.
  - en: I wrote as my prediction the same sliding distance, about $0.46\,\text{m}$.
  - fi-easy: Kirjoitin ennusteeksi saman liukumismatkan, noin $0{,}46\,\text{m}$.

**d2** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Perustelee: sekä liike-energia että kitkavoima kaksinkertaistuvat, joten massa ei vaikuta matkaan.
- en: Justifies: both the kinetic energy and the force of friction double, so the mass does not affect the distance.
- fi-easy: Perustelee: sekä liike-energia että kitkavoima kaksinkertaistuvat, joten massa ei vaikuta matkaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin syyksi, että sekä liike-energia että kitkavoima kaksinkertaistuvat, joten massa ei vaikuta matkaan.
  - en: I wrote that both the kinetic energy and the friction force double, so the mass does not affect the distance.
  - fi-easy: Kirjoitin syyn: liike-energia ja kitkavoima kaksinkertaistuvat molemmat. Siksi massa ei vaikuta matkaan.

**d3** · nyt 1 p, avain `assumptions` → 1 rasti 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Kitkakerroin ei riipu tukivoimasta, ja pinnat pysyvät samoina.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: The coefficient of friction does not depend on the normal force, and the surfaces stay the same.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Kitkakerroin ei riipu tukivoimasta, ja pinnat pysyvät samoina.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin oletukseksi, että kitkakerroin ei riipu tukivoimasta ja pinnat pysyvät samoina, ja että muuten matka voisi poiketa ennusteesta.
  - en: I wrote as my assumption that the friction coefficient does not depend on the normal force and the surfaces stay the same, and that otherwise the distance could differ from the prediction.
  - fi-easy: Kirjoitin oletuksen: kitkakerroin ei riipu tukivoimasta ja pinnat pysyvät samoina. Muuten matka voisi olla eri kuin ennuste.
  - detail ennallaan: Kitkakerroin ei riipu tukivoimasta, ja pinnat pysyvät samoina.


## fy4-k5 · Junavaunujen kytkeminen (FY4 esimerkkikoe)

### Osa a (4 p; kohtia 3 → 4)

**a1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Liikemäärä säilyy, koska ulkoiset voimat kumoavat toisensa: $m_\text{A}v_\text{A} = (m_\text{A} + m_\text{B})u$.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: Momentum is conserved because the external forces cancel: $m_\text{A}v_\text{A} = (m_\text{A} + m_\text{B})u$.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Liikemäärä säilyy eli pysyy samana, koska ulkoiset voimat kumoavat toisensa: $m_\text{A}v_\text{A} = (m_\text{A} + m_\text{B})u$.)*

Ehdotus:
- ☐ rasti 1 (avain `equation`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: $m_\text{A}v_\text{A} = (m_\text{A} + m_\text{B})u$)*
  - en: *(detail: $m_\text{A}v_\text{A} = (m_\text{A} + m_\text{B})u$)*
  - fi-easy: *(detail: $m_\text{A}v_\text{A} = (m_\text{A} + m_\text{B})u$)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Kirjoitin, että liikemäärä säilyy, koska vaunuihin vaikuttavat ulkoiset voimat kumoavat toisensa.
  - en: I wrote that momentum is conserved because the external forces on the wagons cancel each other.
  - fi-easy: Kirjoitin, että liikemäärä säilyy, koska vaunuihin vaikuttavat ulkoiset voimat kumoavat toisensa.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $u = 0{,}60\,\text{m/s}$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E_\text{k} = \tfrac{1}{2}mv^2$ ennen ja jälkeen; muutos on niiden erotus.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $27\,\text{kJ}$ ennen ja $10{,}8\,\text{kJ}$ jälkeen.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\Delta E \approx 16\,\text{kJ}$.

**b4** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Energia muuttuu kytkimen ja puskurien muodonmuutokseksi, sisäenergiaksi (vaunut ja puskurit lämpenevät) ja ääneksi.
- en: The energy is changed into deformation of the coupling and the buffers, internal energy (the wagons and buffers warm up) and sound.
- fi-easy: Energia muuttuu kytkimen ja puskurien muodonmuutokseksi (ne painuvat kasaan tai venyvät), sisäenergiaksi (vaunut ja puskurit lämpenevät) ja ääneksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että energiaa muuttuu kytkimen ja puskurien muodonmuutokseksi, sisäenergiaksi (lämpeneminen) ja ääneksi.
  - en: I wrote that energy changes into deformation of the coupling and buffers, internal energy (they warm up) and sound.
  - fi-easy: Kirjoitin, että energiaa muuttuu kytkimen ja puskurien muodonmuutokseksi, sisäenergiaksi (ne lämpenevät) ja ääneksi.

### Osa c (4 p; kohtia 3 → 4)

**c1** · nyt 2 p, oma teksti (transfer) → 2 rastia à 1 p

Nykyinen:
- fi: Käyttää impulssiperiaatetta: vaunuun B kohdistuvan voiman impulssi on vaunun B liikemäärän muutos $21\,600\,\text{N}\cdot\text{s}$.
- en: Uses the impulse–momentum principle: the impulse of the force on wagon B is the change in the momentum of wagon B, $21\,600\,\text{N}\cdot\text{s}$.
- fi-easy: Käyttää impulssiperiaatetta eli voiman impulssi on yhtä suuri kuin liikemäärän muutos. Vaunuun B vaikuttavan voiman impulssi on vaunun B liikemäärän muutos, joka on $21\,600\,\text{N}\cdot\text{s}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin impulssiperiaatetta: vaunuun B kohdistuvan voiman impulssi on vaunun B liikemäärän muutos.
  - en: I used the impulse–momentum principle: the impulse of the force on wagon B equals the change in wagon B's momentum.
  - fi-easy: Käytin impulssiperiaatetta: vaunuun B kohdistuvan voiman impulssi on vaunun B liikemäärän muutos.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Laskin vaunun B liikemäärän muutoksen $21\,600\,\text{N}\cdot\text{s}$.
  - en: I calculated wagon B's change in momentum, $21\,600\,\text{N}\cdot\text{s}$.
  - fi-easy: Laskin, kuinka paljon vaunun B liikemäärä muuttuu: $21\,600\,\text{N}\cdot\text{s}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F = \tfrac{\Delta p}{\Delta t}$.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F \approx 27\,\text{kN}$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Nopeuden muutokset ovat A: $-0{,}90\,\text{m/s}$ ja B: $+0{,}60\,\text{m/s}$.
- en: The changes in speed are A: $-0.90\,\text{m/s}$ and B: $+0.60\,\text{m/s}$.
- fi-easy: Nopeuden muutokset ovat A: $-0{,}90\,\text{m/s}$ ja B: $+0{,}60\,\text{m/s}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin nopeuden muutokset: A $-0{,}90\,\text{m/s}$ ja B $+0{,}60\,\text{m/s}$.
  - en: I wrote the changes in speed: A $-0.90\,\text{m/s}$ and B $+0.60\,\text{m/s}$.
  - fi-easy: Kirjoitin nopeuden muutokset: A $-0{,}90\,\text{m/s}$ ja B $+0{,}60\,\text{m/s}$.

**d2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Newtonin III lain mukaan vaunut kohdistavat toisiinsa yhtä suuret ja vastakkaissuuntaiset voimat yhtä pitkän ajan, joten impulssit ovat yhtä suuret ja vastakkaiset.
- en: By Newton's third law the wagons exert forces of equal magnitude and opposite direction on each other for the same length of time, so the impulses are equal and opposite.
- fi-easy: Newtonin III lain mukaan vaunut kohdistavat toisiinsa yhtä suuret ja vastakkaissuuntaiset voimat yhtä pitkän ajan. Siksi impulssit ovat yhtä suuret ja vastakkaiset.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että Newtonin III lain mukaan voimat ovat yhtä suuret ja vastakkaiset yhtä pitkän ajan, joten impulssit ovat yhtä suuret ja vastakkaiset.
  - en: I wrote that by Newton's third law the forces are equal and opposite for an equal time, so the impulses are equal and opposite.
  - fi-easy: Kirjoitin, että Newtonin III lain mukaan voimat ovat yhtä suuret ja vastakkaiset yhtä kauan. Siksi impulssit ovat yhtä suuret ja vastakkaiset.

**d3** · nyt 1 p, oma teksti (communication) → 1 rasti 1 p

Nykyinen:
- fi: Sama impulssi muuttaa raskaamman vaunun nopeutta vähemmän (Newtonin II laki, $\Delta v = \tfrac{I}{m}$), joten nopeuksien muutokset ovat kääntäen verrannolliset massoihin.
- en: The same impulse changes the speed of the heavier wagon less (Newton's second law, $\Delta v = \tfrac{I}{m}$), so the changes in speed are inversely proportional to the masses.
- fi-easy: Sama impulssi muuttaa raskaamman vaunun nopeutta vähemmän (Newtonin II laki, $\Delta v = \tfrac{I}{m}$). Siksi nopeuksien muutokset ovat kääntäen verrannolliset massoihin (kun massa on suurempi, nopeuden muutos on pienempi samassa suhteessa).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että sama impulssi muuttaa raskaamman vaunun nopeutta vähemmän (Newtonin II laki, $\Delta v = \tfrac{I}{m}$), joten nopeuden muutokset ovat kääntäen verrannolliset massoihin.
  - en: I wrote that the same impulse changes the heavier wagon's speed less (Newton's second law, $\Delta v = \tfrac{I}{m}$), so the speed changes are inversely proportional to the masses.
  - fi-easy: Kirjoitin, että sama impulssi muuttaa raskaamman vaunun nopeutta vähemmän (Newtonin II laki, $\Delta v = \tfrac{I}{m}$). Nopeuden muutokset ovat kääntäen verrannolliset massoihin.


## fy4-k6 · Pystyhyppy voimalevyltä (FY4 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Levossa opiskelijaan vaikuttavat paino ja levyn tukivoima kumoavat toisensa (Newtonin I laki), joten $N = G$.
- en: At rest the weight and the normal force of the plate acting on the student cancel (Newton's first law), so $N = G$.
- fi-easy: Levossa opiskelijaan vaikuttava paino ja levyn tukivoima kumoavat toisensa eli ovat yhtä suuret ja vastakkaiset (Newtonin I laki). Siksi $N = G$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että levossa paino ja levyn tukivoima kumoavat toisensa (Newtonin I laki), joten $N = G$.
  - en: I wrote that at rest the weight and the plate's normal force cancel (Newton's first law), so $N = G$.
  - fi-easy: Kirjoitin, että levossa paino ja levyn tukivoima kumoavat toisensa (Newtonin I laki). Siksi $N = G$.

**a2** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Levyn lukema on opiskelijan levyyn kohdistama voima, joka on Newtonin III lain mukaan yhtä suuri kuin tukivoima.
- en: The reading of the plate is the force of the student on the plate, which by Newton's third law is equal to the normal force.
- fi-easy: Levyn lukema on voima, jolla opiskelija painaa levyä. Newtonin III lain mukaan se on yhtä suuri kuin levyn tukivoima.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että levyn lukema on opiskelijan levyyn kohdistama voima, joka on Newtonin III lain mukaan tukivoiman suuruinen.
  - en: I wrote that the plate reading is the force the student exerts on the plate, equal to the normal force by Newton's third law.
  - fi-easy: Kirjoitin, että levyn lukema on voima, jolla opiskelija painaa levyä. Newtonin III lain mukaan se on yhtä suuri kuin tukivoima.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $m = \tfrac{G}{g} \approx 70{,}0\,\text{kg}$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**b2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Pisteet on yhdistetty sileällä käyrällä, koska voima muuttuu jatkuvasti.

**b4** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Painon viiva on kohdassa $687\,\text{N}$ koko ponnistuksen ajan.
- en: The line of the weight is at $687\,\text{N}$ throughout the push-off.
- fi-easy: Painon viiva on kohdassa $687\,\text{N}$ koko ponnistuksen ajan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Piirsin painoa vastaavan vaakasuoran viivan kohtaan $687\,\text{N}$ koko ponnistuksen ajalle.
  - en: I drew the horizontal line for the weight at $687\,\text{N}$ over the whole push-off.
  - fi-easy: Piirsin painon viivan kohtaan $687\,\text{N}$ koko ponnistuksen ajalle.

### Osa c (5 p; kohtia 5 → 5)

**c1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää impulssiperiaatetta: kokonaisvoiman $F - G$ impulssi on liikemäärän muutos, ja alkunopeus on nolla.
- en: Uses the impulse–momentum principle: the impulse of the net force $F - G$ is the change in momentum, and the initial speed is zero.
- fi-easy: Käyttää impulssiperiaatetta: kokonaisvoiman $F - G$ impulssi on yhtä suuri kuin liikemäärän muutos. Alkunopeus on nolla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin impulssiperiaatetta: kokonaisvoiman $F - G$ impulssi on liikemäärän muutos, ja alkunopeus on nolla.
  - en: I used the impulse–momentum principle: the impulse of the net force $F - G$ equals the change in momentum, with zero initial speed.
  - fi-easy: Käytin impulssiperiaatetta: kokonaisvoiman $F - G$ impulssi on liikemäärän muutos. Alkunopeus on nolla.

**c2** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Arvioi käyrän ja aika-akselin väliin jäävän pinta-alan, noin $447\,\text{N}\cdot\text{s}$, esimerkiksi puolisuunnikkailla tai ruutuja laskemalla.
- en: Estimates the area between the curve and the time axis, about $447\,\text{N}\cdot\text{s}$, for example with trapezoids or by counting squares.
- fi-easy: Arvioi käyrän ja aika-akselin väliin jäävän pinta-alan, noin $447\,\text{N}\cdot\text{s}$. Arvion voi tehdä esimerkiksi puolisuunnikkailla tai ruutuja laskemalla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Laskin käyrän ja aika-akselin välisen pinta-alan, noin $447\,\text{N}\cdot\text{s}$, esimerkiksi puolisuunnikkailla tai ruutuja laskemalla.
  - en: I calculated the area between the curve and the time axis, about $447\,\text{N}\cdot\text{s}$, for example with trapezoids or by counting squares.
  - fi-easy: Laskin käyrän ja aika-akselin välisen pinta-alan, noin $447\,\text{N}\cdot\text{s}$. Käytin esimerkiksi puolisuunnikkaita tai laskin ruutuja.

**c3** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Vähentää painon impulssin $687\,\text{N} \cdot 0{,}40\,\text{s} \approx 275\,\text{N}\cdot\text{s}$ tai laskee suoraan käyrän ja painon viivan välisen alueen, lopun alue negatiivisena.
- en: Subtracts the impulse of the weight $687\,\text{N} \cdot 0.40\,\text{s} \approx 275\,\text{N}\cdot\text{s}$, or directly calculates the area between the curve and the line of the weight, with the area at the end counted as negative.
- fi-easy: Vähentää painon impulssin $687\,\text{N} \cdot 0{,}40\,\text{s} \approx 275\,\text{N}\cdot\text{s}$. Vaihtoehtoisesti hän laskee suoraan käyrän ja painon viivan välisen alueen, ja lopun alue lasketaan negatiiviseksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Vähensin painon impulssin $275\,\text{N}\cdot\text{s}$ tai laskin käyrän ja painon viivan välisen alueen niin, että lopun alue on negatiivinen.
  - en: I subtracted the weight's impulse of $275\,\text{N}\cdot\text{s}$, or took the area between the curve and the weight line with the end region negative.
  - fi-easy: Vähensin painon impulssin $275\,\text{N}\cdot\text{s}$ tai laskin käyrän ja painon viivan välisen alueen. Lopun alue on negatiivinen.

**c4** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v = \tfrac{I}{m}$.

**c5** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 2{,}5\,\text{m/s}$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Mekaanisen energian säilyminen $\tfrac{1}{2}mv^2 = mgh$, kun ilmanvastus on merkityksetön; korkeus lasketaan opiskelijan omasta c-kohdan nopeudesta.

**d2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $h \approx 0{,}31\,\text{m}$.

### Osa e (5 p; kohtia 5 → 5)

**e1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää lentoajan puolikasta nousuaikana, koska liike on symmetrinen: $h = \tfrac{1}{2}g\left(\tfrac{t}{2}\right)^2$.
- en: Uses half of the flight time as the rise time because the motion is symmetric: $h = \tfrac{1}{2}g\left(\tfrac{t}{2}\right)^2$.
- fi-easy: Käyttää lentoajan puolikasta nousuaikana, koska liike on symmetrinen eli nousu ja lasku kestävät yhtä kauan: $h = \tfrac{1}{2}g\left(\tfrac{t}{2}\right)^2$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin lentoajan puolikasta nousuaikana symmetrian vuoksi: $h = \tfrac{1}{2}g\left(\tfrac{t}{2}\right)^2$.
  - en: I used half of the flight time as the rise time because the motion is symmetrical: $h = \tfrac{1}{2}g\left(\tfrac{t}{2}\right)^2$.
  - fi-easy: Käytin nousuaikana puolta lentoajasta, koska liike on symmetrinen: $h = \tfrac{1}{2}g\left(\tfrac{t}{2}\right)^2$.

**e2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $h \approx 0{,}29\,\text{m}$.

**e3** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Yhden kuvan epävarmuus $\tfrac{1}{30}\,\text{s} \approx 0{,}03\,\text{s}$ lentoajassa muuttaa korkeutta noin $0{,}04\,\text{m}$ eli noin $14\,\%$.

**e4** · 1 p · avain `error_sources`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Voimalevyn tuloksessa virhettä aiheuttavat harva mittausväli ja pinta-alan arvio; pieni virhe kertautuu, koska kokonaisvoiman impulssi on kahden suuren luvun erotus.

**e5** · nyt 1 p, avain `conclusion` → 1 rasti 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Tulokset $0{,}31\,\text{m}$ ja $0{,}29\,\text{m}$ sopivat yhteen epävarmuuksien rajoissa; perusteltu ehdotus, esimerkiksi tiheämpi mittausväli tai suurempi kuvanopeus.)*
- en: The conclusion answers the question and is based on the data. *(detail: The results $0.31\,\text{m}$ and $0.29\,\text{m}$ agree within the uncertainties; a justified suggestion, for example a shorter measurement interval or a higher frame rate.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Tulokset $0{,}31\,\text{m}$ ja $0{,}29\,\text{m}$ sopivat yhteen epävarmuuksien rajoissa. Lisäksi vastaus esittää perustellun ehdotuksen, esimerkiksi tiheämmän mittausvälin tai suuremman kuvanopeuden.)*

Ehdotus:
- ☐ rasti 1 (avain `conclusion`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: Tulokset $0{,}31\,\text{m}$ ja $0{,}29\,\text{m}$ sopivat yhteen epävarmuuksien rajoissa; ehdotus, jonka syy on kirjoitettu, esimerkiksi tiheämpi mittausväli tai suurempi kuvanopeus.)*
  - en: *(detail: The results $0.31\,\text{m}$ and $0.29\,\text{m}$ agree within the uncertainties; a suggestion with its reason written, for example a shorter sampling interval or a higher frame rate.)*
  - fi-easy: *(detail: Tulokset $0{,}31\,\text{m}$ ja $0{,}29\,\text{m}$ sopivat yhteen epävarmuuksien rajoissa. Ehdotus, jonka syy on kirjoitettu, esimerkiksi tiheämpi mittausväli tai suurempi kuvanopeus.)*


## fy4-k7 · Pyöräilykypärän iskutesti (FY4 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Mekaanisen energian säilyminen $mgh = \tfrac{1}{2}mv^2$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 5{,}4\,\text{m/s}$.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: $\Delta t = 9{,}0\,\text{ms}$.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: $\Delta t = 9.0\,\text{ms}$.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: $\Delta t = 9{,}0\,\text{ms}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin kuvaajasta pysähtymisajan $\Delta t = 9{,}0\,\text{ms}$.
  - en: I read the stopping time $\Delta t = 9.0\,\text{ms}$ from the graph.
  - fi-easy: Luin kuvaajasta pysähtymisajan $\Delta t = 9{,}0\,\text{ms}$.
  - detail ennallaan: $\Delta t = 9{,}0\,\text{ms}$.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $a = \tfrac{\Delta v}{\Delta t}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $9{,}0\,\text{ms} = 0{,}0090\,\text{s}$; $a \approx 600\,\text{m/s}^2$.

**b4** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Kiihtyvyys ei ole vakio: se on alussa ja lopussa pieni, joten keskiarvo on pienempi kuin huippuarvo $950\,\text{m/s}^2$.
- en: The acceleration is not constant: it is small at the beginning and at the end, so the average is smaller than the peak value $950\,\text{m/s}^2$.
- fi-easy: Kiihtyvyys ei ole vakio. Se on alussa ja lopussa pieni, joten keskiarvo on pienempi kuin huippuarvo $950\,\text{m/s}^2$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Kirjoitin, että kiihtyvyys ei ole vakio vaan alussa ja lopussa pieni, joten keskiarvo on huippuarvoa $950\,\text{m/s}^2$ pienempi.
  - en: I wrote that the acceleration is not constant but small at the start and end, so the average is below the peak of $950\,\text{m/s}^2$.
  - fi-easy: Kirjoitin, että kiihtyvyys ei pysy samana: alussa ja lopussa se on pieni. Siksi keskiarvo on pienempi kuin huippuarvo $950\,\text{m/s}^2$.

### Osa c (4 p; kohtia 3 → 4)

**c1** · nyt 2 p, avain `fbd_equations` → 2 rastia à 1 p

Nykyinen:
- fi: Liikeyhtälöt on muodostettu voimakuviosta: akselit ja positiivinen suunta on valittu, ja etumerkit ovat oikein. *(detail: Päämalliin vaikuttavat paino alaspäin ja kypärän voima ylöspäin. Kun positiivinen suunta on ylös, $F - G = ma$.)*
- en: The equations of motion come from the free-body diagram: the axes and the positive direction are chosen, and the signs are right. *(detail: The weight acts on the headform downwards and the force of the helmet upwards. With up as the positive direction, $F - G = ma$.)*
- fi-easy: Liikeyhtälöt on tehty voimakuviosta. Akselit ja positiivinen suunta on valittu, ja etumerkit ovat oikein. *(detail: Päämalliin vaikuttavat paino alaspäin ja kypärän voima ylöspäin. Kun positiivinen suunta on ylös, $F - G = ma$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin tai piirsin, että päämalliin vaikuttavat paino alaspäin ja kypärän voima ylöspäin.
  - en: I wrote or drew that the weight acts downwards and the helmet's force upwards on the headform.
  - fi-easy: Kirjoitin tai piirsin, että päämalliin vaikuttavat paino alaspäin ja kypärän voima ylöspäin.
- ☐ rasti 2 (avain `fbd_equations`, teksti jaettujen avainten taulukossa; uusi detail)
  - fi: *(detail: $F - G = ma$, kun positiivinen suunta on ylös.)*
  - en: *(detail: $F - G = ma$ with up as positive.)*
  - fi-easy: *(detail: $F - G = ma$, kun ylöspäin on positiivinen.)*

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F \approx 3{,}1\,\text{kN}$, noin $60$ kertaa päämallin paino.

### Osa d (5 p; kohtia 5 → 5)

**d1** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Valitsee mallin: kun nopeus $v$ pysähtyy matkalla $s$, keskimääräinen kiihtyvyys on $\tfrac{v^2}{2s}$, joten se on kääntäen verrannollinen painumaan.
- en: Chooses a model: when speed $v$ is stopped over a distance $s$, the average acceleration is $\tfrac{v^2}{2s}$, so it is inversely proportional to the compression.
- fi-easy: Valitsee mallin: kun nopeus $v$ pysähtyy matkalla $s$, keskimääräinen kiihtyvyys on $\tfrac{v^2}{2s}$. Siksi se on kääntäen verrannollinen painumaan (kun painuma pienenee, kiihtyvyys kasvaa samassa suhteessa).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Käytin mallia, jossa nopeus $v$ pysähtyy matkalla $s$: keskimääräinen kiihtyvyys $\tfrac{v^2}{2s}$ on kääntäen verrannollinen painumaan.
  - en: I used the model in which speed $v$ is stopped over a distance $s$: the average acceleration $\tfrac{v^2}{2s}$ is inversely proportional to the compression.
  - fi-easy: Käytin mallia, jossa nopeus $v$ pysähtyy matkalla $s$. Keskimääräinen kiihtyvyys $\tfrac{v^2}{2s}$ on kääntäen verrannollinen painumaan.

**d2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ohuemman kypärän keskimääräinen kiihtyvyys on noin $1500\,\text{m/s}^2$.

**d3** · nyt 1 p, oma teksti (graph) → 1 rasti 1 p

Nykyinen:
- fi: Käyttää mitatun kuvaajan huippuarvon ja keskimääräisen kiihtyvyyden suhdetta, noin $1{,}6$, (puolisinikaarelle tarkasti $\tfrac{\pi}{2} \approx 1{,}57$), tai kertoo huippuarvon painumien suhteella $2{,}4$.
- en: Uses the ratio of the peak value to the average acceleration of the measured graph, about $1.6$ (for a half sine wave exactly $\tfrac{\pi}{2} \approx 1.57$), or multiplies the peak value by the ratio of the compressions, $2.4$.
- fi-easy: Käyttää mitatun kuvaajan huippuarvon ja keskimääräisen kiihtyvyyden suhdetta, joka on noin $1{,}6$ (puolisinikaarelle tarkasti $\tfrac{\pi}{2} \approx 1{,}57$). Vaihtoehtoisesti hän kertoo huippuarvon painumien suhteella $2{,}4$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Käytin huippuarvon ja keskimääräisen kiihtyvyyden suhdetta, noin $1{,}6$, tai kerroin huippuarvon painumien suhteella $2{,}4$.
  - en: I used the ratio of the peak to the average acceleration, about $1.6$, or multiplied the peak by the compression ratio $2.4$.
  - fi-easy: Käytin huippuarvon ja keskikiihtyvyyden suhdetta, noin $1{,}6$, tai kerroin huippuarvon painumien suhteella $2{,}4$.

**d4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Huippuarvo on noin $2300\,\text{m/s}^2$.

**d5** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kypärä läpäisee iskutestin niukasti, noin $7\,\%$:n marginaalilla, mikä on pieni mallin ja mittauksen epävarmuuteen verrattuna.

### Osa e (4 p; kohtia 4 → 4)

**e1** · nyt 1 p, oma teksti (concept) → 1 rasti 1 p

Nykyinen:
- fi: Kasaan painunut vaahtomuovi ei palaudu, joten seuraavassa iskussa painuma jää lyhyemmäksi ja kiihtyvyys ja voima kasvavat, kuten d-kohdassa.
- en: Foam that has been compressed does not recover, so in the next impact the compression is shorter and the acceleration and force are greater, as in part d.
- fi-easy: Kasaan painunut vaahtomuovi ei palaudu ennalleen. Siksi seuraavassa iskussa painuma jää lyhyemmäksi, ja kiihtyvyys ja voima kasvavat, kuten d-kohdassa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että kasaan painunut vaahtomuovi ei palaudu, joten seuraavassa iskussa painuma on lyhyempi ja kiihtyvyys ja voima suuremmat.
  - en: I wrote that crushed foam does not recover, so in the next impact the compression is shorter and the acceleration and force are larger.
  - fi-easy: Kirjoitin, että painunut vaahtomuovi ei palaudu. Seuraavassa iskussa painuma on lyhyempi, joten kiihtyvyys ja voima kasvavat.

**e2** · nyt 1 p, oma teksti (math) → 1 rasti 1 p

Nykyinen:
- fi: Jos pää osuisi seinään kohtisuoraan koko etenemisnopeudella $25\,\text{km/h} \approx 6{,}9\,\text{m/s}$, liike-energia olisi noin $(6{,}9 : 5{,}4)^2 \approx 1{,}6$-kertainen testiin verrattuna. Pään todellinen törmäysnopeus ei kuitenkaan ole automaattisesti sama kuin etenemisnopeus.
- en: If the head hit the wall perpendicularly at the whole forward speed of $25\,\text{km/h} \approx 6.9\,\text{m/s}$, the kinetic energy would be about $(6.9 : 5.4)^2 \approx 1.6$ times that of the test. However, the real impact speed of the head is not automatically the same as the forward speed.
- fi-easy: Jos pää osuisi seinään kohtisuoraan eli suoraan päin koko etenemisnopeudella $25\,\text{km/h} \approx 6{,}9\,\text{m/s}$, liike-energia olisi noin $(6{,}9 : 5{,}4)^2 \approx 1{,}6$-kertainen testiin verrattuna. Pään todellinen törmäysnopeus ei kuitenkaan ole automaattisesti sama kuin etenemisnopeus.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Vertasin liike-energioita: kohtisuorassa iskussa nopeudella $6{,}9\,\text{m/s}$ se olisi noin $1{,}6$-kertainen testiin verrattuna, ja kirjoitin, että todellinen törmäysnopeus voi poiketa.
  - en: I compared kinetic energies: a head-on impact at $6.9\,\text{m/s}$ would give about $1.6$ times the test's, and wrote that the real impact speed may differ.
  - fi-easy: Vertasin liike-energioita: suorassa iskussa nopeudella $6{,}9\,\text{m/s}$ energia olisi noin $1{,}6$-kertainen testiin verrattuna. Kirjoitin, että todellinen törmäysnopeus voi olla eri.

**e3** · nyt 1 p, oma teksti (transfer) → 1 rasti 1 p

Nykyinen:
- fi: Vaahtomuovi voi painua pohjaan asti, jolloin kiihtyvyys kasvaa jyrkästi: testi on vähimmäisvaatimus eikä takaa suojaa suuremmissa nopeuksissa.
- en: The foam can be compressed all the way to the bottom, in which case the acceleration rises sharply: the test is a minimum requirement and does not guarantee protection at higher speeds.
- fi-easy: Vaahtomuovi voi painua pohjaan asti, jolloin kiihtyvyys kasvaa jyrkästi. Testi on vähimmäisvaatimus eikä takaa suojaa suuremmissa nopeuksissa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että vaahtomuovi voi painua pohjaan, jolloin kiihtyvyys kasvaa jyrkästi, joten testi on vähimmäisvaatimus eikä takaa suojaa suuremmissa nopeuksissa.
  - en: I wrote that the foam can bottom out, making the acceleration rise steeply, so the test is a minimum requirement and does not guarantee protection at higher speeds.
  - fi-easy: Kirjoitin, että vaahtomuovi voi painua pohjaan, jolloin kiihtyvyys kasvaa jyrkästi. Testi on vähimmäisvaatimus eikä takaa suojaa suuremmissa nopeuksissa.

**e4** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Testissä isku on suora ja päämalli jäykkä; onnettomuudessa vartalo, niska, pään kiertoliike ja iskukulma muuttavat tilannetta.

