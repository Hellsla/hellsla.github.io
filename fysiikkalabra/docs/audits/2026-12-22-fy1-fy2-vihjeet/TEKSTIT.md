# 86.10: FY1:n ja FY2:n numerotehtävien virhevihjeet, ehdotus (2026-12-22)

Vaihe 1: vain ehdotus, ei sisältö-, sivu- eikä jaettuja muutoksia. Opettaja hyväksyy tekstit; vasta sitten ne lisätään tehtäviin (`mistakes`-kenttä, kuten FY4, PR #1750).

Yhteensä 235 vihjettä 191 tehtävään: FY1 103 vihjettä / 84 tehtävää, FY2 132 / 107.

Vihje näkyy, kun opiskelija kirjoittaa taulukon väärän arvon (tehtävän toleranssilla). Sarake ”Lasku” näyttää, miten arvo syntyy (laskettu koodilla; desimaalipiste on koodin merkintä).

## Miten arvot on tarkistettu

Jokaiselle arvolle koodi tarkisti:

- se eroaa oikeasta vastauksesta yli ”Lähellä”-rajan (vähintään 5 %, leveämmällä toleranssilla 1,25 × toleranssi);
- se ei ole vastauksen vastaluku, kymmenen potenssilla kerrottu eikä aikaa sisältävällä yksiköllä 3,6-, 60- tai 3600-kertainen, koska yleinen sääntö (`flMistake`) nimeää ne jo;
- saman tehtävän kaksi virhearvoa eroavat toisistaan yli 5 %.

Mukaan on otettu vain virheet, joissa arvo syntyy tehtävän luvuista yhdellä tunnistettavalla virheellä. Kuvasta tai taulukosta luettavissa tehtävissä arvot perustuvat kuvan koodiin ja taulukon tietoihin. Sovitustehtävät, joissa silmämääräinen suora antaa hajontaa, on jätetty pääosin pois.


## fy1-1

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy1-1-L2-04 | 1,31 miljoonaa kertaa | 109,4 miljoonaa kertaa | `1.39e9/1.27e7` | Tämä on halkaisijoiden suhde. Miten tilavuus riippuu halkaisijasta? | This is the ratio of the diameters. How does volume depend on diameter? | Tämä on halkaisijoiden suhde. Miten tilavuus riippuu halkaisijasta? |
| fy1-1-L2-04 | 1,31 miljoonaa kertaa | 328,3 miljoonaa kertaa | `3*1.39e9/1.27e7` | Kerroit suhteen kolmella. Kolmas potenssi tarkoittaa jotain muuta: mitä? | You multiplied the ratio by three. A third power means something else: what? | Kerroit suhteen kolmella. Kolmas potenssi tarkoittaa muuta. Mitä se tarkoittaa? |
| fy1-1-L3-03 | 375 cm | 0,06667 cm | `5.0*1.0e-7/7.5e-6` | Punasolu on virusta suurempi. Voiko se näkyä samassa kuvassa kapeampana? Tarkista, miten päin muodostit suhteen. | The red blood cell is larger than the virus. Can it look narrower in the same picture? Check which way round you formed the ratio. | Punasolu on virusta suurempi. Voiko se näyttää kapeammalta? Tarkista, kummin päin jaoit. |

## fy1-2

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy1-2-L1-05 | 400,7 px | 0,002496 px | `3474/1.392e6` | Aurinko on Kuuta suurempi, joten sen on oltava kuvassa yhtä pikseliä leveämpi. Tarkista jakolaskun järjestys. | The Sun is larger than the Moon, so it must be wider than one pixel. Check the order of your division. | Aurinko on Kuuta suurempi. Sen pitää olla yli yhden pikselin levyinen. Tarkista, kummin päin jaoit. |
| fy1-2-L2-01 | 16000000 kpl | 640000000000 kpl | `3.2e9/5.0e-3` | Jaoit taajuuden ajalla. Taajuus kertoo jaksojen määrän sekunnissa. Miten saat määrän lyhyemmässä ajassa? | You divided the frequency by the time. Frequency is the number of cycles per second. How do you get the number in a shorter time? | Jaoit taajuuden ajalla. Taajuus on jaksojen määrä sekunnissa. Miten saat määrän lyhyemmässä ajassa? |
| fy1-2-L2-07 | 1 min | 2,4 min | `0.20*12` | Kerroit virtaaman tilavuudella. Tarkista, mikä yksikkö tulolle tulee. Sen pitäisi olla ajan yksikkö. | You multiplied the flow rate by the volume. Check the unit of the product. It should be a unit of time. | Kerroit virtaaman ja tilavuuden. Tarkista tulon yksikkö. Sen pitää olla ajan yksikkö. |
| fy1-2-L3-02 | 674,4 | 1294897 | `30.07*1.496e8/3474` | Tämä on etäisyys pikseleinä. Kysytään, moninkertainenko se on näytön leveyteen verrattuna. | This is the distance in pixels. The question asks how many screen widths that is. | Tämä on etäisyys pikseleinä. Kysytään, montako näytön leveyttä se on. |
| fy1-2-L3-03 | 40,2 h | 20,1 h | `145*1.496e8/2.998e5/3600` | Tämä on kulkuaika yhteen suuntaan. Mitä tapahtuu, ennen kuin vahvistus on perillä? | This is the travel time one way. What happens before the confirmation has arrived? | Tämä on aika yhteen suuntaan. Vahvistuksen pitää vielä tulla takaisin. |
| fy1-2-L3-04 | 2 s | 4 s | `1.00*1.00/0.250` | Oletit, että jaksonaika on suoraan verrannollinen pituuteen. Mikä eksponentti pituudelle tuli yksiköistä? | You assumed the period is directly proportional to the length. What exponent did the units give for the length? | Oletit suoran verrannollisuuden. Mikä pituuden eksponentti tuli yksiköistä? |
| fy1-2-L3-05 | 1,5 h | 7,647 h | `650/85` | Tämä on yhden virtalähteen toiminta-aika. Kysytään, kuinka paljon kauemmin se toimii kuin toinen. | This is the running time of one power bank. The question asks how much longer it runs than the other. | Tämä on yhden virtalähteen aika. Kysytään, kuinka paljon kauemmin se toimii. |
| fy1-2-L3-05 | 1,5 h | 6,111 h | `2.2e6/100/3600` | Tämä on yhden virtalähteen toiminta-aika. Laske myös toinen ja vertaa. | This is the running time of one power bank. Calculate the other one too and compare. | Tämä on yhden virtalähteen aika. Laske myös toinen ja vertaa. |

## fy1-3

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy1-3-L1-03 | 0,35 s | 0,7 s | `12.9-12.2` | Tämä on koko vaihteluväli. Kysytään sen puolikasta. | This is the whole range. The question asks for half of it. | Tämä on koko vaihteluväli. Kysytään sen puolta. |
| fy1-3-L1-04 | 35,5 g | 37,3 g | `36.4+0.9` | Lisäsit tyhjän vaa'an lukeman. Näyttääkö vaaka kappaleen kanssa liikaa vai liian vähän? | You added the reading of the empty scale. With the object on it, does the scale show too much or too little? | Lisäsit tyhjän vaa'an lukeman. Näyttääkö vaaka liikaa vai liian vähän? |
| fy1-3-L2-01 | 4,83 % | 9,651 % | `(1.96-1.78)/((1.84+1.91+1.78+1.88+1.96+1.82)/6)*100` | Käytit koko vaihteluväliä. Satunnaisvirheen arvio on sen puolikas. | You used the whole range. The estimate of the random error is half of it. | Käytit koko vaihteluväliä. Virhearvio on sen puolikas. |
| fy1-3-L2-03 | 12,4 cm | 45,18 cm | `(12.4+0.125+123)/3` | Tulokset on kirjattu eri yksiköissä. Muunna ne samaan yksikköön ennen keskiarvoa. | The results are written in different units. Convert them to the same unit before averaging. | Tuloksilla on eri yksiköt. Muuta ne ensin samaan yksikköön. |
| fy1-3-L2-07 | 14 heilahdusta | 13 heilahdusta | `13` | Pyöristit alaspäin. Tarkista, täyttääkö tämä heilahdusten määrä vielä vaatimuksen. | You rounded down. Check whether this number of swings still meets the requirement. | Pyöristit alaspäin. Tarkista, riittääkö tämä määrä. |
| fy1-3-L2-07 | 14 heilahdusta | 20 heilahdusta | `0.2/0.01` | Tämä on tarvittava aika sekunteina, ei heilahdusten määrä. Kuinka kauan yksi heilahdus kestää? | This is the required time in seconds, not the number of swings. How long does one swing take? | Tämä on aika sekunteina. Kysytään heilahdusten määrää. Kauanko yksi heilahdus kestää? |
| fy1-3-L3-01 | −1,714 % | −8,021 % | `-0.30/(3.44+0.30)*100` | Laskit viiveet yhteen. Toinen viive on alussa ja toinen lopussa: miten kumpikin vaikuttaa mitattuun aikaan? | You added the delays. One is at the start and one at the end: how does each affect the measured time? | Laskit viiveet yhteen. Toinen on alussa ja toinen lopussa. Miten ne muuttavat aikaa? |
| fy1-3-L3-02 | 2 µm | 500 µm | `0.5*1000` | Tämä on koko pinon lukeman epävarmuus. Kysytään yhden arkin virhearviota. | This is the reading uncertainty of the whole stack. The question asks for one sheet. | Tämä on koko pinon virhearvio. Kysytään yhtä arkkia. |
| fy1-3-L3-05 | 0,04 g/cm³ | 0,14 g/cm³ | `2.74-2.60` | Tämä on tulosten erotus. Kysytään epävarmuusvälien väliin jäävää rakoa: missä kumpikin väli päättyy? | This is the difference of the results. The question asks for the gap between the uncertainty intervals: where does each interval end? | Tämä on tulosten ero. Kysytään välien rakoa. Mihin kumpikin väli loppuu? |

## fy1-4

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy1-4-L1-01 | 1,3 m/s | 1,443 m/s | `10.1/7.0` | Jaoit yhden pisteen koordinaatit. Suora ei kulje origon kautta, joten tarvitset molempien pisteiden erotukset. | You divided the coordinates of one point. The line does not pass through the origin, so you need the differences between both points. | Jaoit yhden pisteen luvut. Suora ei mene origon kautta. Käytä pisteiden erotuksia. |
| fy1-4-L1-01 | 1,3 m/s | 0,7692 m/s | `6.0/7.8` | Jaoit ajan muutoksen matkan muutoksella. Kummalla akselilla kumpikin suure on? | You divided the change in time by the change in distance. Which quantity is on which axis? | Jaoit ajan matkalla. Kumpi suure on pystyakselilla? |
| fy1-4-L1-02 | 27 cm | 15 cm | `0.50*30` | Laskit vain, paljonko pinta nousi. Altaassa oli vettä jo alussa. | You calculated only how much the level rose. There was already water in the pool at the start. | Laskit vain nousun. Altaassa oli vettä jo alussa. |
| fy1-4-L1-03 | 10 vrk | 16,67 vrk | `10/0.60` | Nurmikko ei ollut alussa nollan mittainen. Ota vakiotermi huomioon ennen jakamista. | The grass did not start at zero length. Take the constant term into account before dividing. | Nurmikko ei ollut alussa nollan mittainen. Ota se huomioon ennen jakoa. |
| fy1-4-L1-03 | 10 vrk | 23,33 vrk | `(10+4.0)/0.60` | Tarkista, miten ratkaisit yhtälön: mihin suuntaan vakiotermi siirtyy? | Check how you solved the equation: which way does the constant term move? | Tarkista yhtälön ratkaisu. Miten vakiotermi siirretään? |
| fy1-4-L1-04 | −1,5 cm/h | −0,6667 cm/h | `4.0/(14.0-20.0)` | Jaoit ajan muutoksen pituuden muutoksella. Kulmakerroin on toisin päin. | You divided the change in time by the change in length. The slope is the other way round. | Jaoit ajan pituudella. Kulmakerroin lasketaan toisin päin. |
| fy1-4-L1-05 | 4,8 g | 208,3 g | `250/1.2` | Jaoit arkkien määrän massalla. Mitä yksikköä yhden arkin massalla on? | You divided the number of sheets by the mass. What is the unit of the mass of one sheet? | Jaoit arkit massalla. Mikä on yhden arkin massan yksikkö? |
| fy1-4-L1-08 | 2,5 cm | 4,5 cm | `1.5*3.0` | Tämä on kuorman aiheuttama pidentymä. Kysytään jousen pituutta ilman kuormaa. | This is the extension caused by the load. The question asks for the length without a load. | Tämä on kuorman tekemä venymä. Kysytään pituutta ilman kuormaa. |
| fy1-4-L1-08 | 2,5 cm | 11,5 cm | `7.0+1.5*3.0` | Pitäisikö jousen olla ilman kuormaa pidempi vai lyhyempi kuin kuormitettuna? | Should the spring be longer or shorter without the load than with it? | Onko jousi ilman kuormaa pidempi vai lyhyempi? |
| fy1-4-L2-03 | 0,9 kg | 1 kg | `(9.9-3.9)/(9.0-3.0)` | Tämä on suoran kulmakerroin. Tyhjän kanisterin massa on suoran arvo, kun vettä ei ole. | This is the slope of the line. The mass of the empty canister is the value of the line when there is no water. | Tämä on kulmakerroin. Kysytään massaa, kun vettä ei ole. |
| fy1-4-L2-03 | 0,9 kg | 1,3 kg | `3.9/3.0` | Jaoit yhden pisteen massan tilavuudella. Massassa on mukana myös kanisteri. | You divided the mass at one point by the volume. That mass includes the canister. | Jaoit yhden pisteen massan tilavuudella. Massassa on myös kanisteri. |
| fy1-4-L2-04 | 1,8 kertaa | 2 kertaa | `(2.5*10)/(2.5*5.0)` | Jätit alkumaksun pois. Se maksetaan jokaisesta matkasta. | You left out the starting fee. It is paid for every trip. | Unohdit alkumaksun. Se maksetaan joka matkasta. |
| fy1-4-L2-07 | 2,9 kertaa | 0,3455 kertaa | `2.707/7.835` | Jaoit A:n kulmakertoimen B:n kulmakertoimella. Kysyttiin, kuinka monta kertaa suurempi B:n on. | You divided A's slope by B's slope. The question asks how many times larger B's is. | Jaoit A:n luvun B:n luvulla. Kysytään, montako kertaa suurempi B on. |
| fy1-4-L3-01 | −0,47 s | −2,125 s | `-0.85/0.40` | Jaoit kulmakertoimen vakiotermillä. Ratkaise yhtälö s = 0 ajan suhteen ja tarkista yksikkö. | You divided the slope by the constant term. Solve s = 0 for time and check the unit. | Jaoit väärin päin. Ratkaise aika yhtälöstä s = 0. Tarkista yksikkö. |
| fy1-4-L3-03 | 16 kertaa | 0,0625 kertaa | `(0.2/(2.0*8.0))/(0.2/(2.0*0.5))` | Jaoit epävarmuudet väärässä järjestyksessä. Kumpi pistepari antaa suuremman epävarmuuden? | You divided the uncertainties in the wrong order. Which pair of points gives the larger uncertainty? | Jaoit väärin päin. Kummat pisteet antavat suuremman epävarmuuden? |
| fy1-4-L3-05 | 16 % | 32 % | `(0.58-0.42)/0.50*100` | Käytit kulmakertoimien koko erotusta. Epävarmuus on puolet siitä. | You used the whole difference of the slopes. The uncertainty is half of it. | Käytit koko erotusta. Epävarmuus on sen puolikas. |

## fy1-5

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy1-5-L1-03 | 60 s | 375 s | `150*2.5` | Kerroit matkan nopeudella. Ratkaise aika yhtälöstä s = vt. | You multiplied the distance by the speed. Solve s = vt for the time. | Kerroit matkan ja nopeuden. Ratkaise aika kaavasta s = vt. |
| fy1-5-L1-04 | 45 m | 24 m | `18+(10-4.0)` | Lisäsit matkaan kuluneen lisäajan. Metrejä ja sekunteja ei voi laskea yhteen: mikä on kappaleen nopeus? | You added the extra time to the distance. Metres and seconds cannot be added: what is the speed of the object? | Lisäsit sekunteja metreihin. Se ei käy. Mikä on nopeus? |
| fy1-5-L1-07 | 9,6 m | 15 m | `12/0.80` | Jaoit ajan nopeudella. Suorakulmion pinta-ala on sen sivujen tulo. | You divided the time by the speed. The area of a rectangle is the product of its sides. | Jaoit ajan nopeudella. Suorakulmion ala on sivujen tulo. |
| fy1-5-L1-08 | 2,5 m/s | 0,15 m/s | `2.4/16` | Nopeutesi yksikkö on kilometri minuutissa. Kysyttiin metrejä sekunnissa. | Your speed is in kilometres per minute. The question asks for metres per second. | Nopeutesi on kilometreinä minuutissa. Kysytään metrejä sekunnissa. |
| fy1-5-L2-01 | 210 m | 756 m | `54*14` | Kerroit keskenään km/h ja sekunnit. Muunna nopeus ensin yksikköön m/s. | You multiplied km/h by seconds. Convert the speed to m/s first. | Kerroit km/h ja sekunnit. Muuta nopeus ensin yksikköön m/s. |
| fy1-5-L2-03 | 2,4 km | 0,9 km | `1.5*600/1000` | Tämä on kävelty matka. Retkeilijä oli jo alussa jonkin matkan päässä mökistä. | This is the distance walked. The hiker was already some way from the cabin at the start. | Tämä on kävelty matka. Retkeilijä oli jo alussa kaukana mökistä. |
| fy1-5-L2-03 | 2,4 km | 1,515 km | `1.5+1.5*10/1000` | Kerroit nopeuden (m/s) minuuteilla. Tarkista ajan yksikkö. | You multiplied a speed in m/s by a time in minutes. Check the unit of time. | Kerroit nopeuden minuuteilla. Tarkista ajan yksikkö. |
| fy1-5-L2-04 | 1,7 km | 68,6 km | `343/5.0` | Jaoit nopeuden ajalla. Mitä yksikköä tulokselle silloin tulee? | You divided the speed by the time. What unit does that give? | Jaoit nopeuden ajalla. Mikä yksikkö siitä tulee? |
| fy1-5-L2-06 | 17 m | 33 m | `33` | Teit saman päättelyn kuin opiskelija. Kolminkertaistuuko paikka vai kärryn kulkema matka? | You reasoned like the student. Is it the position or the distance travelled that triples? | Päättelit kuin opiskelija. Kolminkertaistuuko paikka vai kuljettu matka? |
| fy1-5-L2-06 | 17 m | 9 m | `(11-8.0)/2.0*6.0` | Tämä on kärryn kulkema matka. Se ei lähtenyt nollakohdasta. | This is the distance the cart has travelled. It did not start at zero. | Tämä on kuljettu matka. Kärry ei lähtenyt nollasta. |
| fy1-5-L2-07 | 8 m | 10 m | `0.2/0.020` | Tämä on tarvittava aika sekunteina. Kysyttiin matkaa. | This is the required time in seconds. The question asks for the distance. | Tämä on aika sekunteina. Kysytään matkaa. |
| fy1-5-L3-01 | 7,9 a | 23,7 a | `60.0*149597870.7/12.0/31557600` | Luotain on jo matkalla. Kuinka pitkä matka sillä on vielä jäljellä? | The probe is already on its way. How much distance does it still have to cover? | Luotain on jo matkalla. Kuinka paljon matkaa on jäljellä? |
| fy1-5-L3-02 | 41,6 h | 20,79 h | `150*149597870.7e3/299792458/3600` | Tämä on kulkuaika yhteen suuntaan. Vastauksen pitää vielä tulla takaisin. | This is the travel time one way. The reply still has to come back. | Tämä on aika yhteen suuntaan. Vastauksen pitää vielä tulla takaisin. |
| fy1-5-L3-03 | 90 m | 60 m | `1.5*40` | Tämä on kävelijän etumatka, kun pyöräilijä lähtee. Kävelijä jatkaa matkaa sen jälkeenkin. | This is the walker's head start when the cyclist leaves. The walker keeps going after that. | Tämä on kävelijän etumatka. Kävelijä jatkaa vielä kävelyä. |
| fy1-5-L3-03 | 90 m | 180 m | `4.5*40` | Kerroit pyöräilijän nopeuden kävelijän etumatka-ajalla. Kirjoita kummankin paikka ajan funktiona ja merkitse ne yhtä suuriksi. | You multiplied the cyclist's speed by the walker's head-start time. Write both positions as functions of time and set them equal. | Kirjoita molempien paikka ajan avulla. Merkitse ne yhtä suuriksi. |
| fy1-5-L3-04 | 1,3 m/s | 2 m/s | `(3.0+1.0)/2` | Laskit osien nopeuksien keskiarvon. Osat kestävät eri ajan. | You averaged the speeds of the two parts. The parts last different times. | Laskit nopeuksien keskiarvon. Osat kestävät eri ajan. |
| fy1-5-L3-04 | 1,3 m/s | 1,571 m/s | `55/35` | Jaoit loppupaikan loppuhetkellä. Aikaväli ei ala nollasta: tarvitset paikan ja ajan muutokset. | You divided the final position by the final time. The interval does not start at zero: you need the changes in position and time. | Väli ei ala nollasta. Käytä paikan ja ajan muutosta. |
| fy1-5-L3-05 | 300 m/s | 366,7 m/s | `11.0/0.030` | Jaoit paikan ajalla. Luoti ei ollut hetkellä nolla lähtökohdassa. | You divided position by time. At time zero the bullet was not at the starting point. | Jaoit paikan ajalla. Alussa luoti ei ollut nollakohdassa. |

## fy1-6

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy1-6-L1-01 | 29,43 m/s | 3,27 m/s | `9.81/3.0` | Jaoit putoamiskiihtyvyyden ajalla. Miten nopeus muuttuu, kun aikaa kuluu? | You divided the acceleration by the time. How does the speed change as time passes? | Jaoit kiihtyvyyden ajalla. Miten nopeus muuttuu ajan kuluessa? |
| fy1-6-L1-02 | 7,848 m/s | 3,139 m/s | `0.5*9.81*0.80**2` | Tämä on pudotuskorkeus. Kysyttiin nopeutta. | This is the height of the fall. The question asks for the speed. | Tämä on korkeus. Kysytään nopeutta. |
| fy1-6-L1-03 | 6,48 m/s | 39,24 m/s | `9.81*4.0` | Käytit Maan putoamiskiihtyvyyttä. Missä kivi putoaa? | You used the Earth's gravitational acceleration. Where is the stone falling? | Käytit Maan kiihtyvyyttä. Missä kivi putoaa? |
| fy1-6-L1-03 | 6,48 m/s | 12,96 m/s | `0.5*1.62*4.0**2` | Tämä on kiven putoama matka. Kysyttiin nopeutta. | This is the distance the stone has fallen. The question asks for the speed. | Tämä on pudottu matka. Kysytään nopeutta. |
| fy1-6-L1-05 | 22,26 m/s | 58,86 m/s | `9.81*6.0` | Käytit Maan putoamiskiihtyvyyttä. Tehtävä on Marsissa. | You used the Earth's gravitational acceleration. This task is on Mars. | Käytit Maan kiihtyvyyttä. Tehtävä on Marsissa. |
| fy1-6-L1-05 | 22,26 m/s | 66,78 m/s | `0.5*3.71*6.0**2` | Tämä on pudottu matka. Kysyttiin nopeutta. | This is the distance fallen. The question asks for the speed. | Tämä on pudottu matka. Kysytään nopeutta. |
| fy1-6-L1-08 | 35,32 km/h | 2,725 km/h | `9.81/3.6` | Muunsit yksikön väärään suuntaan. Onko km/h-lukuarvo suurempi vai pienempi kuin m/s-lukuarvo? | You converted the unit the wrong way. Is the number in km/h larger or smaller than the number in m/s? | Muunsit väärään suuntaan. Onko km/h-luku suurempi vai pienempi? |
| fy1-6-L2-01 | 1,223 s | 117,7 s | `12.0*9.81` | Kerroit nopeuden kiihtyvyydellä. Ratkaise aika yhtälöstä v = gt. | You multiplied the speed by the acceleration. Solve v = gt for the time. | Kerroit nopeuden ja kiihtyvyyden. Ratkaise aika kaavasta v = gt. |
| fy1-6-L2-01 | 1,223 s | 0,8175 s | `9.81/12.0` | Jaoit väärin päin. Tarkista tuloksen yksikkö. | You divided the wrong way round. Check the unit of the result. | Jaoit väärin päin. Tarkista yksikkö. |
| fy1-6-L2-02 | 2,5 s | 5 s | `5.0` | Planeetoilla on eri putoamiskiihtyvyys. Lue ensin A:n nopeus ja etsi sitten sama nopeus B:n suoralta. | The planets have different accelerations. First read A's speed, then find the same speed on B's line. | Planeetoilla on eri kiihtyvyys. Lue A:n nopeus. Etsi sama nopeus B:n suoralta. |
| fy1-6-L2-02 | 2,5 s | 10 s | `10` | Käänsit suhteen. Kumman planeetan kappale saavuttaa saman nopeuden nopeammin? | You turned the ratio upside down. On which planet does the body reach the same speed sooner? | Suhde on väärin päin. Kummalla planeetalla nopeus kasvaa nopeammin? |
| fy1-6-L2-03 | 26,71 m/s | 14,71 m/s | `9.81*1.50` | Tämä on nopeuden muutos. Kappaleella oli nopeutta jo ennestään. | This is the change in speed. The body already had a speed. | Tämä on nopeuden muutos. Kappale liikkui jo ennestään. |
| fy1-6-L2-07 | 9,82 m/s² | 7,834 m/s² | `(0.05/0.0111)/0.575` | Jaoit yhden portin nopeuden kellon lukemalla. Pudotushetki ei ole tiedossa, joten käytä kahden portin erotuksia. | You divided the speed at one gate by the clock reading. The release time is unknown, so use differences between the two gates. | Älä jaa yhden portin nopeutta ajalla. Käytä porttien erotuksia. |
| fy1-6-L3-02 | 8,108 s | 3,058 s | `30.0/9.81` | Käytit Maan putoamiskiihtyvyyttä. Määritä tämän planeetan kiihtyvyys annetuista tiedoista. | You used the Earth's gravitational acceleration. Find this planet's acceleration from the data. | Käytit Maan kiihtyvyyttä. Laske tämän planeetan kiihtyvyys. |
| fy1-6-L3-03 | 4,43 m/s | 29,43 m/s | `9.81*3.00` | Tämä on nopeus ilman ilmanvastusta. Kysyttiin, kuinka paljon pienempi mitattu nopeus on. | This is the speed without air resistance. The question asks how much smaller the measured speed is. | Tämä on nopeus ilman ilmanvastusta. Kysytään eroa. |
| fy1-6-L3-04 | 62 % | 37,91 % | `1.49/3.93*100` | Tämä kertoo, kuinka suuri osa mallin nopeudesta paperilla on. Kysyttiin, kuinka paljon pienempi nopeus on. | This tells what share of the model speed the paper has. The question asks how much smaller it is. | Tämä on paperin osuus mallista. Kysytään, kuinka paljon pienempi nopeus on. |
| fy1-6-L3-04 | 62 % | 163,8 % | `(3.93-1.49)/1.49*100` | Vertasit erotusta paperin nopeuteen. Mihin arvoon prosenttia verrataan sanoissa ”pienempi kuin”? | You compared the difference with the paper's speed. Which value is the reference in “smaller than”? | Vertasit väärään lukuun. Mihin arvoon ”pienempi kuin” vertaa? |
| fy1-6-L3-05 | 0,15 s | 0,5 s | `4.9/9.8` | Tämä on aika, jonka kappale oli pudonnut ensimmäiseen mittaukseen mennessä. Vertaa sitä kellon lukemaan. | This is how long the body had been falling at the first measurement. Compare it with the clock reading. | Tämä on putoamisaika ensimmäisessä mittauksessa. Vertaa sitä kellon aikaan. |

## fy1-7

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy1-7-L1-01 | 11,3 g/cm³ | 0,08824 g/cm³ | `30.0/340` | Jaoit tilavuuden massalla. Tarkista yksikkö g/cm³. | You divided the volume by the mass. Check the unit g/cm³. | Jaoit väärin päin. Tarkista yksikkö g/cm³. |
| fy1-7-L1-02 | 94,5 g | 12,96 g | `35.0/2.70` | Jaoit tilavuuden tiheydellä. Ratkaise massa tiheyden määritelmästä. | You divided the volume by the density. Solve the definition of density for mass. | Jaoit tilavuuden tiheydellä. Ratkaise massa tiheyden kaavasta. |
| fy1-7-L1-03 | 400 cm³ | 249,6 cm³ | `316*0.79` | Kerroit massan tiheydellä. Ratkaise tilavuus tiheyden määritelmästä. | You multiplied the mass by the density. Solve the definition of density for volume. | Kerroit massan ja tiheyden. Ratkaise tilavuus tiheyden kaavasta. |
| fy1-7-L1-04 | 1800 kg | 3200 kg | `2400/0.75` | Jaoit tiheyden tilavuudella. Mitä yksiköille tapahtuu? | You divided the density by the volume. What happens to the units? | Jaoit tiheyden tilavuudella. Tarkista yksiköt. |
| fy1-7-L1-08 | 56,5 g | 2,26 g | `11.3/5.00` | Jaoit tiheyden tilavuudella. Tarkista, että tuloksen yksikkö on gramma. | You divided the density by the volume. Check that the unit of the result is gram. | Jaoit tiheyden tilavuudella. Tuloksen yksikön pitää olla gramma. |
| fy1-7-L2-02 | 2 kg | 316 kg | `790/2.5` | Jaoit tiheyden tilavuudella. Ratkaise massa ja muunna tilavuus samaan yksikköön kuin tiheydessä. | You divided the density by the volume. Solve for mass and use the same volume unit as in the density. | Jaoit tiheyden tilavuudella. Ratkaise massa. Muuta tilavuus samaan yksikköön kuin tiheydessä. |
| fy1-7-L2-03 | 8900 kg/m³ | 1780 kg/m³ | `89.0/50*1000` | Jaoit massan koko lukemalla upotuksen jälkeen. Siinä on mukana myös vesi. | You divided the mass by the reading after immersion. That includes the water. | Käytit koko lukemaa. Siinä on myös vesi. |
| fy1-7-L2-04 | 788 kg/m³ | 1648 kg/m³ | `412/250*1000` | Massassa on mukana myös pullo. Mikä on pelkän nesteen massa? | The mass includes the bottle. What is the mass of the liquid alone? | Massassa on myös pullo. Mikä on nesteen massa? |
| fy1-7-L2-06 | 920 kg/m³ | 1768 kg/m³ | `176.8/100*1000` | Jaoit yhteismassan tilavuudella. Yhteismassassa on myös mittalasi. Käytä suoran kulmakerrointa. | You divided the total mass by the volume. The total includes the cylinder. Use the slope of the line. | Massassa on myös mittalasi. Käytä suoran kulmakerrointa. |
| fy1-7-L2-07 | 8,9 g/cm³ | 1,486 g/cm³ | `107/72` | Teit saman virheen kuin oppilas. Mitä mittalasin lukema upotuksen jälkeen sisältää? | You made the same mistake as the student. What does the reading after immersion include? | Sama virhe kuin oppilaalla. Mitä toisessa lukemassa on mukana? |
| fy1-7-L2-07 | 8,9 g/cm³ | 1,783 g/cm³ | `107/60` | Jaoit massan veden tilavuudella. Tarvitset kappaleen tilavuuden. | You divided the mass by the volume of the water. You need the volume of the object. | Jaoit veden tilavuudella. Tarvitset kappaleen tilavuuden. |
| fy1-7-L3-01 | 3,32 kertaa | 0,3013 kertaa | `2.70/8.96` | Laskit suhteen väärin päin. Kummalla metallilla on sama massa vie enemmän tilaa? | You formed the ratio the wrong way round. For equal mass, which metal takes up more space? | Suhde on väärin päin. Kumpi metalli vie enemmän tilaa? |
| fy1-7-L3-02 | 4,42 g/cm³ | 5,285 g/cm³ | `(2.70+7.87)/2` | Laskit tiheyksien keskiarvon. Metalleja on eri määrät: laske kokonaismassa ja kokonaistilavuus. | You averaged the densities. The amounts differ: find the total mass and total volume. | Laskit tiheyksien keskiarvon. Metalleja on eri määrät. Laske koko massa ja koko tilavuus. |
| fy1-7-L3-03 | 71 m | 17,76 m | `(500/8.96)/(pi*0.10**2)/100` | Käytit halkaisijaa säteen paikalla. | You used the diameter in place of the radius. | Käytit halkaisijaa. Kaavassa on säde. |
| fy1-7-L3-04 | 11,3 g/cm³ | 9,417 g/cm³ | `113/12.0` | Tämä on oppilaan alkuperäinen tulos. Kuplan tilavuus ei ole kappaleen tilavuutta. | This is the student's original result. The bubble's volume is not part of the object. | Tämä on oppilaan ensimmäinen tulos. Kupla ei ole osa kappaletta. |
| fy1-7-L3-04 | 11,3 g/cm³ | 8,071 g/cm³ | `113/14.0` | Lisäsit kuplan tilavuuden. Kupla syrjäytti vettä kappaleen lisäksi. Pitääkö kuplan tilavuus lisätä vai vähentää? | You added the bubble's volume. The bubble displaced extra water besides the object. Should its volume be added or subtracted? | Lisäsit kuplan tilavuuden. Pitäisikö se vähentää? |
| fy1-7-L3-05 | 39,9 cm³ | 58,04 cm³ | `520/8.96` | Laskit kuin koko kappale olisi kuparia. Kirjoita massalle yhtälö, jossa on molemmat metallit. | You calculated as if the whole piece were copper. Write an equation for the mass with both metals. | Laskit kuin kaikki olisi kuparia. Kirjoita massa molempien metallien avulla. |

## fy1-8

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy1-8-L1-01 | 5 % | 20 % | `4.0/0.2` | Jaoit ajan epävarmuudella. Suhteellinen epävarmuus on epävarmuuden osuus mitatusta arvosta. | You divided the time by the uncertainty. Relative uncertainty is the uncertainty as a share of the measured value. | Jaoit väärin päin. Laske epävarmuuden osuus ajasta. |
| fy1-8-L1-03 | 0,42 m/s | 2,4 m/s | `3.6/1.50` | Jaoit ajan matkalla. Tarkista yksikkö m/s. | You divided the time by the distance. Check the unit m/s. | Jaoit ajan matkalla. Tarkista yksikkö m/s. |
| fy1-8-L1-04 | 0,2 cm | 0,4 cm | `24.4-24.0` | Tämä on koko vaihteluväli. Epävarmuus on sen puolikas. | This is the whole range. The uncertainty is half of it. | Tämä on koko vaihteluväli. Epävarmuus on sen puolikas. |
| fy1-8-L1-05 | 3,2 % | 7,5 % | `0.15/2.00*100` | Vertasit ajan epävarmuutta matkaan. Mihin suureeseen ajan epävarmuutta verrataan? | You compared the time uncertainty with the distance. Which quantity should it be compared with? | Vertasit ajan epävarmuutta matkaan. Mihin sitä pitää verrata? |
| fy1-8-L1-10 | 1,374 km | 0,0686 km | `343*0.2/1000` | Tämä on matka, jonka ääni kulkee epävarmuuden aikana. Kuinka pitkä ajan pitää olla, jotta epävarmuus on siitä enintään 5 %? | This is the distance sound travels during the uncertainty. How long must the time be for the uncertainty to be at most 5 % of it? | Tämä on matka epävarmuuden aikana. Kuinka pitkä ajan pitää olla, että virhe on enintään 5 %? |
| fy1-8-L2-01 | 2,5 % | 5 % | `(8.2-7.8)/8.0*100` | Käytit koko vaihteluväliä. Epävarmuus on sen puolikas. | You used the whole range. The uncertainty is half of it. | Käytit koko vaihteluväliä. Epävarmuus on sen puolikas. |
| fy1-8-L2-02 | 10 % | 6,667 % | `0.20/3.0*100` | Jaoit ajan epävarmuuden matkalla. Laske ensin kulkuaika. | You divided the time uncertainty by the distance. First find the travel time. | Jaoit matkalla. Laske ensin aika. |
| fy1-8-L2-03 | 0,42 m/s | 0,45 m/s | `90/2.0/100` | Käytit vain yhtä riviä. Auto ei välttämättä lähtenyt kohdasta nolla: käytä muutoksia. | You used only one row. The car did not necessarily start at zero: use the changes. | Käytit vain yhtä riviä. Käytä paikan ja ajan muutosta. |
| fy1-8-L2-04 | 16 % | 19,05 % | `(0.500-0.420)/0.420*100` | Vertasit poikkeamaa mitattuun arvoon. Tehtävä kysyy poikkeamaa hypoteesin arvosta. | You compared the difference with the measured value. The task asks for the deviation from the predicted value. | Vertasit mitattuun arvoon. Vertaa hypoteesin arvoon. |
| fy1-8-L3-01 | 0,033 m/s | 0,066 m/s | `0.463-0.397` | Tämä on kulmakertoimien koko erotus. Epävarmuus on sen puolikas. | This is the whole difference of the slopes. The uncertainty is half of it. | Tämä on koko ero. Epävarmuus on sen puolikas. |
| fy1-8-L3-02 | 1,4 K/min | 2,4 K/min | `(80.0-68.0)/5.0` | Tämä on laskunopeus alussa. Kysyttiin, kuinka paljon suurempi se on kuin lopussa. | This is the cooling rate at the start. The question asks how much larger it is than at the end. | Tämä on nopeus alussa. Kysytään eroa loppuun. |
| fy1-8-L3-02 | 1,4 K/min | 7 K/min | `(80.0-68.0)-(52.0-47.0)` | Vertasit lämpötilan muutoksia. Kysyttiin nopeuksien eroa minuuttia kohti. | You compared the temperature changes. The question asks for the difference of the rates per minute. | Vertasit muutoksia. Kysytään eroa minuuttia kohti. |
| fy1-8-L3-03 | 4 toistoa | 5 toistoa | `60/(6*2.0)` | Laitteiden kasaaminen ja testaaminen vie osan ajasta. | Setting up and testing the equipment takes part of the time. | Laitteiden kasaaminen vie osan ajasta. |
| fy1-8-L3-04 | 3,75 | 0,2667 | `0.04/0.15` | Laskit suhteen väärin päin. Kumpaa verrataan kumpaan? | You formed the ratio the wrong way round. Which is compared with which? | Jaoit väärin päin. Kumpaa verrataan kumpaan? |

## fy2-1

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy2-1-L1-02 | 239 J | 251 J | `245+6.0` | Lisäsit kemiallisen energian. Säilyykö kokonaisenergia, jos loppu on suurempi kuin alku? | You added the chemical energy. Is energy conserved if the end total exceeds the start? | Lisäsit energian. Lopussa ei voi olla enemmän energiaa kuin alussa. |
| fy2-1-L1-03 | 200 J | 100 J | `700-300-300` | Tämä on lämpöenergia kohtaan B mennessä. Kysyttiin kohtaa C. | This is the thermal energy up to point B. The question asks about point C. | Tämä on lämpö kohtaan B asti. Kysytään kohtaa C. |
| fy2-1-L1-03 | 200 J | 500 J | `500` | Tämä on liike-energia kohdassa C. Mihin loppu alkuperäisestä energiasta on mennyt? | This is the kinetic energy at C. Where has the rest of the original energy gone? | Tämä on liike-energia kohdassa C. Minne muu energia meni? |
| fy2-1-L1-05 | 510 J | 690 J | `600+90` | Lisäsit kitkan viemän energian. Kasvattaako kitka vai pienentääkö se liike-energiaa? | You added the energy taken by friction. Does friction increase or decrease the kinetic energy? | Lisäsit kitkan energian. Kasvattaako kitka liike-energiaa? |
| fy2-1-L2-01 | 850 J | 5150 J | `3000+2150` | Laskit energiat yhteen. Akun energia jakautuu liike-energiaksi ja lämmöksi. | You added the energies. The battery energy splits into kinetic and thermal energy. | Laskit yhteen. Akun energia jakautuu kahteen osaan. |
| fy2-1-L2-02 | 3 kJ | 1,8 kJ | `2.400-0.60` | Vähensit kitkan viemän energian. Oliko alussa enemmän vai vähemmän energiaa kuin lopun liike-energia? | You subtracted the energy taken by friction. Was there more or less energy at the start than the final kinetic energy? | Vähensit kitkan energian. Oliko alussa enemmän vai vähemmän energiaa? |
| fy2-1-L2-04 | 29000 J | 691000 J | `360e3+331e3` | Laskit energiat yhteen. Veteen siirtynyt energia on osa keittimeen tulleesta energiasta. | You added the energies. The energy to the water is part of the energy into the kettle. | Laskit yhteen. Veden energia on osa tulevasta energiasta. |
| fy2-1-L2-08 | 14,3 % | 28,57 % | `200/700*100` | Laskit osuuden kohtaan C mennessä. Kysyttiin kohtaa B. | You found the share up to point C. The question asks about point B. | Laskit kohtaan C asti. Kysytään kohtaa B. |
| fy2-1-L3-01 | 900 J | 1200 J | `2400-1200` | Jätit kitkan huomiotta. Osa mekaanisesta energiasta on muuttunut lämmöksi ennen kohtaa B. | You ignored friction. Some mechanical energy has become thermal energy before point B. | Unohdit kitkan. Osa energiasta on jo lämpöä kohdassa B. |
| fy2-1-L3-01 | 900 J | 600 J | `2400-1200-600` | Vähensit koko matkan kitkan. Kohtaan B mennessä on kuljettu vasta yksi rinneosa. | You subtracted the friction of the whole run. Only one section has been covered at point B. | Vähensit koko matkan kitkan. Kohdassa B on menty vain yksi osa. |
| fy2-1-L3-02 | 3,36 J | 1,638 J | `5.00*0.8**5` | Tämä on pallolla jäljellä oleva energia. Kysyttiin lämmöksi muuttunutta energiaa. | This is the energy the ball still has. The question asks for the energy turned into heat. | Tämä on jäljellä oleva energia. Kysytään lämmöksi muuttunutta. |

## fy2-2

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy2-2-L1-02 | 2,3 kpl | 0,44 kpl | `4.4/10` | Jaoit levyn energian päivän energialla. Kysyttiin, montako levyä tarvitaan. | You divided the bar's energy by the daily energy. The question asks how many bars are needed. | Jaoit väärin päin. Kysytään levyjen määrää. |
| fy2-2-L1-05 | 100000 kpl | 5 kpl | `5` | Tämä on asteikon välien määrä. Jokainen väli on kymmenkertainen. | This is the number of steps on the scale. Each step is a factor of ten. | Tämä on välien määrä. Jokainen väli on kymmenkertainen. |
| fy2-2-L1-07 | 1200 kJ | 4800 kJ | `2400*100/50` | Pussissa on vähemmän kuin 100 g. Voiko siinä olla enemmän energiaa? | The bag holds less than 100 g. Can it contain more energy? | Pussissa on alle 100 g. Voiko energiaa olla enemmän? |
| fy2-2-L2-01 | 3 MJ | 802,2 MJ | `2.2+800` | Laskit yhteen megajouleja ja kilojouleja. Muunna ne ensin samaan yksikköön. | You added megajoules and kilojoules. Convert to the same unit first. | Laskit yhteen MJ ja kJ. Muuta ensin samaan yksikköön. |
| fy2-2-L2-03 | 6 kJ | 4,5 kJ | `6.0-1.5` | Tämä on lampussa heti lämmöksi muuttuva energia. Mitä valolle tapahtuu huoneessa? | This is the energy that turns to heat in the lamp at once. What happens to the light in the room? | Tämä on lampun lämpö. Mitä valolle tapahtuu huoneessa? |
| fy2-2-L2-05 | 7,3 km | 4,045 km | `(300+400+190)/220` | Laskit yhteen energiat sataa grammaa kohti. Ota huomioon, montako grammaa kutakin syödään. | You added the energies per 100 g. Take into account how many grams of each are eaten. | Laskit 100 gramman energiat. Huomioi, montako grammaa syödään. |
| fy2-2-L2-06 | 2,5 MJ | 1,651 MJ | `(0.85+1200+450)/1000` | Laskit luvut yhteen eri yksiköissä, kuten oppilas. Muunna jokainen ensin samaan yksikköön. | You added numbers in different units, like the student. Convert each to the same unit first. | Sama virhe kuin oppilaalla. Muuta ensin samaan yksikköön. |
| fy2-2-L3-01 | 6 kpl | 5 kpl | `5` | Pyöristit alaspäin. Riittääkö näin monta yksikköä kattamaan koko kulutuksen? | You rounded down. Are this many units enough to cover the whole consumption? | Pyöristit alaspäin. Riittääkö määrä? |
| fy2-2-L3-02 | 3200 kpl | 5139 kpl | `370e3/72` | Käytit koko reaktorin energiaa. Osa siitä muuttuu sähköksi eikä päädy mereen. | You used all the reactor's energy. Part of it becomes electricity and does not reach the sea. | Käytit koko energiaa. Osa muuttuu sähköksi. |
| fy2-2-L3-02 | 3200 kpl | 1944 kpl | `140e3/72` | Käytit sähköksi muuttuvaa energiaa. Kysyttiin mereen siirtyvää. | You used the energy turned into electricity. The question asks for the energy going to the sea. | Käytit sähkön energiaa. Kysytään mereen menevää. |

## fy2-3

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy2-3-L1-01 | 2000 W | 16200000 W | `1.80e5*90.0` | Kerroit energian ajalla. Teho kertoo, kuinka paljon energiaa muuntuu sekunnissa. | You multiplied energy by time. Power tells how much energy is converted per second. | Kerroit energian ja ajan. Teho on energia sekuntia kohti. |
| fy2-3-L1-02 | 40 J | 1,6 J | `8.0/5.0` | Jaoit tehon ajalla. Ratkaise energia tehon määritelmästä. | You divided power by time. Solve the definition of power for energy. | Jaoit tehon ajalla. Ratkaise energia tehon kaavasta. |
| fy2-3-L1-04 | 1500 W | 500 W | `500` | Luit loivempaa suoraa. Kysytään laitetta, jonka suora nousee jyrkemmin. | You read the less steep line. The question is about the device with the steeper line. | Luit loivempaa suoraa. Lue jyrkempi suora. |
| fy2-3-L1-05 | 3 kWh | 0,75 kWh | `1.5/2.0` | Jaoit tehon ajalla. Kilowattitunti on kilowatti kertaa tunti. | You divided power by time. A kilowatt-hour is a kilowatt times an hour. | Jaoit tehon ajalla. kWh = kW kertaa h. |
| fy2-3-L1-08 | 30 kW | 1,8 kW | `3.6/2.0` | Jaoit megajoulet minuuteilla. Muunna aika ja energia SI-yksiköihin. | You divided megajoules by minutes. Convert time and energy to SI units. | Jaoit MJ minuuteilla. Muuta ensin sekunneiksi ja jouleiksi. |
| fy2-3-L1-10 | 3 | 0,3333 | `1/3` | Laskit suhteen väärin päin. Kumman laitteen suora on jyrkempi? | You formed the ratio the wrong way round. Whose line is steeper? | Jaoit väärin päin. Kumman suora on jyrkempi? |
| fy2-3-L2-01 | 3 € | 180 € | `6.0*150*0.20` | Käytit aikaa minuutteina. Kilowattitunnissa aika on tunteina. | You used the time in minutes. A kilowatt-hour uses hours. | Käytit minuutteja. kWh:ssa aika on tunteina. |
| fy2-3-L2-01 | 3 € | 15 € | `6.0*2.5` | Tämä on kulutettu energia kilowattitunteina. Kysyttiin hintaa. | This is the energy used in kilowatt-hours. The question asks for the cost. | Tämä on energia. Kysytään hintaa. |
| fy2-3-L2-02 | 54000 J | 900 J | `15*60` | Kerroit minuuttien määrällä. Kuinka monta sekuntia tunnissa on? | You multiplied by the number of minutes. How many seconds are there in an hour? | Kerroit 60:llä. Montako sekuntia tunnissa on? |
| fy2-3-L2-03 | 1200 W | 8 W | `0.40*20` | Kerroit energian ajalla. Tarkista, mikä yksikkö tulolle tulee. Onko se tehon yksikkö? | You multiplied energy by time. Check the unit of the product. Is it a unit of power? | Kerroit energian ja ajan. Tarkista yksikkö. Onko se tehon yksikkö? |
| fy2-3-L2-04 | 79 kWh | 13,14 kWh | `1.5*8760/1000` | Tämä on yhden valon kulutus. Montako valoa kaupassa on? | This is the consumption of one light. How many lights are there? | Tämä on yhden valon kulutus. Montako valoa on? |
| fy2-3-L3-01 | 15 € | 17,52 € | `60*4.0*365/1000*0.20` | Tämä on vanhan lampun sähkölasku. Kysyttiin säästöä. | This is the cost of the old lamp. The question asks for the saving. | Tämä on vanhan lampun hinta. Kysytään säästöä. |
| fy2-3-L3-01 | 15 € | 2,336 € | `8.0*4.0*365/1000*0.20` | Tämä on LED-lampun sähkölasku. Kysyttiin säästöä vanhaan verrattuna. | This is the cost of the LED lamp. The question asks for the saving compared with the old one. | Tämä on LED-lampun hinta. Kysytään säästöä. |
| fy2-3-L3-03 | 100 km | 18,4 km | `2.3*8.0` | Tämä on ladattu energia kilowattitunteina. Kysyttiin matkaa. | This is the charged energy in kilowatt-hours. The question asks for the distance. | Tämä on energia. Kysytään matkaa. |
| fy2-3-L3-04 | 2,8 GWh | 2 GWh | `(-500+200+600+800+800+400-100-200)/1000` | Otit mukaan myös tunnit, joina tuotanto ylittää kulutuksen. Laske vain vaje. | You included hours when production exceeds consumption. Count only the shortfall. | Laske vain tunnit, joina sähköä puuttuu. |
| fy2-3-L3-05 | 43 € | 149,2 € | `(100*8760/1000-130)*0.20` | Oletit, että kompressori käy koko ajan. Määritä taulukosta, kuinka suuren osan ajasta se käy. | You assumed the compressor runs all the time. Use the table to find the share of time it runs. | Kompressori ei käy koko ajan. Katso taulukosta, kuinka suuren osan ajasta. |
| fy2-3-L3-05 | 43 € | 69,2 € | `100*47/119*8760/1000*0.20` | Tämä on vanhan jääkaapin sähkölasku. Kysyttiin säästöä. | This is the cost of the old fridge. The question asks for the saving. | Tämä on vanhan jääkaapin hinta. Kysytään säästöä. |
| fy2-3-L3-06 | −40 snt | 120 snt | `2.0*4*15` | Käytit positiivista hintaa. Kohdassa b) markkinahinta on negatiivinen. | You used the positive price. In part b) the market price is negative. | Käytit väärää hintaa. Kohdassa b) hinta on negatiivinen. |

