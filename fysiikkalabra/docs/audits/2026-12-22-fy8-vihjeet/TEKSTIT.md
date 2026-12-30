# 86.10: FY8:n numerotehtävien virhevihjeet, ehdotus (vaihe 1, 2026-12-22)

**126 vihjettä 85 tehtävään, fi / en / fi-easy.** Ehdotus opettajalle. Sisältöä, sivuja tai jaettuja tiedostoja ei ole muutettu. Malli: PR #1750 (FY4, B 575).

Vihje näkyy, kun opiskelija kirjoittaa vastaukseksi taulukon väärän arvon (tehtävän toleranssilla). Toteutus vaiheessa 2: tehtävän `mistakes`-kenttä (`value`, `feedback`) kolmella kielellä.

## Miten arvot on laskettu ja tarkistettu
- Lähtöarvot ja oikeat vastaukset: haaran `claude/fy8-pienet-korjaukset` (PR #1752, `b3f37275`) `content/fi/FY8/*/exercises/exercises.json`. Näiden 85 tehtävän teksti, vastaus ja toleranssi ovat samat kuin mainissa (`3af5b7bc`), joten #1752 ei muuta niiden lukuja.
- Jokainen väärä arvo on laskettu koodilla sarakkeen "Virhe" reitillä (4 merkitsevää numeroa).
- Jokainen arvo on ajettu sivun omalla `templates/virhe.js` `flJudge` -funktiolla: tulos on "väärin", ei "oikein" eikä "Lähellä" (askel arvioitu väljästi: vastauksen toinen merkitsevä numero).
- Saman tehtävän arvot eroavat toisistaan toleranssia enemmän.
- Mukana ei ole tehtäviä, joilla on jo `mistakes`, eikä `exact`-tehtäviä.
- Sarake "Virhe" on oletettu yleisin reitti arvoon. Katselmointiagentteja ei ole ajettu (rajaus), joten vaihtoehtoisia reittejä samaan arvoon ei ole tarkistettu.

## Avoimet kysymykset (suositus)
1. **Hyväksytäänkö tekstit kaikilla kolmella kielellä?** Suositus: hyväksy kokonaisuutena, kuten B 575; vaihe 2 alkaa, kun #1752 on yhdistetty (samat `exercises.json`-tiedostot).
2. **Katselmoidaanko ennen vaihetta 2?** #1750:ssä tiede- ja pedagogiikkakatselmointi löysi estäviä kohtia kahdella kierroksella (sama arvo toista reittiä). Suositus: aja samat kaksi katselmointia vaiheessa 2.
3. **Alle 5 %:n virheet jäävät ilman vihjettä**, koska sivu näyttää niille "Lähellä". Esimerkiksi fy8-10-L2-06 (protonin massa vetyatomin tilalla, 30,46 vs. 31,99 MeV), fy8-9-L2-09 (tausta vähentämättä) ja fy8-12-L2-03 (sama). Suositus: ei muutosta nyt; fy8-10-L2-06:n toleranssia kannattaa harkita erikseen, koska tehtävä koskee juuri tätä virhettä.

## fy8-1

### fy8-1-L1-01

Vihreä laserosoitin lähettää valoa, jonka aallonpituus on $532\,\text{nm}$. Käytä arvoja $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^8\,\text{m/s}$ ja $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$. Kuinka suuri on yhden fotonin energia? Anna vastaus jouleina.

**Oikea vastaus: 3,73 · 10⁻¹⁹ J** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 2,331 | `hc/532 nm` eV:ina | Luku on fotonin energia elektronivoltteina. Missä yksikössä vastaus pyydetään? | This number is the photon energy in electronvolts. Which unit does the task ask for? | Luku on energia elektronivoltteina. Missä yksikössä vastaus pitää antaa? |
| 3,734 · 10⁻²⁸ | `hc/532`, nm jää muuntamatta | Tarkista aallonpituuden yksikkö ennen sijoitusta: valon nopeudessa pituus on metreinä. | Check the unit of the wavelength before you substitute: the speed of light uses metres. | Tarkista aallonpituuden yksikkö. Valon nopeudessa pituus on metreinä. |

### fy8-1-L1-03

Fotonin energia on $3{,}2 \cdot 10^{-19}\,\text{J}$. Elektronivoltti on $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$. Kuinka suuri on fotonin energia elektronivoltteina?

**Oikea vastaus: 2,0 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 5,126 · 10⁻³⁸ | `E · 1,602·10⁻¹⁹` | Kerroit muuntokertoimella. Mieti: onko elektronivoltti joulea suurempi vai pienempi, ja kumpaan suuntaan lukuarvo silloin muuttuu? | You multiplied by the conversion factor. Is an electronvolt bigger or smaller than a joule, and which way must the number then change? | Kerroit muuntoluvulla. Onko elektronivoltti joulea isompi vai pienempi? Kumpaan suuntaan luvun pitää muuttua? |

### fy8-1-L1-04

Vettä ja pintoja desinfioidaan UV-C-lampuilla, joiden säteilyn aallonpituus on $254\,\text{nm}$. … Kuinka suuri on yhden fotonin energia? Anna vastaus elektronivoltteina.

**Oikea vastaus: 4,88 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 7,821 · 10⁻¹⁹ | `hc/λ` jouleina | Laskit energian jouleina. Tehtävä kysyy elektronivoltteina: mikä muunnos vielä puuttuu? | You calculated the energy in joules. The task asks for electronvolts: which conversion is still missing? | Laskit energian jouleina. Vastaus pitää antaa elektronivoltteina. Mikä muunnos puuttuu? |

### fy8-1-L1-05

Sinkin irrotustyö on $4{,}31\,\text{eV}$. Sinkkilevyyn osuu fotoneja, joiden energia on $5{,}00\,\text{eV}$. Kuinka suuri on irtoavien elektronien suurin liike-energia? Anna vastaus elektronivoltteina.

**Oikea vastaus: 0,69 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 9,31 | `5,00 + 4,31` | Laskit energiat yhteen. Irrotustyö on energia, joka kuluu elektronin irrottamiseen: mitä siitä jää liike-energiaksi? | You added the energies. The work function is the energy used to free the electron: what is left as kinetic energy? | Laskit energiat yhteen. Irrotustyö kuluu elektronin irrottamiseen. Paljonko jää liikkeeseen? |
| 5 | irrotustyö unohtuu | Tämä on fotonin koko energia. Mihin osa siitä kuluu ennen kuin elektroni lähtee liikkeelle? | This is the whole energy of the photon. Where does part of it go before the electron can move away? | Tämä on fotonin koko energia. Mihin osa siitä kuluu ensin? |

### fy8-1-L1-07

Kaliumin irrotustyö on $2{,}30\,\text{eV}$. … Vastaa laatikkoon kohdan a) rajataajuus hertseinä.

**Oikea vastaus: 5,56 · 10¹⁴ Hz** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 3,471 · 10³³ | `W/h`, W eV:ina | Planckin vakio on jouleina ja sekunteina, mutta irrotustyö on tässä eri yksikössä. Muunna se ensin. | The Planck constant is in joules and seconds, but the work function is in another unit here. Convert it first. | Planckin vakion yksikkö sisältää joulen. Irrotustyö on eri yksikössä. Muunna se ensin. |

### fy8-1-L2-01

Cesiumin irrotustyö on $2{,}14\,\text{eV}$. Käytä arvoja $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^8\,\text{m/s}$ ja $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$. Mikä on pisin aallonpituus, jonka valo vielä irrottaa elektroneja cesiumista? Anna vastaus nanometreinä.

**Oikea vastaus: 579 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 9,283 · 10⁻¹⁷ | `hc/W`, W eV:ina | Tulos on järjettömän pieni aallonpituus. Missä yksikössä irrotustyön pitää olla, kun käytät näitä h:n ja c:n arvoja? | The wavelength is absurdly small. Which unit must the work function have with these values of h and c? | Aallonpituus on aivan liian pieni. Missä yksikössä irrotustyön pitää olla näillä h:n ja c:n arvoilla? |

### fy8-1-L2-03

Kaukoultraviolettilamppu lähettää säteilyä, jonka aallonpituus on $222\,\text{nm}$. … Kuinka suuri on irtoavien elektronien suurin liike-energia? Anna vastaus elektronivoltteina.

**Oikea vastaus: 1,91 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 5,586 | irrotustyö unohtuu | Tämä on fotonin energia. Kaikki se ei muutu elektronin liike-energiaksi: mitä pitää vielä ottaa huomioon? | This is the photon energy. Not all of it becomes kinetic energy: what else must you take into account? | Tämä on fotonin energia. Kaikki ei muutu liike-energiaksi. Mitä pitää vielä ottaa huomioon? |
| 9,266 | `hf + W` | Irrotustyö kuluu elektronin irrottamiseen. Lisääkö vai vähentääkö se energiaa, joka jää liikkeeseen? | The work function is spent on freeing the electron. Does it add to or subtract from the energy left for motion? | Irrotustyö kuluu irrottamiseen. Lisätäänkö se vai vähennetäänkö? |

### fy8-1-L2-04

