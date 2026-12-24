# Itsearviointi rastein, FY7 ja FY8: tekstiehdotus (työjono 50.9 ja 50.10, vaihe 1)

Pelkkä ehdotus opettajalle. Mitään sisältöä, sivua tai jaettua tiedostoa ei ole muutettu. Perusta: suunnitelma
[`../2026-12-05-itsearviointi-rastein-suunnitelma.md`](../2026-12-05-itsearviointi-rastein-suunnitelma.md) ja B 247
(`docs/hyvaksynnat.md`); muoto on sama kuin FY1–FY2:n ehdotuksessa (#1789). Lähtötekstit: `main` 2026-12-22 (commit 3af5b7bc).
Avoimet #1339 (FY7) ja #1752 (FY8) eivät muuta näiden kurssien `sovella`- eivätkä `koe`-kansion `tasks.json`-tiedostoja, vain
`solutions.md`-tiedostoja, joita tämä ehdotus ei koske.

## Luettava tästä

- **Säännöt:** yksi rasti = yksi teko, jonka opiskelija voi todeta omasta ratkaisustaan; minä-muoto menneessä; jokainen rasti 1 p;
  jokaisen osan ja tehtävän pistesumma on sama kuin nyt (tarkistettu koneellisesti, taulukko lopussa tätä johdantoa).
- **Määrät:** FY7 168 kohtaa → 183 rastia (15 kahden pisteen kohtaa jaetaan), FY8 172 → 184 (12 jaetaan). Tehtäviä,
  joissa on pisteytettäviä kohtia: 22. Kohtakohtainen uusi teksti: 130 kohtaa; lisäksi 7 avainkohdan `detail` muuttuu.
  Monivalintatehtäviin (fy7-k1, fy8-k1) ei tule muutoksia.
- **Jaetut avaimet** (12 käytössä FY7:ssä ja FY8:ssa) tekee 50.2; sanamuodot ovat alla olevassa taulukossa.
  Kohdista, joiden avain säilyy, näkyy vain yksi rivi.
- **Jaettu kohta** saa `tag`-arvoksi avaimensa osaamisalueen (`competencies.json`), joten osaamisalueiden pisteet eivät muutu.
- **`detail`** säilyy, ellei siinä ole arviointiverbiä, ellei jako siirrä sen sisältöä rastille tai ellei uusi teksti lyhene sen avulla.
- **Ei tässä:** käyttöliittymätekstit (suunnitelman kohta 3.2) ja `### Hyväksytään myös` -rivien nimeäminen rasteihin
  (tehdään kurssi-PR:ssä).

## Erillinen lista: jaot, jotka eivät onnistu ilman pisteytyksen muutosta

**Varsinaisia tapauksia ei ole:** yksikään 15 + 12 kahden pisteen kohdasta ei vaadi pistesumman muutosta. Seuraavissa
jälkimmäinen rasti vaatii kuitenkin jotain, mitä nykyinen ohje ei sano erikseen, tai jako on heikko. Jos ehdotettua rastia ei
hyväksytä, jako ei onnistu ilman pisteytyksen muutosta.

| kohta | ongelma | suositus |
|---|---|---|
| fy8-k3 b, `graph_read` 2 p | Toinen puolittuminen on nykyisessä `detail`-tekstissä vain tarkistuksena. | Hyväksy rasti; laskentaohjelman sovitus käy tarkistukseksi. |
| fy8-k3 a, `graph_fit` 2 p | Heikko jako: arvo 800 seuraa yleensä ensimmäisestä rastista. | Hyväksy: toinen rasti vaatii sileän, alaspäin kuperan käyrän (tai suoran $\ln N$ -kuvaajassa). |
| fy8-k4 b, `calculation` 2 p | Suoraan erotukset laskenut ei ole välttämättä kirjoittanut välivaihetta. | Hyväksy; rastit käyvät sekä massa- että sidosenergiareitille. |
| fy7-k5 b, `uncertainty` 2 p | Prosentit ovat jatkolasku nanometriarvoista. | Hyväksy: kertalukujen vertailu on osan kysymys. |
| fy8-k6 e, `uncertainty` 2 p | Suhteellinen epävarmuus on yksi jakolasku lisää. | Hyväksy: sitä kysytään tehtävässä erikseen. |
| fy7-k6 d, `assumptions` 2 p | Ohje sanoo "oletuksia" mutta ei lukumäärää; rasti vaatii kaksi. | Hyväksy kaksi oletusta. |
| fy8-k7 e, `conclusion` 2 p | 4,5 h:n lasku on nyt `detail`-tekstin "huomioi". | Hyväksy: tehtävä pyytää perustelemaan laskulla; jäljellä oleva osuus tai tarvittava määrä käy. |
| fy8-k2 d, `error_sources` 2 p | Nykyinen ohje antaa väärän suunnan lähteelle enintään 1 p. | Hyväksy: rasti 1 on lähde, joka vie pisteet mallin alle, rasti 2 vaikutus kulmakertoimeen ja $h$:hon. |

## Jaettu teksti ei sovi tehtävään: oma teksti ehdotettu

Näissä avaimen uusi teksti vaatisi enemmän tai muuta kuin tehtävä, joten opiskelija ei voisi rastittaa oikeaa suoritusta. Kohdan
`tag` on avaimen osaamisalue.

- `graph_read`: fy7-s2 a1, fy7-s4 a1, fy7-k4 a1 (luetaan jakso, huippuarvo tai spektrin huippu, ei suoraa); fy8-s3 b4
  (leikkauskohdan voi lukea suoraan); fy7-k2 b2, fy7-k7 b2, fy8-k6 c1 (laskentaohjelman sovitus käy).
- `error_sources`: fy7-s4 d2, fy7-k7 c3, fy8-s3 c2 (tehtävä kysyy yhtä syytä; jaettu teksti vaatii useita virhelähteitä).
- `units_precision`: fy8-s4 b3, fy8-s5 a4, fy8-k7 a3 (yksikötön vastaus tai prosentti; vain pyöristys).
- `reasonableness`: fy8-s2 b4 (tehtävä kysyy plutonium-238:n osuutta, ei vertailua tuttuun arvoon).
- `uncertainty`: fy8-k3 d2 (jaettu teksti menisi päällekkäin kohdan d1 kanssa).

## Avoimet kysymykset

1. **Omat tekstit jaetun avaimen tilalle** (lista yllä). Suositus: hyväksy. Toinen tapa olisi väljentää jaettua tekstiä 50.2:ssa,
   mutta se muuttaisi kaikkia kursseja. Sama tarkistus kannattaa tehdä FY1–FY6:lle.
2. **Lukuarvot rastin tekstissä.** Rasti näkyy ennen mallivastausta ja paljastaa vastauksen, kuten nykyinen ohjekin. Suositus:
   pidä luvut, koska ilman niitä opiskelija ei voi todeta tulostaan (sama kysymys kuin #1789:ssä, päätös kerralla).
3. **Oikeellisuus.** Rasteista "oikein" on poistettu: opiskelija vertaa tulostaan rastin lukuihin tai mallivastaukseen.
   Suositus: hyväksy.
4. **Verbilista.** 50.2:n rastitarkistukseen tarvitaan FY1–FY2:n verbien lisäksi ainakin: hylkäsin, johdin, jätin, määritin,
   näytin, osoitin, sain, siirsin, vähensin.

## Jaetut avaimet (nykyinen → ehdotus, suunnitelman kohta 3.1)

`error_sources`, `graph_read` ja `assumptions` ovat samassa muodossa kuin #1789:ssä; ne poikkeavat suunnitelman kohdasta 3.1.

| avain (kohtia nyt, FY7+FY8) | kieli | nykyinen | ehdotus |
|---|---|---|---|
| `graph_axes` (7) | fi | Akseleilla ovat oikeat suureet ja yksiköt, ja asteikot ovat tasavälisiä. | Merkitsin kuvaajan kummallekin akselille suureen ja yksikön ja valitsin tasavälisen asteikon. |
| `graph_axes` (7) | en | The axes show the correct quantities and units, and the scales are evenly spaced. | I labelled both axes of the graph with the quantity and its unit and used an evenly spaced scale. |
| `graph_axes` (7) | fi-easy | Akseleilla ovat oikeat suureet ja yksiköt, ja asteikot ovat tasavälisiä. | Kirjoitin kuvaajan kummallekin akselille suureen ja yksikön. Asteikon välit ovat yhtä pitkät. |
| `graph_points` (8) | fi | Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan kohtaan. |
| `graph_points` (8) | en | Each measurement is marked as a separate point in the right place. | I marked each measurement as its own point in the right place. |
| `graph_points` (8) | fi-easy | Jokainen mittaus on merkitty erillisenä pisteenä oikealle paikalleen. | Merkitsin jokaisen mittauksen omaksi pisteekseen oikeaan paikkaan. |
| `graph_fit` (8) | fi | Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. | Piirsin pisteisiin sopivan suoran tai käyrän enkä yhdistänyt pisteitä murtoviivaksi. |
| `graph_fit` (8) | en | The model is fitted to the points it suits, and the points have not been joined into a broken line. | I drew a straight line or curve that fits the points and did not join the points into a broken line. |
| `graph_fit` (8) | fi-easy | Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. | Piirsin pisteisiin sopivan suoran tai käyrän. En yhdistänyt pisteitä murtoviivaksi. |
| `graph_read` (10) | fi | Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. | Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta suoran pisteestä ja kirjoitin tai merkitsin pisteet näkyviin. |
| `graph_read` (10) | en | The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. | I read the slope or other quantity from the graph using two points on the line far apart, and wrote down or marked those points. |
| `graph_read` (10) | fi-easy | Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. | Luin kulmakertoimen tai muun suureen kuvaajasta. Käytin kahta pistettä, jotka ovat suoralla kaukana toisistaan. Kirjoitin tai merkitsin pisteet näkyviin. |
| `equation` (51) | fi | Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. | Kirjoitin lähtöyhtälön ja ratkaisin kysytyn suureen symbolein ennen lukuarvojen sijoittamista. |
| `equation` (51) | en | The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. | I wrote the starting equation and solved for the quantity asked in symbols before substituting any numbers. |
| `equation` (51) | fi-easy | Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. | Kirjoitin lähtöyhtälön. Ratkaisin kysytyn suureen kirjaimilla ennen kuin sijoitin lukuarvot. |
| `calculation` (43) | fi | Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| `calculation` (43) | en | The numerical values are substituted with their units, and the calculation is correct. | I substituted the values with their units and calculated the result. |
| `calculation` (43) | fi-easy | Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. | Sijoitin lukuarvot yksiköineen ja laskin tuloksen. |
| `units_precision` (55) | fi | Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| `units_precision` (55) | en | The answer has the correct unit and a precision that matches the given data. | I wrote the unit in the answer and rounded the answer to the precision of the data. |
| `units_precision` (55) | fi-easy | Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. | Kirjoitin vastaukseen yksikön ja pyöristin vastauksen lähtötietojen tarkkuuden mukaan. |
| `reasonableness` (9) | fi | Tuloksen järkevyys on arvioitu. | Tarkistin tuloksen järkevyyden vertaamalla sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| `reasonableness` (9) | en | The reasonableness of the result has been assessed. | I checked that the result is reasonable by comparing it with a familiar value or estimate, and wrote what I noticed. |
| `reasonableness` (9) | fi-easy | Tuloksen järkevyys on arvioitu. | Tarkistin, onko tulos järkevä. Vertasin sitä tuttuun arvoon tai arvioon ja kirjoitin, mitä huomasin. |
| `uncertainty` (9) | fi | Mittauksen epävarmuus on arvioitu. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina) ja sanoin, mistä se tulee. |
| `uncertainty` (9) | en | The uncertainty of the measurement has been estimated. | I wrote a size for the uncertainty of the measurement (for example ± or a percentage) and said where it comes from. |
| `uncertainty` (9) | fi-easy | Mittauksen epävarmuus on arvioitu. | Kirjoitin mittauksen epävarmuudelle suuruuden (esimerkiksi ± tai prosentteina). Sanoin myös, mistä se tulee. |
| `error_sources` (4) | fi | Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. | Nimesin tärkeimmät virhelähteet ja kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa. |
| `error_sources` (4) | en | The main sources of error are named, and it is explained how they affect the result. | I named the main sources of error and wrote for each whether it raises or lowers the result or adds scatter. |
| `error_sources` (4) | fi-easy | Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. | Nimesin tärkeimmät virhelähteet. Kirjoitin jokaisesta, suurentaako tai pienentääkö se tulosta vai lisääkö se hajontaa. |
| `assumptions` (10) | fi | Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. | Kirjoitin oletuksen sekä sen, miten ja miksi se vaikuttaa tulokseen. |
| `assumptions` (10) | en | The assumption is named, and its effect on the result is justified. | I wrote down the assumption and how and why it affects the result. |
| `assumptions` (10) | fi-easy | Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. | Kirjoitin oletuksen. Kirjoitin myös, miten ja miksi se vaikuttaa tulokseen. |
| `conclusion` (29) | fi | Johtopäätös vastaa kysymykseen ja perustuu aineistoon. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen ja jossa mainitaan aineisto tai lasku, johon se perustuu. |
| `conclusion` (29) | en | The conclusion answers the question and is based on the data. | I wrote a conclusion that answers the question and names the data or calculation it rests on. |
| `conclusion` (29) | fi-easy | Johtopäätös vastaa kysymykseen ja perustuu aineistoon. | Kirjoitin johtopäätöksen, joka vastaa kysymykseen. Mainitsin aineiston tai laskun, johon se perustuu. |

## Pistesummat (generaattorin tarkistus)

Tarkistus vertaa jokaisen osan kohtien summaa osan `points`-arvoon ja ehdotettujen rastien määrään, ja tehtävän summaa
näiden summaan. Poikkeama keskeyttää generoinnin.

| tehtävä | nyt p | rasteina p |
|---|---|---|
| fy7-s1 | 16 | 16 |
| fy7-s2 | 16 | 16 |
| fy7-s3 | 17 | 17 |
| fy7-s4 | 17 | 17 |
| fy7-s5 | 17 | 17 |
| fy7-k2 | 15 | 15 |
| fy7-k3 | 15 | 15 |
| fy7-k4 | 15 | 15 |
| fy7-k5 | 15 | 15 |
| fy7-k6 | 20 | 20 |
| fy7-k7 | 20 | 20 |
| fy8-s1 | 15 | 15 |
| fy8-s2 | 20 | 20 |
| fy8-s3 | 17 | 17 |
| fy8-s4 | 16 | 16 |
| fy8-s5 | 16 | 16 |
| fy8-k2 | 15 | 15 |
| fy8-k3 | 15 | 15 |
| fy8-k4 | 15 | 15 |
| fy8-k5 | 15 | 15 |
| fy8-k6 | 20 | 20 |
| fy8-k7 | 20 | 20 |

# Tehtäväkohtaiset tekstit

## fy7-s1 · Ioni-istutin (FY7 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Nimeää ioniin vaikuttavat voimat: magneettinen voima $\overline{F}_\text{m}$ ja sähköinen voima $\overline{F}_\text{s}$. Paino jätetään pois, koska se on mitättömän pieni.
- en: Names the forces acting on the ion: the magnetic force $\overline{F}_\text{m}$ and the electric force $\overline{F}_\text{s}$. The weight is left out because it is negligibly small.
- fi-easy: Nimeää ioniin vaikuttavat voimat: magneettinen voima $\overline{F}_\text{m}$ ja sähköinen voima $\overline{F}_\text{s}$. Painoa ei oteta mukaan, koska se on mitättömän pieni.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Nimesin ioniin vaikuttaviksi voimiksi magneettisen voiman $\overline{F}_\text{m}$ ja sähköisen voiman $\overline{F}_\text{s}$ ja jätin painon pois mitättömän pienenä.
  - en: I named the magnetic force $\overline{F}_\text{m}$ and the electric force $\overline{F}_\text{s}$ as the forces on the ion and left out the weight as negligibly small.
  - fi-easy: Nimesin ionin voimat: magneettinen voima $\overline{F}_\text{m}$ ja sähköinen voima $\overline{F}_\text{s}$. Jätin painon pois, koska se on mitättömän pieni.

**a2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee suunnat ja suuruudet: magneettinen voima on kohtisuorassa nopeutta ja kenttää vastaan ja osoittaa positiiviseen ioniin ylöspäin, sähköinen voima alaspäin, ja voimat ovat yhtä suuret, koska ioni kulkee suoraan tasaisella nopeudella.
- en: Justifies the directions and magnitudes: the magnetic force is perpendicular to the velocity and the field and on a positive ion points upwards, the electric force points downwards, and the forces are equal in magnitude because the ion travels straight at constant velocity.
- fi-easy: Perustelee suunnat ja suuruudet. Magneettinen voima on kohtisuorassa sekä nopeutta että kenttää vastaan. Se osoittaa positiiviseen ioniin ylöspäin. Sähköinen voima osoittaa alaspäin. Voimat ovat yhtä suuret, koska ioni kulkee suoraan tasaisella nopeudella.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että magneettinen voima on kohtisuorassa nopeutta ja kenttää vastaan ja osoittaa ylöspäin, sähköinen voima alaspäin. Voimat ovat yhtä suuret, koska ioni kulkee suoraan tasaisella nopeudella.
  - en: I wrote that the magnetic force is perpendicular to velocity and field and points up, the electric force points down, and they are equal because the ion travels straight at constant velocity.
  - fi-easy: Kirjoitin, että magneettinen voima on kohtisuorassa nopeutta ja kenttää vastaan ja osoittaa ylöspäin, sähköinen voima alaspäin. Voimat ovat yhtä suuret, koska ioni kulkee suoraan tasaisella nopeudella.

**a3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että sähkökenttä osoittaa positiiviseen ioniin vaikuttavan sähköisen voiman suuntaan eli alaspäin, joten ylempi levy on positiivinen.
- en: Concludes that the electric field points in the direction of the electric force on the positive ion, that is, downwards, so the upper plate is positive.
- fi-easy: Päättelee, että sähkökenttä osoittaa samaan suuntaan kuin positiiviseen ioniin vaikuttava sähköinen voima eli alaspäin. Siksi ylempi levy on positiivinen.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että sähkökenttä osoittaa positiiviseen ioniin vaikuttavan voiman suuntaan eli alaspäin, joten ylempi levy on positiivinen.
  - en: I wrote that the electric field points the same way as the force on the positive ion, downwards, so the upper plate is positive.
  - fi-easy: Kirjoitin, että sähkökenttä osoittaa samaan suuntaan kuin positiiviseen ioniin vaikuttava voima eli alas. Siksi ylempi levy on positiivinen.

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee energiaperiaatteella: sähkökentän ioniin tekemä työ $W = eU$ muuttuu ionin liike-energiaksi.
- en: Justifies with the energy principle: the work $W = eU$ done on the ion by the electric field becomes the kinetic energy of the ion.
- fi-easy: Perustelee energiaperiaatteella: sähkökentän ioniin tekemä työ $W = eU$ muuttuu ionin liike-energiaksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että sähkökentän ioniin tekemä työ $W = eU$ muuttuu ionin liike-energiaksi.
  - en: I wrote that the work $W = eU$ done on the ion by the electric field becomes the kinetic energy of the ion.
  - fi-easy: Kirjoitin, että sähkökentän tekemä työ $W = eU$ muuttuu ionin liike-energiaksi.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $eU = \tfrac{1}{2} m_{11} v^2$, josta $v = \sqrt{\dfrac{2eU}{m_{11}}}$

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 7{,}25 \cdot 10^{5}\,\text{m/s}$

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $eE = evB_\text{s}$ ja homogeenisessa kentässä $E = U_\text{s} : d$, joten $U_\text{s} = vB_\text{s}d$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E = vB_\text{s} \approx 1{,}45 \cdot 10^{5}\,\text{V/m}$

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $U_\text{s} \approx 2{,}90\,\text{kV}$

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Käyttää magneettista voimaa ympyräliikkeen keskeisvoimana: $evB = \dfrac{mv^2}{r}$, joten samalla nopeudella radan säde on suoraan verrannollinen massaan.
- en: Uses the magnetic force as the centripetal force of the circular motion: $evB = \dfrac{mv^2}{r}$, so at the same speed the radius of the path is directly proportional to the mass.
- fi-easy: Käyttää magneettista voimaa ympyräliikkeen keskeisvoimana: $evB = \dfrac{mv^2}{r}$. Samalla nopeudella radan säde on suoraan verrannollinen massaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin magneettisen voiman ympyräliikkeen keskeisvoimaksi $evB = \dfrac{mv^2}{r}$ ja totesin, että samalla nopeudella radan säde on suoraan verrannollinen massaan.
  - en: I wrote the magnetic force as the centripetal force, $evB = \dfrac{mv^2}{r}$, and noted that at the same speed the radius of the path is proportional to the mass.
  - fi-easy: Kirjoitin, että magneettinen voima on keskeisvoima: $evB = \dfrac{mv^2}{r}$. Kirjoitin, että samalla nopeudella säde on suoraan verrannollinen massaan.

**d2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $B = \dfrac{m_{11}v}{er}$ ja $r_{10} = \dfrac{m_{10}}{m_{11}}\,r$

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $B \approx 0{,}207\,\text{T}$

**d4** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ionit osuvat seinään halkaisijan päähän tulokohdasta, joten osumakohtien etäisyys on $2(r - r_{10}) \approx 7{,}2\,\text{cm}$.

### Osa e (3 p; kohtia 3 → 3)

**e1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että valitsin päästää suoraan läpi jokaisen ionin, jonka nopeus on $E : B_\text{s}$, sen massasta ja varauksesta riippumatta: se valitsee nopeuden, ei massaa.
- en: States that the selector lets straight through every ion whose speed is $E : B_\text{s}$, regardless of its mass and charge: it selects speed, not mass.
- fi-easy: Toteaa, että valitsin päästää suoraan läpi jokaisen ionin, jonka nopeus on $E : B_\text{s}$. Massa ja varaus eivät vaikuta tähän. Valitsin valitsee nopeuden, ei massaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että valitsin päästää suoraan läpi jokaisen ionin, jonka nopeus on $E : B_\text{s}$, massasta ja varauksesta riippumatta.
  - en: I wrote that the selector lets straight through every ion whose speed is $E : B_\text{s}$, whatever its mass and charge.
  - fi-easy: Kirjoitin, että valitsin päästää läpi jokaisen ionin, jonka nopeus on $E : B_\text{s}$. Massa ja varaus eivät vaikuta.

**e2** · nyt 1 p, oma teksti, tag `math` → 1 rasti 1 p

Nykyinen:
- fi: Laskee, että boori-10-ioni kulkee valitsimen läpi, jos sen liike-energia on $m_{10} : m_{11} \approx 0{,}91$ täydestä eli noin $9\,\%$ pienempi, mikä on mahdollista, kun energia vaihtelee jopa $10\,\%$.
- en: Calculates that a boron-10 ion passes through the selector if its kinetic energy is $m_{10} : m_{11} \approx 0.91$ of the full value, that is, about $9\,\%$ smaller, which is possible when the energy varies by as much as $10\,\%$.
- fi-easy: Laskee, että boori-10-ioni kulkee valitsimen läpi, jos sen liike-energia on $m_{10} : m_{11} \approx 0{,}91$ täydestä. Liike-energia on siis noin $9\,\%$ pienempi. Tämä on mahdollista, kun energia vaihtelee jopa $10\,\%$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että boori-10-ioni kulkee läpi, jos sen liike-energia on $m_{10} : m_{11} \approx 0{,}91$ täydestä, ja vertasin eroa energian $10\,\%$:n vaihteluun. *(detail: Noin $9\,\%$ pienempi energia on mahdollinen, kun energia vaihtelee jopa $10\,\%$.)*
  - en: I calculated that a boron-10 ion gets through if its kinetic energy is $m_{10} : m_{11} \approx 0.91$ of the full value, and compared the difference with the $10\,\%$ variation. *(detail: An energy about $9\,\%$ smaller is possible when the energy varies by as much as $10\,\%$.)*
  - fi-easy: Laskin, että boori-10-ioni pääsee läpi, jos sen liike-energia on $m_{10} : m_{11} \approx 0{,}91$ täydestä. Vertasin eroa energian $10\,\%$:n vaihteluun. *(detail: Noin $9\,\%$ pienempi energia on mahdollinen, kun energia vaihtelee jopa $10\,\%$.)*

**e3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ehdotus ei käy: ilman energian vaihtelua insinööri olisi oikeassa, koska täyden kiihdytyksen saanut boori-10-ioni on nopeampi, mutta energian vaihdellessa valitsimen läpi pääsee myös boori-10-ioneja, ja vasta magneetti erottaa samalla nopeudella kulkevat ionit massan mukaan.

## fy7-s2 · Napadynamo (FY7 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kolme jaksoa kestää $90\,\text{ms}$, joten $T = 30\,\text{ms}$; huippuarvo $e_0 = 14\,\text{V}$ luetaan huipun kohdalta.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: Three cycles last $90\,\text{ms}$, so $T = 30\,\text{ms}$; the peak value $e_0 = 14\,\text{V}$ is read at the peak.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kolme jaksoa kestää $90\,\text{ms}$, joten $T = 30\,\text{ms}$. Huippuarvo $e_0 = 14\,\text{V}$ luetaan huipun kohdalta.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin kuvaajalta jakson pituuden useamman jakson avulla tai yhdestä jaksosta sekä jännitteen huippuarvon. *(detail: Kolme jaksoa kestää $90\,\text{ms}$, joten $T = 30\,\text{ms}$; huippuarvo $e_0 = 14\,\text{V}$ luetaan huipun kohdalta.)*
  - en: I read the period (from one or several periods) and the peak value of the voltage from the graph. *(detail: Three cycles last $90\,\text{ms}$, so $T = 30\,\text{ms}$; the peak value $e_0 = 14\,\text{V}$ is read at the peak.)*
  - fi-easy: Luin kuvaajasta jakson pituuden ja jännitteen huippuarvon. *(detail: Kolme jaksoa kestää $90\,\text{ms}$, joten $T = 30\,\text{ms}$. Huippuarvo $e_0 = 14\,\text{V}$ luetaan huipun kohdalta.)*

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $f = \dfrac{1}{T}$ ja $U = \dfrac{e_0}{\sqrt{2}}$

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $f \approx 33\,\text{Hz}$ ja $U \approx 9{,}9\,\text{V}$

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että pyörä pyörii $14$ kertaa hitaammin kuin jännite vaihtelee, ja että pyörä etenee yhdellä kierroksella kehänsä pituuden $\pi D$.
- en: Justifies that the wheel turns $14$ times more slowly than the voltage oscillates, and that in one revolution the wheel advances the length of its circumference $\pi D$.
- fi-easy: Perustelee, että pyörä pyörii $14$ kertaa hitaammin kuin jännite vaihtelee. Perustelee myös, että pyörä etenee yhdellä kierroksella kehänsä pituuden $\pi D$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että pyörä pyörii $14$ kertaa hitaammin kuin jännite vaihtelee ja etenee yhdellä kierroksella kehänsä pituuden $\pi D$.
  - en: I wrote that the wheel turns $14$ times more slowly than the voltage oscillates and advances its circumference $\pi D$ in one turn.
  - fi-easy: Kirjoitin, että pyörä pyörii $14$ kertaa hitaammin kuin jännite vaihtelee. Yhdellä kierroksella pyörä etenee kehänsä pituuden $\pi D$.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v = \pi D \cdot \dfrac{f}{14}$

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v \approx 5{,}2\,\text{m/s} \approx 19\,\text{km/h}$

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että jännitteen huippuarvo on suoraan verrannollinen pyörimistaajuuteen ja siis vauhtiin, koska magneetit ohittavat käämin sitä nopeammin ja vuo muuttuu sitä nopeammin, mitä kovempaa ajetaan.
- en: Justifies that the peak value of the voltage is directly proportional to the rotation frequency and therefore to the speed, because the faster the cyclist rides, the faster the magnets pass the coil and the faster the flux changes.
- fi-easy: Perustelee, että jännitteen huippuarvo on suoraan verrannollinen pyörimistaajuuteen ja siis vauhtiin. Mitä kovempaa ajetaan, sitä nopeammin magneetit ohittavat käämin ja sitä nopeammin vuo muuttuu.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että jännitteen huippuarvo on suoraan verrannollinen vauhtiin, koska magneetit ohittavat käämin sitä nopeammin ja vuo muuttuu sitä nopeammin, mitä kovempaa ajetaan.
  - en: I wrote that the peak voltage is proportional to the speed, because the faster the ride, the faster the magnets pass the coil and the faster the flux changes.
  - fi-easy: Kirjoitin, että jännitteen huippuarvo on suoraan verrannollinen vauhtiin. Kun ajaa kovempaa, magneetit ohittavat käämin nopeammin ja vuo muuttuu nopeammin.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\dfrac{v_\text{min}}{v} = \dfrac{U_\text{valo}}{U}$, josta $v_\text{min} = v \cdot \dfrac{U_\text{valo}}{U}$

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $v_\text{min} \approx 3{,}2\,\text{m/s} \approx 11\,\text{km/h}$

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että väitteen ensimmäinen osa pitää paikkansa: kun valo on päällä, käämissä kulkee induktiovirta, jonka magneettikenttä vastustaa sen synnyttävää muutosta eli jarruttaa pyörivää magneettirengasta.
- en: Explains that the first part of the claim is true: when the light is on, an induced current flows in the coil, and its magnetic field opposes the change that produces it, that is, it brakes the rotating magnet ring.
- fi-easy: Selittää, että väitteen ensimmäinen osa pitää paikkansa. Kun valo on päällä, käämissä kulkee induktiovirta. Sen magneettikenttä vastustaa muutosta, joka sen synnyttää, eli jarruttaa pyörivää magneettirengasta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että väitteen ensimmäinen osa pitää paikkansa, koska käämin induktiovirran magneettikenttä jarruttaa pyörivää magneettirengasta. *(detail: Induktiovirran kenttä vastustaa muutosta, joka virran synnyttää.)*
  - en: I wrote that the first part of the claim is true, because the magnetic field of the induced current brakes the rotating magnet ring. *(detail: The field of the induced current opposes the change that produces the current.)*
  - fi-easy: Kirjoitin, että väitteen ensimmäinen osa on totta. Käämissä kulkee induktiovirta, ja sen magneettikenttä jarruttaa magneettirengasta. *(detail: Induktiovirran kenttä vastustaa muutosta, joka virran synnyttää.)*

**d2** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee energian säilymisellä: valon säteilemä energia on peräisin pyöräilijän työstä, joten jokin voima jarruttaa pyörimistä, vaikka mikään ei hankaa.
- en: Justifies with conservation of energy: the energy radiated by the light comes from the cyclist's work, so some force brakes the rotation even though nothing rubs.
- fi-easy: Perustelee energian säilymisellä: valon säteilemä energia tulee pyöräilijän työstä. Siksi jokin voima jarruttaa pyörimistä, vaikka mikään ei hankaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että valon säteilemä energia on peräisin pyöräilijän työstä, joten jokin voima jarruttaa, vaikka mikään ei hankaa.
  - en: I wrote that the light energy comes from the cyclist's work, so some force brakes even though nothing rubs.
  - fi-easy: Kirjoitin, että valon energia tulee pyöräilijän työstä. Siksi jokin voima jarruttaa, vaikka mikään ei hankaa.

**d3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että väitteen toinen osa ei pidä tarkasti: valon ollessa pois päältä käämissä ei kulje virtaa, mutta muuttuva magneettikenttä synnyttää pyörrevirtoja dynamon metalliosiin, kuten rautasydämeen ja napaan, joten pieni jarrutus jää.
- en: Explains that the second part of the claim is not exactly true: when the light is off, no current flows in the coil, but the changing magnetic field produces eddy currents in the metal parts of the dynamo, such as the iron core and the hub, so a little braking remains.
- fi-easy: Selittää, että väitteen toinen osa ei pidä tarkasti. Kun valo on pois päältä, käämissä ei kulje virtaa. Muuttuva magneettikenttä synnyttää kuitenkin pyörrevirtoja dynamon metalliosiin, kuten rautasydämeen ja napaan. Siksi pieni jarrutus jää.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että toinen osa ei pidä tarkasti: kun valo on pois, käämissä ei kulje virtaa, mutta pyörrevirrat metalliosissa jarruttavat vähän. *(detail: Pyörrevirtoja syntyy esimerkiksi rautasydämeen ja napaan.)*
  - en: I wrote that the second part is not exactly true: with the light off no current flows in the coil, but eddy currents in the metal parts still brake a little. *(detail: Eddy currents arise for example in the iron core and the hub.)*
  - fi-easy: Kirjoitin, että toinen osa ei pidä tarkasti: kun valo on pois, käämissä ei kulje virtaa, mutta pyörrevirrat metalliosissa jarruttavat vähän. *(detail: Pyörrevirtoja syntyy esimerkiksi rautasydämeen ja napaan.)*

### Osa e (4 p; kohtia 4 → 4)

**e1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Yhdistää tehon ja voiman: jarruttavan voiman teho $P = Fv$ on dynamon ottama teho, joka on valon teho jaettuna hyötysuhteella.
- en: Connects power and force: the power of the braking force $P = Fv$ is the power taken by the dynamo, which is the power of the light divided by the efficiency.
- fi-easy: Yhdistää tehon ja voiman. Jarruttavan voiman teho $P = Fv$ on dynamon ottama teho. Se on valon teho jaettuna hyötysuhteella.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että jarruttavan voiman teho $P = Fv$ on yhtä suuri kuin valon teho jaettuna hyötysuhteella.
  - en: I wrote that the power of the braking force, $P = Fv$, equals the power of the light divided by the efficiency.
  - fi-easy: Kirjoitin, että jarruttavan voiman teho $P = Fv$ on valon teho jaettuna hyötysuhteella.

**e2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F = \dfrac{P_\text{valo}}{\eta v}$

**e3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $F \approx 0{,}95\,\text{N}$

**e4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Lisävoima on noin kymmenesosa ilmanvastuksen ja vierimisvastuksen summasta $10\,\text{N}$: ero tuntuu, mutta se on pieni.

## fy7-s3 · Kaivoksen sähköliittymä (FY7 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Laskee johtimien resistanssin koko virtapiirin pituudesta $2 \cdot 25\,\text{km}$: $R = \rho\dfrac{l}{A} \approx 9{,}4\,\Omega$.
- en: Calculates the resistance of the conductors from the length of the whole circuit, $2 \cdot 25\,\text{km}$: $R = \rho\dfrac{l}{A} \approx 9.4\,\Omega$.
- fi-easy: Laskee johtimien resistanssin virtapiirin koko pituudesta $2 \cdot 25\,\text{km}$: $R = \rho\dfrac{l}{A} \approx 9{,}4\,\Omega$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin johtimien resistanssin $R = \rho\dfrac{l}{A} \approx 9{,}4\,\Omega$ käyttäen virtapiirin koko pituutta $2 \cdot 25\,\text{km}$.
  - en: I calculated the resistance of the conductors, $R = \rho\dfrac{l}{A} \approx 9.4\,\Omega$, using the whole circuit length $2 \cdot 25\,\text{km}$.
  - fi-easy: Laskin johtimien resistanssin $R = \rho\dfrac{l}{A} \approx 9{,}4\,\Omega$. Käytin pituutena $2 \cdot 25\,\text{km}$.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = \dfrac{P}{U}$ ja $P_\text{h} = RI^2$

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P_\text{h} \approx 850\,\text{kW}$ eli noin $14\,\%$ johtoon syötetystä tehosta

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että sama teho kulkee $5{,}5$-kertaisella jännitteellä $5{,}5$ kertaa pienemmällä virralla, joten häviö pienenee $5{,}5^2 \approx 30$-kertaisesti.
- en: Justifies that the same power at $5.5$ times the voltage means a current $5.5$ times smaller, so the loss decreases by a factor of $5.5^2 \approx 30$.
- fi-easy: Perustelee, että sama teho kulkee $5{,}5$-kertaisella jännitteellä $5{,}5$ kertaa pienemmällä virralla. Siksi häviö pienenee $5{,}5^2 \approx 30$-kertaisesti.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että $5{,}5$-kertaisella jännitteellä virta on $5{,}5$ kertaa pienempi, joten häviö pienenee noin $5{,}5^2 \approx 30$-kertaisesti.
  - en: I wrote that $5.5$ times the voltage makes the current $5.5$ times smaller, so the loss falls by a factor of about $5.5^2 \approx 30$.
  - fi-easy: Kirjoitin, että jännite on $5{,}5$-kertainen, joten virta on $5{,}5$ kertaa pienempi. Siksi häviö pienenee noin $30$-kertaisesti.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P_\text{h} = R\left(\dfrac{P}{U}\right)^2$

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P_\text{h} \approx 28\,\text{kW}$ eli noin $0{,}5\,\%$

### Osa c (3 p; kohtia 3 → 3)

**c1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että osa siirtojännitteestä jää johtimien resistanssin yli: jännitehäviö on $RI$, ja kaivokselle jää siirtojännitteen ja jännitehäviön erotus.
- en: Justifies that part of the transmission voltage is left across the resistance of the conductors: the voltage drop is $RI$, and what is left at the mine is the difference between the transmission voltage and the voltage drop.
- fi-easy: Perustelee, että osa siirtojännitteestä jää johtimien resistanssin yli. Jännitehäviö on $RI$. Kaivokselle jää siirtojännitteen ja jännitehäviön erotus.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että jännitehäviö on $RI$ ja että kaivokselle jää siirtojännitteen ja jännitehäviön erotus.
  - en: I wrote that the voltage drop is $RI$ and that the mine gets the difference between the transmission voltage and the drop.
  - fi-easy: Kirjoitin, että jännitehäviö on $RI$. Kaivokselle jää siirtojännite miinus jännitehäviö.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $U_\text{k} = U - RI$

**c3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $U_\text{k} \approx 17{,}2\,\text{kV}$ on noin $14\,\%$ nimellisarvoa pienempi, joten se ei kelpaa; $110\,\text{kV}$:n johdossa jännitehäviö on vain noin $0{,}5\,\text{kV}$ eli $0{,}5\,\%$.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti, tag `math` → 1 rasti 1 p

Nykyinen:
- fi: Laskee, että resistanssin on oltava noin $30$ kertaa pienempi, joten poikkipinta-alan on oltava noin $4500\,\text{mm}^2$, mikä vastaa noin $7{,}6\,\text{cm}$:n paksuista umpinaista johdinta.
- en: Calculates that the resistance must be about $30$ times smaller, so the cross-sectional area must be about $4500\,\text{mm}^2$, which corresponds to a solid conductor about $7.6\,\text{cm}$ thick.
- fi-easy: Laskee, että resistanssin on oltava noin $30$ kertaa pienempi. Silloin poikkipinta-alan on oltava noin $4500\,\text{mm}^2$. Se vastaa noin $7{,}6\,\text{cm}$:n paksuista umpinaista johdinta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että resistanssin pitäisi olla noin $30$ kertaa pienempi, joten poikkipinta-alan pitäisi olla noin $4500\,\text{mm}^2$. *(detail: Vastaa noin $7{,}6\,\text{cm}$:n paksuista umpinaista johdinta.)*
  - en: I calculated that the resistance would have to be about $30$ times smaller, so the cross-sectional area about $4500\,\text{mm}^2$. *(detail: This corresponds to a solid conductor about $7.6\,\text{cm}$ thick.)*
  - fi-easy: Laskin, että resistanssin pitää olla noin $30$ kertaa pienempi. Poikkipinta-alan pitää siis olla noin $4500\,\text{mm}^2$. *(detail: Se on noin $7{,}6\,\text{cm}$ paksu umpinainen johdin.)*

**d2** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Arvioi alumiinin määrän: johtimien massa kasvaisi noin $20\,\text{t}$:sta noin $610\,\text{t}$:iin.
- en: Estimates the amount of aluminium: the mass of the conductors would grow from about $20\,\text{t}$ to about $610\,\text{t}$.
- fi-easy: Arvioi alumiinin määrän: johtimien massa kasvaisi noin $20\,\text{t}$:sta noin $610\,\text{t}$:iin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin, että johtimien massa kasvaisi noin $20\,\text{t}$:sta noin $610\,\text{t}$:iin.
  - en: I calculated that the mass of the conductors would grow from about $20\,\text{t}$ to about $610\,\text{t}$.
  - fi-easy: Laskin, että johtimien massa kasvaisi noin $20\,\text{t}$:sta noin $610\,\text{t}$:iin.

**d3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, miksi jännitteen nostaminen on tehokkaampaa: häviö riippuu virran neliöstä ja virta pienenee samassa suhteessa kuin jännite kasvaa, mutta paksumpi johdin pienentää häviötä vain samassa suhteessa kuin poikkipinta-ala kasvaa.
- en: Explains why raising the voltage is more effective: the loss depends on the square of the current and the current decreases in the same ratio as the voltage increases, but a thicker conductor reduces the loss only in the same ratio as the cross-sectional area increases.
- fi-easy: Selittää, miksi jännitteen nostaminen on tehokkaampaa. Häviö riippuu virran neliöstä, ja virta pienenee samassa suhteessa kuin jännite kasvaa. Paksumpi johdin pienentää häviötä vain samassa suhteessa kuin poikkipinta-ala kasvaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että virta pienenee samassa suhteessa kuin jännite kasvaa ja häviö riippuu virran neliöstä. Paksumpi johdin pienentää häviötä vain pinta-alan suhteessa.
  - en: I wrote that the current falls as the voltage rises and the loss depends on current squared, while a thicker conductor reduces the loss only in proportion to its area.
  - fi-easy: Kirjoitin, että virta pienenee samassa suhteessa kuin jännite kasvaa ja häviö riippuu virran neliöstä. Paksumpi johdin pienentää häviötä vain pinta-alan suhteessa.

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ehdotus toimisi periaatteessa, mutta johto olisi valtavan raskas ja kallis. Siksi pitkät siirrot tehdään suurella jännitteellä.

### Osa e (4 p; kohtia 4 → 4)

**e1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että johtimissa kulkee yhtä suuri virta vastakkaisiin suuntiin, koska virta palaa sähköasemalle toista johdinta pitkin, ja että vastakkaissuuntaiset virrat hylkivät toisiaan.
- en: Justifies that currents of equal magnitude flow in the conductors in opposite directions, because the current returns to the substation along the other conductor, and that currents in opposite directions repel each other.
- fi-easy: Perustelee, että johtimissa kulkee yhtä suuri virta vastakkaisiin suuntiin, koska virta palaa sähköasemalle toista johdinta pitkin. Perustelee myös, että vastakkaissuuntaiset virrat hylkivät toisiaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että johtimissa kulkee yhtä suuri virta vastakkaisiin suuntiin, koska virta palaa toista johdinta pitkin, joten johtimet hylkivät toisiaan.
  - en: I wrote that equal currents flow in opposite directions, because the current returns along the other conductor, so the conductors repel each other.
  - fi-easy: Kirjoitin, että johtimissa on yhtä suuri virta vastakkaisiin suuntiin. Virta palaa toista johdinta pitkin. Siksi johtimet hylkivät toisiaan.

**e2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Toisen johtimen magneettikenttä $B = \dfrac{\mu_0 I}{2\pi r}$ ja voima $F = IlB$, joten $\dfrac{F}{l} = \dfrac{\mu_0 I^2}{2\pi r}$.

**e3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Normaalikäytössä $\dfrac{F}{l} \approx 0{,}012\,\text{N/m}$ ja oikosulussa noin $8{,}5\,\text{N/m}$.

**e4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Vertaa johtimen painoon, noin $4{,}0\,\text{N}$ metriä kohti: normaalikäytössä voima on mitätön, mutta oikosulussa noin kaksinkertainen painoon nähden, joten johtimet heilahtavat erilleen ja voivat lyödä yhteen.

## fy7-s4 · Valssaamon pyrometri (FY7 Sovella itsenäisesti)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Huippu on ruudukon viivalla: $\lambda_\text{max} = 2{,}0\,\mu\text{m}$.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The peak is on a grid line: $\lambda_\text{max} = 2.0\,\mu\text{m}$.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Huippu on ruudukon viivalla: $\lambda_\text{max} = 2{,}0\,\mu\text{m}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin spektrin huipun aallonpituuden kuvaajalta. *(detail: Huippu on ruudukon viivalla: $\lambda_\text{max} = 2{,}0\,\mu\text{m}$.)*
  - en: I read the wavelength of the peak of the spectrum from the graph. *(detail: The peak is on a grid line: $\lambda_\text{max} = 2.0\,\mu\text{m}$.)*
  - fi-easy: Luin kuvaajasta spektrin huipun aallonpituuden. *(detail: Huippu on ruudukon viivalla: $\lambda_\text{max} = 2{,}0\,\mu\text{m}$.)*

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda_\text{max} T = b$, josta $T = \dfrac{b}{\lambda_\text{max}}$

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $T \approx 1450\,\text{K}$ eli noin $1180\,{}^\circ\text{C}$

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että spektri on jatkuva: pieni osa säteilystä on näkyvän valon alueella, vaikka huippu on infrapuna-alueella.
- en: Explains that the spectrum is continuous: a small part of the radiation is in the range of visible light, even though the peak is in the infrared.
- fi-easy: Selittää, että spektri on jatkuva. Pieni osa säteilystä on näkyvän valon alueella, vaikka huippu on infrapuna-alueella.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että spektri on jatkuva ja pieni osa säteilystä on näkyvän valon alueella, vaikka huippu on infrapunassa.
  - en: I wrote that the spectrum is continuous and a small part of the radiation is visible light, although the peak is in the infrared.
  - fi-easy: Kirjoitin, että spektri on jatkuva. Pieni osa säteilystä on näkyvää valoa, vaikka huippu on infrapunassa.

**b2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että näkyvällä alueella intensiteetti kasvaa aallonpituuden kasvaessa, joten punaista ja oranssia valoa on paljon enemmän kuin sinistä.
- en: Explains that in the visible range the intensity increases with increasing wavelength, so there is much more red and orange light than blue.
- fi-easy: Selittää, että näkyvällä alueella intensiteetti kasvaa aallonpituuden kasvaessa. Siksi punaista ja oranssia valoa on paljon enemmän kuin sinistä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että näkyvällä alueella intensiteetti kasvaa aallonpituuden kasvaessa, joten punaista ja oranssia on paljon enemmän kuin sinistä.
  - en: I wrote that in the visible range the intensity rises with wavelength, so there is much more red and orange than blue.
  - fi-easy: Kirjoitin, että näkyvällä alueella intensiteetti kasvaa aallonpituuden mukana. Siksi punaista ja oranssia on paljon enemmän kuin sinistä.

**b3** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että kuuma aihio säteilee niin suurella teholla, että pienikin näkyvä osuus riittää silmälle; huoneenlämpöinen kappale ei hehku, koska sen spektrissä näkyvää valoa ei käytännössä ole.
- en: States that the hot slab radiates with such a high power that even a small visible fraction is enough for the eye; an object at room temperature does not glow, because there is practically no visible light in its spectrum.
- fi-easy: Toteaa, että kuuma aihio säteilee niin suurella teholla, että pienikin näkyvä osuus riittää silmälle. Huoneenlämpöinen kappale ei hehku, koska sen spektrissä ei käytännössä ole näkyvää valoa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että aihion suuri säteilyteho tekee pienenkin näkyvän osuuden silmälle riittäväksi. Kirjoitin myös, että huoneenlämpöinen kappale ei hehku, koska sen spektrissä ei käytännössä ole näkyvää valoa.
  - en: I wrote that the slab radiates with so much power that even a small visible fraction is enough for the eye. I also wrote that an object at room temperature does not glow because its spectrum has practically no visible light.
  - fi-easy: Kirjoitin, että aihion suuri säteilyteho tekee pienenkin näkyvän osuuden silmälle riittäväksi. Kirjoitin myös, että huoneenlämpöinen kappale ei hehku, koska sen spektrissä ei käytännössä ole näkyvää valoa.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Hahmottaa kahden rajapinnan geometrian: päätypinnalla valo taittuu kulmaan $\beta$, ja koska päätypinta on kohtisuorassa ytimen sivupintaa vastaan, sivupinnan tulokulma on $90^\circ - \beta$.
- en: Sees the geometry of the two interfaces: at the end face the light is refracted to an angle $\beta$, and since the end face is perpendicular to the side surface of the core, the angle of incidence on the side surface is $90^\circ - \beta$.
- fi-easy: Hahmottaa kahden rajapinnan geometrian. Päätypinnalla valo taittuu kulmaan $\beta$. Päätypinta on kohtisuorassa ytimen sivupintaa vastaan, joten sivupinnan tulokulma on $90^\circ - \beta$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että valo taittuu päätypinnalla kulmaan $\beta$ ja sivupinnan tulokulma on $90^\circ - \beta$, koska pinnat ovat kohtisuorassa.
  - en: I wrote that the light refracts to $\beta$ at the end face and meets the side at $90^\circ - \beta$, because the surfaces are perpendicular.
  - fi-easy: Kirjoitin, että valo taittuu päätypinnalla kulmaan $\beta$ ja sivupinnan tulokulma on $90^\circ - \beta$, koska pinnat ovat kohtisuorassa.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\sin\alpha_\text{r} = \dfrac{n_2}{n_1}$ ja $1{,}00 \cdot \sin\theta = n_1\sin\beta$, missä $\beta = 90^\circ - \alpha_\text{r}$

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\beta \approx 9{,}56^\circ$ ja $\sin\theta \approx 0{,}239$

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\alpha_\text{r} \approx 80{,}4^\circ$ ja $\theta \approx 13{,}8^\circ$

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Huippu on loiva, joten sen paikan voi lukea noin $\pm 0{,}05\,\mu\text{m}$:n tarkkuudella; se vastaa lämpötilassa noin $\pm 36\,\text{K}$.

**d2** · nyt 1 p, avain `error_sources` → 1 rasti 1 p

Nykyinen:
- fi: Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *(detail: Pinta jäähtyy säteilemällä sekä valssien ja ilman vaikutuksesta nopeammin kuin aihion sisäosa, jota termopari mittaa, joten pinta voi todella olla viileämpi.)*
- en: The main sources of error are named, and it is explained how they affect the result. *(detail: The surface cools faster than the interior of the slab, which the thermocouple measures, through radiation and the effect of the rolls and the air, so the surface may really be cooler.)*
- fi-easy: Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. *(detail: Pinta jäähtyy säteilemällä. Valssit ja ilma jäähdyttävät sitä myös. Siksi pinta jäähtyy nopeammin kuin aihion sisäosa, jonka lämpötilan termopari mittaa. Pinta voi siis todella olla viileämpi.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin syyn, miksi pyrometrin ja termoparin lukemat voivat erota, ja kirjoitin, kumpaan suuntaan se vaikuttaa. *(detail: Pinta jäähtyy säteilemällä sekä valssien ja ilman vaikutuksesta nopeammin kuin aihion sisäosa, jota termopari mittaa, joten pinta voi todella olla viileämpi.)*
  - en: I named a reason why the pyrometer and thermocouple readings can differ and wrote which way it acts. *(detail: The surface cools faster than the interior of the slab, which the thermocouple measures, through radiation and the effect of the rolls and the air, so the surface may really be cooler.)*
  - fi-easy: Nimesin syyn, miksi lukemat voivat erota. Kirjoitin, kumpaan suuntaan syy vaikuttaa. *(detail: Pinta jäähtyy säteilemällä. Valssit ja ilma jäähdyttävät sitä myös. Siksi pinta jäähtyy nopeammin kuin aihion sisäosa, jonka lämpötilan termopari mittaa. Pinta voi siis todella olla viileämpi.)*

**d3** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Teräksen ja sen pinnan hilsekerroksen säteilykyky riippuu aallonpituudesta, joten spektrin muoto ja huipun paikka poikkeavat mustan kappaleen spektristä, ja mallin antama lämpötila on vain likimääräinen. Pelkkä mustaa kappaletta pienempi säteily, joka on joka aallonpituudella sama osuus, ei siirtäisi huippua.

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ero, noin $34\,\text{K}$, on lukutarkkuuden rajoissa ja selittyy myös pinnan jäähtymisellä, joten pyrometrin ei voi sanoa näyttävän väärin.

### Osa e (3 p; kohtia 3 → 3)

**e1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että kumpikin heijastus, ilmasta kalvoon ja kalvosta lasiin, tapahtuu suuremman taitekertoimen ainetta vasten, joten käännökset kumoavat toisensa ja heijastuneet aallot heikentävät toisiaan, kun $2nd = (k + \tfrac{1}{2})\lambda$; ohuimmalla kalvolla $k = 0$.
- en: Justifies that both reflections, from air to film and from film to glass, take place against a material with a higher refractive index, so the phase shifts cancel each other and the reflected waves weaken each other when $2nd = (k + \tfrac{1}{2})\lambda$; for the thinnest film $k = 0$.
- fi-easy: Perustelee, että kumpikin heijastus tapahtuu suuremman taitekertoimen ainetta vasten. Heijastukset ovat ilmasta kalvoon ja kalvosta lasiin. Siksi käännökset kumoavat toisensa. Heijastuneet aallot heikentävät toisiaan, kun $2nd = (k + \tfrac{1}{2})\lambda$. Ohuimmalla kalvolla $k = 0$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että heijastuksissa käännökset kumoavat toisensa, koska kumpikin tapahtuu suuremman taitekertoimen ainetta vasten, ja käytin heikennysehtoa $2nd = (k + \tfrac{1}{2})\lambda$ arvolla $k = 0$.
  - en: I wrote that the two phase shifts cancel, as both reflections are off a higher index, and used $2nd = (k + \tfrac{1}{2})\lambda$ with $k = 0$.
  - fi-easy: Kirjoitin, että käännökset kumoavat toisensa, koska kumpikin heijastus on suuremman taitekertoimen ainetta vasten. Käytin ehtoa $2nd = (k + \tfrac{1}{2})\lambda$, jossa $k = 0$.

**e2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $d = \dfrac{\lambda}{4n} \approx 362\,\text{nm} \approx 0{,}36\,\mu\text{m}$

**e3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää vihreän heijastuksen: matkaero $2nd = 1000\,\text{nm}$ on kaksi kertaa $500\,\text{nm}$, joten vihreä valo vahvistuu heijastuksessa ($2nd = k\lambda$, $k = 2$). Kalvo ei siis ole väärä, vaan se on suunniteltu infrapunalle.
- en: Explains the green reflection: the path difference $2nd = 1000\,\text{nm}$ is twice $500\,\text{nm}$, so green light is reinforced in the reflection ($2nd = k\lambda$, $k = 2$). The film is therefore not wrong but designed for the infrared.
- fi-easy: Selittää vihreän heijastuksen. Matkaero $2nd = 1000\,\text{nm}$ on kaksi kertaa $500\,\text{nm}$, joten vihreä valo vahvistuu heijastuksessa ($2nd = k\lambda$, $k = 2$). Kalvo ei siis ole väärä, vaan se on suunniteltu infrapunalle.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että $2nd = 1000\,\text{nm} = 2 \cdot 500\,\text{nm}$, joten vihreä vahvistuu. Kalvo ei ole väärä, vaan suunniteltu infrapunalle. *(detail: $2nd = k\lambda$, $k = 2$)*
  - en: I wrote that $2nd = 1000\,\text{nm} = 2 \cdot 500\,\text{nm}$, so green is reinforced; the film is not wrong but designed for the infrared. *(detail: $2nd = k\lambda$, $k = 2$)*
  - fi-easy: Kirjoitin, että $2nd = 1000\,\text{nm} = 2 \cdot 500\,\text{nm}$, joten vihreä vahvistuu. Kalvo ei ole väärä, vaan suunniteltu infrapunalle. *(detail: $2nd = k\lambda$, $k = 2$)*

## fy7-s5 · Vetylampun spektri (FY7 Sovella itsenäisesti)

### Osa a (5 p; kohtia 5 → 5)

**a1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee kuvaajan suureet maksimien ehdosta $d\sin\theta = k\lambda$: kun vaaka-akselilla on $k\lambda$ ja pystyakselilla $\sin\theta$, molempien kertalukujen pisteet ovat samalla suoralla, jonka kulmakerroin on $\tfrac{1}{d}$.
- en: Justifies the quantities of the graph from the condition for maxima $d\sin\theta = k\lambda$: when $k\lambda$ is on the horizontal axis and $\sin\theta$ on the vertical axis, the points of both orders are on the same straight line, whose gradient is $\tfrac{1}{d}$.
- fi-easy: Perustelee kuvaajan suureet maksimien ehdosta $d\sin\theta = k\lambda$. Kun vaaka-akselilla on $k\lambda$ ja pystyakselilla $\sin\theta$, molempien kertalukujen pisteet ovat samalla suoralla. Suoran kulmakerroin on $\tfrac{1}{d}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin vaaka-akselille $k\lambda$:n ja pystyakselille $\sin\theta$:n ja kirjoitin, että ehdon $d\sin\theta = k\lambda$ mukaan suoran kulmakerroin on $\tfrac{1}{d}$.
  - en: I put $k\lambda$ on the horizontal and $\sin\theta$ on the vertical axis and wrote that by $d\sin\theta = k\lambda$ the gradient is $\tfrac{1}{d}$.
  - fi-easy: Valitsin vaaka-akselille $k\lambda$:n ja pystyakselille $\sin\theta$:n. Kirjoitin, että kulmakerroin on $\tfrac{1}{d}$, koska $d\sin\theta = k\lambda$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmien sinit ja tulot $k\lambda$ on laskettu, esimerkiksi toisen kertaluvun punaiselle viivalle $\sin 52{,}0^\circ \approx 0{,}788$ ja $k\lambda \approx 1313\,\text{nm}$.

**a3** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a4** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a5** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Origon kautta kulkeva suora sopii kaikkiin kuuteen pisteeseen.

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin $\approx 6{,}00 \cdot 10^{-4}\,\tfrac{1}{\text{nm}}$ on luettu suoran pisteestä kaukana origosta, esimerkiksi $(1300\,\text{nm};\ 0{,}780)$.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin on $\tfrac{1}{d}$, joten $d = \tfrac{1}{\text{kulmakerroin}}$, ja viivatiheys on $1\,\text{mm} : d$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $d \approx 1{,}67\,\mu\text{m}$, joten millimetrillä on noin $600$ viivaa.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda = d\sin\theta$, kun $k = 1$

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda = 1667\,\text{nm} \cdot \sin 20{,}7^\circ$

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda \approx 589\,\text{nm}$

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Lukematarkkuus $0{,}1^\circ$ vastaa ensimmäisessä kertaluvussa aallonpituudessa noin $\pm 3\,\text{nm}$:n epävarmuutta.

**d2** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tulos sopii natriumiin mutta myös heliumiin, koska niiden ero, noin $1{,}4\,\text{nm}$, on epävarmuutta pienempi: päätelmä ei ole perusteltu tällä mittauksella.

**d3** · nyt 1 p, oma teksti, tag `experiment` → 1 rasti 1 p

Nykyinen:
- fi: Ehdottaa perusteltua parannusta: toisessa kertaluvussa $\sin\theta = \dfrac{k\lambda}{d}$ muuttuu aallonpituuden mukana kaksinkertaisesti ja kulmaero kasvaa noin $0{,}14^\circ$:een, mutta se on vain hieman lukematarkkuutta suurempi, joten tarvitaan myös tarkempi goniometri tai tiheämpi hila.
- en: Proposes a justified improvement: in the second order $\sin\theta = \dfrac{k\lambda}{d}$ changes twice as much with the wavelength and the difference in angle grows to about $0.14^\circ$, but this is only slightly larger than the reading accuracy, so a more accurate goniometer or a grating with more lines is also needed.
- fi-easy: Ehdottaa perusteltua parannusta. Toisessa kertaluvussa $\sin\theta = \dfrac{k\lambda}{d}$ muuttuu aallonpituuden mukana kaksinkertaisesti, ja kulmaero kasvaa noin $0{,}14^\circ$:een. Se on kuitenkin vain hieman lukematarkkuutta suurempi. Siksi tarvitaan myös tarkempi goniometri tai tiheämpi hila.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Ehdotin toista kertalukua, koska siinä kulmaero kasvaa noin $0{,}14^\circ$:een, ja kirjoitin, että lisäksi tarvitaan tarkempi goniometri tai tiheämpi hila.
  - en: I suggested the second order, where the angle difference grows to about $0.14^\circ$, and wrote that a better goniometer or a finer grating is also needed.
  - fi-easy: Ehdotin toista kertalukua, koska kulmaero kasvaa noin $0{,}14^\circ$:een. Lisäksi tarvitaan tarkempi goniometri tai tiheämpi hila.

### Osa e (3 p; kohtia 3 → 3)

**e1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että hilassa maksimi syntyy suuntaan, jossa vierekkäisistä raoista tulevien aaltojen matkaero on aallonpituuden monikerta; pidempi aallonpituus vaatii suuremman kulman, joten punainen poikkeaa eniten.
- en: Explains that in a grating a maximum forms in the direction where the path difference of the waves coming from adjacent slits is a multiple of the wavelength; a longer wavelength requires a larger angle, so red is deviated the most.
- fi-easy: Selittää, että hilassa maksimi syntyy suuntaan, jossa vierekkäisistä raoista tulevien aaltojen matkaero on aallonpituuden monikerta. Pidempi aallonpituus vaatii suuremman kulman, joten punainen poikkeaa eniten.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että hilassa maksimi syntyy, kun matkaero on aallonpituuden monikerta, joten pidempiaaltoinen punainen poikkeaa eniten.
  - en: I wrote that in a grating a maximum forms when the path difference is a multiple of the wavelength, so longer-wavelength red deviates most.
  - fi-easy: Kirjoitin, että hilassa maksimi syntyy, kun matkaero on aallonpituuden monikerta. Punaisella on pidempi aallonpituus, joten se poikkeaa eniten.

**e2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että prismassa valo taittuu ja lasin taitekerroin on violetille valolle suurempi kuin punaiselle, joten violetti taittuu eniten.
- en: Explains that in a prism light is refracted and the refractive index of glass is greater for violet light than for red, so violet is refracted the most.
- fi-easy: Selittää, että prismassa valo taittuu. Lasin taitekerroin on violetille valolle suurempi kuin punaiselle, joten violetti taittuu eniten.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että prismassa valo taittuu ja lasin taitekerroin on violetille suurempi kuin punaiselle, joten violetti taittuu eniten.
  - en: I wrote that in a prism light is refracted and glass has a larger refractive index for violet than for red, so violet is refracted most.
  - fi-easy: Kirjoitin, että prismassa valo taittuu. Lasin taitekerroin on violetille suurempi kuin punaiselle, joten violetti taittuu eniten.

**e3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Väite on väärä: kumpikin havainto on oikein, koska värit erottuvat eri ilmiöiden vuoksi, hilassa interferenssin ja prismassa taittumisen.

## fy7-k1 · Monivalinnat (FY7 esimerkkikoe)

Monivalintatehtävä: sivu pisteyttää sen itse, ei muutoksia.

## fy7-k2 · Elektronisuihku magneettikentässä (FY7 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · nyt 1 p, oma teksti, tag `math` → 1 rasti 1 p

Nykyinen:
- fi: Laskee neliöt oikein: $r^2 \approx 1{,}44$, $2{,}12$, $2{,}92$, $3{,}48$ ja $4{,}36 \cdot 10^{-3}\,\text{m}^2$.
- en: Calculates the squares correctly: $r^2 \approx 1.44$, $2.12$, $2.92$, $3.48$ and $4.36 \cdot 10^{-3}\,\text{m}^2$.
- fi-easy: Laskee neliöt oikein: $r^2 \approx 1{,}44$, $2{,}12$, $2{,}92$, $3{,}48$ ja $4{,}36 \cdot 10^{-3}\,\text{m}^2$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin neliöt $r^2 \approx 1{,}44$, $2{,}12$, $2{,}92$, $3{,}48$ ja $4{,}36 \cdot 10^{-3}\,\text{m}^2$.
  - en: I calculated the squares $r^2 \approx 1.44$, $2.12$, $2.92$, $3.48$ and $4.36 \cdot 10^{-3}\,\text{m}^2$.
  - fi-easy: Laskin neliöt: $r^2 \approx 1{,}44$, $2{,}12$, $2{,}92$, $3{,}48$ ja $4{,}36 \cdot 10^{-3}\,\text{m}^2$.

**a2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Jokaiseen pisteeseen on piirretty virhepalkki $\pm 2r\Delta r$, eli pituudet ovat välillä $(0{,}08\text{–}0{,}13) \cdot 10^{-3}\,\text{m}^2$ pisteen molemmin puolin.

**a4** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Pisteisiin on sovitettu suora, joka kulkee kaikkien virhepalkkien lähellä; suora ei ole murtoviiva.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A line has been fitted to the points that passes close to all the error bars; the line is not a broken line.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Pisteisiin on sovitettu suora, joka kulkee kaikkien virhepalkkien lähellä. Suora ei ole murtoviiva.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Piirsin pisteisiin suoran enkä yhdistänyt pisteitä murtoviivaksi.
  - en: I drew a straight line through the points and did not join them into a broken line.
  - fi-easy: Piirsin pisteisiin suoran. En yhdistänyt pisteitä murtoviivaksi.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin suoran niin, että se kulkee kaikkien virhepalkkien lähellä.
  - en: I drew the line so that it passes close to all the error bars.
  - fi-easy: Piirsin suoran kaikkien virhepalkkien läheltä.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Energiasta $eU = \tfrac{1}{2} m_\text{e} v^2$ ja ympyräliikkeestä $evB = m_\text{e}v^2 / r$ saadaan $r^2 = \dfrac{2m_\text{e}}{eB^2}\,U$, joten kulmakerroin on $\tfrac{2m_\text{e}}{eB^2}$ ja $\tfrac{e}{m_\text{e}} = \tfrac{2}{B^2 \cdot \text{kulmakerroin}}$.

**b2** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kulmakerroin määritetään kuvaajalta: joko luetaan suoralta kaksi kaukana toisistaan olevaa pistettä, esimerkiksi $(80\,\text{V};\ 1{,}4 \cdot 10^{-3}\,\text{m}^2)$ ja $(240\,\text{V};\ 4{,}3 \cdot 10^{-3}\,\text{m}^2)$, tai käytetään laskentaohjelman sovitusta.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope is determined from the graph: either two points far apart are read from the line, for example $(80\,\text{V};\ 1.4 \cdot 10^{-3}\,\text{m}^2)$ and $(240\,\text{V};\ 4.3 \cdot 10^{-3}\,\text{m}^2)$, or the fit of a computing program is used.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kulmakerroin määritetään kuvaajalta. Voit lukea suoralta kaksi kaukana toisistaan olevaa pistettä, esimerkiksi $(80\,\text{V};\ 1{,}4 \cdot 10^{-3}\,\text{m}^2)$ ja $(240\,\text{V};\ 4{,}3 \cdot 10^{-3}\,\text{m}^2)$. Voit myös käyttää laskentaohjelman sovitusta.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Määritin kulmakertoimen kahdesta kaukana toisistaan olevasta suoran pisteestä, jotka kirjoitin tai merkitsin näkyviin, tai laskentaohjelman sovituksella, jonka tuloksen kirjoitin. *(detail: Kulmakerroin määritetään kuvaajalta: joko luetaan suoralta kaksi kaukana toisistaan olevaa pistettä, esimerkiksi $(80\,\text{V};\ 1{,}4 \cdot 10^{-3}\,\text{m}^2)$ ja $(240\,\text{V};\ 4{,}3 \cdot 10^{-3}\,\text{m}^2)$, tai käytetään laskentaohjelman sovitusta.)*
  - en: I determined the slope from two points on the line far apart, which I wrote down or marked, or with a software fit whose result I wrote down. *(detail: The slope is determined from the graph: either two points far apart are read from the line, for example $(80\,\text{V};\ 1.4 \cdot 10^{-3}\,\text{m}^2)$ and $(240\,\text{V};\ 4.3 \cdot 10^{-3}\,\text{m}^2)$, or the fit of a computing program is used.)*
  - fi-easy: Määritin kulmakertoimen kahdesta kaukana olevasta suoran pisteestä ja kirjoitin pisteet näkyviin. Tai käytin tietokoneen sovitusta ja kirjoitin tuloksen. *(detail: Kulmakerroin määritetään kuvaajalta. Voit lukea suoralta kaksi kaukana toisistaan olevaa pistettä, esimerkiksi $(80\,\text{V};\ 1{,}4 \cdot 10^{-3}\,\text{m}^2)$ ja $(240\,\text{V};\ 4{,}3 \cdot 10^{-3}\,\text{m}^2)$. Voit myös käyttää laskentaohjelman sovitusta.)*

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $e / m_\text{e} \approx 1{,}7 \cdot 10^{11}\,\text{C/kg}$.

### Osa c (3 p; kohtia 2 → 3)

**c1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Jyrkin ja loivin suora antavat $e / m_\text{e}$:lle ääriarvot $\approx 1{,}68 \cdot 10^{11}\,\text{C/kg}$ ja $1{,}85 \cdot 10^{11}\,\text{C/kg}$; epävarmuus on niiden eron puolikas, noin $0{,}08 \cdot 10^{11}\,\text{C/kg}$.)*
- en: The uncertainty of the measurement has been estimated. *(detail: The steepest and the shallowest line give the extreme values $\approx 1.68 \cdot 10^{11}\,\text{C/kg}$ and $1.85 \cdot 10^{11}\,\text{C/kg}$ for $e / m_\text{e}$; the uncertainty is half their difference, about $0.08 \cdot 10^{11}\,\text{C/kg}$.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Jyrkin ja loivin suora antavat suureelle $e / m_\text{e}$ ääriarvot $\approx 1{,}68 \cdot 10^{11}\,\text{C/kg}$ ja $1{,}85 \cdot 10^{11}\,\text{C/kg}$. Epävarmuus on niiden eron puolikas, noin $0{,}08 \cdot 10^{11}\,\text{C/kg}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Piirsin jyrkimmän ja loivimman suoran, jotka kulkevat kaikkien viiden virhepalkin sisällä, ja laskin kummastakin $e / m_\text{e}$:n. *(detail: Noin $1{,}68$ ja $1{,}85 \cdot 10^{11}\,\text{C/kg}$.)*
  - en: I drew the steepest and the shallowest line through all five error bars and calculated $e / m_\text{e}$ from each. *(detail: About $1.68$ and $1.85 \cdot 10^{11}\,\text{C/kg}$.)*
  - fi-easy: Piirsin jyrkimmän ja loivimman suoran kaikkien virhepalkkien sisään. Laskin kummastakin $e / m_\text{e}$:n. *(detail: Noin $1{,}68$ ja $1{,}85 \cdot 10^{11}\,\text{C/kg}$.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Laskin epävarmuudeksi ääriarvojen eron puolikkaan. *(detail: Noin $0{,}08 \cdot 10^{11}\,\text{C/kg}$.)*
  - en: I calculated the uncertainty as half the difference of the extreme values. *(detail: About $0.08 \cdot 10^{11}\,\text{C/kg}$.)*
  - fi-easy: Laskin epävarmuudeksi ääriarvojen eron puolikkaan. *(detail: Noin $0{,}08 \cdot 10^{11}\,\text{C/kg}$.)*

**c2** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tulos $(1{,}74 \pm 0{,}08) \cdot 10^{11}\,\text{C/kg}$, ja tunnettu arvo kuuluu väliin: mittaus on sopusoinnussa.

### Osa d (3 p; kohtia 2 → 3)

**d1** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että magneettinen voima on aina kohtisuorassa nopeutta vastaan ja kentän suuntaa vastaan, joten se kääntää nopeuden suuntaa ja toimii keskeisvoimana: rata on ympyrä.
- en: Explains that the magnetic force is always perpendicular to the velocity and to the direction of the field, so it turns the direction of the velocity and acts as a centripetal force: the path is a circle.
- fi-easy: Selittää, että magneettinen voima on aina kohtisuorassa nopeutta ja kentän suuntaa vastaan. Voima kääntää nopeuden suuntaa ja toimii keskeisvoimana, joten rata on ympyrä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että magneettinen voima on aina kohtisuorassa nopeutta ja kenttää vastaan.
  - en: I wrote that the magnetic force is always perpendicular to the velocity and to the field.
  - fi-easy: Kirjoitin, että magneettinen voima on aina kohtisuorassa nopeutta ja kenttää vastaan.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että voima kääntää nopeuden suuntaa ja toimii keskeisvoimana, joten rata on ympyrä.
  - en: I wrote that the force turns the velocity and acts as the centripetal force, so the path is a circle.
  - fi-easy: Kirjoitin, että voima kääntää nopeuden suuntaa ja toimii keskeisvoimana. Siksi rata on ympyrä.

**d2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että voima on kohtisuorassa liikesuuntaa vastaan, joten se ei tee työtä: liike-energia ja nopeuden suuruus pysyvät vakiona.
- en: Explains that the force is perpendicular to the direction of motion, so it does no work: the kinetic energy and the magnitude of the velocity stay constant.
- fi-easy: Selittää, että voima on kohtisuorassa liikesuuntaa vastaan, joten se ei tee työtä. Liike-energia ja nopeuden suuruus pysyvät vakioina.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että liikesuuntaa vastaan kohtisuora voima ei tee työtä, joten liike-energia ja nopeuden suuruus pysyvät vakiona.
  - en: I wrote that a force perpendicular to the motion does no work, so the kinetic energy and the speed stay constant.
  - fi-easy: Kirjoitin, että kohtisuora voima ei tee työtä. Siksi liike-energia ja nopeuden suuruus eivät muutu.

## fy7-k3 · Liukuva sauva kiskoilla (FY7 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Sauvan pyyhkäisemä pinta-ala kasvaa nopeudella $lv$, joten $\Delta\Phi / \Delta t = B l v$ ja jännite $e = vBl$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $e = 0{,}30\,\text{V}$.

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että silmukan läpi paperin sisään menevä vuo kasvaa, koska silmukan pinta-ala kasvaa.
- en: States that the flux through the loop directed into the paper increases, because the area of the loop increases.
- fi-easy: Toteaa, että silmukan läpi paperin sisään menevä vuo kasvaa, koska silmukan pinta-ala kasvaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että silmukan läpi paperin sisään menevä vuo kasvaa, koska silmukan pinta-ala kasvaa.
  - en: I wrote that the flux through the loop into the paper increases because the area of the loop increases.
  - fi-easy: Kirjoitin, että vuo silmukan läpi paperin sisään kasvaa, koska silmukan pinta-ala kasvaa.

**b2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Päättelee Lenzin lain mukaan, että indusoitunut kenttä vastustaa muutosta ja osoittaa paperin tasosta ulos, joten virta kiertää silmukassa vastapäivään.
- en: Concludes from Lenz's law that the induced field opposes the change and points out of the plane of the paper, so the current circulates in the loop anticlockwise.
- fi-easy: Päättelee Lenzin lain mukaan, että indusoitunut kenttä vastustaa muutosta ja osoittaa paperin tasosta ulos. Virta kiertää silmukassa siis vastapäivään.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että Lenzin lain mukaan indusoitunut kenttä osoittaa paperista ulos, joten virta kiertää silmukassa vastapäivään.
  - en: I wrote that by Lenz's law the induced field points out of the paper, so the current circulates anticlockwise.
  - fi-easy: Kirjoitin, että Lenzin lain mukaan indusoitunut kenttä osoittaa paperista ulos. Siksi virta kiertää vastapäivään.

**b3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Virta kulkee sauvassa ylöspäin (sama tulos saadaan voimasta $q\overline{v} \times \overline{B}$ sauvan varauksiin).

### Osa c (5 p; kohtia 4 → 5)

**c1** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Virta $I = e / R$; voima $F = IlB\sin 90^\circ$; vakionopeudella vetävä voima on yhtä suuri kuin magneettinen voima, joten vetoteho $P = Fv$.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: The current is $I = e / R$; the force is $F = IlB\sin 90^\circ$; at constant speed the pulling force equals the magnetic force, so the pulling power is $P = Fv$.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Virta on $I = e / R$ ja voima on $F = IlB\sin 90^\circ$. Vakionopeudella vetävä voima on yhtä suuri kuin magneettinen voima. Siksi vetoteho on $P = Fv$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin virralle yhtälön $I = e / R$ ja voimalle yhtälön $F = IlB$.
  - en: I wrote $I = e / R$ for the current and $F = IlB$ for the force.
  - fi-easy: Kirjoitin virran $I = e / R$ ja voiman $F = IlB$.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Kirjoitin, että vakionopeudella vetävä voima on yhtä suuri kuin magneettinen voima, ja vetoteholle yhtälön $P = Fv$.
  - en: I wrote that at constant speed the pulling force equals the magnetic force, and $P = Fv$ for the pulling power.
  - fi-easy: Kirjoitin, että vetävä voima on yhtä suuri kuin magneettinen voima. Kirjoitin vetotehon $P = Fv$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $I = 0{,}50\,\text{A}$, $F = 0{,}060\,\text{N}$ ja $P = 0{,}15\,\text{W}$.

**c4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) muuttuu:

- fi: Vertaa vetotehoa vastuksen lämpötehoon $I^2R = 0{,}15\,\text{W}$: ne ovat yhtä suuret. → Vetotehon vertailu vastuksen lämpötehoon $I^2R = 0{,}15\,\text{W}$: ne ovat yhtä suuret.
- en: Compares the pulling power with the heating power of the resistor, $I^2R = 0.15\,\text{W}$: they are equal. → Comparison of the pulling power with the heating power of the resistor, $I^2R = 0.15\,\text{W}$: they are equal.
- fi-easy: Vertaa vetotehoa vastuksen lämpötehoon $I^2R = 0{,}15\,\text{W}$. Ne ovat yhtä suuret. → Vertailu vastuksen lämpötehoon $I^2R = 0{,}15\,\text{W}$: tehot ovat yhtä suuret.

### Osa d (4 p; kohtia 3 → 4)

**d1** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että päinvastaisessa suunnassa magneettinen voima työntäisi sauvaa eteenpäin, sauva kiihtyisi ja virta kasvaisi: energiaa syntyisi tyhjästä, mikä on ristiriidassa energian säilymisen kanssa.
- en: Explains that in the opposite direction the magnetic force would push the rod forward, the rod would accelerate and the current would grow: energy would be created from nothing, which contradicts the conservation of energy.
- fi-easy: Selittää, että päinvastaisessa suunnassa magneettinen voima työntäisi sauvaa eteenpäin. Sauva kiihtyisi ja virta kasvaisi. Energiaa syntyisi tyhjästä, mikä on ristiriidassa energian säilymisen kanssa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että päinvastaisessa suunnassa magneettinen voima työntäisi sauvaa eteenpäin, sauva kiihtyisi ja virta kasvaisi.
  - en: I wrote that in the opposite direction the magnetic force would push the rod forward, so it would speed up and the current grow.
  - fi-easy: Kirjoitin, että toiseen suuntaan voima työntäisi sauvaa eteenpäin. Sauva kiihtyisi ja virta kasvaisi.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että silloin energiaa syntyisi tyhjästä, mikä on ristiriidassa energian säilymisen kanssa.
  - en: I wrote that energy would then be created from nothing, against conservation of energy.
  - fi-easy: Kirjoitin, että silloin energiaa syntyisi tyhjästä. Se on vastoin energian säilymistä.

**d2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että sauvan liikettä vastustava magneettinen voima tekee negatiivista työtä, ja vetävän voiman tekemä työ muuttuu sähköenergiaksi.
- en: Explains that the magnetic force opposing the motion of the rod does negative work, and the work done by the pulling force is changed into electrical energy.
- fi-easy: Selittää, että sauvan liikettä vastustava magneettinen voima tekee negatiivista työtä. Vetävän voiman tekemä työ muuttuu sähköenergiaksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että liikettä vastustava magneettinen voima tekee negatiivista työtä ja vetävän voiman työ muuttuu sähköenergiaksi.
  - en: I wrote that the opposing magnetic force does negative work and the work of the pulling force becomes electrical energy.
  - fi-easy: Kirjoitin, että liikettä vastustava magneettinen voima tekee negatiivista työtä ja vetävän voiman työ muuttuu sähköenergiaksi.

**d3** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että sähköteho $eI = 0{,}15\,\text{W}$ muuttuu vastuksessa sisäenergiaksi, joka siirtyy lämpönä ympäristöön, ja tämä on sama kuin vetoteho.
- en: States that the electrical power $eI = 0.15\,\text{W}$ is changed in the resistor into internal energy, which is transferred to the surroundings as heat, and this equals the pulling power.
- fi-easy: Toteaa, että sähköteho $eI = 0{,}15\,\text{W}$ muuttuu vastuksessa sisäenergiaksi. Sisäenergia siirtyy lämpönä ympäristöön. Tämä on sama kuin vetoteho.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että sähköteho $eI = 0{,}15\,\text{W}$ muuttuu vastuksessa sisäenergiaksi ja on yhtä suuri kuin vetoteho.
  - en: I wrote that the electrical power $eI = 0.15\,\text{W}$ becomes internal energy in the resistor and equals the pulling power.
  - fi-easy: Kirjoitin, että sähköteho $eI = 0{,}15\,\text{W}$ muuttuu vastuksessa sisäenergiaksi. Se on sama kuin vetoteho.

## fy7-k4 · Pyörivä käämi ja muuntaja (FY7 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Huippuarvo $e_0 \approx 17{,}5\,\text{V}$ ja jakso $T = 25\,\text{ms}$ (esimerkiksi peräkkäisten nollakohtien väli on $12{,}5\,\text{ms}$).)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The peak value is $e_0 \approx 17.5\,\text{V}$ and the period $T = 25\,\text{ms}$ (for example, the interval between successive zeros is $12.5\,\text{ms}$).)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Huippuarvo on $e_0 \approx 17{,}5\,\text{V}$ ja jakso on $T = 25\,\text{ms}$. Peräkkäisten nollakohtien väli on esimerkiksi $12{,}5\,\text{ms}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Luin kuvaajalta jännitteen huippuarvon ja jakson. *(detail: Huippuarvo $e_0 \approx 17{,}5\,\text{V}$ ja jakso $T = 25\,\text{ms}$ (esimerkiksi peräkkäisten nollakohtien väli on $12{,}5\,\text{ms}$).)*
  - en: I read the peak value and the period of the voltage from the graph. *(detail: The peak value is $e_0 \approx 17.5\,\text{V}$ and the period $T = 25\,\text{ms}$ (for example, the interval between successive zeros is $12.5\,\text{ms}$).)*
  - fi-easy: Luin kuvaajasta jännitteen huippuarvon ja jakson. *(detail: Huippuarvo on $e_0 \approx 17{,}5\,\text{V}$ ja jakso on $T = 25\,\text{ms}$. Peräkkäisten nollakohtien väli on esimerkiksi $12{,}5\,\text{ms}$.)*

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $f = 1 / T$ ja $U = e_0 / \sqrt{2}$.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $f = 40\,\text{Hz}$ ja $U \approx 12{,}4\,\text{V}$.

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $e_0 = NBA \cdot 2\pi f$, josta $B = \dfrac{e_0}{NA \cdot 2\pi f}$.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $B \approx 0{,}052\,\text{T}$.

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ideaalisen muuntajan yhtälö $\tfrac{U_1}{U_2} = \tfrac{N_1}{N_2} = \tfrac{I_2}{I_1}$ ratkaistuna: $N_2 = N_1 U_2 / U_1$ ja $I_1 = I_2 U_2 / U_1$.

**c2** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Laskee toisiovirran kuorman tehosta, $I_2 = P / U_2 = 0{,}20\,\text{A}$.
- en: Calculates the secondary current from the power of the load, $I_2 = P / U_2 = 0.20\,\text{A}$.
- fi-easy: Laskee toisiovirran kuorman tehosta: $I_2 = P / U_2 = 0{,}20\,\text{A}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin toisiovirran kuorman tehosta: $I_2 = P / U_2 = 0{,}20\,\text{A}$.
  - en: I calculated the secondary current from the power of the load: $I_2 = P / U_2 = 0.20\,\text{A}$.
  - fi-easy: Laskin toisiovirran kuorman tehosta: $I_2 = P / U_2 = 0{,}20\,\text{A}$.

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $N_2 \approx 2790$ ja $I_1 \approx 3{,}7\,\text{A}$.

### Osa d (4 p; kohtia 2 → 4)

**d1** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että toimiakseen muuntaja tarvitsee ensiökäämin muuttuvan magneettivuon, joka indusoi toisiojännitteen; tasavirta antaa vakiovuon, jolloin toisiossa ei indusoidu jännitettä.
- en: Explains that to work, a transformer needs a changing magnetic flux from the primary coil, which induces the secondary voltage; direct current gives a constant flux, so no voltage is induced in the secondary.
- fi-easy: Selittää, että muuntaja tarvitsee ensiökäämin muuttuvan magneettivuon. Muuttuva vuo indusoi toisiojännitteen. Tasavirta antaa vakiovuon, joten toisioon ei indusoidu jännitettä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että muuntajan toisiojännite indusoituu vain muuttuvasta magneettivuosta, jonka ensiökäämi synnyttää.
  - en: I wrote that the secondary voltage is induced only by a changing flux produced by the primary coil.
  - fi-easy: Kirjoitin, että toisiojännite syntyy vain, kun ensiökäämin vuo muuttuu.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että tasavirta antaa vakiovuon, joten toisioon ei indusoidu jännitettä.
  - en: I wrote that direct current gives a constant flux, so no voltage is induced in the secondary.
  - fi-easy: Kirjoitin, että tasavirta antaa vakiovuon. Siksi toisioon ei synny jännitettä.

**d2** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että samalla teholla suurempi jännite tarkoittaa pienempää virtaa, ja johdon häviöteho $RI^2$ pienenee virran neliön mukaan; muuntaja mahdollistaa jännitteen nostamisen ja laskemisen vaihtovirralla.
- en: Explains that at the same power a higher voltage means a smaller current, and the power loss $RI^2$ of the line decreases with the square of the current; a transformer makes it possible to raise and lower the voltage with alternating current.
- fi-easy: Selittää, että samalla teholla suurempi jännite tarkoittaa pienempää virtaa. Johdon häviöteho $RI^2$ pienenee virran neliön mukaan. Muuntajalla jännitettä voi nostaa ja laskea vaihtovirralla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että samalla teholla suurempi jännite pienentää virtaa ja että johdon häviöteho $RI^2$ pienenee virran neliön mukaan.
  - en: I wrote that at the same power a higher voltage means a smaller current and that the line loss $RI^2$ falls with the square of the current.
  - fi-easy: Kirjoitin, että suurempi jännite pienentää virtaa. Häviöteho $RI^2$ pienenee virran neliön mukaan.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että muuntajalla jännitettä voi nostaa ja laskea vaihtovirralla.
  - en: I wrote that with a transformer the voltage can be raised and lowered when the current is alternating.
  - fi-easy: Kirjoitin, että muuntaja nostaa ja laskee vaihtovirran jännitettä.

## fy7-k5 · Hila ja laserosoitin (FY7 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Maksimin suuntakulmalle $\tan\theta = x / L$ ja $d\sin\theta = k\lambda$, joten $d = \dfrac{k\lambda}{\sin\theta}$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $d \approx 3{,}33\,\mu\text{m}$.

### Osa b (4 p; kohtia 3 → 4)

**b1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Siirtämällä $x$:ää arvon $\pm 2\,\text{mm}$ verran saadaan hilavälin epävarmuudeksi noin $\pm 27$, $\pm 12$ ja $\pm 6\,\text{nm}$ (suhteellisesti $0{,}8\,\%$, $0{,}4\,\%$ ja $0{,}2\,\%$).)*
- en: The uncertainty of the measurement has been estimated. *(detail: Shifting $x$ by $\pm 2\,\text{mm}$ gives the uncertainty of the grating spacing as about $\pm 27$, $\pm 12$ and $\pm 6\,\text{nm}$ (relatively $0.8\,\%$, $0.4\,\%$ and $0.2\,\%$).)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Kun $x$:ää siirretään $\pm 2\,\text{mm}$, hilavälin epävarmuudeksi tulee noin $\pm 27$, $\pm 12$ ja $\pm 6\,\text{nm}$. Suhteellisesti se on $0{,}8\,\%$, $0{,}4\,\%$ ja $0{,}2\,\%$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Laskin kullekin kertaluvulle nanometreinä, paljonko $\pm 2\,\text{mm}$ muuttaa hilaväliä. *(detail: Noin $\pm 27$, $\pm 12$ ja $\pm 6\,\text{nm}$.)*
  - en: For each order I estimated in nanometres how much $\pm 2\,\text{mm}$ changes the grating spacing. *(detail: About $\pm 27$, $\pm 12$ and $\pm 6\,\text{nm}$.)*
  - fi-easy: Laskin kullekin kertaluvulle nanometreinä, paljonko $\pm 2\,\text{mm}$ muuttaa hilaväliä. *(detail: Noin $\pm 27$, $\pm 12$ ja $\pm 6\,\text{nm}$.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Laskin epävarmuudet myös prosentteina ja vertasin niitä toisiinsa. *(detail: $0{,}8\,\%$, $0{,}4\,\%$ ja $0{,}2\,\%$.)*
  - en: I also expressed the uncertainties as percentages and compared them. *(detail: $0.8\,\%$, $0.4\,\%$ and $0.2\,\%$.)*
  - fi-easy: Laskin epävarmuudet myös prosentteina ja vertasin niitä. *(detail: $0{,}8\,\%$, $0{,}4\,\%$ ja $0{,}2\,\%$.)*

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Hilavälit $3{,}327$, $3{,}347$ ja $3{,}321\,\mu\text{m}$, keskiarvo $3{,}33\,\mu\text{m}$ eli noin $300$ viivaa millimetriä kohti.

**b3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Korkein kertaluku $k = 3$ on luotettavin, koska $x$ on suurin ja sama lukemavirhe on pienin osa siitä; tulokset sopivat yhteen noin $0{,}8\,\%$:n tarkkuudella.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Maksimi syntyy vain, jos $\sin\theta = \dfrac{k\lambda}{d} \le 1$, joten $k \le \dfrac{d}{\lambda}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\tfrac{3{,}33\,\mu\text{m}}{532\,\text{nm}} \approx 6{,}3$.

**c3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kertaluvun on oltava kokonaisluku, joten $k_\text{max} = 6$.

### Osa d (5 p; kohtia 4 → 5)

**d1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että keskimaksimi on valkoinen, koska kaikilla aallonpituuksilla aaltojen matkaero on nolla ja ne vahvistavat toisiaan samaan suuntaan.
- en: States that the central maximum is white, because for all wavelengths the path difference of the waves is zero and they reinforce each other in the same direction.
- fi-easy: Toteaa, että keskimaksimi on valkoinen. Kaikilla aallonpituuksilla aaltojen matkaero on nolla, joten ne vahvistavat toisiaan samaan suuntaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että keskimaksimi on valkoinen, koska matkaero on kaikilla aallonpituuksilla nolla.
  - en: I wrote that the central maximum is white because the path difference is zero for all wavelengths.
  - fi-easy: Kirjoitin, että keskimaksimi on valkoinen. Matkaero on nolla kaikilla aallonpituuksilla.

**d2** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että ensimmäisen kertaluvun maksimi syntyy, kun matkaero vierekkäisistä raoista on yksi aallonpituus: suuntakulma kasvaa aallonpituuden mukana, joten valo hajoaa väreiksi.
- en: Explains that the maximum of the first order forms when the path difference from adjacent slits is one wavelength: the direction angle increases with the wavelength, so the light is split into colours.
- fi-easy: Selittää, että ensimmäisen kertaluvun maksimi syntyy, kun vierekkäisistä raoista tulevien aaltojen matkaero on yksi aallonpituus. Suuntakulma kasvaa aallonpituuden mukana, joten valo hajoaa väreiksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ensimmäisen kertaluvun maksimi syntyy, kun vierekkäisistä raoista tulevien aaltojen matkaero on yksi aallonpituus.
  - en: I wrote that the first-order maximum forms where the path difference from adjacent slits is one wavelength.
  - fi-easy: Kirjoitin, että ensimmäisen kertaluvun maksimissa vierekkäisistä raoista tulevien aaltojen matkaero on yksi aallonpituus.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että suuntakulma kasvaa aallonpituuden mukana, joten valo hajoaa väreiksi.
  - en: I wrote that the direction angle grows with wavelength, so the light splits into colours.
  - fi-easy: Kirjoitin, että kulma kasvaa aallonpituuden mukana. Siksi valo hajoaa väreiksi.

**d3** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Toteaa värien järjestyksen: violetti lähimpänä keskimaksimia ja punainen kauimpana, ja jokaisessa kertaluvussa on oma spektrinsä keskimaksimin kummallakin puolella.
- en: States the order of the colours: violet closest to the central maximum and red farthest, and each order has its own spectrum on both sides of the central maximum.
- fi-easy: Toteaa värien järjestyksen: violetti on lähimpänä keskimaksimia ja punainen kauimpana. Jokaisessa kertaluvussa on oma spektrinsä keskimaksimin kummallakin puolella.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että violetti on lähimpänä ja punainen kauimpana keskimaksimista ja että kummallakin puolella on oma spektri.
  - en: I wrote that violet is closest to and red farthest from the central maximum, with a spectrum on both sides.
  - fi-easy: Kirjoitin, että violetti on lähimpänä keskimaksimia ja punainen kauimpana. Molemmilla puolilla on spektri.

**d4** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Huomaa, että korkeammat kertaluvut hajoavat leveämmiksi ja menevät päällekkäin (esimerkiksi kertaluvun $3$ violetti on kertaluvun $2$ punaisen sisäpuolella).
- en: Notes that the higher orders spread wider and overlap (for example, the violet of order $3$ lies inside the red of order $2$).
- fi-easy: Huomaa, että korkeammat kertaluvut leviävät leveämmiksi ja menevät päällekkäin. Esimerkiksi kertaluvun $3$ violetti on kertaluvun $2$ punaisen sisäpuolella.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että korkeammat kertaluvut leviävät leveämmiksi ja menevät päällekkäin. *(detail: Esimerkiksi kertaluvun $3$ violetti on kertaluvun $2$ punaisen sisäpuolella.)*
  - en: I wrote that the higher orders spread wider and overlap. *(detail: For example, the violet of order $3$ lies inside the red of order $2$.)*
  - fi-easy: Kirjoitin, että korkeammat kertaluvut ovat leveämpiä ja menevät päällekkäin. *(detail: Esimerkiksi kertaluvun $3$ violetti on kertaluvun $2$ punaisen sisäpuolella.)*

## fy7-k6 · Tuulipuiston sähkön siirto (FY7 esimerkkikoe)

### Osa a (8 p; kohtia 6 → 8)

**a1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Valitsee mallin itse: siirrettävästä tehosta ja jännitteestä saadaan kaapelin virta, ja kaapelin resistanssissa virta tuottaa lämpötehon.
- en: Chooses the model independently: the current in the cable is obtained from the power transmitted and the voltage, and in the resistance of the cable the current produces heating power.
- fi-easy: Valitsee mallin itse: siirrettävästä tehosta ja jännitteestä saadaan kaapelin virta. Kaapelin resistanssissa virta tuottaa lämpötehon.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin laskettaviksi kaapelin virran siirrettävästä tehosta ja jännitteestä sekä virran kaapeliin tuottaman lämpötehon.
  - en: I chose to calculate the cable current from the transmitted power and voltage, and the heating power it produces in the cable.
  - fi-easy: Valitsin itse, mitä lasken: kaapelin virran tehosta ja jännitteestä sekä kaapelin lämpötehon.

**a2** · nyt 2 p, avain `equation` → 2 rastia à 1 p

Nykyinen:
- fi: Lähtöyhtälö on oikea, ja kysytty suure on ratkaistu siitä ennen lukuarvojen sijoittamista. *(detail: Virta $I = P/U$ ja häviöteho $P_\text{h} = RI^2$ kummallekin siirtojännitteelle.)*
- en: The starting equation is correct, and the quantity asked for is solved from it before the numbers are substituted. *(detail: The current is $I = P/U$ and the power loss $P_\text{h} = RI^2$ for each transmission voltage.)*
- fi-easy: Lähtöyhtälö on oikea. Kysytty suure on ratkaistu siitä ennen kuin lukuarvot sijoitetaan. *(detail: Virta on $I = P/U$ ja häviöteho on $P_\text{h} = RI^2$ kummallekin siirtojännitteelle.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Kirjoitin virralle yhtälön $I = P/U$ kummallekin siirtojännitteelle.
  - en: I wrote $I = P/U$ for the current at both transmission voltages.
  - fi-easy: Kirjoitin virran $I = P/U$ kummallekin jännitteelle.
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Kirjoitin häviöteholle yhtälön, esimerkiksi $P_\text{h} = RI^2$, kummallekin vaihtoehdolle.
  - en: I wrote an equation for the power loss, for example $P_\text{h} = RI^2$, for both options.
  - fi-easy: Kirjoitin häviötehon yhtälön, esimerkiksi $P_\text{h} = RI^2$, kummallekin.

**a3** · nyt 2 p, avain `calculation` → 2 rastia à 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Vaihtoehto A: $600\,\text{A}$ ja $1{,}73\,\text{MW}$; vaihtoehto B: $109\,\text{A}$ ja $57{,}1\,\text{kW}$.)*
- en: The numerical values are substituted with their units, and the calculation is correct. *(detail: Option A: $600\,\text{A}$ and $1.73\,\text{MW}$; option B: $109\,\text{A}$ and $57.1\,\text{kW}$.)*
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Vaihtoehto A: $600\,\text{A}$ ja $1{,}73\,\text{MW}$. Vaihtoehto B: $109\,\text{A}$ ja $57{,}1\,\text{kW}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin vaihtoehdon A virran ja häviötehon. *(detail: $600\,\text{A}$ ja $1{,}73\,\text{MW}$.)*
  - en: I calculated the current and power loss of option A. *(detail: $600\,\text{A}$ and $1.73\,\text{MW}$.)*
  - fi-easy: Laskin vaihtoehdon A virran ja häviötehon. *(detail: $600\,\text{A}$ ja $1{,}73\,\text{MW}$.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Laskin vaihtoehdon B virran ja häviötehon. *(detail: $109\,\text{A}$ ja $57{,}1\,\text{kW}$.)*
  - en: I calculated the current and power loss of option B. *(detail: $109\,\text{A}$ and $57.1\,\text{kW}$.)*
  - fi-easy: Laskin vaihtoehdon B virran ja häviötehon. *(detail: $109\,\text{A}$ ja $57{,}1\,\text{kW}$.)*

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Muuntaa kilovoltit ja megawatit SI-yksiköiksi; häviöt $14\,\%$ ja $0{,}48\,\%$ tehosta.

**a5** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) muuttuu:

- fi: Arvioi, että $14\,\%$:n häviö on liian suuri käytännön siirrolle. → Toteamus, että $14\,\%$:n häviö on liian suuri käytännön siirrolle.
- en: Assesses that a loss of $14\,\%$ is too large for practical transmission. → A statement that a loss of $14\,\%$ is too large for practical transmission.
- fi-easy: Arvioi, että $14\,\%$:n häviö on liian suuri käytännön siirrolle. → $14\,\%$:n häviö on liian suuri käytännön siirrolle.

**a6** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) muuttuu:

- fi: Perustelee eron: samalla teholla jännite $5{,}5$-kertainen, virta $5{,}5$ kertaa pienempi ja häviö neliöllisesti $30$ kertaa pienempi. → Samalla teholla jännite on $5{,}5$-kertainen, virta $5{,}5$ kertaa pienempi ja häviö neliöllisesti $30$ kertaa pienempi.
- en: Justifies the difference: at the same power the voltage is $5.5$ times as large, the current $5.5$ times smaller and the loss, as the square, $30$ times smaller. → At the same power the voltage is $5.5$ times as large, the current $5.5$ times smaller and the loss, as the square, $30$ times smaller.
- fi-easy: Perustelee eron: samalla teholla jännite on $5{,}5$-kertainen, joten virta on $5{,}5$ kertaa pienempi. Häviö on neliöllisesti $30$ kertaa pienempi. → Samalla teholla jännite on $5{,}5$-kertainen, joten virta on $5{,}5$ kertaa pienempi. Häviö on virran neliön mukaan $30$ kertaa pienempi.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ideaalisen muuntajan yhtälö $\tfrac{U_1}{U_2} = \tfrac{N_1}{N_2} = \tfrac{I_2}{I_1}$ ratkaistuna: $N_1 = N_2 U_1 / U_2$.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b3** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että ideaalisessa muuntajassa teho säilyy, joten $20\,\text{kV}$:n puolen virta on $P / U = 600\,\text{A}$.
- en: Concludes that in an ideal transformer the power is conserved, so the current on the $20\,\text{kV}$ side is $P / U = 600\,\text{A}$.
- fi-easy: Päättelee, että ideaalisessa muuntajassa teho säilyy. Siksi $20\,\text{kV}$:n puolen virta on $P / U = 600\,\text{A}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että ideaalisessa muuntajassa teho säilyy, joten $20\,\text{kV}$:n puolen virta on $P / U = 600\,\text{A}$.
  - en: I wrote that power is conserved in an ideal transformer, so the current on the $20\,\text{kV}$ side is $P / U = 600\,\text{A}$.
  - fi-easy: Kirjoitin, että ideaalisessa muuntajassa teho säilyy. Siksi virta on $P / U = 600\,\text{A}$.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $N_1 = 500$ ja $I_1 = 600\,\text{A}$.

### Osa c (4 p; kohtia 3 → 4)

**c1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että häviöenergia on teho kerrottuna ajalla, $E = P_\text{h} t$, ja arvo saadaan hinnalla.
- en: Concludes that the lost energy is the power multiplied by the time, $E = P_\text{h} t$, and its value is obtained with the price.
- fi-easy: Päättelee, että häviöenergia on teho kerrottuna ajalla, $E = P_\text{h} t$. Arvo saadaan hinnalla.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että häviöenergia on $E = P_\text{h} t$ ja että sen arvo saadaan sähkön hinnalla.
  - en: I wrote that the lost energy is $E = P_\text{h} t$ and that its value follows from the price of electricity.
  - fi-easy: Kirjoitin, että häviöenergia on $E = P_\text{h} t$. Sen arvo saadaan hinnalla.

**c2** · nyt 2 p, avain `calculation` → 2 rastia à 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Häviöenergiat $6912\,\text{MWh}$ ja $228\,\text{MWh}$, säästö $\approx 334\,000\,\text{€}$ vuodessa.)*
- en: The numerical values are substituted with their units, and the calculation is correct. *(detail: The lost energies are $6912\,\text{MWh}$ and $228\,\text{MWh}$, a saving of $\approx 334\,000\,\text{€}$ per year.)*
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Häviöenergiat ovat $6912\,\text{MWh}$ ja $228\,\text{MWh}$. Säästö on $\approx 334\,000\,\text{€}$ vuodessa.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin kummankin vaihtoehdon häviöenergian vuodessa. *(detail: $6912\,\text{MWh}$ ja $228\,\text{MWh}$.)*
  - en: I calculated the yearly lost energy of both options. *(detail: $6912\,\text{MWh}$ and $228\,\text{MWh}$.)*
  - fi-easy: Laskin kummankin häviöenergian vuodessa. *(detail: $6912\,\text{MWh}$ ja $228\,\text{MWh}$.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Laskin, kuinka paljon rahaa vaihtoehto B säästää vuodessa. *(detail: Noin $334\,000\,\text{€}$.)*
  - en: I calculated how much money option B saves per year. *(detail: About $334\,000\,\text{€}$.)*
  - fi-easy: Laskin vaihtoehdon B säästön vuodessa. *(detail: Noin $334\,000\,\text{€}$.)*

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Takaisinmaksuaika $3{,}0\,\text{M€} / 0{,}334\,\text{M€/a} \approx 9{,}0\,\text{a}$.

### Osa d (4 p; kohtia 2 → 4)

**d1** · nyt 2 p, avain `assumptions` → 2 rastia à 1 p

Nykyinen:
- fi: Oletus on nimetty, ja sen vaikutus tulokseen on perusteltu. *(detail: Nimeää oletuksia ja perustelee vaikutuksen: tuotanto ei ole vakio (häviö riippuu virran neliöstä), kaapelin resistanssi riippuu lämpötilasta, tehokerroin ja kolmivaihe yksinkertaistettu, muuntajien omat häviöt (noin $0{,}5\,\%$) jätettiin pois, sähkön hinta voi muuttua.)*
- en: The assumption is named, and its effect on the result is justified. *(detail: Names assumptions and justifies their effect: the production is not constant (the loss depends on the square of the current), the resistance of the cable depends on temperature, the power factor and three-phase transmission are simplified, the own losses of the transformers (about $0.5\,\%$) were left out, the price of electricity may change.)*
- fi-easy: Oletus on nimetty. On myös perusteltu, miten se vaikuttaa tulokseen. *(detail: Nimeää oletuksia ja perustelee vaikutuksen. Tuotanto ei ole vakio, ja häviö riippuu virran neliöstä. Kaapelin resistanssi riippuu lämpötilasta. Tehokerroin ja kolmivaihe on yksinkertaistettu. Muuntajien omat häviöt (noin $0{,}5\,\%$) jätettiin pois. Sähkön hinta voi muuttua.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Nimesin laskun oletuksen ja kirjoitin, miten se vaikuttaa tulokseen. *(detail: Esimerkiksi tuotanto ei ole vakio, ja häviö riippuu virran neliöstä.)*
  - en: I named an assumption of the calculation and wrote how it affects the result. *(detail: For example, production is not constant and the loss depends on the square of the current.)*
  - fi-easy: Nimesin laskun oletuksen. Kirjoitin, miten se vaikuttaa tulokseen. *(detail: Esimerkiksi tuotanto ei ole vakio. Häviö riippuu virran neliöstä.)*
- ☐ rasti 2 (oma teksti, tag `transfer`)
  - fi: Nimesin toisen oletuksen ja kirjoitin, miten se vaikuttaa tulokseen. *(detail: Muita: kaapelin resistanssi riippuu lämpötilasta, tehokerroin ja kolmivaihe on yksinkertaistettu, muuntajien omat häviöt (noin $0{,}5\,\%$) jätettiin pois, sähkön hinta voi muuttua.)*
  - en: I named a second assumption and wrote how it affects the result. *(detail: Others: cable resistance depends on temperature, power factor and three-phase transmission are simplified, transformer losses (about $0.5\,\%$) were left out, the price of electricity may change.)*
  - fi-easy: Nimesin toisen oletuksen. Kirjoitin, miten se vaikuttaa. *(detail: Muita: resistanssi riippuu lämpötilasta. Tehokerroin ja kolmivaihe on yksinkertaistettu. Muuntajien häviöt (noin $0{,}5\,\%$) jätettiin pois. Sähkön hinta voi muuttua.)*

**d2** · nyt 2 p, avain `conclusion` → 2 rastia à 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Perustelee valinnan luvuilla: B säästää häviöitä noin $0{,}33\,\text{M€}$ vuodessa ja maksaa itsensä takaisin noin $9$–$10$ vuodessa, joten B on kannattava, jos laitteiden käyttöikä on selvästi pidempi; huomioi myös jännitehäviö kaapelissa (A: $14\,\%$) ja eristyksen sekä turvallisuuden kustannukset.)*
- en: The conclusion answers the question and is based on the data. *(detail: Justifies the choice with numbers: B saves about $0.33\,\text{M€}$ per year in losses and pays for itself in about $9$–$10$ years, so B is profitable if the service life of the equipment is clearly longer; also takes into account the voltage drop in the cable (A: $14\,\%$) and the costs of insulation and safety.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Perustelee valinnan luvuilla. B säästää häviöitä noin $0{,}33\,\text{M€}$ vuodessa ja maksaa itsensä takaisin noin $9$–$10$ vuodessa. B on siis kannattava, jos laitteiden käyttöikä on selvästi pidempi. Huomioi myös jännitehäviö kaapelissa (A: $14\,\%$) sekä eristyksen ja turvallisuuden kustannukset.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Valitsin vaihtoehdon ja kirjoitin syyksi vuosisäästön ja takaisinmaksuajan lukuina. *(detail: B säästää noin $0{,}33\,\text{M€}$ vuodessa ja maksaa itsensä takaisin noin $9$–$10$ vuodessa.)*
  - en: I chose an option and gave the yearly saving and the payback time in numbers as the reason. *(detail: B saves about $0.33\,\text{M€}$ a year and pays for itself in about $9$–$10$ years.)*
  - fi-easy: Valitsin vaihtoehdon. Kirjoitin syyksi säästön ja takaisinmaksuajan lukuina. *(detail: B säästää noin $0{,}33\,\text{M€}$ vuodessa. Takaisinmaksu kestää noin $9$–$10$ vuotta.)*
- ☐ rasti 2 (oma teksti, tag `communication`)
  - fi: Vertasin laitteiden käyttöikää takaisinmaksuaikaan tai otin huomioon jännitehäviön tai eristyksen ja turvallisuuden kustannukset. *(detail: A:ssa jännitehäviö on $14\,\%$.)*
  - en: I compared the service life of the equipment with the payback time, or took into account the voltage drop or the costs of insulation and safety. *(detail: In option A the voltage drop is $14\,\%$.)*
  - fi-easy: Vertasin laitteiden käyttöikää takaisinmaksuaikaan. Tai otin huomioon jännitehäviön tai eristyksen ja turvallisuuden hinnan. *(detail: A:ssa jännitehäviö on $14\,\%$.)*

## fy7-k7 · Hehkulampun spektri (FY7 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Valitsee muuttujat, joilla riippuvuus on suora: $\lambda_\text{max}$ ja $1/T$ (tai $T$ ja $1/\lambda_\text{max}$), ja laskee käänteisluvut oikein (esimerkiksi $1/T \approx 4{,}55$, $4{,}17$, $3{,}85$, $3{,}57$ ja $3{,}33 \cdot 10^{-4}\,\text{K}^{-1}$).
- en: Chooses variables for which the dependence is a straight line: $\lambda_\text{max}$ and $1/T$ (or $T$ and $1/\lambda_\text{max}$), and calculates the reciprocals correctly (for example $1/T \approx 4.55$, $4.17$, $3.85$, $3.57$ and $3.33 \cdot 10^{-4}\,\text{K}^{-1}$).
- fi-easy: Valitsee muuttujat, joilla riippuvuus on suora: $\lambda_\text{max}$ ja $1/T$ (tai $T$ ja $1/\lambda_\text{max}$). Laskee käänteisluvut oikein, esimerkiksi $1/T \approx 4{,}55$, $4{,}17$, $3{,}85$, $3{,}57$ ja $3{,}33 \cdot 10^{-4}\,\text{K}^{-1}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin akseleille muuttujat, joilla riippuvuus on suora ($\lambda_\text{max}$ ja $1/T$ tai $T$ ja $1/\lambda_\text{max}$), ja laskin käänteisluvut. *(detail: Esimerkiksi $1/T \approx 4{,}55$, $4{,}17$, $3{,}85$, $3{,}57$ ja $3{,}33 \cdot 10^{-4}\,\text{K}^{-1}$.)*
  - en: I chose variables that give a straight line ($\lambda_\text{max}$ and $1/T$, or $T$ and $1/\lambda_\text{max}$) and calculated the reciprocals. *(detail: For example $1/T \approx 4.55$, $4.17$, $3.85$, $3.57$ and $3.33 \cdot 10^{-4}\,\text{K}^{-1}$.)*
  - fi-easy: Valitsin muuttujat, joilla kuvaaja on suora: $\lambda_\text{max}$ ja $1/T$ (tai $T$ ja $1/\lambda_\text{max}$). Laskin käänteisluvut. *(detail: Esimerkiksi $1/T \approx 4{,}55$, $4{,}17$, $3{,}85$, $3{,}57$ ja $3{,}33 \cdot 10^{-4}\,\text{K}^{-1}$.)*

**a2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a4** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Pisteisiin on sovitettu suora, joka kulkee origon kautta, koska malli $\lambda_\text{max} = b \cdot \tfrac{1}{T}$ ei sisällä vakiotermiä; suora ei ole murtoviiva.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A line has been fitted to the points that passes through the origin, because the model $\lambda_\text{max} = b \cdot \tfrac{1}{T}$ has no constant term; the line is not a broken line.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Pisteisiin on sovitettu suora, joka kulkee origon kautta, koska malli $\lambda_\text{max} = b \cdot \tfrac{1}{T}$ ei sisällä vakiotermiä. Suora ei ole murtoviiva.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Piirsin pisteisiin sopivan suoran enkä yhdistänyt pisteitä murtoviivaksi.
  - en: I drew a straight line that fits the points and did not join them into a broken line.
  - fi-easy: Piirsin pisteisiin sopivan suoran. En yhdistänyt pisteitä murtoviivaksi.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin suoran kulkemaan origon kautta, koska mallissa ei ole vakiotermiä. *(detail: $\lambda_\text{max} = b \cdot \tfrac{1}{T}$)*
  - en: I drew the line through the origin because the model has no constant term. *(detail: $\lambda_\text{max} = b \cdot \tfrac{1}{T}$)*
  - fi-easy: Piirsin suoran origon kautta, koska mallissa ei ole vakiotermiä. *(detail: $\lambda_\text{max} = b \cdot \tfrac{1}{T}$)*

### Osa b (3 p; kohtia 3 → 3)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Mallista $\lambda_\text{max} = b \cdot \tfrac{1}{T}$ suoran kulmakerroin on $b$.

**b2** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kulmakerroin määritetään kuvaajalta: joko luetaan suoralta kaksi kaukana toisistaan olevaa pistettä, esimerkiksi $(2{,}0 \cdot 10^{-4}\,\text{K}^{-1};\ 550\,\text{nm})$ ja $(4{,}0 \cdot 10^{-4}\,\text{K}^{-1};\ 1100\,\text{nm})$, tai käytetään laskentaohjelman sovitusta.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope is determined from the graph: either two points far apart are read from the line, for example $(2.0 \cdot 10^{-4}\,\text{K}^{-1};\ 550\,\text{nm})$ and $(4.0 \cdot 10^{-4}\,\text{K}^{-1};\ 1100\,\text{nm})$, or the fit of a computing program is used.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kulmakerroin määritetään kuvaajalta. Voit lukea suoralta kaksi kaukana toisistaan olevaa pistettä, esimerkiksi $(2{,}0 \cdot 10^{-4}\,\text{K}^{-1};\ 550\,\text{nm})$ ja $(4{,}0 \cdot 10^{-4}\,\text{K}^{-1};\ 1100\,\text{nm})$. Voit myös käyttää laskentaohjelman sovitusta.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Määritin kulmakertoimen kahdesta kaukana toisistaan olevasta suoran pisteestä, jotka kirjoitin tai merkitsin näkyviin, tai laskentaohjelman sovituksella, jonka tuloksen kirjoitin. *(detail: Kulmakerroin määritetään kuvaajalta: joko luetaan suoralta kaksi kaukana toisistaan olevaa pistettä, esimerkiksi $(2{,}0 \cdot 10^{-4}\,\text{K}^{-1};\ 550\,\text{nm})$ ja $(4{,}0 \cdot 10^{-4}\,\text{K}^{-1};\ 1100\,\text{nm})$, tai käytetään laskentaohjelman sovitusta.)*
  - en: I determined the slope from two points on the line far apart, which I wrote down or marked, or with a software fit whose result I wrote down. *(detail: The slope is determined from the graph: either two points far apart are read from the line, for example $(2.0 \cdot 10^{-4}\,\text{K}^{-1};\ 550\,\text{nm})$ and $(4.0 \cdot 10^{-4}\,\text{K}^{-1};\ 1100\,\text{nm})$, or the fit of a computing program is used.)*
  - fi-easy: Määritin kulmakertoimen kahdesta kaukana olevasta suoran pisteestä ja kirjoitin pisteet näkyviin. Tai käytin tietokoneen sovitusta ja kirjoitin tuloksen. *(detail: Kulmakerroin määritetään kuvaajalta. Voit lukea suoralta kaksi kaukana toisistaan olevaa pistettä, esimerkiksi $(2{,}0 \cdot 10^{-4}\,\text{K}^{-1};\ 550\,\text{nm})$ ja $(4{,}0 \cdot 10^{-4}\,\text{K}^{-1};\ 1100\,\text{nm})$. Voit myös käyttää laskentaohjelman sovitusta.)*

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Muuntaa nanometrit metreiksi: $b \approx 2{,}75 \cdot 10^{-3}\,\text{m} \cdot \text{K}$.

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Poikkeama $\tfrac{2{,}898 - 2{,}76}{2{,}898} \approx 4{,}8\,\%$.

**c2** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) muuttuu:

- fi: Arvioi satunnaisen epävarmuuden: lämpötilan $\pm 50\,\text{K}$ ($\approx 2\,\%$) ja aallonpituuden $\pm 15\,\text{nm}$ ($\approx 1\,\%$) yhdistelmä on noin $2$–$3\,\%$. → Lämpötilan $\pm 50\,\text{K}$ ($\approx 2\,\%$) ja aallonpituuden $\pm 15\,\text{nm}$ ($\approx 1\,\%$) yhdistelmä on noin $2$–$3\,\%$.
- en: Estimates the random uncertainty: the combination of the temperature $\pm 50\,\text{K}$ ($\approx 2\,\%$) and the wavelength $\pm 15\,\text{nm}$ ($\approx 1\,\%$) is about $2$–$3\,\%$. → The combination of the temperature $\pm 50\,\text{K}$ ($\approx 2\,\%$) and the wavelength $\pm 15\,\text{nm}$ ($\approx 1\,\%$) is about $2$–$3\,\%$.
- fi-easy: Arvioi satunnaisen epävarmuuden. Lämpötilan $\pm 50\,\text{K}$ ($\approx 2\,\%$) ja aallonpituuden $\pm 15\,\text{nm}$ ($\approx 1\,\%$) yhdistelmä on noin $2$–$3\,\%$. → Lämpötilan $\pm 50\,\text{K}$ ($\approx 2\,\%$) ja aallonpituuden $\pm 15\,\text{nm}$ ($\approx 1\,\%$) yhdessä ovat noin $2$–$3\,\%$.

**c3** · nyt 1 p, avain `error_sources` → 1 rasti 1 p

Nykyinen:
- fi: Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *(detail: Nimeää virhelähteen ja sen suunnan, esimerkiksi volframi ei ole musta kappale: sen emissiokyky pienenee aallonpituuden kasvaessa, ja huippu siirtyy hiukan lyhyemmälle aallonpituudelle, joten $b$ tulee liian pieneksi.)*
- en: The main sources of error are named, and it is explained how they affect the result. *(detail: Names a source of error and its direction, for example tungsten is not a black body: its emissivity decreases as the wavelength increases, and the peak shifts slightly to a shorter wavelength, so $b$ comes out too small.)*
- fi-easy: Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. *(detail: Nimeää virhelähteen ja sen suunnan. Esimerkiksi volframi ei ole musta kappale: sen emissiokyky eli kyky säteillä pienenee aallonpituuden kasvaessa. Huippu siirtyy hiukan lyhyemmälle aallonpituudelle, joten $b$ tulee liian pieneksi.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin yhden virhelähteen ja kirjoitin, kumpaan suuntaan se muuttaa tulosta. *(detail: Esimerkiksi volframi ei ole musta kappale: sen emissiokyky pienenee aallonpituuden kasvaessa, huippu siirtyy hiukan lyhyemmälle aallonpituudelle ja $b$ tulee liian pieneksi.)*
  - en: I named one source of error and wrote which way it shifts the result. *(detail: For example, tungsten is not a black body: its emissivity falls as the wavelength grows, the peak shifts slightly shorter and $b$ comes out too small.)*
  - fi-easy: Nimesin yhden virhelähteen. Kirjoitin, suurentaako vai pienentääkö se tulosta. *(detail: Esimerkiksi volframi ei ole musta kappale. Sen emissiokyky pienenee aallonpituuden kasvaessa. Siksi huippu siirtyy hieman lyhyemmälle ja $b$ tulee liian pieneksi.)*

**c4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Poikkeama on suurempi kuin satunnainen epävarmuus ja kaikki pisteet ovat samalla puolella, joten ero on todennäköisesti systemaattinen.

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda_\text{max} = b / T$.

**d2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Muuntaa lämpötilan kelvineiksi: $T = 306{,}15\,\text{K}$.

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda_\text{max} \approx 9{,}5\,\mu\text{m}$.

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Huippu on infrapunassa, jota silmä ei näe mutta lämpökamera havaitsee; iho säteilee myös näkyvän valon aallonpituuksilla niin vähän, ettei se näy.

### Osa e (4 p; kohtia 4 → 4)

**e1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $T = b / \lambda_\text{max}$.

**e2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $T = \tfrac{2{,}898 \cdot 10^{-3}\,\text{m} \cdot \text{K}}{550 \cdot 10^{-9}\,\text{m}} \approx 5270\,\text{K}$.

**e3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Lampun käyttölämpötilassa $2200$–$3000\,\text{K}$ huippu on infrapunassa ($1{,}3$–$0{,}97\,\mu\text{m}$), ja näkyvän valon huippu vaatisi lämpötilan $5270\,\text{K}$, joka ylittää volframin sulamispisteen: suurin osa säteilystä on näkymätöntä lämpösäteilyä ja hyötysuhde valon tuotossa on pieni.

**e4** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Malli on testattu vain alueella $2200$–$3000\,\text{K}$, joten päättely ulkopuolisesta alueesta on ekstrapolointia; todellinen lanka ei ole täysin musta kappale, eikä Wienin laki kerro, kuinka suuri osa säteilystä on näkyvää.

## fy8-s1 · Revontulet (FY8 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Laskee kummankin värin fotonin energian, $2{,}22\,\text{eV}$ ja $1{,}97\,\text{eV}$, ja yhdistää sen kuvan tasojen erotukseen: vihreä ylemmästä viritystilasta alempaan, punainen alemmasta viritystilasta perustilaan.
- en: Calculates the photon energy of each colour, $2.22\,\text{eV}$ and $1.97\,\text{eV}$, and connects it to the difference of the levels in the figure: green from the second excited state to the lower one, red from the first excited state to the ground state.
- fi-easy: Laskee kummankin värin fotonin energian, $2{,}22\,\text{eV}$ ja $1{,}97\,\text{eV}$. Fotoni on valon hiukkanen. Yhdistää energiat kuvan tasojen erotukseen: vihreä syntyy siirtymässä ylemmästä viritystilasta alempaan ja punainen siirtymässä alemmasta viritystilasta perustilaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin kummankin värin fotonin energian ($2{,}22\,\text{eV}$ ja $1{,}97\,\text{eV}$) ja kirjoitin, mitkä tasojen erotukset tuottavat vihreän ja punaisen. *(detail: Vihreä ylemmästä viritystilasta alempaan, punainen alemmasta viritystilasta perustilaan.)*
  - en: I calculated the photon energy of each colour ($2.22\,\text{eV}$ and $1.97\,\text{eV}$) and wrote which level differences give green and red. *(detail: Green from the second excited state to the lower one, red from the first excited state to the ground state.)*
  - fi-easy: Laskin kummankin värin fotonin energian: $2{,}22\,\text{eV}$ ja $1{,}97\,\text{eV}$. Kirjoitin, mitkä tasojen erot antavat vihreän ja punaisen. *(detail: Vihreä: ylemmästä viritystilasta alempaan. Punainen: alemmasta viritystilasta perustilaan.)*

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Fotonin energia on tasojen erotus $E = \dfrac{hc}{\lambda}$, josta $\lambda = \dfrac{hc}{E}$; kolmas siirtymä on ylemmästä viritystilasta suoraan perustilaan, $E = 4{,}19\,\text{eV}$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda \approx 296\,\text{nm}$, kun elektronivoltit on muunnettu jouleiksi sijoittamalla.

**a4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Aallonpituus on ultraviolettialueella, lyhyempi kuin näkyvän valon noin $380\,\text{nm}$, joten silmä ei näe sitä.

### Osa b (3 p; kohtia 3 → 3)

**b1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että elektroni menettää jokaisessa virittävässä törmäyksessä vähintään tasojen erotuksen $4{,}19\,\text{eV}$, joten virityksiä on enintään liike-energian ja tämän energian osamäärä.
- en: Justifies that in every exciting collision the electron loses at least the difference of the levels, $4.19\,\text{eV}$, so the number of excitations is at most the quotient of the kinetic energy and this energy.
- fi-easy: Perustelee, että elektroni menettää jokaisessa virittävässä törmäyksessä vähintään tasojen erotuksen $4{,}19\,\text{eV}$. Virityksiä on siis enintään liike-energian ja tämän energian osamäärä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että elektroni menettää virittävässä törmäyksessä vähintään $4{,}19\,\text{eV}$, joten virityksiä on enintään liike-energia jaettuna tällä energialla.
  - en: I wrote that the electron loses at least $4.19\,\text{eV}$ in each exciting collision, so there are at most its kinetic energy divided by this many excitations.
  - fi-easy: Kirjoitin, että elektroni menettää törmäyksessä vähintään $4{,}19\,\text{eV}$. Virityksiä on enintään liike-energia jaettuna tällä.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $5000\,\text{eV} : 4{,}19\,\text{eV} \approx 1190$, kun $1\,\text{keV} = 1000\,\text{eV}$ on sijoitettu.

**b3** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Oletus: kaikki energia kuluu tähän viritykseen. Todellisuudessa osa kuluu ionisaatioon, typpimolekyylien virittämiseen ja muihin tasoihin, joten virityksiä on vähemmän.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että atomin energia voi olla vain tiettyjä arvoja, joten fotonin energia ja siksi aallonpituus on aina jonkin kahden tason erotuksen mukainen, ja spektrissä on vain näitä viivoja.
- en: Explains that the energy of an atom can have only certain values, so the energy of a photon, and therefore the wavelength, always corresponds to the difference of some two levels, and the spectrum has only these lines.
- fi-easy: Selittää, että atomin energia voi olla vain tiettyjä arvoja. Fotonin energia ja siksi myös aallonpituus vastaa aina jonkin kahden tason erotusta. Spektrissä on siksi vain näitä viivoja.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että atomin energia voi olla vain tiettyjä arvoja, joten fotonin energia on aina kahden tason erotus ja spektrissä on vain tiettyjä viivoja.
  - en: I wrote that an atom's energy can have only certain values, so a photon's energy is a difference of two levels and the spectrum has only certain lines.
  - fi-easy: Kirjoitin, että atomin energia voi olla vain tiettyjä arvoja. Siksi spektrissä on vain tiettyjä viivoja.

**c2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että tiheässä ilmassa viritetty atomi törmää toiseen hiukkaseen paljon useammin kuin kerran $110\,\text{s}$:ssa, ja törmäys purkaa viritystilan, jolloin energia siirtyy toiselle hiukkaselle eikä fotonia synny.
- en: Explains that in dense air an excited atom collides with another particle much more often than once in $110\,\text{s}$, and the collision releases the excited state so that the energy goes to the other particle and no photon is produced.
- fi-easy: Selittää, että tiheässä ilmassa viritetty atomi törmää toiseen hiukkaseen paljon useammin kuin kerran $110\,\text{s}$:ssa. Törmäys purkaa viritystilan: energia siirtyy toiselle hiukkaselle, eikä fotonia synny.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että tiheässä ilmassa viritetty atomi törmää ennen kuin ehtii säteillä ($110\,\text{s}$:ssa moneen kertaan) ja että törmäys purkaa viritystilan ilman fotonia.
  - en: I wrote that in dense air the excited atom collides many times within $110\,\text{s}$, before it can radiate, and the collision de-excites it without a photon.
  - fi-easy: Kirjoitin, että tiheässä ilmassa atomi törmää monta kertaa $110\,\text{s}$:n aikana eikä ehdi säteillä. Törmäys purkaa viritystilan ilman fotonia.

**c3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että ylemmän tason $0{,}7\,\text{s}$:n elinaika on niin lyhyt, että moni atomi ehtii lähettää vihreän fotonin ennen törmäystä myös tiheämmässä ilmassa.
- en: Explains that the lifetime of the upper level, $0.7\,\text{s}$, is so short that many atoms have time to emit a green photon before a collision even in denser air.
- fi-easy: Selittää, että ylemmän tason elinaika $0{,}7\,\text{s}$ on niin lyhyt, että moni atomi ehtii lähettää vihreän fotonin ennen törmäystä myös tiheämmässä ilmassa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ylemmän tason elinaika $0{,}7\,\text{s}$ on niin lyhyt, että moni atomi ehtii lähettää vihreän fotonin ennen törmäystä myös tiheämmässä ilmassa.
  - en: I wrote that the upper level's lifetime, $0.7\,\text{s}$, is so short that many atoms emit a green photon before a collision even in denser air.
  - fi-easy: Kirjoitin, että elinaika $0{,}7\,\text{s}$ on lyhyt. Moni atomi ehtii lähettää vihreän fotonin ennen törmäystä, vaikka ilma on tiheämpää.

**c4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Punainen valo vaatii harvan ilman, jossa törmäyksiä on vähän: siksi se syntyy korkealla, ja selitys on kytketty annettuihin korkeuksiin ja elinaikoihin.

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Pisin aallonpituus vastaa pienintä riittävää fotonin energiaa: $\lambda_\text{max} = \dfrac{hc}{E}$.

**d2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda_\text{max} \approx 1110\,\text{nm}$ (noin $1{,}1\,\mu\text{m}$); kenno havaitsee siis revontulten vihreän ja punaisen valon.

**d3** · nyt 1 p, oma teksti, tag `math` → 1 rasti 1 p

Nykyinen:
- fi: Laskee tai perustelee, että $1500\,\text{nm}$:n fotonin energia, noin $0{,}83\,\text{eV}$, on pienempi kuin $1{,}12\,\text{eV}$.
- en: Calculates or justifies that the energy of a $1500\,\text{nm}$ photon, about $0.83\,\text{eV}$, is smaller than $1.12\,\text{eV}$.
- fi-easy: Laskee tai perustelee, että $1500\,\text{nm}$:n fotonin energia, noin $0{,}83\,\text{eV}$, on pienempi kuin $1{,}12\,\text{eV}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Näytin laskulla tai rajan $1110\,\text{nm}$ avulla, että $1500\,\text{nm}$:n fotonin energia on pienempi kuin $1{,}12\,\text{eV}$.
  - en: I showed, by calculation or with the $1110\,\text{nm}$ limit, that a $1500\,\text{nm}$ photon has less than $1.12\,\text{eV}$.
  - fi-easy: Näytin laskulla tai rajan $1110\,\text{nm}$ avulla, että $1500\,\text{nm}$:n fotonin energia on alle $1{,}12\,\text{eV}$.

**d4** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että voimakkaampi säteily tarkoittaa enemmän fotoneja, ei suurempaa fotonin energiaa: yksikään fotoni ei nosta elektronia johtavuusvyölle, joten väite on väärä.
- en: Explains that more intense radiation means more photons, not a greater photon energy: no single photon raises an electron to the conduction band, so the claim is false.
- fi-easy: Selittää, että voimakkaampi säteily tarkoittaa enemmän fotoneja, ei suurempaa fotonin energiaa. Yksikään fotoni ei nosta elektronia johtavuusvyölle, joten väite on väärä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että väite on väärä: voimakkaampi säteily tuo lisää fotoneja, mutta yksittäisen fotonin energia ei kasva eikä riitä.
  - en: I wrote that the claim is false: stronger radiation brings more photons, but a single photon's energy does not grow and is still not enough.
  - fi-easy: Kirjoitin, että väite on väärä. Voimakkaampi säteily tuo lisää fotoneja, mutta yhden fotonin energia ei kasva.

## fy8-s2 · Marsmönkijän voimanlähde (FY8 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Reaktioyhtälö ${}^{238}_{94}\text{Pu} \rightarrow {}^{234}_{92}\text{U} + {}^{4}_{2}\text{He}$, jossa nukleoniluku ja varaus säilyvät.
- en: Reaction equation ${}^{238}_{94}\text{Pu} \rightarrow {}^{234}_{92}\text{U} + {}^{4}_{2}\text{He}$, in which the nucleon number and the charge are conserved.
- fi-easy: Reaktioyhtälö on ${}^{238}_{94}\text{Pu} \rightarrow {}^{234}_{92}\text{U} + {}^{4}_{2}\text{He}$. Nukleoniluku ja varaus säilyvät eli pysyvät samoina.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin reaktioyhtälön ${}^{238}_{94}\text{Pu} \rightarrow {}^{234}_{92}\text{U} + {}^{4}_{2}\text{He}$, jossa nukleoniluku ja varaus säilyvät.
  - en: I wrote the reaction ${}^{238}_{94}\text{Pu} \rightarrow {}^{234}_{92}\text{U} + {}^{4}_{2}\text{He}$, in which nucleon number and charge are conserved.
  - fi-easy: Kirjoitin reaktioyhtälön ${}^{238}_{94}\text{Pu} \rightarrow {}^{234}_{92}\text{U} + {}^{4}_{2}\text{He}$. Nukleoniluku ja varaus säilyvät.

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q = (m_\text{Pu} - m_\text{U} - m_\text{He})\,c^2$ atomimassoilla; elektronien määrä on kummallakin puolella sama, joten niiden massat kumoutuvat.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Massavaje $0{,}006005\,\text{u}$, ja $1\,\text{u} = 931{,}5\,\tfrac{\text{MeV}}{c^2}$ on sijoitettu.

**a4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q \approx 5{,}59\,\text{MeV}$

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että aktiivisuus on teho jaettuna yhden hajoamisen energialla, $A = \dfrac{P}{Q} \approx 2{,}2 \cdot 10^{15}\,\text{Bq}$, kun $Q$ on muunnettu jouleiksi.
- en: Justifies that the activity is the power divided by the energy of one decay, $A = \dfrac{P}{Q} \approx 2.2 \cdot 10^{15}\,\text{Bq}$, when $Q$ has been converted to joules.
- fi-easy: Perustelee, että aktiivisuus on teho jaettuna yhden hajoamisen energialla: $A = \dfrac{P}{Q} \approx 2{,}2 \cdot 10^{15}\,\text{Bq}$. Aktiivisuus kertoo, kuinka monta hajoamista tapahtuu sekunnissa. Energia $Q$ on muutettu jouleiksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin aktiivisuuden tehosta ja yhden hajoamisen energiasta (jouleina): $A = \dfrac{P}{Q} \approx 2{,}2 \cdot 10^{15}\,\text{Bq}$.
  - en: I calculated the activity from the power and the energy of one decay (in joules): $A = \dfrac{P}{Q} \approx 2.2 \cdot 10^{15}\,\text{Bq}$.
  - fi-easy: Laskin aktiivisuuden: $A = \dfrac{P}{Q} \approx 2{,}2 \cdot 10^{15}\,\text{Bq}$. Muutin energian $Q$ jouleiksi.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $A = \lambda N$, missä $\lambda = \dfrac{\ln 2}{T_{1/2}}$ ja $T_{1/2}$ sekunteina, ja $m = N m_\text{Pu}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $m \approx 3{,}5\,\text{kg}$

**b4** · nyt 1 p, avain `reasonableness` → 1 rasti 1 p

Nykyinen:
- fi: Tuloksen järkevyys on arvioitu. *(detail: Plutoniumin osuus $\text{PuO}_2$:sta on $238 : 270$, eli plutoniumia on noin $4{,}2\,\text{kg}$, joten noin $83\,\%$ siitä on plutonium-238:aa ja loput muita plutoniumin isotooppeja.)*
- en: The reasonableness of the result has been assessed. *(detail: The plutonium makes up $238 : 270$ of the $\text{PuO}_2$, so there is about $4.2\,\text{kg}$ of plutonium, and about $83\,\%$ of it is plutonium-238 and the rest are other isotopes of plutonium.)*
- fi-easy: Tuloksen järkevyys on arvioitu. *(detail: Plutoniumin osuus $\text{PuO}_2$:sta on $238 : 270$, joten plutoniumia on noin $4{,}2\,\text{kg}$. Noin $83\,\%$ siitä on plutonium-238:aa. Loput on muita plutoniumin isotooppeja.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, kuinka suuri osa generaattorin plutoniumista on plutonium-238:aa (noin $83\,\%$), ja tarkistin, että osuus on alle $100\,\%$. *(detail: Plutoniumin osuus $\text{PuO}_2$:sta on $238 : 270$, eli plutoniumia on noin $4{,}2\,\text{kg}$, joten noin $83\,\%$ siitä on plutonium-238:aa ja loput muita plutoniumin isotooppeja.)*
  - en: I calculated what fraction of the generator's plutonium is plutonium-238 (about $83\,\%$) and checked that it is below $100\,\%$. *(detail: The plutonium makes up $238 : 270$ of the $\text{PuO}_2$, so there is about $4.2\,\text{kg}$ of plutonium, and about $83\,\%$ of it is plutonium-238 and the rest are other isotopes of plutonium.)*
  - fi-easy: Laskin, kuinka suuri osa plutoniumista on plutonium-238:aa (noin $83\,\%$). Tarkistin, että osuus on alle $100\,\%$. *(detail: Plutoniumin osuus $\text{PuO}_2$:sta on $238 : 270$, joten plutoniumia on noin $4{,}2\,\text{kg}$. Noin $83\,\%$ siitä on plutonium-238:aa. Loput on muita plutoniumin isotooppeja.)*

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Polonium-210: puoliintumisaika on lyhyt lentoon verrattuna; teho putoaisi jo vuodessa noin kuudesosaan.
- en: Polonium-210: the half-life is short compared with the flight; the power would fall to about one sixth already in a year.
- fi-easy: Polonium-210: puoliintumisaika on lyhyt lentoon verrattuna. Teho putoaisi jo vuodessa noin kuudesosaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Hylkäsin polonium-210:n, koska sen puoliintumisaika on lentoon verrattuna lyhyt ja teho putoaisi nopeasti. *(detail: Teho putoaisi jo vuodessa noin kuudesosaan.)*
  - en: I rejected polonium-210 because its half-life is short compared with the flight and the power would fall quickly. *(detail: The power would fall to about one sixth already in a year.)*
  - fi-easy: Hylkäsin polonium-210:n. Sen puoliintumisaika on liian lyhyt, ja teho putoaisi nopeasti. *(detail: Teho putoaisi vuodessa noin kuudesosaan.)*

**c2** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Uraani-238: aktiivisuus ytimien määrää kohti on kääntäen verrannollinen puoliintumisaikaan, joten se on noin $5 \cdot 10^{7}$ kertaa pienempi kuin plutonium-238:lla, ja tarvittava massa olisi valtava.
- en: Uranium-238: the activity per nucleus is inversely proportional to the half-life, so it is about $5 \cdot 10^{7}$ times smaller than for plutonium-238, and the required mass would be enormous.
- fi-easy: Uraani-238: aktiivisuus ytimien määrää kohti on kääntäen verrannollinen puoliintumisaikaan. Se on siis noin $5 \cdot 10^{7}$ kertaa pienempi kuin plutonium-238:lla, ja tarvittava massa olisi valtava.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Hylkäsin uraani-238:n, koska pitkän puoliintumisaikansa vuoksi sen aktiivisuus on pieni ja tarvittava massa olisi valtava. *(detail: Aktiivisuus ydintä kohti on noin $5 \cdot 10^{7}$ kertaa pienempi kuin plutonium-238:lla.)*
  - en: I rejected uranium-238 because with its long half-life its activity is small and the mass needed would be enormous. *(detail: The activity per nucleus is about $5 \cdot 10^{7}$ times smaller than for plutonium-238.)*
  - fi-easy: Hylkäsin uraani-238:n. Sen aktiivisuus on pieni, joten massaa tarvittaisiin valtavasti. *(detail: Aktiivisuus ydintä kohti on noin $5 \cdot 10^{7}$ kertaa pienempi kuin plutonium-238:lla.)*

**c3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Koboltti-60: läpitunkeva gammasäteily vaatisi raskaan suojan ja vaurioittaisi elektroniikkaa, kun taas alfahiukkaset pysähtyvät jo polttoaineeseen ja niiden energia muuttuu sisäenergiaksi.
- en: Cobalt-60: the penetrating gamma radiation would require heavy shielding and would damage the electronics, whereas alpha particles stop already in the fuel and their energy is turned into internal energy.
- fi-easy: Koboltti-60: läpitunkeva gammasäteily vaatisi raskaan suojan ja vaurioittaisi elektroniikkaa. Alfahiukkaset taas pysähtyvät jo polttoaineeseen, ja niiden energia muuttuu sisäenergiaksi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Hylkäsin koboltti-60:n, koska sen gammasäteily vaatisi raskaan suojan ja vaurioittaisi elektroniikkaa, kun taas alfahiukkaset pysähtyvät polttoaineeseen.
  - en: I rejected cobalt-60 because its gamma radiation would need heavy shielding and damage the electronics, whereas alpha particles stop in the fuel.
  - fi-easy: Hylkäsin koboltti-60:n, koska sen gammasäteily vaatisi raskaan suojan ja vaurioittaisi elektroniikkaa, kun taas alfahiukkaset pysähtyvät polttoaineeseen.

**c4** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että alfasäteily ei läpäise generaattorin kuorta, mutta plutonium on hyvin vaarallista elimistön sisällä: siksi polttoaine on kestävänä keraamina kapseleissa, jotka eivät saa rikkoutua laukaisuonnettomuudessa.
- en: Explains that alpha radiation does not penetrate the shell of the generator, but plutonium is very dangerous inside the body: this is why the fuel is a durable ceramic in capsules that must not break in a launch accident.
- fi-easy: Selittää, että alfasäteily ei läpäise generaattorin kuorta. Plutonium on kuitenkin hyvin vaarallista elimistön sisällä. Siksi polttoaine on kestävänä keraamina kapseleissa, jotka eivät saa rikkoutua laukaisuonnettomuudessa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että alfasäteily ei läpäise kuorta mutta plutonium on elimistössä vaarallista. Siksi polttoaineen pitää pysyä kapseleissa myös onnettomuudessa. *(detail: Polttoaine on kestävänä keraamina kapseleissa.)*
  - en: I wrote that alpha radiation does not get through the shell but plutonium is dangerous inside the body, so the fuel must stay in its capsules even in an accident. *(detail: The fuel is a durable ceramic in capsules.)*
  - fi-easy: Kirjoitin, että alfasäteily ei läpäise kuorta mutta plutonium on elimistössä vaarallista. Siksi polttoaineen pitää pysyä kapseleissa myös onnettomuudessa. *(detail: Polttoaine on kestävää keraamia kapseleissa.)*

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että lämpöteho on verrannollinen aktiivisuuteen ja siten hajoamattomien ytimien määrään, joten se pienenee hajoamislain mukaan: $P = P_0 \left(\tfrac{1}{2}\right)^{t / T_{1/2}}$.
- en: Justifies that the thermal power is proportional to the activity and thus to the number of undecayed nuclei, so it decreases according to the decay law: $P = P_0 \left(\tfrac{1}{2}\right)^{t / T_{1/2}}$.
- fi-easy: Perustelee, että lämpöteho on verrannollinen aktiivisuuteen ja siten hajoamattomien ytimien määrään. Teho pienenee siis hajoamislain mukaan: $P = P_0 \left(\tfrac{1}{2}\right)^{t / T_{1/2}}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että lämpöteho pienenee hajoamislain mukaan, koska se on verrannollinen aktiivisuuteen: $P = P_0 \left(\tfrac{1}{2}\right)^{t / T_{1/2}}$.
  - en: I wrote that the thermal power follows the decay law because it is proportional to the activity: $P = P_0 \left(\tfrac{1}{2}\right)^{t / T_{1/2}}$.
  - fi-easy: Kirjoitin, että teho on verrannollinen aktiivisuuteen. Siksi $P = P_0 \left(\tfrac{1}{2}\right)^{t / T_{1/2}}$.

**d2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $P \approx 1790\,\text{W}$

**d3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Sähköteho samalla hyötysuhteella $110\,\text{W} \cdot 0{,}895 \approx 98\,\text{W}$.

**d4** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Laskussa oletettiin hyötysuhde vakioksi. Lämpösähköparit vanhenevat, joten hyötysuhde pienenee, ja hajoamislaki antaa sähköteholle vain ylärajan.

### Osa e (4 p; kohtia 4 → 4)

**e1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että alfahiukkaset pysähtyvät keuhkokudokseen, joten vuodessa siihen absorboituu energia $E = AtQ$, kun aktiivisuus pysyy vuoden ajan likimain vakiona, ja laskee $E \approx 2{,}8 \cdot 10^{-4}\,\text{J}$.
- en: Justifies that alpha particles stop in the lung tissue, so in a year it absorbs the energy $E = AtQ$, when the activity stays approximately constant for the year, and calculates $E \approx 2.8 \cdot 10^{-4}\,\text{J}$.
- fi-easy: Perustelee, että alfahiukkaset pysähtyvät keuhkokudokseen. Vuodessa siihen absorboituu energia $E = AtQ$, kun aktiivisuus pysyy vuoden ajan likimain vakiona. Laskee $E \approx 2{,}8 \cdot 10^{-4}\,\text{J}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että alfahiukkaset pysähtyvät keuhkokudokseen, ja laskin sen vuodessa saaman energian $E = AtQ \approx 2{,}8 \cdot 10^{-4}\,\text{J}$, koska aktiivisuus pysyy vuoden likimain vakiona.
  - en: I wrote that the alpha particles stop in the lung tissue and calculated the energy it gets in a year, $E = AtQ \approx 2.8 \cdot 10^{-4}\,\text{J}$ because the activity stays about constant over the year.
  - fi-easy: Kirjoitin, että alfahiukkaset pysähtyvät keuhkoon. Laskin vuoden energian $E = AtQ \approx 2{,}8 \cdot 10^{-4}\,\text{J}$. Aktiivisuus pysyy vuoden likimain samana.

**e2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $D = \dfrac{E}{m}$, $H_\text{T} = w_\text{R} D$ ja $H_\text{E} = w_\text{T} H_\text{T}$.

**e3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $H_\text{E} \approx 0{,}57\,\text{mSv}$ eli noin $0{,}6\,\text{mSv}$ vuodessa.

**e4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Annos on noin kymmenesosa suomalaisen keskimääräisestä vuosiannoksesta, vaikka $10\,\text{Bq}$ on hyvin pieni aktiivisuus: elimistön sisällä alfasäteilijä on vaarallinen, ja siksi plutoniumin pääsy elimistöön estetään.

## fy8-s3 · Koulun cesiumlähde (FY8 Sovella itsenäisesti)

### Osa a (5 p; kohtia 5 → 5)

**a1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Vähentää taustan $22{,}4\,\tfrac{1}{\text{min}}$ jokaisesta lukemasta ja perustelee, että säteily jakautuu pallon pinnalle $4\pi r^2$, joten mallin mukaan nettopulssitaajuus $R$ on verrannollinen suureeseen $\tfrac{1}{r^2}$.
- en: Subtracts the background $22.4\,\tfrac{1}{\text{min}}$ from every reading and justifies that the radiation is spread over the surface of a sphere $4\pi r^2$, so according to the model the net count rate $R$ is proportional to $\tfrac{1}{r^2}$.
- fi-easy: Vähentää taustan $22{,}4\,\tfrac{1}{\text{min}}$ jokaisesta lukemasta. Perustelee, että säteily jakautuu pallon pinnalle, jonka ala on $4\pi r^2$. Mallin mukaan nettopulssitaajuus $R$ on siis verrannollinen suureeseen $\tfrac{1}{r^2}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Vähensin jokaisesta lukemasta taustan $22{,}4\,\tfrac{1}{\text{min}}$ ja kirjoitin, että pallopinnan $4\pi r^2$ vuoksi nettotaajuus $R$ on verrannollinen $\tfrac{1}{r^2}$:een.
  - en: I subtracted the background $22.4\,\tfrac{1}{\text{min}}$ from each reading and wrote that, because of the sphere area $4\pi r^2$, the net rate $R$ goes as $\tfrac{1}{r^2}$.
  - fi-easy: Vähensin taustan $22{,}4\,\tfrac{1}{\text{min}}$ jokaisesta lukemasta. Kirjoitin, että $R$ on verrannollinen $\tfrac{1}{r^2}$:een, koska säteily leviää pallopinnalle.

**a2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\tfrac{1}{r^2}$ vaaka-akselilla yksikössä $\tfrac{1}{\text{cm}^2}$ ja $R$ pystyakselilla yksikössä $\tfrac{1}{\text{min}}$.

**a3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a4** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kaikkiin pisteisiin sopivaa origon kautta kulkevaa suoraa ei ole: lähimmät pisteet jäävät kaukaisten pisteiden kautta piirretyn suoran alapuolelle.

**a5** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Oletus ei sellaisenaan päde lähellä lähdettä: pulssitaajuus kasvaa lähestyttäessä hitaammin kuin $\tfrac{1}{r^2}$. Todennäköisin syy on, että mitattu etäisyys $r$ ei ole etäisyys putken havaintokohtaan.

### Osa b (5 p; kohtia 5 → 5)

**b1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että mallista $R = \dfrac{K}{(r + d)^2}$ saadaan $\dfrac{1}{\sqrt{R}} = \dfrac{r + d}{\sqrt{K}}$, joten $\tfrac{1}{\sqrt{R}}$ on $r$:n ensimmäisen asteen funktio, ja suora leikkaa $r$-akselin kohdassa $r = -d$.
- en: Justifies that from the model $R = \dfrac{K}{(r + d)^2}$ we get $\dfrac{1}{\sqrt{R}} = \dfrac{r + d}{\sqrt{K}}$, so $\tfrac{1}{\sqrt{R}}$ is a first-degree function of $r$, and the line crosses the $r$ axis at $r = -d$.
- fi-easy: Perustelee, että mallista $R = \dfrac{K}{(r + d)^2}$ saadaan $\dfrac{1}{\sqrt{R}} = \dfrac{r + d}{\sqrt{K}}$. Suure $\tfrac{1}{\sqrt{R}}$ on siis $r$:n ensimmäisen asteen funktio, ja suora leikkaa $r$-akselin kohdassa $r = -d$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Johdin mallista $R = \dfrac{K}{(r + d)^2}$ yhtälön $\dfrac{1}{\sqrt{R}} = \dfrac{r + d}{\sqrt{K}}$ ja kirjoitin, että suora leikkaa $r$-akselin kohdassa $r = -d$.
  - en: I derived $\dfrac{1}{\sqrt{R}} = \dfrac{r + d}{\sqrt{K}}$ from $R = \dfrac{K}{(r + d)^2}$ and wrote that the line crosses the $r$ axis at $r = -d$.
  - fi-easy: Sain mallista yhtälön $\dfrac{1}{\sqrt{R}} = \dfrac{r + d}{\sqrt{K}}$. Kirjoitin, että suora leikkaa $r$-akselin kohdassa $r = -d$.

**b2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Pisteet $(r;\ \tfrac{1}{\sqrt{R}})$ nettopulssitaajuuksista laskettuina.

**b3** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kaikkiin pisteisiin sopiva suora, jota on jatkettu $r$-akselille asti.

**b4** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Leikkauskohta $r$-akselilla luettu tai laskettu sovitetulta suoralta kahdesta pisteestä, jotka ovat mittausalueen päissä (esimerkiksi $r = 2{,}0\,\text{cm}$ ja $r = 20\,\text{cm}$); ei kahdesta vierekkäisestä mittauspisteestä.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The intercept on the $r$ axis read or calculated from the fitted line at two points at the ends of the measured range (for example $r = 2.0\,\text{cm}$ and $r = 20\,\text{cm}$), not from two neighbouring data points.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Lukee tai laskee leikkauskohdan $r$-akselilla sovitetulta suoralta kahdesta pisteestä, jotka ovat mittausalueen päissä (esimerkiksi $r = 2{,}0\,\text{cm}$ ja $r = 20\,\text{cm}$), ei kahdesta vierekkäisestä mittauspisteestä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Määritin suoran ja $r$-akselin leikkauskohdan jatkamalla suoran akselille tai laskemalla kahdesta kaukana toisistaan olevasta suoran pisteestä ja jätin suoran jatkeen tai pisteet näkyviin. *(detail: Leikkauskohta $r$-akselilla luettu tai laskettu sovitetulta suoralta kahdesta pisteestä, jotka ovat mittausalueen päissä (esimerkiksi $r = 2{,}0\,\text{cm}$ ja $r = 20\,\text{cm}$); ei kahdesta vierekkäisestä mittauspisteestä.)*
  - en: I found where the line crosses the $r$ axis by extending it or by calculating from two far-apart points on it, and left the extension or the points visible. *(detail: The intercept on the $r$ axis read or calculated from the fitted line at two points at the ends of the measured range (for example $r = 2.0\,\text{cm}$ and $r = 20\,\text{cm}$), not from two neighbouring data points.)*
  - fi-easy: Määritin, missä suora leikkaa $r$-akselin. Jatkoin suoraa tai laskin kahdesta kaukana olevasta pisteestä. Jätin tämän näkyviin. *(detail: Lukee tai laskee leikkauskohdan $r$-akselilla sovitetulta suoralta kahdesta pisteestä, jotka ovat mittausalueen päissä (esimerkiksi $r = 2{,}0\,\text{cm}$ ja $r = 20\,\text{cm}$), ei kahdesta vierekkäisestä mittauspisteestä.)*

**b5** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $d \approx 1{,}3\,\text{cm}$; hyväksytään $1{,}0$–$1{,}6\,\text{cm}$.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `uncertainty`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $20\,\text{cm}$: $\Delta N \approx \sqrt{94} \approx 10$, eli nettopulssitaajuus $72 \pm 10\,\tfrac{1}{\text{min}}$ on epävarma noin $14\,\%$; $2{,}0\,\text{cm}$: $\sqrt{3048} \approx 55$ eli vain noin $2\,\%$.

**c2** · nyt 1 p, avain `error_sources` → 1 rasti 1 p

Nykyinen:
- fi: Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *(detail: Lähellä lähdettä etäisyyden lukemisen virhe korostuu: $1\,\text{mm}$ virhe muuttaa pulssitaajuutta noin $6\,\%$, koska $R$ riippuu etäisyyden neliöstä.)*
- en: The main sources of error are named, and it is explained how they affect the result. *(detail: Near the source the error in reading the distance is emphasised: an error of $1\,\text{mm}$ changes the count rate by about $6\,\%$, because $R$ depends on the square of the distance.)*
- fi-easy: Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. *(detail: Lähellä lähdettä etäisyyden lukemisen virhe korostuu. Esimerkiksi $1\,\text{mm}$:n virhe muuttaa pulssitaajuutta noin $6\,\%$, koska $R$ riippuu etäisyyden neliöstä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin satunnaisvaihtelun lisäksi toisen epävarmuuden syyn, esimerkiksi etäisyyden lukemisen lähellä lähdettä, ja kirjoitin, miten se vaikuttaa pulssitaajuuteen. *(detail: Lähellä lähdettä etäisyyden lukemisen virhe korostuu: $1\,\text{mm}$ virhe muuttaa pulssitaajuutta noin $6\,\%$, koska $R$ riippuu etäisyyden neliöstä.)*
  - en: Besides random variation I named another cause of uncertainty, for example reading the distance near the source, and wrote how it affects the count rate. *(detail: Near the source the error in reading the distance is emphasised: an error of $1\,\text{mm}$ changes the count rate by about $6\,\%$, because $R$ depends on the square of the distance.)*
  - fi-easy: Nimesin satunnaisuuden lisäksi toisen syyn, esimerkiksi etäisyyden lukemisen. Kirjoitin, miten se vaikuttaa pulssitaajuuteen. *(detail: Lähellä lähdettä etäisyyden lukemisen virhe korostuu. Esimerkiksi $1\,\text{mm}$:n virhe muuttaa pulssitaajuutta noin $6\,\%$, koska $R$ riippuu etäisyyden neliöstä.)*

**c3** · nyt 1 p, oma teksti, tag `experiment` → 1 rasti 1 p

Nykyinen:
- fi: Ehdottaa kaukaisille pisteille pidempää laskenta-aikaa (suhteellinen satunnaisvaihtelu pienenee kuin $\tfrac{1}{\sqrt{N}}$) ja lähipisteille tarkempaa etäisyyden asettamista, esimerkiksi telinettä.
- en: Suggests a longer counting time for the distant points (the relative random variation decreases like $\tfrac{1}{\sqrt{N}}$) and more precise setting of the distance for the near points, for example with a stand.
- fi-easy: Ehdottaa kaukaisille pisteille pidempää laskenta-aikaa, koska suhteellinen satunnaisvaihtelu pienenee kuten $\tfrac{1}{\sqrt{N}}$. Lähipisteille ehdottaa tarkempaa etäisyyden asettamista, esimerkiksi telinettä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Ehdotin kaukaisille pisteille pidempää laskenta-aikaa ja lähipisteille tarkempaa etäisyyden asettamista. Kirjoitin, että pidempi aika pienentää suhteellista vaihtelua. *(detail: Suhteellinen satunnaisvaihtelu on $\tfrac{1}{\sqrt{N}}$; lähellä auttaa esimerkiksi teline.)*
  - en: I suggested a longer counting time for the distant points and more precise distance setting for the near ones. I wrote that a longer time reduces the relative variation. *(detail: The relative random variation is $\tfrac{1}{\sqrt{N}}$; near the source a stand helps.)*
  - fi-easy: Ehdotin kaukaisille pisteille pidempää mittausaikaa. Lähipisteille ehdotin tarkempaa etäisyyttä. Kirjoitin, että pidempi aika pienentää suhteellista vaihtelua. *(detail: Suhteellinen satunnaisvaihtelu on $\tfrac{1}{\sqrt{N}}$. Lähellä auttaa esimerkiksi teline.)*

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\dfrac{K}{(r + d)^2} = R_\text{t}$, josta $r = \sqrt{\dfrac{K}{R_\text{t}}} - d$, ja $K = \dfrac{1}{k^2}$ b-kohdan suoran kulmakertoimesta $k$.

**d2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $r \approx 36\,\text{cm}$

**d3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Annosnopeus tällä etäisyydellä on noin $3{,}0\,\mu\text{Sv/h} \cdot \left(\tfrac{10\,\text{cm}}{36\,\text{cm}}\right)^2$ eli noin $0{,}2\,\mu\text{Sv/h}$.

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Säteily ei lopu, vaan sen annosnopeus pienenee taustan suuruusluokkaan, ja sen kauempana peittää pian taustan satunnainen vaihtelu. Päättely on väärä, mutta etäisyys on hyvä suojautumiskeino.

## fy8-s4 · Ensimmäiset minuutit (FY8 Sovella itsenäisesti)

### Osa a (4 p; kohtia 4 → 4)

**a1** · nyt 1 p, oma teksti, tag `math` → 1 rasti 1 p

Nykyinen:
- fi: Laskee, että neutronin massa on $0{,}782\,\tfrac{\text{MeV}}{c^2}$ suurempi kuin protonin ja elektronin yhteensä, joten hajoaminen vapauttaa energiaa; protonin muuttuminen neutroniksi vaatisi energiaa.
- en: Calculates that the mass of the neutron is $0.782\,\tfrac{\text{MeV}}{c^2}$ greater than that of the proton and the electron together, so the decay releases energy; the change of a proton into a neutron would require energy.
- fi-easy: Laskee, että neutronin massa on $0{,}782\,\tfrac{\text{MeV}}{c^2}$ suurempi kuin protonin ja elektronin massa yhteensä. Hajoaminen vapauttaa siis energiaa. Protonin muuttuminen neutroniksi vaatisi energiaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin, että neutronin massa on $0{,}782\,\tfrac{\text{MeV}}{c^2}$ suurempi kuin protonin ja elektronin yhteensä, ja kirjoitin, että neutronin hajoaminen vapauttaa energiaa mutta protonin muuttuminen neutroniksi vaatisi sitä.
  - en: I calculated that the neutron mass exceeds proton plus electron by $0.782\,\tfrac{\text{MeV}}{c^2}$ and wrote that neutron decay releases energy, while turning a proton into a neutron would need energy.
  - fi-easy: Laskin, että neutroni on $0{,}782\,\tfrac{\text{MeV}}{c^2}$ raskaampi kuin protoni ja elektroni yhteensä. Kirjoitin, että neutronin hajoaminen vapauttaa energiaa. Protonin muuttuminen neutroniksi vaatisi energiaa.

**a2** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Hajoamisyhtälö $n \rightarrow p + e^- + \bar{\nu}_e$, jossa varaus säilyy.
- en: Decay equation $n \rightarrow p + e^- + \bar{\nu}_e$, in which the charge is conserved.
- fi-easy: Kirjoittaa hajoamisyhtälön $n \rightarrow p + e^- + \bar{\nu}_e$, jossa varaus säilyy.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin hajoamisyhtälön $n \rightarrow p + e^- + \bar{\nu}_e$, jossa varaus säilyy.
  - en: I wrote the decay equation $n \rightarrow p + e^- + \bar{\nu}_e$, in which charge is conserved.
  - fi-easy: Kirjoitin hajoamisyhtälön $n \rightarrow p + e^- + \bar{\nu}_e$. Varaus säilyy.

**a3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Neutronin ($udd$) yksi $d$-kvarkki muuttuu $u$-kvarkiksi, jolloin syntyy protoni ($uud$).
- en: One $d$ quark of the neutron ($udd$) changes into a $u$ quark, which produces a proton ($uud$).
- fi-easy: Neutronin ($udd$) yksi $d$-kvarkki muuttuu $u$-kvarkiksi, jolloin syntyy protoni ($uud$).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että neutronin ($udd$) yksi $d$-kvarkki muuttuu $u$-kvarkiksi, jolloin syntyy protoni ($uud$).
  - en: I wrote that one $d$ quark of the neutron ($udd$) changes into a $u$ quark, giving a proton ($uud$).
  - fi-easy: Kirjoitin, että neutronin ($udd$) yksi $d$-kvarkki muuttuu $u$-kvarkiksi. Syntyy protoni ($uud$).

**a4** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Muutoksen aiheuttaa heikko vuorovaikutus.
- en: The change is caused by the weak interaction.
- fi-easy: Muutoksen aiheuttaa heikko vuorovaikutus.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että muutoksen aiheuttaa heikko vuorovaikutus.
  - en: I wrote that the change is caused by the weak interaction.
  - fi-easy: Kirjoitin, että muutoksen aiheuttaa heikko vuorovaikutus.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että jokaisessa helium-4-ytimessä on kaksi neutronia ja kaksi protonia, joten heliumin massa on likimain $2N_n$ nukleonin massa, kun kaikkien nukleonien massa on $N_n + N_p$ nukleonin massaa.
- en: Justifies that every helium-4 nucleus contains two neutrons and two protons, so the mass of the helium is approximately $2N_n$ nucleon masses, when the mass of all nucleons is $N_n + N_p$ nucleon masses.
- fi-easy: Perustelee, että jokaisessa helium-4-ytimessä on kaksi neutronia ja kaksi protonia. Heliumin massa on siis likimain $2N_n$ nukleonin massa, kun kaikkien nukleonien massa on $N_n + N_p$ nukleonin massaa. Nukleoni on protoni tai neutroni.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että heliumiin jää $2N_n$ nukleonia (kaksi neutronia ja kaksi protonia ydintä kohti) ja koko massassa on $N_n + N_p$ nukleonia.
  - en: I wrote that the helium holds $2N_n$ nucleons (two neutrons and two protons per nucleus) and the whole mass $N_n + N_p$ nucleons.
  - fi-easy: Kirjoitin, että heliumissa on $2N_n$ nukleonia ja koko aineessa $N_n + N_p$ nukleonia.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\dfrac{2N_n}{N_n + N_p} = 0{,}245$, josta $\dfrac{N_p}{N_n} = \dfrac{2 - 0{,}245}{0{,}245}$.

**b3** · nyt 1 p, avain `units_precision` → 1 rasti 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: Noin $7{,}2$ protonia neutronia kohti.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: About $7.2$ protons per neutron.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: Noin $7{,}2$ protonia jokaista neutronia kohti.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: Noin $7{,}2$ protonia neutronia kohti.)*
  - en: I rounded the answer to the precision of the data. *(detail: About $7.2$ protons per neutron.)*
  - fi-easy: Pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: Noin $7{,}2$ protonia jokaista neutronia kohti.)*

**b4** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Protonin ja neutronin massat oletetaan yhtä suuriksi ja sidosenergia pieneksi; deuteriumiin ja litiumiin jäävät neutronit jätetään huomiotta.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että jokaisesta hajonneesta neutronista tulee protoni, joten nukleoneja on koko ajan $7$ jokaista alkuperäistä neutronia kohti, ja ratkaisee, että neutroneja on silloin jäljellä $0{,}858$.
- en: Justifies that every decayed neutron becomes a proton, so there are always $7$ nucleons for every original neutron, and solves that $0.858$ neutrons are then left.
- fi-easy: Perustelee, että jokaisesta hajonneesta neutronista tulee protoni. Nukleoneja on siis koko ajan $7$ jokaista alkuperäistä neutronia kohti. Ratkaisee, että neutroneja on silloin jäljellä $0{,}858$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että hajonnut neutroni muuttuu protoniksi, joten nukleoneja on $7$ alkuperäistä neutronia kohti, ja ratkaisin, että neutroneja on jäljellä $0{,}858$.
  - en: I wrote that a decayed neutron becomes a proton, so there are $7$ nucleons per original neutron, and solved that $0.858$ neutrons remain.
  - fi-easy: Kirjoitin, että nukleoneja on $7$ yhtä alkuperäistä neutronia kohti. Ratkaisin, että neutroneja on jäljellä $0{,}858$.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $N = N_0 \left(\tfrac{1}{2}\right)^{t / T_{1/2}}$ ratkaistu ajan suhteen, esimerkiksi logaritmin avulla.

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $t \approx 0{,}222 \cdot 609\,\text{s} \approx 135\,\text{s}$ hetkestä $1\,\text{s}$ lähtien.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $140\,\text{s}$ eli noin $2\,\text{min}$ alkuräjähdyksen jälkeen.

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Suhteella $1 : 5$ neutroneja on jäljellä $0{,}735$, ja aika on noin $270\,\text{s}$ eli noin $4{,}5\,\text{min}$.

**d2** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Väite on väärä: aika lähes kaksinkertaistuu, koska neutroneista ehtii hajota vain pieni osa, ja silloin pieni muutos alkusuhteessa muuttaa aikaa paljon.

**d3** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: c-kohta olettaa, että hetken $1\,\text{s}$ jälkeen neutroneja muuttui protoneiksi vain vapaan neutronin hajoamisessa ja että ytimet syntyivät yhdellä hetkellä.

**d4** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Vertaa c-kohdan tulosta tarkempien mallien noin kolmeen minuuttiin ja toteaa suuruusluokan oikeaksi: minuutteja, ei sekunteja eikä tunteja.
- en: Compares the result of part c with the about three minutes of the more accurate models and states that the order of magnitude is right: minutes, not seconds or hours.
- fi-easy: Vertaa c-kohdan tulosta tarkempien mallien noin kolmeen minuuttiin. Toteaa suuruusluokan oikeaksi: kyse on minuuteista, ei sekunneista eikä tunneista.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Vertasin c-kohdan tulosta tarkempien mallien noin kolmeen minuuttiin ja kirjoitin, että suuruusluokka on minuutteja.
  - en: I compared my part c result with the roughly three minutes of more accurate models and wrote that the order of magnitude is minutes.
  - fi-easy: Vertasin tulostani tarkempien mallien noin kolmeen minuuttiin. Kirjoitin, että kyse on minuuteista.

## fy8-s5 · Oklon luonnonreaktori (FY8 Sovella itsenäisesti)

### Osa a (5 p; kohtia 5 → 5)

**a1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että kumpikin isotooppi hajoaa omalla puoliintumisajallaan, ja laskee kummankin ytimien määrän ajassa taaksepäin, esimerkiksi $0{,}720$ ja $99{,}274$ nykyistä ydintä kohti.
- en: Justifies that each isotope decays with its own half-life, and calculates the number of nuclei of each backwards in time, for example $0.720$ and $99.274$ per present-day nucleus.
- fi-easy: Perustelee, että kumpikin isotooppi hajoaa omalla puoliintumisajallaan. Laskee kummankin ytimien määrän ajassa taaksepäin, esimerkiksi $0{,}720$ ja $99{,}274$ nykyistä ydintä kohti.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin kummankin isotoopin ytimien määrän ajassa taaksepäin sen omalla puoliintumisajalla. *(detail: Esimerkiksi $0{,}720$ ja $99{,}274$ nykyistä ydintä kohti.)*
  - en: I calculated the number of nuclei of each isotope back in time with its own half-life. *(detail: For example $0.720$ and $99.274$ per present-day nucleus.)*
  - fi-easy: Laskin kummankin isotoopin ytimet ajassa taaksepäin. Käytin kummankin omaa puoliintumisaikaa. *(detail: Esimerkiksi $0{,}720$ ja $99{,}274$ nykyistä ydintä kohti.)*

**a2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $N_0 = N \cdot 2^{t / T_{1/2}}$ kummallekin isotoopille, ja osuus $\dfrac{N_{235}}{N_{235} + N_{238}}$.

**a3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kertoimet $2^{2{,}841} \approx 7{,}17$ ja $2^{0{,}447} \approx 1{,}36$.

**a4** · nyt 1 p, avain `units_precision` → 1 rasti 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: Noin $3{,}7\,\%$)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: About $3.7\,\%$)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: Noin $3{,}7\,\%$)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: Noin $3{,}7\,\%$)*
  - en: I rounded the answer to the precision of the data. *(detail: About $3.7\,\%$)*
  - fi-easy: Pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: Noin $3{,}7\,\%$)*

