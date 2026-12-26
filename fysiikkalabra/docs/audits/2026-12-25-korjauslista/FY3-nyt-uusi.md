# FY3-simulaatiot: NYT/UUSI ja kuvaparit (haara claude/sim-fy3)

## 1. P0-tekstit: viety haaraan koordinaattorin korjauksin, opettajan vastaus odottaa

### fy3-11, inquiry.json, mallivastaus (η ≈ 15 %)

**fi**
- NYT: Luvut ovat simulaation mallin arvoja; malli on kitkaton, joten todellisen koneen hyötysuhde on pienempi.
- UUSI: Luvut ovat simulaation mallin arvoja. Malli on kitkaton, joten samanlaisen todellisen kierroksen hyötysuhde olisi pienempi. Toisenlaisella kierroksella hyötysuhde voi olla suurempi: lauhdevoimalaitoksessa se on noin 40 %.

**en**
- NYT: The numbers are values of the simulation model; the model is frictionless, so the efficiency of a real machine is lower.
- UUSI: The numbers are values of the simulation model. The model is frictionless, so the efficiency of a similar real cycle would be lower. A different kind of cycle can have a higher efficiency: in a condensing power station it is about 40 %.

**fi-easy**
- NYT: Luvut ovat simulaation mallin arvoja. Malli on kitkaton, joten todellisen koneen hyötysuhde on pienempi.
- UUSI: Luvut ovat simulaation mallin arvoja. Malli on kitkaton. Siksi samanlaisen todellisen kierroksen hyötysuhde olisi pienempi. Toisenlaisella kierroksella hyötysuhde voi olla suurempi. Lauhdevoimalaitoksessa se on noin 40 %.

### fy3-5, inquiry.json, mallilaatikko (330 K vs. 329 K)

**fi**
- NYT: Pieni ero johtuu lähinnä siitä, että hiukkasia on vain $40$: toisella satunnaisella alkutilalla työ vaihtelisi noin $11$–$15\,\text{J}$.
- UUSI: Pieni ero johtuu lähinnä siitä, että mallin hidaskin mäntä liikkuu noin viideskymmenesosalla hiukkasten nopeudesta eikä äärettömän hitaasti. Lisäksi hiukkasia on vain $40$: toisella satunnaisella alkutilalla työ vaihtelisi hitaalla työnnöllä noin $11$–$15\,\text{J}$.

**en**
- NYT: The small difference is mainly because there are only $40$ particles: with another random initial state the work would vary by about $11$–$15\,\text{J}$.
- UUSI: The small difference is mainly because even the slow piston of the model moves at about one fiftieth of the speed of the particles, not infinitely slowly. There are also only $40$ particles: with another random initial state the work of the slow push would vary by about $11$–$15\,\text{J}$.

**fi-easy**
- NYT: Pieni ero johtuu lähinnä siitä, että hiukkasia on vain $40$. Toisella satunnaisella alkutilalla työ vaihtelisi noin $11$–$15\,\text{J}$.
- UUSI: Pieni ero johtuu lähinnä siitä, että mallin hidaskaan mäntä ei liiku äärettömän hitaasti. Sen nopeus on noin viideskymmenesosa hiukkasten nopeudesta. Lisäksi hiukkasia on vain $40$. Toisella satunnaisella alkutilalla työ vaihtelisi hitaalla työnnöllä noin $11$–$15\,\text{J}$.

## 2. Viety haaraan päätösten B 1038 ja B 1040 ja fy3-7:n päätöksen mukaan (tarkista ennen katselmointeja)

Avoimet tehtävät `avoin-1` (fy3-8 ja fy3-11): fi raportin tekstillä, en ja selkosuomi käännetty. Ks. `content/*/FY3/{fy3-8,fy3-11}/inquiry.json`.

Sanamuotomuutokset (NYT → UUSI, suluissa esiintymät):