Tuntematonta metallia valaistaan ultraviolettisäteilyllä, jonka aallonpituus on $300\,\text{nm}$. … Kuinka suuri on metallin irrotustyö? Anna vastaus elektronivoltteina.

**Oikea vastaus: 2,28 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 4,133 | W = hf | Tämä on fotonin energia. Elektroneilla on lisäksi liike-energiaa: mitä se kertoo irrotustyöstä? | This is the photon energy. The electrons also have kinetic energy: what does that tell you about the work function? | Tämä on fotonin energia. Elektronit myös liikkuvat. Mitä se kertoo irrotustyöstä? |
| 5,983 | `hf + E_k` | Lisäsit liike-energian fotonin energiaan. Kirjoita valosähköinen yhtälö ja ratkaise siitä irrotustyö. | You added the kinetic energy. Write the photoelectric equation and solve it for the work function. | Lisäsit liike-energian. Kirjoita valosähköinen yhtälö ja ratkaise siitä irrotustyö. |

### fy8-1-L2-08

Kuvassa on kahden metallin A ja B irtoavien elektronien suurin liike-energia valon taajuuden funktiona. Metallia A valaistaan valolla, jonka taajuus on $12 \cdot 10^{14}\,\text{Hz}$. Lue kuvaajasta, kuinka suuri on irtoavien elektronien suurin liike-energia $E_\text{k,max}$. Anna vastaus elektronivoltteina.

**Oikea vastaus: 2,66 eV** (toleranssi 0,05)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 2,063 | B:n suora | Luit väärää suoraa. Kumman metallin elektronien energiaa kysyttiin? | You read the wrong line. Which metal does the question ask about? | Luit väärän suoran. Kumpaa metallia kysyttiin? |

### fy8-1-L2-09

Kuvassa on kahden metallin A ja B irtoavien elektronien suurin liike-energia valon taajuuden funktiona. Käytä valon nopeutta $c = 2{,}998 \cdot 10^8\,\text{m/s}$. Lue kuvaajasta metallin B rajataajuus $f_0$ ja laske sitä vastaava raja-aallonpituus $\lambda_0$. Anna vastaus nanometreinä.

**Oikea vastaus: 428 nm** (toleranssi 0,04)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 539,1 | A:n rajataajuus | Tarkista, kumman suoran rajataajuuden luit kuvasta. | Check which line you took the threshold frequency from. | Tarkista, kumman suoran rajataajuuden luit. |

### fy8-1-L3-01

Natriumpintaa, jonka irrotustyö on $2{,}28\,\text{eV}$, valaistaan ultraviolettisäteilyllä, jonka aallonpituus on $350\,\text{nm}$. … Kuinka suuri on nopeimpien irtoavien elektronien vauhti? Anna vastaus yksikössä $\text{m/s}$.

**Oikea vastaus: 6,66 · 10⁵ m/s** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1,116 · 10⁶ | irrotustyö unohtuu | Käytit elektronin liike-energiana fotonin koko energiaa. Mikä osa fotonin energiasta jää elektronin liikkeeseen? | You used the whole photon energy as kinetic energy. Which part of it is left for the motion? | Käytit koko fotonin energiaa. Mikä osa siitä jää liikkeeseen? |
| 1,665 · 10¹⁵ | E_k eV:ina | Liike-energian kaavassa massa on kilogrammoina. Missä yksikössä energian pitää silloin olla? | The mass in the kinetic energy formula is in kilograms. Which unit must the energy then have? | Massa on kilogrammoina. Missä yksikössä energian pitää olla? |
| 4,442 · 10¹¹ | neliöjuuri puuttuu | Tämä on nopeuden neliö. Mikä vaihe puuttuu? | This is the speed squared. Which step is missing? | Tämä on nopeus toiseen. Mikä vaihe puuttuu? |

### fy8-1-L3-02

Natriumpintaa, jonka irrotustyö on $2{,}28\,\text{eV}$, valaistaan hyvin himmeällä sinisellä valolla, jonka intensiteetti on $1{,}0 \cdot 10^{-6}\,\text{W/m}^2$. … Kuinka kauan elektronin pitäisi kerätä energiaa, ennen kuin se on saanut irrotustyön verran? Anna vastaus vuorokausina.

**Oikea vastaus: 420 vrk** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 3,653 · 10⁷ | aika sekunteina | Tämä on aika sekunteina. Missä yksikössä vastaus pyydetään? | This is the time in seconds. Which unit does the task ask for? | Tämä on aika sekunteina. Missä yksikössä vastaus pitää antaa? |
| 10150 | aika tunteina | Tämä on aika tunteina. Missä yksikössä vastaus pyydetään? | This is the time in hours. Which unit does the task ask for? | Tämä on aika tunteina. Missä yksikössä vastaus pitää antaa? |

## fy8-2

### fy8-2-L1-02

Kaasun atomin kahden energiatilan erotus on $2{,}86\,\text{eV}$. Mikä on sen fotonin aallonpituus, jonka atomi lähettää siirtyessään ylemmästä tilasta alempaan? Anna vastaus nanometreinä.

**Oikea vastaus: 434 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 6,946 · 10⁻¹⁷ | E eV:ina | Tulos on järjettömän pieni. Missä yksikössä energian pitää olla, kun sijoitat h:n ja c:n? | The result is absurdly small. Which unit must the energy have when you use h and c? | Tulos on aivan liian pieni. Missä yksikössä energian pitää olla? |

### fy8-2-L2-01

Vetyatomi siirtyy tilasta $n = 4$, jonka energia on $-0{,}85\,\text{eV}$, tilaan $n = 2$, jonka energia on $-3{,}40\,\text{eV}$. Mikä on syntyvän fotonin aallonpituus? Anna vastaus nanometreinä.

**Oikea vastaus: 486 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1459 | vain E₄ | Käytit vain yhden tilan energiaa. Fotonin energia syntyy kahden tilan välisestä siirtymästä. | You used the energy of one state only. The photon comes from a transition between two states. | Käytit vain yhtä energiaa. Fotoni syntyy, kun atomi siirtyy tilasta toiseen. |
| 364,7 | vain E₂ | Käytit vain lopputilan energiaa. Mikä on kahden tilan energioiden ero? | You used only the energy of the final state. What is the difference between the two energies? | Käytit vain lopputilan energiaa. Mikä on tilojen energioiden ero? |
| 291,8 | energiat yhteen | Laskit energiat yhteen. Tarkista etumerkit, kun lasket tilojen energioiden eron. | You added the energies. Check the signs when you take the difference of the two states. | Laskit energiat yhteen. Tarkista etumerkit, kun lasket eron. |

### fy8-2-L2-02

Malliatomilla on kolme energiatilaa: perustila $0$ sekä viritystilat $1{,}85\,\text{eV}$ ja $4{,}00\,\text{eV}$. Kuuma kaasu, jossa on tällaisia atomeja, lähettää kolmea eri viivaa. Mikä on viivoista pisimmän aallonpituus? Anna vastaus nanometreinä.

**Oikea vastaus: 670 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 310 | suurin energiaero | Tämä on lyhimmän aallonpituuden viiva. Miten fotonin energia ja aallonpituus riippuvat toisistaan? | This is the line with the shortest wavelength. How are photon energy and wavelength related? | Tämä on lyhin aallonpituus. Miten energia ja aallonpituus liittyvät? |
| 576,7 | keskimmäinen ero | Tämä viiva ei ole pisin. Käy läpi kaikki kolme siirtymää ja vertaa niiden energioita. | This is not the longest one. Go through all three transitions and compare their energies. | Tämä ei ole pisin aallonpituus. Tutki kaikki kolme siirtymää ja vertaa energioita. |

### fy8-2-L3-01

Vedyn näkyvät spektriviivat syntyvät, kun atomi siirtyy ylemmältä tasolta tasolle $n = 2$, jonka energia on $-3{,}40\,\text{eV}$. … Mikä on tämän sarjan lyhin mahdollinen aallonpituus? Anna vastaus nanometreinä.

**Oikea vastaus: 365 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 91,18 | ionisaatio n = 1 | Tämä sarja päättyy tasolle n = 2, ei perustilaan. | This series ends on the level n = 2, not on the ground state. | Tämän sarjan siirtymät päättyvät tasolle n = 2, ei perustilaan. |
| 656,1 | n = 3 → 2 | Tämä on sarjan pisin aallonpituus. Mistä siirtymästä tulee suurin energia? | This is the longest wavelength of the series. Which transition gives the largest energy? | Tämä on sarjan pisin aallonpituus. Missä siirtymässä energia on suurin? |

## fy8-3

### fy8-3-L1-02

Vetyatomin energiatasot ovat $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$. Vetyatomin elektroni siirtyy tasolta $n = 4$ perustilaan $n = 1$. Kuinka suuri on syntyvän fotonin energia elektronivoltteina?