**a5** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Osuus oli silloin sama kuin nykyisten reaktorien rikastetussa polttoaineessa, joten vesi riitti hidastimeksi; nyt luonnonuraanin $0{,}72\,\%$ on liian vähän.

### Osa b (4 p; kohtia 4 → 4)

**b1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että fissiossa kuluu juuri uraani-235:tä, koska se fissioituu helposti hitaan neutronin osuessa; siksi sen osuus pieneni malmissa.
- en: Explains that uranium-235 is exactly what is used up in fission, because it undergoes fission easily when a slow neutron hits it; this is why its proportion decreased in the ore.
- fi-easy: Selittää, että fissiossa kuluu juuri uraani-235:tä, koska se fissioituu helposti, kun hidas neutroni osuu siihen. Siksi sen osuus malmissa pieneni.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että uraani-235:tä on vähän, koska se fissioituu helposti hitaalla neutronilla ja juuri sitä kului.
  - en: I wrote that there is little uranium-235 because slow neutrons fission it easily, so it is what was used up.
  - fi-easy: Kirjoitin, että uraani-235:tä on vähän, koska se fissioituu helposti hitaalla neutronilla ja juuri sitä kului.

**b2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että vesi hidasti fissiossa syntyneet nopeat neutronit, jolloin ne aiheuttivat uusia fissioita ja kasvukerroin nousi ykköseen.
- en: Explains that water slowed down the fast neutrons produced in fission, so that they caused new fissions and the multiplication factor rose to one.
- fi-easy: Selittää, että vesi hidasti fissiossa syntyneet nopeat neutronit. Hitaat neutronit aiheuttivat uusia fissioita, ja kasvukerroin nousi ykköseen. Kasvukerroin kertoo, kuinka monta uutta fissiota yksi fissio aiheuttaa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että vesi hidasti neutronit, jolloin ne aiheuttivat uusia fissioita ja kasvukerroin nousi ykköseen.
  - en: I wrote that water slowed the neutrons, so they caused new fissions and the multiplication factor rose to one.
  - fi-easy: Kirjoitin, että vesi hidasti neutronit. Ne aiheuttivat uusia fissioita, ja kasvukerroin nousi ykköseen.

