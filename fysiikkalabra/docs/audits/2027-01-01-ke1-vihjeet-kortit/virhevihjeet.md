# KE1: virhevihjeet luvuille ke1-7 ja ke1-8 (ehdotus 125.1, 2027-01-01)

Mitään ei ole vielä lisätty sivuille. Opettaja hyväksyy tekstit ensin.

## 1. Mitä opiskelija näkee nyt

- **Tehtävän oma vihje** on vain yhdessä laskutehtävässä (ke1-8 L3-03, vastaus 5,0 %). Sen teksti paljastaa nimittäjän luvun (”liuoslitran massa, 1,02 kg”). Ehdotus: korvataan vihjeellä V20.
- **Johdettujen virheiden tunnistus** (`virhe_saannot.py`) on käytössä vain yhdessä fysiikan tehtävässä (fy3-4 L1-01). KE1:ssä se ei näy missään. Vaikka se kytkettäisiin päälle, se tunnistaisi 13 tehtävässä vain väärin päin tehdyn kertolaskun tai jakolaskun, ei moolimassan, massaprosentin eikä yksikön virheitä.
- **Yleiset säännöt** näkyvät kaikissa: etumerkki, kymmenen potenssi, annetun yksikön tarkistus (jos opiskelija kirjoittaa yksikön). Muuten palaute on yleinen.

Taulukoiden sarakkeessa ”Nyt” on nykyinen palaute, kun opiskelija kirjoittaa kyseisen luvun ilman yksikköä:

| Lyhenne | Teksti |
|---|---|
| Y | ”Ei aivan. Yritä uudelleen.” (toisella kerralla ”Ei vielä. Vastaus ja ratkaisu löytyvät alta.”) |
| M | ”Tarkista yksikkömuunnokset ja etuliitteet.” |
| S | ”Suuruusluokka on väärä. Tarkista yksikkö.” |
| L | ”Lähellä – tarkista pyöristys ja merkitsevät numerot.” |

## 2. Miten uusi vihje toimisi

Vihje lisätään tehtävän `mistakes`-kenttään (sama tapa kuin ke1-8 L3-03:ssa). Se näkyy, kun opiskelijan luku osuu tehtävän oman hyväksymisvälin (0,5–4 %) sisään kyseisen virheen tuottamasta luvusta. Vihje korvaa yleisen palautteen. Vihje ei koskaan kerro vastausta, lukua eikä lauseketta.

## 3. Vihjetekstit (lopulliset suomenkieliset)