- `en/FY3/fy3-1/inquiry.json`: «The values of the model support this» → «This is exactly what happens in the model» (2)
- `en/FY3/fy3-10/inquiry.json`: «In measurements the pressure» → «In the simulation readings the pressure» (3); «is a measurement of the simulation» → «is a reading of the simulation» (1); «Measurements support this» → «This is exactly what happens in the model» (1)
- `en/FY3/fy3-11/inquiry.json`: «The values of the model support this» → «This is exactly what happens in the model» (1); «Return method A in the experiment refutes this: the net work» → «In the model, something different happens: with return method A the net work» (1); «**Given:** the measurement row with» → «**Given:** the simulation readings in the row with» (1); «The values of the model in the experiment support this» → «This is exactly what happens in the model» (1)
- `en/FY3/fy3-14/inquiry.json`: «The values of the model support this» → «This is exactly what happens in the model» (2); «The values of the model refute this» → «In the model, something different happens» (6)
- `en/FY3/fy3-2/inquiry.json`: «The model values support this» → «This is exactly what happens in the model» (2)
- `en/FY3/fy3-3/inquiry.json`: «The results of the experiment support this» → «This is exactly what happens in the model» (3)
- `en/FY3/fy3-4/inquiry.json`: «The values of the model support this» → «This is exactly what happens in the model» (2); «Read it from your measurements.» → «Read it from the simulation readings.» (1); «measurements at two depths» → «simulation readings at two depths» (1); «Based on your measurements, write» → «Based on the simulation readings, write» (1); «predictions with your measurements and with the model» → «predictions with the simulation readings and with the model» (1)
- `en/FY3/fy3-5/inquiry.json`: «Look at the measurement for the conducting wall» → «Look at the simulation readings for the conducting wall» (1); «do your measurements refute, and with which readings?» → «are contradicted by the simulation readings, and by which readings?» (1); «I used a measurement to justify» → «I used the simulation readings to justify» (1); «The experiments support this» → «This is exactly what happens in the model» (1); «The model readings support this» → «This is exactly what happens in the model» (1)
- `en/FY3/fy3-6/inquiry.json`: «The values of the model support this» → «This is exactly what happens in the model» (2)
- `en/FY3/fy3-7/inquiry.json`: «Compare your predictions with the measurements and the model» → «Compare your predictions with the simulation readings and the model» (1); «but expands under the piston; the picture is not to scale, since the volume of the steam is about 1700 times that of the water.» → «but expands under the piston. In the picture the piston stays in place, although in reality it would rise high: the volume of the steam is about 1700 times that of the water.» (1); «The values from the model support this» → «This is exactly what happens in the model» (2)
- `en/FY3/fy3-8/inquiry.json`: «The values from the model support this» → «This is exactly what happens in the model» (2)
- `en/FY3/fy3-9/inquiry.json`: «The model's values support this» → «This is exactly what happens in the model» (3)
- `fi-easy/FY3/fy3-1/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2)
- `fi-easy/FY3/fy3-10/inquiry.json`: «Mittauksissa paine» → «Simulaation lukemissa paine» (3); «Mittaukset tukevat tätä» → «Mallissa käy juuri näin» (1); «on simulaation mittaus» → «on simulaation lukema» (1)
- `fi-easy/FY3/fy3-11/inquiry.json`: «Kokeen mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (1); «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (1); «Kokeen paluutapa A kumoaa tämän: nettotyö» → «Mallissa käy toisin: paluutavassa A nettotyö» (1); «**Annettu:** mittausrivi, jolla» → «**Annettu:** simulaation lukemat riviltä, jolla» (1)
- `fi-easy/FY3/fy3-14/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2); «Mallin arvot kumoavat tämän» → «Mallissa käy toisin» (6)
- `fi-easy/FY3/fy3-2/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2)
- `fi-easy/FY3/fy3-3/inquiry.json`: «Kokeen tulokset tukevat tätä.» → «Mallissa käy juuri näin.» (3)
- `fi-easy/FY3/fy3-4/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2); «Lue se mittauksistasi.» → «Lue se simulaation lukemista.» (1); «mittaukset kahdella syvyydellä» → «simulaation lukemat kahdella syvyydellä» (1); «Kirjoita mittaustesi perusteella» → «Kirjoita simulaation lukemien perusteella» (1); «ennusteitasi mittauksiisi ja malliin» → «ennusteitasi simulaation lukemiin ja malliin» (1)
- `fi-easy/FY3/fy3-5/inquiry.json`: «Kokeet tukevat tätä.» → «Mallissa käy juuri näin.» (1); «Katso johtavan seinän mittausta ja pylväitä» → «Katso johtavan seinän simulaation lukemia ja pylväitä» (1); «Minkä ennusteen 1 selityksistä mittauksesi kumoavat eli osoittavat vääräksi, ja millä lukemilla?» → «Mitkä ennusteen 1 selityksistä ovat ristiriidassa simulaation lukemien kanssa eli osoittautuvat vääriksi, ja millä lukemilla?» (1); «Perustelin mittauksella,» → «Perustelin simulaation lukemilla,» (1); «Mallin lukemat tukevat tätä» → «Mallissa käy juuri näin» (1)
- `fi-easy/FY3/fy3-6/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2); «Mallin arvot kumoavat tämän» → «Mallissa käy toisin» (3)
- `fi-easy/FY3/fy3-7/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2); «Vertaa ennusteitasi mittauksiin ja malliin» → «Vertaa ennusteitasi simulaation lukemiin ja malliin» (1); «Höyry ei poistu astiasta vaan laajenee männän alla. Kuva ei ole mittakaavassa, sillä höyryn tilavuus on noin 1700-kertainen veteen verrattuna.» → «Höyry ei poistu astiasta vaan laajenee männän alla. Kuvassa mäntä pysyy paikallaan. Oikeasti mäntä nousisi korkealle, sillä höyryn tilavuus on noin 1700-kertainen veteen verrattuna.» (1)
- `fi-easy/FY3/fy3-8/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2)
- `fi-easy/FY3/fy3-9/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (3)
- `fi/FY3/fy3-1/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2)
- `fi/FY3/fy3-10/inquiry.json`: «Mittauksissa paine» → «Simulaation lukemissa paine» (3); «Mittaukset tukevat tätä» → «Mallissa käy juuri näin» (1); «on simulaation mittaus» → «on simulaation lukema» (1)
- `fi/FY3/fy3-11/inquiry.json`: «Kokeen mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (1); «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (1); «Kokeen paluutapa A kumoaa tämän: nettotyö» → «Mallissa käy toisin: paluutavassa A nettotyö» (1); «**Annettu:** mittausrivi, jolla» → «**Annettu:** simulaation lukemat riviltä, jolla» (1)
- `fi/FY3/fy3-14/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2); «Mallin arvot kumoavat tämän» → «Mallissa käy toisin» (6)
- `fi/FY3/fy3-2/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2)
- `fi/FY3/fy3-3/inquiry.json`: «Kokeen tulokset tukevat tätä:» → «Mallissa käy juuri näin:» (3)
- `fi/FY3/fy3-4/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2); «Lue se mittauksistasi.» → «Lue se simulaation lukemista.» (1); «mittaukset kahdella syvyydellä» → «simulaation lukemat kahdella syvyydellä» (1); «Kirjoita mittaustesi perusteella» → «Kirjoita simulaation lukemien perusteella» (1); «ennusteitasi mittauksiisi ja malliin» → «ennusteitasi simulaation lukemiin ja malliin» (1)
- `fi/FY3/fy3-5/inquiry.json`: «Kokeet tukevat tätä.» → «Mallissa käy juuri näin.» (1); «Katso johtavan seinän mittausta ja pylväitä» → «Katso johtavan seinän simulaation lukemia ja pylväitä» (1); «Minkä ennusteen 1 selityksistä mittauksesi kumoavat, ja millä lukemilla?» → «Mitkä ennusteen 1 selityksistä ovat ristiriidassa simulaation lukemien kanssa, ja millä lukemilla?» (1); «Perustelin mittauksella,» → «Perustelin simulaation lukemilla,» (1); «Mallin lukemat tukevat tätä» → «Mallissa käy juuri näin» (1)
- `fi/FY3/fy3-6/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2); «Mallin arvot kumoavat tämän» → «Mallissa käy toisin» (3)
- `fi/FY3/fy3-7/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2); «Vertaa ennusteitasi mittauksiin ja malliin» → «Vertaa ennusteitasi simulaation lukemiin ja malliin» (1); «vaan laajenee männän alla; kuva ei ole mittakaavassa, sillä höyryn tilavuus on noin 1700-kertainen veteen verrattuna.» → «vaan laajenee männän alla. Kuvassa mäntä pysyy paikallaan, vaikka oikeasti se nousisi korkealle: höyryn tilavuus on noin 1700-kertainen veteen verrattuna.» (1)
- `fi/FY3/fy3-8/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (2)
- `fi/FY3/fy3-9/inquiry.json`: «Mallin arvot tukevat tätä» → «Mallissa käy juuri näin» (3)

## 3. Kuvaparit (vain koodimuutos, ei uutta tekstiä)

### fy3-1: painon nuolella näkyy varsi

![fy3-1](FY3-kuvat/fy3-1-pari.png)

### fy3-11: samassa paineessa männällä kaksi punnusta

![fy3-11](FY3-kuvat/fy3-11-pari.png)

### fy3-14a: vesipinta: jää ei ole vielä astiassa

![fy3-14a](FY3-kuvat/fy3-14a-pari.png)

### fy3-14b: rajatila: jäätä 0,3 g ja palat näkyvät

![fy3-14b](FY3-kuvat/fy3-14b-pari.png)

### fy3-14c: jään pylvään luku pylvään kohdalla

![fy3-14c](FY3-kuvat/fy3-14c-pari.png)