**b3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että fissioiden lämpö kiehutti veden pois; ilman hidastinta kasvukerroin putosi alle ykkösen, ja ketjureaktio sammui.
- en: Explains that the heat of the fissions boiled the water away; without a moderator the multiplication factor fell below one, and the chain reaction stopped.
- fi-easy: Selittää, että fissioiden lämpö kiehutti veden pois. Ilman hidastinta kasvukerroin putosi alle ykkösen ja ketjureaktio sammui.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että lämpö kiehutti veden pois, jolloin kasvukerroin putosi alle ykkösen ja ketjureaktio sammui.
  - en: I wrote that the heat boiled off the water, so the multiplication factor fell below one and the chain reaction stopped.
  - fi-easy: Kirjoitin, että lämpö kiehutti veden pois. Kasvukerroin putosi alle ykkösen, ja reaktio sammui.

**b4** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että malmi jäähtyi, vesi palasi ja reaktio käynnistyi uudelleen, mikä sopii havaittuihin jaksoihin.
- en: Explains that the ore cooled, the water returned and the reaction started again, which fits the observed cycles.
- fi-easy: Selittää, että malmi jäähtyi, vesi palasi ja reaktio käynnistyi uudelleen. Tämä sopii havaittuihin jaksoihin.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että malmi jäähtyi, vesi palasi ja reaktio käynnistyi uudelleen, mikä sopii havaittuihin jaksoihin.
  - en: I wrote that the ore cooled, the water returned and the reaction restarted, which fits the observed cycles.
  - fi-easy: Kirjoitin, että malmi jäähtyi, vesi palasi ja reaktio alkoi uudelleen. Tämä sopii jaksoihin.