**Oikea vastaus: 12,8 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 10,2 | n² unohtuu | Tarkista, miten energia riippuu tason numerosta n: katso kaavan nimittäjää. | Check how the energy depends on the level number n: look at the denominator of the formula. | Tarkista kaavan nimittäjä. Miten energia riippuu numerosta n? |
| 14,45 | energiat yhteen | Laskit tasojen energiat yhteen. Fotonin energia on tasojen ero: tarkista etumerkit. | You added the level energies. The photon energy is the difference of the levels: check the signs. | Laskit energiat yhteen. Fotonin energia on tasojen ero. Tarkista etumerkit. |

### fy8-3-L1-04

Vetyatomin energiatasot ovat $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$. Vetyatomi on viritystilassa $n = 3$. Kuinka paljon energiaa tarvitaan elektronin irrottamiseen atomista tästä tilasta? Anna vastaus elektronivoltteina.

**Oikea vastaus: 1,51 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 13,6 | perustilasta | Tämä on ionisoimiseen tarvittava energia perustilasta. Millä tasolla elektroni nyt on? | This is the ionisation energy from the ground state. Which level is the electron on now? | Tämä on energia perustilasta. Millä tasolla elektroni nyt on? |
| 12,09 | siirtymä 3 → 1 | Laskit siirtymän perustilaan. Mille energialle elektroni päätyy, kun se irtoaa atomista? | You calculated the drop to the ground state. What energy does the electron reach when it leaves the atom? | Laskit siirtymän perustilaan. Mikä energia on juuri irronneella elektronilla? |
| 4,533 | n:ää ei neliöity | Tarkista, miten tason energia riippuu numerosta n. | Check how the level energy depends on the number n. | Tarkista, miten energia riippuu numerosta n. |

### fy8-3-L1-05

Vetyatomin siirtymässä syntyvän fotonin energia on $1{,}89\,\text{eV}$. Mikä on fotonin taajuus? Anna vastaus terahertseinä ($1\,\text{THz} = 10^{12}\,\text{Hz}$; $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$).

**Oikea vastaus: 457 THz** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 2,852 · 10²¹ | E eV:ina | Planckin vakio on jouleina. Missä yksikössä energian pitää olla ennen jakolaskua? | The Planck constant is in joules. Which unit must the energy have before you divide? | Planckin vakiossa on joule. Missä yksikössä energian pitää olla? |

### fy8-3-L1-07

Vetyatomin siirtymät, jotka päättyvät perustilaan $n = 1$, muodostavat Lymanin sarjan. … 

**Oikea vastaus: 122 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 91,18 | sarjan raja | Tämä on sarjan lyhin aallonpituus. Pienimmästä energiaerosta tulee pisin aallonpituus: mikä siirtymä se on? | This is the shortest wavelength of the series. The smallest energy gap gives the longest wavelength: which transition is it? | Tämä on sarjan lyhin aallonpituus. Pienin energiaero antaa pisimmän. Mikä siirtymä se on? |

### fy8-3-L2-01

Vetyatomin energiatasot ovat $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$. … 

**Oikea vastaus: 434 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 303,9 | n² unohtuu | Tarkista, miten tason energia riippuu numerosta n. | Check how the level energy depends on the number n. | Tarkista, miten energia riippuu numerosta n. |

### fy8-3-L2-03

Kuvassa on kuvitteellisen atomin energiatasokaavio. … 

**Oikea vastaus: 620 nm** (toleranssi 0,03)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 248 | E₃ → E₁ | Tarkista kuvasta, mille tasolle elektroni päätyy. | Check in the diagram which level the electron ends on. | Katso kuvasta, mille tasolle elektroni siirtyy. |
| 1240 | E₄ → E₃ | Tarkista kuvasta, miltä tasolta siirtymä lähtee ja mille se päätyy. | Check in the diagram where the transition starts and where it ends. | Katso kuvasta, mistä tasolta siirtymä alkaa ja mille se menee. |

### fy8-3-L2-04

Perustilassa olevaan vetyatomiin osuu ultraviolettifotoni, jonka aallonpituus on $80{,}0\,\text{nm}$. … Kuinka suuri on irronneen elektronin liike-energia elektronivoltteina ($h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$, $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$)?

**Oikea vastaus: 1,9 eV** (toleranssi 0,03)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 15,5 | ionisaatio unohtuu | Tämä on fotonin energia. Mitä siitä kuluu atomin ionisoimiseen ennen kuin elektroni saa liike-energiaa? | This is the photon energy. How much of it is used to ionise the atom before the electron gets kinetic energy? | Tämä on fotonin energia. Paljonko siitä kuluu atomin ionisointiin? |
| 29,1 | energiat yhteen | Ionisoiminen kuluttaa energiaa. Lisääkö vai vähentääkö se elektronin liike-energiaa? | Ionisation uses up energy. Does it add to or reduce the electron’s kinetic energy? | Ionisointi kuluttaa energiaa. Lisätäänkö vai vähennetäänkö se? |

### fy8-3-L3-02

Heliumionissa $\text{He}^+$ on vain yksi elektroni, kuten vetyatomissa, mutta ytimessä on kaksi protonia. … 

**Oikea vastaus: 469 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1876 | vedyn 13,6 eV | Käytit vetyatomin tasoja. Mitkä ovat heliumionin tasot? | You used the hydrogen levels. What are the levels of the helium ion? | Käytit vedyn tasoja. Mitkä ovat heliumionin tasot? |
| 273,5 | n² unohtuu | Tarkista, miten tason energia riippuu numerosta n. | Check how the level energy depends on the number n. | Tarkista, miten energia riippuu numerosta n. |

### fy8-3-L3-03

Vetyatomin energiatasot ovat $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$. … Riittääkö fotonin energia ionisoimaan tämän atomin? Jos riittää, kuinka suuri on irronneen elektronin liike-energia elektronivoltteina?

**Oikea vastaus: 6,8 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 10,2 | ionisaatio n = 2 unohtuu | Tämä on fotonin energia. Toisen atomin elektroni on sidottu: mitä irrottaminen maksaa? | This is the photon energy. The other atom’s electron is bound: what does freeing it cost? | Tämä on fotonin energia. Toisen atomin elektroni pitää ensin irrottaa. Paljonko siihen kuluu? |

## fy8-4

### fy8-4-L2-01

Röntgenfotoni, jonka aallonpituus on $0{,}0711\,\text{nm}$, siroaa grafiitin lähes vapaasta elektronista. Sironneen fotonin aallonpituus on $0{,}0735\,\text{nm}$. Kuinka suuren liike-energian elektroni saa? Anna vastaus elektronivoltteina.

**Oikea vastaus: 569,5 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 5,167 · 10⁵ | hc/Δλ | Laskit aallonpituuksien erotuksen energiaksi. Vertaa fotonin energiaa ennen ja jälkeen sironnan. | You turned the difference of the wavelengths into an energy. Compare the photon energy before and after scattering. | Laskit aallonpituuksien erosta energian. Vertaa fotonin energiaa ennen ja jälkeen. |
| 16870 | sironneen fotonin energia | Tämä on sironneen fotonin energia. Mistä elektroni saa energiansa? | This is the energy of the scattered photon. Where does the electron get its energy? | Tämä on sironneen fotonin energia. Mistä elektroni saa energiaa? |

### fy8-4-L2-03

Valokuidussa kulkevan infrapunavalon aallonpituus on $1550\,\text{nm}$. Fotoni osuu peiliin kohtisuorasti ja heijastuu suoraan takaisin. Kuinka suuren liikemäärän peili saa yhdestä fotonista? Anna vastaus yksikössä $10^{-28}\,\text{kg}\cdot\text{m/s}$.

**Oikea vastaus: 8,55 10⁻²⁸ kg·m/s** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 4,275 | takaisin heijastuminen unohtuu | Fotoni ei pysähdy peiliin vaan kimpoaa takaisin. Paljonko sen liikemäärä muuttuu? | The photon does not stop at the mirror, it bounces back. How much does its momentum change? | Fotoni kimpoaa takaisin. Paljonko sen liikemäärä muuttuu? |

### fy8-4-L3-03

Levossa oleva vetyatomi siirtyy energiatasolta $n = 3$ tasolle $n = 2$ ja lähettää fotonin. … Kuinka suuri on atomin nopeus fotonin lähdön jälkeen? Anna vastaus metreinä sekunnissa.

**Oikea vastaus: 0,604 m/s** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 3,775 · 10¹⁸ | eV muuntamatta | Liikemäärää laskettaessa energian pitää olla jouleina. Tarkista yksikkö. | The energy must be in joules when you calculate the momentum. Check the unit. | Energian pitää olla jouleina. Tarkista yksikkö. |

### fy8-4-L3-04

Kaksoisrakokokeessa käytetään vihreää laseria, jonka aallonpituus on $532\,\text{nm}$. … d) Kuinka pitkä on peräkkäisten fotonien keskimääräinen etäisyys? Anna c)-kohdan tulos vastauslaatikkoon sekunteina.