## fy2-4

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy2-4-L1-01 | 85 % | 117,6 % | `400/340*100` | Hyötysuhde ei voi olla yli 100 %. Kumpi energia on otettu ja kumpi saatu? | Efficiency cannot exceed 100 %. Which energy is taken in and which is obtained? | Hyötysuhde ei voi olla yli 100 %. Kumpi energia menee sisään? |
| fy2-4-L1-02 | 30 % | 333,3 % | `8.0/2.4*100` | Hyötysuhde ei voi olla yli 100 %. Tarkista, kumpi teho kuuluu osoittajaan. | Efficiency cannot exceed 100 %. Check which power goes on top. | Hyötysuhde ei voi olla yli 100 %. Kumpi teho on jaettava? |
| fy2-4-L1-03 | 3 W | 12 W | `60/5.0` | Jaoit tehon prosenttiluvulla. Valoteho on osa otetusta tehosta. | You divided the power by the percentage. The light power is a share of the input power. | Jaoit prosenttiluvulla. Valoteho on osa otetusta tehosta. |
| fy2-4-L1-03 | 3 W | 57 W | `60*0.95` | Tämä on häviöteho. Kysyttiin valotehoa. | This is the loss power. The question asks for the light power. | Tämä on häviöteho. Kysytään valotehoa. |
| fy2-4-L1-04 | 2000 J | 1620 J | `1800*0.90` | Kerroit hyötyenergian hyötysuhteella. Pitääkö otetun energian olla suurempi vai pienempi kuin hyötyenergian? | You multiplied the useful energy by the efficiency. Should the input be larger or smaller than the useful energy? | Kerroit hyötysuhteella. Onko otettu energia suurempi vai pienempi? |
| fy2-4-L1-05 | 4 kJ | 1 kJ | `5.0*0.20` | Tämä on hyötyenergia. Kysyttiin häviöitä. | This is the useful energy. The question asks for the losses. | Tämä on hyötyenergia. Kysytään häviöitä. |
| fy2-4-L1-07 | 9 kJ | 63 kJ | `36+27` | Laskit energiat yhteen. Liike-energia on osa akusta otetusta energiasta. | You added the energies. The kinetic energy is part of the battery energy. | Laskit yhteen. Liike-energia on osa akun energiaa. |
| fy2-4-L1-08 | 200 kW | 162 kW | `180*0.90` | Kerroit annetun tehon hyötysuhteella. Pitääkö otetun tehon olla suurempi vai pienempi? | You multiplied the output power by the efficiency. Should the input be larger or smaller? | Kerroit hyötysuhteella. Onko otettu teho suurempi vai pienempi? |
| fy2-4-L2-01 | 96 kJ | 120 kJ | `1.0*120` | Tämä on moottorin ottama energia. Osa siitä menee häviöihin. | This is the energy taken by the motor. Part of it is lost. | Tämä on otettu energia. Osa menee hukkaan. |
| fy2-4-L2-01 | 96 kJ | 1,6 kJ | `0.80*1.0*2.0` | Kerroit tehon minuuteilla. Muunna aika sekunneiksi. | You multiplied the power by minutes. Convert the time to seconds. | Käytit minuutteja. Muuta aika sekunneiksi. |
| fy2-4-L2-02 | 54 W | 2,7 W | `9.0*0.30` | Tämä on lamppujen valoteho. Kysyttiin hehkulampun ottamaa tehoa. | This is the light power of the lamps. The question asks for the input power of the incandescent lamp. | Tämä on valoteho. Kysytään hehkulampun ottamaa tehoa. |
| fy2-4-L2-02 | 54 W | 1,5 W | `9.0*0.05/0.30` | Vaihdoit hyötysuhteet keskenään. Kumman lampun pitää ottaa enemmän tehoa? | You swapped the efficiencies. Which lamp must take more power? | Vaihdoit hyötysuhteet. Kumpi lamppu ottaa enemmän tehoa? |
| fy2-4-L2-03 | 0,228 kWh | 0,24 kWh | `60*4.0/1000` | Tämä on koko otettu sähköenergia. Osa siitä muuttuu valoksi. | This is the whole electrical energy taken in. Part of it becomes light. | Tämä on koko energia. Osa muuttuu valoksi. |
| fy2-4-L2-03 | 0,228 kWh | 0,012 kWh | `60*4.0/1000*0.05` | Tämä on valoksi muuttuva energia. Kysyttiin lämmöksi muuttuvaa. | This is the energy that becomes light. The question asks for the heat. | Tämä on valon energia. Kysytään lämpöä. |
| fy2-4-L2-04 | 45 kW | 60 kW | `15/0.25` | Tämä on moottorin ottama teho. Kysyttiin häviötehoa. | This is the input power of the engine. The question asks for the loss power. | Tämä on otettu teho. Kysytään häviötehoa. |
| fy2-4-L2-04 | 45 kW | 3,75 kW | `15*0.25` | Kerroit hyötytehon hyötysuhteella. Laske ensin, kuinka suuren tehon moottori ottaa. | You multiplied the useful power by the efficiency. First find the input power. | Laske ensin, paljonko tehoa moottori ottaa. |
| fy2-4-L2-05 | 4,3 kertaa | 0,9643 kertaa | `2.7/2.8` | Vertasit valotehoja. Kysyttiin hyötysuhteiden suhdetta. | You compared the light powers. The question asks for the ratio of efficiencies. | Vertasit valotehoja. Kysytään hyötysuhteita. |
| fy2-4-L2-09 | 25 % | 33,33 % | `2/6*100` | Jaoit hyötyenergian häviöillä. Hyötysuhteessa verrataan moottoriin tulevaan energiaan. | You divided the useful energy by the losses. Efficiency compares with the energy going in. | Jaoit häviöillä. Vertaa tulevaan energiaan. |
| fy2-4-L2-09 | 25 % | 75 % | `6/8*100` | Tämä on häviöiden osuus. Kysyttiin hyötysuhdetta. | This is the share of losses. The question asks for the efficiency. | Tämä on häviöiden osuus. Kysytään hyötysuhdetta. |
| fy2-4-L3-01 | 150 kJ | 100 kJ | `200/2` | Puolitit pumpun B suurimman häviön. Vertaa myös pumpun A häviöitä. | You halved the largest loss of pump B. Compare pump A's losses too. | Katsoit vain pumppua B. Vertaa myös pumppua A. |
| fy2-4-L3-02 | 2083 s | 416,7 s | `0.50e6/1200` | Käytit paneeliin osuvaa tehoa. Kaikki säteily ei muutu sähköksi. | You used the power hitting the panel. Not all radiation becomes electricity. | Käytit säteilytehoa. Kaikki ei muutu sähköksi. |
| fy2-4-L3-03 | 72,22 % | 65 % | `90-25` | Vähensit hyötysuhteet. Kysyttiin säästyvää osuutta otetusta energiasta: laske, paljonko uusi moottori ottaa. | You subtracted the efficiencies. Find how much energy the new motor takes in. | Vähensit hyötysuhteet. Laske, paljonko uusi moottori ottaa. |
| fy2-4-L3-03 | 72,22 % | 27,78 % | `25/90*100` | Tämä on uuden moottorin ottaman energian osuus vanhaan verrattuna. Kysyttiin säästöä. | This is the new motor's input as a share of the old. The question asks for the saving. | Tämä on uuden moottorin kulutus. Kysytään säästöä. |
| fy2-4-L3-04 | 3,1 kertaa | 11,29 kertaa | `6.0*32/17` | Vertasit megajouleja kilowattitunteihin. Muunna samaan yksikköön. | You compared megajoules with kilowatt-hours. Convert to the same unit. | Vertasit MJ ja kWh. Muuta samaan yksikköön. |
| fy2-4-L3-05 | 6,9 kWh | 9,855 kWh | `9.0*3.0*365/1000` | Tämä on koko vuoden sähköenergia. Lampussa vain osa siitä muuttuu lämmöksi. | This is the whole year's electrical energy. Only part of it becomes heat in the lamp. | Tämä on koko vuoden energia. Lampussa vain osa muuttuu lämmöksi. |

