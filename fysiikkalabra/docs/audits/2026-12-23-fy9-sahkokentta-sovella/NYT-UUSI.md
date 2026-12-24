# FY9 Sähkökenttä, Sovella itsenäisesti: korjaukset (NYT → UUSI)

Opettaja hyväksyi 23.12.2026: rivi B 891, ja tehtävän 3 c vastaus rivillä B 895 (`docs/hyvaksynnat.md`). Viety sivuille PR:ssä #2016. Sarjan kahdeksalla tehtävällä ei ollut aiemmin fysiikan eikä pedagogiikan katselmointia, ja viat löytyivät nyt tehdyssä.
Kaikki luvut ja vastausavaimet laskettiin uudelleen: ne ovat oikein eivätkä muutu. Pisteiden määrä ei muutu.
Taulukoissa on suomenkielinen teksti. Englanti ja selkosuomi ovat samansisältöisinä tiedostossa [KAANNOKSET.md](KAANNOKSET.md).
Vain muuttuva kohta lauseesta on näkyvissä.

## 1. Tehtävä 3 a: kondensaattorin kapasitanssi

Täysiin pisteisiin vaaditaan raja-arvo 20 pF, mutta aineisto päättyy arvoon 82 pF. Raja-arvo löytyy vasta d-kohdassa.

| Kohta | NYT | UUSI |
|---|---|---|
| Kriteeri | ja käyrä näyttää lähestyvän nollan sijasta noin 20 pF:n arvoa, joten | eli tulo C · d ei ole vakio, joten |
| Vihje | Mihin arvoon käyrä näyttää lähestyvän, kun d kasvaa? Onko se nolla? | Onko tulo C · d sama kaikissa pisteissä? |
| Ratkaisu | Käyrä ei siis lähesty nollaa vaan noin 20 pF:n arvoa. | Tulo C · d kasvaa arvosta 375 pF·mm arvoon 492 pF·mm, joten se ei ole vakio. |


## 2. Tehtävä 4 b: kalastaja ja voimalinja

4 mm sanotaan pisimmäksi väliksi, jonka yli läpilyönti "tapahtuu varmasti". Se on laskettu tehollisarvosta 12 kV. Huippuarvo 17 kV antaa noin 6 mm. Lisäksi yhden pisteen saa siitä, onko tulos turvallinen etäisyys, mutta sitä ei kysytä.

| Kohta | NYT | UUSI |
|---|---|---|
| Kysymys | Arvioi, enintään kuinka pitkän ilmavälin yli läpilyönti tapahtuu varmasti. | Arvioi tasaisen kentän mallilla ja jännitteen tehollisarvolla, kuinka pitkän ilmavälin yli läpilyönti voi tapahtua. Onko tulos turvallinen etäisyys? Perustele. |
| Ratkaisu, Kysytty | ja pisin ilmaväli, jonka yli läpilyönti tapahtuu varmasti | ja ilmaväli, jonka yli läpilyönti voi tapahtua tasaisen kentän mallissa |
| Ratkaisu | Tasaisen kentän mallilla pisin väli, jonka yli läpilyönti tapahtuu varmasti, on | Tasaisen kentän mallilla ja jännitteen tehollisarvolla välin pituudeksi saadaan |
| Yleinen virhe | vaikka se on vain väli, jonka yli läpilyönti tapahtuu varmasti tasaisen kentän mallissa. | vaikka se on vain tasaisen kentän mallin arvio, ja valokaari voi syttyä pidemmästäkin välistä. |
| Hyväksytään myös (lisäys) | – | b-kohdassa jännitteen huippuarvo √2 · 12 kV ≈ 17 kV, jolloin d ≈ 6 mm. |


## 3. Tehtävä 5 b: aurinkopaneelin raportti

Ratkaisu sanoo johtopäätöstä vääräksi. Valon voimakkuutta ei mitattu, joten johtopäätös on perusteeton: sitä ei voi osoittaa oikeaksi eikä vääräksi.

| Kohta | NYT | UUSI |
|---|---|---|
| Kriteeri | Johtopäätös on väärä: oikein laskettu hyötysuhde, noin 16 %, sopii valmistajan arvoon 15 % mittausten tarkkuudella. | Johtopäätökselle ei ole riittäviä perusteita: raportin olettamalla valon voimakkuudella oikein laskettu hyötysuhde on noin 16 % eli lähellä valmistajan arvoa 15 %. Koska valon voimakkuutta ei mitattu, mittaus ei osoita, että paneeli olisi ilmoitettua parempi. |
| Ratkaisu | Johtopäätös, että paneeli on valmistajan ilmoitusta parempi, on väärä: oikein laskettu hyötysuhde, noin 16 %, sopii valmistajan arvoon 15 % mittausten tarkkuudella. | Johtopäätökselle ei ole riittäviä perusteita: raportin olettamalla valon voimakkuudella oikein laskettu hyötysuhde on noin 16 % eli lähellä valmistajan arvoa 15 %. Koska valon voimakkuutta ei mitattu, mittaus ei osoita, että paneeli olisi ilmoitettua parempi. |
| Ratkaisu, hyötysuhde | joten hyötysuhde on noin 16 % eikä 21 %. | joten raportin olettamalla valon voimakkuudella hyötysuhde on noin 16 % eikä 21 %. |