**Oikea vastaus: 15,6 s** (toleranssi 0,03)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1,245 | häviöt unohtuvat | Kaikki rakoihin tulevat fotonit eivät näy osumina. Mitä tapahtuu matkalla ja ilmaisimessa? | Not every photon that reaches the slits is counted. What happens on the way and in the detector? | Kaikki fotonit eivät näy osumina. Mitä matkalla ja ilmaisimessa tapahtuu? |
| 6,223 | vain 20 % | Huomioit rakojen läpäisyn. Mitä ilmaisin itse tekee fotoneille? | You allowed for the slits. What does the detector itself do to the photons? | Otit raot huomioon. Entä ilmaisin? |
| 3,112 | vain 40 % | Huomioit ilmaisimen. Kulkevatko kaikki fotonit rakojen läpi? | You allowed for the detector. Do all the photons get through the slits? | Otit ilmaisimen huomioon. Pääsevätkö kaikki fotonit rakojen läpi? |

## fy8-5

### fy8-5-L1-05

Vetyatomin elektroni on kuorella $n = 5$. Kuinka suuri on sen energia elektronivoltteina?

**Oikea vastaus: -0,544 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| -2,72 | n² unohtuu | Tarkista, miten energia riippuu kuoren numerosta n. | Check how the energy depends on the shell number n. | Tarkista, miten energia riippuu numerosta n. |

### fy8-5-L2-04

Vetyatomin elektroni on kuorella $n = 2$. Mikä on suurin aallonpituus, jolla fotoni voi vielä irrottaa elektronin atomista? Anna vastaus nanometreinä.

**Oikea vastaus: 365 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 91,18 | ionisaatio n = 1 | Tarkista, millä kuorella elektroni on. Perustilan ionisaatioenergia ei kelpaa tähän. | Check which shell the electron is on. The ground-state ionisation energy does not apply here. | Tarkista, millä kuorella elektroni on. Perustilan energia ei käy tähän. |

## fy8-6

### fy8-6-L1-01

Oranssin LEDin kynnysjännite on $1{,}95\,\text{V}$. Alkeisvaraus on $e = 1{,}602 \cdot 10^{-19}\,\text{C}$. Kuinka suuren energian elektroni saa jännitelähteeltä, kun se kulkee tämän jännitteen yli? Anna vastaus jouleina.

**Oikea vastaus: 3,12 · 10⁻¹⁹ J** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1,95 | U eV:ina | Tämä on energia elektronivoltteina. Missä yksikössä vastaus pyydetään? | This is the energy in electronvolts. Which unit does the task ask for? | Tämä on energia elektronivoltteina. Missä yksikössä vastaus pitää antaa? |

### fy8-6-L1-04

Galliumarsenidin energia-aukko on $1{,}42\,\text{eV}$. … Mikä on LEDin valon aallonpituus? Anna vastaus nanometreinä.

**Oikea vastaus: 873 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1,399 · 10⁻¹⁶ | eV muuntamatta | Tulos on järjettömän pieni. Missä yksikössä energia-aukon pitää olla, kun käytät h:ta ja c:tä? | The result is absurdly small. Which unit must the band gap have when you use h and c? | Tulos on aivan liian pieni. Missä yksikössä energian pitää olla? |

### fy8-6-L1-05

Opiskelija sovitti LEDien kynnysjännitteisiin taajuuden funktiona suoran, jonka kulmakerroin on $k = 4{,}10 \cdot 10^{-15}\,\text{V}\,\text{s}$. Alkeisvaraus on $e = 1{,}602 \cdot 10^{-19}\,\text{C}$. Minkä arvon opiskelija sai Planckin vakiolle? Anna vastaus yksikössä $\text{J}\,\text{s}$.

**Oikea vastaus: 6,57 · 10⁻³⁴ J s** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 25590 | `k/e` | Tarkista kaavasta, kerrotaanko vai jaetaanko alkeisvarauksella. Yksiköt paljastavat virheen. | Check in the formula whether you multiply or divide by the elementary charge. The units show the mistake. | Kerrotaanko vai jaetaanko alkeisvarauksella? Tarkista yksiköistä. |

### fy8-6-L2-04

Valkoisessa LEDissä on sininen LED, jonka fotonien aallonpituus on $450\,\text{nm}$. … Kuinka paljon energiaa loisteaineeseen jää sisäenergiaksi yhtä fotonia kohti? Anna vastaus elektronivoltteina.

**Oikea vastaus: 0,541 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 11,27 | hc/Δλ | Laskit aallonpituuksien erotuksen energiaksi. Vertaa kahden fotonin energioita. | You turned the wavelength difference into an energy. Compare the energies of the two photons. | Laskit aallonpituuksien erosta energian. Vertaa kahden fotonin energioita. |

### fy8-6-L3-03

Ultravioletti-LEDiä, jonka aallonpituus on $365\,\text{nm}$, käytetään fluoresoivien merkintöjen tarkistamiseen. … Kuinka monta prosenttia LEDin läpi kulkevista elektroneista synnyttää fotonin, joka pääsee ulos LEDistä?

**Oikea vastaus: 22,1 %** (toleranssi 0,03)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 75 | P/I ilman fotonin energiaa | Vertasit tehoa virtaan. Kuinka monta fotonia ja kuinka monta elektronia kulkee sekunnissa? | You compared power with current. How many photons and how many electrons pass each second? | Vertasit tehoa virtaan. Laske fotonien ja elektronien määrä sekunnissa. |

## fy8-7

### fy8-7-L2-01

Neodyymilaseria pumpataan laserdiodilla, jonka valon aallonpituus on $808\,\text{nm}$, ja laser lähettää valoa aallonpituudella $1064\,\text{nm}$. Jokainen pumppausfotoni tuottaa enintään yhden laserfotonin. Kuinka monta prosenttia pumppausfotonin energiasta voi enintään päätyä laserfotonin energiaksi?

**Oikea vastaus: 75,9 %** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 131,7 | suhde väärin päin | Voiko laserfotonilla olla enemmän energiaa kuin sen tuottaneella pumppausfotonilla? Tarkista, miten energia riippuu aallonpituudesta. | Can the laser photon carry more energy than the pump photon that made it? Check how energy depends on wavelength. | Voiko laserfotonilla olla enemmän energiaa kuin pumppausfotonilla? Miten energia riippuu aallonpituudesta? |
| 24,06 | häviöosuus | Tämä on se osa, joka hukkaantuu. Kumpaa osuutta kysyttiin? | This is the part that is lost. Which share does the question ask for? | Tämä on hukkaan menevä osa. Kumpaa osaa kysyttiin? |

### fy8-7-L2-02

Punaisen laserosoittimen aallonpituus on $650\,\text{nm}$ ja violetin $405\,\text{nm}$. Molempien teho on $5{,}0\,\text{mW}$. Kuinka monta kertaa enemmän fotoneja punainen laserosoitin lähettää sekunnissa kuin violetti?

**Oikea vastaus: 1,6 ** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 0,6231 | suhde väärin päin | Vertaa yhden fotonin energioita: kumpi laser tarvitsee samaan tehoon enemmän fotoneja? | Compare the energies of single photons: which laser needs more photons for the same power? | Vertaa fotonien energioita. Kumpi laser tarvitsee enemmän fotoneja? |

### fy8-7-L2-03

Lisätietotehtävä. … 

**Oikea vastaus: 528 nm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 751,5 | energia vähennetty | Pienemmän pisteen fotonien energia on suurempi. Tarkista, lisäsitkö vai vähensitkö. | The photons of the smaller dot have more energy. Check whether you added or subtracted. | Pienen pisteen fotoneilla on enemmän energiaa. Lisäsitkö vai vähensitkö? |

### fy8-7-L3-01

Rubiinilaserin sauvassa on $1{,}0 \cdot 10^{19}$ kromi-ionia, ja lasersiirtymä päättyy perustilaan. … Anna vastaus jouleina ($h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$).

**Oikea vastaus: 1,8 J** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 3,612 | kaikki ionit viritetään | Populaatioinversio ei vaadi, että kaikki ionit viritetään. Kuinka suuri osa riittää? | A population inversion does not need every ion excited. What share is enough? | Kaikkia ioneja ei tarvitse virittää. Kuinka suuri osa riittää? |

### fy8-7-L3-02

Vihreässä laserosoittimessa infrapunalaserdiodin valo ($808\,\text{nm}$, teho $1{,}0\,\text{W}$) pumppaa kidettä, joka lähettää laservaloa aallonpituudella $1064\,\text{nm}$. … Kuinka monta vihreää fotonia laserosoitin voi enintään lähettää sekunnissa, kun jokainen pumppausfotoni tuottaa enintään yhden $1064\,\text{nm}$:n fotonin ($h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$)?

**Oikea vastaus: 2,03 · 10¹⁸ kpl** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 4,068 · 10¹⁸ | ei puolitusta | Toinen kide yhdistää kaksi fotonia yhdeksi. Paljonko vihreitä fotoneja silloin syntyy? | The second crystal combines two photons into one. How many green photons does that give? | Toinen kide tekee kahdesta fotonista yhden. Paljonko vihreitä fotoneja syntyy? |
| 2,678 · 10¹⁸ | `P/E_532` | Pumppausteho ei ole vihreän laservalon teho. Seuraa fotonien määrää vaihe vaiheelta. | The pump power is not the power of the green light. Follow the number of photons step by step. | Pumppausteho ei ole vihreän valon teho. Laske fotonit vaihe vaiheelta. |