### Osa c (3 p; kohtia 3 → 3)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Energia on teho kertaa aika, $P_\text{O} t_\text{O} = P_\text{OL3} t_\text{OL3}$, josta $t_\text{OL3} = \dfrac{P_\text{O}}{P_\text{OL3}}\, t_\text{O}$.

**c2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Noin $3{,}5\,\text{a}$, kun tehot on muunnettu samaan yksikköön.

**c3** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Luonnonreaktorin teho oli noin $43\,000$ kertaa pienempi kuin Olkiluoto 3:n, mutta se toimi noin $43\,000$ kertaa kauemmin: se oli pieni mutta hyvin pitkäikäinen.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Toteaa, että plutonium-239:stä ei ole enää mitään jäljellä, koska kahdessa miljardissa vuodessa on kulunut noin $83\,000$ puoliintumisaikaa, ja päättelee, että sen pysyminen paikallaan nähdään sen hajoamistuotteesta uraani-235:stä.
- en: States that there is no plutonium-239 left, because in two billion years about $83\,000$ half-lives have passed, and concludes that its staying in place is seen from its decay product, uranium-235.
- fi-easy: Toteaa, että plutonium-239:stä ei ole enää mitään jäljellä, koska kahdessa miljardissa vuodessa on kulunut noin $83\,000$ puoliintumisaikaa. Päättelee, että plutoniumin pysyminen paikallaan nähdään sen hajoamistuotteesta uraani-235:stä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että plutonium-239:ää ei ole enää jäljellä ($83\,000$ puoliintumisaikaa), ja että sen paikallaan pysyminen näkyy uraani-235:stä.
  - en: I wrote that no plutonium-239 is left ($83\,000$ half-lives) and that its staying put shows in the uranium-235.
  - fi-easy: Kirjoitin, että plutonium-239:ää ei ole jäljellä ($83\,000$ puoliintumisaikaa). Sen paikallaan pysyminen näkyy uraani-235:stä.