## fy2-5

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy2-5-L1-01 | 86 MJ | 21,5 MJ | `43/2.0` | Jaoit lämpöarvon massalla. Mitä lämpöarvon yksikkö MJ/kg kertoo? | You divided the heating value by the mass. What does the unit MJ/kg tell you? | Jaoit lämpöarvon massalla. Mitä MJ/kg tarkoittaa? |
| fy2-5-L1-02 | 96 MJ | 86 MJ | `43*2.0` | Luit väärää pylvästä. Kattilassa poltetaan maakaasua. | You read the wrong bar. The boiler burns natural gas. | Luit väärän pylvään. Kattilassa palaa maakaasu. |
| fy2-5-L1-03 | 310000 MJ | 461,5 MJ | `12000/26` | Jaoit massan lämpöarvolla. Tarkista yksiköt: tuloksen pitää olla megajouleja. | You divided the mass by the heating value. Check the units: the result must be in megajoules. | Jaoit väärin. Tuloksen yksikön pitää olla MJ. |
| fy2-5-L1-07 | 15 kg | 4335 kg | `255*17` | Kerroit energian lämpöarvolla. Ratkaise massa yhtälöstä E = Hm. | You multiplied energy by the heating value. Solve E = Hm for the mass. | Kerroit. Ratkaise massa kaavasta E = Hm. |
| fy2-5-L1-08 | 40 kWh | 518,4 kWh | `144*3.6` | Kerroit muuntokertoimella. Onko kilowattitunti suurempi vai pienempi yksikkö kuin megajoule? | You multiplied by the conversion factor. Is a kilowatt-hour a larger or smaller unit than a megajoule? | Kerroit. Onko kWh suurempi vai pienempi yksikkö kuin MJ? |
| fy2-5-L2-02 | 42 kg | 23,89 kg | `43/1.8` | Jaoit lämpöarvon energialla. Tarkista, mikä yksikkö tulokselle tulee. | You divided the heating value by the energy. Check what unit the result gets. | Jaoit väärin päin. Tarkista, mikä yksikkö tulokselle tulee. |
| fy2-5-L2-03 | 580 MJ | 680 MJ | `17*40` | Tämä on polttoaineesta vapautuva energia. Kattila ei saa sitä kaikkea hyödyksi. | This is the energy released by the fuel. The boiler does not turn all of it into useful heat. | Tämä on vapautuva energia. Kaikki ei tule hyödyksi. |
| fy2-5-L2-03 | 580 MJ | 800 MJ | `17*40/0.85` | Jaoit hyötysuhteella. Voiko hyötyenergia olla suurempi kuin vapautunut energia? | You divided by the efficiency. Can the useful energy exceed the energy released? | Jaoit hyötysuhteella. Voiko hyötyenergiaa olla enemmän kuin vapautui? |
| fy2-5-L2-04 | 4,5 kg | 1,116 kg | `48/43` | Jätit hyötysuhteen huomiotta. Moottori tarvitsee enemmän polttoaine-energiaa kuin hyötyenergiaa. | You ignored the efficiency. The engine needs more fuel energy than useful energy. | Unohdit hyötysuhteen. Polttoaineesta tarvitaan enemmän energiaa. |
| fy2-5-L2-04 | 4,5 kg | 0,2791 kg | `48*0.25/43` | Kerroit hyötysuhteella. Kumpi on suurempi, polttoaineen energia vai hyötyenergia? | You multiplied by the efficiency. Which is larger, fuel energy or useful energy? | Kerroit hyötysuhteella. Kumpi energia on suurempi? |
| fy2-5-L2-05 | 5,6 kg | 19,23 kg | `200/10.4` | Tämä on kostean puun massa. Kysyttiin, kuinka paljon enemmän sitä tarvitaan. | This is the mass of the damp wood. The question asks how much more of it is needed. | Tämä on kostean puun massa. Kysytään eroa. |
| fy2-5-L2-05 | 5,6 kg | 13,61 kg | `200/14.7` | Tämä on kuivan puun massa. Laske myös kostean ja vertaa. | This is the mass of the dry wood. Calculate the damp one too and compare. | Tämä on kuivan puun massa. Laske myös kostea ja vertaa. |
| fy2-5-L2-09 | 34,4 kg | 516 kg | `43*12` | Tämä on bensiinistä vapautuva energia megajouleina. Kysyttiin puun massaa. | This is the energy from the petrol in megajoules. The question asks for the mass of wood. | Tämä on bensiinin energia. Kysytään puun massaa. |
| fy2-5-L2-09 | 34,4 kg | 4,186 kg | `12*15/43` | Käänsit lämpöarvojen suhteen. Tarvitaanko puuta enemmän vai vähemmän kuin bensiiniä? | You inverted the ratio of heating values. Is more or less wood needed than petrol? | Suhde on väärin päin. Tarvitaanko puuta enemmän vai vähemmän? |
| fy2-5-L3-01 | 5 kg | 8 kg | `120/15` | Tämä on puun massa. Kysyttiin, kuinka paljon enemmän puuta kuin öljyä tarvitaan. | This is the mass of wood. The question asks how much more wood than oil is needed. | Tämä on puun massa. Kysytään eroa öljyyn. |
| fy2-5-L3-02 | 3,6 päivän annosta | 43,2 päivän annosta | `18*2.4` | Tämä on ruoan energia megajouleina. Montako päivän annosta se on? | This is the energy of the food in megajoules. How many daily portions is it? | Tämä on ruoan energia. Montako päivän annosta se on? |
| fy2-5-L3-03 | 35 MW | 100 MW | `10*36000/3600` | Tämä on polttoaineesta vapautuva teho. Kaikki ei muutu sähköksi. | This is the power released by the fuel. Not all of it becomes electricity. | Tämä on polton teho. Kaikki ei muutu sähköksi. |
| fy2-5-L3-04 | 3300 kg | 2816 kg | `13300*3.6/17` | Jätit kattilan hyötysuhteen huomiotta. | You ignored the efficiency of the boiler. | Unohdit hyötysuhteen. |
| fy2-5-L3-04 | 3300 kg | 2394 kg | `13300*3.6*0.85/17` | Kerroit hyötysuhteella. Pelletistä pitää vapautua enemmän energiaa kuin talo saa. | You multiplied by the efficiency. The pellets must release more energy than the house receives. | Kerroit hyötysuhteella. Pelleteistä pitää vapautua enemmän. |
| fy2-5-L3-05 | 940 kg | 282,4 kg | `36000/15-36000/17` | Jätit kattiloiden hyötysuhteet huomiotta. Ne ovat erilaiset. | You ignored the boiler efficiencies. They are different. | Unohdit hyötysuhteet. Ne ovat erilaiset. |