### fy8-7-L3-04

Kuitulaseria pumpataan laserdiodeilla, joiden valon aallonpituus on $976\,\text{nm}$ ja yhteenlaskettu teho $20{,}0\,\text{W}$. … Anna b)-kohdan tulos vastauslaatikkoon.

**Oikea vastaus: 82,2 %** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 75 | energiahyötysuhde | Tämä on tehojen suhde. Kvanttihyötysuhde vertaa fotonien lukumääriä. | This is the ratio of the powers. Quantum efficiency compares numbers of photons. | Tämä on tehojen suhde. Kvanttihyötysuhde vertaa fotonien määriä. |

## fy8-8

### fy8-8-L2-01

Nikkeli-60-ytimen kaksi viritystilaa ovat $2505{,}8\,\text{keV}$ ja $1332{,}5\,\text{keV}$ perustilan yläpuolella. … 

**Oikea vastaus: 1,06 pm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 0,4949 | ylemmän tason energia | Fotonin energia ei ole ylemmän tason energia. Mille tasolle ydin siirtyy? | The photon energy is not the energy of the upper level. Which level does the nucleus go to? | Fotonin energia ei ole ylemmän tason energia. Mille tasolle ydin siirtyy? |
| 0,9306 | alemman tason energia | Fotonin energia syntyy kahden tason erosta, ei yhdestä tasosta. | The photon energy comes from the difference of two levels, not from one level. | Fotonin energia on kahden tason ero, ei yhden tason energia. |

## fy8-9

### fy8-9-L1-01

Isotooppikuvausta varten valmistetun teknetium-$99\text{m}$-valmisteen aktiivisuus on $740\,\text{MBq}$. Teknetium-$99\text{m}$:n puoliintumisaika on $6{,}01\,\text{h}$. Kuinka suuri valmisteen aktiivisuus on $18{,}0\,\text{h}$ myöhemmin? Anna vastaus megabecquereleinä.

**Oikea vastaus: 92,8 MBq** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 247,1 | jako puoliintumisaikojen määrällä | Aktiivisuus ei pienene tasaisesti. Mitä sille tapahtuu jokaisen puoliintumisajan aikana? | The activity does not fall evenly. What happens to it during each half-life? | Aktiivisuus ei vähene tasaisesti. Mitä sille tapahtuu yhden puoliintumisajan aikana? |
| 37,03 | e^(−t/T½) | Tarkista hajoamislaki: hajoamisvakio ei ole sama kuin 1 jaettuna puoliintumisajalla. | Check the decay law: the decay constant is not 1 divided by the half-life. | Tarkista hajoamislaki. Hajoamisvakio ei ole 1 jaettuna puoliintumisajalla. |

### fy8-9-L1-02

Radonia sisältävä ilmanäyte suljetaan tiiviiseen astiaan. Radon-222:n puoliintumisaika on $3{,}82\,\text{d}$. Kuinka monta prosenttia radonytimistä on hajoamatta $10{,}0\,\text{d}$:n kuluttua? Oletetaan, ettei astiaan synny uutta radonia.

**Oikea vastaus: 16,3 %** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 83,71 | hajonnut osuus | Tämä on hajonneiden ytimien osuus. Kumpia kysyttiin? | This is the share of nuclei that have decayed. Which share does the question ask for? | Tämä on hajonneiden osuus. Kumpaa osaa kysyttiin? |

### fy8-9-L1-03

Cesium-137:n puoliintumisaika on $30{,}1\,\text{a}$. Mikä on sen hajoamisvakio? Anna vastaus yksikössä $\tfrac{1}{\text{a}}$.

**Oikea vastaus: 0,023 1/a** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 0,03322 | `1/T½` | Hajoamisvakion ja puoliintumisajan välillä on kerroin. Johda se: mitä hajoamislaista saadaan, kun aktiivisuus on puolittunut? | There is a factor between the decay constant and the half-life. Derive it: what does the decay law give when the activity has halved? | Vakion ja puoliintumisajan välillä on kerroin. Mitä hajoamislaki antaa, kun aktiivisuus on puolet? |

### fy8-9-L1-05

Näytteen aktiivisuus pienenee $48{,}0\,\text{h}$:ssa arvosta $800\,\text{kBq}$ arvoon $200\,\text{kBq}$. Mikä on näytteen isotoopin puoliintumisaika? Anna vastaus tunteina.

**Oikea vastaus: 24,0 h** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 48 | koko aika | Kuinka monta kertaa aktiivisuus puolittuu tässä ajassa? | How many times does the activity halve in this time? | Kuinka monta kertaa aktiivisuus puolittuu tänä aikana? |
| 12 | jako suhteella | Aktiivisuus pieneni neljäsosaan. Montako puolittumista se on? | The activity fell to a quarter. How many halvings is that? | Aktiivisuus pieneni neljäsosaan. Montako puolittumista se on? |

### fy8-9-L1-08

Koboltti-60-säteilylähteen aktiivisuus on alussa $A_0$. Koboltti-60:n puoliintumisaika on $5{,}27\,\text{a}$. Kuinka kauan kuluu siihen, että lähteen aktiivisuus on pienentynyt $10{,}0\,\%$:iin alkuarvostaan? Anna vastaus vuosina.

**Oikea vastaus: 17,5 a** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 0,8011 | t 90 %:iin | Lopuksi jäljellä on 10 %, ei 90 %. Tarkista, kumman sijoitit. | What remains at the end is 10 %, not 90 %. Check which one you substituted. | Lopussa jäljellä on 10 %, ei 90 %. Kumman sijoitit? |

### fy8-9-L2-01

Jodi-131:n puoliintumisaika on $8{,}02\,\text{d}$. Mikä on sen hajoamisvakio yksikössä $\tfrac{1}{\text{s}}$? Anna vastaus yksikössä $10^{-6}\,\tfrac{1}{\text{s}}$.

**Oikea vastaus: 1,0 10⁻⁶ 1/s** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 86430 | vrk muuntamatta | Vastauksen yksikkö on 1/s. Missä yksikössä puoliintumisajan pitää silloin olla? | The answer is in 1/s. Which unit must the half-life then have? | Vastaus on yksikössä 1/s. Missä yksikössä puoliintumisajan pitää olla? |
| 0,08643 | vakio yksikössä 1/d sellaisenaan | Vastauksen yksikkö on 1/s. Missä yksikössä puoliintumisajan pitää silloin olla? | The answer is in 1/s. Which unit must the half-life then have? | Vastaus on yksikössä 1/s. Missä yksikössä puoliintumisajan pitää olla? |

### fy8-9-L2-02

Vanhan savuilmaisimen säteilylähteessä on amerikium-241:tä, ja lähteen aktiivisuus on $37\,\text{kBq}$. Amerikium-241:n puoliintumisaika on $433\,\text{a}$. Kuinka monta amerikiumydintä lähteessä on? Käytä $1\,\text{a} = 365{,}25\,\text{d}$. Anna vastaus yksikössä $10^{14}$.

**Oikea vastaus: 7,3 · 10¹⁴** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 2,311 · 10⁻⁷ | a muuntamatta | Becquerel on hajoamisia sekunnissa. Missä yksikössä puoliintumisajan pitää olla? | A becquerel is one decay per second. Which unit must the half-life have? | Becquerel on hajoamisia sekunnissa. Missä yksikössä puoliintumisajan pitää olla? |
| 5,056 | ln 2 puuttuu | Hajoamisvakio ei ole 1 jaettuna puoliintumisajalla. Mikä kerroin puuttuu? | The decay constant is not 1 divided by the half-life. Which factor is missing? | Hajoamisvakio ei ole 1 jaettuna puoliintumisajalla. Mikä kerroin puuttuu? |

### fy8-9-L2-03

PET-kuvauksessa käytettävää fluori-18-valmistetta, jonka aktiivisuus on $2{,}00\,\text{GBq}$, kuljetetaan tuotantolaitokselta sairaalaan. Matka kestää $2\,\text{h}\ 30\,\text{min}$. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Mikä on valmisteen aktiivisuus sen saapuessa? Anna vastaus megabecquereleinä.

**Oikea vastaus: 777 MBq** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1969 | t tunteina, T½ minuutteina | Matka-ajan ja puoliintumisajan pitää olla samassa yksikössä. | The travel time and the half-life must be in the same unit. | Matka-ajan ja puoliintumisajan pitää olla samassa yksikössä. |
| 838,3 | 2 h 30 min = 2,30 h | Tarkista, miten muunsit matka-ajan: tunnissa on 60 minuuttia, ei sata. | Check how you converted the travel time: an hour has 60 minutes, not a hundred. | Tarkista ajan muunnos. Tunnissa on 60 minuuttia, ei sata. |

### fy8-9-L2-06

Radioaktiivisen näytteen pulssimääriä mitattiin $30\,\text{s}$:n välein $10\,\text{s}$:n jaksoissa (esimerkkiaineisto). … Vastauslaatikkoon tulee kohdan a) tulos sekunteina.