**d2** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Väite olettaa, että Onkalon olot ovat samanlaiset kuin Oklossa. Kallio, pohjaveden kemia ja jätteen muoto ovat erilaisia, joten yhden paikan havainto ei siirry sellaisenaan.

**d3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Oklo on tukeva esimerkki siitä, että kallio voi pidättää monia aineita pitkään, mutta ”varmaa” on liian vahva sana: yksi luonnon esimerkki ei todista toisen paikan turvallisuutta.

**d4** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee arvionsa selkeästi: kertoo, mitä Oklon havainto tukee ja mitä se ei osoita, ja toteaa, että Onkalon turvallisuus on osoitettava sen omista oloista ja esteistä tehdyillä tutkimuksilla (esimerkiksi kapseli, savi ja kallio).
- en: Justifies the evaluation clearly: says what the observation at Oklo supports and what it does not show, and states that the safety of Onkalo has to be shown by studies of its own conditions and barriers (for example the canister, the clay and the bedrock).
- fi-easy: Perustelee arvionsa selkeästi: kertoo, mitä Oklon havainto tukee ja mitä se ei osoita. Toteaa, että Onkalon turvallisuus on osoitettava sen omista oloista ja esteistä tehdyillä tutkimuksilla (esimerkiksi kapseli, savi ja kallio).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin erikseen, mitä Oklon havainto tukee ja mitä se ei osoita, ja että Onkalon turvallisuus on tutkittava sen omista oloista ja esteistä. *(detail: Esteitä ovat esimerkiksi kapseli, savi ja kallio.)*
  - en: I wrote separately what Oklo supports and what it does not show, and that Onkalo's safety must be studied from its own conditions and barriers. *(detail: Barriers include the canister, the clay and the bedrock.)*
  - fi-easy: Kirjoitin, mitä Oklo tukee ja mitä se ei osoita. Kirjoitin, että Onkalon turvallisuus pitää tutkia sen omista oloista. *(detail: Esteitä ovat esimerkiksi kapseli, savi ja kallio.)*