| Tunnus | Teksti opiskelijalle | Käyttö (kertaa) |
|---|---|---|
| V01 | ”Tarkista moolimassa: alaindeksi kertoo, montako kyseistä atomia kaavassa on.” | 8 |
| V02 | ”Tarkista, että kaavan jokaisen atomin moolimassa on mukana niin monta kertaa kuin atomeja on. Sulkujen jälkeinen alaindeksi koskee kaikkia sulkujen sisällä olevia atomeja.” | 4 |
| V03 | ”Tarkista, mitä hiukkasia kysytään. Montako vesimolekyyliä yhdessä kaavayksikössä on?” | 1 |
| V04 | ”Tarkista moolimassa: näytteen massaan kuuluu myös kaikki kidevesi.” | 3 |
| V05 | ”Tarkista, mikä jaetaan millä: massa, ainemäärä ja moolimassa. Kirjoita yksiköt mukaan ja katso, jääkö tulokselle kysytyn suureen yksikkö.” | 8 |
| V06 | ”Moolimassan lukuarvo on alkuaineen atomimassa, ei järjestysluku. Tarkista, minkä luvun luit jaksollisesta järjestelmästä.” | 2 |
| V07 | ”Tarkista Avogadron vakion käyttö: pitäisikö hiukkasia olla enemmän vai vähemmän kuin mooleja?” | 4 |
| V08 | ”Tarkista, mitä hiukkasia kysytään: molekyylejä, atomeja vai kaavayksiköitä.” | 2 |
| V09 | ”Tämä näyttää välivaiheen tulokselta. Lue, mitä suuretta kysytään.” | 10 |
| V10 | ”Tarkista massan yksikkö ennen kuin käytät moolimassaa.” | 2 |
| V11 | ”Muuta ensin hiukkasten lukumäärä ainemääräksi ja vasta sitten massaksi.” | 1 |
| V12 | ”Kysytään atomien kokonaismäärää yhdessä molekyylissä. Tarkista, että kaikkien alkuaineiden atomit on laskettu.” | 1 |
| V13 | ”Tarkista, kumpaa näytettä verrataan kumpaan.” | 1 |
| V14 | ”Massat ovat samat, mutta aineiden moolimassat eivät. Vertaa näytteiden ainemääriä.” | 1 |
| V15 | ”Tarkista, mihin ruokamäärään suolan massa on pakkauksessa ilmoitettu ja kuinka suuri annos on.” | 1 |
| V16 | ”Kysytään yhden pisaran molekyylejä. Tarkista, monenko pisaran massaa käytit.” | 1 |
| V17 | ”Kysytään raudan massaa, ei koko yhdisteen massaa.” | 1 |
| V18 | ”Laske raudan massa kummallekin valmisteelle ja tarkista, kumpaa kysytään.” | 1 |
| V19 | ”Tarkista, mikä suure on kuvaajan pystyakselilla ja mikä vaaka-akselilla.” | 2 |
| V20 | ”Tarkista nimittäjä: minkä kaiken massa siihen kuuluu?” | 4 |
| V21 | ”Vastaus pyydetään prosentteina. Tarkista, onko suhde muutettu prosenteiksi.” | 4 |
| V22 | ”Tarkista, miten prosenttiluku muutetaan osuudeksi.” | 5 |
| V23 | ”Tarkista, kysytäänkö liuenneen aineen vai liuottimen määrää.” | 4 |
| V24 | ”Tarkista, kumpi jaetaan kummalla. Yksikkö mol/l kertoo, mikä on osoittajassa ja mikä nimittäjässä.” | 8 |
| V25 | ”Tarkista tilavuuden yksikkö: konsentraation yksikössä on litra.” | 5 |
| V26 | ”Tarkista, miten ainemäärä saadaan konsentraatiosta ja tilavuudesta. Kirjoita yksiköt mukaan.” | 3 |
| V27 | ”Tarkista, kuinka suurta liuosmäärää kysymys koskee.” | 1 |
| V28 | ”Tarkista, että liuoksen tilavuus on mukana laskussa.” | 2 |
| V29 | ”Konsentraatiossa tarvitaan ainemäärä, ei massa.” | 2 |
| V30 | ”Tämä on ainemäärä. Lue, mitä suuretta kysytään.” | 1 |
| V31 | ”Tämä on sama tulos kuin tehtävän virheellisessä laskussa. Etsi, mikä kohta siinä on väärin.” | 2 |
| V32 | ”Tarkista, että massat ovat laskussa samassa yksikössä.” | 1 |
| V33 | ”Kysytään ruokasuolan NaCl massaa. Tarkista, mitkä atomit kuuluvat moolimassaan.” | 1 |
| V34 | ”Tarkista, kumpi massa jaetaan kummalla.” | 1 |
| V35 | ”Tarkista, missä yksikössä tilavuus kysytään.” | 1 |
| V36 | ”Täysmehu on vain osa juomasta. Voiko sitä olla enemmän kuin juomaa?” | 1 |
| V37 | ”Tarkista, mihin liuosmäärään sokerin massa on etiketissä ilmoitettu.” | 1 |
| V38 | ”Tämä on etiketin prosenttiluku. Lue, mitä suuretta kysytään.” | 1 |
| V39 | ”Tarkista massan yksikkömuunnos. Missä yksikössä vastaus pyydetään?” | 2 |
| V40 | ”Montako happiatomia yhdessä kaavayksikössä on? Katso sulkujen jälkeistä alaindeksiä.” | 1 |
| V41 | ”Vertaa ainemäärää yhteen mooliin: pitäisikö molekyylejä olla enemmän vai vähemmän kuin yhdessä moolissa?” | 1 |
| V42 | ”Vain osa näytteestä on vettä. Mitä muuta kaavayksikössä on?” | 1 |
| V43 | ”Avogadron vakio kerrotaan ainemäärällä, ei massalla. Muuta massa ensin ainemääräksi.” | 2 |
| V44 | ”Kysytään suolan ainemäärää. Kuinka suuri osa annoksesta on suolaa?” | 1 |
| V45 | ”Alaindeksi kertoo, montako kyseistä atomia molekyylissä on.” | 1 |
| V46 | ”Kysytään vain happiatomeja. Montako niitä yhdessä kaavayksikössä on?” | 1 |
| V47 | ”Kulmakerroin on osamäärä. Tarkista, mikä jaetaan millä.” | 2 |
| V48 | ”Tarkista, kysytäänkö täysmehun vai muun juoman määrää.” | 1 |
| V49 | ”Ratkaise ensin massa kaavasta $n = \frac{m}{M}$. Kirjoita yksiköt mukaan ja katso, jääkö tulokselle kysytyn suureen yksikkö.” | 2 |