**Oikea vastaus: 60 s** (toleranssi 0,05)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 70 | tausta vähentämättä | Taustasäteily on mukana lukemissa. Mitä sille pitää tehdä ennen puolittumisen etsimistä? | The background is included in the readings. What must you do with it before looking for the halving? | Lukemissa on mukana taustasäteily. Mitä sille pitää tehdä ensin? |

### fy8-9-L3-01

Elävässä kasvissa hiili-14:n osuus hiilestä pysyy vakiona, koska kasvi ottaa ilmasta jatkuvasti uutta hiiltä. … Kuinka kauan sitten puu kuoli? Anna vastaus vuosina.

**Oikea vastaus: 7960 a** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 3931 | hajonnut 62 % | Tarkista, sijoititko jäljellä olevan vai hajonneen osuuden. | Check whether you substituted the share that remains or the share that has decayed. | Sijoititko jäljellä olevan vai hajonneen osan? |
| 3534 | lineaarinen | Hajoaminen ei etene tasaisesti ajan suhteen. Käytä hajoamislakia. | Decay does not progress evenly in time. Use the decay law. | Hajoaminen ei etene tasaisesti. Käytä hajoamislakia. |

### fy8-9-L3-02

Säteilymittari näyttää radioaktiivisen näytteen lähellä alussa $820$ pulssia minuutissa ja $10{,}0\,\text{min}$ myöhemmin $230$ pulssia minuutissa. Kun näyte viedään pois, mittari näyttää taustasäteilyä $30$ pulssia minuutissa. Mikä on näytteen isotoopin puoliintumisaika? Anna vastaus minuutteina.

**Oikea vastaus: 5,05 min** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 5,453 | tausta vähentämättä | Mittari laskee myös taustaa. Mikä osa lukemista on näytteen omaa säteilyä? | The meter counts the background too. Which part of the readings comes from the sample? | Mittari laskee myös taustaa. Mikä osa lukemasta on näytteestä? |

## fy8-10

### fy8-10-L1-03

Uraani-238-ytimen ${}^{238}_{92}\text{U}$ sidosenergia on $1801{,}7\,\text{MeV}$. Kuinka suuri on sen sidosenergia nukleonia kohti? Anna vastaus megaelektronivoltteina.

**Oikea vastaus: 7,57 MeV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 19,58 | jako protoniluvulla | Nukleoneja ovat sekä protonit että neutronit. Kuinka monta niitä on yhteensä? | Both protons and neutrons are nucleons. How many are there in total? | Nukleoneja ovat protonit ja neutronit. Montako niitä on yhteensä? |
| 12,34 | jako neutroniluvulla | Jako tehdään kaikkien nukleonien määrällä, ei vain neutronien. | Divide by the number of all nucleons, not only the neutrons. | Jaa kaikkien nukleonien määrällä, ei vain neutronien. |

### fy8-10-L2-01

Rauta-56-atomin ${}^{56}_{26}\text{Fe}$ massa on $55{,}934936\,\text{u}$. … Kuinka suuri on rauta-56-ytimen sidosenergia nukleonia kohti? Anna vastaus megaelektronivoltteina.

**Oikea vastaus: 8,79 MeV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 492,3 | ei jaettu | Tämä on koko ytimen sidosenergia. Mitä kysyttiin nukleonia kohti? | This is the binding energy of the whole nucleus. What is asked per nucleon? | Tämä on koko ytimen energia. Kysyttiin energiaa yhtä nukleonia kohti. |
| 18,93 | jako protonien määrällä | Nukleoneja ovat myös neutronit. Millä jaetaan? | Neutrons are nucleons too. What should you divide by? | Neutronitkin ovat nukleoneja. Millä jaat? |

### fy8-10-L3-02

Kaksi deuteriumydintä yhtyy helium-4-ytimeksi: ${}^{2}_{1}\text{H} + {}^{2}_{1}\text{H} \to {}^{4}_{2}\text{He}$. … Kuinka suuri energia reaktiossa vapautuu? Anna vastaus megaelektronivoltteina.

**Oikea vastaus: 23,85 MeV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 5,962 | nukleonikohtaiset vähennetty | Vähensit energiat nukleonia kohti. Kuinka monta nukleonia reaktiossa on mukana? | You subtracted the energies per nucleon. How many nucleons take part in the reaction? | Vähensit energiat yhtä nukleonia kohti. Montako nukleonia on mukana? |
| 26,07 | vain yksi deuterium | Tarkista lähtöaineet: kuinka monta deuteriumydintä reaktiossa on? | Check the reactants: how many deuterium nuclei are there? | Tarkista lähtöaineet. Montako deuteriumydintä on? |
| 28,3 | lähtöaineet unohtuvat | Deuteriumytimissäkin on sidosenergiaa. Mitä se tekee vapautuvalle energialle? | The deuterium nuclei are bound too. What does that do to the released energy? | Deuteriumytimillä on myös sidosenergia. Miten se vaikuttaa? |

## fy8-11

### fy8-11-L1-03

Ketjureaktion sukupolvessa $0$ on $1000$ neutronia, ja kasvukerroin on $k = 0{,}90$. Kuinka monta neutronia ketjussa on keskimäärin sukupolvessa $10$?

**Oikea vastaus: 349 ** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 9000 | kerroin × sukupolvet | Kasvukerroin vaikuttaa jokaisessa sukupolvessa erikseen. Mitä tapahtuu neutronien määrälle yhdessä sukupolvessa? | The multiplication factor acts in every generation. What happens to the neutron number in one generation? | Kerroin vaikuttaa joka sukupolvessa. Mitä tapahtuu yhdessä sukupolvessa? |
| 387,4 | yksi sukupolvi liian vähän | Laske, montako kertaa kerroin vaikuttaa sukupolvesta 0 sukupolveen 10. | Count how many times the factor acts from generation 0 to generation 10. | Montako kertaa kerroin vaikuttaa sukupolvesta 0 sukupolveen 10? |

### fy8-11-L2-01

Olkiluoto 3:n reaktorin lämpöteho on $4300\,\text{MW}$. Kuinka paljon reaktorin polttoaineen massa pienenee vuodessa ($365\,\text{d}$) sen vuoksi, että reaktori vapauttaa energiaa? Oleta, että reaktori toimii koko vuoden täydellä teholla. Anna vastaus kilogrammoina.

**Oikea vastaus: 1,51 kg** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1,746 · 10⁻⁵ | t vuorokausina | Teho on joulea sekunnissa. Missä yksikössä ajan pitää olla? | Power is joules per second. Which unit must the time have? | Teho on joulea sekunnissa. Missä yksikössä ajan pitää olla? |

### fy8-11-L3-03

Käytetyssä ydinpolttoaineessa on plutonium-239:ää, jonka puoliintumisaika on $24\,100\,\text{a}$. Kuinka kauan kestää, että sen aktiivisuus pienenee tuhannesosaan alkuperäisestä? Anna vastaus yksikössä $10^{5}\,\text{a}$.

**Oikea vastaus: 2,4 10⁵ a** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 241 | aktiivisuus lineaarisena | Aktiivisuus ei pienene tasaisesti. Montako puolittumista tarvitaan, että jäljellä on tuhannesosa? | The activity does not fall evenly. How many halvings leave one thousandth? | Aktiivisuus ei vähene tasaisesti. Montako puolittumista tarvitaan? |

## fy8-12

### fy8-12-L1-01

Koboltti-60 lähettää gammasäteilyä, jonka keskimääräiselle energialle $1{,}25\,\text{MeV}$ lyijyn puoliintumispaksuus on $10{,}4\,\text{mm}$. Kuinka monta prosenttia gammasäteilystä läpäisee $25{,}0\,\text{mm}$:n paksuisen lyijylevyn? Oletetaan kapea säde.

**Oikea vastaus: 18,9 %** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 81,1 | absorboitunut osuus | Tämä on pysähtyvä osa. Kumpaa kysyttiin? | This is the part that is stopped. Which one was asked? | Tämä on pysähtyvä osa. Kumpaa kysyttiin? |

### fy8-12-L1-03

Gammalähteen ja GM-putken väliin lisätään levyjä. Kun levyjä on yhteensä $18\,\text{mm}$, nettopulssimäärä eli taustasäteilyn jälkeen jäävä pulssimäärä on pienentynyt kahdeksasosaan siitä, mitä se oli ilman levyjä. Mikä on levyjen aineen puoliintumispaksuus tälle gammasäteilylle? Anna vastaus millimetreinä.

**Oikea vastaus: 6,0 mm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 2,25 | jako kahdeksalla | Kahdeksasosaan pääseminen ei ole kahdeksan puolittumista. Montako puolittumista se on? | Reaching one eighth does not take eight halvings. How many does it take? | Kahdeksasosa ei tarkoita kahdeksaa puolittumista. Montako puolittumista se on? |

### fy8-12-L1-04

Ydinvoimalan käytetty polttoaine säilytetään aluksi vesialtaassa. Veden puoliintumispaksuus erään gammasäteilyn osalta on $8{,}1\,\text{cm}$. Kuinka monta prosenttia tästä gammasäteilystä läpäisee $30\,\text{cm}$:n vesikerroksen? Oletetaan kapea säde.