## fy2-6

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy2-6-L1-01 | 420 MWh | 17,5 MWh | `2.5*7` | Käytit aikaa vuorokausina. Megawattitunnissa aika on tunteina. | You used the time in days. A megawatt-hour uses hours. | Käytit päiviä. MWh:ssa aika on tunteina. |
| fy2-6-L1-02 | 960 MWh | 15 MWh | `120/8.0` | Jaoit tehon ajalla. Ratkaise energia tehon määritelmästä. | You divided power by time. Solve the definition of power for energy. | Jaoit tehon ajalla. Ratkaise energia. |
| fy2-6-L1-05 | 14 kWh | 1,143 kWh | `4.0/3.5` | Jaoit tehon ajalla. Kilowattitunti on kilowatti kertaa tunti. | You divided power by time. A kilowatt-hour is a kilowatt times an hour. | Jaoit tehon ajalla. kWh = kW kertaa h. |
| fy2-6-L2-01 | 70 GWh | 219 GWh | `25*8760/1000` | Käytit nimellistehoa. Puisto ei tuota täydellä teholla koko vuotta. | You used the rated power. The park does not run at full power all year. | Käytit nimellistehoa. Puisto ei tuota aina täysillä. |
| fy2-6-L2-05 | 23 prosenttiyksikköä | 25 prosenttiyksikköä | `20.0/80.0*100` | Tämä on tuulivoiman osuus jälkimmäisenä vuonna. Kysyttiin osuuden muutosta. | This is wind power's share in the later year. The question asks for the change in share. | Tämä on osuus toisena vuonna. Kysytään muutosta. |
| fy2-6-L2-05 | 23 prosenttiyksikköä | 18,5 prosenttiyksikköä | `20.0-1.5` | Tämä on energian muutos terawattitunteina. Kysyttiin osuuden muutosta prosenttiyksiköinä. | This is the change in energy in terawatt-hours. The question asks for the change in share in percentage points. | Tämä on energian muutos. Kysytään osuuden muutosta. |
| fy2-6-L2-06 | 33 % | 28,54 % | `150e3/8760/60*100` | Tämä on puiston B luku. Suurin energia ei kerro parasta hyödyntämistä: vertaa kaikkia kolmea. | This is park B's figure. The most energy does not mean the best use: compare all three. | Tämä on puisto B. Vertaa kaikkia kolmea. |
| fy2-6-L2-08 | 2,3 GW | 1,605 GW | `14.1*1000/8784` | Luit väärää pylvästä. Kysytään tuulivoimaa. | You read the wrong bar. The question is about wind power. | Luit väärän pylvään. Kysytään tuulivoimaa. |
| fy2-6-L3-01 | 7,1 GW | 7,5 GW | `11-3.5` | Jätit tuulivoiman pois. Se tuottaa hieman, vaikka tuuli on heikko. | You left out wind power. It produces a little even in weak wind. | Unohdit tuulivoiman. Se tuottaa vähän. |
| fy2-6-L3-01 | 7,1 GW | −1,5 GW | `11-3.5-9.0` | Käytit tuulivoiman nimellistehoa. Kuinka suuren osan siitä voimalat nyt tuottavat? | You used wind's rated power. What share of it are the turbines producing now? | Käytit nimellistehoa. Kuinka paljon voimalat nyt tuottavat? |
| fy2-6-L3-02 | 2,7 kertaa | 0,3667 kertaa | `0.33/0.90` | Laskit suhteen väärin päin. Kumpi tuottaa enemmän? | You formed the ratio the wrong way round. Which produces more? | Jaoit väärin päin. Kumpi tuottaa enemmän? |
| fy2-6-L3-03 | 13 GW | 14,55 GW | `1600/0.11/1000` | Oletit, että Olkiluoto 3 tuottaa nimellisteholla koko vuoden. | You assumed Olkiluoto 3 runs at rated power all year. | Myöskään Olkiluoto 3 ei tuota aina täysillä. |
| fy2-6-L3-04 | 6,7 GW | 7,1 GW | `10.6-3.5` | Vähensit vain ydinvoiman. Tuulivoima kattaa myös osan, ja se vaihtelee päivittäin. | You subtracted only nuclear power. Wind also covers part, and it varies daily. | Unohdit tuulivoiman. Se vaihtelee päivittäin. |
| fy2-6-L3-05 | 17 €/MWh | 415,1 €/MWh | `120e6/289080` | Jaoit kustannuksen yhden vuoden energialla. Voimala toimii koko käyttöikänsä. | You divided the cost by one year's energy. The plant runs for its whole lifetime. | Jaoit yhden vuoden energialla. Voimala toimii monta vuotta. |