## 4. Tehtävittäin

Sarake ”Väärä luku” on tarkoitettu vain opettajalle. Tehtävät, joita taulukossa ei ole, ovat monivalintoja, joilla on jo oma palaute jokaiselle vaihtoehdolle.

### ke1-7

| Tehtävä | Kysytty | Tunnistettava virhe | Väärä luku | Nyt | Vihje |
|---|---|---|---|---|---|
| L1-01 | 44 g/mol | hapen alaindeksi 2 unohtuu moolimassasta | 28 | Y | V01 |
| L1-03 | 2 mol | n = m · M | 1460 | Y | V05 |
|  |  | n = M/m | 0,5 | Y | V05 |
|  |  | moolimassana järjestysluku 13 | 4,15 | Y | V06 |
| L1-04 | 25 g | m = M/n | 400 | Y | V49 |
|  |  | m = n/M | 0,0025 | M | V49 |
|  |  | M(CaCO₃):n alaindeksi 3 unohtuu | 17 | Y | V01 |
| L1-05 | 1,80 · 10^23 | N = n/N_A | 4,98 · 10^-25 | S | V07 |
|  |  | N = N_A/n | 2,01 · 10^24 | Y | V41 |
|  |  | atomit molekyylien sijaan (×3) | 5,42 · 10^23 | Y | V08 |
| L1-06 | 45 | alkuaineiden määrä (3) | 3 | Y | V45 |
|  |  | vety jää pois | 23 | Y | V12 |
| L2-01 | 35,9 g | vain ainemäärä | 1,99 | Y | V09 |
|  |  | N · M | 2,16 · 10^25 | S | V11 |
|  |  | N · N_A · M | 1,30 · 10^49 | S | V07 |
|  |  | M(H₂O): vedyn alaindeksi unohtuu | 33,9 | Y | V01 |
|  |  | m = n/M | 0,111 | Y | V05 |
| L2-02 | 8,55 · 10^20 | milligrammat grammoina | 8,55 · 10^23 | M | V10 |
|  |  | vain ainemäärä | 0,00142 | S | V09 |
|  |  | m · N_A ilman moolimassaa | 1,51 · 10^23 | Y | V43 |
|  |  | N = n/N_A | 2,36 · 10^-27 | S | V07 |
|  |  | atomit molekyylien sijaan (×20) | 1,71 · 10^22 | Y | V08 |
| L2-03 | 2,44 | suhde väärin päin | 0,409 | Y | V13 |
|  |  | massojen suhde = 1 | 1 | Y | V14 |
|  |  | M(H₂O) väärin | 2,59 | Y | V01 |
|  |  | M(CO₂) ilman alaindeksiä | 1,55 | Y | V01 |
| L2-04 | 2,41 · 10^23 | yksi O kaavayksikössä | 1,20 · 10^23 | Y | V40 |
|  |  | M(CaOH): sulkujen alaindeksi vain moolimassasta, ×2 | 3,12 · 10^23 | Y | V02 |
|  |  | sama ilman ×2 | 1,56 · 10^23 | Y | V02 |
|  |  | vain happiatomien ainemäärä | 0,399 | S | V09 |
|  |  | kaikki atomit (×5) | 6,01 · 10^23 | Y | V46 |
| L2-05 | 0,25 mol | kideveden kerroin 5 unohtuu | 0,0501 | Y | V03 |
|  |  | moolimassa ilman kidevettä | 0,392 | Y | V04 |
|  |  | vedetön M, ei kerrointa | 0,0783 | Y | V04 |
|  |  | koko näyte vettä | 0,694 | Y | V42 |
|  |  | moolimassassa vain yksi vesi | 0,352 | Y | V04 |
| L2-06 | 0,031 mol | annoksen koko unohtuu (100 g) | 0,0205 | Y | V15 |
|  |  | vain suolan massa (1,8 g) | 1,8 | Y | V09 |
|  |  | grammat milligrammoina | 30,8 | M | V10 |
|  |  | koko annos suolana | 2,57 | Y | V44 |
|  |  | n = m · M | 105 | S | V05 |
| L2-07 | 342 g/mol | tehtävän virheellinen tulos | 150 | Y | V31 |
|  |  | sulkujen alaindeksi vain rikille | 214 | Y | V02 |
|  |  | sulkujen alaindeksi vain hapelle | 278 | Y | V02 |
|  |  | alumiinin alaindeksi unohtuu | 315 | Y | V01 |
| L3-01 | 55,9 g/mol | m · n | 1,26 | Y | V05 |
|  |  | n/m | 0,0179 | S | V05 |
|  |  | vastauksena järjestysluku 26 | 26 | Y | V06 |
| L3-02 | 1,50 · 10^19 kg | milligrammat kilogrammoina | 1,51 · 10^25 | M | V39 |
|  |  | grammat kilogrammoina | 1,51 · 10^22 | M | V39 |
|  |  | massa/N_A | 4,15 · 10^-29 | S | V07 |
|  |  | vain jyvien lukumäärä | 6,02 · 10^23 | S | V09 |
| L3-03 | 1,50 · 10^21 | 100 pisaran molekyylit | 1,50 · 10^23 | M | V16 |
|  |  | vain ainemäärä | 0,0025 | S | V09 |
|  |  | moolimassa unohtuu | 2,71 · 10^22 | Y | V43 |
| L3-04 | 63 g/mol | m · n kuvaajasta | 10 | Y | V47 |
|  |  | n/m | 0,016 | S | V19 |
| L3-05 | 36,8 mg | valmiste B:n massa | 32,9 | Y | V18 |
|  |  | yhdisteen massa | 100 | Y | V17 |
|  |  | vain ainemäärä (mmol) | 0,658 | Y | V09 |
|  |  | massaosuus ilman näytteen massaa | 0,368 | M | V09 |