**Oikea vastaus: 7,7 %** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 92,33 | absorboitunut osuus | Tämä on veteen jäävä osa. Kumpaa kysyttiin? | This is the part stopped in the water. Which one was asked? | Tämä on veteen jäävä osa. Kumpaa kysyttiin? |

### fy8-12-L1-07

Opiskelija mittaa gammalähteen säteilyä GM-mittarilla $45\,\text{s}$:n ajan ja saa $1215$ pulssia. Taustasäteily on aiemmin mitattu, ja se aiheuttaa mittarissa $90$ pulssia minuutissa. Kuinka monta pulssia minuutissa lähteen säteily aiheuttaa? Anna vastaus yksikössä $\text{min}^{-1}$.

**Oikea vastaus: 1530 min⁻¹** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1620 | tausta vähentämättä | Lukemassa on mukana myös tausta. Mitä sille pitää tehdä? | The reading includes the background. What should you do with it? | Lukemassa on myös tausta. Mitä sille pitää tehdä? |
| 1125 | aika muuntamatta | Mittaus kesti alle minuutin. Muunna pulssit ensin samalle aikavälille kuin tausta. | The measurement lasted less than a minute. Put the counts on the same time span as the background first. | Mittaus kesti alle minuutin. Tausta on annettu minuuttia kohti. Laske ensin, montako pulssia tulee minuutissa. |

### fy8-12-L2-01

GM-mittari laskee säteilylähteen lähellä $1260$ pulssia $3{,}00$ minuutissa. Kun lähde viedään pois, mittari laskee samassa ajassa $72$ pulssia taustasäteilyä. Kuinka monta pulssia sekunnissa lähteen säteily aiheuttaa? Anna vastaus yksikössä $\tfrac{1}{\text{s}}$.

**Oikea vastaus: 6,6 1/s** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 7 | tausta vähentämättä | Lukemassa on mukana tausta. Vähennä se ennen kuin vastaat. | The counts include the background. Take it away before you answer. | Lukemassa on myös tausta. Vähennä se ensin. |

### fy8-12-L2-02

Cesium-137-lähteen gammasäteily kulkee ensin $10\,\text{mm}$:n lyijylevyn ja sitten $20\,\text{cm}$:n betoniseinän läpi. Lyijyn puoliintumispaksuus on $5{,}5\,\text{mm}$ ja betonin $3{,}9\,\text{cm}$. Kuinka monta prosenttia gammasäteilystä läpäisee molemmat? Oletetaan kapea säde.

**Oikea vastaus: 0,81 %** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 28,36 | vain lyijy | Huomioit vain yhden esteen. Säteily kulkee vielä toisenkin läpi. | You allowed for only one barrier. The radiation goes through another one too. | Otit huomioon vain yhden esteen. Säteily menee vielä toisenkin läpi. |
| 2,859 | vain betoni | Huomioit vain yhden esteen. Säteily kulkee ensin toisen läpi. | You allowed for only one barrier. The radiation passes through another one first. | Otit huomioon vain yhden esteen. Säteily menee ensin toisen läpi. |
| 31,22 | osuudet yhteen | Toinen este vaimentaa vain sitä säteilyä, joka pääsi ensimmäisestä. Miten osuudet yhdistetään? | The second barrier only weakens what got through the first one. How do the shares combine? | Toinen este heikentää vain ensimmäisestä päässyttä säteilyä. Miten osuudet yhdistetään? |

## fy8-13

### fy8-13-L1-02

Keuhkojen absorboitunut annos radonin hajoamistuotteiden alfasäteilystä on $0{,}30\,\text{mGy}$. Alfasäteilyn painotuskerroin on $20$. Kuinka suuri on keuhkojen ekvivalenttiannos? Anna vastaus millisieverteinä.

**Oikea vastaus: 6,0 mSv** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 0,015 | jako painotuskertoimella | Mieti, onko alfasäteily kudokselle haitallisempaa vai vähemmän haitallista kuin gammasäteily samalla annoksella. | Is alpha radiation more or less harmful to tissue than gamma radiation at the same dose? | Onko alfasäteily kudokselle vaarallisempaa vai vähemmän vaarallista kuin gamma? |

### fy8-13-L1-04

Gammasäteilylähteen annosnopeus on $1{,}0\,\text{m}$:n etäisyydellä $120\,\mu\text{Sv/h}$. Kuinka suuri annosnopeus on $4{,}0\,\text{m}$:n etäisyydellä? Oletetaan, että lähde on pistemäinen eikä ilma vaimenna säteilyä.

**Oikea vastaus: 7,5 µSv/h** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 30 | etäisyys neliöimättä | Säteily leviää yhä suuremmalle pinnalle. Miten pallon pinta-ala riippuu säteestä? | The radiation spreads over a larger and larger area. How does the area of a sphere depend on its radius? | Säteily leviää isommalle pinnalle. Miten pallon pinta riippuu säteestä? |

### fy8-13-L1-05

Gammasäteilyn annosnopeus on ilman suojaa $64\,\mu\text{Sv/h}$. Lähteen eteen asetetaan $18\,\text{mm}$ lyijyä, jonka puoliintumispaksuus tälle säteilylle on $6{,}0\,\text{mm}$. Kuinka suuri annosnopeus on suojan takana?

**Oikea vastaus: 8,0 µSv/h** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 21,33 | jako puoliintumisten määrällä | Jokainen puoliintumispaksuus puolittaa edellisen tuloksen. Älä jaa paksuuksien määrällä. | Each half-value layer halves what is left. Do not divide by the number of layers. | Jokainen kerros puolittaa jäljellä olevan. Älä jaa kerrosten määrällä. |

### fy8-13-L2-01

Kilpirauhasen radiojoditutkimuksessa, jossa käytetään beetasäteilyä lähettävää jodi-131:tä, potilaan kilpirauhanen, jonka massa on $20\,\text{g}$, absorboi beetasäteilystä energiaa $0{,}60\,\text{mJ}$. … Kuinka suuri on potilaan efektiivinen annos? Anna vastaus millisieverteinä.

**Oikea vastaus: 1,2 mSv** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 30 | kudoskerroin puuttuu | Laskit annoksen kilpirauhaseen. Efektiivinen annos huomioi myös, mitä kudosta säteilytettiin. | You found the dose to the thyroid. The effective dose also depends on which tissue was irradiated. | Laskit kilpirauhasen annoksen. Efektiivisessä annoksessa otetaan huomioon myös kudos. |

### fy8-13-L2-02

Gammasäteilylähteen annosnopeus on $1{,}0\,\text{m}$:n etäisyydellä $150\,\mu\text{Sv/h}$. Huoltoasentaja työskentelee $2{,}5\,\text{m}$:n päässä lähteestä. Kuinka kauan hän voi työskennellä, ennen kuin annos on $100\,\mu\text{Sv}$? Anna vastaus tunteina.

**Oikea vastaus: 4,1 h** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1,667 | etäisyys neliöimättä | Tarkista, miten annosnopeus riippuu etäisyydestä. | Check how the dose rate depends on distance. | Tarkista, miten annosnopeus riippuu etäisyydestä. |
| 0,6667 | etäisyys unohtuu | Asentaja ei ole metrin päässä. Mikä annosnopeus on työpaikalla? | The technician is not one metre away. What is the dose rate where they work? | Asentaja ei ole yhden metrin päässä. Mikä on annosnopeus hänen kohdallaan? |

### fy8-13-L2-04

Gammasäteilyn annosnopeus on työpisteessä $96\,\mu\text{Sv/h}$, ja se halutaan pienentää lyijysuojalla arvoon $3{,}0\,\mu\text{Sv/h}$. Lyijyn puoliintumispaksuus tälle säteilylle on $6{,}0\,\text{mm}$. Kuinka paksu lyijysuoja tarvitaan? Anna vastaus millimetreinä.

**Oikea vastaus: 30 mm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 192 | suhde = kerrosten määrä | Tämä suhde kertoo, monenteenko osaan annosnopeus pienenee. Montako puolittumista siihen tarvitaan? | This ratio tells you by what factor the dose rate must fall. How many halvings does that take? | Suhde kertoo, kuinka monenteen osaan pitää päästä. Montako puolittumista se on? |

### fy8-13-L3-01

Gammasäteilylähteen annosnopeus on $1{,}0\,\text{m}$:n etäisyydellä ilman suojaa $80\,\mu\text{Sv/h}$. … Anna vastaus mikrosieverteinä etumerkin kanssa: positiivinen erotus tarkoittaa, että tapa B antaa pienemmän annoksen.

**Oikea vastaus: 5,0 µSv** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 10 | vain tapa A tai annosnopeuksien erotus | Tarkista kaksi asiaa: kysytään annosta eikä annosnopeutta, ja kysytään kahden tavan eroa. Kauanko työ kestää? | Check two things: the question asks for a dose, not a dose rate, and for the difference between the two methods. How long does the job take? | Kysytään annosta, ei annosnopeutta. Kysytään myös tapojen eroa. Kauanko työ kestää? |

### fy8-13-L3-02

Omakotitalon radonpitoisuudeksi mitataan $400\,\tfrac{\text{Bq}}{\text{m}^3}$. … Anna vastaus millisieverteinä.