## fy2-7

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy2-7-L1-01 | 480 MWh | 20 MWh | `500*0.040` | Tämä on häviöenergia. Kysyttiin perille tulevaa. | This is the energy lost. The question asks for the energy delivered. | Tämä on häviö. Kysytään perille tulevaa. |
| fy2-7-L1-02 | 32,4 MWh | 14,4 MWh | `0.04*360` | Luit sähköverkon häviön. Kysytään kaukolämpöverkkoa. | You read the loss of the electricity grid. The question is about district heating. | Luit sähköverkon luvun. Kysytään kaukolämpöä. |
| fy2-7-L1-03 | 96 % | 104,2 % | `80.0/76.8*100` | Hyötysuhde ei voi olla yli 100 %. Kumpi energia on lähtevä? | Efficiency cannot exceed 100 %. Which energy is the one sent out? | Hyötysuhde ei voi olla yli 100 %. Kumpi energia lähtee? |
| fy2-7-L1-04 | 120 MW | 5 MW | `125*0.040` | Tämä on häviöteho. Kysyttiin perille tulevaa tehoa. | This is the loss power. The question asks for the power delivered. | Tämä on häviö. Kysytään perille tulevaa tehoa. |
| fy2-7-L1-07 | 4,8 % | 95,2 % | `238/250*100` | Tämä on perille tulevan energian osuus. Kysyttiin häviön osuutta. | This is the share delivered. The question asks for the share lost. | Tämä on perille tulevan osuus. Kysytään häviötä. |
| fy2-7-L2-01 | 150 MWh | 120 MWh | `0.20*600` | Laskit häviön perille tulleesta energiasta. Häviöprosentti lasketaan lähtevästä energiasta. | You took the loss share of the delivered energy. The loss percentage is of the energy sent. | Häviö lasketaan lähtevästä energiasta, ei perille tulevasta. |
| fy2-7-L2-02 | 1500 MWh | 960 MWh | `1.20*0.80*1000` | Kerroit hyötysuhteella. Pitääkö verkkoon syöttää enemmän vai vähemmän kuin tarvitaan? | You multiplied by the efficiency. Must more or less be fed in than is needed? | Kerroit hyötysuhteella. Pitääkö syöttää enemmän vai vähemmän? |
| fy2-7-L2-04 | 1200 kWh | 960 kWh | `40.0*24` | Jätit verkon häviön huomiotta. | You ignored the network loss. | Unohdit verkon häviön. |
| fy2-7-L2-04 | 1200 kWh | 768 kWh | `40.0*0.80*24` | Kerroit hyötysuhteella. Laitoksen pitää syöttää enemmän kuin rakennus saa. | You multiplied by the efficiency. The plant must feed in more than the building receives. | Kerroit hyötysuhteella. Laitoksen pitää syöttää enemmän. |
| fy2-7-L2-05 | 9,62 % | 10,65 % | `255/2395*100` | Vertasit häviötä perille tulleeseen energiaan. Kysyttiin osuutta syötetystä. | You compared the loss with the delivered energy. The question asks for the share of the energy fed in. | Vertasit väärään lukuun. Vertaa syötettyyn energiaan. |
| fy2-7-L2-09 | 12,5 MWh | 22,5 MWh | `250*0.09` | Tämä on kaukolämpöverkon häviö. Kysyttiin, kuinka paljon enemmän se on kuin sähköverkossa. | This is the district heating loss. The question asks how much more it is than in the grid. | Tämä on kaukolämmön häviö. Kysytään eroa. |
| fy2-7-L2-09 | 12,5 MWh | 10 MWh | `250*0.04` | Tämä on sähköverkon häviö. Laske myös kaukolämpöverkon ja vertaa. | This is the grid loss. Calculate the district heating loss too and compare. | Tämä on sähköverkon häviö. Laske myös toinen. |
| fy2-7-L3-01 | 21 MWh | 18 MWh | `(0.090-0.060)*600` | Laskit häviöprosentit asiakkaiden energiasta. Häviö lasketaan verkkoon lähtevästä energiasta. | You took the loss percentages of the customers' energy. The loss is a share of the energy sent. | Häviö lasketaan lähtevästä energiasta. |
| fy2-7-L3-03 | 66 kpl | 1314 kpl | `150*8760/1000` | Tämä on vuoden häviöenergia megawattitunteina. Kysyttiin talojen määrää. | This is the yearly loss in megawatt-hours. The question asks for the number of houses. | Tämä on häviö vuodessa. Kysytään talojen määrää. |
| fy2-7-L3-04 | 6,6 MWh | 6 MWh | `0.50*2.4*5000/1000` | Tämä on talon säästö. Lämpölaitoksen pitää syöttää myös verkon häviö. | This is the saving in the house. The plant also has to supply the network loss. | Tämä on talon säästö. Laitos syöttää myös häviön. |
| fy2-7-L3-05 | 4,1 % | 3,675 % | `(1.5+3.5+4.2+5.5)/4` | Laskit häviöprosenttien keskiarvon. Jaksoilla siirtyy eri määrä energiaa. | You averaged the loss percentages. Different amounts of energy are transferred in the periods. | Laskit prosenttien keskiarvon. Jaksoilla on eri määrä energiaa. |