## 4. Tehtävä 6 c: satelliitin ionimoottori

Kysymys antaa ymmärtää, että satelliitin nopeus kasvaa 349 m/s. Todellisuudessa ratanopeus pienenee, kun rata nousee.

| Kohta | NYT | UUSI |
|---|---|---|
| Kysymys | Kuinka paljon satelliitin nopeus muuttuu tänä aikana? | Kuinka suuren nopeuden muutoksen Δ v työntövoima yksin antaisi satelliitille tänä aikana? Gravitaation vaikutusta nopeuteen ei oteta huomioon. |
| Ratkaisu, Kysytty | satelliitin nopeuden muutos Δ v ja | nopeuden muutos Δ v, jonka työntövoima yksin antaisi satelliitille, ja |
| Ratkaisu, Järkevyys (lisäys) | polttoainetta, yli kymmenkertaisesti. | polttoainetta, yli kymmenkertaisesti. Todellisuudessa rata nousee vähitellen, ja satelliitin ratanopeus pienenee gravitaation takia. |


## 5. Kysymys ja pisteytys eivät vastaa toisiaan

Näissä annetaan pisteitä asiasta, jota kysymys ei pyydä. Kysymykseen lisätään puuttuva pyyntö, tai vaatimus poistetaan.

| Kohta | NYT | UUSI |
|---|---|---|
| Kohta 3 d, kysymys | Arvioi, millä etäisyyksillä levykondensaattorin malli ei enää päde. | Arvioi, millä etäisyyksillä levykondensaattorin malli ei enää päde. Mikä tekee pienimpien etäisyyksien mittauksista epävarmoja? |
| Kohta 4 a, kysymys | eristävät.” Arvioi väite. | eristävät.” Arvioi väite ja perustele laskulla. |
| Kohta 4 b, kriteeri | ja 12 kV:n jännite antaa kehon resistanssilla ampeerien suuruisen virran. | (poistetaan) |
| Kohta 4 c, kysymys | ja miten alueelta poistutaan? | miten alueelta poistutaan, ja mihin vahingosta ilmoitetaan? |
| Kohta 8 d, kysymys | Mitä tulokset kertovat LEDin ja Ohmin lain suhteesta? | Mitä tulokset kertovat LEDin ja Ohmin lain suhteesta? Miksi LED tarvitsee etuvastuksen? |
| Kohta 6 c, kysymys | Kuinka paljon ksenonia kuluu? | Kuinka paljon ksenonia kuluu? Perustele, miksi satelliitin massan voi pitää vakiona. |


## 6. Pienet täsmennykset

Pallot eivät ole pieniä 8 cm:n etäisyyteen verrattuna, epävarmuutta ±0,3 ei kysytä, ja muutama sanamuoto on epätarkka.

| Kohta | NYT | UUSI |
|---|---|---|
| Tehtävä 1, lähtötiedot | Pallot ovat pieniä verrattuna niiden väliseen etäisyyteen, ja ilma on kuivaa. | Palloja käsitellään pistevarauksina, ja ilma on kuivaa. |
| Kohta 1 b, ratkaisu | Pallot ovat pieniä verrattuna etäisyyteen, joten niitä voi käsitellä pistevarauksina, ja Coulombin laki antaa voiman. | Palloja käsitellään pistevarauksina, joten Coulombin laki antaa voiman. |
| Kohta 1 b, kysymys | Kuinka monta elektronia on siirtynyt | Kuinka monta elektronia kummastakin pallosta on siirtynyt |
| Kohta 3 a, ratkaisu | alaspäin kaartuvalle käyrälle | laskevalle käyrälle |
| Kohta 3 c, kriteeri | (8,8 ± 0,3) · 10⁻¹² F/m | 8,9 · 10⁻¹² F/m, myös 8,8 hyväksytään (B 895) |
| Kohta 3 c, ratkaisu | (8,8 ± 0,3) · 10⁻¹² F/m | 8,9 · 10⁻¹² F/m, myös 8,8 hyväksytään (B 895) |
| Kohta 3 c, kriteeri (vertailu) | – | Tulosta on verrattu taulukkoarvoon. |
| Kohta 7 a, yleinen virhe | jolloin tulokseksi tulee 50 V/cm ja yksikkö unohtuu muuttaa muotoon V/m. | ja vastaukseksi kirjoitetaan 50 V/m. Oikea on 50 V/cm = 5,0 kV/m. |
| Kohta 1 d, hyväksytään myös | r ≈ 6,35 cm. | r ≈ 6,35 cm eli 6,4 cm. |

## 7. Kuvaajan kuvausteksti (näkyy vain ruudunlukijalle)

Tehtävän 3 a kuvaajan kuvauksesta poistetaan "mutta ei lähesty nollaa". Kuva itse ei muutu.

**Vastaa esimerkiksi:** "Hyväksyn kaikki" tai "Hyväksyn muut paitsi 5".