## fy8-k1 · Monivalinnat (FY8 esimerkkikoe)

Monivalintatehtävä: sivu pisteyttää sen itse, ei muutoksia.

## fy8-k2 · LEDit ja Planckin vakio (FY8 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · nyt 1 p, oma teksti, tag `math` → 1 rasti 1 p

Nykyinen:
- fi: Laskee taajuudet $f = c / \lambda$ oikein: noin $4{,}80$, $5{,}08$, $5{,}71$, $6{,}38$ ja $6{,}97 \cdot 10^{14}\,\text{Hz}$.
- en: Calculates the frequencies $f = c / \lambda$ correctly: about $4.80$, $5.08$, $5.71$, $6.38$ and $6.97 \cdot 10^{14}\,\text{Hz}$.
- fi-easy: Laskee taajuudet $f = c / \lambda$ oikein: noin $4{,}80$, $5{,}08$, $5{,}71$, $6{,}38$ ja $6{,}97 \cdot 10^{14}\,\text{Hz}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin taajuudet $f = c / \lambda$: noin $4{,}80$, $5{,}08$, $5{,}71$, $6{,}38$ ja $6{,}97 \cdot 10^{14}\,\text{Hz}$.
  - en: I calculated the frequencies $f = c / \lambda$: about $4.80$, $5.08$, $5.71$, $6.38$ and $6.97 \cdot 10^{14}\,\text{Hz}$.
  - fi-easy: Laskin taajuudet $f = c / \lambda$: noin $4{,}80$, $5{,}08$, $5{,}71$, $6{,}38$ ja $6{,}97 \cdot 10^{14}\,\text{Hz}$.