### ke1-8

| Tehtävä | Kysytty | Tunnistettava virhe | Väärä luku | Nyt | Vihje |
|---|---|---|---|---|---|
| L1-01 | 8 % | nimittäjässä vain vesi | 8,7 | Y | V20 |
|  |  | suhde desimaalilukuna | 0,08 | M | V21 |
|  |  | veden massaprosentti | 92 | Y | V23 |
| L1-02 | 21 g | 350 : 6 | 58,3 | Y | V22 |
|  |  | 6 · 350 | 2100 | M | V22 |
|  |  | liuottimen massa | 329 | Y | V23 |
| L1-03 | 0,4 mol/l | n · V | 0,9 | Y | V24 |
|  |  | V/n | 2,5 | Y | V24 |
| L1-04 | 0,45 mol | n = c/V | 0,05 | Y | V26 |
|  |  | n = V/c | 20 | Y | V26 |
| L1-05 | 0,48 mol/l | ml litroina | 4,80 · 10^-4 | M | V25 |
|  |  | n · V (ml) | 7,5 | Y | V24 |
|  |  | n · V (l) | 0,0075 | Y | V24 |
|  |  | V/n | 2,08 | Y | V24 |
| L1-08 | 0,3 mol/l | ml litroina | 3,00 · 10^-4 | M | V25 |
|  |  | n · V | 0,075 | Y | V24 |
|  |  | V/n | 3,33 | Y | V24 |
| L2-01 | 0,25 mol/l | massa / tilavuus | 45 | Y | V29 |
|  |  | ml litroina | 2,50 · 10^-4 | M | V25 |
|  |  | vain ainemäärä | 0,0999 | Y | V30 |
|  |  | n · V | 0,04 | Y | V24 |
|  |  | glukoosin alaindeksit unohtuvat | 1,55 | Y | V01 |
| L2-02 | 17,5 g | vain ainemäärä | 0,3 | Y | V09 |
|  |  | tilavuus unohtuu | 8,77 | Y | V28 |
|  |  | n = c/V | 4,38 | Y | V26 |
|  |  | m = n/M | 0,00513 | S | V05 |
|  |  | vain natriumin moolimassa | 6,9 | Y | V33 |
| L2-04 | 5,8 g | koko liuos näytteen sijaan | 87,7 | Y | V27 |
|  |  | ml litroina | 5840 | M | V25 |
|  |  | vain ainemäärä | 0,1 | Y | V09 |
|  |  | tilavuus unohtuu | 29,2 | Y | V28 |
|  |  | m = n/M | 0,00171 | S | V05 |
| L2-05 | 45 g | 750 : 6 | 125 | Y | V22 |
|  |  | 6 · 750 | 4500 | M | V22 |
|  |  | veden massa | 705 | Y | V23 |
|  |  | vastauksena 6 (prosenttiluku) | 6 | Y | V38 |
| L2-06 | 0,45 l | 30 · 1,5 | 45 | M | V22 |
|  |  | muun osan tilavuus | 1,05 | Y | V48 |
|  |  | 1,5 : 0,30 | 5 | Y | V36 |
|  |  | ml litroina | 450 | M | V35 |
| L2-07 | 10 % | tehtävän virheellinen tulos | 11,1 | Y | V31 |
|  |  | suhde desimaalilukuna | 0,1 | M | V21 |
|  |  | veden massaprosentti | 90 | Y | V23 |
| L3-02 | 0,6 mol/l | n · V kuvaajasta | 0,096 | Y | V47 |
|  |  | V/n | 1,67 | Y | V19 |
| L3-03 | 4,9 % | nimittäjänä 1000 g (tehtävässä on jo oma vihje, korvattaisiin) | 5 | L | V20 |
|  |  | liuoksen massa kilogrammoina | 49 | M | V32 |
|  |  | suhde desimaalilukuna | 0,049 | M | V21 |
|  |  | nimittäjästä vähennetty sokeri | 5,15 | Y | V20 |
| L3-04 | 3,4 % | nimittäjässä vain haihtunut vesi | 3,52 | L | V20 |
|  |  | suhde desimaalilukuna | 0,034 | M | V21 |
|  |  | osamäärä väärin päin | 29,4 | Y | V34 |
| L3-05 | 0,28 mol/l | tilavuus väärä (1 l) | 0,0278 | M | V37 |
|  |  | massapitoisuus (g/l) | 95 | Y | V29 |
|  |  | ml litroina | 2,78 · 10^-4 | M | V25 |
|  |  | sakkaroosin alaindeksit unohtuvat | 3,27 | Y | V01 |

## 5. Mitä jätettiin pois

- ke1-7 L2-03: atomien suhde antaa saman luvun kuin molekyylien suhde (kummassakin molekyylissä on kolme atomia), joten virhettä ei voi erottaa oikeasta.
- Pyöristetyt moolimassat (esimerkiksi 44 g/mol luvun 44,01 g/mol sijaan) jäävät hyväksymisvälin sisään.
- Lukuvirheet kuvasta tai kuvaajasta, joille ei ole yhtä tyypillistä väärää lukua.
- Monivalintatehtävät.

## 6. Opettajalle päätettävää

1. Hyväksytäänkö tekstit V01–V45 (45 tekstiä, 117 tehtävän ja virheen paria 33 tehtävässä)?
2. Saako vihje näkyä heti ensimmäisellä yrityksellä (nykyinen `mistakes`-käytäntö), vai vasta toisella, kuten fysiikan johdetuissa vihjeissä? Toinen tapa vaatii jaetun muutoksen.
3. ke1-8 L3-03:n nykyinen vihje paljastaa nimittäjän luvun. Korvataanko se vihjeellä V20?
4. Vihjeet myös englanniksi ja selkosuomeksi samassa erässä, vai vain suomi ensin?