## fy2-8

| Tehtävä | Oikea | Opiskelija vastasi | Lasku | fi | en | fi-easy |
|---|---|---|---|---|---|---|
| fy2-8-L1-01 | 72 kg | 125 kg | `3000/24` | Jaoit energian päästökertoimella. Tarkista yksiköt g/kWh ja kWh. | You divided the energy by the emission factor. Check the units g/kWh and kWh. | Jaoit väärin. Tarkista yksiköt. |
| fy2-8-L1-03 | 220 g | 1,5 g | `18/12` | Jaoit energian päästökertoimella. Päästö saadaan kertoimen ja energian avulla niin, että kWh supistuu. | You divided the energy by the factor. Combine them so that kWh cancels. | Jaoit väärin. kWh:n pitää supistua. |
| fy2-8-L1-04 | 12 kertaa | 0,08367 kertaa | `41/490` | Laskit suhteen väärin päin. Kummalla on suurempi päästö? | You formed the ratio the wrong way round. Which has the larger emissions? | Jaoit väärin päin. Kummalla on suurempi päästö? |
| fy2-8-L1-05 | 1,2 kg | 1,968 kg | `820*2.4/1000` | Luit väärää pylvästä. Sähkö tuotetaan maakaasulla. | You read the wrong bar. The electricity is produced from natural gas. | Luit väärän pylvään. Sähkö tehdään maakaasulla. |
| fy2-8-L1-09 | 5,17 kg | 94 kg | `47*2.0` | Tämä on vapautuva energia megajouleina. Kysyttiin hiilidioksidin massaa. | This is the energy released in megajoules. The question asks for the mass of carbon dioxide. | Tämä on energia. Kysytään päästön massaa. |
| fy2-8-L2-03 | 24000 kWh | 5880 kWh | `490*12` | Kerroit päästön päästökertoimella. Ratkaise energia yhtälöstä m = eE ja tarkista yksiköt. | You multiplied the emissions by the factor. Solve m = eE for the energy and check units. | Kerroit. Ratkaise energia kaavasta m = eE. |
| fy2-8-L2-04 | 250 g/kWh | 19,17 g/kWh | `69/3.6` | Muunsit väärään suuntaan. Syntyykö kilowattituntia kohti enemmän vai vähemmän päästöä kuin megajoulea kohti? | You converted the wrong way. Is there more or less emission per kilowatt-hour than per megajoule? | Muunsit väärään suuntaan. kWh on suurempi kuin MJ. |
| fy2-8-L2-05 | 2,3 ppm/a | 34 ppm/a | `414-380` | Tämä on muutos koko jaksolla. Kysyttiin muutosta vuodessa. | This is the change over the whole period. The question asks for the change per year. | Tämä on koko muutos. Kysytään muutosta vuodessa. |
| fy2-8-L2-06 | 26 % | 16 % | `61-45` | Tämä on päästöjen muutos miljoonina tonneina. Kysyttiin prosentteina. | This is the change in millions of tonnes. The question asks for a percentage. | Tämä on muutos tonneina. Kysytään prosentteja. |
| fy2-8-L2-06 | 26 % | 35,56 % | `16/45*100` | Vertasit muutosta loppuarvoon. Mistä arvosta pieneneminen lasketaan? | You compared the change with the final value. Which value is the decrease measured from? | Vertaa alkuarvoon, ei loppuarvoon. |
| fy2-8-L2-09 | 6,6 t | 16,4 t | `820*20000/1e6` | Tämä on kivihiilen päästö. Kysyttiin, kuinka paljon päästö pienenisi. | This is the emission with coal. The question asks how much it would fall. | Tämä on kivihiilen päästö. Kysytään pienenemistä. |
| fy2-8-L2-09 | 6,6 t | 9,8 t | `490*20000/1e6` | Tämä on maakaasun päästö. Vertaa sitä nykyiseen. | This is the emission with gas. Compare it with the current one. | Tämä on kaasun päästö. Vertaa nykyiseen. |
| fy2-8-L2-10 | 2,9 kg | 0,1763 kg | `35.26*5.0/1000` | Käytit toisen maan päästökerrointa. Vastauskenttään tulee Puolan arvo. | You used another country's factor. The answer box asks for Poland. | Käytit väärää maata. Kysytään Puolaa. |
| fy2-8-L3-02 | 50 kertaa | 0,02 kertaa | `2.0/100` | Laskit suhteen väärin päin. Kumpi tarvitsee enemmän maata? | You formed the ratio the wrong way round. Which needs more land? | Jaoit väärin päin. Kumpi vie enemmän maata? |
| fy2-8-L3-03 | 4,1 kertaa | 0,1658 kertaa | `6.0*32*69/(30*36*74)` | Vertasit auton päästöä koko bussin päästöön. Kysyttiin päästöä matkustajaa kohti. | You compared the car with the whole bus. The question asks for emissions per passenger. | Vertasit koko bussiin. Laske yhtä matkustajaa kohti. |
| fy2-8-L3-05 | 53 % | 47,26 % | `24680/52220*100` | Tämä on jäljelle jäävien päästöjen osuus. Kysyttiin vähennystä. | This is the share of emissions that remains. The question asks for the reduction. | Tämä on jäljelle jäävä osuus. Kysytään vähennystä. |
| fy2-8-L3-06 | −77 % | −329,5 % | `(57.47-246.82)/57.47*100` | Vertasit muutosta loppuarvoon. Suhteellinen muutos lasketaan alkuarvosta. | You compared the change with the final value. Relative change is measured from the initial value. | Vertaa alkuarvoon, ei loppuarvoon. |
| fy2-8-L3-06 | −77 % | −189,3 % | `57.47-246.82` | Tämä on muutos yksikössä g/kWh. Kysyttiin suhteellista muutosta. | This is the change in g/kWh. The question asks for the relative change. | Tämä on muutos grammoina. Kysytään prosentteja. |

## Rinnakkaiset haarat

PR #1519 (FY1) ei muuta yhtään `exercises.json`-tiedostoa. PR #1767 (FY2) muuttaa fy2-7:n `exercises.json`-tiedostosta vain tekstiä (kaksi palautetta ja tehtävän fy2-7-L2-11 johdanto); numerovastaukset eivät muutu. Tarkistettu haaroista 2026-12-22.

## Avoimet kysymykset

1. **Hyväksytäänkö kaikki kerralla?** Suositus: kyllä, ja vaihe 2 tehdään kurssi kerrallaan (FY1 vasta #1519:n jälkeen, FY2 #1767:n jälkeen).
2. **Pienet väärät arvot** (esimerkiksi käänteinen suhde 0,06667) tunnistuvat vain, jos opiskelija kirjoittaa ne vähintään kolmella merkitsevällä numerolla, koska sovitus käyttää tehtävän toleranssia. Suositus: jätetään näin. Vihjekohtainen toleranssi vaatisi jaetun muutoksen, ja ilman osumaa näkyy tavallinen palaute.