**a2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Jokaiseen pisteeseen on piirretty virhepalkki $\pm 0{,}05\,\text{V}$.

**a4** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Pisteisiin on sovitettu suora, joka kulkee kaikkien virhepalkkien lähellä; suora ei ole murtoviiva.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A line has been fitted to the points so that it passes close to all the error bars; the line is not a broken line.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Pisteisiin on sovitettu suora, joka kulkee kaikkien virhepalkkien lähellä. Suora ei ole murtoviiva.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Piirsin pisteisiin suoran enkä yhdistänyt pisteitä murtoviivaksi.
  - en: I drew a straight line through the points and did not join them into a broken line.
  - fi-easy: Piirsin pisteisiin suoran. En yhdistänyt pisteitä murtoviivaksi.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin suoran niin, että se kulkee kaikkien virhepalkkien lähellä.
  - en: I drew the line so that it passes close to all the error bars.
  - fi-easy: Piirsin suoran kaikkien virhepalkkien läheltä.

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kynnysjännitteelle $eU_\text{k} \approx hf$, joten kulmakerroin on $\tfrac{h}{e}$ ja $h = e \cdot \text{kulmakerroin}$.

**b2** · 1 p · avain `graph_read`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, esimerkiksi $(5{,}0 \cdot 10^{14}\,\text{Hz};\ 2{,}02\,\text{V})$ ja $(6{,}8 \cdot 10^{14}\,\text{Hz};\ 2{,}78\,\text{V})$.

**b3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $h \approx 6{,}8 \cdot 10^{-34}\,\text{J}\,\text{s}$.

### Osa c (4 p; kohtia 3 → 4)

**c1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Jyrkin ja loivin suora kulkevat kaikkien virhepalkkien sisällä; kulmakertoimista lasketaan $h_\text{max} \approx 7{,}4 \cdot 10^{-34}\,\text{J}\,\text{s}$ ja $h_\text{min} \approx 6{,}2 \cdot 10^{-34}\,\text{J}\,\text{s}$; epävarmuus on niiden eron puolikas.)*
- en: The uncertainty of the measurement has been estimated. *(detail: The steepest and the shallowest line pass through all the error bars; from the slopes we get $h_\text{max} \approx 7.4 \cdot 10^{-34}\,\text{J}\,\text{s}$ and $h_\text{min} \approx 6.2 \cdot 10^{-34}\,\text{J}\,\text{s}$; the uncertainty is half of their difference.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Jyrkin ja loivin suora kulkevat kaikkien virhepalkkien sisällä. Kulmakertoimista lasketaan $h_\text{max} \approx 7{,}4 \cdot 10^{-34}\,\text{J}\,\text{s}$ ja $h_\text{min} \approx 6{,}2 \cdot 10^{-34}\,\text{J}\,\text{s}$. Epävarmuus on niiden eron puolikas.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Piirsin jyrkimmän ja loivimman suoran, jotka kulkevat kaikkien viiden virhepalkin sisällä, ja laskin kummastakin Planckin vakion. *(detail: $h_\text{max} \approx 7{,}4$ ja $h_\text{min} \approx 6{,}2 \cdot 10^{-34}\,\text{J}\,\text{s}$.)*
  - en: I drew the steepest and the shallowest line through all five error bars and calculated Planck's constant from each. *(detail: $h_\text{max} \approx 7.4$ and $h_\text{min} \approx 6.2 \cdot 10^{-34}\,\text{J}\,\text{s}$.)*
  - fi-easy: Piirsin jyrkimmän ja loivimman suoran virhepalkkien sisään. Laskin kummastakin Planckin vakion. *(detail: $h_\text{max} \approx 7{,}4$ ja $h_\text{min} \approx 6{,}2 \cdot 10^{-34}\,\text{J}\,\text{s}$.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Laskin epävarmuudeksi ääriarvojen eron puolikkaan.
  - en: I calculated the uncertainty as half the difference of the extreme values.
  - fi-easy: Laskin epävarmuudeksi ääriarvojen eron puolikkaan.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Tulos on $(6{,}8 \pm 0{,}6) \cdot 10^{-34}\,\text{J}\,\text{s}$, ja tunnettu arvo kuuluu väliin: mittaus on sopusoinnussa.

### Osa d (2 p; kohtia 1 → 2)

**d1** · nyt 2 p, avain `error_sources` → 2 rastia à 1 p

Nykyinen:
- fi: Tärkeimmät virhelähteet on nimetty ja kerrottu, miten ne vaikuttavat tulokseen. *(detail: Nimeää virhelähteen ja päättelee sen suunnan oikein (väärän suunnan lähde ansaitsee enintään 1 p): pisteet ovat mallin $\tfrac{hf}{e}$ alapuolella (suora leikkaa pystyakselin noin $-0{,}1\,\text{V}$:ssa). Esimerkiksi LEDin spektri on leveä ja kaistaväli on huipun fotonin energiaa pienempi; vaikutus kulmakertoimeen on perusteltava, sillä värin mukaan muuttuva virhe voi muuttaa myös kulmakerrointa.)*
- en: The main sources of error are named, and it is explained how they affect the result. *(detail: Names a source of error and deduces its direction correctly (a source with the wrong direction earns at most 1 p): the points are below the model $\tfrac{hf}{e}$ (the line crosses the vertical axis at about $-0.1\,\text{V}$). For example, the spectrum of an LED is wide and the band gap is smaller than the photon energy at the peak; the effect on the slope must be justified, since an error that changes with the colour can change the slope as well.)*
- fi-easy: Tärkeimmät virhelähteet on nimetty. On myös kerrottu, miten ne vaikuttavat tulokseen. *(detail: Nimeää virhelähteen ja päättelee sen suunnan oikein. Väärän suunnan lähde ansaitsee enintään 1 p. Pisteet ovat mallin $\tfrac{hf}{e}$ alapuolella: suora leikkaa pystyakselin noin $-0{,}1\,\text{V}$:n kohdalla. Esimerkiksi LEDin spektri on leveä, ja kaistaväli on huipun fotonin energiaa pienempi. Kaistaväli on pienin energia, jolla LED alkaa tuottaa valoa. Vaikutus kulmakertoimeen on perusteltava, sillä värin mukaan muuttuva virhe voi muuttaa myös kulmakerrointa.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Nimesin virhelähteen, joka siirtää pisteitä mallin $\tfrac{hf}{e}$ alapuolelle. *(detail: Esimerkiksi LEDin spektri on leveä ja kaistaväli on huipun fotonin energiaa pienempi.)*
  - en: I named a source of error that moves the points below the model $\tfrac{hf}{e}$. *(detail: For example, the spectrum of an LED is wide and the band gap is smaller than the photon energy at the peak.)*
  - fi-easy: Nimesin virhelähteen, joka siirtää pisteitä mallin $\tfrac{hf}{e}$ alapuolelle. *(detail: Esimerkiksi LEDin spektri on leveä. Kaistaväli on huipun fotonin energiaa pienempi.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Kirjoitin, miten virhe vaikuttaa suoran kulmakertoimeen ja siten $h$:n arvoon. *(detail: Suora leikkaa pystyakselin noin $-0{,}1\,\text{V}$:ssa. Jos virhe muuttuu värin mukana, se voi muuttaa myös kulmakerrointa.)*
  - en: I wrote how the error affects the slope of the line and so the value of $h$. *(detail: The line crosses the vertical axis at about $-0.1\,\text{V}$. An error that changes with colour can change the slope too.)*
  - fi-easy: Kirjoitin, miten virhe vaikuttaa kulmakertoimeen ja $h$:n arvoon. *(detail: Suora leikkaa pystyakselin noin kohdassa $-0{,}1\,\text{V}$. Värin mukaan muuttuva virhe voi muuttaa myös kulmakerrointa.)*

## fy8-k3 · Lyhytikäisen näytteen hajoaminen (FY8 esimerkkikoe)

### Osa a (5 p; kohtia 4 → 5)

**a1** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**a2** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**a3** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Valitsee mallin, jossa lukumäärä pienenee eksponentiaalisesti: $N = N_0 e^{-\lambda t}$ tai muu perusteltu valinta.
- en: Chooses a model in which the number decreases exponentially: $N = N_0 e^{-\lambda t}$ or another justified choice.
- fi-easy: Valitsee mallin, jossa lukumäärä pienenee eksponentiaalisesti: $N = N_0 e^{-\lambda t}$ tai muu perusteltu valinta.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin malliksi eksponentiaalisesti pienenevän lukumäärän, esimerkiksi $N = N_0 e^{-\lambda t}$, tai kirjoitin syyn muulle mallille.
  - en: I chose an exponentially decreasing model, for example $N = N_0 e^{-\lambda t}$, or wrote my reason for another model.
  - fi-easy: Valitsin mallin, jossa lukumäärä pienenee eksponentiaalisesti, esimerkiksi $N = N_0 e^{-\lambda t}$. Muulle mallille kirjoitin syyn.

**a4** · nyt 2 p, avain `graph_fit` → 2 rastia à 1 p

Nykyinen:
- fi: Malli on sovitettu niihin pisteisiin, joihin se sopii, eikä pisteitä ole yhdistetty murtoviivaksi. *(detail: Pisteisiin on sovitettu sileä, laskeva, alaspäin kupera käyrä, joka alkaa noin arvosta $800$; pisteitä ei ole yhdistetty murtoviivaksi.)*
- en: The model is fitted to the points it suits, and the points have not been joined into a broken line. *(detail: A smooth, decreasing, downward-convex curve that starts at about $800$ has been fitted to the points; the points have not been joined into a broken line.)*
- fi-easy: Malli on sovitettu niihin pisteisiin, joihin se sopii. Pisteitä ei ole yhdistetty murtoviivaksi. *(detail: Pisteisiin on sovitettu sileä, laskeva, alaspäin kupera käyrä, joka alkaa noin arvosta $800$. Pisteitä ei ole yhdistetty murtoviivaksi.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Sovitin pisteisiin laskevan mallin (käyrän tai logaritmisen suoran) enkä yhdistänyt pisteitä murtoviivaksi.
  - en: I fitted a decreasing model (a curve, or a line on a log scale) to the points and did not join them into a broken line.
  - fi-easy: Sovitin pisteisiin laskevan käyrän (tai logaritmisen suoran). En yhdistänyt pisteitä murtoviivaksi.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Piirsin sileän, alaspäin kuperan käyrän, joka alkaa noin arvosta $800$ (tai $\ln N$ -kuvaajaan suoran).
  - en: I drew a smooth, downward-convex curve starting at about $800$ (or a line on a $\ln N$ graph).
  - fi-easy: Piirsin sileän, alaspäin kuperan käyrän, joka alkaa noin arvosta $800$ (tai $\ln N$ -kuvaajaan suoran).

### Osa b (3 p; kohtia 2 → 3)

**b1** · nyt 2 p, avain `graph_read` → 2 rastia à 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Luetaan aika, jossa käyrä on puolittunut alkuarvosta $\approx 800$ arvoon $\approx 400$; tarkistus toisella puolittumisella ($400 \to 200$).)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: Reads the time in which the curve has halved from the initial value $\approx 800$ to $\approx 400$; checks with a second halving ($400 \to 200$).)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Luetaan aika, jossa käyrä on puolittunut alkuarvosta $\approx 800$ arvoon $\approx 400$. Tarkistus tehdään toisella puolittumisella ($400 \to 200$).)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Määritin kuvaajalta ajan, jossa lukumäärä puolittuu (esimerkiksi $800 \to 400$), ja merkitsin lukukohdat näkyviin.
  - en: I read from the graph the time in which the number halves (for example $800 \to 400$) and marked the reading points.
  - fi-easy: Luin kuvaajasta puoliintumisajan, esimerkiksi $800 \to 400$. Merkitsin kohdat näkyviin.
- ☐ rasti 2 (oma teksti, tag `graph`)
  - fi: Tarkistin puoliintumisajan toisella puolittumisella tai sovituksen hajoamisvakiosta. *(detail: Esimerkiksi $400 \to 200$.)*
  - en: I checked the half-life with a second halving or with the decay constant of the fit. *(detail: For example $400 \to 200$.)*
  - fi-easy: Tarkistin ajan toisella puolittumisella tai sovituksen avulla. *(detail: Esimerkiksi $400 \to 200$.)*

**b2** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $T_{1/2} \approx 3{,}2\,\text{min}$.

### Osa c (4 p; kohtia 4 → 4)

**c1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda = \tfrac{\ln 2}{T_{1/2}}$ ja $N = N_0 e^{-\lambda t}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda \approx 0{,}22\,\text{min}^{-1}$ ja $N \approx 31$ pulssia.

**c4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Ennuste on noin $4\,\%$ alkuarvosta, sillä $15\,\text{min}$ on noin $4{,}7$ puoliintumisaikaa ($15\,\text{min} : 3{,}2\,\text{min}$).

### Osa d (3 p; kohtia 3 → 3)

**d1** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\sqrt{803} \approx 28$, suhteellinen epävarmuus $28 : 803 \approx 3{,}5\,\%$.

**d2** · nyt 1 p, avain `uncertainty` → 1 rasti 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Pisteiden poikkeamat käyrästä ovat enintään noin $\sqrt{N}$:n suuruisia ($10$–$20$ pulssia).)*
- en: The uncertainty of the measurement has been estimated. *(detail: The deviations of the points from the curve are at most about the size of $\sqrt{N}$ ($10$–$20$ pulses).)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Pisteiden poikkeamat käyrästä ovat enintään noin $\sqrt{N}$:n suuruisia ($10$–$20$ pulssia).)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Vertasin pisteiden poikkeamia käyrästä hajontaan $\sqrt{N}$. *(detail: $\sqrt{88} \approx 9$ ja $\sqrt{803} \approx 28$ pulssia.)*
  - en: I compared the deviations of the points from the curve with the scatter $\sqrt{N}$. *(detail: $\sqrt{88} \approx 9$ and $\sqrt{803} \approx 28$ pulses.)*
  - fi-easy: Vertasin pisteiden poikkeamia käyrästä hajontaan $\sqrt{N}$. *(detail: $\sqrt{88} \approx 9$ ja $\sqrt{803} \approx 28$ pulssia.)*

**d3** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että yksittäisen ytimen hajoaminen on satunnaista: laki kuvaa suuren joukon keskimääräistä käyttäytymistä, joten lukumäärä vaihtelee sattumanvaraisesti odotusarvonsa ympärillä.
- en: Explains that the decay of a single nucleus is random: the law describes the average behaviour of a large group, so the number varies at random around its expected value.
- fi-easy: Selittää, että yksittäisen ytimen hajoaminen on satunnaista. Laki kuvaa suuren joukon keskimääräistä käyttäytymistä, joten lukumäärä vaihtelee sattumanvaraisesti odotusarvonsa ympärillä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että yksittäisen ytimen hajoaminen on satunnaista, joten lukumäärä vaihtelee sattumanvaraisesti lain antaman odotusarvon ympärillä.
  - en: I wrote that the decay of a single nucleus is random, so the count varies randomly around the expected value given by the law.
  - fi-easy: Kirjoitin, että yhden ytimen hajoaminen on satunnaista. Siksi lukumäärä vaihtelee odotusarvon ympärillä.

## fy8-k4 · Deuterium-tritiumfuusio (FY8 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Massavaje $\Delta m = Zm_\text{H} + Nm_\text{n} - m_\text{atomi}$ ja $E_\text{s} = \Delta m \cdot c^2$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E_\text{s} \approx 28{,}3\,\text{MeV}$ ja $7{,}07\,\text{MeV}$ nukleonia kohti; sekä atomimassayksikkö ja $931{,}5\,\text{MeV}$ että kilogrammat ja $c^2$ hyväksytään.

### Osa b (4 p; kohtia 3 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q = (m_\text{alku} - m_\text{loppu})c^2$ atomimassoilla; elektronit ovat molemmin puolin yhtä monta.

**b2** · nyt 2 p, avain `calculation` → 2 rastia à 1 p