**Oikea vastaus: 19 mSv** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 17,02 | muut lähteet unohtuvat | Tämä on radonin osuus. Kysyttiin annosta kaikista lähteistä. | This is the radon share. The question asks for the dose from all sources. | Tämä on vain radonin annos. Kysytään kaikkien lähteiden annosta. |

### fy8-13-L3-03

Kaivostyöntekijän keuhkojen absorboitunut annos radonin hajoamistuotteiden alfasäteilystä on vuodessa $0{,}10\,\text{mGy}$. … Kuinka suuri on työntekijän efektiivinen annos näistä kahdesta lähteestä yhteensä? Anna vastaus millisieverteinä.

**Oikea vastaus: 0,74 mSv** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 2,5 | kudoskerroin puuttuu keuhkoista | Alfasäteily osuu vain keuhkoihin. Miten efektiivinen annos ottaa sen huomioon? | The alpha radiation reaches only the lungs. How does the effective dose take that into account? | Alfasäteily osuu vain keuhkoihin. Miten se näkyy efektiivisessä annoksessa? |

## fy8-14

### fy8-14-L1-02

Luuston isotooppikuvausta varten potilaalle annetaan teknetium-$99\text{m}$-merkkiainetta, jonka aktiivisuus on $600\,\text{MBq}$. … Kuinka suuri merkkiaineen aktiivisuus on $24{,}0\,\text{h}$:n kuluttua, jos aineesta ei poistuisi mitään elimistöstä? Anna vastaus megabecquereleinä.

**Oikea vastaus: 38 MBq** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 150,2 | jako puoliintumisaikojen määrällä | Aktiivisuus ei pienene tasaisesti. Mitä sille tapahtuu yhden puoliintumisajan aikana? | The activity does not fall evenly. What happens to it in one half-life? | Aktiivisuus ei vähene tasaisesti. Mitä tapahtuu yhden puoliintumisajan aikana? |

### fy8-14-L2-04

PET-potilaasta lähtevän säteilyn annosnopeus on heti merkkiaineen ruiskutuksen jälkeen $1{,}0\,\text{m}$:n etäisyydellä $30\,\mu\text{Sv/h}$. … Kuinka suuren annoksen hoitaja saa? Anna vastaus mikrosieverteinä.

**Oikea vastaus: 10 µSv** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 5 | etäisyys neliöimättä | Hoitaja on lähempänä kuin metrin päässä. Tarkista, miten annosnopeus riippuu etäisyydestä. | The nurse is closer than one metre. Check how the dose rate depends on distance. | Hoitaja on alle metrin päässä. Miten annosnopeus riippuu etäisyydestä? |
| 2,5 | etäisyys unohtuu | Annosnopeus on annettu metrin päähän. Kuinka kaukana hoitaja on? | The dose rate is given at one metre. How far away is the nurse? | Annosnopeus on annettu yhden metrin päähän. Kuinka kaukana hoitaja on? |

### fy8-14-L2-07

PET-ruiskun lyijysuoja mitoitetaan niin, että suojan läpi pääsee enintään $1{,}0\,\%$ ruiskun $511\,\text{keV}$:n fotoneista. … 

**Oikea vastaus: 26 mm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1,727 | 140 keV:n paksuus | Tarkista, minkä energisille fotoneille puoliintumispaksuus on annettu. | Check which photon energy the half-value layer is for. | Tarkista, mille fotonienergialle kerros on annettu. |

## fy8-15

### fy8-15-L2-02

Lambdabaryoni $\Lambda^0$ hajoaa reaktiolla $\Lambda^0 \to p + \pi^-$. … Kuinka paljon energiaa hajoamisessa vapautuu? Vastaa megaelektronivoltteina.

**Oikea vastaus: 37,84 MeV** (toleranssi 0,005)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 177,4 | pioni unohtuu | Tarkista, montako hiukkasta hajoamisessa syntyy. Kaikkien massat lasketaan mukaan. | Check how many particles the decay produces. Every mass counts. | Montako hiukkasta syntyy? Kaikkien massat lasketaan. |

### fy8-15-L2-03

Gammafotoni voi muuttua atomiytimen lähellä elektroniksi ja positroniksi, jos sen energia on vähintään elektronin ja positronin lepoenergioiden summa $2 \cdot 0{,}511\,\text{MeV}$. … Mikä on tällaisen fotonin suurin mahdollinen aallonpituus? Vastaa pikometreinä.

**Oikea vastaus: 1,21 pm** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 2,427 | vain yhden lepoenergia | Fotonin pitää synnyttää kaksi hiukkasta. Mitä pienin energia silloin on? | The photon has to create two particles. What is the smallest energy it needs? | Fotonista syntyy kaksi hiukkasta. Paljonko energiaa tarvitaan vähintään? |

### fy8-15-L3-02

Tieteiskirjallisuudessa avaruusalukset kulkevat antiaineella. Kuinka paljon energiaa vapautuisi, kun $1{,}0\,\text{g}$ antiainetta annihiloituu $1{,}0\,\text{g}$:n kanssa tavallista ainetta ja kaikki massa muuttuu säteilyn energiaksi ($c = 2{,}998 \cdot 10^{8}\,\text{m/s}$)?

**Oikea vastaus: 1,8 10¹⁴ J** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 0,8988 | vain antiaineen massa | Annihilaatiossa häviää sekä antiaine että aine. Kuinka paljon massaa muuttuu energiaksi yhteensä? | Both the antimatter and the matter disappear in the annihilation. How much mass turns into energy in total? | Antiaine ja aine häviävät molemmat. Paljonko massaa muuttuu yhteensä? |

### fy8-15-L3-04

Lyijysuojassa gammafotoni voi ytimen lähellä muuttua elektroniksi ja positroniksi, jos sen energia on vähintään elektronin ja positronin lepoenergioiden summa. … Mikä on kunkin fotonin energia, ja miksi se ei riipu alkuperäisen fotonin energiasta? Vastauslaatikkoon tulee kohdan b) tulos.

**Oikea vastaus: 0,797 MeV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 1,593 | ei puolitettu | Tämä on liike-energia yhteensä. Kuinka monta hiukkasta sen jakaa? | This is the total kinetic energy. How many particles share it? | Tämä on liike-energia yhteensä. Montako hiukkasta jakaa sen? |
| 1,308 | lepoenergiat unohtuvat | Osa fotonin energiasta kuluu hiukkasten syntymiseen. Kuinka paljon? | Part of the photon energy goes into creating the particles. How much? | Osa energiasta kuluu hiukkasten syntymiseen. Paljonko? |

## fy8-16

### fy8-16-L2-03

Kosmisen taustasäteilyn tyypillinen aallonpituus on nyt $1{,}06\,\text{mm}$. … Kuinka suuri oli tyypillisen fotonin energia säteilyn vapautuessa? Anna vastaus elektronivoltteina.

**Oikea vastaus: 1,287 eV** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 0,00117 | venymä unohtuu | Tämä on fotonin energia nyt. Millainen aallonpituus oli säteilyn vapautuessa? | This is the photon energy today. What was the wavelength when the radiation was released? | Tämä on energia nyt. Mikä aallonpituus oli, kun säteily vapautui? |
| 1,064 · 10⁻⁶ | väärä suunta | Kun aallonpituus oli lyhyempi, oliko fotonin energia suurempi vai pienempi? | When the wavelength was shorter, was the photon energy larger or smaller? | Kun aallonpituus oli lyhyempi, oliko energia suurempi vai pienempi? |

### fy8-16-L3-01

Kun ytimiä alkoi syntyä muutama minuutti alkuräjähdyksen jälkeen, protoneja oli noin seitsemän kertaa niin paljon kuin neutroneja. … Kuinka suuri osa ytimien kokonaismassasta oli heliumia? Anna vastaus prosentteina.

**Oikea vastaus: 25 %** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 12,5 | vain neutronien osuus | Heliumytimessä on muutakin kuin neutroneja. Mitä kaikki sen massaan kuuluu? | A helium nucleus contains more than neutrons. What makes up its mass? | Heliumytimessä on muutakin kuin neutroneja. Mistä sen massa koostuu? |

### fy8-16-L3-05

Esimerkkitilanne: kaukaisen kvasaarin spektrissä vedyn ultraviolettiviiva (Lyman-alfa), jonka aallonpituus laboratoriossa on $121{,}6\,\text{nm}$, näkyy aallonpituudella $486{,}4\,\text{nm}$. … c) Kuinka suuri oli taustasäteilyn lämpötila silloin, kun kvasaarin valo lähti matkaan? Anna c)-kohdan tulos kelvineinä vastauskenttään.

**Oikea vastaus: 10,9 K** (toleranssi 0,02)

| Vastasi | Virhe | fi | en | fi-easy |
|---|---|---|---|---|
| 8,175 | k = z | Venymiskerroin ei ole sama kuin punasiirtymä. Mitä z = 0 tarkoittaisi? | The stretch factor is not the same as the redshift. What would z = 0 mean? | Venymiskerroin ei ole z. Mitä z = 0 tarkoittaisi? |