Nykyinen:
- fi: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Massojen summat $5{,}030151\,\text{u}$ ja $5{,}011268\,\text{u}$, massan väheneminen $0{,}018883\,\text{u}$.)*
- en: The numerical values are substituted with their units, and the calculation is correct. *(detail: The sums of the masses are $5.030151\,\text{u}$ and $5.011268\,\text{u}$, the decrease in mass $0.018883\,\text{u}$.)*
- fi-easy: Lukuarvot on sijoitettu yksiköineen, ja lasku on oikein. *(detail: Massojen summat ovat $5{,}030151\,\text{u}$ ja $5{,}011268\,\text{u}$. Massan väheneminen on $0{,}018883\,\text{u}$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Laskin lähtöhiukkasten ja tuotteiden massojen summat tai D:n, T:n ja He-4:n sidosenergiat. *(detail: $5{,}030151\,\text{u}$ ja $5{,}011268\,\text{u}$, tai noin $2{,}22$, $8{,}48$ ja $28{,}30\,\text{MeV}$.)*
  - en: I calculated the total masses of the reactants and the products, or the binding energies of D, T and He-4. *(detail: $5.030151\,\text{u}$ and $5.011268\,\text{u}$, or about $2.22$, $8.48$ and $28.30\,\text{MeV}$.)*
  - fi-easy: Laskin massojen summat ennen ja jälkeen. Tai laskin D:n, T:n ja He-4:n sidosenergiat. *(detail: $5{,}030151\,\text{u}$ ja $5{,}011268\,\text{u}$, tai noin $2{,}22$, $8{,}48$ ja $28{,}30\,\text{MeV}$.)*
- ☐ rasti 2 (oma teksti, tag `math`)
  - fi: Laskin erotuksen: massan vähenemisen summista tai vapautuvan energian sidosenergioista. *(detail: $0{,}018883\,\text{u}$ tai noin $17{,}6\,\text{MeV}$.)*
  - en: I took the difference: the decrease in mass from the sums, or the released energy from the binding energies. *(detail: $0.018883\,\text{u}$ or about $17.6\,\text{MeV}$.)*
  - fi-easy: Laskin erotuksen: massan pienenemisen tai vapautuvan energian. *(detail: $0{,}018883\,\text{u}$ tai noin $17{,}6\,\text{MeV}$.)*

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q \approx 17{,}6\,\text{MeV}$.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Päättelee, että yhtä reaktiota kohti kuluu yksi D ja yksi T, joten polttoaineen massa reaktiota kohti on $m_\text{D} + m_\text{T}$.
- en: Deduces that one D and one T are used per reaction, so the mass of the fuel per reaction is $m_\text{D} + m_\text{T}$.
- fi-easy: Päättelee, että yhtä reaktiota kohti kuluu yksi D ja yksi T. Polttoaineen massa reaktiota kohti on siis $m_\text{D} + m_\text{T}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Kirjoitin, että reaktiota kohti kuluu yksi D ja yksi T, joten polttoaineen massa reaktiota kohti on $m_\text{D} + m_\text{T}$.
  - en: I wrote that each reaction uses one D and one T, so the fuel mass per reaction is $m_\text{D} + m_\text{T}$.
  - fi-easy: Kirjoitin, että reaktiossa kuluu yksi D ja yksi T. Polttoainetta kuluu $m_\text{D} + m_\text{T}$.

**c2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $Q = 17{,}59\,\text{MeV}$ eli $2{,}818 \cdot 10^{-12}\,\text{J}$ ja massa $8{,}35 \cdot 10^{-27}\,\text{kg}$.

**c3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\approx 3{,}4 \cdot 10^{14}\,\text{J/kg}$.

**c4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Energiaa vapautuu noin $10^{7}$-kertaisesti kivihiileen verrattuna.

### Osa d (4 p; kohtia 2 → 4)

**d1** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Vertaa sidosenergioita nukleonia kohti ($7{,}07$ vs. $1{,}11$ ja $2{,}83\,\text{MeV}$): lopputila on tiukemmin sidottu, joten sen massa on pienempi ja massaero vapautuu energiana.
- en: Compares the binding energies per nucleon ($7.07$ vs. $1.11$ and $2.83\,\text{MeV}$): the final state is more tightly bound, so its mass is smaller and the mass difference is released as energy.
- fi-easy: Vertaa sidosenergioita nukleonia kohti ($7{,}07$ vs. $1{,}11$ ja $2{,}83\,\text{MeV}$). Lopputila on tiukemmin sidottu, joten sen massa on pienempi ja massaero vapautuu energiana.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Vertasin sidosenergioita nukleonia kohti (helium $7{,}07\,\text{MeV}$, deuterium $1{,}11\,\text{MeV}$, tritium $2{,}83\,\text{MeV}$) ja kirjoitin, että helium on tiukemmin sidottu.
  - en: I compared the binding energies per nucleon (helium $7.07\,\text{MeV}$, deuterium $1.11\,\text{MeV}$, tritium $2.83\,\text{MeV}$) and wrote that helium is more tightly bound.
  - fi-easy: Vertasin sidosenergioita nukleonia kohti (helium $7{,}07\,\text{MeV}$, deuterium $1{,}11\,\text{MeV}$, tritium $2{,}83\,\text{MeV}$). Kirjoitin, että helium on tiukemmin sidottu.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että siksi lopputilan massa on pienempi ja massaero vapautuu energiana.
  - en: I wrote that the final state therefore has less mass and the difference is released as energy.
  - fi-easy: Kirjoitin, että lopussa massa on pienempi. Massaero vapautuu energiana.

**d2** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että positiivisesti varatut ytimet hylkivät toisiaan sähköisesti, joten reaktio ei käynnisty itsestään: ytimien on päästävä lähelle toisiaan, kunnes lyhyen kantaman vahva vuorovaikutus sitoo ne, ja siihen tarvitaan suuri liike-energia eli korkea lämpötila.
- en: Explains that positively charged nuclei repel each other electrically, so the reaction does not start by itself: the nuclei must get close to each other until the short-range strong interaction binds them, and this requires a large kinetic energy, that is, a high temperature.
- fi-easy: Selittää, että positiivisesti varatut ytimet hylkivät toisiaan sähköisesti, joten reaktio ei käynnisty itsestään. Ytimien on päästävä lähelle toisiaan, kunnes lyhyen kantaman vahva vuorovaikutus sitoo ne. Siihen tarvitaan suuri liike-energia eli korkea lämpötila.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että positiiviset ytimet hylkivät toisiaan sähköisesti, joten reaktio ei käynnisty itsestään.
  - en: I wrote that the positive nuclei repel each other electrically, so the reaction does not start on its own.
  - fi-easy: Kirjoitin, että positiiviset ytimet hylkivät toisiaan. Reaktio ei ala itsestään.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ytimien on päästävä vahvan vuorovaikutuksen kantaman päähän, mihin tarvitaan suuri liike-energia eli korkea lämpötila.
  - en: I wrote that the nuclei must get within range of the strong interaction, which needs a large kinetic energy, that is, a high temperature.
  - fi-easy: Kirjoitin, että ytimien pitää päästä vahvan vuorovaikutuksen kantaman päähän. Siihen tarvitaan korkea lämpötila.

## fy8-k5 · Vetyatomin energiatilat (FY8 esimerkkikoe)

### Osa a (4 p; kohtia 4 → 4)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Fotonin energia on energiatasojen erotus $E = E_3 - E_2$ ja $E = \tfrac{hc}{\lambda}$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E \approx 1{,}889\,\text{eV} = 3{,}026 \cdot 10^{-19}\,\text{J}$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda \approx 656\,\text{nm}$.

**a4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $656\,\text{nm}$ on punaista, näkyvää valoa.

### Osa b (4 p; kohtia 3 → 4)

**b1** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että atomi absorboi vain fotonin, jonka energia on täsmälleen kahden energiatason erotus, ja perustilasta lähtevistä siirtymistä pienin energiaero on $E_2 - E_1$.
- en: Explains that an atom absorbs only a photon whose energy is exactly the difference of two energy levels, and of the transitions from the ground state the smallest energy difference is $E_2 - E_1$.
- fi-easy: Selittää, että atomi absorboi vain fotonin, jonka energia on täsmälleen kahden energiatason erotus. Perustilasta lähtevistä siirtymistä pienin energiaero on $E_2 - E_1$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että atomi absorboi vain fotonin, jonka energia on täsmälleen kahden tason erotus.
  - en: I wrote that an atom absorbs only a photon whose energy is exactly the difference of two levels.
  - fi-easy: Kirjoitin, että atomi absorboi vain fotonin, jonka energia on täsmälleen kahden tason erotus.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että perustilasta pienin energiaero on $E_2 - E_1$, joka on suurempi kuin näkyvän valon fotonin energia.
  - en: I wrote that the smallest gap from the ground state is $E_2 - E_1$, which exceeds the energy of visible photons.
  - fi-easy: Kirjoitin, että pienin ero perustilasta on $E_2 - E_1$. Se on suurempi kuin näkyvän valon fotonin energia.

**b2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\lambda = \tfrac{hc}{E_2 - E_1}$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E_2 - E_1 = 10{,}2\,\text{eV}$, $\lambda \approx 122\,\text{nm}$ eli ultravioletti.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Vertaa fotonin energiaa tason $n = 2$ ionisaatioenergiaan $3{,}4\,\text{eV}$ ja päättelee, että ionisaatio tapahtuu, koska fotonin energia on suurempi.
- en: Compares the energy of the photon with the ionisation energy $3.4\,\text{eV}$ of the level $n = 2$ and deduces that ionisation occurs, because the energy of the photon is greater.
- fi-easy: Vertaa fotonin energiaa tason $n = 2$ ionisaatioenergiaan $3{,}4\,\text{eV}$. Päättelee, että ionisaatio tapahtuu, koska fotonin energia on suurempi.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Vertasin fotonin energiaa tason $n = 2$ ionisaatioenergiaan $3{,}4\,\text{eV}$ ja kirjoitin, että atomi ionisoituu.
  - en: I compared the photon energy with the ionisation energy $3.4\,\text{eV}$ of level $n = 2$ and wrote that the atom is ionised.
  - fi-easy: Vertasin fotonin energiaa arvoon $3{,}4\,\text{eV}$. Kirjoitin, että atomi ionisoituu.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E_\text{k} = hf - E_\text{ion}$ (energian säilyminen).

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Fotonin energia $\tfrac{hc}{\lambda} \approx 6{,}20\,\text{eV}$.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E_\text{k} \approx 2{,}8\,\text{eV} \approx 4{,}5 \cdot 10^{-19}\,\text{J}$.

### Osa d (3 p; kohtia 3 → 3)

**d1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Kertoo, että orbitaali on alue, jossa elektroni löytyy suurella todennäköisyydellä; se ei kuvaa elektronin rataa.
- en: States that an orbital is a region where the electron is found with a high probability; it does not describe the path of the electron.
- fi-easy: Kertoo, että orbitaali on alue, jossa elektroni löytyy suurella todennäköisyydellä. Orbitaali ei kuvaa elektronin rataa.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että orbitaali on alue, jossa elektroni löytyy suurella todennäköisyydellä, eikä elektronin rata.
  - en: I wrote that an orbital is a region where the electron is likely to be found, not its path.
  - fi-easy: Kirjoitin, että orbitaali on alue, josta elektroni todennäköisesti löytyy. Se ei ole rata.

**d2** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Selittää, että ytimen ympärillä rajoitetun elektronin aaltofunktio on seisova aalto, jolle sopivat vain tietyt tilat, joten energiat ovat erillisiä eli kvantittuneita.
- en: Explains that the wave function of an electron confined around the nucleus is a standing wave, for which only certain states fit, so the energies are discrete, that is, quantised.
- fi-easy: Selittää, että ytimen ympärille rajoitetun elektronin aaltofunktio on seisova aalto, jolle sopivat vain tietyt tilat. Siksi energiat ovat erillisiä eli kvantittuneita.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että ytimen ympärille rajoitetun elektronin aaltofunktio on seisova aalto, jolle sopivat vain tietyt tilat.
  - en: I wrote that the wave function of an electron confined around the nucleus is a standing wave that only certain states fit.
  - fi-easy: Kirjoitin, että elektronin aaltofunktio on seisova aalto. Vain tietyt tilat sopivat.

**d3** · nyt 1 p, oma teksti, tag `communication` → 1 rasti 1 p

Nykyinen:
- fi: Kertoo, että jokaista sallittua seisovaa aaltoa eli tilaa vastaa oma energiansa, joten tilojen välillä ei ole muita energioita.
- en: States that each allowed standing wave, that is, state, has an energy of its own, so there are no other energies between the states.
- fi-easy: Kertoo, että jokaista sallittua seisovaa aaltoa eli tilaa vastaa oma energiansa, joten tilojen välillä ei ole muita energioita.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että jokaisella sallitulla tilalla on oma energiansa, joten tilojen välissä ei ole muita energioita.
  - en: I wrote that each allowed state has its own energy, so there are no other energies in between.
  - fi-easy: Kirjoitin, että jokaisella tilalla on oma energiansa. Välissä ei ole muita energioita.

## fy8-k6 · Lyijysuoja gammalähteelle (FY8 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · nyt 1 p, oma teksti, tag `concept` → 1 rasti 1 p

Nykyinen:
- fi: Perustelee, että tausta ei riipu lyijyn paksuudesta eikä lähteestä: vain lähteen osuus vaimenee lyijyssä, joten taustaa ei saa jättää mukaan.
- en: Justifies that the background depends neither on the thickness of the lead nor on the source: only the contribution of the source is attenuated in lead, so the background must not be left in.
- fi-easy: Perustelee, että tausta ei riipu lyijyn paksuudesta eikä lähteestä. Vain lähteen osuus vaimenee lyijyssä, joten taustaa ei saa jättää mukaan.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että tausta ei riipu lyijystä eikä lähteestä, joten se on vähennettävä ennen vaimenemisen tutkimista.
  - en: I wrote that the background depends on neither the lead nor the source, so it must be subtracted before studying the attenuation.
  - fi-easy: Kirjoitin, että tausta ei riipu lyijystä eikä lähteestä. Siksi se vähennetään.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $8{,}7\,\text{s}^{-1} - 0{,}8\,\text{s}^{-1}$.

**a3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $7{,}9\,\text{s}^{-1}$.

### Osa b (5 p; kohtia 5 → 5)

**b1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Valitsee muuttujat, joilla riippuvuus on suora: $\ln R$ paksuuden $d$ funktiona. Myös muu perusteltu suoraksi oikaiseva tai eksponentiaalinen sovitus hyväksytään.
- en: Chooses variables for which the dependence is a straight line: $\ln R$ as a function of the thickness $d$. Another justified linearising or exponential fit is also accepted.
- fi-easy: Valitsee muuttujat, joilla riippuvuus on suora: $\ln R$ paksuuden $d$ funktiona. Myös muu perusteltu suoraksi oikaiseva tai eksponentiaalinen sovitus hyväksytään.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Valitsin esitystavan, jolla eksponentiaalinen riippuvuus näkyy: $\ln R$ paksuuden $d$ funktiona tai eksponenttisovite $R(d)$:hen.
  - en: I chose a form that shows the exponential dependence: $\ln R$ against thickness $d$, or an exponential fit to $R(d)$.
  - fi-easy: Valitsin kuvaajan $\ln R$ paksuuden $d$ funktiona tai eksponenttisovitteen $R(d)$:hen.

**b2** · 1 p · avain `graph_axes`: uusi teksti on jaettujen avainten taulukossa.

**b3** · 1 p · avain `graph_points`: uusi teksti on jaettujen avainten taulukossa.

**b4** · 1 p · avain `graph_fit`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) muuttuu:

- fi: Pisteisiin on sovitettu suora; pisteet ovat lähellä suoraa. → Suora (tai eksponenttikäyrä) kulkee pisteiden läheltä.
- en: A line has been fitted to the points; the points are close to the line. → The line (or exponential curve) passes close to the points.
- fi-easy: Pisteisiin on sovitettu suora. Pisteet ovat lähellä suoraa. → Suora (tai eksponenttikäyrä) kulkee pisteiden läheltä.

**b5** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Suora osoittaa, että pulssinopeus vaimenee eksponentiaalisesti paksuuden kasvaessa.

### Osa c (4 p; kohtia 4 → 4)

**c1** · nyt 1 p, avain `graph_read` → 1 rasti 1 p

Nykyinen:
- fi: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi, kahdesta kaukana toisistaan olevasta suoran pisteestä. *(detail: Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, esimerkiksi $(0;\ 4{,}78)$ ja $(24\,\text{mm};\ 2{,}05)$.)*
- en: The slope or other quantity is read visibly from the graph, using two points on the line that are far apart. *(detail: The slope is read from the line at two points far apart, for example $(0;\ 4.78)$ and $(24\,\text{mm};\ 2.05)$.)*
- fi-easy: Kulmakerroin tai muu suure on luettu kuvaajalta näkyvästi. Luku on tehty kahdesta pisteestä, jotka ovat suoralla kaukana toisistaan. *(detail: Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, esimerkiksi $(0;\ 4{,}78)$ ja $(24\,\text{mm};\ 2{,}05)$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `graph`)
  - fi: Määritin kulmakertoimen kahdesta kaukana toisistaan olevasta suoran pisteestä, jotka kirjoitin näkyviin, tai luin vaimennuskertoimen sovitteen eksponentista ja kirjoitin sovitteen näkyviin. *(detail: Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, esimerkiksi $(0;\ 4{,}78)$ ja $(24\,\text{mm};\ 2{,}05)$.)*
  - en: I determined the slope from two far-apart points on the line, which I wrote down, or read the attenuation coefficient from the exponent of a fit that I wrote down. *(detail: The slope is read from the line at two points far apart, for example $(0;\ 4.78)$ and $(24\,\text{mm};\ 2.05)$.)*
  - fi-easy: Määritin kulmakertoimen kahdesta kaukana olevasta pisteestä ja kirjoitin ne. Tai luin kertoimen sovitteesta ja kirjoitin sovitteen. *(detail: Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, esimerkiksi $(0;\ 4{,}78)$ ja $(24\,\text{mm};\ 2{,}05)$.)*

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\ln R = \ln R_0 - \mu d$, joten $\mu = -\text{kulmakerroin}$, ja $d_{1/2} = \tfrac{\ln 2}{\mu}$.

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\mu \approx 0{,}114\,\text{mm}^{-1}$ ja $d_{1/2} \approx 6{,}1\,\text{mm}$.

### Osa d (4 p; kohtia 4 → 4)

**d1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Laskee sallitun annosnopeuden $1000\,\mu\text{Sv} : 2000\,\text{h} = 0{,}5\,\mu\text{Sv/h}$ ja annosnopeuden ilman suojaa $3{,}0\,\text{m}$:n päässä etäisyyden neliölain mukaan, $160 : 9 \approx 17{,}8\,\mu\text{Sv/h}$.
- en: Calculates the allowed dose rate $1000\,\mu\text{Sv} : 2000\,\text{h} = 0.5\,\mu\text{Sv/h}$ and the dose rate without a shield at $3.0\,\text{m}$ by the inverse square law, $160 : 9 \approx 17.8\,\mu\text{Sv/h}$.
- fi-easy: Laskee sallitun annosnopeuden $1000\,\mu\text{Sv} : 2000\,\text{h} = 0{,}5\,\mu\text{Sv/h}$. Laskee myös annosnopeuden ilman suojaa $3{,}0\,\text{m}$:n päässä etäisyyden neliölain mukaan: $160 : 9 \approx 17{,}8\,\mu\text{Sv/h}$.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Laskin sallitun annosnopeuden $1000\,\mu\text{Sv} : 2000\,\text{h} = 0{,}5\,\mu\text{Sv/h}$ ja annosnopeuden ilman suojaa $3{,}0\,\text{m}$:n päässä, noin $17{,}8\,\mu\text{Sv/h}$. *(detail: Etäisyyden neliölaki: $160 : 9$.)*
  - en: I calculated the allowed dose rate $1000\,\mu\text{Sv} : 2000\,\text{h} = 0.5\,\mu\text{Sv/h}$ and the unshielded rate at $3.0\,\text{m}$, about $17.8\,\mu\text{Sv/h}$. *(detail: Inverse square law: $160 : 9$.)*
  - fi-easy: Laskin sallitun annosnopeuden $0{,}5\,\mu\text{Sv/h}$. Laskin annosnopeuden ilman suojaa $3{,}0\,\text{m}$:n päässä, noin $17{,}8\,\mu\text{Sv/h}$. *(detail: Etäisyyden neliölaki: $160 : 9$.)*

**d2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $\dot{H} = \tfrac{\dot{H}_0}{9} e^{-\mu d}$, josta $d = \tfrac{1}{\mu}\ln\tfrac{\dot{H}_0/9}{\dot{H}}$.

**d3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**d4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $d \approx 31{,}4\,\text{mm}$, joten tarvitaan vähintään $32\,\text{mm}$; laskettuna arvona hyväksytään myös $31\,\text{mm}$.

### Osa e (4 p; kohtia 3 → 4)

**e1** · nyt 2 p, avain `uncertainty` → 2 rastia à 1 p

Nykyinen:
- fi: Mittauksen epävarmuus on arvioitu. *(detail: Pulsseja $N = 870$ ja taustapulsseja $80$; netto $790 \pm \sqrt{870 + 80} \approx 790 \pm 31$, suhteellinen epävarmuus $\approx 3{,}9\,\%$.)*
- en: The uncertainty of the measurement has been estimated. *(detail: Pulses $N = 870$ and background pulses $80$; net $790 \pm \sqrt{870 + 80} \approx 790 \pm 31$, relative uncertainty $\approx 3.9\,\%$.)*
- fi-easy: Mittauksen epävarmuus on arvioitu. *(detail: Pulsseja on $N = 870$ ja taustapulsseja $80$. Netto on $790 \pm \sqrt{870 + 80} \approx 790 \pm 31$, joten suhteellinen epävarmuus on $\approx 3{,}9\,\%$.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `experiment`)
  - fi: Laskin nettopulssien hajonnan pulssimäärien neliöjuuren avulla. *(detail: $\sqrt{870 + 80} \approx 31$; myös $\sqrt{870} \approx 29{,}5$ hyväksytään.)*
  - en: I calculated the scatter of the net count using the square root of the counts. *(detail: $\sqrt{870 + 80} \approx 31$; $\sqrt{870} \approx 29.5$ is also accepted.)*
  - fi-easy: Laskin nettopulssien hajonnan neliöjuuren avulla. *(detail: $\sqrt{870 + 80} \approx 31$. Myös $\sqrt{870} \approx 29{,}5$ hyväksytään.)*
- ☐ rasti 2 (oma teksti, tag `experiment`)
  - fi: Laskin suhteellisen epävarmuuden prosentteina. *(detail: Noin $3{,}9\,\%$.)*
  - en: I calculated the relative uncertainty as a percentage. *(detail: About $3.9\,\%$.)*
  - fi-easy: Laskin suhteellisen epävarmuuden prosentteina. *(detail: Noin $3{,}9\,\%$.)*

**e2** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Malli on testattu vain alueella $0$–$24\,\text{mm}$ ja olettaa kapean, yhden energian säteilykimpun; tulos $32\,\text{mm}$ on ekstrapolointia.

**e3** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) muuttuu:

- fi: Suosittelee varmuusmarginaalia, esimerkiksi paksumpaa levyä tai lisämittauksia suuremmilla paksuuksilla. → Varmuusmarginaali, esimerkiksi paksumpi levy tai lisämittauksia suuremmilla paksuuksilla.
- en: Recommends a safety margin, for example a thicker plate or additional measurements at greater thicknesses. → A safety margin, for example a thicker plate or more measurements at larger thicknesses.
- fi-easy: Suosittelee varmuusmarginaalia, esimerkiksi paksumpaa levyä tai lisämittauksia suuremmilla paksuuksilla. → Varmuusvara, esimerkiksi paksumpi levy tai lisää mittauksia paksummilla levyillä.

## fy8-k7 · PET-merkkiaine sairaalan ulkopuolelta (FY8 esimerkkikoe)

### Osa a (3 p; kohtia 3 → 3)

**a1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $N = N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$.

**a2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $t = 180\,\text{min}$, $\tfrac{180}{109{,}8} \approx 1{,}64$ puoliintumisaikaa.

**a3** · nyt 1 p, avain `units_precision` → 1 rasti 1 p

Nykyinen:
- fi: Vastauksessa on oikea yksikkö ja lähtötietoja vastaava tarkkuus. *(detail: $\approx 0{,}32$ eli $32\,\%$ alkuperäisestä.)*
- en: The answer has the correct unit and a precision that matches the given data. *(detail: $\approx 0.32$, that is, $32\,\%$ of the original.)*
- fi-easy: Vastauksessa on oikea yksikkö. Tarkkuus vastaa lähtötietojen tarkkuutta. *(detail: $\approx 0{,}32$ eli $32\,\%$ alkuperäisestä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `math`)
  - fi: Pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: $\approx 0{,}32$ eli $32\,\%$ alkuperäisestä.)*
  - en: I rounded the answer to the precision of the data. *(detail: $\approx 0.32$, that is, $32\,\%$ of the original.)*
  - fi-easy: Pyöristin vastauksen lähtötietojen tarkkuuden mukaan. *(detail: $\approx 0{,}32$ eli $32\,\%$ alkuperäisestä.)*

### Osa b (4 p; kohtia 4 → 4)

**b1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$ ratkaistuna: $A_0 = A \cdot 2^{t/T_{1/2}}$.

**b2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $t = 270\,\text{min}$, $2^{270/109{,}8} \approx 5{,}5$.

**b3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $A_0 \approx 1{,}5 \cdot 10^{3}\,\text{MBq}$.

**b4** · 1 p · avain `reasonableness`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Valmistettavan aktiivisuuden on oltava suurempi kuin injektiohetken, koska aktiivisuus pienenee.

### Osa c (5 p; kohtia 4 → 5)

**c1** · nyt 2 p, oma teksti, tag `concept` → 2 rastia à 1 p

Nykyinen:
- fi: Selittää, että alkutilan liikemäärä on lähes nolla, joten liikemäärän säilymisen vuoksi syntyviä fotoneja on vähintään kaksi ja ne lähtevät vastakkaisiin suuntiin yhtä suurella liikemäärällä.
- en: Explains that the momentum of the initial state is almost zero, so by conservation of momentum at least two photons are produced and they leave in opposite directions with equal momentum.
- fi-easy: Selittää, että alkutilan liikemäärä on lähes nolla. Liikemäärän säilymisen vuoksi syntyviä fotoneja on vähintään kaksi, ja ne lähtevät vastakkaisiin suuntiin yhtä suurella liikemäärällä.

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että alkutilan liikemäärä on lähes nolla ja liikemäärä säilyy.
  - en: I wrote that the initial momentum is almost zero and momentum is conserved.
  - fi-easy: Kirjoitin, että alussa liikemäärä on lähes nolla. Liikemäärä säilyy.
- ☐ rasti 2 (oma teksti, tag `concept`)
  - fi: Kirjoitin, että siksi fotoneja syntyy vähintään kaksi ja ne lähtevät vastakkaisiin suuntiin yhtä suurella liikemäärällä.
  - en: I wrote that therefore at least two photons are produced, leaving in opposite directions with equal momentum.
  - fi-easy: Kirjoitin, että siksi fotoneja syntyy vähintään kaksi. Ne lähtevät vastakkaisiin suuntiin yhtä suurella liikemäärällä.

**c2** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Energian säilyminen: $2E = 2m_\text{e}c^2$, joten $E = m_\text{e}c^2$; $\lambda = \tfrac{hc}{E}$.

**c3** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**c4** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $E \approx 511\,\text{keV}$ ja $\lambda \approx 2{,}4\,\text{pm}$.

### Osa d (4 p; kohtia 4 → 4)

**d1** · 1 p · avain `equation`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $H_\text{E} = k \cdot A$, missä $k = 0{,}019\,\text{mSv/MBq}$.

**d2** · 1 p · avain `calculation`: uusi teksti on jaettujen avainten taulukossa.

**d3** · 1 p · avain `units_precision`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: $H_\text{E} \approx 5{,}3\,\text{mSv}$, noin $90\,\%$ vuosiannoksesta.

**d4** · 1 p · avain `conclusion`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) ennallaan: Annos on suuri mutta kertaluokaltaan tavallisen vuosiannoksen suuruinen; tutkimus on perusteltu, kun diagnostinen hyöty on suurempi kuin säteilyn haitta.

### Osa e (4 p; kohtia 3 → 4)

**e1** · nyt 1 p, oma teksti, tag `transfer` → 1 rasti 1 p

Nykyinen:
- fi: Vertaa jäljelle jäävää osuutta $3{,}0\,\text{h}$:n kuluttua: fluori-18 noin $0{,}32$, hiili-11 noin $0{,}002$ ($0{,}5^{180/20{,}4}$).
- en: Compares the fraction remaining after $3.0\,\text{h}$: fluorine-18 about $0.32$, carbon-11 about $0.002$ ($0.5^{180/20.4}$).
- fi-easy: Vertaa jäljelle jäävää osuutta $3{,}0\,\text{h}$:n kuluttua: fluori-18 noin $0{,}32$, hiili-11 noin $0{,}002$ ($0{,}5^{180/20{,}4}$).

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `transfer`)
  - fi: Vertasin jäljelle jäävää osuutta $3{,}0\,\text{h}$:n kuluttua: fluori-18 noin $0{,}32$ ja hiili-11 noin $0{,}002$. *(detail: $0{,}5^{180/20{,}4}$)*
  - en: I compared the fraction remaining after $3.0\,\text{h}$: about $0.32$ for fluorine-18 and $0.002$ for carbon-11. *(detail: $0.5^{180/20.4}$)*
  - fi-easy: Vertasin, paljonko on jäljellä $3{,}0\,\text{h}$:n jälkeen: fluori-18 noin $0{,}32$ ja hiili-11 noin $0{,}002$. *(detail: $0{,}5^{180/20{,}4}$)*

**e2** · 1 p · avain `assumptions`: uusi teksti on jaettujen avainten taulukossa. Esimerkki (detail) muuttuu:

- fi: Nimeää oletuksen, esimerkiksi että merkkiaineen kemia, valmistus ja hinta ovat samanlaisia, tai että valmistus ja kuvaus kestävät saman ajan. → Esimerkiksi: merkkiaineiden kemia, valmistus ja hinta ovat samanlaisia tai valmistus ja kuvaus kestävät saman ajan.
- en: Names an assumption, for example that the chemistry, production and price of the tracer are similar, or that production and imaging take the same time. → For example: the chemistry, production and price of the tracers are alike, or production and imaging take the same time.
- fi-easy: Nimeää oletuksen, esimerkiksi että merkkiaineen kemia, valmistus ja hinta ovat samanlaisia, tai että valmistus ja kuvaus kestävät saman ajan. → Esimerkiksi: aineiden kemia, valmistus ja hinta ovat samanlaiset. Tai valmistus ja kuvaus kestävät yhtä kauan.

**e3** · nyt 2 p, avain `conclusion` → 2 rastia à 1 p

Nykyinen:
- fi: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Päättelee, että fluori-18 soveltuu kuljetukseen, ja hiili-11 vain syklotronin vieressä; huomioi, että hiili-11:tä pitäisi valmistaa noin $2{,}7\,\text{TBq}$ ($2^{270/20{,}4} \approx 9{,}6 \cdot 10^{3}$), mikä on epäkäytännöllistä.)*
- en: The conclusion answers the question and is based on the data. *(detail: Deduces that fluorine-18 is suitable for transport and carbon-11 only next to the cyclotron; notes that about $2.7\,\text{TBq}$ of carbon-11 would have to be produced ($2^{270/20.4} \approx 9.6 \cdot 10^{3}$), which is impractical.)*
- fi-easy: Johtopäätös vastaa kysymykseen ja perustuu aineistoon. *(detail: Päättelee, että fluori-18 soveltuu kuljetukseen ja hiili-11 vain syklotronin vieressä. Huomioi, että hiili-11:tä pitäisi valmistaa noin $2{,}7\,\text{TBq}$ ($2^{270/20{,}4} \approx 9{,}6 \cdot 10^{3}$), mikä on epäkäytännöllistä.)*

Ehdotus:
- ☐ rasti 1 (oma teksti, tag `communication`)
  - fi: Kirjoitin, että fluori-18 sopii kuljetettavaksi ja hiili-11 vain syklotronin viereen.
  - en: I wrote that fluorine-18 is suited to transport and carbon-11 only next to the cyclotron.
  - fi-easy: Kirjoitin, että fluori-18:aa voi kuljettaa. Hiili-11 sopii vain syklotronin viereen.
- ☐ rasti 2 (oma teksti, tag `communication`)
  - fi: Laskin $4{,}5\,\text{h}$:n ajalle hiili-11:n jäljellä olevan osuuden tai tarvittavan määrän ja kirjoitin, että hiili-11 ei siksi ole käytännöllinen. *(detail: Jäljellä noin $1{,}0 \cdot 10^{-4}$; valmistettava noin $2{,}7\,\text{TBq}$.)*
  - en: For $4.5\,\text{h}$ I calculated the remaining fraction of carbon-11 or the amount needed and wrote that carbon-11 is therefore impractical. *(detail: About $1.0 \cdot 10^{-4}$ remains; about $2.7\,\text{TBq}$ would have to be produced.)*
  - fi-easy: Laskin $4{,}5\,\text{h}$:lle, paljonko hiili-11:tä on jäljellä tai paljonko sitä tarvitaan. Kirjoitin, että siksi se ei ole käytännöllinen. *(detail: Jäljellä on noin $1{,}0 \cdot 10^{-4}$. Valmistaa pitäisi noin $2{,}7\,\text{TBq}$.)*
