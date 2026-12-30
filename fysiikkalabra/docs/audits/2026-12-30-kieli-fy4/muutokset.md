# FY4: kaikki tehdyt muutokset, vanha → uusi (työjono 121.8, vaihe 2)

Tehty tiedostoista ohjelmalla (`git diff`), joten luettelo on täydellinen: 608 riviä, 106 tiedostoa. Kaavat ovat LaTeX-muodossa kuten tiedostossa.

## fi/FY4/fy4-1/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 1 | Juoksija kulkee tasaisella nopeudella suoraa rataa pitkin $120\,\text{m}$:n matkan $15\,\text{s}$:ssa liikkeen suuntaan, joka on valittu positiiviseksi. | Juoksija kulkee tasaisella nopeudella suoraa rataa pitkin $120\,\text{m}$:n matkan $15\,\text{s}$:ssa. Liikkeen suunta on valittu positiiviseksi. |
| 2 | Kärry liikkuu tasaisella $3{,}5\,\text{m/s}$:n nopeudella positiiviseen suuntaan $12\,\text{s}$ ajan. | Kärry liikkuu tasaisella $3{,}5\,\text{m/s}$:n nopeudella positiiviseen suuntaan $12\,\text{s}$:n ajan. |
| 3 | Kuinka monta minuuttia hänellä kestää $1{,}2\,\text{km}$:n matka? | Kuinka monta minuuttia häneltä kuluu $1{,}2\,\text{km}$:n matkaan? |
| 4 | Piirrä robotin $(t, x)$-kuvaaja ja sen perusteella $(t, v)$-kuvaaja kuvaamalla jokaisen aikavälin nopeus. | Piirrä robotin $(t, x)$-kuvaaja. Määritä siitä nopeus jokaisella aikavälillä ja piirrä $(t, v)$-kuvaaja. |
| 5 | Pyöräilijä ajaa suoraa tietä itään $6{,}0\,\text{km}$ ajassa $20\,\text{min}$ ja kääntyy sitten heti takaisin ajaen saman $6{,}0\,\text{km}$:n matkan länteen ajassa $30\,\text{min}$. | Pyöräilijä ajaa suoraa tietä itään $6{,}0\,\text{km}$ ajassa $20\,\text{min}$, kääntyy sitten heti ja ajaa saman $6{,}0\,\text{km}$:n matkan takaisin länteen ajassa $30\,\text{min}$. |

## fi/FY4/fy4-1/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 6 | **Vastaus:** $8{,}0\,\text{m/s}$, kaksi merkitsevää numeroa kuten ajassa $15\,\text{s}$ (matka $120\,\text{m}$ ei rajoita tarkemmin). | **Vastaus:** $8{,}0\,\text{m/s}$, kaksi merkitsevää numeroa kuten ajassa $15\,\text{s}$ (matka $120\,\text{m}$ ei rajoita tarkkuutta). |
| 7 | **Vastaus:** $2{,}0\,\text{m/s}$, kaksi merkitsevää numeroa, koska paikka $24\,\text{m}$ on annettu metrin tarkkuudella ($4{,}0\,\text{m}$ desimetrin), joten erotus $20\,\text{m}$ on kahden numeron luku; aika $10\,\text{s}$ on myös kahdella numerolla. | **Vastaus:** $2{,}0\,\text{m/s}$, kaksi merkitsevää numeroa, koska paikka $24\,\text{m}$ on annettu metrin tarkkuudella ($4{,}0\,\text{m}$ desimetrin), joten erotus $20\,\text{m}$ on kahden numeron luku; aika $10\,\text{s}$ on myös annettu kahdella merkitsevällä numerolla. |
| 8 | **Vastaus:** $45\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $1{,}5\,\text{m/s}$ ja aika $20\,\text{s}$ ovat kahdella numerolla ja summa $15\,\text{m} + 30\,\text{m}$ on metrin tarkkuudella. | **Vastaus:** $45\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $1{,}5\,\text{m/s}$ ja aika $20\,\text{s}$ on annettu kahdella merkitsevällä numerolla ja summa $15\,\text{m} + 30\,\text{m}$ on metrin tarkkuudella. |
| 9 | **Vastaus:** $300\,\text{m}$ eli $3{,}0 \cdot 10^2\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $90\,\text{km/h}$ ja aika $12\,\text{s}$ ovat kahdella numerolla; muunnoskerroin $3{,}6$ on tarkka eikä rajoita. | **Vastaus:** $300\,\text{m}$ eli $3{,}0 \cdot 10^2\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $90\,\text{km/h}$ ja aika $12\,\text{s}$ on annettu kahdella merkitsevällä numerolla; muunnoskerroin $3{,}6$ on tarkka eikä rajoita. |
| 10 | **Periaate:** Nopeus on vakio, joten matka kuluu aina samalla vauhdilla. | **Periaate:** Nopeus on vakio, joten juoksija etenee koko ajan samalla vauhdilla. |
| 11 | **Järkevyys:** Nopeus $4{,}0\,\text{m/s}$ on $14{,}4\,\text{km/h}$, jolloin kilometri kuluu noin $4{,}2\,\text{min}$:ssa, joten $1{,}2\,\text{km}$ vie noin $1{,}2 \cdot 4{,}2\,\text{min} \approx 5\,\text{min}$, ja $5{,}0\,\text{min}$ sopii. | **Järkevyys:** Nopeus $4{,}0\,\text{m/s}$ on $14{,}4\,\text{km/h}$, jolloin kilometriin kuluu noin $4{,}2\,\text{min}$, joten $1{,}2\,\text{km}$ vie noin $1{,}2 \cdot 4{,}2\,\text{min} \approx 5\,\text{min}$, ja $5{,}0\,\text{min}$ sopii. |
| 12 | Keskinopeus olisi eri asia, koska se käyttäisi siirtymää, jossa suunta vaikuttaa. | Keskinopeus on eri asia, koska se lasketaan siirtymästä, johon suunta vaikuttaa. |
| 13 | **Vastaus:** $4{,}0\,\text{m/s}$, kaksi merkitsevää numeroa, koska ajat $20\,\text{min}$ ja $30\,\text{min}$ (summa $50\,\text{min}$) ovat kahdella numerolla; matkat $6{,}0\,\text{km}$ ovat myös kahdella, ja niiden summa $12{,}0\,\text{km}$ rajoittaa vähemmän. | **Vastaus:** $4{,}0\,\text{m/s}$, kaksi merkitsevää numeroa, koska ajat $20\,\text{min}$ ja $30\,\text{min}$ (summa $50\,\text{min}$) on annettu kahdella merkitsevällä numerolla; matkat $6{,}0\,\text{km}$ ovat myös kahdella, ja niiden summa $12{,}0\,\text{km}$ rajoittaa vähemmän. |
| 14 | **Vastaus:** $50\,\text{m}$ eli $5{,}0 \cdot 10^1\,\text{m}$, kaksi merkitsevää numeroa, koska nopeudet $1{,}5\,\text{m/s}$ ja $-1{,}2\,\text{m/s}$ ovat kahdella numerolla ja niiden erotus $2{,}7\,\text{m/s}$ myös. | **Vastaus:** $50\,\text{m}$ eli $5{,}0 \cdot 10^1\,\text{m}$, kaksi merkitsevää numeroa, koska nopeudet $1{,}5\,\text{m/s}$ ja $-1{,}2\,\text{m/s}$ on annettu kahdella merkitsevällä numerolla ja niiden erotus $2{,}7\,\text{m/s}$ myös. |
| 15 | Etumerkki on positiivinen, koska robotti on lopussa suuremmassa $x$:ssä kuin alussa. | Etumerkki on positiivinen, koska robotin paikkakoordinaatti $x$ on lopussa suurempi kuin alussa. |
| 16 | Kärryn B nopeus on suurempi vauhdiltaan ($1{,}8\,\text{m/s} > 1{,}5\,\text{m/s}$), mutta se kulkee A:ta kohti negatiiviseen suuntaan. | Kärryn B vauhti on suurempi ($1{,}8\,\text{m/s} > 1{,}5\,\text{m/s}$), mutta se kulkee A:ta kohti negatiiviseen suuntaan. |
| 17 | **Vastaus:** $5{,}8\,\text{s}$, kaksi merkitsevää numeroa, koska nopeudet $1{,}5\,\text{m/s}$ ja $1{,}8\,\text{m/s}$ ovat kahdella numerolla. | **Vastaus:** $5{,}8\,\text{s}$, kaksi merkitsevää numeroa, koska nopeudet $1{,}5\,\text{m/s}$ ja $1{,}8\,\text{m/s}$ on annettu kahdella merkitsevällä numerolla. |
| 18 | Kärry on todellisessa paikassa $6{,}0\,\text{m}$ noin $7{,}0\,\text{s}$ kuluttua. | Kärry on todellisessa paikassa $6{,}0\,\text{m}$ noin $7{,}0\,\text{s}$:n kuluttua. |
| 19 | **Periaate:** Rekan liike on tasaista, joten sen $(t, x)$-pisteet sovitetaan suoralla, jonka kulmakerroin on nopeus ja leikkauskohta alkupaikka. Poliisiauton paikka on tasaisen liikkeen yhtälö, jossa aika lasketaan sen ohitushetkestä. | **Periaate:** Rekan liike on tasaista, joten sen $(t, x)$-pisteisiin sovitetaan suora, jonka kulmakerroin on nopeus ja leikkauskohta alkupaikka. Poliisiauton paikka saadaan tasaisen liikkeen yhtälöstä, jossa aika lasketaan ohitushetkestä. |
| 20 | auto liikkuu $4{,}0\,\text{s}$ ajan $1{,}0\,\text{m}$ sekunnissa negatiiviseen suuntaan, joten se siirtyy $4{,}0\,\text{m}$ alkupaikasta kohti origoa. | auto liikkuu $4{,}0\,\text{s}$:n ajan $1{,}0\,\text{m}$ sekunnissa negatiiviseen suuntaan, joten se siirtyy $4{,}0\,\text{m}$ alkupaikasta kohti origoa. |
| 21 | Siirtymä ei käy: se laskisi paluun miinusmerkillä vähennyksenä. | Siirtymä ei käy, koska siinä paluumatka pienentäisi tulosta. |
| 22 | **Järkevyys:** Välimatka kasvaa ristiin menon jälkeen nopeuksien erotuksella $$\begin{aligned} &2{,}0\,\text{m/s} - (-2{,}0\,\text{m/s}) \\ &= 4{,}0\,\text{m/s} \end{aligned}$$. | **Järkevyys:** Välimatka kasvaa kohtaamisen jälkeen nopeudella, joka on nopeuksien erotus eli $$\begin{aligned} &2{,}0\,\text{m/s} - (-2{,}0\,\text{m/s}) \\ &= 4{,}0\,\text{m/s} \end{aligned}$$. |

## fi/FY4/fy4-1/exit-ticket.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 23 | Jyrkemmin nouseva suora kuuluu suuremmalle nopeudelle positiiviseen suuntaan. | Jyrkemmin nouseva suora tarkoittaa suurempaa nopeutta positiiviseen suuntaan. |

## fi/FY4/fy4-1/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 24 | Mallin arvoissa kumpikin kärry siirtyy saman matkan $10\,\text{s}$ aikana: $20\,\text{m}$. | Mallin arvoissa kumpikin kärry siirtyy saman matkan $10\,\text{s}$:n aikana: $20\,\text{m}$. |
| 25 | Alkutila valitsee tapauksen 1, jossa kärryt A ja B lähtevät samasta kohdasta. | Paina *Alkutila*: näkyviin tulee tapaus 1, jossa kärryt A ja B lähtevät samasta kohdasta. |
| 26 | esimerkiksi $t = 4{,}0\,\text{s}$ hetkellä B on paikassa $16\,\text{m}$, ja $\dfrac{16\,\text{m}}{4{,}0\,\text{s}} = 4{,}0\,\text{m/s}$. | esimerkiksi hetkellä $t = 4{,}0\,\text{s}$ B on paikassa $16\,\text{m}$, ja $\dfrac{16\,\text{m}}{4{,}0\,\text{s}} = 4{,}0\,\text{m/s}$. |
| 27 | Alkutila valitsee tapauksen 2, jossa kärry C lähtee A:n edestä positiiviseen suuntaan katsottuna. | Paina *Alkutila*: näkyviin tulee tapaus 2, jossa kärry C lähtee positiiviseen suuntaan katsottuna A:n edestä. |
| 28 | Kärryjen nopeudet ovat $20\,\text{m/s}$ ja $0$, koska C lähtee $20\,\text{m}$:n päässä origosta. | Kärryjen nopeudet ovat $20\,\text{m/s}$ ja $0$, koska C lähtee $20\,\text{m}$:n päästä origosta. |
| 29 | Alkutila valitsee tapauksen 3, jossa kärry D ajaa kohti origoa. | Paina *Alkutila*: näkyviin tulee tapaus 3, jossa kärry D ajaa kohti origoa. |
| 30 | Lue D:n paikat kahdelta riviltä ja laske paikan muutos loppupaikka miinus alkupaikka. | Lue D:n paikat kahdelta riviltä ja laske paikan muutos eli loppupaikka miinus alkupaikka. |
| 31 | Virhe syntyy, koska nopeus on siirtymä jaettuna ajalla, ei loppupaikka jaettuna ajalla. | Nopeus on kuitenkin siirtymä jaettuna ajalla, ei loppupaikka jaettuna ajalla. |
| 32 | Niiden kummankin virhe vaikuttaa suhteellisesti paljon, koska väli on lyhyt. Valitse suoralta pisteet kaukaa toisistaan, niin virheet pienenevät. | Kummankin pisteen virhe vaikuttaa tulokseen paljon, koska pisteiden väli on lyhyt. Valitse suoralta kaksi kaukana toisistaan olevaa pistettä, niin virheiden vaikutus pienenee. |
| 33 | **Sijoitus:** $v = \dfrac{19\,\text{m} - 4{,}1\,\text{m}}{10\,\text{s} - 0\,\text{s}} = \dfrac{14{,}9\,\text{m}}{10\,\text{s}} \approx 1{,}5\,\text{m/s}$ ¶  ¶ **Vastaus:** $1{,}5\,\text{m/s}$, kaksi merkitsevää numeroa, koska kuvaajasta luettu paikka $19\,\text{m}$ on tarkka vain noin metrin, jolloin $\Delta x \approx 15\,\text{m}$ on kahden numeron luku. | **Sijoitus:** $v = \dfrac{19\,\text{m} - 4{,}1\,\text{m}}{10\,\text{s} - 0\,\text{s}} = \dfrac{14{,}9\,\text{m}}{10\,\text{s}} \approx 1{,}5\,\text{m/s}$ ¶  ¶ **Vastaus:** $1{,}5\,\text{m/s}$, kaksi merkitsevää numeroa, koska paikka $19\,\text{m}$ on luettu kuvaajasta vain noin metrin tarkkuudella, jolloin $\Delta x \approx 15\,\text{m}$ on kahden numeron luku. |
| 34 | Suoran paikan yhtälö on noin $x = 4{,}1\,\text{m} + 1{,}5\,\text{m/s} \cdot t$, ja hetkellä $t = 10\,\text{s}$ se antaa $19{,}1\,\text{m}$, mikä vastaa luettua arvoa $19\,\text{m}$. | Suoran yhtälö on noin $x = 4{,}1\,\text{m} + 1{,}5\,\text{m/s} \cdot t$, ja hetkellä $t = 10\,\text{s}$ se antaa $19{,}1\,\text{m}$, mikä vastaa luettua arvoa $19\,\text{m}$. |
| 35 | Sen jälkeen paikka myöhemmin on paikka yhdellä hetkellä plus nopeus kertaa kuluva aika: $x = x_2 + v\,\Delta t$. | Laske sitten myöhempi paikka lisäämällä tunnettuun paikkaan nopeuden ja kuluneen ajan tulo: $x = x_2 + v\,\Delta t$. |
| 36 | Lisäsit paikkaan $24\,\text{m}$ koko ajan $10{,}0\,\text{s}$ vaikutuksen. | Lisäsit paikkaan $24\,\text{m}$ siirtymän, jonka laskit koko $10{,}0\,\text{s}$:n ajalta. |
| 37 | Kysyttiin paikkaa hetkellä $10{,}0\,\text{s}$, joten nopeudella pitää vielä laskea, kuinka paljon paikka muuttuu. | Kysyttiin paikkaa hetkellä $10{,}0\,\text{s}$, joten nopeuden avulla pitää vielä laskea, kuinka paljon paikka muuttuu. |
| 38 | **Sijoitus:** $x = -12\,\text{m} + 2{,}5\,\text{m/s} \cdot 10\,\text{s} = -12\,\text{m} + 25\,\text{m} = 13\,\text{m}$ ¶  ¶ **Vastaus:** $13\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $2{,}5\,\text{m/s}$ ja aika $10\,\text{s}$ ovat kahdella numerolla ja summa $-12\,\text{m} + 25\,\text{m}$ on metrin tarkkuudella. | **Sijoitus:** $x = -12\,\text{m} + 2{,}5\,\text{m/s} \cdot 10\,\text{s} = -12\,\text{m} + 25\,\text{m} = 13\,\text{m}$ ¶  ¶ **Vastaus:** $13\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $2{,}5\,\text{m/s}$ ja aika $10\,\text{s}$ on annettu kahdella merkitsevällä numerolla ja summa $-12\,\text{m} + 25\,\text{m}$ on metrin tarkkuudella. |
| 39 | Sanon, että siirtymä on paikan muutos loppupaikka miinus alkupaikka, ja se on nolla, kun loppupaikka on sama kuin alkupaikka. Sanon, että matka on reitin pituus eikä riipu suunnasta. Sanon, että nopeus on kuvaajan kulmakerroin $\dfrac{\Delta x}{\Delta t}$: jyrkkyys kertoo suuruuden ja nousu tai lasku suunnan. Käytän käsitteitä paikka, siirtymä ja nopeus oikein. | Sanoin, että siirtymä on paikan muutos eli loppupaikka miinus alkupaikka, ja se on nolla, kun loppupaikka on sama kuin alkupaikka. Sanoin, että matka on reitin pituus eikä riipu suunnasta. Sanoin, että nopeus on kuvaajan kulmakerroin $\dfrac{\Delta x}{\Delta t}$: jyrkkyys kertoo suuruuden ja nousu tai lasku suunnan. Käytin käsitteitä paikka, siirtymä ja nopeus oikein. |

## fi/FY4/fy4-1/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 40 | > **Miksi** pyöräilijän kuljettu matka voi olla neljä kilometriä, vaikka hänen siirtymänsä on nolla? | > **Miksi** pyöräilijän kulkema matka voi olla neljä kilometriä, vaikka hänen siirtymänsä on nolla? |
| 41 | Mitä suurempi kulmakertoimen itseisarvo on, sitä suurempi on kappaleen vauhti, ja kulmakertoimen etumerkki kertoo liikkeen suunnan: nouseva suora tarkoittaa liikettä positiiviseen suuntaan, laskeva suora liikettä negatiiviseen suuntaan ja vaakasuora suora paikallaan oloa. | Mitä suurempi kulmakertoimen itseisarvo on, sitä suurempi on kappaleen vauhti, ja kulmakertoimen etumerkki kertoo liikkeen suunnan: nouseva suora tarkoittaa liikettä positiiviseen suuntaan, laskeva suora liikettä negatiiviseen suuntaan ja vaakasuora suora paikallaanoloa. |

## fi/FY4/fy4-2/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 42 | Mikä on pyöräilijän nopeus $3{,}0\,\text{s}$ jarrutuksen alkamisen jälkeen? | Mikä on pyöräilijän nopeus $3{,}0\,\text{s}$:n kuluttua jarrutuksen alkamisesta? |
| 43 | Paikka ei kasva suoraan ajan mukana, joten $(t,x)$-kuvaajaan ei voi sovittaa suoraa. | Paikka ei muutu tasaisesti ajan mukana, joten $(t,x)$-kuvaajaan ei voi sovittaa suoraa. |
| 44 | Videoanalyysi antaa kärryn paikan jokaisesta kuvasta, esimerkiksi kolmenkymmenen kerran sekunnissa. | Videoanalyysi antaa kärryn paikan jokaisesta kuvasta, esimerkiksi kolmekymmentä kertaa sekunnissa. |
| 45 | Valoporteilla, koska portit mittaavat nopeuden suoraan ja nopeudesta kiihtyvyys on aina vakio. | Valoporteilla, koska portit mittaavat nopeuden suoraan ja nopeudesta laskettu kiihtyvyys on aina vakio. |
| 46 | Alkunopeus on sama, mutta märällä tiellä nopeus pienenee $2{,}0\,\text{m/s}$ sekunnissa eikä $4{,}0\,\text{m/s}$, joten pysähtyminen kestää kaksi kertaa kauemmin. | Alkunopeus on sama, mutta märällä tiellä nopeus pienenee $2{,}0\,\text{m/s}$ sekunnissa eikä $4{,}0\,\text{m/s}$, joten pysähtyminen kestää kaksi kertaa niin kauan. |
| 47 | Ylös radalla on positiivinen suunta, ja kitka on pieni. | Positiivinen suunta on rataa pitkin ylöspäin, ja kitka on pieni. |

## fi/FY4/fy4-2/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 48 | **Järkevyys:** Jos juna kulkisi koko ajan $95\,\text{s}$ nopeudella $15{,}0\,\text{m/s}$, matka olisi $1425\,\text{m}$; kiihdytys ja jarrutus vievät tästä puolet omista osuuksistaan, $150\,\text{m} + 112{,}5\,\text{m}$, joten $$\begin{aligned} &1425\,\text{m} - 262{,}5\,\text{m} \\ &= 1162{,}5\,\text{m} \end{aligned}$$. | **Järkevyys:** Jos juna kulkisi koko $95\,\text{s}$:n ajan nopeudella $15{,}0\,\text{m/s}$, matka olisi $1425\,\text{m}$. Kiihdytyksen ja jarrutuksen aikana juna kulkee vain puolet siitä, mitä se kulkisi tällä nopeudella, joten matkasta puuttuu $150\,\text{m} + 112{,}5\,\text{m}$, ja matka on $$\begin{aligned} &1425\,\text{m} - 262{,}5\,\text{m} \\ &= 1162{,}5\,\text{m} \end{aligned}$$. |
| 49 | Laskeutumista on kulunut $0{,}18\,\text{s}$, ja $$9{,}72\,\text{m/s}^2 \cdot 0{,}18\,\text{s} \approx 1{,}8\,\text{m/s}$$. | Laskeutuminen on kestänyt $0{,}18\,\text{s}$, ja $$9{,}72\,\text{m/s}^2 \cdot 0{,}18\,\text{s} \approx 1{,}8\,\text{m/s}$$. |
| 50 | Tulos on alle loppunopeudella $27{,}8\,\text{m/s}$ koko ajan kuljettavan $222\,\text{m}$, kuten pitääkin, ja kiihtyvyys $5\,\text{m/s}^2$ vastaa noin puolta $g$:stä, mikä on tavallinen auton alkukiihtyvyys. | Tulos on pienempi kuin $222\,\text{m}$, jonka auto kulkisi, jos sen nopeus olisi koko ajan $27{,}8\,\text{m/s}$, kuten pitääkin, ja kiihtyvyys $5\,\text{m/s}^2$ vastaa noin puolta $g$:stä, mikä on tavallinen auton alkukiihtyvyys. |
| 51 | Sen jälkeen se palaa alas, koska kiihtyvyys osoittaa edelleen alas radalla. | Sen jälkeen se palaa alas, koska kiihtyvyys osoittaa edelleen rataa pitkin alas. |
| 52 | c) $(t,a)$-kuvaaja on vaakasuora suora arvossa $a \approx -0{,}81\,\text{m/s}^2$ koko aikavälin ajan, koska kiihtyvyys on vakio ja osoittaa alas radalla myös käännöshetkellä. $(t,x)$-kuvaaja on alaspäin aukeava paraabeli, joka lähtee origosta, nousee aluksi jyrkästi ja loivenee, saa huippunsa $x \approx 3{,}6\,\text{m}$ hetkellä $t \approx 3{,}0\,\text{s}$ (tangentti vaakasuora, koska $v = 0$) ja laskee sen jälkeen; kärry palaa lähtöpisteeseen hetkellä $2\,t_k \approx 6{,}0\,\text{s}$, joten lähdön jälkeen kuvaaja on positiivinen aineiston loppuun eli hetkeen $4{,}0\,\text{s}$ asti. | c) $(t,a)$-kuvaaja on vaakasuora suora arvossa $a \approx -0{,}81\,\text{m/s}^2$ koko aikavälin ajan, koska kiihtyvyys on vakio ja osoittaa rataa pitkin alas myös käännöshetkellä. $(t,x)$-kuvaaja on alaspäin aukeava paraabeli, joka lähtee origosta ja nousee aluksi jyrkästi, sitten loivemmin. Sen huippu $x \approx 3{,}6\,\text{m}$ on hetkellä $t \approx 3{,}0\,\text{s}$, jolloin tangentti on vaakasuora, koska $v = 0$. Sen jälkeen kuvaaja laskee. Kärry palaa lähtöpisteeseen hetkellä $2\,t_k \approx 6{,}0\,\text{s}$, joten lähdön jälkeen kuvaaja on positiivinen aineiston loppuun eli hetkeen $4{,}0\,\text{s}$ asti. |
| 53 | Puolet pienempi kiihtyvyys kaksinkertaistaa jarrutusajan, ja kun kolmion korkeus $v_0$ pysyy samana, myös pinta-ala kaksinkertaistuu. | Kun kiihtyvyys puolittuu, jarrutusaika kaksinkertaistuu, ja kun kolmion korkeus $v_0$ pysyy samana, myös pinta-ala kaksinkertaistuu. |
| 54 | Vastaus ”pysyy samana” unohtaa, että matka riippuu myös jarrutusajasta. Vastaus ”pienenee puoleen” lukee riippuvuuden väärin päin: pienempi kiihtyvyys pidentää pysähtymistä. Vastaus ”kasvaa 4-kertaiseksi” kasvattaa matkaa ajan neliössä mutta unohtaa, että kiihtyvyys puolittuu samalla. | Vastauksessa ”pysyy samana” on unohtunut, että matka riippuu myös jarrutusajasta. Vastauksessa ”pienenee puoleen” riippuvuus on luettu väärin päin: pienempi kiihtyvyys pidentää pysähtymisaikaa. Vastauksessa ”kasvaa 4-kertaiseksi” matkan on ajateltu kasvavan ajan neliössä, mutta on unohtunut, että kiihtyvyys puolittuu samalla. |
| 55 | **Kaava:** Valitaan alaspäin suunta positiiviseksi ja alkupaikka origoksi, jolloin $x_0 = 0$ ja $x = h$. | **Kaava:** Valitaan suunta alaspäin positiiviseksi ja alkupaikka origoksi, jolloin $x_0 = 0$ ja $x = h$. |
| 56 | Tulos annetaan silti kolmella, koska eri taulukoiden arvot poikkeavat toisistaan jo neljännessä numerossa, ja vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | Tulos annetaan silti kolmella, koska eri taulukoiden arvot poikkeavat toisistaan jo neljännessä numerossa, ja vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella. |
| 57 | Jupiterin putoamiskiihtyvyys on noin $2{,}53$-kertainen, ja aika on $\sqrt{2{,}53} \approx 1{,}59$ kertaa lyhyempi: $2{,}02\,\text{s} : 1{,}59 \approx 1{,}27\,\text{s}$. | Jupiterin putoamiskiihtyvyys on noin $2{,}53$-kertainen, joten aika saadaan jakamalla Maassa kuluva aika luvulla $\sqrt{2{,}53} \approx 1{,}59$: $2{,}02\,\text{s} : 1{,}59 \approx 1{,}27\,\text{s}$. |

## fi/FY4/fy4-2/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 58 | Vakio kiihtyvyys tarkoittaa, että nopeus kasvaa joka sekunti yhtä paljon, ei että matka pysyy samana. | Vakiokiihtyvyys tarkoittaa, että nopeus kasvaa joka sekunti yhtä paljon, ei että matka pysyy samana. |
| 59 | Kolme kertaa pidemmän matkan, koska kolmas sekunti on kolmas. | Kolme kertaa niin pitkän matkan, koska kyseessä on kolmas sekunti. |
| 60 | Viisi kertaa pidemmän matkan, koska keskinopeus on viisinkertainen. | Viisi kertaa niin pitkän matkan, koska keskinopeus on viisinkertainen. |
| 61 | Yhdeksän kertaa pidemmän matkan, koska matka kasvaa ajan neliössä. | Yhdeksän kertaa niin pitkän matkan, koska matka kasvaa ajan neliössä. |
| 62 | Sininen nuoli on nopeus ja oranssi kiihtyvyys, ja nuolen pituus kertoo suuruuden: nopeusnuolen mittakaava mukautuu liikkeen suurimpaan nopeuteen, joten pisin nuoli on aina tiellä näkyvissä, ja kiihtyvyysnuolella on oma kiinteä mittakaavansa. $(t,x)$-kuvaajan sininen katkoviiva on käyrän tangentti nykyhetkellä, ja $(t,v)$-kuvaajan varjostettu alue ulottuu hetkestä 0 nykyhetkeen; aika-akselin alapuolinen osa on tummempi. | Sininen nuoli on nopeus ja oranssi kiihtyvyys, ja nuolen pituus kertoo suuruuden. Nopeusnuolen mittakaava mukautuu liikkeen suurimpaan nopeuteen, joten pisinkin nuoli mahtuu näkyviin. Kiihtyvyysnuolella on oma kiinteä mittakaavansa. $(t,x)$-kuvaajan sininen katkoviiva on käyrän tangentti nykyhetkellä, ja $(t,v)$-kuvaajan varjostettu alue ulottuu hetkestä 0 nykyhetkeen; aika-akselin alapuolinen osa on tummempi. |
| 63 | Alkutila asettaa $v_0 = 0$ ja $a = 2{,}0\,\text{m/s}^2$ ja lukitsee ne. | Paina *Alkutila*: arvoiksi tulevat $v_0 = 0$ ja $a = 2{,}0\,\text{m/s}^2$, eikä niitä voi muuttaa tässä kokeessa. |
| 64 | Alkutila asettaa $v_0 = 6\,\text{m/s}$ ja $a = -2{,}0\,\text{m/s}^2$ ja lukitsee ne. | Paina *Alkutila*: arvoiksi tulevat $v_0 = 6\,\text{m/s}$ ja $a = -2{,}0\,\text{m/s}^2$, eikä niitä voi muuttaa tässä kokeessa. |
| 65 | Alkutila asettaa $v_0 = 0$ ja $a = 2{,}0\,\text{m/s}^2$ ja hetken $t = 3{,}0\,\text{s}$. $(t,x)$-kuvaajan sininen katkoviiva on käyrän tangentti kärryn nykyisessä pisteessä. | Paina *Alkutila*: arvoiksi tulevat $v_0 = 0$, $a = 2{,}0\,\text{m/s}^2$ ja $t = 3{,}0\,\text{s}$. $(t,x)$-kuvaajan sininen katkoviiva on käyrän tangentti kärryn nykyisessä pisteessä. |
| 66 | Laske kuvaajasta lukemillasi pisteillä tangentin kulmakerroin ja vastaa, mikä on kärryn hetkellinen nopeus tällä hetkellä. | Laske tangentin kulmakerroin kuvaajasta lukemiesi pisteiden avulla. Mikä on kärryn hetkellinen nopeus tällä hetkellä? |
| 67 | Kerron, että kiihtyvyys on nopeuden muutos sekunnissa ja että taulukoissa nopeus muuttui joka sekunti saman verran. Selitän pidemmät matkat sillä, että myöhemmän sekunnin aikana keskinopeus on suurempi, ja mainitsen matkat $1{,}0\,\text{m}$, $3{,}0\,\text{m}$ ja $5{,}0\,\text{m}$ tai niiden suhteen. Kerron, että kokeessa 2 kiihtyvyys oli $-2{,}0\,\text{m/s}^2$ myös silloin, kun nopeus oli nolla, ja kärry lähti sen jälkeen takaisin. Sanon, että luvut ovat simulaation mallin arvoja. | Kerroin, että kiihtyvyys on nopeuden muutos sekunnissa ja että taulukoissa nopeus muuttui joka sekunti saman verran. Selitin pidemmät matkat sillä, että myöhemmän sekunnin aikana keskinopeus on suurempi, ja mainitsin matkat $1{,}0\,\text{m}$, $3{,}0\,\text{m}$ ja $5{,}0\,\text{m}$ tai niiden suhteen. Kerroin, että kokeessa 2 kiihtyvyys oli $-2{,}0\,\text{m/s}^2$ myös silloin, kun nopeus oli nolla, ja kärry lähti sen jälkeen takaisin. Sanoin, että luvut ovat simulaation mallin arvoja. |
| 68 | Tässä nopeus kasvaa nollasta $12\,\text{m/s}$:iin, joten kertoimeksi kelpaa vain keskinopeus. | Tässä nopeus kasvaa nollasta $12\,\text{m/s}$:iin, joten laskussa on käytettävä keskinopeutta. |
| 69 | Noin $40\,\text{s}$:n lentoonlähtö ja kiihtyvyys noin $0{,}2\,g$ vastaavat matkustajakoneen kokemusta. | Noin $40\,\text{s}$:n lentoonlähtö ja noin $0{,}2\,g$:n kiihtyvyys ovat matkustajakoneelle tavallisia. |
| 70 | Sanon, että kiven kiihtyvyys on vakio $g = 9{,}81\,\text{m/s}^2$ alaspäin, joten nopeus kasvaa joka sekunti saman verran. Sanon, että myöhemmän sekunnin aikana kiven keskinopeus on suurempi, joten se kulkee samassa ajassa pidemmän matkan. Perustelen luvuilla, esimerkiksi ensimmäisen ja toisen sekunnin matkoilla tai $(t,v)$-kuvaajan pinta-aloilla. Mainitsen oletuksen, että ilmanvastus on pieni. | Sanoin, että kiven kiihtyvyys on vakio $g = 9{,}81\,\text{m/s}^2$ alaspäin, joten nopeus kasvaa joka sekunti saman verran. Sanoin, että myöhemmän sekunnin aikana kiven keskinopeus on suurempi, joten se kulkee samassa ajassa pidemmän matkan. Perustelin luvuilla, esimerkiksi ensimmäisen ja toisen sekunnin matkoilla tai $(t,v)$-kuvaajan pinta-aloilla. Mainitsin oletuksen, että ilmanvastus on pieni. |
| 71 | Matka on keskinopeus kertaa aika, joten kivi putoaa ensimmäisen sekunnin aikana $4{,}9\,\text{m}$ ja toisen aikana $14{,}7\,\text{m}$, kolme kertaa enemmän. $(t,v)$-kuvaajassa matkat ovat suoran alle jäävät pinta-alat, jotka kasvavat suhteessa $1 : 3 : 5 : 7$. | Matka on keskinopeus kertaa aika, joten kivi putoaa ensimmäisen sekunnin aikana $4{,}9\,\text{m}$ ja toisen aikana $14{,}7\,\text{m}$ eli kolme kertaa niin paljon. $(t,v)$-kuvaajassa matkat ovat suoran alle jäävät pinta-alat, jotka kasvavat suhteessa $1 : 3 : 5 : 7$. |

## fi/FY4/fy4-2/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 72 | Kiihtyvyys voi olla olemassa silloinkin, kun nopeus on hetken nolla. | Kiihtyvyys voi poiketa nollasta silloinkin, kun nopeus on hetken nolla. |
| 73 | Juuren alla $\text{m}^2/\text{s}^2$, joten juuri on yksikössä $\text{m/s}$ ja aika sekunteina. | Juuren alla olevan lausekkeen yksikkö on $\text{m}^2/\text{s}^2$, joten juuren yksikkö on $\text{m/s}$ ja aika saadaan sekunteina. |
| 74 | - Tasaisesti kiihtyvässä liikkeessä $(t,v)$-kuvaaja on suora, jonka kulmakerroin on kiihtyvyys ja jonka ja aika-akselin väliin jäävä etumerkillinen pinta-ala on siirtymä; aika-akselin alapuolinen osa ($v &lt; 0$) lasketaan negatiivisena. | - Tasaisesti kiihtyvässä liikkeessä $(t,v)$-kuvaaja on suora, ja sen kulmakerroin on kiihtyvyys. Suoran ja aika-akselin väliin jäävä etumerkillinen pinta-ala on siirtymä; aika-akselin alapuolinen osa ($v &lt; 0$) lasketaan negatiivisena. |

## fi/FY4/fy4-3/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 75 | Kumoavat voimat vaikuttavat samaan kappaleeseen. | Toisensa kumoavat voimat vaikuttavat samaan kappaleeseen. |
| 76 | Tukivoiman vastavoima on voima, jonka tukivoiman aiheuttaja saa osakseen kirjalta. | Tukivoiman vastavoima on voima, jolla kirja vaikuttaa tukivoiman aiheuttajaan. |
| 77 | Lapsi vetää kelkkaa köydellä vaakasuoraan ja kelkka liikkuu suoraan tasaisella nopeudella. | Lapsi vetää kelkkaa köydellä vaakasuoraan, ja kelkka liikkuu suoraan tasaisella nopeudella. |
| 78 | Tämä jakaa voimat massojen suhteessa, ikään kuin raskaampi auto työntäisi voimakkaammin. | Tässä voimat on jaettu massojen suhteessa, ikään kuin raskaampi auto työntäisi voimakkaammin. |
| 79 | Tämä olettaa, että vain liikkuva auto voi työntää. | Tässä on oletettu, että vain liikkuva auto voi työntää. |
| 80 | Vastaa suuruus kilonewtoneina ja kerro suunta sanoin; vain suuruus tarkistetaan. | Anna suuruus kilonewtoneina ja kerro suunta sanoin; vain suuruus tarkistetaan. |
| 81 | Köyden päässä kädessä on voima-anturi, ja liikeanturi mittaa kärryn nopeuden. | Köyden siinä päässä, josta oppilas vetää, on voima-anturi, ja liikeanturi mittaa kärryn nopeuden. |

## fi/FY4/fy4-3/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 82 | Ylempi kirja ei kuitenkaan koske pöytää: pöytään kohdistuu sen painon suuruinen voima alemman kirjan kautta voimaparien ketjuna. | Ylempi kirja ei kuitenkaan koske pöytää: pöytään kohdistuu sen painon suuruinen voima alemman kirjan välityksellä. |
| 83 | **Järkevyys:** Tien voima $480\,\text{N}$ on yhtä suuri kuin kaikkien vastusten summa $$\begin{aligned} &410\,\text{N} + 40\,\text{N} + 30\,\text{N} \\ &= 480\,\text{N} \end{aligned}$$, joten koko järjestelmä liikkuu tasaisella nopeudella. | **Järkevyys:** Tien voima $480\,\text{N}$ on yhtä suuri kuin kaikkien vastusten summa $$\begin{aligned} &410\,\text{N} + 40\,\text{N} + 30\,\text{N} \\ &= 480\,\text{N} \end{aligned}$$, joten koko systeemi liikkuu tasaisella nopeudella. |
| 84 | **Kuvaajan lukeminen:** Nopeus kasvaa hetkestä $t = 0$ alkaen arvosta $0$ arvoon $0{,}69\,\text{m/s}$ ja pysyy sitten hetkistä $t = 4{,}0\,\text{s}$ alkaen lähes samana, noin $0{,}70\,\text{m/s}$. Kokonaisvoima on nolla hetkistä $t = 4{,}0\,\text{s}$ alkaen. | **Kuvaajan lukeminen:** Nopeus kasvaa hetkestä $t = 0$ alkaen arvosta $0$ arvoon $0{,}69\,\text{m/s}$ ja pysyy sitten hetkestä $t = 4{,}0\,\text{s}$ alkaen lähes samana, noin $0{,}70\,\text{m/s}$. Kokonaisvoima on nolla hetkestä $t = 4{,}0\,\text{s}$ alkaen. |
| 85 | Massat $12\,\text{t}$ ja $1{,}2\,\text{t}$ eivät muuta tätä: vastaus $F_{\text{HK}} = \tfrac{1}{10}\,F_{\text{KH}}$ pitää voimaa kappaleen ominaisuutena, joka kasvaa massan mukana. | Massat $12\,\text{t}$ ja $1{,}2\,\text{t}$ eivät muuta tätä: vastaus $F_{\text{HK}} = \tfrac{1}{10}\,F_{\text{KH}}$ perustuu siihen, että voimaa pidetään kappaleen ominaisuutena, joka kasvaa massan mukana. |
| 86 | Vastaus $F_{\text{HK}} = 0$ olettaa, että vain liikkuva kappale voi työntää, vaikka voima syntyy kosketuksesta eikä vaadi liikettä. | Vastauksessa $F_{\text{HK}} = 0$ oletetaan, että vain liikkuva kappale voi työntää, vaikka voima syntyy kosketuksesta eikä vaadi liikettä. |
| 87 | **Vastaus:** $0{,}10\,\text{s}$, kuvaajan mittapisteväli on $0{,}01\,\text{s}$, joten aika luetaan noin sadasosasekunnin tarkkuudella. | **Vastaus:** $0{,}10\,\text{s}$, kuvaajan mittauspisteiden väli on $0{,}01\,\text{s}$, joten aika luetaan noin sadasosasekunnin tarkkuudella. |

## fi/FY4/fy4-3/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 88 | Miten voimat vertautuvat törmäyksen aikana? | Kumpi voimista on törmäyksen aikana suurempi, vai ovatko ne yhtä suuret? |
| 89 | Raskas kärry B ei vaikuta kevyeen kärryyn A voimalla, vaan vain pysähtyy ja pysäyttää sen; voima on vain kärryn A voima kärryyn B. | Raskas kärry B vain pysäyttää kevyen kärryn A eikä vaikuta siihen voimalla: ainoa voima on kärryn A voima kärryyn B. |
| 90 | Voimaa ei synny yhdensuuntaisesti: kun kärry A työntää kärryä B, myös B työntää kärryä A. | Voima ei koskaan synny vain yhteen suuntaan: kun kärry A työntää kärryä B, myös B työntää kärryä A. |
| 91 | Alkutila asettaa lähtönopeudeksi $v_0 = 3{,}0\,\text{m/s}$ ja pinnaksi maton. | Paina *Alkutila*: lähtönopeus on $v_0 = 3{,}0\,\text{m/s}$ ja pinta on matto. |
| 92 | Kirjaa liukumatka ainakin kahdella pinnalla, joiden kitkavoimat eroavat kaksinkertaisesti, esimerkiksi puulattialla ja jäällä. | Kirjaa liukumatka ainakin kahdella pinnalla, joista toisen kitkavoima on kaksi kertaa niin suuri kuin toisen, esimerkiksi puulattialla ja jäällä. |
| 93 | Jatkoit liukumatkaa tasaisin askelin. | Kasvatit liukumatkaa tasaisin askelin. |
| 94 | Vastaus kertoo, että irrotuksen jälkeen laatikkoon ei vaikuta eteenpäin vievää voimaa: jäljellä ovat paino, tukivoima ja kitka. Vastaus kertoo, että laatikko hidastuu kitkan takia ja että pienempi kitka antaa pidemmän liukumatkan. Vastaus käyttää simulaation lukemaa, esimerkiksi liukumatkaa kahdella pinnalla tai kitkattoman pinnan loppunopeutta. Vastaus päättelee, että ilman kitkaa nopeus pysyisi samana, koska kokonaisvoima olisi nolla. | Kerroin, että irrotuksen jälkeen laatikkoon ei vaikuta eteenpäin vievää voimaa: jäljellä ovat paino, tukivoima ja kitka. Kerroin, että laatikko hidastuu kitkan takia ja että pienempi kitka antaa pidemmän liukumatkan. Käytin simulaation lukemaa, esimerkiksi liukumatkaa kahdella pinnalla tai kitkattoman pinnan loppunopeutta. Päättelin, että ilman kitkaa nopeus pysyisi samana, koska kokonaisvoima olisi nolla. |
| 95 | Valinnainen jatko: vastaus nimeää painon vastavoimaksi lampun vetovoiman Maahan ylöspäin ja jännitysvoiman vastavoimaksi lampun voiman johtoon alaspäin. Valinnainen jatko: vastaus perustelee, että vastavoimat vaikuttavat Maahan ja johtoon, eivät lamppuun, joten ne eivät kuulu lampun voimakuvioon. | Valinnainen jatko: nimesin painon vastavoimaksi lampun vetovoiman Maahan ylöspäin ja jännitysvoiman vastavoimaksi lampun voiman johtoon alaspäin. Valinnainen jatko: perustelin, että vastavoimat vaikuttavat Maahan ja johtoon, eivät lamppuun, joten ne eivät kuulu lampun voimakuvioon. |

## fi/FY4/fy4-3/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 96 | Kun kaksi kappaletta vaikuttavat toisiinsa, niiden välillä on **vuorovaikutus**: käsi työntää laatikkoa, naru vetää pulkkaa ja Maa vetää omenaa. | Kun kaksi kappaletta vaikuttaa toisiinsa, niiden välillä on **vuorovaikutus**: käsi työntää laatikkoa, naru vetää pulkkaa ja Maa vetää omenaa. |
| 97 | Pystysuunnassa paino ja jään tukivoima eli jään kiveä ylöspäin tukeva, pintaa vastaan kohtisuora voima kumoavat toisensa. | Pystysuunnassa paino ja jään tukivoima kumoavat toisensa. Tukivoima on pintaa vastaan kohtisuora voima, jolla jää tukee kiveä ylöspäin. |
| 98 | Saman työnnön voi tarkastella kahdella tavalla. | Samaa työntöä voi tarkastella kahdella tavalla. |
| 99 | Siksi kun systeeminä ovat A ja B yhdessä, vuorovaikutusparin voimia ei piirretä systeemin voimakuvioon, jossa on vain ulkopuoliset voimat. | Siksi vuorovaikutusparin voimia ei piirretä systeemin voimakuvioon, kun systeeminä ovat A ja B yhdessä: kuviossa on vain ulkopuoliset voimat. |
| 100 | Ensimmäisen lain mukaan näin ei ole: liukuvaan curlingkiveen ei vaikuta mikään eteenpäin, ja se hidastuu vain kitkan takia. | Ensimmäisen lain mukaan näin ei ole: liukuvaan curlingkiveen ei vaikuta mikään eteenpäin osoittava voima, ja se hidastuu vain kitkan takia. |

## fi/FY4/fy4-4/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 101 | Hidastuessaan hissi saa kiihtyvyyden alas, vaikka se liikkuu yhä ylöspäin. | Kun hissi hidastuu, sen kiihtyvyys osoittaa alas, vaikka se liikkuu yhä ylöspäin. |
| 102 | Köyden voima on painoa suurempi vain nousua aloittaessa. | Köyden voima on painoa suurempi vain nousun alkaessa. |
| 103 | Vastauslaatikkoon kärryn massa. | Kirjoita vastauslaatikkoon kärryn massa. |
| 104 | b) Mitkä suureet piti pitää vakioina, jotta mittaukset ovat vertailukelpoisia? Vastauslaatikkoon vetävän voiman suuruus. | b) Mitkä suureet piti pitää vakioina, jotta mittaukset olisivat vertailukelpoisia? Kirjoita vastauslaatikkoon vetävän voiman suuruus. |
| 105 | Vastauslaatikkoon köyden jännitysvoiman suuruus. | Kirjoita vastauslaatikkoon köyden jännitysvoiman suuruus. |
| 106 | Jos rivin luulee virheelliseksi, ajattelee, että kaikki kappaleeseen vaikuttavat voimat lasketaan yhteen samanmerkkisinä. | Rivi voi näyttää virheelliseltä, jos ajattelee, että kaikki kappaleeseen vaikuttavat voimat lasketaan yhteen samanmerkkisinä. |
| 107 | Tämä syntyy, kun tonnit jäävät kiloiksi: $400\,\text{kg} \cdot 0{,}37\,\text{m/s}^2 \approx 150\,\text{N}$. | Tähän päädytään, kun tonnit luetaan kilogrammoiksi: $400\,\text{kg} \cdot 0{,}37\,\text{m/s}^2 \approx 150\,\text{N}$. |
| 108 | Mikä päättely tuottaa vastauksesi? | Miten päättelit vastauksesi? |
| 109 | Luvun $80$ jakaminen luvulla $60$ antaisi $1{,}3$ ja voimaksi $5{,}3\cdot10^{5}\,\text{N}$, $3{,}6$ kertaa liikaa. | Luvun $80$ jakaminen luvulla $60$ antaisi $1{,}3$ ja voimaksi $5{,}3\cdot10^{5}\,\text{N}$, joka on $3{,}6$-kertainen oikeaan arvoon verrattuna. |
| 110 | Vaakasuora kokonaisvoima antaa kiihtyvyyden: $ma \approx 1{,}5\cdot10^{5}\,\text{N}$, noin $26$ kertaa pienempi kuin paino. | Vaakasuora kokonaisvoima antaa kiihtyvyyden: $ma \approx 1{,}5\cdot10^{5}\,\text{N}$, ja paino on noin $26$ kertaa niin suuri. |
| 111 | Kuinka kauan lastatulta autolta kestää kiihtyä levosta nopeuteen $36\,\text{km/h}$? | Kuinka kauan lastatulta autolta kuluu kiihdytykseen levosta nopeuteen $36\,\text{km/h}$? |
| 112 | Vastauslaatikkoon kitkavoiman suuruus. | Kirjoita vastauslaatikkoon kitkavoiman suuruus. |
| 113 | Vastauslaatikkoon c)-kohdan tukivoima. | Kirjoita vastauslaatikkoon c)-kohdan tukivoima. |

## fi/FY4/fy4-4/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 114 | **Järkevyys:** Kokonaisvoima on hieman yli kaksi kertaa niin monta newtonia kuin massa on kilogrammoja, joten kiihtyvyys on hieman yli $2\,\text{m/s}^2$. | **Järkevyys:** Kokonaisvoiman lukuarvo on hieman yli kaksi kertaa niin suuri kuin massan lukuarvo, joten kiihtyvyys on hieman yli $2\,\text{m/s}^2$. |
| 115 | **Järkevyys:** Massa kasvaa $2{,}5$-kertaiseksi, joten kiihtyvyys pienenee $2{,}5$-kertaisesti ja aika pitenee $2{,}5$-kertaiseksi: $2{,}5\cdot 8{,}0\,\text{s} = 20\,\text{s}$. | **Järkevyys:** Massa kasvaa $2{,}5$-kertaiseksi, joten kiihtyvyys jaetaan luvulla $2{,}5$ ja aika pitenee $2{,}5$-kertaiseksi: $2{,}5\cdot 8{,}0\,\text{s} = 20\,\text{s}$. |
| 116 | **Järkevyys:** Hidastuvuus on $18\,\text{N} : 30\,\text{kg} = 0{,}60\,\text{m/s}^2$, joten nopeus pienenee sekunnissa $0{,}6\,\text{m/s}$, ja $4{,}0\,\text{m/s}$ kuluu noin seitsemässä sekunnissa. | **Järkevyys:** Hidastuvuus on $18\,\text{N} : 30\,\text{kg} = 0{,}60\,\text{m/s}^2$, joten nopeus pienenee sekunnissa $0{,}6\,\text{m/s}$, ja nopeus $4{,}0\,\text{m/s}$ pienenee nollaan noin seitsemässä sekunnissa. |
| 117 | Väite, jonka mukaan köyden voima on aina painoa suurempi, pätee vain nousua aloittaessa. | Väite, jonka mukaan köyden voima on aina painoa suurempi, pätee vain nousun alkaessa. |
| 118 | **Järkevyys:** Kiekon paino on $0{,}170\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \approx 1{,}67\,\text{N}$, joten isku on noin $40$ kertaa painon suuruinen, kun kiihtyvyys on noin $40$ kertaa putoamiskiihtyvyys: $400 : 9{,}81 \approx 41$. | **Järkevyys:** Kiekon paino on $0{,}170\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \approx 1{,}67\,\text{N}$, joten iskun voima on noin $40$ kertaa niin suuri kuin paino, kun kiihtyvyys on noin $40$ kertaa niin suuri kuin putoamiskiihtyvyys: $400 : 9{,}81 \approx 41$. |
| 119 | Kulmakertoimen ja suoran mielekkyyden edellytys on, että vain massa muuttuu: vetävän voiman, alustan ja kitkan pitää pysyä samoina. | Kuvaajasta tulee suora vain, jos pelkkä massa muuttuu: vetävän voiman, alustan ja kitkan pitää pysyä samoina. |
| 120 | Köyden täytyy vetää ylöspäin painoa enemmän, jotta kokonaisvoima osoittaa ylös. | Köyden täytyy vetää ylöspäin painoa suuremmalla voimalla, jotta kokonaisvoima osoittaa ylös. |
| 121 | Taulukon arvo $g = 1{,}622\,\text{m/s}^2$ on tarkempi kuin kiihtyvyys; eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | Taulukon arvo $g = 1{,}622\,\text{m/s}^2$ on tarkempi kuin kiihtyvyys; eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella. |
| 122 | Kokonaisvoima on tässä nettovoima: veto miinus vierintä- ja ilmanvastus. | Kokonaisvoima on tässä vetovoima, josta on vähennetty vierimisvastus ja ilmanvastus. |

## fi/FY4/fy4-4/exit-ticket.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 123 | Montako kertaa suuremmaksi kiihtyvyys muuttuu? Neljä kertaa suuremmaksi. | Kuinka moninkertaiseksi kiihtyvyys muuttuu? Nelinkertaiseksi. |

## fi/FY4/fy4-4/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 124 | Mikä ratkaisee, kuinka nopeasti kappaleen nopeus muuttuu, ja miksi sama moottori ei vie lastattua autoa yhtä nopeasti vauhtiin? | Mikä ratkaisee, kuinka nopeasti kappaleen nopeus muuttuu, ja miksi sama moottori ei kiihdytä lastattua autoa yhtä nopeasti? |
| 125 | Kertaa: voimat paikallaan olevaan kappaleeseen | Kertaa: paikallaan olevaan kappaleeseen vaikuttavat voimat |
| 126 | Kiihtyvyys kaksinkertaistuu: nopeus kasvaa joka sekunti kaksi kertaa enemmän. | Kiihtyvyys kaksinkertaistuu: nopeus kasvaa joka sekunti kaksi kertaa niin paljon. |
| 127 | Kärry saavuttaa kaksi kertaa suuremman nopeuden ja jatkaa sitten tasaisesti. | Kärry saavuttaa kaksi kertaa niin suuren nopeuden ja jatkaa sitten tasaisesti. |
| 128 | Mallin arvoissa sama $1{,}0\,\text{kg}$:n kärry kiihtyy $1{,}0\,\text{m/s}^2$ voimalla $1{,}0\,\text{N}$ ja $2{,}0\,\text{m/s}^2$ voimalla $2{,}0\,\text{N}$. | Mallin arvoissa saman $1{,}0\,\text{kg}$:n kärryn kiihtyvyys on $1{,}0\,\text{m/s}^2$ voimalla $1{,}0\,\text{N}$ ja $2{,}0\,\text{m/s}^2$ voimalla $2{,}0\,\text{N}$. |
| 129 | Sama voima muuttaa kaksi kertaa massiivisemman kappaleen nopeutta puolet hitaammin. | Kun massa kaksinkertaistuu, sama voima antaa kappaleelle vain puolet alkuperäisestä kiihtyvyydestä. |
| 130 | Kiihtyvyys on nolla siihen asti, kunnes kärry pysähtyy, ja osoittaa sitten vasemmalle. | Kiihtyvyys on nolla, kunnes kärry pysähtyy, ja osoittaa sitten vasemmalle. |
| 131 | Alkutila valitsee massan $1{,}0\,\text{kg}$ ja kärryn levosta, ja naru vetää oikealle. | Paina *Alkutila*: massa on $1{,}0\,\text{kg}$, kärry lähtee levosta ja naru vetää oikealle. |
| 132 | Alkutila valitsee voiman $1{,}0\,\text{N}$ ja kärryn levosta, ja naru vetää oikealle. | Paina *Alkutila*: voima on $1{,}0\,\text{N}$, kärry lähtee levosta ja naru vetää oikealle. |
| 133 | Alkutila valitsee voiman $2{,}0\,\text{N}$, massan $1{,}0\,\text{kg}$ ja kärryn, joka liikkuu alussa oikealle. | Paina *Alkutila*: voima on $2{,}0\,\text{N}$, massa on $1{,}0\,\text{kg}$ ja kärry liikkuu alussa oikealle. |
| 134 | Vastaus kertoo, että kiihtyvyys kaksinkertaistuu, kun kokonaisvoima kaksinkertaistuu ja massa pysyy samana. Vastaus kertoo, että kiihtyvyys puolittuu, kun massa kaksinkertaistuu ja voima pysyy samana. Vastaus käyttää omia simulaation lukemia, esimerkiksi kahta kiihtyvyyttä ja niiden suhdetta. Vastaus selittää kuorma-auton hitaamman kiihtymisen suuremmalla massalla eikä painolla, jonka tien tukivoima kumoaa. | Kerroin, että kiihtyvyys kaksinkertaistuu, kun kokonaisvoima kaksinkertaistuu ja massa pysyy samana. Kerroin, että kiihtyvyys puolittuu, kun massa kaksinkertaistuu ja voima pysyy samana. Käytin omia simulaation lukemia, esimerkiksi kahta kiihtyvyyttä ja niiden suhdetta. Selitin kuorma-auton hitaamman kiihtymisen suuremmalla massalla enkä painolla, jonka tien tukivoima kumoaa. |
| 135 | Kun tien voima renkaisiin on sama, kiihtyvyys on yhtä monta kertaa pienempi. | Kun tien voima renkaisiin on sama, kiihtyvyys pienenee samassa suhteessa kuin massa kasvaa. |
| 136 | Kiihtyvyys $1\,\text{m/s}^2$ tarkoittaa, että kärryn nopeus kasvaa sekunnissa $1\,\text{m/s}$:lla, mikä sopii reippaaseen työntöön. | Kiihtyvyys $1\,\text{m/s}^2$ tarkoittaa, että kärryn nopeus kasvaa joka sekunti $1\,\text{m/s}$, mikä sopii reippaaseen työntöön. |

## fi/FY4/fy4-4/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 137 | Vasta sitten paljasta ratkaisu ja vaunun B kiihtyvyysnuoli. | Vasta sitten paljasta ratkaisu ja kärryn B kiihtyvyysnuoli. |

## fi/FY4/fy4-4/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 138 | Kun sama kokonaisvoima vaikuttaa kaksi kertaa massiivisempaan kärryyn, kiihtyvyys puolittuu. | Kun sama kokonaisvoima vaikuttaa kärryyn, jonka massa on kaksinkertainen, kiihtyvyys puolittuu. |
| 139 | Kuvaajassa kumpikin massa antaa origon kautta kulkevan suoran, ja raskaamman kärryn suora on puolet loivempi. | Kuvaajassa kumpikin massa antaa origon kautta kulkevan suoran, ja raskaamman kärryn suoran kulmakerroin on puolet kevyemmän kärryn suoran kulmakertoimesta. |
| 140 | Esimerkiksi tasaisella nopeudella nousevaa elementtiä köysi vetää painon suuruisella voimalla, ja voimat kumoavat toisensa, mutta painon unohtava lasku antaisi kiihtyvyydeksi silloinkin noin $9{,}8\,\text{m/s}^2$. | Esimerkiksi tasaisella nopeudella nousevaa elementtiä köysi vetää painon suuruisella voimalla, ja voimat kumoavat toisensa, mutta jos paino unohdettaisiin, kiihtyvyydeksi saataisiin silloinkin noin $9{,}8\,\text{m/s}^2$. |

## fi/FY4/fy4-5/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 141 | Miten lattian tukivoima $N$ suhtautuu laatikon painoon $G$? | Onko lattian tukivoima $N$ yhtä suuri kuin laatikon paino $G$ vai sitä suurempi tai pienempi? |
| 142 | Ajatus, että liike tarvitsee eteenpäin osoittavan kokonaisvoiman, ei pidä: nopeus on vakio, joten kokonaisvoima on nolla ja $F = F_\mu$. | Ajatus, että liike tarvitsee eteenpäin osoittavan kokonaisvoiman, ei pidä paikkaansa: nopeus on vakio, joten kokonaisvoima on nolla ja $F = F_\mu$. |
| 143 | Ylhäältä katsottuna kitkattomalla jäällä lepää kappale, jonka massa on $2{,}5\,\text{kg}$. Kappaleeseen vaikuttaa kuvassa kaksi vaakasuoraa voimaa. | Kitkattomalla jäällä on kappale, jonka massa on $2{,}5\,\text{kg}$. Kuvassa kappale on piirretty ylhäältä katsottuna, ja siihen vaikuttaa kaksi vaakasuoraa voimaa. |
| 144 | Curlingkivi, jonka massa on $19\,\text{kg}$, irtoaa heittäjän kädestä nopeudella $2{,}0\,\text{m/s}$ ja liukuu suoraan, kunnes se pysähtyy $20\,\text{s}$ kuluttua. | Curlingkivi, jonka massa on $19\,\text{kg}$, irtoaa heittäjän kädestä nopeudella $2{,}0\,\text{m/s}$ ja liukuu suoraan, kunnes se pysähtyy $20\,\text{s}$:n kuluttua. |
| 145 | Nosto kestää $8{,}0\,\text{s}$ ja siinä on kolme vaihetta: kuorma kiihtyy hetkien $0{,}0\,\text{s}$ ja $2{,}0\,\text{s}$ välillä, liikkuu tasaisella nopeudella hetkien $2{,}0\,\text{s}$ ja $6{,}0\,\text{s}$ välillä ja hidastuu pysähtymiseen hetkien $6{,}0\,\text{s}$ ja $8{,}0\,\text{s}$ välillä. | Nosto kestää $8{,}0\,\text{s}$, ja siinä on kolme vaihetta: kuorma kiihtyy hetkien $0{,}0\,\text{s}$ ja $2{,}0\,\text{s}$ välillä, liikkuu tasaisella nopeudella hetkien $2{,}0\,\text{s}$ ja $6{,}0\,\text{s}$ välillä ja hidastuu pysähtymiseen hetkien $6{,}0\,\text{s}$ ja $8{,}0\,\text{s}$ välillä. |

## fi/FY4/fy4-5/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 146 | Jos tukivoimaksi saisi painoa suuremman, kiihtyvyyden suunta olisi valittu nopeuden mukaan, mikä on yleinen virhe. | Jos tukivoimaksi saa painoa suuremman arvon, kiihtyvyyden suunta on valittu nopeuden mukaan. Se on yleinen virhe. |
| 147 | **Mallivastaus:** Laatikkoon vaikuttavat kolme voimaa. | **Mallivastaus:** Laatikkoon vaikuttaa kolme voimaa. |
| 148 | **Kysytty:** miten lattian tukivoima $N$ suhtautuu laatikon painoon $G$, kun laatikkoa vedetään narulla vinosti ylöspäin eikä se liiku. | **Kysytty:** onko lattian tukivoima $N$ yhtä suuri kuin laatikon paino $G$ vai sitä suurempi tai pienempi, kun laatikkoa vedetään narulla vinosti ylöspäin eikä se liiku. |
| 149 | Korkeus on myös suurimman nopeuden ja ajan tulo: kiihdytys- ja hidastusvaihe kattavat yhdessä saman matkan kuin tasainen nopeus ajassa $2{,}0\,\text{s}$, joten $h = v_\text{max}\cdot 6{,}0\,\text{s} = 2{,}397\,\text{m/s}\cdot 6{,}0\,\text{s} = 14{,}4\,\text{m}$. | Korkeus on myös suurimman nopeuden ja ajan tulo: kiihdytys- ja hidastusvaiheessa kuorma nousee yhteensä saman matkan kuin tasaisella nopeudella ajassa $2{,}0\,\text{s}$, joten $h = v_\text{max}\cdot 6{,}0\,\text{s} = 2{,}397\,\text{m/s}\cdot 6{,}0\,\text{s} = 14{,}4\,\text{m}$. |

## fi/FY4/fy4-5/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 150 | Miten jään tukivoima $N$ vertautuu pulkan painoon $G$? | Onko jään tukivoima $N$ yhtä suuri kuin pulkan paino $G$ vai sitä suurempi tai pienempi? |
| 151 | Pystysuuntaisten voimien summa on nolla, mutta pystysuunnassa vaikuttavat kaksi voimaa ja narun voiman pystykomponentti: paino alas, tukivoima ylös ja pystykomponentti ylös. | Pystysuuntaisten voimien summa on nolla, mutta pystysuunnassa vaikuttaa kaksi voimaa ja narun voiman pystykomponentti: paino alas, tukivoima ylös ja pystykomponentti ylös. |
| 152 | Alkutila valitsee vedon, voiman $F = 100\,\text{N}$ ja massan $20\,\text{kg}$, jolloin pulkan paino on $196\,\text{N}$. | Paina *Alkutila*: pulkkaa vedetään voimalla $F = 100\,\text{N}$ ja sen massa on $20\,\text{kg}$, joten pulkan paino on $196\,\text{N}$. |
| 153 | Alkutila valitsee työnnön, voiman $F = 100\,\text{N}$ ja massan $20\,\text{kg}$. | Paina *Alkutila*: pulkkaa työnnetään voimalla $F = 100\,\text{N}$ ja sen massa on $20\,\text{kg}$. |
| 154 | Kahvan voiman pystykomponentti osoittaa alas, joten jään on tuettava painon lisäksi sitä. | Kahvan voiman pystykomponentti osoittaa alas, joten jään tukivoiman on kumottava painon lisäksi myös se. |
| 155 | Vastaus kertoo, että narun voima jaetaan vaakakomponenttiin $F\cos\alpha$ ja pystykomponenttiin $F\sin\alpha$. Vastaus kertoo, että pystykomponentti kannattelee osan painosta, joten tukivoima on $G - F\sin\alpha$. Vastaus kertoo, että vain vaakakomponentti kiihdyttää pulkkaa, joten $a = \dfrac{F\cos\alpha}{m}$ pienenee kulman kasvaessa. Vastaus käyttää simulaation lukemaa, esimerkiksi tukivoimaa tai kiihtyvyyttä kahdella eri kulmalla. | Kerroin, että narun voima jaetaan vaakakomponenttiin $F\cos\alpha$ ja pystykomponenttiin $F\sin\alpha$. Kerroin, että pystykomponentti kannattelee osan painosta, joten tukivoima on $G - F\sin\alpha$. Kerroin, että vain vaakakomponentti kiihdyttää pulkkaa, joten $a = \dfrac{F\cos\alpha}{m}$ pienenee kulman kasvaessa. Käytin simulaation lukemaa, esimerkiksi tukivoimaa tai kiihtyvyyttä kahdella eri kulmalla. |
| 156 | Mitkä niistä ovat pystysuoria tai niillä on pystykomponentti? | Mitkä niistä ovat pystysuoria, ja millä niistä on pystykomponentti? |
| 157 | Vaakasuunnasta kitka on $F\cos\alpha \approx 1{,}7\,\text{N}$, pienempi kuin vaa'an voima, kuten vinossa vedossa pitääkin. | Vaakasuunnan yhtälöstä kitkaksi saadaan $F\cos\alpha \approx 1{,}7\,\text{N}$, joka on pienempi kuin vaa'an voima, kuten vinossa vedossa pitääkin. |
| 158 | Jos kala laskettaisiin alas samalla kiihtyvyydellä, siima tarvitsisi vain $m(g - a) \approx 17\,\text{N}$. | Jos kala laskettaisiin alas samalla kiihtyvyydellä, siiman jännitysvoimaksi riittäisi $m(g - a) \approx 17\,\text{N}$. |
| 159 | Vinot vaijerit tarvitsevat enemmän, koska vain osa voimasta on pystysuuntaista, joten $51\,\text{N} > 39\,\text{N}$ on järkevä. Mitä loivemmassa vaijerit ovat, sitä suurempi jännitysvoima tarvitaan. | Vinoissa vaijereissa jännitysvoiman on oltava suurempi, koska vain osa voimasta on pystysuuntaista, joten $51\,\text{N} > 39\,\text{N}$ on järkevä. Mitä loivemmassa kulmassa vaijerit ovat, sitä suurempi jännitysvoima tarvitaan. |

## fi/FY4/fy4-5/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 160 | Kysy ennen voimakuviota, mitkä voimat tulevat. | Kysy ennen voimakuviota, mitkä voimat siihen piirretään. |

## fi/FY4/fy4-5/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 161 | Ylöspäin osoittava osa kannattelee laatikkoa, joten lattian ei tarvitse tukea sitä yhtä paljon kuin paikallaan seistessä. | Ylöspäin osoittava osa kannattelee laatikkoa, joten lattian ei tarvitse tukea sitä yhtä paljon kuin silloin, kun laatikko vain seisoo paikallaan. |
| 162 | Voimakuvio piirretään aina samoilla kahdeksalla vaiheella. | Voimakuvio piirretään aina samoissa kahdeksassa vaiheessa. |
| 163 | Kitkan nuoli alkaa kosketuspinnan kulmasta kappaleen ulkopuolelle tai päättyy siihen. Sitä ei piirretä kappaleen sivua pitkin sivun keskeltä. | Kitkan nuoli lähtee kosketuspinnan kulmasta kappaleesta poispäin tai päättyy kulmaan. Sitä ei piirretä alkamaan sivun keskeltä eikä kulkemaan kappaleen sivua pitkin. |
| 164 | **Liikeyhtälö.** Vasta nyt valitaan akselit ja kirjoitetaan Newtonin toinen laki komponenteittain kuvion voimista ja etumerkeistä. | **Liikeyhtälö.** Vasta nyt valitaan akselit ja kirjoitetaan Newtonin toinen laki komponenteittain kuvion voimien ja niiden suuntien perusteella. |
| 165 | Esimerkiksi kevään 2025 heliumpallotehtävässä puuttuva, ylimääräinen tai väärään suuntaan piirretty voima vei kaikki voimakuvion pisteet, ja nopeuden tai kiihtyvyyden piirtäminen pallon voimaksi samoin. | Esimerkiksi kevään 2025 heliumpallotehtävässä puuttuva, ylimääräinen tai väärään suuntaan piirretty voima vei kaikki voimakuvion pisteet, ja samoin kävi, jos nopeus tai kiihtyvyys oli piirretty pallon voimaksi. |

## fi/FY4/fy4-6/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 166 | Kappale on levossa $30^\circ$:n kaltevalla tasolla. | Kappale on levossa kaltevalla tasolla, jonka kaltevuuskulma on $30^\circ$. |
| 167 | Lattia ei ole jäätä, ja kerroin $0{,}5$ on yli kolmekymmentä kertaa suurempi. | Lattia ei ole jäätä, ja kerroin $0{,}5$ on yli kolmekymmentä kertaa niin suuri kuin jäällä. |
| 168 | Pulkka lähtee levosta liukumaan $20^\circ$:n kaltevuuskulman mäessä ja saavuttaa $4{,}0\,\text{s}$:ssa nopeuden $8{,}0\,\text{m/s}$. | Pulkka lähtee levosta liukumaan alas mäkeä, jonka kaltevuuskulma on $20^\circ$, ja saavuttaa $4{,}0\,\text{s}$:ssa nopeuden $8{,}0\,\text{m/s}$. |
| 169 | Alla on esimerkkiaineisto: puupalikan liukukitka mitattu eri tukivoimilla. | Alla on esimerkkiaineisto, jossa puupalikan liukukitka on mitattu eri tukivoimilla. |
| 170 | Palikan päälle lisättiin painoja, ja jokaisella massalla luettiin vaa'an näyttämä veto. | Palikan päälle lisättiin punnuksia, ja jokaisella massalla luettiin vaa'an näyttämä veto. |
| 171 | Palikan ja painojen yhteismassa $m$ ja vaa'an veto $F$ | Palikan ja punnusten yhteismassa $m$ ja vaa'an veto $F$ |
| 172 | Piirrä $(t, F)$-kuvaaja ja lue taulukosta suurin lukema lähtökitkaksi ja tasaisen liikkeen aikainen vetovoima. | Piirrä $(t, F)$-kuvaaja. Lue taulukosta lähtökitka, joka on suurin lukema, ja vetovoima tasaisen liikkeen aikana. |
| 173 | Palikan tukivoimalla ei ole mittauspistettä, joten lue kitkavoima kuvaajaan sovitetulta suoralta. | Palikan tukivoiman kohdalla ei ole mittauspistettä, joten lue kitkavoima kuvaajaan sovitetulta suoralta. |
| 174 | Avolava-auton lavalla on $50\,\text{kg}$:n laatikko, joka ei ole kiinnitetty. | Avolava-auton lavalla on $50\,\text{kg}$:n laatikko, jota ei ole kiinnitetty. |
| 175 | Kuinka suuri olisi laatikon kiihtyvyys samalla rinteellä ja samalla pinnalla Kuun pinnalla, jossa putoamiskiihtyvyys on $1{,}62\,\text{m/s}^2$? | Kuinka suuri laatikon kiihtyvyys olisi samanlaisella rinteellä Kuussa, jossa putoamiskiihtyvyys on $1{,}62\,\text{m/s}^2$? Rinteen pinta on samanlainen kuin Maassa. |
| 176 | c) Märkä tie viettää alamäkeen $6{,}0^\circ$:n kulmassa. | c) Märkä tie viettää alaspäin $6{,}0^\circ$:n kulmassa. |

## fi/FY4/fy4-6/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 177 | Maan kiihtyvyydestä saadaan $\mu$, ja Kuussa sama laki antaa uuden kiihtyvyyden. | Laatikon kiihtyvyydestä Maassa saadaan $\mu$, ja Kuussa sama laki antaa uuden kiihtyvyyden. |
| 178 | **Vastaus:** $0{,}33\,\text{m/s}^2$, kaksi merkitsevää numeroa kuten Maan kiihtyvyydessä $2{,}0\,\text{m/s}^2$. **Järkevyys:** Sekä paino että kitka ovat Kuussa noin kuudesosan Maan arvosta, joten myös kiihtyvyys on noin kuudesosa. | **Vastaus:** $0{,}33\,\text{m/s}^2$, kaksi merkitsevää numeroa kuten laatikon kiihtyvyydessä Maassa, $2{,}0\,\text{m/s}^2$. **Järkevyys:** Sekä paino että kitka ovat Kuussa noin kuudesosa Maan arvosta, joten myös kiihtyvyys on noin kuudesosa. |
| 179 | Kerroin $0{,}014$ on MAFY-taulukosta (*Kitkakertoimia*, teräs–jää, liukukitkakerroin); eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | Arvo $0{,}014$ löytyy MAFY-taulukosta *Kitkakertoimia* (teräs–jää, liukukitkakerroin); eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella. |

## fi/FY4/fy4-6/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 180 | Suoraan ylöspäin, painoa vastakkaiseen suuntaan. | Suoraan ylöspäin, painoon nähden vastakkaiseen suuntaan. |
| 181 | Pinnat ovat samanlaiset, mutta toinen laatikko on kaksi kertaa raskaampi. | Pinnat ovat samanlaiset, mutta toisen laatikon massa on kaksi kertaa niin suuri kuin toisen. |
| 182 | Kuvaaja merkitsee kitkavoiman jokaisella kokeilemallasi kulmalla. | Kuvaajaan tulee näkyviin kitkavoima jokaisella kokeilemallasi kulmalla. |
| 183 | Alkutila valitsee puu puulla -pinnat ja massan $2{,}0\,\text{kg}$. | Paina *Alkutila*: pintapari on puu puulla ja massa on $2{,}0\,\text{kg}$. |
| 184 | $\mu_0 = \tan\alpha_0$, missä $\alpha_0$ on viimeisen paikallaan pysymiskulman ja ensimmäisen liukumiskulman puoliväli. | $\mu_0 = \tan\alpha_0$, missä $\alpha_0$ on puolivälissä kahta kulmaa: viimeistä, jolla laatikko pysyy paikallaan, ja ensimmäistä, jolla se liukuu. |
| 185 | Alkutila valitsee puu puulla -pinnat ja kulman $35^\circ$, jolla laatikko liukuu. | Paina *Alkutila*: pintapari on puu puulla ja kulma on $35^\circ$. Tällä kulmalla laatikko liukuu. |
| 186 | Vastaus muuttaa yhtä suuretta kerrallaan ja kertoo, mitkä arvot pidetään samoina. Vastaus valitsee arvot niin, että laatikko liukuu jokaisessa kokeessa, ja kirjaa kolme kiihtyvyyttä. Vastaus kertoo, mitä kokeesta voi päätellä ja mitä ei: muiden suureiden vaikutusta ei tutkittu, ja luvut ovat mallin arvoja. | Muutin yhtä suuretta kerrallaan ja kerroin, mitkä arvot pidin samoina. Valitsin arvot niin, että laatikko liukuu jokaisessa kokeessa, ja kirjasin kolme kiihtyvyyttä. Kerroin, mitä kokeesta voi päätellä ja mitä ei: muiden suureiden vaikutusta ei tutkittu, ja luvut ovat mallin arvoja. |
| 187 | Vastaus kertoo, että levossa lepokitka on yhtä suuri kuin rinteen suuntainen komponentti $G_x = mg\sin\alpha$ ja kasvaa kulman mukana. Vastaus kertoo, että tukivoima $N = mg\cos\alpha$ ja siksi lepokitkan yläraja $\mu_0 N$ pienenevät kulman kasvaessa, ja liukuminen alkaa, kun $G_x$ ylittää ylärajan. Vastaus kertoo, että sekä rinteen suuntainen komponentti että kitka ovat verrannollisia massaan, joten massa supistuu. Vastaus käyttää simulaation lukemia, esimerkiksi kitkaa kahdella kulmalla tai kiihtyvyyttä kahdella massalla. | Kerroin, että levossa lepokitka on yhtä suuri kuin rinteen suuntainen komponentti $G_x = mg\sin\alpha$ ja kasvaa kulman mukana. Kerroin, että tukivoima $N = mg\cos\alpha$ ja siksi lepokitkan yläraja $\mu_0 N$ pienenevät kulman kasvaessa, ja liukuminen alkaa, kun $G_x$ ylittää ylärajan. Kerroin, että sekä rinteen suuntainen komponentti että kitka ovat verrannollisia massaan, joten massa supistuu. Käytin simulaation lukemia, esimerkiksi kitkaa kahdella kulmalla tai kiihtyvyyttä kahdella massalla. |
| 188 | Sekä $G_x$ että kitka ovat verrannollisia massaan, joten massa supistuu, ja kulmalla $35^\circ$ kiihtyvyys on $3{,}22\,\text{m/s}^2$ kaikilla massoilla, mikä näkyy koe 2:n taulukossa. Rajakulman riippumattomuus massasta seuraa ehdosta $\tan\alpha_0 = \mu_0$, jossa massaa ei ole; sitä ei mitattu. | Sekä $G_x$ että kitka ovat verrannollisia massaan, joten massa supistuu, ja kulmalla $35^\circ$ kiihtyvyys on $3{,}22\,\text{m/s}^2$ kaikilla massoilla, mikä näkyy kokeen 2 taulukossa. Rajakulma ei riipu massasta, koska massaa ei ole ehdossa $\tan\alpha_0 = \mu_0$. Tätä ei mitattu simulaatiolla. |

## fi/FY4/fy4-6/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 189 | Painon ja komponentin $G_y$ välinen kulma on sama $\alpha$ kuin rinteen kaltevuuskulma, koska kumpikin on kohtisuorassa omaa vastinsuoraansa vastaan: paino vaakatasoa ja $G_y$ rinnettä. | Painon ja komponentin $G_y$ välinen kulma on sama $\alpha$ kuin rinteen kaltevuuskulma, koska paino on kohtisuorassa vaakatasoa vastaan ja $G_y$ kohtisuorassa rinnettä vastaan. |

## fi/FY4/fy4-7/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 190 | Jos nopeus sijoitettaisiin kilometreinä tunnissa, tulos olisi lähes $13$ kertaa liian suuri, koska $3{,}6^2 \approx 13$. | Jos nopeus sijoitettaisiin kilometreinä tunnissa, tulos olisi lähes $13$-kertainen oikeaan verrattuna, koska $3{,}6^2 \approx 13$. |
| 191 | Kaupunkivauhtinen kuorma-auto kantaa siis yhtä paljon liike-energiaa kuin moottoritienopeutta hieman ylittävä henkilöauto. | Kaupunkivauhtia ajavalla kuorma-autolla on siis yhtä paljon liike-energiaa kuin henkilöautolla, joka ajaa hieman yli moottoritienopeuden. |

## fi/FY4/fy4-7/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 192 | Kun hänen nopeutensa rampin juurella kaksinkertaistuu arvosta $3{,}0\,\text{m/s}$ arvoon $6{,}0\,\text{m/s}$, hän nousee neljä kertaa korkeammalle. | Kun hänen nopeutensa rampin juurella kaksinkertaistuu arvosta $3{,}0\,\text{m/s}$ arvoon $6{,}0\,\text{m/s}$, hän nousee neljä kertaa niin korkealle. |
| 193 | Kolme kertaa korkeammalle, koska nopeus on kolminkertainen. | Kolme kertaa niin korkealle, koska nopeus on kolminkertainen. |
| 194 | Mallin arvoissa kärry nousee nopeudella $1{,}0\,\text{m/s}$ korkeudelle $0{,}051\,\text{m}$ ja nopeudella $3{,}0\,\text{m/s}$ korkeudelle $0{,}46\,\text{m}$, eli yhdeksän kertaa korkeammalle. Kuusi kertaa korkeammalle, koska nopeuden kerroin kaksinkertaistuu nousukorkeudessa: $3 \cdot 2 = 6$. | Mallin arvoissa kärry nousee nopeudella $1{,}0\,\text{m/s}$ korkeudelle $0{,}051\,\text{m}$ ja nopeudella $3{,}0\,\text{m/s}$ korkeudelle $0{,}46\,\text{m}$, eli yhdeksän kertaa niin korkealle. Kuusi kertaa niin korkealle, koska nopeuden kerroin kaksinkertaistuu nousukorkeudessa: $3 \cdot 2 = 6$. |
| 195 | Kolminkertaisella nopeudella kärry nousee kolme kertaa pidempään ja sen keskinopeus on kolminkertainen, joten korkeus on $3 \cdot 3 = 9$-kertainen. | Kolminkertaisella nopeudella kärryn nousu kestää kolme kertaa niin kauan, ja kärryn keskinopeus on kolminkertainen, joten korkeus on $3 \cdot 3 = 9$-kertainen. |
| 196 | Yhdeksän kertaa korkeammalle, koska nousukorkeus kasvaa nopeuden neliössä. | Yhdeksän kertaa niin korkealle, koska nousukorkeus kasvaa nopeuden neliössä. |
| 197 | Alle kolme kertaa korkeammalle, koska ramppi hidastaa nopeaa kärryä voimakkaammin. | Alle kolme kertaa niin korkealle, koska ramppi hidastaa nopeaa kärryä voimakkaammin. |
| 198 | Alkutila asettaa massaksi $m = 1{,}0\,\text{kg}$ ja loivan rampin ilman kitkaa ja lukitsee ne. | Paina *Alkutila*: massa on $m = 1{,}0\,\text{kg}$ ja ramppi on loiva ja kitkaton. Näitä ei voi muuttaa tässä kokeessa. |
| 199 | Kuinka monta kertaa korkeammalle kärry nousee nopeudella $3{,}0\,\text{m/s}$ kuin nopeudella $1{,}0\,\text{m/s}$? | Kuinka monta kertaa niin korkealle kärry nousee nopeudella $3{,}0\,\text{m/s}$ kuin nopeudella $1{,}0\,\text{m/s}$? |
| 200 | Kysytään, monta kertaa korkeammalle nopeampi kärry nousee: suurempi korkeus jaetaan pienemmällä. **Annettu:** taulukosta nousukorkeudet $h_1 = 0{,}051\,\text{m}$ nopeudella $v_1 = 1{,}0\,\text{m/s}$ ja $h_3 = 0{,}459\,\text{m}$ nopeudella $v_3 = 3{,}0\,\text{m/s}$; kitkaa ei ole, ja massa ja ramppi ovat samat ¶  ¶ **Kysytty:** korkeuksien suhde $\tfrac{h_3}{h_1}$ eli kuinka monta kertaa korkeammalle nopeampi kärry nousee (ei yksikköä) ¶  ¶ **Periaate:** Kokeessa muutettiin vain alkunopeutta, joten korkeuksien ero johtuu nopeudesta. | Kysytään, kuinka monta kertaa niin korkealle nopeampi kärry nousee kuin hitaampi: suurempi korkeus jaetaan pienemmällä. **Annettu:** taulukosta nousukorkeudet $h_1 = 0{,}051\,\text{m}$ nopeudella $v_1 = 1{,}0\,\text{m/s}$ ja $h_3 = 0{,}459\,\text{m}$ nopeudella $v_3 = 3{,}0\,\text{m/s}$; kitkaa ei ole, ja massa ja ramppi ovat samat ¶  ¶ **Kysytty:** korkeuksien suhde $\tfrac{h_3}{h_1}$ eli kuinka monta kertaa niin korkealle nopeampi kärry nousee kuin hitaampi (ei yksikköä) ¶  ¶ **Periaate:** Kokeessa muutettiin vain alkunopeutta, joten korkeuksien ero johtuu nopeudesta. |
| 201 | **Sijoitus:** $\dfrac{h_3}{h_1} = \dfrac{0{,}459\,\text{m}}{0{,}051\,\text{m}} \approx 9{,}0$ ¶  ¶ **Vastaus:** $9{,}0$ kertaa korkeammalle. | **Sijoitus:** $\dfrac{h_3}{h_1} = \dfrac{0{,}459\,\text{m}}{0{,}051\,\text{m}} \approx 9{,}0$ ¶  ¶ **Vastaus:** $9{,}0$ kertaa niin korkealle. |
| 202 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja kitkattoman rampin ja lukitsee ne. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja ramppi on kitkaton. Näitä ei voi muuttaa tässä kokeessa. |
| 203 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja loivan rampin ja lukitsee ne. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja ramppi on loiva. Näitä ei voi muuttaa tässä kokeessa. |
| 204 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$ ja loivan rampin ilman kitkaa ja lukitsee ne. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$ ja ramppi on loiva ja kitkaton. Näitä ei voi muuttaa tässä kokeessa. |
| 205 | Kerron, että kolminkertaisella nopeudella kärry nousi yhdeksän kertaa korkeammalle, eli nousukorkeus ja liike-energia kasvavat nopeuden neliössä. Kerron, että loivassa ja jyrkässä rampissa nousukorkeus ja paluunopeus olivat samat, joten painovoiman potentiaalienergia riippuu vain korkeudesta. Kerron, että kitkan kanssa kärry nousi matalammalle ja palasi hitaammin, koska osa mekaanisesta energiasta muuttui sisäenergiaksi. Sanon, että luvut ovat simulaation mallin arvoja. | Kerroin, että kolminkertaisella nopeudella kärry nousi yhdeksän kertaa niin korkealle, eli nousukorkeus ja liike-energia kasvavat nopeuden neliössä. Kerroin, että loivassa ja jyrkässä rampissa nousukorkeus ja paluunopeus olivat samat, joten painovoiman potentiaalienergia riippuu vain korkeudesta. Kerroin, että kitkan kanssa kärry nousi matalammalle ja palasi hitaammin, koska osa mekaanisesta energiasta muuttui sisäenergiaksi. Sanoin, että luvut ovat simulaation mallin arvoja. |
| 206 | Nopeutta ei korota toiseen, jolloin tulos on $18\,000\,\text{J}$. | Nopeutta ei koroteta toiseen, jolloin tulos on $18\,000\,\text{J}$. |
| 207 | Kumpaan voimaan liittyy potentiaalienergia? | Liittyykö potentiaalienergia jousivoimaan, kitkaan, molempiin vai ei kumpaankaan? |
| 208 | Selitä alun ilmiö: miksi kaksi kertaa nopeampi rullalautailija nousee rampissa neljä kertaa korkeammalle? | Selitä alun ilmiö: miksi rullalautailija nousee rampissa neljä kertaa niin korkealle, kun hänen nopeutensa kaksinkertaistuu? |
| 209 | Sanon, että lautailijan liike-energia muuttuu nousussa potentiaalienergiaksi. Perustelen, että liike-energia $\tfrac{1}{2}\,m v^2$ on verrannollinen nopeuden neliöön, joten kaksinkertaisella nopeudella sitä on neljä kertaa enemmän. Perustelen, että potentiaalienergia $m g h$ on verrannollinen korkeuteen, joten nelinkertainen energia riittää nelinkertaiseen korkeuteen. Mainitsen oletuksen, että kitka ja ilmanvastus ovat pieniä. | Sanoin, että lautailijan liike-energia muuttuu nousussa potentiaalienergiaksi. Perustelin, että liike-energia $\tfrac{1}{2}\,m v^2$ on verrannollinen nopeuden neliöön, joten kaksinkertaisella nopeudella sitä on neljä kertaa niin paljon. Perustelin, että potentiaalienergia $m g h$ on verrannollinen korkeuteen, joten nelinkertainen energia riittää nelinkertaiseen korkeuteen. Mainitsin oletuksen, että kitka ja ilmanvastus ovat pieniä. |

## fi/FY4/fy4-7/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 210 | Kysy: miksi kaksi kertaa nopeampi rullalautailija nousee rampissa neljä kertaa korkeammalle? | Kysy: miksi rullalautailija nousee rampissa neljä kertaa niin korkealle, kun hänen nopeutensa kaksinkertaistuu? |

## fi/FY4/fy4-7/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 211 | > **Miksi** kaksi kertaa nopeampi rullalautailija nousee rampissa neljä kertaa korkeammalle? | > **Miksi** rullalautailija nousee rampissa neljä kertaa niin korkealle, kun hänen nopeutensa kaksinkertaistuu? |
| 212 | Kaksinkertaisella nopeudella kärry nousee siis neljä kertaa korkeammalle, ja siihen tarvitaan neljä kertaa niin paljon energiaa. **Liike-energia on verrannollinen nopeuden neliöön.** Massa ei muuta nousukorkeutta, mutta kaksi kertaa raskaamman kärryn nostaminen samalle korkeudelle vaatii kaksinkertaisen energian. | Kaksinkertaisella nopeudella kärry nousee siis neljä kertaa niin korkealle, ja siihen tarvitaan neljä kertaa niin paljon energiaa. **Liike-energia on verrannollinen nopeuden neliöön.** Massa ei muuta nousukorkeutta, mutta kaksi kertaa niin raskaan kärryn nostaminen samalle korkeudelle vaatii kaksinkertaisen energian. |
| 213 | - Potentiaalienergia liittyy konservatiiviseen voimaan, kuten painovoimaan tai jousivoimaan, joka palauttaa energian liike-energiaksi ja jonka energia riippuu vain paikasta, ei reitistä. | - Potentiaalienergia liittyy konservatiiviseen voimaan, kuten painovoimaan tai jousivoimaan. Konservatiivinen voima palauttaa energian liike-energiaksi, ja siihen liittyvä potentiaalienergia riippuu vain kappaleen paikasta, ei reitistä. |

## fi/FY4/fy4-8/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 214 | Paino ja tukivoima eivät ole ainoita voimia: kelkkaan vaikuttaa myös suuruudeltaan vakio kitka, joka on liikkeen suuntaa vastaan. | Painon ja tukivoiman lisäksi kelkkaan vaikuttaa kitka, jonka suuruus on vakio ja joka osoittaa liikettä vastaan. |
| 215 | Mihin auton liike-energia siirtyy tai miksi se muuttuu? d) Aineisto ilmoittaa, että kun auto törmää kiinteään esteeseen nopeudella $50\,\text{km/h}$, ihmiseen, jonka massa on $80\,\text{kg}$, vaikuttava törmäysvoima ”on $3\,000\,\text{kg}$”. | Mihin auton liike-energia siirtyy tai millaiseksi energiaksi se muuttuu? d) Aineistossa auto törmää kiinteään esteeseen nopeudella $50\,\text{km/h}$. Aineiston mukaan ihmiseen, jonka massa on $80\,\text{kg}$, vaikuttaa silloin törmäysvoima, joka ”on $3\,000\,\text{kg}$”. |
| 216 | Rinteen alapäästä hän liukuu vaakasuoralla lumella pysähtymiseen asti ja mittaa pysähtymiseen kuluneen matkan $s$. | Rinteen alapäästä hän liukuu vaakasuoralla lumella pysähtymiseen asti ja mittaa pysähtymismatkan $s$. |
| 217 | a) Laske pallon mekaaninen energia jokaisessa ylimmässä kohdassa sekä se osuus, jonka pallo säilyttää kustakin kimmahduksesta. | a) Laske pallon mekaaninen energia jokaisessa ylimmässä kohdassa sekä se osuus mekaanisesta energiasta, jonka pallo säilyttää kussakin kimmahduksessa. |

## fi/FY4/fy4-8/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 218 | Liike-energia on verrannollinen nopeuden neliöön, joten kaksinkertaisesta nopeudesta jarrutusmatka olisi nelinkertainen. | Liike-energia on verrannollinen nopeuden neliöön, joten kaksinkertaisella nopeudella jarrutusmatka olisi nelinkertainen. |
| 219 | Suora kulkee origon kautta, joten sen kulmakerroin saadaan yhdestä suoralta luettavasta pisteestä: suora kulkee pisteiden joukon lomassa pisteen $(0{,}30\,\text{m};\ 5{,}86\,\text{m}^2/\text{s}^2)$ kautta, joten kulmakerroin on $k = 5{,}86\,\text{m}^2/\text{s}^2 : 0{,}30\,\text{m} = 19{,}53\,\text{m/s}^2$. | Suora kulkee origon kautta, joten sen kulmakerroin saadaan yhdestä suoralta luettavasta pisteestä: suora kulkee mittauspisteiden välistä ja pisteen $(0{,}30\,\text{m};\ 5{,}86\,\text{m}^2/\text{s}^2)$ kautta, joten kulmakerroin on $k = 5{,}86\,\text{m}^2/\text{s}^2 : 0{,}30\,\text{m} = 19{,}53\,\text{m/s}^2$. |
| 220 | Yksittäinen mittaus antaa samaa suuruusluokkaa: $h = 0{,}30\,\text{m}$ ja $v = 2{,}41\,\text{m/s}$ antavat $g = v^2 : (2h) = 9{,}68\,\text{m/s}^2$. | Yksittäinen mittaus antaa saman suuruusluokan tuloksen: $h = 0{,}30\,\text{m}$ ja $v = 2{,}41\,\text{m/s}$ antavat $g = v^2 : (2h) = 9{,}68\,\text{m/s}^2$. |
| 221 | Yksittäisestä mittauksesta saadaan samaa: $v_0 = 2{,}0\,\text{m/s}$ antaa $F_\mu = m v_0^2 : (2s) = 0{,}50 \cdot 4{,}0 : 1{,}76\,\text{N} = 1{,}14\,\text{N}$. | Yksittäinen mittaus antaa lähes saman tuloksen: $v_0 = 2{,}0\,\text{m/s}$ antaa $F_\mu = m v_0^2 : (2s) = 0{,}50 \cdot 4{,}0 : 1{,}76\,\text{N} = 1{,}14\,\text{N}$. |
| 222 | **Kysytty:** a) auton liike-energia $E_\text{k}$ kolmella nopeudella; b) perustelu aineiston väitteelle ja liike-energioiden suhde; c) mihin auton liike-energia siirtyy tai miksi se muuttuu; d) ihmisen pysähtymismatka $s$ yksikössä $\text{m}$; e) miksi liike-energia ei yksin ennusta henkilövahinkoja | **Kysytty:** a) auton liike-energia $E_\text{k}$ kolmella nopeudella; b) perustelu aineiston väitteelle ja liike-energioiden suhde; c) mihin auton liike-energia siirtyy tai millaiseksi energiaksi se muuttuu; d) ihmisen pysähtymismatka $s$ yksikössä $\text{m}$; e) miksi liike-energia ei yksin ennusta henkilövahinkoja |
| 223 | Pieni osa siirtyy ääneen ja irtoavien osien liike-energiaksi. | Pieni osa muuttuu äänen energiaksi ja irtoavien osien liike-energiaksi. |

## fi/FY4/fy4-8/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 224 | Liike-energia on verrannollinen nopeuden neliöön, joten kaksinkertainen nopeus antaa $2^2 = 4$ kertaa suuremman liike-energian (luku *Liike-energia, potentiaalienergia ja mekaaninen energia*). | Liike-energia on verrannollinen nopeuden neliöön, joten kaksinkertainen nopeus antaa $2^2 = 4$ kertaa niin suuren liike-energian (luku *Liike-energia, potentiaalienergia ja mekaaninen energia*). |
| 225 | Raskaammalla vaunulla on alussa kaksinkertainen potentiaalienergia, ja sen liikuttamiseen tarvitaan kaksinkertainen liike-energia. | Raskaammalla vaunulla on alussa kaksinkertainen potentiaalienergia, mutta se tarvitsee samaan nopeuteen myös kaksinkertaisen liike-energian. |
| 226 | Kevyttä vaunua on helpompi kiihdyttää, mutta sitä myös kiihdyttää pienempi paino. | Kevyttä vaunua on helpompi kiihdyttää, mutta myös sitä kiihdyttävä paino on pienempi. |
| 227 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$ ja kaarevan radan ilman vastusvoimaa. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$ ja rata on kaareva, eikä vastusvoimaa ole. |
| 228 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$, massan $400\,\text{kg}$ ja kaarevan radan. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$, massa on $400\,\text{kg}$ ja rata on kaareva. |
| 229 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$, massan $400\,\text{kg}$ ja vastusvoiman $0\,\text{N}$. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$, massa on $400\,\text{kg}$ ja vastusvoima on $0\,\text{N}$. |
| 230 | Vastaus kertoo, että ilman vastusvoimaa vaunu nousi lähtökorkeudelle eli mekaaninen energia säilyi. Vastaus kertoo, että vastusvoiman kanssa mekaaninen energia pieneni tulon $F_\text{vast}\,s$ verran, ja käyttää omaa simulaation lukemien riviä. Vastaus selittää massan merkityksettömyyden sillä, että sekä potentiaalienergia että liike-energia ovat verrannollisia massaan. Vastaus kertoo, että hävinnyt mekaaninen energia muuttui sisäenergiaksi eikä kadonnut. | Kerroin, että ilman vastusvoimaa vaunu nousi lähtökorkeudelle eli mekaaninen energia säilyi. Kerroin, että vastusvoiman kanssa mekaaninen energia pieneni tulon $F_\text{vast}\,s$ verran, ja käytin omaa simulaation lukemien riviä. Perustelin, ettei massa vaikuta nopeuteen: sekä potentiaalienergia että liike-energia ovat verrannollisia massaan. Kerroin, että mekaanista energiaa muuttui sisäenergiaksi eikä energiaa kadonnut. |
| 231 | Hävinnyt mekaaninen energia muuttui pyörien, kiskojen ja ilman sisäenergiaksi. | Vastusvoiman tekemän työn verran mekaanista energiaa muuttui pyörien, kiskojen ja ilman sisäenergiaksi. |
| 232 | Ylös heitetty pallo nousee korkeammalle, mutta sen liike-energia muuttuu ensin potentiaalienergiaksi ja takaisin. | Ylös heitetty pallo nousee korkeammalle, mutta sen liike-energia muuttuu ensin potentiaalienergiaksi ja sitten takaisin liike-energiaksi. |
| 233 | Vastaus kertoo, että ketjuhissin tekemä työ antaa junalle sen mekaanisen energian ja että sen jälkeen mikään ei lisää sitä. Vastaus kertoo, että ilman häviöitä juna pääsisi enintään lähtökorkeudelle, koska mekaaninen energia säilyy, ja että myöhemmän mäen on oltava tätä matalampi, jotta huipulla jää liike-energiaa. Vastaus kertoo, että vierimisvastus ja ilmanvastus tekevät negatiivista työtä, joka kasvaa kuljetun matkan mukana, joten mekaaninen energia pienenee koko ajan. Vastaus kertoo, että mekaaninen energia muuttuu sisäenergiaksi eikä katoa. | Kerroin, että ketjuhissin tekemä työ antaa junalle sen mekaanisen energian ja että sen jälkeen mikään ei lisää sitä. Kerroin, että ilman häviöitä juna pääsisi enintään lähtökorkeudelle, koska mekaaninen energia säilyy, ja että myöhemmän mäen on oltava tätä matalampi, jotta huipulla jää liike-energiaa. Kerroin, että vierimisvastus ja ilmanvastus tekevät negatiivista työtä, joka kasvaa kuljetun matkan mukana, joten mekaaninen energia pienenee koko ajan. Kerroin, että mekaaninen energia muuttuu sisäenergiaksi eikä katoa. |

## fi/FY4/fy4-8/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 234 | Kaikki vaunuun vaikuttavat voimat eivät muuta sen energiaa. Paino tekee työtä, kun vaunu laskee tai nousee, ja juuri tämä työ muuttaa potentiaalienergiaa liike-energiaksi ja takaisin. | Vain osa vaunuun vaikuttavista voimista muuttaa sen energiaa. Paino tekee työtä, kun vaunu laskee tai nousee, ja juuri tämä työ muuttaa potentiaalienergiaa liike-energiaksi tai liike-energiaa potentiaalienergiaksi. |
| 235 | Kaksi vaunua, joista toinen on kaksi kertaa raskaampi, lähtee levosta saman mäen huipulta kitkattomalle radalle. | Kaksi vaunua, joista toinen on kaksi kertaa niin raskas kuin toinen, lähtee levosta saman mäen huipulta kitkattomalle radalle. |
| 236 | Painon eli painovoiman ja kitkan eron muistat luvusta *Liike-energia, potentiaalienergia ja mekaaninen energia*: paino on **konservatiivinen voima**. | Luvusta *Liike-energia, potentiaalienergia ja mekaaninen energia* muistat, miten paino eli painovoima ja kitka eroavat toisistaan: paino on **konservatiivinen voima**. |

## fi/FY4/fy4-9/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 237 | Vastauslaatikkoon liikemäärän suuruus. | Kirjoita vastauslaatikkoon liikemäärän suuruus. |
| 238 | Vastauslaatikkoon keskimääräinen voima. | Kirjoita vastauslaatikkoon keskimääräinen voima. |
| 239 | Vastauslaatikkoon b-kohdan tulos. | Kirjoita vastauslaatikkoon b-kohdan tulos. |
| 240 | Vastauslaatikkoon nopeuden muutoksen suuruus. | Kirjoita vastauslaatikkoon nopeuden muutoksen suuruus. |
| 241 | Pysähtymisaika on $0{,}05\,\text{s}$, sata kertaa lyhyempi. | Pysähtymisaika on $0{,}05\,\text{s}$, vain sadasosa tästä. |
| 242 | Pysähtymisaika on $0{,}05\,\text{s}$, kymmenen kertaa lyhyempi. | Pysähtymisaika on $0{,}05\,\text{s}$, vain kymmenesosa tästä. |
| 243 | Aika on kymmenen kertaa liian lyhyt, ja voima tulee kymmenkertaiseksi. Mikä päättely tuottaa vastauksesi? | Aika on vain kymmenesosa oikeasta, ja voima tulee kymmenkertaiseksi. Miten päättelit vastauksesi? |
| 244 | Kiihtyvyys on noin $89\,\text{m/s}^2$ ja $ma \approx 6{,}2\cdot10^{3}\,\text{N}$, noin yhdeksän kertaa paino. | Kiihtyvyys on noin $89\,\text{m/s}^2$ ja $ma \approx 6{,}2\cdot10^{3}\,\text{N}$, joten voima on noin yhdeksänkertainen painoon verrattuna. |
| 245 | Aika vaikuttaa: sama liikemäärä $310\,\text{kg}\cdot\text{m/s}$ pysähtyy ajassa $0{,}5\,\text{s}$ voimalla $620\,\text{N}$ mutta ajassa $0{,}05\,\text{s}$ voimalla $6{,}2\cdot10^{3}\,\text{N}$. | Aika vaikuttaa: sama liikemäärä $310\,\text{kg}\cdot\text{m/s}$ pienenee nollaan ajassa $0{,}5\,\text{s}$ voimalla $620\,\text{N}$ mutta ajassa $0{,}05\,\text{s}$ voimalla $6{,}2\cdot10^{3}\,\text{N}$. |
| 246 | Vastauslaatikkoon b-kohdan tulos. | Kirjoita vastauslaatikkoon b-kohdan tulos. |

## fi/FY4/fy4-9/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 247 | **Järkevyys:** Pallon paino on vain $$\begin{aligned} &0{,}046\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 0{,}45\,\text{N} \end{aligned}$$, joten mailan voima on yli $10\,000$ kertaa suurempi ja painon jättäminen huomiotta oli perusteltua. | **Järkevyys:** Pallon paino on vain $$\begin{aligned} &0{,}046\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 0{,}45\,\text{N} \end{aligned}$$, joten mailan voima on yli $10\,000$-kertainen painoon verrattuna ja painon jättäminen huomiotta oli perusteltua. |
| 248 | **Järkevyys:** Aika on $80 : 6{,}0 \approx 13$ kertaa pidempi, joten voima on noin $13$ kertaa pienempi: $67\,\text{N} : 5{,}0\,\text{N} \approx 13$. | **Järkevyys:** Aika on $80 : 6{,}0 \approx 13$-kertainen, joten alkuperäinen voima on noin $13$ kertaa niin suuri: $67\,\text{N} : 5{,}0\,\text{N} \approx 13$. |
| 249 | c) Sama liikemäärän muutos pysäytettiin ajassa $\Delta t_\text{e} = 0{,}025\,\text{s}$: $F_\text{ka} = \dfrac{981\,\text{N}\cdot\text{s}}{0{,}025\,\text{s}} = 39\,240\,\text{N}$. | c) Sama liikemäärän muutos tapahtuu ajassa $\Delta t_\text{e} = 0{,}025\,\text{s}$: $F_\text{ka} = \dfrac{981\,\text{N}\cdot\text{s}}{0{,}025\,\text{s}} = 39\,240\,\text{N}$. |
| 250 | Järkevyys: raekiven paino on $0{,}020\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 0{,}20\,\text{N}$, noin $2000$ kertaa pienempi kuin katon voima, joten painon jättäminen huomiotta oli perusteltua. | Järkevyys: raekiven paino on $0{,}020\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 0{,}20\,\text{N}$, ja katon voima on noin $2000$ kertaa niin suuri, joten painon jättäminen huomiotta oli perusteltua. |
| 251 | Massa on yhtälössä $m = \dfrac{F\,\Delta t}{\Delta v}$ tulo ja osamäärä. | Massan yhtälössä $m = \dfrac{F\,\Delta t}{\Delta v}$ on vain tulo ja osamäärä. |
| 252 | Voima on yhdeksänkertainen paino ($mg \approx 690\,\text{N}$). | Voima on noin yhdeksänkertainen painoon verrattuna ($mg \approx 690\,\text{N}$). |

## fi/FY4/fy4-9/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 253 | Alkutila valitsee $1{,}0\,\text{kg}$:n kärryn, alkunopeuden $2{,}0\,\text{m/s}$ ja muovautuvan puskurin, johon kärry pysähtyy. | Paina *Alkutila*: kärryn massa on $1{,}0\,\text{kg}$, alkunopeus on $2{,}0\,\text{m/s}$ ja puskuri on muovautuva, joten kärry pysähtyy siihen. |
| 254 | Alkutila valitsee $1{,}0\,\text{kg}$:n kärryn, alkunopeuden $2{,}0\,\text{m/s}$ ja keskikovan puskurin. | Paina *Alkutila*: kärryn massa on $1{,}0\,\text{kg}$, alkunopeus on $2{,}0\,\text{m/s}$ ja puskuri on keskikova. |
| 255 | Alkutila valitsee alkunopeuden $2{,}0\,\text{m/s}$, keskikovan puskurin ja pysähtyvän kärryn. | Paina *Alkutila*: alkunopeus on $2{,}0\,\text{m/s}$, puskuri on keskikova ja kärry pysähtyy siihen. |
| 256 | Vastaus kertoo, että impulssi oli joka ajossa yhtä suuri kuin kärryn liikemäärän muutos, ja käyttää omaa simulaation lukemien riviä. Vastaus kertoo, että puskurin kovuus ei muuttanut impulssia, koska liikemäärän muutos oli sama. Vastaus kertoo, että pehmeä puskuri pidensi törmäysaikaa ja pienensi suurinta voimaa. Vastaus kertoo, että kimpoaminen kaksinkertaisti liikemäärän muutoksen ja siksi myös impulssin. | Kerroin, että impulssi oli joka ajossa yhtä suuri kuin kärryn liikemäärän muutos, ja käytin omaa simulaation lukemien riviä. Kerroin, että puskurin kovuus ei muuttanut impulssia, koska liikemäärän muutos oli sama. Kerroin, että pehmeä puskuri pidensi törmäysaikaa ja pienensi suurinta voimaa. Kerroin, että kimpoaminen kaksinkertaisti liikemäärän muutoksen ja siksi myös impulssin. |
| 257 | Neljä kertaa pidempi aika antoi neljäsosan voimasta. | Nelinkertainen aika antoi neljäsosan voimasta. |
| 258 | Kymmenen kertaa lyhyempi aika antaisi kymmenkertaisen voiman. | Kymmenesosa ajasta antaisi kymmenkertaisen voiman. |
| 259 | Vastaus kertoo, että hyppääjä osuu kumpaankin alustaan samalla nopeudella ja pysähtyy, joten liikemäärän muutos on sama. Vastaus kertoo, että impulssiperiaatteen mukaan hyppääjään kohdistuvan kokonaisvoiman impulssi on silloin sama. Vastaus kertoo, että patja painuu kasaan ja pidentää pysähtymisaikaa. Vastaus päättelee impulssista $I = F\,\Delta t$, että pidempi aika tarkoittaa pienempää keskimääräistä voimaa, eikä väitä patjan pienentävän impulssia. | Kerroin, että hyppääjä osuu kumpaankin alustaan samalla nopeudella ja pysähtyy, joten liikemäärän muutos on sama. Kerroin, että impulssiperiaatteen mukaan hyppääjään kohdistuvan kokonaisvoiman impulssi on silloin sama. Kerroin, että patja painuu kasaan ja pidentää pysähtymisaikaa. Päättelin impulssista $I = F\,\Delta t$, että pidempi aika tarkoittaa pienempää keskimääräistä voimaa, enkä väittänyt patjan pienentävän impulssia. |
| 260 | Paksu patja painuu kasaan kymmenien senttimetrien matkalta, ja pysähtyminen kestää monta kertaa kauemmin. | Paksu patja painuu kasaan kymmenien senttimetrien matkalta, ja pysähtyminen kestää paljon kauemmin. |

## fi/FY4/fy4-9/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 261 | Järkevyys: pallon paino on noin $0{,}57\,\text{N}$, noin $1500$ kertaa pienempi. | Järkevyys: pallon paino on noin $0{,}57\,\text{N}$, ja mailan voima on noin $1500$ kertaa niin suuri. |

## fi/FY4/fy4-9/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 262 | Paksu patja painuu kasaan kymmenien senttimetrien matkalta, joten pysähtyminen kestää monta kertaa kauemmin kuin kovalla maalla, jossa keho pysähtyy muutamassa senttimetrissä. | Paksu patja painuu kasaan kymmenien senttimetrien matkalta, joten pysähtyminen kestää monta kertaa niin kauan kuin kovalla maalla, jossa keho pysähtyy muutamassa senttimetrissä. |
| 263 | Sanoin: kappaleen liikemäärä muuttuu yhtä paljon kuin kokonaisvoima antaa sille impulssia. | Sanoin: kappaleen liikemäärän muutos on yhtä suuri kuin kokonaisvoiman sille antama impulssi. |
| 264 | **Järkevyys.** Pallon paino on $0{,}058\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 0{,}57\,\text{N}$, noin $1500$ kertaa pienempi kuin mailan voima, joten painon jättäminen huomiotta oli perusteltua. | **Järkevyys.** Pallon paino on $0{,}058\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 0{,}57\,\text{N}$, ja mailan voima on noin $1500$ kertaa niin suuri, joten painon jättäminen huomiotta oli perusteltua. |

## fi/FY4/fy4-10/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 265 | Kuinka suuri on osuman kohteena olleen pallon nopeus törmäyksen jälkeen? | Kuinka suuri on aluksi levossa olleen pallon nopeus törmäyksen jälkeen? |
| 266 | Vastauslaatikkoon tulee osan c) osuus prosentteina. | Vastauslaatikkoon tulee kohdan c) osuus prosentteina. |
| 267 | Vaunujen nopeudet törmäyksen molemmin puolin | Vaunujen nopeudet ennen törmäystä ja sen jälkeen |
| 268 | Vastauslaatikkoon tulee osan c) tulos. | Vastauslaatikkoon tulee kohdan c) tulos. |
| 269 | Jos rivin luulee virheelliseksi, ajattelee, että myös levossa olevalla vaunulla olisi liikemäärää. | Rivi voi näyttää virheelliseltä, jos ajattelee, että myös levossa olevalla vaunulla olisi liikemäärää. |
| 270 | Jos rivin luulee virheelliseksi, ajattelee, että kimpoamisessa pitäisi käyttää liike-energiaa eikä liikemäärää. | Rivi voi näyttää virheelliseltä, jos ajattelee, että kimpoamisessa pitäisi käyttää liike-energiaa eikä liikemäärää. |
| 271 | Jos rivin luulee virheelliseksi, ajattelee, että miinusmerkin pitäisi olla plusmerkki, vaikka kimpoamisen etumerkki kuuluu nopeuteen $v_\text{A}'$ rivillä 3. | Rivi voi näyttää virheelliseltä, jos ajattelee, että miinusmerkin pitäisi olla plusmerkki, vaikka kimpoamisen etumerkki kuuluu nopeuteen $v_\text{A}'$ rivillä 3. |
| 272 | Autot jäivät kiinni toisiinsa ja liukuivat yhdessä jarrutusjäljen mukaisesti $8{,}0\,\text{m}$ pysähtymiseen. | Autot jäivät kiinni toisiinsa ja liukuivat jarrutusjäljen mukaan yhdessä $8{,}0\,\text{m}$ ennen pysähtymistään. |
| 273 | Vastauslaatikkoon tulee osan b) tulos yksikössä $\text{km/h}$. | Vastauslaatikkoon tulee kohdan b) tulos yksikössä $\text{km/h}$. |
| 274 | Vastauslaatikkoon tulee osan b) kitkavoima. | Vastauslaatikkoon tulee kohdan b) kitkavoima. |

## fi/FY4/fy4-10/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 275 | **Järkevyys:** Kivääri on $6400$ kertaa niin raskas kuin luoti, joten sen nopeus on $6400$ kertaa pienempi: $$\begin{aligned} &180\,\text{m/s} : 6400 \\ &\approx 0{,}028\,\text{m/s} \end{aligned}$$. | **Järkevyys:** Kivääri on $6400$ kertaa niin raskas kuin luoti, joten sen nopeus saadaan jakamalla luodin nopeus luvulla $6400$: $$\begin{aligned} &180\,\text{m/s} : 6400 \\ &\approx 0{,}028\,\text{m/s} \end{aligned}$$. |
| 276 | Liike-energiaa ei voi käyttää törmäyksen yli, koska törmäys on kimmoton. | Liike-energian säilymistä ei voi soveltaa törmäykseen, koska törmäys on kimmoton. |
| 277 | **Järkevyys:** Astronautti on $40$ kertaa niin raskas kuin työkalu, joten hänen nopeutensa on $40$ kertaa pienempi: $4{,}0\,\text{m/s} : 40 = 0{,}10\,\text{m/s}$. | **Järkevyys:** Astronautti on $40$ kertaa niin raskas kuin työkalu, joten hänen nopeutensa saadaan jakamalla työkalun nopeus luvulla $40$: $4{,}0\,\text{m/s} : 40 = 0{,}10\,\text{m/s}$. |
| 278 | Väite, että liike-energia säilyy ja liikemäärä pienenee, on päinvastoin kuin oikein: täysin kimmottomassa törmäyksessä liikemäärä säilyy ja liike-energia pienenee. | Väite, että liike-energia säilyy ja liikemäärä pienenee, on päinvastainen kuin oikea väite: täysin kimmottomassa törmäyksessä liikemäärä säilyy ja liike-energia pienenee. |
| 279 | **Järkevyys:** Luistelija on $35 : 2{,}0 = 17{,}5$ kertaa niin raskas kuin pallo, joten hänen nopeutensa on $17{,}5$ kertaa pienempi: $6{,}0\,\text{m/s} : 17{,}5 = 0{,}34\,\text{m/s}$. | **Järkevyys:** Luistelija on $35 : 2{,}0 = 17{,}5$ kertaa niin raskas kuin pallo, joten hänen nopeutensa saadaan jakamalla pallon nopeus luvulla $17{,}5$: $6{,}0\,\text{m/s} : 17{,}5 = 0{,}34\,\text{m/s}$. |
| 280 | Autot jäävät kiinni toisiinsa, joten törmäys on täysin kimmoton, eikä liike-energiaa voi käyttää törmäyksen yli. | Autot jäävät kiinni toisiinsa, joten törmäys on täysin kimmoton, eikä liike-energian säilymistä voi soveltaa törmäykseen. |
| 281 | Malli on karkea, koska se olettaa kitkakertoimen vakioksi ja jättää huomiotta esimerkiksi sen, että auto A on voinut jarruttaa ennen törmäystä, jolloin sen todellinen nopeus oli ollut tulosta suurempi. | Malli on karkea, koska se olettaa kitkakertoimen vakioksi ja jättää huomiotta esimerkiksi sen, että auto A on voinut jarruttaa ennen törmäystä, jolloin sen todellinen nopeus olisi ollut tulosta suurempi. |
| 282 | Liikemäärän säilymislakia voi käyttää vain törmäyksen yli, joten tarvitaan nopeus heti törmäyksen jälkeen, ei myöhemmän hetken nopeus. | Liikemäärän säilymislakia voi soveltaa vain itse törmäykseen, joten tarvitaan nopeus heti törmäyksen jälkeen, ei myöhemmän hetken nopeus. |
| 283 | **Kuvaajan lukeminen:** Törmäyshetkellä $2{,}0\,\text{s}$ nopeudet vaihtuvat. | **Kuvaajan lukeminen:** Törmäyshetkellä $2{,}0\,\text{s}$ nopeudet muuttuvat. |
| 284 | **Järkevyys:** Liike-energiasta $0{,}054\,\text{J}$ muuttuu $0{,}036\,\text{J}$ eli kaksi kolmasosaa, mikä sopii täysin kimmottomaan törmäykseen (yhteen jäävät kappaleet menettävät massojen suhteessa $$\begin{aligned} &m_\text{B}/(m_\text{A} + m_\text{B}) \\ &= 0{,}60/0{,}90 \end{aligned}$$ liike-energiasta). | **Järkevyys:** Liike-energiasta $0{,}054\,\text{J}$ muuttuu $0{,}036\,\text{J}$ eli kaksi kolmasosaa, mikä sopii täysin kimmottomaan törmäykseen (kun kappaleet jäävät yhteen, liike-energiasta muuttuu muuksi energiaksi osuus $$\begin{aligned} &m_\text{B}/(m_\text{A} + m_\text{B}) \\ &= 0{,}60/0{,}90 \end{aligned}$$). |

## fi/FY4/fy4-10/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 285 | Alkutila valitsee tarranauhat, vaunun 1 massaksi $0{,}40\,\text{kg}$ ja nopeudeksi $0{,}60\,\text{m/s}$ ja jättää vaunun 2 levolle. | Paina *Alkutila*: valittuina ovat tarranauhat, vaunun 1 massa on $0{,}40\,\text{kg}$ ja nopeus $0{,}60\,\text{m/s}$, ja vaunu 2 on paikallaan. |
| 286 | Alkutila valitsee jousipuskurin, vaunun 1 massaksi $0{,}40\,\text{kg}$ ja nopeudeksi $0{,}60\,\text{m/s}$ ja jättää vaunun 2 levolle. | Paina *Alkutila*: valittuna on jousipuskuri, vaunun 1 massa on $0{,}40\,\text{kg}$ ja nopeus $0{,}60\,\text{m/s}$, ja vaunu 2 on paikallaan. |
| 287 | Alkutila valitsee räjähdyksen ja vaunun 1 massaksi $0{,}40\,\text{kg}$. | Paina *Alkutila*: valittuna on räjähdys, ja vaunun 1 massa on $0{,}40\,\text{kg}$. |
| 288 | Vastaus kertoo simulaation lukemien avulla, että kokonaisliikemäärä oli sama ennen ja jälkeen kummassakin kokeessa. Vastaus kertoo, että liike-energia säilyi kimmoisassa törmäyksessä mutta pieneni täysin kimmottomassa, ja sanoo, mihin energia meni. Vastaus perustelee säilymisen sillä, että puskurit työntävät vaunuja yhtä suurilla vastakkaissuuntaisilla voimilla yhtä kauan, joten impulssit ja liikemäärien muutokset ovat yhtä suuret ja vastakkaissuuntaiset. Vastaus mainitsee ehdon: ulkoiset voimat eivät muuta liikemäärää, koska paino ja tukivoima kumoavat toisensa ja kitka jätetään huomiotta. | Kerroin simulaation lukemien avulla, että kokonaisliikemäärä oli sama ennen ja jälkeen kummassakin kokeessa. Kerroin, että liike-energia säilyi kimmoisassa törmäyksessä mutta pieneni täysin kimmottomassa, ja sanoin, mihin energia meni. Perustelin säilymisen sillä, että puskurit työntävät vaunuja yhtä suurilla vastakkaissuuntaisilla voimilla yhtä kauan, joten impulssit ja liikemäärien muutokset ovat yhtä suuret ja vastakkaissuuntaiset. Mainitsin ehdon: ulkoiset voimat eivät muuta liikemäärää, koska paino ja tukivoima kumoavat toisensa ja kitka jätetään huomiotta. |
| 289 | **Järkevyys:** Vene on $2{,}4$ kertaa niin raskas kuin poika, joten sen nopeus on $2{,}4$ kertaa pienempi: $2{,}4\,\text{m/s} : 2{,}4 = 1{,}0\,\text{m/s}$. | **Järkevyys:** Vene on $2{,}4$ kertaa niin raskas kuin poika, joten sen nopeus saadaan jakamalla pojan nopeus luvulla $2{,}4$: $2{,}4\,\text{m/s} : 2{,}4 = 1{,}0\,\text{m/s}$. |
| 290 | Vastaus kertoo, että liikemäärä säilyy, koska pallot työntävät toisiaan yhtä suurilla vastakkaissuuntaisilla voimilla ja pöydän kitkan impulssi on törmäyksen aikana merkityksettömän pieni. Vastaus kertoo, että biljardipallojen törmäys on lähes kimmoisa, joten myös liike-energia säilyy. Vastaus perustelee, että samanmassaisilla palloilla kumpikin ehto täyttyy vain, kun pallot vaihtavat nopeuksia. Vastaus kertoo, että savipallot jatkaisivat yhdessä puolella alkunopeudesta ja puolet liike-energiasta muuttuisi sisäenergiaksi. | Kerroin, että liikemäärä säilyy, koska pallot työntävät toisiaan yhtä suurilla vastakkaissuuntaisilla voimilla ja pöydän kitkan impulssi on törmäyksen aikana merkityksettömän pieni. Kerroin, että biljardipallojen törmäys on lähes kimmoisa, joten myös liike-energia säilyy. Perustelin, että samanmassaisilla palloilla kumpikin ehto täyttyy vain, kun pallot vaihtavat nopeuksia. Kerroin, että savipallot jatkaisivat yhdessä puolella alkunopeudesta ja puolet liike-energiasta muuttuisi sisäenergiaksi. |

## fi/FY4/fy4-10/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 291 | Korosta: laki pätee vain törmäyksen yli. | Korosta: lakia sovelletaan vain itse törmäykseen. |
| 292 | Kimmoisat: teräskuulat, biljardipallot lähes. | Lähes kimmoisia: teräskuulat ja biljardipallot. |

## fi/FY4/fy4-10/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 293 | Se, minkä toinen vaunu saa liikemäärää, on täsmälleen se, minkä toinen menettää. | Toinen vaunu saa täsmälleen sen liikemäärän, jonka toinen menettää. |
| 294 | Törmäävät autot taas kokevat tien kitkan, mutta törmäys kestää vain sekunnin murto-osan. | Törmääviin autoihin taas vaikuttaa tien kitka, mutta törmäys kestää vain sekunnin murto-osan. |
| 295 | Sen täyttävät esimerkiksi parit $0$ ja $0{,}60\,\text{m/s}$ sekä $0{,}30$ ja $0{,}30\,\text{m/s}$. | Ehdon täyttävät esimerkiksi parit $0$ ja $0{,}60\,\text{m/s}$ sekä $0{,}30$ ja $0{,}30\,\text{m/s}$. |
| 296 | Kun ulkoiset voimat vaikuttavat, liikemäärän säilymislakia käytetään vain itse törmäyksen tai räjähdyksen yli, lyhyen ajan alusta loppuun. | Kun ulkoiset voimat vaikuttavat, liikemäärän säilymislakia sovelletaan vain itse törmäykseen tai räjähdykseen eli lyhyeen aikaan sen alusta loppuun. |

## fi/FY4/fy4-11/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 297 | Jos matkustaja pysähtyisi ilman vyötä muutaman senttimetrin matkalla, voima olisi kymmeniä kertoja suurempi. | Jos matkustaja pysähtyisi ilman vyötä muutaman senttimetrin matkalla, voima olisi kymmeniä kertoja niin suuri. |

## fi/FY4/fy4-11/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 298 | Kaksinkertaisen nopeuden pysäyttäminen kestää kaksi kertaa kauemmin, ja koko sen ajan auto liikkuu kaksi kertaa nopeammin. | Kaksinkertaisesta nopeudesta pysähtyminen kestää kaksi kertaa niin kauan, ja koko sen ajan auton nopeus on kaksinkertainen. |
| 299 | Jarrutusmatka kasvaa mallin arvoissa $10{,}7\,\text{m}$:stä $42{,}9\,\text{m}$:iin eli nelinkertaiseksi: pysäyttäminen kestää kaksi kertaa kauemmin, ja sen ajan auto liikkuu kaksi kertaa nopeammin. | Jarrutusmatka kasvaa mallin arvoissa $10{,}7\,\text{m}$:stä $42{,}9\,\text{m}$:iin eli nelinkertaiseksi: pysähtyminen kestää kaksi kertaa niin kauan, ja sen ajan auton nopeus on kaksinkertainen. |
| 300 | Alkutila valitsee reaktioajan $1{,}0\,\text{s}$, kuivan tien eikä estettä. | Paina *Alkutila*: reaktioaika on $1{,}0\,\text{s}$ ja tie on kuiva, eikä tiellä ole estettä. |
| 301 | Alkutila valitsee reaktioajan $1{,}0\,\text{s}$, kuivan tien ja pysähtyneen auton $25\,\text{m}$:n päähän. | Paina *Alkutila*: reaktioaika on $1{,}0\,\text{s}$, tie on kuiva ja pysähtynyt auto on $25\,\text{m}$:n päässä. |
| 302 | Alkutila valitsee nopeuden $80\,\text{km/h}$, reaktioajan $1{,}0\,\text{s}$ eikä estettä. | Paina *Alkutila*: nopeus on $80\,\text{km/h}$ ja reaktioaika $1{,}0\,\text{s}$, eikä tiellä ole estettä. |
| 303 | Kuinka monikertainen jarrutusmatka on jäisellä tiellä kuivaan tiehen verrattuna? | Kuinka moninkertainen jarrutusmatka on jäisellä tiellä kuivaan tiehen verrattuna? |
| 304 | Kuinka monikertainen matkustajaan kohdistuva keskimääräinen voima on ilman vyötä verrattuna vyöhön ja turvatyynyyn? | Kuinka moninkertainen matkustajaan kohdistuva keskimääräinen voima on ilman vyötä verrattuna vyöhön ja turvatyynyyn? |
| 305 | Vastaus erottaa reaktiomatkan ja jarrutusmatkan ja kertoo, että reaktiomatka kaksinkertaistuu ja jarrutusmatka nelinkertaistuu, kun nopeus kaksinkertaistuu. Vastaus käyttää omia lukuja, esimerkiksi $s_\text{j}$ $10{,}7\,\text{m}$ ja $42{,}9\,\text{m}$ nopeuksilla $50$ ja $100\,\text{km/h}$. Vastaus selittää, että suuremmalla nopeudella reaktiomatka vie suuremman osan matkasta esteeseen, joten jarrutukseen jää liian vähän matkaa. Vastaus kertoo kokeen 2 törmäysnopeuden, noin $41\,\text{km/h}$, ja sanoo, että luvut ovat mallin arvoja. | Erotin reaktiomatkan ja jarrutusmatkan ja kerroin, että reaktiomatka kaksinkertaistuu ja jarrutusmatka nelinkertaistuu, kun nopeus kaksinkertaistuu. Käytin omia lukuja, esimerkiksi $s_\text{j}$ $10{,}7\,\text{m}$ ja $42{,}9\,\text{m}$ nopeuksilla $50$ ja $100\,\text{km/h}$. Selitin, että suuremmalla nopeudella reaktiomatka vie suuremman osan matkasta esteeseen, joten jarrutukseen jää liian vähän matkaa. Kerroin kokeen 2 törmäysnopeuden, noin $41\,\text{km/h}$, ja sanoin, että luvut ovat mallin arvoja. |
| 306 | Jarrutusmatka kasvoi $10{,}7\,\text{m}$:stä $42{,}9\,\text{m}$:iin eli nelinkertaiseksi, koska kaksinkertaisen nopeuden poistaminen kestää kaksi kertaa kauemmin ja auto liikkuu sen ajan kaksi kertaa nopeammin. | Jarrutusmatka kasvoi $10{,}7\,\text{m}$:stä $42{,}9\,\text{m}$:iin eli nelinkertaiseksi, koska kaksinkertaisesta nopeudesta pysähtyminen kestää kaksi kertaa niin kauan ja auton nopeus on sen ajan kaksinkertainen. |
| 307 | Tulos on yli kymmenkertainen siihen, mitä Liikenneturvan laskuri antaa. | Tulos on yli kymmenkertainen Liikenneturvan laskurin antamaan arvoon verrattuna. |
| 308 | Suuremman nopeuden poistaminen vie siksi kauemmin, ja sen ajan auto liikkuu nopeammin: jarrutusmatka kertautuu luvulla $1{,}4^2 \approx 2$. | Suuremmasta nopeudesta pysähtyminen kestää siksi kauemmin, ja sen ajan auto liikkuu nopeammin: jarrutusmatka kasvaa noin kaksinkertaiseksi, koska $1{,}4^2 \approx 2$. |
| 309 | Vastaus kertoo, että matkustajan liikemäärän muutos $m\,\Delta v$ on sama vyön kanssa ja ilman, koska nopeus muuttuu samasta arvosta nollaan. Vastaus käyttää impulssiperiaatetta $F_\text{ka}\,\Delta t = m\,\Delta v$: pidempi törmäysaika tarkoittaa pienempää keskimääräistä voimaa. Vastaus kertoo, miten vyö pidentää aikaa: matkustaja hidastuu auton rypistyvän keulan mukana eikä osu sisustaan täydellä nopeudella. Vastaus mainitsee, että turvatyyny jakaa voiman suurelle alalle ja toimii oikein vain, kun vyö pitää matkustajan paikallaan. | Kerroin, että matkustajan liikemäärän muutos $m\,\Delta v$ on sama vyön kanssa ja ilman, koska nopeus muuttuu samasta arvosta nollaan. Käytin impulssiperiaatetta $F_\text{ka}\,\Delta t = m\,\Delta v$: pidempi törmäysaika tarkoittaa pienempää keskimääräistä voimaa. Kerroin, miten vyö pidentää aikaa: matkustaja hidastuu auton rypistyvän keulan mukana eikä osu sisustaan täydellä nopeudella. Mainitsin, että turvatyyny jakaa voiman suurelle alalle ja toimii oikein vain, kun vyö pitää matkustajan paikallaan. |

## fi/FY4/fy4-11/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 310 | > **Miksi** $100\,\text{km/h}$:n nopeudella ajavan auton pysähtymismatka on lähes kolminkertainen $50\,\text{km/h}$:n nopeuteen verrattuna, ja miksi turvavyö suojaa, kun pysähtyminen ei ehdi onnistua? | > **Miksi** auton pysähtymismatka on nopeudella $100\,\text{km/h}$ lähes kolme kertaa niin pitkä kuin nopeudella $50\,\text{km/h}$, ja miksi turvavyö suojaa, kun auto ei ehdi pysähtyä? |
| 311 | Kun hidastuvuus on sama, kaksinkertaisen nopeuden pysäyttäminen kestää kaksi kertaa kauemmin, ja koko tämän ajan auto liikkuu kaksi kertaa nopeammin. Jarrutusmatka on siksi neljä kertaa pidempi. | Kun hidastuvuus on sama, kaksinkertaisesta nopeudesta pysähtyminen kestää kaksi kertaa niin kauan, ja koko tämän ajan auton nopeus on kaksinkertainen. Jarrutusmatka on siksi nelinkertainen. |
| 312 | Kun liikemäärän muutos on sama, vain sitä, kuinka pitkä on **törmäysaika** $\Delta t$ eli aika, jossa matkustaja pysähtyy, voidaan muuttaa. | Kun liikemäärän muutos on sama, voidaan vaikuttaa vain **törmäysaikaan** $\Delta t$ eli aikaan, jossa matkustaja pysähtyy. |

## fi/FY4/fy4-12/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 313 | Vastauslaatikkoon tulee osan b) pienin etäisyys $d$. | Vastauslaatikkoon tulee kohdan b) pienin etäisyys $d$. |
| 314 | c) Mikä on auton nopeus ohitushetkellä ja noudattaako malli nopeusrajoitusta? | c) Mikä on auton nopeus ohitushetkellä, ja noudattaako auto mallissa nopeusrajoitusta? |
| 315 | Vastauslaatikkoon tulee osan b) ohituspaikka. | Vastauslaatikkoon tulee kohdan b) ohituspaikka. |

## fi/FY4/fy4-12/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 316 | Kärry A on kulkenut $30\,\text{m}$ ja B $10\,\text{m}$, ja A on kolme kertaa nopeampi. | Kärry A on kulkenut $30\,\text{m}$ ja B $10\,\text{m}$, ja A:n nopeus on kolme kertaa niin suuri kuin B:n. |
| 317 | **Järkevyys:** Nopeusero on $18\,\text{km/h} = 5{,}0\,\text{m/s}$, joten henkilöauto lähestyy $5{,}0\,\text{m}$ sekunnissa ja $150\,\text{m}$ kuluu $30\,\text{s}$:ssa. | **Järkevyys:** Nopeusero on $18\,\text{km/h} = 5{,}0\,\text{m/s}$, joten henkilöauto lähestyy $5{,}0\,\text{m}$ sekunnissa ja välimatka $150\,\text{m}$ pienenee nollaan $30\,\text{s}$:ssa. |
| 318 | Etäisyys $300\,\text{m}$ riittää laskennallisesti, ja varaa jää $33\,\text{m}$, mutta ohituksen lopussa se on vain noin $0{,}7\,\text{s}$ kahden auton yhteisellä lähestymisnopeudella $\left(33\,\text{m} : 49\,\text{m/s}\right)$. | Etäisyys $300\,\text{m}$ riittää laskennallisesti, ja varaa jää $33\,\text{m}$, mutta ohituksen lopussa kahden auton yhteisellä lähestymisnopeudella se vastaa vain noin $0{,}7\,\text{s}$ekuntia $\left(33\,\text{m} : 49\,\text{m/s}\right)$. |
| 319 | Lopuksi auton nopeus verrataan rajoitukseen, jotta nähdään, onko malli todellisuudessa järkevä. | Lopuksi auton nopeutta verrataan rajoitukseen, jotta nähdään, onko malli todellisuudessa järkevä. |
| 320 | Malli ei siis noudata rajoitusta. | Auto ei siis mallissa noudata rajoitusta. |

## fi/FY4/fy4-12/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 321 | Miten kappaleiden nopeudet ovat keskenään ohitushetkellä? | Kumpi on ohitushetkellä nopeampi, vai ovatko nopeudet yhtä suuret? |
| 322 | Nopeudet voi verrata heti, kun tunnetaan hetki: se on se hetki, jolloin paikat ovat samat. | Nopeuksia voi verrata heti, kun ohitushetki tunnetaan: se on hetki, jolloin paikat ovat samat. |
| 323 | Alkutila valitsee tapauksen 1, jossa kappaleet liikkuvat vastakkain. | Paina *Alkutila*: näkyviin tulee tapaus 1, jossa kappaleet liikkuvat vastakkain. |
| 324 | A on kulkenut $40\,\text{m}$ ja B $20\,\text{m}$, kaksi kertaa lyhyemmän matkan, koska B on kaksi kertaa hitaampi. | A on kulkenut $40\,\text{m}$ ja B $20\,\text{m}$ eli puolet A:n matkasta, koska B:n nopeus on puolet A:n nopeudesta. |
| 325 | Alkutila valitsee tapauksen 3: | Paina *Alkutila*: näkyviin tulee tapaus 3: |
| 326 | Sanon, että kohtaaminen tarkoittaa samaa paikkaa samalla hetkellä, ei samaa nopeutta. Sanon, että auto oli aluksi pyöräilijää hitaampi, joten etumatka kasvoi, kunnes nopeudet olivat yhtä suuret. Sanon, että sen jälkeen auto oli nopeampi ja pienensi etumatkaa, kunnes se oli nolla: silloin auto on nopeampi. Viittaan taulukkoni lukemiin, esimerkiksi nopeuksiin $16\,\text{m/s}$ ja $6{,}0\,\text{m/s}$ ohitushetkellä. | Sanoin, että kohtaaminen tarkoittaa samaa paikkaa samalla hetkellä, ei samaa nopeutta. Sanoin, että auto oli aluksi pyöräilijää hitaampi, joten etumatka kasvoi, kunnes nopeudet olivat yhtä suuret. Sanoin, että sen jälkeen auto oli nopeampi ja pienensi etumatkaa, kunnes se oli nolla: silloin auto oli nopeampi. Viittasin taulukkoni lukemiin, esimerkiksi nopeuksiin $16\,\text{m/s}$ ja $6{,}0\,\text{m/s}$ ohitushetkellä. |
| 327 | Samalla hetkellä kuorma-auto ajaa viivan ohi tasaisella nopeudella $12\,\text{m/s}$. Moottoripyörä lähtee liikkeelle samaan suuntaan ja kiihtyy tasaisesti kiihtyvyydellä $3{,}0\,\text{m/s}^2$. | Se lähtee liikkeelle samalla hetkellä, kun kuorma-auto ajaa viivan ohi tasaisella nopeudella $12\,\text{m/s}$. Moottoripyörä kulkee samaan suuntaan kuin kuorma-auto ja kiihtyy tasaisesti kiihtyvyydellä $3{,}0\,\text{m/s}^2$. |
| 328 | **Järkevyys:** Kappaleet lähestyvät toisiaan nopeudella $$\begin{aligned} &2{,}0\,\text{m/s} + 3{,}0\,\text{m/s} \\ &= 5{,}0\,\text{m/s} \end{aligned}$$, joten $30\,\text{m}$ kuluu ajassa $6{,}0\,\text{s}$. | **Järkevyys:** Kappaleet lähestyvät toisiaan nopeudella $$\begin{aligned} &2{,}0\,\text{m/s} + 3{,}0\,\text{m/s} \\ &= 5{,}0\,\text{m/s} \end{aligned}$$, joten välimatka $30\,\text{m}$ pienenee nollaan ajassa $6{,}0\,\text{s}$. |
| 329 | Sanon, että etumatka kasvaa niin kauan kuin pyöräilijä on nopeampi kuin auto. Sanon, että etumatka on suurimmillaan hetkellä, jolloin nopeudet ovat yhtä suuret. Sanon, että sen jälkeen auto on nopeampi ja pienentää etumatkaa, ja ohitus on hetki, jolloin etumatka on nolla. Erotan toisistaan hetken, jolloin nopeudet ovat samat, ja hetken, jolloin paikat ovat samat. | Sanoin, että etumatka kasvaa niin kauan kuin pyöräilijä on nopeampi kuin auto. Sanoin, että etumatka on suurimmillaan hetkellä, jolloin nopeudet ovat yhtä suuret. Sanoin, että sen jälkeen auto on nopeampi ja pienentää etumatkaa, ja ohitus on hetki, jolloin etumatka on nolla. Erotin toisistaan hetken, jolloin nopeudet ovat samat, ja hetken, jolloin paikat ovat samat. |

## fi/FY4/fy4-12/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 330 | Milloin auto saavuttaa hänet, ja miksi se kestää? | Milloin auto saavuttaa hänet, ja miksi siihen kuluu niin kauan? |

## fi/FY4/fy4-12/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 331 | Negatiivinen juuri kuvaisi hetkeä ennen lähtöä, eikä se kuulu tilanteeseen; kaksi positiivista juurta voi olla kaksi kohtaamista. | Negatiivinen juuri kuvaisi hetkeä ennen lähtöä, eikä se kuulu tilanteeseen; jos positiivisia juuria on kaksi, kappaleet voivat kohdata kaksi kertaa. |
| 332 | Jos esimerkiksi jarruttava auto on jo pysähtynyt, se pysyy paikallaan, ja yhtälö kirjoitetaan uudelleen auton pysähtymispaikalla. | Jos esimerkiksi jarruttava auto on jo pysähtynyt, se pysyy paikallaan, ja yhtälöön merkitään auton paikaksi sen pysähtymispaikka. |

## fi/FY4/fy4-13/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 333 | Kaksi samanlaista kappaletta, kummankin massa on $3{,}0\,\text{kg}$, roikkuu kevyen langan päissä kevyen ja kitkattoman väkipyörän yli. | Kaksi samanlaista kappaletta, kummankin massa on $3{,}0\,\text{kg}$, roikkuu kevyen langan päissä. Lanka kulkee kevyen ja kitkattoman väkipyörän yli. |
| 334 | Miten langan jännitysvoima $T$ ja punnuksen paino $G_2$ suhtautuvat toisiinsa? | Onko langan jännitysvoima $T$ pienempi, yhtä suuri vai suurempi kuin punnuksen paino $G_2$? |
| 335 | Piirrettäessä kärryn voimakuviota kysytään, mitkä voimat vaikuttavat kärryyn pöydän suunnassa. Mikä väite on oikein? | Kärrystä piirretään voimakuvio. Mikä väite on oikein, kun tarkastellaan kärryyn pöydän suunnassa vaikuttavia voimia? |
| 336 | Kevyen ja venymättömän langan päissä roikkuu väkipyörän yli kappaleet, joiden massat ovat $0{,}50\,\text{kg}$ ja $1{,}0\,\text{kg}$. | Väkipyörän yli kulkevan kevyen ja venymättömän langan päissä roikkuu kaksi kappaletta, joiden massat ovat $0{,}50\,\text{kg}$ ja $1{,}0\,\text{kg}$. |
| 337 | Veturin massaa ei lasketa mukaan, ja veturi vetää ensimmäistä vaunua molemmissa järjestyksissä samalla voimalla. | Veturin massaa ei lasketa mukaan. Veturi vetää ensimmäistä vaunua koko ajan samalla voimalla, myös kun vaunujen järjestystä muutetaan kohdassa c. |
| 338 | Perustele ja laske kärryn nopeus tällä hetkellä. | Perustele ja laske kärryn nopeus hetkellä, jolla punnus osuu lattiaan. |

## fi/FY4/fy4-13/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 339 | Voima $3{,}0\,\text{N}$ ja massa $1{,}5\,\text{kg}$ antavat kaksi kertaa sen, ja tulo $1{,}5\,\text{kg} \cdot 2{,}0\,\text{m/s}^2 = 3{,}0\,\text{N}$ palauttaa voiman. | Voima $3{,}0\,\text{N}$ ja massa $1{,}5\,\text{kg}$ antavat kaksi kertaa niin suuren kiihtyvyyden, ja tulo $1{,}5\,\text{kg} \cdot 2{,}0\,\text{m/s}^2 = 3{,}0\,\text{N}$ palauttaa voiman. |
| 340 | **Järkevyys:** Jännitysvoima on yhden kappaleen paino, ei kahden kappaleen painojen summa $59\,\text{N}$: lanka kannattelee kumpaakin päästään yhdellä voimalla. | **Järkevyys:** Jännitysvoima on yhden kappaleen paino, ei kahden kappaleen painojen summa $59\,\text{N}$: lanka kannattelee kumpaakin kappaletta samalla voimalla. |
| 341 | **Periaate:** Kärryt liikkuvat yhdessä saman kiihtyvyyden suuruudella. | **Periaate:** Kärryt liikkuvat yhdessä, joten niiden kiihtyvyys on sama. |
| 342 | Raskaampi $m_2$ laskee ja kevyempi $m_1$ nousee samalla kiihtyvyyden suuruudella $a$, koska lanka on venymätön, ja lanka vetää kumpaakin voimalla $T$. | Raskaampi $m_2$ laskee ja kevyempi $m_1$ nousee. Kiihtyvyyden suuruus $a$ on kummallakin sama, koska lanka on venymätön, ja lanka vetää kumpaakin voimalla $T$. |
| 343 | **Periaate:** Kelkat liikkuvat yhdessä saman kiihtyvyyden suuruudella $a$. | **Periaate:** Kelkat liikkuvat yhdessä, joten niillä on sama kiihtyvyys $a$. |
| 344 | **Kysytty:** miten langan jännitysvoima $T$ ja punnuksen paino $G_2$ suhtautuvat toisiinsa, kun punnus laskee kiihtyen. | **Kysytty:** onko langan jännitysvoima $T$ pienempi, yhtä suuri vai suurempi kuin punnuksen paino $G_2$, kun punnus laskee kiihtyen. |
| 345 | Tarkistuksena samasta mittauksesta lasketaan $T$ punnuksen liikeyhtälöstä, jossa $T$ on vastakkaissuuntainen painoon. | Tarkistuksena samasta mittauksesta lasketaan $T$ punnuksen liikeyhtälöstä, jossa $T$ on painoon nähden vastakkaissuuntainen. |
| 346 | **Vastaus:** $3{,}4\,\text{N}$, kaksi merkitsevää numeroa, koska kaksi yhtälöä antaa $3{,}41\,\text{N}$ ja $3{,}49\,\text{N}$, jotka eroavat noin $2\,\%$, joten vain kaksi ensimmäistä numeroa on luotettavia. | **Vastaus:** $3{,}4\,\text{N}$. Kaksi yhtälöä antaa arvot $3{,}41\,\text{N}$ ja $3{,}49\,\text{N}$, jotka eroavat toisistaan noin $2\,\%$, joten tulos annetaan kahden merkitsevän numeron tarkkuudella. |
| 347 | Oppilas unohti punnuksen massan, eli koko liikkuvan systeemin massan $m_1 + m_2$. | Oppilas unohti punnuksen massan: koko liikkuvan systeemin massa on $m_1 + m_2$. |
| 348 | Kytkin vaunujen 1 ja 2 välillä vetää vaunua 2 eteenpäin ja sen takana olevat vaunut 2 ja 3 vastustavat sitä, joten kytkimen voima kiihdyttää kaikkia sen takana olevia vaunuja. | Vaunujen 1 ja 2 välinen kytkin vetää eteenpäin vaunua 2 ja samalla sen perässä kulkevaa vaunua 3, joten kytkimen voima kiihdyttää kaikkia kytkimen takana olevia vaunuja. |
| 349 | **Kuvaajan lukeminen:** Nopeus kasvaa tasaisesti noin $2{,}5\,\text{m/s}$ jokaisella viiden sekunnin välillä ($2{,}46$; $2{,}57$; $2{,}45$; $2{,}54\,\text{m/s}$), joten $(t, v)$-kuvaaja on lähes suora ja kiihtyvyys on vakio. | **Kuvaajan lukeminen:** Nopeus kasvaa tasaisesti noin $2{,}5\,\text{m/s}$ jokaisen viiden sekunnin aikana ($2{,}46$; $2{,}57$; $2{,}45$; $2{,}54\,\text{m/s}$), joten $(t, v)$-kuvaaja on lähes suora ja kiihtyvyys on vakio. |
| 350 | Aika lyhenee, kun punnus kasvaa, mikä on järkevää, koska kiihtyvyys kasvaa. | Aika lyhenee, kun punnuksen massa kasvaa, mikä on järkevää, koska kiihtyvyys kasvaa. |
| 351 | **Järkevyys:** Neljä massaa ovat $0{,}88$–$0{,}93\,\text{kg}$, eli ne poikkeavat keskiarvosta enintään $4\,\%$, ja ero on satunnaisvaihtelua, ei suuntautunutta. | **Järkevyys:** Neljä massaa ovat $0{,}88$–$0{,}93\,\text{kg}$, eli ne poikkeavat keskiarvosta enintään $4\,\%$, ja poikkeamat ovat satunnaisvaihtelua, eikä niillä ole selvää suuntaa. |

## fi/FY4/fy4-13/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 352 | Miten langan jännitysvoima $T$ vertautuu punnuksen painoon $G_2$? | Onko langan jännitysvoima $T$ pienempi, yhtä suuri vai suurempi kuin punnuksen paino $G_2$? |
| 353 | Väkipyörän yli kulkevan langan päissä roikkuu kappaleet, joiden massat ovat $0{,}30\,\text{kg}$ ja $0{,}50\,\text{kg}$ ja painot $2{,}9\,\text{N}$ ja $4{,}9\,\text{N}$. | Väkipyörän yli kulkevan langan päissä roikkuu kaksi kappaletta, joiden massat ovat $0{,}30\,\text{kg}$ ja $0{,}50\,\text{kg}$ ja painot $2{,}9\,\text{N}$ ja $4{,}9\,\text{N}$. |
| 354 | Kummallekin kappaleelle on oma voimakuvio. | Kummallakin kappaleella on oma voimakuvio. |
| 355 | Kahden riippuvan kappaleen tilanteessa yhtä suuret massat eivät lähde liikkeelle. | Jos kahden riippuvan kappaleen massat ovat yhtä suuret, kappaleet eivät lähde liikkeelle. |
| 356 | Alkutila valitsee kärryn ja riippuvan punnuksen, jonka massa on $0{,}50\,\text{kg}$ ja paino $4{,}9\,\text{N}$. | Paina *Alkutila*: näkyviin tulevat kärry ja riippuva punnus, jonka massa on $0{,}50\,\text{kg}$ ja paino $4{,}9\,\text{N}$. |
| 357 | Kun kärryn massa on $1{,}0\,\text{kg}$, taulukon mukaan jännitysvoima on $T$. | Lue taulukosta jännitysvoima $T$, kun kärryn massa on $1{,}0\,\text{kg}$. |
| 358 | Alkutila valitsee kaksi riippuvaa kappaletta, joista toisen massa $m_2$ on $0{,}50\,\text{kg}$. | Paina *Alkutila*: näkyviin tulee kaksi riippuvaa kappaletta, joista toisen massa $m_2$ on $0{,}50\,\text{kg}$. |
| 359 | Vastaus kertoo, että punnus kiihtyy alas, joten sen kokonaisvoima $G_2 - T$ osoittaa alas ja $T &lt; G_2$. Vastaus kertoo, että kärryyn vaikuttaa vaakasuunnassa vain lanka, joten $T = m_1 a$ ja raskaampi kärry kiihtyy vähemmän. Vastaus kertoo, että kiihtyvyyden pienentyessä punnuksen kokonaisvoima $G_2 - T = m_2 a$ pienenee, jolloin $T$ lähestyy painoa $G_2$. Vastaus käyttää simulaation lukemaa, esimerkiksi jännitysvoimaa kahdella eri kärryn massalla. | Kerroin, että punnus kiihtyy alas, joten sen kokonaisvoima $G_2 - T$ osoittaa alas ja $T &lt; G_2$. Kerroin, että kärryyn vaikuttaa vaakasuunnassa vain lanka, joten $T = m_1 a$ ja raskaampi kärry kiihtyy vähemmän. Kerroin, että kiihtyvyyden pienentyessä punnuksen kokonaisvoima $G_2 - T = m_2 a$ pienenee, jolloin $T$ lähestyy painoa $G_2$. Käytin simulaation lukemaa, esimerkiksi jännitysvoimaa kahdella eri kärryn massalla. |
| 360 | Kärryä vetää lanka, ja kiihtyvän punnuksen jännitysvoima on painoa pienempi. | Kärryä vetää lanka, ja kun punnus kiihtyy alas, langan jännitysvoima on punnuksen painoa pienempi. |
| 361 | **Järkevyys:** Jännitysvoima on pienempi kuin punnuksen paino $$\begin{aligned} &0{,}50\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 4{,}9\,\text{N} \end{aligned}$$, kuten kiihtyvän punnuksen pitääkin. | **Järkevyys:** Jännitysvoima on pienempi kuin punnuksen paino $$\begin{aligned} &0{,}50\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 4{,}9\,\text{N} \end{aligned}$$, kuten pitääkin, kun punnus kiihtyy alas. |
| 362 | Kiihtyvän punnuksen jännitysvoima on painoa pienempi, ja punnuksen yhtälö on $m_2 g - T = m_2 a$. | Kun punnus kiihtyy alas, langan jännitysvoima on punnuksen painoa pienempi, ja punnuksen yhtälö on $m_2 g - T = m_2 a$. |
| 363 | Väkipyörän yli kulkevan langan päissä roikkuu kappaleet, joiden massat ovat $2{,}0\,\text{kg}$ ja $4{,}0\,\text{kg}$. | Väkipyörän yli kulkevan langan päissä roikkuu kaksi kappaletta, joiden massat ovat $2{,}0\,\text{kg}$ ja $4{,}0\,\text{kg}$. |
| 364 | Väkipyörän yli kulkevan langan päissä roikkuu kappaleet, joiden massat ovat $0{,}40\,\text{kg}$ ja $0{,}80\,\text{kg}$. | Väkipyörän yli kulkevan langan päissä roikkuu kaksi kappaletta, joiden massat ovat $0{,}40\,\text{kg}$ ja $0{,}80\,\text{kg}$. |
| 365 | Kevyempi nousee ja raskaampi laskee samalla kiihtyvyyden suuruudella $a$. | Kevyempi nousee ja raskaampi laskee niin, että kiihtyvyyksien suuruus $a$ on sama. |

## fi/FY4/fy4-13/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 366 | **Voimakuvio.** Kummallekin kappaleelle on oma voimakuvio. | **Voimakuvio.** Kummallakin kappaleella on oma voimakuvio. |
| 367 | - Kiihtyvän riippuvan kappaleen jännitysvoima ei ole sen paino: kärryn ja punnuksen tapauksessa $T &lt; m_2 g$, ja kahdella riippuvalla kappaleella $T$ on painojen välissä. | - Kun riippuva kappale kiihtyy, langan jännitysvoima ei ole yhtä suuri kuin kappaleen paino: kärryn ja punnuksen tapauksessa $T &lt; m_2 g$, ja kahdella riippuvalla kappaleella $T$ on painojen välissä. |

## fi/FY4/fy4-14/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 368 | Oppilaat pudottivat korkealta paperikartioita, jotka olivat samanmuotoisia mutta joiden massa kasvoi, kun niitä oli sisäkkäin useampi. | Oppilaat pudottivat korkealta samanmuotoisia paperikartioita. Raskaammat kartiot tehtiin panemalla useita kartioita sisäkkäin. |
| 369 | b) Kuinka monta kertaa suurempi tämä ilmanvastus on kuin kartioon 1 vaikuttava, ja mitä vertailu kertoo ilmanvastuksen riippuvuudesta nopeudesta? | b) Kuinka moninkertainen tämä ilmanvastus on kartioon 1 vaikuttavaan verrattuna, ja mitä vertailu kertoo ilmanvastuksen riippuvuudesta nopeudesta? |
| 370 | Kuvaajassa ovat hänen nopeutensa alaspäin mittauspisteet ajan funktiona. | Kuvaajan mittauspisteet esittävät hänen nopeuttaan alaspäin ajan funktiona. |
| 371 | Päättele kuvaajasta, mihin nopeus lähestyy ja kuinka suuri ilmanvastus on silloin. | Päättele kuvaajasta, mitä arvoa nopeus lähestyy ja kuinka suuri ilmanvastus on silloin. |

## fi/FY4/fy4-14/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 372 | **Järkevyys:** Kokonaisvoima on pienempi kuin paino $19{,}6\,\text{N}$ mutta positiivinen, joten kivi kiihtyy vielä alaspäin, nyt hitaammin kuin ilman ilmaa. | **Järkevyys:** Kokonaisvoima on pienempi kuin paino $19{,}6\,\text{N}$ mutta positiivinen, joten kivi kiihtyy vielä alaspäin, nyt hitaammin kuin ilman ilmanvastusta. |
| 373 | **Järkevyys:** Ilmanvastus on noin $1{,}4$ kertaa paino $5{,}9\,\text{N}$, joten ylöspäin jää noin $2\,\text{N}$ ja kiihtyvyys on noin $2\,\text{N} : 0{,}6\,\text{kg} \approx 3{,}3\,\text{m/s}^2$. | **Järkevyys:** Ilmanvastus on noin $1{,}4$ kertaa painon ($5{,}9\,\text{N}$) suuruinen, joten ylöspäin jää noin $2\,\text{N}$ ja kiihtyvyys on noin $2\,\text{N} : 0{,}6\,\text{kg} \approx 3{,}3\,\text{m/s}^2$. |
| 374 | Siksi nouseva pallo hidastuu nopeammin kuin ilman ilmaa. | Siksi nouseva pallo hidastuu nopeammin kuin ilman ilmanvastusta. |
| 375 | Eteenpäin positiiviseksi valittuna $\Sigma F = F - F_\text{v} - F_\text{r} = 0$ ja $F = F_\text{v} + F_\text{r}$ | Kun positiivinen suunta on eteenpäin, $\Sigma F = F - F_\text{v} - F_\text{r} = 0$ ja $F = F_\text{v} + F_\text{r}$ |
| 376 | **Kysytty:** a) ilmanvastus $F_\text{v}$ kartioon 4 rajanopeudella yksikössä $\text{N}$; b) kuinka monta kertaa suurempi se on kuin kartioon 1 vaikuttava | **Kysytty:** a) ilmanvastus $F_\text{v}$ kartioon 4 rajanopeudella yksikössä $\text{N}$; b) kuinka moninkertainen se on kartioon 1 vaikuttavaan verrattuna |
| 377 | b) Ilmanvastus on $4{,}0$ kertaa suurempi, mutta nopeus vain noin $2{,}1$ kertaa suurempi. | b) Ilmanvastus on $4{,}0$-kertainen mutta nopeus vain noin $2{,}1$-kertainen. |
| 378 | **Järkevyys:** Ilmanvastus on kolmisen kertaa paino, joten kokonaisvoima on noin kaksi painoa ylöspäin ja kiihtyvyys noin $2g \approx 20\,\text{m/s}^2$. | **Järkevyys:** Ilmanvastus on noin kolme kertaa painon suuruinen, joten ylöspäin osoittava kokonaisvoima on noin kaksi kertaa painon suuruinen ja kiihtyvyys noin $2g \approx 20\,\text{m/s}^2$. |
| 379 | **Järkevyys:** Kiihtyvyydellä $g$ pisara saavuttaisi nopeuden $8{,}0\,\text{m/s}$ ajassa $$\begin{aligned} &8{,}0\,\text{m/s} : 9{,}81\,\text{m/s}^2 \\ &= 0{,}82\,\text{s} \end{aligned}$$ eli muutamassa metrissä, vaikka matkaa on $1500\,\text{m}$. | **Järkevyys:** Kiihtyvyydellä $g$ pisara saavuttaisi nopeuden $8{,}0\,\text{m/s}$ ajassa $$\begin{aligned} &8{,}0\,\text{m/s} : 9{,}81\,\text{m/s}^2 \\ &= 0{,}82\,\text{s} \end{aligned}$$, jossa se putoaa vain muutaman metrin, vaikka matkaa on $1500\,\text{m}$. |
| 380 | Nopeus kasvaa edelleen, joten kulmakerroin eli kiihtyvyys on positiivinen alas. | Nopeus kasvaa edelleen, joten kulmakerroin eli kiihtyvyys on positiivinen eli osoittaa alas. |

## fi/FY4/fy4-14/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 381 | Näin kävisi ilman ilmaa: $40\,\text{s}$:ssa nopeus olisi lähes $400\,\text{m/s}$. | Näin kävisi ilman ilmanvastusta: $40\,\text{s}$:ssa nopeus olisi lähes $400\,\text{m/s}$. |
| 382 | Mallin arvoissa ilmanvastus kasvaa varjon auetessa hetkeksi noin $3{,}9\,\text{kN}$:iin, viisinkertaiseksi painoon verrattuna. | Mallin arvoissa ilmanvastus kasvaa varjon auetessa hetkeksi noin $3{,}9\,\text{kN}$:iin eli viisi kertaa painon suuruiseksi. |
| 383 | Alkutila valitsee asennon vatsa alaspäin ja varjon, jota ei avata. | Paina *Alkutila*: hyppääjän asento on vatsa alaspäin, eikä varjoa avata. |
| 384 | Alkutila valitsee massan $80\,\text{kg}$ ja asennon vatsa alaspäin. | Paina *Alkutila*: massa on $80\,\text{kg}$ ja asento on vatsa alaspäin. |
| 385 | Kun varjo avataan, hypyn suurin ilmanvastus on taulukossa noin viisi kertaa paino. | Kun varjo avataan, hypyn suurin ilmanvastus on taulukossa noin viisi kertaa painon suuruinen. |
| 386 | Alkutila valitsee massan $80\,\text{kg}$ ja varjon, jota ei avata. | Paina *Alkutila*: massa on $80\,\text{kg}$, eikä varjoa avata. |
| 387 | Vastaus kertoo, että ilmanvastus kasvaa nopeuden kasvaessa, kunnes se on yhtä suuri kuin paino, ja silloin kokonaisvoima on nolla. Vastaus käyttää omia simulaation lukemia: hypyn lopussa $F_\text{v} = G$, ja $100\,\text{kg}$:n hyppääjän loppunopeus on suurempi kuin $60\,\text{kg}$:n. Vastaus selittää suuremman loppunopeuden suuremmalla painolla, jonka kumoaminen vaatii suuremman ilmanvastuksen ja siksi suuremman nopeuden. Vastaus kertoo, että varjon auetessa ilmanvastus on painoa suurempi, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu liikkuen yhä alas. | Kerroin, että ilmanvastus kasvaa nopeuden kasvaessa, kunnes se on yhtä suuri kuin paino, ja silloin kokonaisvoima on nolla. Käytin itse simulaatiosta lukemiani arvoja: hypyn lopussa $F_\text{v} = G$, ja $100\,\text{kg}$:n hyppääjän loppunopeus on suurempi kuin $60\,\text{kg}$:n. Selitin suuremman loppunopeuden suuremmalla painolla, jonka kumoaminen vaatii suuremman ilmanvastuksen ja siksi suuremman nopeuden. Kerroin, että varjon auetessa ilmanvastus on painoa suurempi, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu liikkuen yhä alas. |
| 388 | Kokeessa 2 varjon avaaminen kasvatti ilmanvastuksen hetkeksi noin $3{,}9\,\text{kN}$:iin, noin viisinkertaiseksi painoon $785\,\text{N}$ verrattuna. | Kokeessa 2 varjon avaaminen kasvatti ilmanvastuksen hetkeksi noin $3{,}9\,\text{kN}$:iin eli noin viisi kertaa painon ($785\,\text{N}$) suuruiseksi. |
| 389 | Pystysuoraan putoavalla rajanopeudella $F_\text{v} = G$, mutta rinteessä ilmanvastus kumoaa vain osan painon rinteen suuntaisesta komponentista, koska myös kitka vastustaa liikettä. | Kun kappale putoaa pystysuoraan rajanopeudella, $F_\text{v} = G$, mutta rinteessä ilmanvastus kumoaa vain osan painon rinteen suuntaisesta komponentista, koska myös kitka vastustaa liikettä. |
| 390 | ```voimakuvio ¶ pinta -30 ¶ G 735,75 ¶ N 637,2 ¶ F_mu 64,0 ylös ¶ F_v 303,875 150 ¶ a 0 ¶ akselit -30 ¶ komponentit G ¶ ``` ¶  ¶ **Kaava:** $mg\sin\alpha - F_\mu - F_\text{v} = 0$, joten $F_\text{v} = mg\sin\alpha - F_\mu$ ¶  ¶ **Muunnokset:** Suureet ovat SI-yksiköissä, ja kulma on asteina laskimen asteasetuksella, joten muunnoksia ei tarvita. | ```voimakuvio ¶ pinta -30 ¶ G 735,75 ¶ N 637,2 ¶ F_mu 64,0 ylös ¶ F_v 303,875 150 ¶ a 0 ¶ akselit -30 ¶ komponentit G ¶ ``` ¶  ¶ **Kaava:** $mg\sin\alpha - F_\mu - F_\text{v} = 0$, joten $F_\text{v} = mg\sin\alpha - F_\mu$ ¶  ¶ **Muunnokset:** Suureet ovat SI-yksiköissä, ja kulma syötetään laskimeen asteina, joten muunnoksia ei tarvita. |
| 391 | Kumipallo heitetään korkealta sillalta suoraan alas niin suurella nopeudella, että se on suurempi kuin pallon rajanopeus. | Kumipallo heitetään korkealta sillalta suoraan alas nopeudella, joka on suurempi kuin pallon rajanopeus. |

## fi/FY4/fy4-14/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 392 | avataan 20 s kohdalla. | avataan 20 s:n kohdalla. |
| 393 | Lopuksi: piirrä voimakuvio rajanopeudella uudella, pienellä nopeudella varjon varassa. | Lopuksi: piirrä voimakuvio, kun hyppääjä laskeutuu varjon varassa uudella, pienellä rajanopeudella. |

## fi/FY4/fy4-14/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 394 | **Järkevyys.** Ilmanvastus on lähes kolme kertaa paino $834\,\text{N}$, joten ylöspäin jää noin kaksi painon verran kokonaisvoimaa. | **Järkevyys.** Ilmanvastus on lähes kolme kertaa painon ($834\,\text{N}$) suuruinen, joten ylöspäin osoittava kokonaisvoima on noin kaksi kertaa painon suuruinen. |
| 395 | Se on suurempi suurella poikkipinta-alalla ja huonosti virtaviivaisella muodolla. | Se on sitä suurempi, mitä suurempi kappaleen poikkipinta-ala on ja mitä huonommin virtaviivainen sen muoto on. |

## fi/FY4/fy4-15/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 396 | Yksi kuutiometri vettä, jonka massa on $1000\,\text{kg}$, putoaa voimalaitoksen turbiinin läpi $24{,}0\,\text{m}$ korkeammalta yläaltaasta alaveteen. | Yksi kuutiometri vettä, jonka massa on $1000\,\text{kg}$, putoaa voimalaitoksen turbiinin läpi yläaltaasta alaveteen, jonka pinta on $24{,}0\,\text{m}$ alempana. |
| 397 | Kahdella vesivoimalalla on sama virtaama ja sama hyötysuhde, mutta toisen putouskorkeus on kaksinkertainen toiseen verrattuna. Voimalan teho on kaksinkertaisen putouksen voimalassa kaksinkertainen. | Kahdella vesivoimalalla on sama virtaama ja sama hyötysuhde, mutta toisen putouskorkeus on kaksi kertaa niin suuri kuin toisen. Myös tämän voimalan teho on kaksi kertaa niin suuri kuin toisen. |
| 398 | Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa enemmän potentiaalienergiaa. | Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa niin paljon potentiaalienergiaa. |
| 399 | Vesi virtaa korkeammalta pudotessaan kaksi kertaa nopeammin, joten turbiinin läpi kulkee kaksi kertaa enemmän vettä. | Korkeammalta pudotessaan vesi virtaa kaksi kertaa niin nopeasti, joten turbiinin läpi kulkee kaksi kertaa niin paljon vettä. |
| 400 | Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa enemmän potentiaalienergiaa. | Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa niin paljon potentiaalienergiaa. |
| 401 | Tuulivoimalan roottorin läpi virtaa tietyn hetken kuluessa ilmaa, jonka massa on $2{,}50\cdot 10^{3}\,\text{kg}$ ja nopeus $12{,}0\,\text{m/s}$. | Tuulivoimalan roottorin läpi virtaa tietyssä ajassa ilmaa, jonka massa on $2{,}50\cdot 10^{3}\,\text{kg}$ ja nopeus $12{,}0\,\text{m/s}$. |
| 402 | b) Kuinka monta kertaa suurempi sähköteho voimalalla on toukokuussa kuin elokuussa? | b) Kuinka moninkertainen voimalan sähköteho on toukokuussa elokuuhun verrattuna? |
| 403 | Silloin mukana on vain häiriöttömän tuulen sekunnissa pyyhkäisypinta-alan läpi kuljettaman ilman massa $\rho A v$, mutta myös ilmakilogramman liike-energia $\tfrac{1}{2}v^2$ kasvaa nopeuden mukana, joten $P \propto v^3$. Kun nopeus on $10\,\text{m/s}$, lukuarvo $10^3$ on $100$ kertaa $10$. | Silloin mukana on vain sen ilman massa $\rho A v$, jonka häiriötön tuuli kuljettaa sekunnissa pyyhkäisypinta-alan läpi, mutta myös ilmakilogramman liike-energia $\tfrac{1}{2}v^2$ kasvaa nopeuden mukana, joten $P \propto v^3$. Kun nopeus on $10\,\text{m/s}$, lukuarvo $10^3$ on $100$ kertaa niin suuri kuin $10$. |
| 404 | Silloin mukana on vain ilmakilogramman liike-energia $\tfrac{1}{2}v^2$, mutta myös häiriöttömän tuulen sekunnissa pyyhkäisypinta-alan läpi kuljettaman ilman massa $\rho A v$ kasvaa nopeuden mukana, joten $P \propto v^3$. | Silloin mukana on vain ilmakilogramman liike-energia $\tfrac{1}{2}v^2$, mutta myös sen ilman massa $\rho A v$, jonka häiriötön tuuli kuljettaa sekunnissa pyyhkäisypinta-alan läpi, kasvaa nopeuden mukana, joten $P \propto v^3$. |
| 405 | Lue kuvaajasta sähköteho molemmilla nopeuksilla ja laske, kuinka monta kertaa suuremmaksi teho kasvaa. Vertaa tulosta arvoon, jonka antaisi teho verrannollisena nopeuden kolmanteen potenssiin, ja selitä ero. | Lue kuvaajasta sähköteho molemmilla nopeuksilla ja laske, kuinka moninkertaiseksi teho kasvaa. Vertaa tulosta arvoon, jonka saisit, jos teho olisi verrannollinen nopeuden kolmanteen potenssiin, ja selitä ero. |
| 406 | Arvioi ensin päässä, minkä suuruusluokan teho on tuulessa yhden neliömetrin läpi virtaavalla ilmalla. | Arvioi ensin päässä, mitä suuruusluokkaa yhden neliömetrin läpi virtaavan ilman teho on. |
| 407 | Mikä päättely tuottaa vastauksesi? | Miten päättelit vastauksesi? |
| 408 | $\tfrac{1}{2}\rho A v^2 \approx 125\,\text{N}$ on voiman yksikköä, ei tehoa. | Lausekkeen $\tfrac{1}{2}\rho A v^2 \approx 125\,\text{N}$ yksikkö on voiman yksikkö, ei tehon. |
| 409 | Tuulen keskinopeus voimalan kohdalla kasvaa $6{,}0\,\text{m/s}$:sta $9{,}0\,\text{m/s}$:iin, kun voimala rakennetaan korkeammalle tornille. | Tuulen keskinopeus voimalan kohdalla kasvaa $6{,}0\,\text{m/s}$:sta $9{,}0\,\text{m/s}$:iin, kun voimalan torni rakennetaan korkeammaksi. |
| 410 | Kuinka monta kertaa suurempi on voimalan sähköteho voimakkaammalla tuulella? | Kuinka moninkertaiseksi voimalan sähköteho kasvaa? |
| 411 | Kuinka monta kertaa suuremman sähkötehon uusi voimala saa samalla tuulen nopeudella, kun hyötysuhde on sama ja kumpikaan ei saavuta nimellistehoaan? | Kuinka moninkertainen uuden voimalan sähköteho on vanhaan verrattuna samalla tuulen nopeudella, kun hyötysuhde on sama ja kumpikaan ei saavuta nimellistehoaan? |
| 412 | c) Kuinka monta tuntia varastoitu potentiaalienergia riittäisi $40{,}0\,\text{MW}$:n kulutukselle, kun turbiinin ja generaattorin häviöt jätetään tässä huomiotta? | c) Kuinka monta tuntia varastoitu potentiaalienergia riittäisi $40{,}0\,\text{MW}$:n kulutukseen, kun turbiinin ja generaattorin häviöt jätetään tässä huomiotta? |

## fi/FY4/fy4-15/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 413 | Kun nollatasoksi valitaan alaveden pinta, yläaltaan veden potentiaalienergia on $mgh$, ja juuri sen verran se pienenee pudotessaan alaveteen. | Kun nollatasoksi valitaan alaveden pinta, yläaltaan veden potentiaalienergia on $mgh$, ja juuri sen verran se pienenee, kun vesi putoaa alaveteen. |
| 414 | **Kysytty:** kuinka monta kertaa suurempi sähköteho $P_2$ on kuin $P_1$, suhdeluku $x$ **Periaate:** Sähköteho on osuus $\eta$ häiriöttömän tuulen sekunnissa pyyhkäisypinta-alan läpi kuljettaman ilman liike-energiasta. Kun tuuli on nopeampi, ilmaa virtaa sekunnissa enemmän suhteessa $v$ ja jokaisella kilogrammalla on liike-energiaa enemmän suhteessa $v^2$, joten teho on verrannollinen kuutioon $v^3$, kun $\eta$, $\rho$ ja $A$ pysyvät samoina. | **Kysytty:** kuinka moninkertainen sähköteho $P_2$ on tehoon $P_1$ verrattuna, suhdeluku $x$ **Periaate:** Sähköteho on osuus $\eta$ sen ilman liike-energiasta, jonka häiriötön tuuli kuljettaa sekunnissa pyyhkäisypinta-alan läpi. Kun tuuli on nopeampi, sekunnissa virtaavan ilman massa on verrannollinen nopeuteen $v$ ja kilogramman liike-energia sen neliöön $v^2$, joten teho on verrannollinen kuutioon $v^3$, kun $\eta$, $\rho$ ja $A$ pysyvät samoina. |
| 415 | **Vastaus:** noin $3{,}4$ kertaa suurempi, kaksi merkitsevää numeroa kuten tuulen nopeuksissa $6{,}0\,\text{m/s}$ ja $9{,}0\,\text{m/s}$. **Järkevyys:** Ilmaa virtaa $1{,}5$ kertaa enemmän ja jokaisella kilogrammalla on $1{,}5^2 = 2{,}25$ kertaa enemmän liike-energiaa: $1{,}5 \cdot 2{,}25 \approx 3{,}4$. | **Vastaus:** noin $3{,}4$-kertainen, kaksi merkitsevää numeroa kuten tuulen nopeuksissa $6{,}0\,\text{m/s}$ ja $9{,}0\,\text{m/s}$. **Järkevyys:** Ilmaa virtaa $1{,}5$ kertaa niin paljon ja jokaisella kilogrammalla on $1{,}5^2 = 2{,}25$ kertaa niin paljon liike-energiaa: $1{,}5 \cdot 2{,}25 \approx 3{,}4$. |
| 416 | **Kysytty:** kuinka monta kertaa suurempi uuden voimalan sähköteho $P_2$ on kuin vanhan $P_1$, suhdeluku $x$ | **Kysytty:** kuinka moninkertainen uuden voimalan sähköteho $P_2$ on vanhan tehoon $P_1$ verrattuna, suhdeluku $x$ |
| 417 | **Vastaus:** noin $3{,}9$ kertaa suurempi, kaksi merkitsevää numeroa kuten halkaisijassa $82\,\text{m}$. | **Vastaus:** noin $3{,}9$-kertainen, kaksi merkitsevää numeroa kuten halkaisijassa $82\,\text{m}$. |
| 418 | **Mallivastaus:** Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa enemmän potentiaalienergiaa. | **Mallivastaus:** Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa niin paljon potentiaalienergiaa. |
| 419 | Tuplaus tukee tulosta: nopeudesta $4\,\text{m/s}$ nopeuteen $8\,\text{m/s}$ teho kasvaa $650 : 80 \approx 8{,}1$-kertaiseksi, ja $2^3 = 8$. | Myös nopeuden kaksinkertaistuminen tukee tulosta: nopeudesta $4\,\text{m/s}$ nopeuteen $8\,\text{m/s}$ teho kasvaa $650 : 80 \approx 8{,}1$-kertaiseksi, ja $2^3 = 8$. |

## fi/FY4/fy4-15/exit-ticket.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 420 | Erotus, noin $6\,\text{MW}$, ei päädy sähköksi: se muuttuu kitkassa putkissa, turbiinissa ja generaattorissa sisäenergiaksi, ja osa jää alaveteen purkautuvan veden liike-energiaksi. | Erotus, noin $6\,\text{MW}$, ei päädy sähköksi: kitka muuttaa siitä suurimman osan putkissa, turbiinissa ja generaattorissa sisäenergiaksi, ja osa jää alaveteen purkautuvan veden liike-energiaksi. |
| 421 | Toisen putouskorkeus on kaksi kertaa toisen putouskorkeus. | Toisen putouskorkeus on kaksi kertaa niin suuri kuin toisen. |
| 422 | Korkeamman voimalan virtaama on puolet toisen virtaamasta. Teho on verrannollinen tuloon $Qh$, joten kun $h$ kaksinkertaistuu ja teho pysyy samana, $Q$ puolittuu: jokainen kuutiometri antaa kaksi kertaa enemmän energiaa. | Sen voimalan virtaama, jonka putouskorkeus on suurempi, on puolet toisen virtaamasta. Teho on verrannollinen tuloon $Qh$, joten kun $h$ kaksinkertaistuu ja teho pysyy samana, $Q$ puolittuu: jokainen kuutiometri antaa kaksi kertaa niin paljon energiaa. |

## fi/FY4/fy4-15/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 423 | Kuinka monta kertaa suurempi on yhden ilmakuution liike-energia kovemmalla tuulella? Neljä kertaa suurempi, koska liike-energia riippuu nopeuden neliöstä. | Kuinka moninkertaiseksi yhden ilmakuutiometrin liike-energia kasvaa? Nelinkertaiseksi, koska liike-energia riippuu nopeuden neliöstä. |
| 424 | Kaksi kertaa suurempi, koska nopeus kaksinkertaistuu. | Kaksinkertaiseksi, koska nopeus kaksinkertaistuu. |
| 425 | Kaksinkertainen nopeus antaa $2^2 = 4$ kertaa suuremman liike-energian. Kahdeksan kertaa suurempi, koska nopeus on kaavassa kolmannessa potenssissa. | Kaksinkertainen nopeus antaa $2^2 = 4$ kertaa niin suuren liike-energian. Kahdeksankertaiseksi, koska nopeus on kaavassa kolmannessa potenssissa. |
| 426 | Kuinka monta kertaa suurempi on sähköteho voimakkaammalla tuulella? Noin kaksi kertaa, koska tuulen nopeus kaksinkertaistuu. | Kuinka moninkertainen sähköteho on voimakkaammalla tuulella heikompaan verrattuna? Noin kaksinkertainen, koska tuulen nopeus kaksinkertaistuu. |
| 427 | Kaksinkertainen tuuli tuo roottorin läpi sekunnissa kaksi kertaa enemmän ilmaa, ja lisäksi jokaisella ilmakilogrammalla on nelinkertainen liike-energia. Noin neljä kertaa, koska liike-energia riippuu nopeuden neliöstä. | Kun tuulen nopeus kaksinkertaistuu, roottorin läpi virtaa sekunnissa kaksi kertaa niin paljon ilmaa, ja lisäksi jokaisella ilmakilogrammalla on nelinkertainen liike-energia. Noin nelinkertainen, koska liike-energia riippuu nopeuden neliöstä. |
| 428 | Kaksinkertaisella tuulella roottorin läpi virtaa sekunnissa myös kaksi kertaa enemmän ilmaa, joten teho kasvaa $2 \cdot 4 = 8$ -kertaiseksi. | Kun tuulen nopeus kaksinkertaistuu, roottorin läpi virtaa sekunnissa myös kaksi kertaa niin paljon ilmaa, joten teho kasvaa $2 \cdot 4 = 8$ -kertaiseksi. |
| 429 | Noin kahdeksan kertaa, koska sekä ilman määrä että sen liike-energia kasvavat. | Noin kahdeksankertainen, koska sekä ilman määrä että sen liike-energia kasvavat. |
| 430 | Sekunnissa roottorin läpi virtaa kaksi kertaa enemmän ilmaa, ja jokaisella kilogrammalla on nelinkertainen liike-energia: $2 \cdot 4 = 8$. | Sekunnissa roottorin läpi virtaa kaksi kertaa niin paljon ilmaa, ja jokaisella kilogrammalla on nelinkertainen liike-energia: $2 \cdot 4 = 8$. |
| 431 | Sama Vuoksen vesi virtaa sekä Tainionkosken että Imatran voimalaitoksen läpi, mutta Imatran teho on noin kolme kertaa suurempi. | Sama Vuoksen vesi virtaa sekä Tainionkosken että Imatran voimalaitoksen läpi, mutta Imatran teho on noin kolme kertaa niin suuri kuin Tainionkosken. |
| 432 | Imatran putouskorkeus on $24\,\text{m}$ ja Tainionkosken $7{,}8\,\text{m}$, noin kolme kertaa pienempi. | Imatran putouskorkeus on $24\,\text{m}$ ja Tainionkosken $7{,}8\,\text{m}$ eli noin kolmasosa siitä. |
| 433 | Imatran turbiinien hyötysuhde on noin kolme kertaa parempi kuin Tainionkosken. | Imatran turbiinien hyötysuhde on noin kolme kertaa niin suuri kuin Tainionkosken. |
| 434 | Imatralla vesi putoaa noin kolme kertaa korkeammalta. | Imatralla veden putouskorkeus on noin kolme kertaa niin suuri kuin Tainionkoskella. |
| 435 | Ero syntyy siitä, että Imatralla vesi putoaa noin kolme kertaa korkeammalta. | Ero syntyy siitä, että Imatralla veden putouskorkeus on noin kolme kertaa niin suuri kuin Tainionkoskella. |
| 436 | Kuinka monta kertaa suurempi on sähköteho tuulen nopeudella $10\,\text{m/s}$ kuin nopeudella $5\,\text{m/s}$? | Kuinka monta kertaa niin suuri sähköteho on tuulen nopeudella $10\,\text{m/s}$ kuin nopeudella $5\,\text{m/s}$? |
| 437 | Kysytään, kuinka monta kertaa suurempi teho on: jaa tehot, $1285\,\text{kW} : 144\,\text{kW}$. **Annettu:** taulukosta $P_{5} = 144\,\text{kW}$, kun $v = 5\,\text{m/s}$, ja $P_{10} = 1285\,\text{kW}$, kun $v = 10\,\text{m/s}$ ¶  ¶ **Kysytty:** kuinka monta kertaa suurempi $P_{10}$ on kuin $P_{5}$, suhdeluku $x$ ilman yksikköä ¶  ¶ **Periaate:** Kertoimen saa, kun suurempi teho jaetaan pienemmällä. | Kysytään, kuinka moninkertainen teho on: jaa tehot, $1285\,\text{kW} : 144\,\text{kW}$. **Annettu:** taulukosta $P_{5} = 144\,\text{kW}$, kun $v = 5\,\text{m/s}$, ja $P_{10} = 1285\,\text{kW}$, kun $v = 10\,\text{m/s}$ ¶  ¶ **Kysytty:** kuinka moninkertainen $P_{10}$ on tehoon $P_{5}$ verrattuna, suhdeluku $x$ ilman yksikköä ¶  ¶ **Periaate:** Kertoimen saa, kun suurempi teho jaetaan pienemmällä. |
| 438 | Imatran suhde on noin kolme kertaa suurempi, joten Imatra käyttää vettä paremmin hyödyksi. | Imatran suhde on noin kolme kertaa niin suuri kuin Tainionkosken, joten Imatra käyttää vettä paremmin hyödyksi. |
| 439 | Vastaus kertoo, että vesivoimalan teho on verrannollinen putouskorkeuteen, ja perustelee sen Vuoksen voimalaitosten tehojen ja putouskorkeuksien suhteella. Vastaus selittää, että korkeammalta putoavalla vedellä on enemmän potentiaalienergiaa kilogrammaa kohden ($mgh$). Vastaus kertoo, että tuulivoimalan teho kasvaa tuulen nopeuden kaksinkertaistuessa noin kahdeksankertaiseksi (taulukossa noin $8{,}9$-kertaiseksi), ja käyttää taulukon arvoja. Vastaus selittää kahdeksankertaistumisen sillä, että ilmaa virtaa sekunnissa kaksi kertaa enemmän ja jokaisella kilogrammalla on nelinkertainen liike-energia. | Kerroin, että vesivoimalan teho on verrannollinen putouskorkeuteen, ja perustelin sen Vuoksen voimalaitosten tehojen ja putouskorkeuksien suhteella. Selitin, että korkeammalta putoavalla vedellä on enemmän potentiaalienergiaa kilogrammaa kohden ($mgh$). Kerroin, että tuulivoimalan teho kasvaa tuulen nopeuden kaksinkertaistuessa noin kahdeksankertaiseksi (taulukossa noin $8{,}9$-kertaiseksi), ja käytin taulukon arvoja. Selitin kahdeksankertaistumisen sillä, että ilmaa virtaa sekunnissa kaksi kertaa niin paljon ja jokaisella kilogrammalla on nelinkertainen liike-energia. |
| 440 | Imatran putouskorkeus $24\,\text{m}$ on noin kolme kertaa Tainionkosken $7{,}8\,\text{m}$, ja Imatran teho $192\,\text{MW}$ on noin kolme kertaa Tainionkosken $62\,\text{MW}$. | Imatran putouskorkeus $24\,\text{m}$ on noin kolme kertaa niin suuri kuin Tainionkosken $7{,}8\,\text{m}$, ja Imatran teho $192\,\text{MW}$ on noin kolme kertaa niin suuri kuin Tainionkosken $62\,\text{MW}$. |
| 441 | Kaksinkertaisella tuulella roottorin läpi virtaa sekunnissa kaksi kertaa enemmän ilmaa, ja jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$ neljä kertaa enemmän, joten teho kasvaa noin $2 \cdot 4 = 8$ -kertaiseksi. | Kun tuulen nopeus kaksinkertaistuu, roottorin läpi virtaa sekunnissa kaksi kertaa niin paljon ilmaa, ja jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$ neljä kertaa niin paljon, joten teho kasvaa noin $2 \cdot 4 = 8$ -kertaiseksi. |
| 442 | Putouskorkeus on tässä noin $58$ kertaa Imatran $24\,\text{m}$, joten virtaamaa tarvitaan kymmeniä kertoja vähemmän. | Putouskorkeus on tässä noin $58$ kertaa niin suuri kuin Imatralla ($24\,\text{m}$), joten samaan tehoon riittää vain murto-osa Imatralla tarvittavasta virtaamasta. |
| 443 | Selitä tuulen liike-energian avulla, miksi toinen voimala tuottaa yli kaksi kertaa suuremman tehon, vaikka tuuli on vain kolmanneksen voimakkaampi. Vastaus kertoo, että suuremmalla tuulen nopeudella roottorin läpi virtaa sekunnissa enemmän ilmaa, suhteessa $8 : 6$. Vastaus kertoo, että jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$ suhteessa $(8 : 6)^2$ enemmän. Vastaus yhdistää nämä tehoksi $P \propto v^3$ ja laskee kertoimen $(8 : 6)^3 \approx 2{,}4$. Vastaus mainitsee ehdon: voimalat ovat samanlaiset (sama roottori ja hyötysuhde), ja tuuli on pienempi kuin nopeus, jolla voimala saavuttaa nimellistehonsa. | Selitä tuulen liike-energian avulla, miksi toinen voimala tuottaa yli kaksi kertaa niin suuren tehon kuin ensimmäinen, vaikka tuuli on vain kolmanneksen voimakkaampi. Kerroin, että suuremmalla tuulen nopeudella roottorin läpi virtaa sekunnissa enemmän ilmaa, suhteessa $8 : 6$. Kerroin, että jokaisen ilmakilogramman liike-energia $\tfrac{1}{2}mv^2$ kasvaa suhteessa $(8 : 6)^2$. Yhdistin nämä tehoksi $P \propto v^3$ ja laskin kertoimen $(8 : 6)^3 \approx 2{,}4$. Mainitsin ehdon: voimalat ovat samanlaiset (sama roottori ja hyötysuhde), ja tuulen nopeus on pienempi kuin se nopeus, jolla voimala saavuttaa nimellistehonsa. |
| 444 | Kun tuuli on $8\,\text{m/s}$ eikä $6\,\text{m/s}$, roottorin läpi virtaa sekunnissa $8 : 6 \approx 1{,}33$ kertaa enemmän ilmaa. Lisäksi jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$, joka on $(8 : 6)^2 \approx 1{,}78$ kertaa suurempi. | Kun tuuli on $8\,\text{m/s}$ eikä $6\,\text{m/s}$, roottorin läpi virtaa sekunnissa $8 : 6 \approx 1{,}33$ kertaa niin paljon ilmaa. Lisäksi jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$ $(8 : 6)^2 \approx 1{,}78$ kertaa niin paljon. |
| 445 | Tämä pätee, kun voimalat ovat samanlaiset eli roottorin pinta-ala ja hyötysuhde ovat samat, ja tuuli on pienempi kuin nopeus, jolla voimala saavuttaa nimellistehonsa. | Tämä pätee, kun voimalat ovat samanlaiset eli roottorin pinta-ala ja hyötysuhde ovat samat, ja tuulen nopeus on pienempi kuin se nopeus, jolla voimala saavuttaa nimellistehonsa. |

## fi/FY4/fy4-15/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 446 | > **Miksi** sama Vuoksen vesi antaa Imatralla kolme kertaa suuremman tehon kuin Tainionkoskella? | > **Miksi** sama Vuoksen vesi antaa Imatralla kolme kertaa niin suuren tehon kuin Tainionkoskella? |
| 447 | Imatran putouskorkeus on noin kolme kertaa suurempi, ja niin on sen tehokin. | Imatran putouskorkeus on noin kolme kertaa niin suuri kuin Tainionkosken, ja niin on sen tehokin. |
| 448 | Ajassa $t$ häiriötön tuuli, jonka nopeus on $v$, kuljettaisi roottorin pyyhkäisypinta-alan $A = \pi r^2$ läpi ilman, joka täyttää lieriön, jonka pituus on $vt$. | Ajassa $t$ häiriötön tuuli, jonka nopeus on $v$, kuljettaisi roottorin pyyhkäisypinta-alan $A = \pi r^2$ läpi ilmamäärän, joka täyttää lieriön, jonka pituus on $vt$. |
| 449 | Häiriöttömän tuulen tehovirta pyyhkäisypinta-alan läpi on siis $P_\text{tuuli} = \tfrac{1}{2}\rho A v^3$. | Häiriöttömän tuulen teho pyyhkäisypinta-alan läpi on siis $P_\text{tuuli} = \tfrac{1}{2}\rho A v^3$. |
| 450 | Kun tuulen nopeus kaksinkertaistuu, pyyhkäisypinta-alan läpi kulkee sekunnissa kaksi kertaa enemmän ilmaa, ja jokaisella ilmakilogrammalla on neljä kertaa enemmän liike-energiaa. | Kun tuulen nopeus kaksinkertaistuu, pyyhkäisypinta-alan läpi kulkee sekunnissa kaksi kertaa niin paljon ilmaa, ja jokaisella ilmakilogrammalla on neljä kertaa niin paljon liike-energiaa. |
| 451 | Toinen virhe on olettaa, että kaksinkertainen tuuli antaa kaksinkertaisen tehon. | Toinen virhe on olettaa, että kaksinkertainen tuulen nopeus antaa kaksinkertaisen tehon. |

## fi/FY4/fy4-16/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 452 | Hissi lähtee pohjakerroksesta ylöspäin ja kiihtyy $0{,}80\,\text{m/s}^2$. | Hissi lähtee pohjakerroksesta ylöspäin ja kiihtyy kiihtyvyydellä $0{,}80\,\text{m/s}^2$. |
| 453 | Miten vaa'an lukema on verrattuna lukemaan, kun hissi on paikallaan? | Onko vaa'an lukema silloin suurempi, pienempi vai yhtä suuri kuin hissin ollessa paikallaan? |
| 454 | Mekaaninen energia silti pienenee, koska ilmanvastus tekee matkalla negatiivista työtä, vaikka sen suuruus on painon suuruinen. | Mekaaninen energia silti pienenee, koska ilmanvastus tekee matkalla negatiivista työtä, vaikka ilmanvastus on painon suuruinen. |
| 455 | Pulkka liukuu vaakasuoralla lumella ilman, että sitä työnnetään. | Pulkka liukuu vaakasuoralla lumella, ilman että sitä työnnetään. |
| 456 | Matkan lukeman epävarmuus on $\Delta x = 1{,}0\,\text{m}$ jokaiselle lukemalle. | Jokaisen matkalukeman epävarmuus on $\Delta x = 1{,}0\,\text{m}$. |
| 457 | Lähtökorkeus vaikuttaa matkaan, koska korkeuden kaksinkertaistus pidensi matkaa yli $19\,\text{m}$. | Lähtökorkeus vaikuttaa matkaan, koska korkeuden kaksinkertaistaminen pidensi matkaa yli $19\,\text{m}$. |
| 458 | Lähtökorkeus vaikuttaa matkaan, koska korkeuden kaksinkertaistus pidensi matkaa yli $19\,\text{m}$. | Lähtökorkeus vaikuttaa matkaan, koska korkeuden kaksinkertaistaminen pidensi matkaa yli $19\,\text{m}$. |
| 459 | Pulkka laskee suoraa rinnettä alas ja jatkaa vaakasuoralle kentälle, jonka päässä on aita $25{,}0\,\text{m}$:n päässä rinteen juuresta. | Pulkka laskee suoraa rinnettä alas ja jatkaa vaakasuoralle kentälle, jolla on aita $25{,}0\,\text{m}$:n päässä rinteen juuresta. |
| 460 | a) Laske hyppääjän putoama matka välillä $0$–$3{,}0\,\text{s}$ summaamalla jokaisen aikavälin keskinopeus kertaa aikaväli. | a) Laske hyppääjän putoama matka välillä $0$–$3{,}0\,\text{s}$: kerro jokaisen aikavälin keskinopeus aikavälin pituudella ja laske tulot yhteen. |
| 461 | Käytä energiaperiaatetta ja oleta, että ilmanvastus on matkan yli keskiarvonsa suuruinen. | Käytä energiaperiaatetta ja oleta, että ilmanvastus on koko matkan ajan keskiarvonsa suuruinen. |

## fi/FY4/fy4-16/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 462 | **Järkevyys:** Ilmanvastus on noin $2{,}4$ kertaa paino $883\,\text{N}$, joten ylöspäin jää noin $1{,}4$ painon verran eli noin $1{,}2\,\text{kN}$. | **Järkevyys:** Ilmanvastus on noin $2{,}4$ kertaa painon ($883\,\text{N}$) suuruinen, joten ylöspäin osoittava kokonaisvoima on noin $1{,}4$ kertaa painon suuruinen eli noin $1{,}2\,\text{kN}$. |
| 463 | Paino tekee työtä potentiaalienergian kautta, tukivoima ei tee työtä, ja liukukitka tekee negatiivisen työn koko rinteen matkalla. | Painon työ otetaan huomioon potentiaalienergian muutoksena, tukivoima ei tee työtä, ja liukukitka tekee negatiivisen työn koko rinteen matkalla. |
| 464 | **Järkevyys:** Hidastusvaiheessa lukema on $800\,\text{N}$, joten hidastuvuus on $$\begin{aligned} &(800 - 735{,}75)\,\text{N} \\ &: 75{,}0\,\text{kg} \\ &\approx 0{,}86\,\text{m/s}^2 \end{aligned}$$, ja nopeus $2{,}3\,\text{m/s}$ häviää noin $2{,}7\,\text{s}$:ssa, mikä vastaa kuvaajan hidastusvaihetta noin hetkestä $6{,}0\,\text{s}$ hetkeen $8{,}7\,\text{s}$. | **Järkevyys:** Hidastusvaiheessa lukema on $800\,\text{N}$, joten hidastuvuus on $$\begin{aligned} &(800 - 735{,}75)\,\text{N} \\ &: 75{,}0\,\text{kg} \\ &\approx 0{,}86\,\text{m/s}^2 \end{aligned}$$, ja nopeus $2{,}3\,\text{m/s}$ pienenee nollaan noin $2{,}7\,\text{s}$:ssa, mikä vastaa kuvaajan hidastusvaihetta noin hetkestä $6{,}0\,\text{s}$ hetkeen $8{,}7\,\text{s}$. |
| 465 | **Järkevyys:** Ilmanvastus on noin kolme kertaa paino $687\,\text{N}$, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu, kuten pitää. | **Järkevyys:** Ilmanvastus on noin kolme kertaa painon ($687\,\text{N}$) suuruinen, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu, kuten pitää. |
| 466 | **Kysytty:** miten vaa'an lukema on verrattuna lukemaan, kun ylöspäin liikkuva hissi hidastaa pysähtyäkseen. | **Kysytty:** onko vaa'an lukema suurempi, pienempi vai yhtä suuri kuin levossa, kun ylöspäin liikkuva hissi hidastaa pysähtyäkseen. |
| 467 | Kohtisuoraan rinnettä ei kiihtyvyyttä, joten $\Sigma F_y = 0$: $N - mg\cos\alpha = 0$ ja $N = mg\cos\alpha$, joten $F_\mu = \mu N = \mu mg\cos\alpha$ | Rinnettä vastaan kohtisuorassa suunnassa ei ole kiihtyvyyttä, joten $\Sigma F_y = 0$: $N - mg\cos\alpha = 0$ ja $N = mg\cos\alpha$, joten $F_\mu = \mu N = \mu mg\cos\alpha$ |
| 468 | Oppilaan tulos $39{,}2\,\text{N}$ on liian suuri tekijällä $1 : \cos 30{,}0\,{}^\circ \approx 1{,}15$, ja $34{,}0\,\text{N}\cdot 1{,}155 \approx 39{,}2\,\text{N}$. | Oppilaan tulos $39{,}2\,\text{N}$ on $1 : \cos 30{,}0\,{}^\circ \approx 1{,}15$ kertaa oikean tuloksen suuruinen, ja $34{,}0\,\text{N}\cdot 1{,}155 \approx 39{,}2\,\text{N}$. |
| 469 | Kerroin $0{,}08$ on pieni, kuten liukuvalle pulkalle lumella pitääkin, ja se on pienempi kuin $1$. | Kerroin $0{,}08$ on pieni, kuten lumella liukuvan pulkan kitkakertoimen pitääkin olla, ja se on pienempi kuin $1$. |
| 470 | Potentiaalienergian väheneminen kuluu kitkan tekemään negatiiviseen työhön, ensin rinteessä ja sitten tasaisella. | Kitka muuttaa potentiaalienergian sisäenergiaksi, ensin rinteessä ja sitten tasaisella. |
| 471 | Kitka kuluttaa rinteessä korkeuden verran $0{,}060\cdot 15{,}85\,\text{m} = 0{,}95\,\text{m}$ ja tasaisella $0{,}150\cdot 20{,}0\,\text{m} = 3{,}00\,\text{m}$, yhteensä $3{,}95\,\text{m}$ kuten pitää. | Kitkan kuluttama energia vastaa rinteessä korkeuseroa $0{,}060\cdot 15{,}85\,\text{m} = 0{,}95\,\text{m}$ ja tasaisella korkeuseroa $0{,}150\cdot 20{,}0\,\text{m} = 3{,}00\,\text{m}$, yhteensä $3{,}95\,\text{m}$ kuten pitää. |
| 472 | **Järkevyys:** Keskimääräinen ilmanvastus on noin $2{,}9$ kertaa paino $765\,\text{N}$, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu. | **Järkevyys:** Keskimääräinen ilmanvastus on noin $2{,}9$ kertaa painon ($765\,\text{N}$) suuruinen, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu. |
| 473 | Hississä paino on levyn lukema vain, kun hissi ei kiihdy, joten kiihtyvyys saadaan lukeman ja painon erotuksesta. | Hississä levyn lukema on painon suuruinen vain, kun hissi ei kiihdy, joten kiihtyvyys saadaan lukeman ja painon erotuksesta. |

## fi/FY4/fy4-16/exit-ticket.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 474 | Miksi levosta lähtevän pulkan pysähtymiskohdan vaakamatka mäen huipusta ei riipu pulkan massasta? | Miksi vaakasuora matka mäen huipusta pysähtymiskohtaan ei riipu levosta lähtevän pulkan massasta? |

## fi/FY4/fy4-16/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 475 | Tämä pätisi ilman kitkaa: silloin kumpikin olisi juurella nopeudessa $\sqrt{2gh}$. Kitka kuitenkin tekee negatiivista työtä koko rinteen matkalla, ja taulukossa juurinopeudet eroavat selvästi. | Tämä pätisi ilman kitkaa: silloin kummankin nopeus juurella olisi $\sqrt{2gh}$. Kitka kuitenkin tekee negatiivista työtä koko rinteen matkalla, ja taulukossa nopeudet rinteen juurella eroavat selvästi. |
| 476 | Taulukossa juurinopeudet eivät ole samat. | Taulukossa nopeudet rinteen juurella eivät ole samat. |
| 477 | Vastaus kertoo, että vaaka mittaa tukivoimaa ja että lukema on painoa suurempi, kun kiihtyvyys osoittaa ylös, ja pienempi, kun se osoittaa alas, mutta tasaisella nopeudella sama kuin levossa. Vastaus käyttää kuvaajan lukuja, esimerkiksi $650\,\text{N}$ lähdössä ja noin $589\,\text{N}$ tasaisella nopeudella. Vastaus selittää, että jyrkässä rinteessä kitka tekee vähemmän negatiivista työtä, koska tukivoima ja kitka ovat pienempiä ja matka lyhyempi. Vastaus toteaa taulukosta, että $x_1 + x_2$ on joka rivillä $60\,\text{m}$, ja kertoo, että taulukon luvut ovat mallin arvoja. | Kerroin, että vaaka mittaa tukivoimaa ja että lukema on painoa suurempi, kun kiihtyvyys osoittaa ylös, ja pienempi, kun se osoittaa alas, mutta tasaisella nopeudella sama kuin levossa. Käytin kuvaajan lukuja, esimerkiksi $650\,\text{N}$ lähdössä ja noin $589\,\text{N}$ tasaisella nopeudella. Selitin, että jyrkässä rinteessä kitka tekee vähemmän negatiivista työtä, koska tukivoima ja kitka ovat pienempiä ja matka lyhyempi. Totesin taulukosta, että $x_1 + x_2$ on joka rivillä $60\,\text{m}$, ja kerroin, että taulukon luvut ovat mallin arvoja. |
| 478 | Keskimääräinen ilmanvastus on $45\,\text{kJ} / 40\,\text{m} \approx 1{,}1\,\text{kN}$, noin $1{,}5$-kertainen paino ($765\,\text{N}$), joten hyppääjä hidastuu, kuten tehtävässä. | Keskimääräinen ilmanvastus on $45\,\text{kJ} / 40\,\text{m} \approx 1{,}1\,\text{kN}$, noin $1{,}5$ kertaa painon ($765\,\text{N}$) suuruinen, joten hyppääjä hidastuu, kuten tehtävässä. |
| 479 | Enemmän kuin $60\,\text{kg}$ sitä enemmän, mitä nopeammin hissi liikkuu. | Enemmän kuin $60\,\text{kg}$, ja sitä enemmän, mitä nopeammin hissi liikkuu. |
| 480 | Hissi lähtee alaspäin ja kiihtyy $1{,}20\,\text{m/s}^2$. | Hissi lähtee alaspäin ja kiihtyy kiihtyvyydellä $1{,}20\,\text{m/s}^2$. |

## fi/FY4/fy4-16/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 481 | Kun hissi lähtee ylös ja kiihtyy $1{,}0\,\text{m/s}^2$, $60{,}0\,\text{kg}$:n ihmisen tukivoima on $649\,\text{N}$ eli pyöristettynä $650\,\text{N}$ kuten kuvaajassa, ja vaaka näyttää $66\,\text{kg}$. | Kun hissi lähtee ylös ja kiihtyy kiihtyvyydellä $1{,}0\,\text{m/s}^2$, $60{,}0\,\text{kg}$:n ihmisen tukivoima on $649\,\text{N}$ eli pyöristettynä $650\,\text{N}$ kuten kuvaajassa, ja vaaka näyttää $66\,\text{kg}$. |
| 482 | **Yksikkömuunnokset.** Ei tarvita: suureet ovat SI-yksiköissä, kitkakerroin on yksikötön ja kulma on asteina laskimen asteasetuksella. | **Yksikkömuunnokset.** Ei tarvita: suureet ovat SI-yksiköissä, kitkakerroin on yksikötön ja kulma syötetään laskimeen asteina. |
| 483 | Levosta korkeudelta $h$ lähtenyt pulkka pysähtyy vaakamatkan $h/\mu$ päähän huipusta, kun rata on suorista osuuksista, kitkakerroin on sama koko matkalla, muut voimat eivät tee työtä eikä osuuksien liitoskohdissa häviä energiaa. | Levosta korkeudelta $h$ lähtenyt pulkka pysähtyy vaakamatkan $h/\mu$ päähän huipusta, kun rata koostuu suorista osuuksista, kitkakerroin on sama koko matkalla, muut voimat eivät tee työtä eikä osuuksien liitoskohdissa häviä energiaa. |

## fi/FY4/fy4-17/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 484 | Kuvaajassa on vaa'an lukema $T$ sen mukaan, kuinka syvällä kappaleen alapinta on veden pinnan alapuolella. | Kuvaajassa on vaa'an lukema $T$ sen syvyyden funktiona, jolla kappaleen alapinta on veden pinnan alapuolella. |
| 485 | Joessa vesi on makeaa ja meressä suolaista, jolloin meriveden tiheys on $1{,}02 \cdot 10^3\,\text{kg/m}^3$ eli hieman makeaa vettä suurempi. | Joessa vesi on makeaa ja meressä suolaista. Meriveden tiheys on $1{,}02 \cdot 10^3\,\text{kg/m}^3$ eli hieman suurempi kuin makean veden. |
| 486 | Suolaisen veden tiheys on suurempi, joten sama paino kannatetaan pienemmällä syrjäytetyllä tilavuudella. Noste on edelleen yhtä suuri kuin laivan paino, mutta laiva ei tarvitse yhtä syvää upotusta. | Suolaisen veden tiheys on suurempi, joten laivan paino kumoutuu jo pienemmällä syrjäytetyllä tilavuudella. Noste on edelleen yhtä suuri kuin laivan paino, mutta laivan ei tarvitse olla yhtä syvällä. |
| 487 | Kuution sivu on $0{,}200\,\text{m}$, ja se on kokonaan veden alla niin, että yläpinta on $0{,}150\,\text{m}$ syvyydessä. | Kuution sivu on $0{,}200\,\text{m}$, ja se on kokonaan veden alla niin, että yläpinta on $0{,}150\,\text{m}$:n syvyydessä. |

## fi/FY4/fy4-17/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 488 | Lautan massaa ei ole annettu, joten nuolten pituus on yhtä suuri mutta ei mitoitettu. | Lautan massaa ei ole annettu, joten nuolet piirretään yhtä pitkiksi, mutta niiden pituus ei perustu laskettuun arvoon. |
| 489 | Metrin syvyys on sopiva painavalle, mutta matalalle proomulle. | Metrin syvyys on sopiva painavalle mutta matalalle proomulle. |
| 490 | Joessa laiva syrjäyttää tilavuuden $V_1 = \dfrac{G}{\rho_1 g}$ ja meressä $V_2 = \dfrac{G}{\rho_2 g}$, ja koska $\rho_2 = 1{,}02 \cdot 10^3\,\text{kg/m}^3$ on suurempi kuin $\rho_1 = 1000\,\text{kg/m}^3$, tilavuus on pienempi, noin kaksi prosenttia. | Joessa laiva syrjäyttää tilavuuden $V_1 = \dfrac{G}{\rho_1 g}$ ja meressä $V_2 = \dfrac{G}{\rho_2 g}$, ja koska $\rho_2 = 1{,}02 \cdot 10^3\,\text{kg/m}^3$ on suurempi kuin $\rho_1 = 1000\,\text{kg/m}^3$, tilavuus on noin kaksi prosenttia pienempi. |
| 491 | **Järkevyys:** Kymmenen kuutiometriä ilmaa painaa noin $13\,\text{kg}$, ja helium painaa siitä vain noin $1{,}8\,\text{kg}$. | **Järkevyys:** Kymmenen kuutiometriä ilmaa painaa noin $13\,\text{kg}$, ja sama tilavuus heliumia vain noin $1{,}8\,\text{kg}$. |
| 492 | Kuorman massa $9{,}1\,\text{kg}$ on tällainen. | Kuorman massa $9{,}1\,\text{kg}$ sopii tähän. |
| 493 | Jäävuoren massaa ei ole annettu, joten nuolten pituus on yhtä suuri mutta ei mitoitettu. | Jäävuoren massaa ei ole annettu, joten nuolet piirretään yhtä pitkiksi, mutta niiden pituus ei perustu laskettuun arvoon. |
| 494 | Massaa ei ole annettu, joten nuolten pituus on yhtä suuri mutta ei mitoitettu. | Massaa ei ole annettu, joten nuolet piirretään yhtä pitkiksi, mutta niiden pituus ei perustu laskettuun arvoon. |
| 495 | **Järkevyys:** Noste on $\dfrac{1000}{600} = 1{,}67$ kertaa paino, joten kokonaisvoima on $0{,}67$ kertaa paino ja kiihtyvyys on $0{,}67g \approx 6{,}5\,\text{m/s}^2$. | **Järkevyys:** Noste on $\dfrac{1000}{600} = 1{,}67$ kertaa painon suuruinen, joten kokonaisvoima on $0{,}67$ kertaa painon suuruinen ja kiihtyvyys on $0{,}67g \approx 6{,}5\,\text{m/s}^2$. |

## fi/FY4/fy4-17/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 496 | Noste otetaan mukaan voimakuvioon ja liikeyhtälöön: simulaatiosta nähdään, että noste on syrjäytetyn nesteen paino ja riippuu syrjäytetystä tilavuudesta eikä kappaleen aineesta, että kelluvalla kappaleella $F_\text{noste} = G$ ja veden alla on tiheyksien suhteen verran tilavuutta ja että kokonaan veden alla noste ei riipu syvyydestä. | Noste otetaan mukaan voimakuvioon ja liikeyhtälöön: simulaatiosta nähdään, että noste on syrjäytetyn nesteen paino ja riippuu syrjäytetystä tilavuudesta eikä kappaleen aineesta, että kelluvalla kappaleella $F_\text{noste} = G$ ja veden alla oleva osuus tilavuudesta on tiheyksien suhde ja että kokonaan veden alla noste ei riipu syvyydestä. |
| 497 | Kellumisessa noste on yhtä suuri kuin paino, ja siitä seuraa, että veden alla on tiheyksien suhde $\dfrac{450}{1000} = 0{,}45$. | Kellumisessa noste on yhtä suuri kuin paino, ja siitä seuraa, että veden alla oleva osuus on tiheyksien suhde $\dfrac{450}{1000} = 0{,}45$. |
| 498 | Veden alla on tiheyksien suhde $\dfrac{450}{1000} = 0{,}45$, eli $45\,\%$. | Veden alla oleva osuus on tiheyksien suhde $\dfrac{450}{1000} = 0{,}45$, eli $45\,\%$. |
| 499 | Noste pienenee, koska kuutio on vaikeampi pitää paikallaan. | Noste pienenee, koska kuutiota on vaikeampi pitää paikallaan. |
| 500 | *Alusta* palauttaa kuution lähtöön. | *Alusta* palauttaa kuution lähtötilanteeseen. |
| 501 | Alkutila valitsee veden, kuution tilavuuden $1{,}0\,\text{dm}^3$ ja tangon, joka pitää kuution kokonaan veden alla. | Paina *Alkutila*: nesteenä on vesi, kuution tilavuus on $1{,}0\,\text{dm}^3$ ja tanko pitää kuution kokonaan veden alla. |
| 502 | Paino sen sijaan vaihtelee, ja tangon voima on painon ja nosteen erotus: mäntykuution tanko painaa alas ja teräskuution tanko vetää ylös. | Paino sen sijaan vaihtelee, ja tangon voima on painon ja nosteen erotus: tanko painaa mäntykuutiota alas ja vetää teräskuutiota ylös. |
| 503 | Alkutila valitsee veden, tilavuuden $1{,}0\,\text{dm}^3$ ja vapautuksen veden pinnalta. | Paina *Alkutila*: nesteenä on vesi, kuution tilavuus on $1{,}0\,\text{dm}^3$ ja kuutio vapautetaan veden pinnalta. |
| 504 | Kelluvalla kuutiolla noste on painon suuruinen, ja veden alla on tiheyksien suhteen verran tilavuutta. | Kelluvalla kuutiolla noste on painon suuruinen, ja veden alla oleva osuus tilavuudesta on tiheyksien suhde. |
| 505 | Alkutila valitsee alumiinikuution, veden ja tangon. | Paina *Alkutila*: valittuina ovat alumiinikuutio, vesi ja tanko. |
| 506 | Alkutila valitsee teräskuution ja vapauttamisen veden pinnalta. | Paina *Alkutila*: valittuna on teräskuutio, joka vapautetaan veden pinnalta. |
| 507 | Elohopean tiheys on suurempi kuin teräksen, joten noste on painon suuruinen jo osittain upoksissa. | Elohopean tiheys on suurempi kuin teräksen, joten noste on painon suuruinen jo silloin, kun kuutio on osittain upoksissa. |
| 508 | Elohopeassa nostetta on paljon, koska elohopea on tiheää: koko kuution upottaessa noste olisi $133\,\text{N}$, suurempi kuin paino $76{,}5\,\text{N}$. | Elohopeassa nostetta on paljon, koska elohopea on tiheää: jos koko kuutio olisi upoksissa, noste olisi $133\,\text{N}$, suurempi kuin paino $76{,}5\,\text{N}$. |
| 509 | Vastaus kertoo, että noste on syrjäytetyn veden paino ja riippuu syrjäytetystä tilavuudesta eikä kuution aineesta tai painosta; omana lukemana esimerkiksi sama noste $9{,}81\,\text{N}$ männyllä ja teräksellä. Vastaus kertoo, että kelluvalla kuutiolla noste on yhtä suuri kuin paino ja kokonaisvoima on nolla. Vastaus kertoo, että veden alla oleva osuus on kuution ja veden tiheyksien suhde, omalla simulaation lukemalla perusteltuna (männyllä $45{,}0\,\%$, jäällä $91{,}7\,\%$). Vastaus selittää, miksi alumiinikuutio ei kellu: sen paino on suurempi kuin noste silloinkin, kun kuutio on kokonaan veden alla. | Kerroin, että noste on syrjäytetyn veden paino ja riippuu syrjäytetystä tilavuudesta eikä kuution aineesta tai painosta, ja käytin omaa lukemaani, esimerkiksi samaa nostetta $9{,}81\,\text{N}$ männyllä ja teräksellä. Kerroin, että kelluvalla kuutiolla noste on yhtä suuri kuin paino ja kokonaisvoima on nolla. Kerroin, että veden alla oleva osuus on kuution ja veden tiheyksien suhde, ja perustelin sen simulaation lukemalla (männyllä $45{,}0\,\%$, jäällä $91{,}7\,\%$). Selitin, miksi alumiinikuutio ei kellu: sen paino on suurempi kuin noste silloinkin, kun kuutio on kokonaan veden alla. |
| 510 | Kysytään lisäkuormaa, jonka vene voi kantaa oman massansa lisäksi: noste vastaa kokonaisuutta $\rho V$. | Kysytään lisäkuormaa, jonka vene voi kantaa oman massansa lisäksi: noste kannattelee veneen ja kuorman yhteistä massaa, joka on $\rho V$. |

## fi/FY4/fy4-17/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 511 | Nesteessä olevaan kappaleeseen vaikuttavat painon ja nosteen lisäksi tarvittaessa lanka tai pohja ja liikkuvaan kappaleeseen nesteen vastus. | Nesteessä olevaan kappaleeseen vaikuttavat paino ja noste. Lisäksi siihen voi vaikuttaa lanka tai pohja, ja liikkuvaan kappaleeseen vaikuttaa myös nesteen vastus. |
| 512 | Jos noste ja paino ovat yhtä suuret, kokonaan veden alla oleva levossa oleva kappale pysyy paikallaan; sen keskitiheys on sama kuin nesteen. Voimat määräävät kiihtyvyyden suunnan, eivät aina sen hetken liikesuuntaa. | Jos noste ja paino ovat yhtä suuret, kokonaan veden alla levossa oleva kappale pysyy paikallaan; sen keskitiheys on sama kuin nesteen. Voimat määräävät kiihtyvyyden suunnan, mutta kappale voi hetkellisesti liikkua toiseen suuntaan. |
| 513 | Jos kappale vapautetaan, liikeyhtälö on heti vapautushetkellä, kun nesteen vastus on vielä nolla, $F_\text{noste} - G = ma$ positiivisen suunnan ollessa ylös: tiheämpi kuin neste uppoaa ja harvempi nousee. | Jos kappale vapautetaan, liikeyhtälö on heti vapautushetkellä, kun nesteen vastus on vielä nolla, $F_\text{noste} - G = ma$ positiivisen suunnan ollessa ylös: nestettä tiheämpi kappale uppoaa ja harvempi nousee. |
| 514 | Se ei riipu kappaleen aineesta, eikä syvyydestä, kun kappale on kokonaan nesteessä ja nesteen tiheys ja $g$ ovat vakiot. | Se ei riipu kappaleen aineesta eikä syvyydestä, kun kappale on kokonaan nesteessä ja nesteen tiheys ja $g$ ovat vakiot. |

## fi/FY4/koe/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 515 | Nopeus on verrannollinen korkeuden neliöjuureen: nelinkertainen korkeus antaa $\sqrt{4} = 2$ kertaa suuremman nopeuden eli $2v$. | Nopeus on verrannollinen korkeuden neliöjuureen: nelinkertainen korkeus antaa $\sqrt{4} = 2$ kertaa niin suuren nopeuden eli $2v$. |
| 516 | Laatikko hidastuu tien suhteen noin $2{,}9\,\text{m/s}^2$, vähemmän kuin auto. | Laatikon hidastuvuus tien suhteen on noin $2{,}9\,\text{m/s}^2$ eli pienempi kuin auton. |
| 517 | Nopeus on kuitenkin lausekkeessa $\mu = \tfrac{v^2}{2gs}$ toisessa potenssissa, joten sen osuus kertoimen epävarmuudesta on noin $4\,\%$, kaksi kertaa matkan osuus. | Nopeus on kuitenkin lausekkeessa $\mu = \tfrac{v^2}{2gs}$ toisessa potenssissa, joten sen osuus kertoimen epävarmuudesta on noin $4\,\%$ eli kaksi kertaa niin suuri kuin matkan osuus. |
| 518 | **Järkevyys:** Liikkuva massa kasvaa $2{,}5$-kertaiseksi, joten nopeus pienenee $2{,}5$-osaan: $1{,}5\,\text{m/s} : 2{,}5 = 0{,}60\,\text{m/s}$. | **Järkevyys:** Liikkuva massa kasvaa $2{,}5$-kertaiseksi, joten uusi nopeus saadaan jakamalla alkuperäinen nopeus luvulla $2{,}5$: $1{,}5\,\text{m/s} : 2{,}5 = 0{,}60\,\text{m/s}$. |
| 519 | **Järkevyys:** Voima on noin $60$ kertaa päämallin paino $49\,\text{N}$. | **Järkevyys:** Voima on noin $60$ kertaa päämallin painon ($49\,\text{N}$) suuruinen. |
| 520 | **Periaate:** Nopeus $v$ pysähtyy painuman matkalla $s$. | **Periaate:** Päämalli pysähtyy nopeudesta $v$ painuman matkalla $s$. |
| 521 | Koska kuvaajan muoto pysyy samana, myös huippuarvo on yhtä monta kertaa keskiarvo kuin mittauksessa. | Koska kuvaajan muoto pysyy samana, myös huippuarvon ja keskiarvon suhde on sama kuin mittauksessa. |
| 522 | **Sijoitus:** Mitattu kypärä: $a_1 = \dfrac{\left(5{,}42\,\tfrac{\text{m}}{\text{s}}\right)^2}{2 \cdot 0{,}024\,\text{m}} \approx 613\,\tfrac{\text{m}}{\text{s}^2}$, joten huippuarvo on $\tfrac{950}{613} \approx 1{,}55$ kertaa keskiarvo. | **Sijoitus:** Mitattu kypärä: $a_1 = \dfrac{\left(5{,}42\,\tfrac{\text{m}}{\text{s}}\right)^2}{2 \cdot 0{,}024\,\text{m}} \approx 613\,\tfrac{\text{m}}{\text{s}^2}$, joten huippuarvo on $\tfrac{950}{613} \approx 1{,}55$ kertaa keskiarvon suuruinen. |
| 523 | **Järkevyys:** Painuma pienenee $2{,}4$-osaan, joten kiihtyvyys kasvaa $2{,}4$-kertaiseksi: $2{,}4 \cdot 950\,\tfrac{\text{m}}{\text{s}^2} = 2280\,\tfrac{\text{m}}{\text{s}^2}$, sama tulos. | **Järkevyys:** Uusi painuma on mitattu painuma jaettuna luvulla $2{,}4$, joten kiihtyvyys kasvaa $2{,}4$-kertaiseksi: $2{,}4 \cdot 950\,\tfrac{\text{m}}{\text{s}^2} = 2280\,\tfrac{\text{m}}{\text{s}^2}$, sama tulos. |
| 524 | Törmäyksessä pysäytettävä liike-energia kasvaa nopeuden neliössä. | Törmäyksessä pysähtyvän pään liike-energia on verrannollinen nopeuden neliöön. |

## fi/FY4/koe/tasks.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 525 | Miten vaa'an henkilöön kohdistaman tukivoiman suuruus $N$ suhtautuu henkilön painon suuruuteen $G$ hidastumisen aikana? | Vaaka kohdistaa henkilöön tukivoiman $N$, ja henkilön paino on $G$. Mikä väite voimien suuruuksista pitää paikkansa hidastumisen aikana? |
| 526 | Miksi turvatyyny suojaa kuljettajan päätä paremmin kuin rattiin osuminen? | Miksi kuljettajan pää vammautuu vähemmän, kun se osuu turvatyynyyn eikä rattiin? |
| 527 | Määritä vaunun kiihtyvyys sen kiihdyttäessä. | Määritä vaunun kiihtyvyys kiihdytyksen aikana. |
| 528 | Kuinka suuri kokonaisvoima vaunuun vaikuttaa sen kiihdyttäessä? | Kuinka suuri kokonaisvoima vaunuun vaikuttaa kiihdytyksen aikana? |
| 529 | Ilmanvastusta laatikkoon ei oteta huomioon. | Laatikkoon vaikuttavaa ilmanvastusta ei oteta huomioon. |
| 530 | Tässä tehtävässä kypärä läpäisee iskutestin, jos päämallin suurin kiihtyvyys on enintään $2450\,\text{m/s}^2$ eli $250$ kertaa putoamiskiihtyvyys. | Tässä tehtävässä kypärä läpäisee iskutestin, jos päämallin suurin kiihtyvyys on enintään $2450\,\text{m/s}^2$ eli $250$ kertaa putoamiskiihtyvyyden suuruinen. |

## fi/FY4/rutiinit/fy4-r-energiahavio.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 531 | He lähtevät levosta ja laskevat rinnettä, jonka korkeusero on ${{h}}\,\text{m}$. | Kelkkailija lähtee levosta ja laskee rinnettä, jonka korkeusero on ${{h}}\,\text{m}$. |
| 532 | **Periaate.** Valitaan nollataso alas. | **Periaate.** Valitaan nollataso laskun alapäähän. |
| 533 | **Järkevyys.** Häviö ja liike-energia ovat yhteensä alun potentiaalienergia: ${{a}}\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$. | **Järkevyys.** Häviön ja liike-energian summa on yhtä suuri kuin alun potentiaalienergia: ${{a}}\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$. |
| 534 | He lähtevät levosta ja laskevat lumista mäkeä, jonka korkeusero on ${{h}}\,\text{m}$. | Laskija lähtee levosta ja laskee lumista mäkeä, jonka korkeusero on ${{h}}\,\text{m}$. |
| 535 | **Periaate.** Valitaan nollataso alas. | **Periaate.** Valitaan nollataso laskun alapäähän. |
| 536 | **Järkevyys.** Häviö ja liike-energia ovat yhteensä alun potentiaalienergia: ${{a}}\cdot1000\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$. | **Järkevyys.** Häviön ja liike-energian summa on yhtä suuri kuin alun potentiaalienergia: ${{a}}\cdot1000\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$. |

## fi/FY4/rutiinit/fy4-r-energianopeus.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 537 | alun liike-energia ja potentiaalienergia ovat yhteensä yhtä suuret kuin lopun liike-energia. | alun liike-energian ja potentiaalienergian summa on yhtä suuri kuin lopun liike-energia. |
| 538 | **Järkevyys.** Nopeus kasvaa korkeuden mukana, mutta ei suoraan: nelinkertainen korkeus antaa kaksinkertaisen nopeuden. | **Järkevyys.** Nopeus kasvaa korkeuden mukana, mutta ei ole siihen suoraan verrannollinen: nelinkertainen korkeus antaa kaksinkertaisen nopeuden. |

## fi/FY4/rutiinit/fy4-r-kalteva-taso.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 539 | Siksi tukivoima on yhtä suuri kuin painon tätä suuntaa vastaava komponentti $G_y$. | Siksi tukivoima on yhtä suuri kuin painon rinnettä vastaan kohtisuora komponentti $G_y$. |
| 540 | Painon ja kohtisuoran komponentin $G_y$ välinen kulma on $\alpha$, joten rinteen suuntainen komponentti $G_x$ on kulman $\alpha$ vastakkainen sivu: käytä siniä. | Painon ja kohtisuoran komponentin $G_y$ välinen kulma on $\alpha$, joten rinteen suuntainen komponentti $G_x$ on kulman $\alpha$ vastainen kateetti: käytä siniä. |
| 541 | Tukivoima vastaa rinnettä vastaan kohtisuoraa komponenttia $G_y$, joka on kulman $\alpha$ viereinen sivu: käytä kosinia. | Tukivoima vastaa rinnettä vastaan kohtisuoraa komponenttia $G_y$, joka on kulman $\alpha$ viereinen kateetti: käytä kosinia. |

## fi/FY4/rutiinit/fy4-r-kiihtyva-matka.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 542 | Auton nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Pyöräilijän nopeus on ${{v0}}\,\text{m/s}$, ja hän kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Raitiovaunun nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Kuinka pitkän matkan se kulkee tänä aikana? | Auton nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Pyöräilijän nopeus on ${{v0}}\,\text{m/s}$, ja hän kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Raitiovaunun nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Kuinka pitkä on tänä aikana kuljettu matka? |
| 543 | alkunopeuden suorakulmio ja nopeuden kasvun kolmio. | alkunopeutta vastaavan suorakulmion ja nopeuden kasvua vastaavan kolmion alojen summa. |
| 544 | Auto lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Pyöräilijä lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Kelkka lähtee levosta mäestä ja kiihtyy tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Kuinka pitkän matkan se kulkee tänä aikana? | Auto lähtee levosta ja kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Pyöräilijä lähtee levosta ja kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Kelkka lähtee levosta mäestä ja kiihtyy ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Kuinka pitkä on tänä aikana kuljettu matka? |
| 545 | Matka on $(t, v)$-kuvaajan alle jäävä kolmion ala. | Matka on $(t, v)$-kuvaajan alle jäävän kolmion ala. |
| 546 | Auto lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ matkan ${{s}}\,\text{m}$. Pyöräilijä lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ matkan ${{s}}\,\text{m}$. Kelkka lähtee levosta mäestä ja kiihtyy tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ matkan ${{s}}\,\text{m}$. | Auto lähtee levosta ja kiihdyttää ${{s}}\,\text{m}$:n matkan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Pyöräilijä lähtee levosta ja kiihdyttää ${{s}}\,\text{m}$:n matkan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Kelkka lähtee levosta mäestä ja kiihtyy ${{s}}\,\text{m}$:n matkan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. |
| 547 | Kiihtyvän osan termi on $\dfrac{1}{2}at^2$: nopeuden kasvu $at$ kertautuu vielä ajalla. | Kiihtyvän osan termi on $\dfrac{1}{2}at^2$: nopeuden kasvu $at$ kerrotaan vielä ajalla. |
| 548 | Levosta lähtevän matka on kolmion ala, joten siitä otetaan puolet: $\dfrac{1}{2}at^2$. | Levosta lähtevän kappaleen matka on kolmion ala, joten siitä otetaan puolet: $\dfrac{1}{2}at^2$. |

## fi/FY4/rutiinit/fy4-r-kohtaaminen.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 549 | **Järkevyys.** Toisiaan kohti liikuttaessa välimatka lyhenee nopeuksien summan verran sekunnissa, joten aika on lyhyempi kuin yksin liikkuvalla kappaleella. | **Järkevyys.** Toisiaan kohti liikuttaessa välimatka lyhenee nopeuksien summan verran sekunnissa, joten aika on lyhyempi kuin se aika, jonka yksi kappale tarvitsisi koko välimatkaan. |
| 550 | **Järkevyys.** Välimatka lyhenee vain nopeuksien erotuksen verran sekunnissa, joten saavuttaminen kestää kauemmin kuin matka $d$ nopeamman omalla nopeudella. | **Järkevyys.** Välimatka lyhenee vain nopeuksien erotuksen verran sekunnissa, joten saavuttaminen kestää kauemmin kuin matkan $d$ kulkeminen nopeamman kappaleen nopeudella. |

## fi/FY4/rutiinit/fy4-r-kuvaajanopeus.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 551 | Kärry A jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry A jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 552 | Kärry B jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry B jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 553 | Kärry A jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry A jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 554 | Kärry B jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry B jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 555 | Kärry A jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry A jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 556 | Kärry B jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry B jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |

## fi/FY4/rutiinit/fy4-r-kytketyt.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 557 | Laskemalla yhtälöt yhteen $T$ supistuu pois: $m_2g=(m_1+m_2)a$, joten $a=\dfrac{m_2g}{m_1+m_2}$. | Kun yhtälöt lasketaan yhteen, $T$ kumoutuu: $m_2g=(m_1+m_2)a$, joten $a=\dfrac{m_2g}{m_1+m_2}$. |
| 558 | Yhteenlaskettuina $a=\dfrac{m_2g}{m_1+m_2}$, ja kärryn yhtälöstä $T=m_1a=\dfrac{m_1m_2g}{m_1+m_2}$. | Kun yhtälöt lasketaan yhteen, saadaan $a=\dfrac{m_2g}{m_1+m_2}$, ja kärryn yhtälöstä $T=m_1a=\dfrac{m_1m_2g}{m_1+m_2}$. |

## fi/FY4/rutiinit/fy4-r-pysahtymismatka.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 559 | Tielle vierii pallo, ja kuljettaja reagoi ${{tr}}\,\text{s}$ kuluttua. | Tielle vierii pallo, ja kuljettaja reagoi ${{tr}}\,\text{s}$:n kuluttua. |
| 560 | **Periaate.** Reaktioajan ajan nopeus on vakio, ja jarrutuksessa se pienenee tasaisesti nollaan. | **Periaate.** Reaktioaikana nopeus on vakio, ja jarrutuksessa se pienenee tasaisesti nollaan. |
| 561 | Jarrutusmatkasta puuttuu kerroin 2 nimittäjästä. | Jarrutusmatkan lausekkeen nimittäjästä puuttuu kerroin 2. |

## fi/FY4/sovella/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 562 | Pisteiden pieni heilunta suoran molemmin puolin on mittauksen satunnaista vaihtelua. | Pisteiden pieni hajonta suoran molemmin puolin on mittauksen satunnaista vaihtelua. |
| 563 | Tukivoima on $y$-akselin suuntaan ja kitka $x$-akselia vastaan. | Tukivoima osoittaa $y$-akselin suuntaan ja kitka $x$-akselin negatiiviseen suuntaan. |
| 564 | Voiteiden ero $0{,}045 - 0{,}030 = 0{,}015$ on monta kertaa suurempi. | Voiteiden ero $0{,}045 - 0{,}030 = 0{,}015$ on moninkertainen näihin verrattuna. |
| 565 | Kun se jätetään pois, kaikki hidastava vaikutus lasketaan kitkan ansioksi, ja kumpikin kitkakerroin saadaan todellista suuremmaksi. | Kun se jätetään pois, kaiken hidastavan vaikutuksen oletetaan johtuvan kitkasta, ja kumpikin kitkakerroin saadaan todellista suuremmaksi. |
| 566 | c-kohdan arvo $0{,}030$ on siis noin $0{,}006$ liian suuri, eli virhe on noin viidesosa c-kohdan arvosta, koska siinä ilmanvastuksen hidastava vaikutus laskettiin kitkan ansioksi. | c-kohdan arvo $0{,}030$ on siis noin $0{,}006$ liian suuri, eli virhe on noin viidesosa c-kohdan arvosta, koska siinä ilmanvastuksen hidastavan vaikutuksen oletettiin johtuvan kitkasta. |
| 567 | Vastusvoiman työ on oletuksen mukaan sama kuin kevyellä laskijalla, mutta potentiaalienergia on massan mukana suurempi. | Vastusvoiman työ on oletuksen mukaan sama kuin kevyellä laskijalla, mutta potentiaalienergia on suurempi, koska massa on suurempi. |
| 568 | **Järkevyys:** Nopeus on kevyen laskijan $11{,}2\,\text{m/s}$:n ja kitkattoman mallin $17{,}2\,\text{m/s}$:n välissä, kuten pitääkin: sama vastustyö vie raskaalta laskijalta pienemmän osan energiasta. | **Järkevyys:** Nopeus on kevyen laskijan $11{,}2\,\text{m/s}$:n ja kitkattoman mallin $17{,}2\,\text{m/s}$:n välissä, kuten pitääkin: vastusvoiman työ on sama, joten raskaan laskijan energiasta kuluu siihen pienempi osa. |
| 569 | - b-kohdassa koko potentiaalienergian ja liike-energian erotus jaetaan korkeudella $15{,}0\,\text{m}$ eikä vastusvoiman kulkemalla matkalla $180\,\text{m}$. | - b-kohdassa potentiaalienergian ja liike-energian erotus jaetaan korkeudella $15{,}0\,\text{m}$ eikä vastusvoiman kulkemalla matkalla $180\,\text{m}$. |
| 570 | Liike-energia pienenee törmäyksessä noin $158\,\text{kJ}$:sta noin $91\,\text{kJ}$:en: noin $40\,\%$ siitä kuluu peltien rutistumiseen, mikä sopii kimmottomaan törmäykseen. | Liike-energia pienenee törmäyksessä noin $158\,\text{kJ}$:sta noin $91\,\text{kJ}$:een: noin $40\,\%$ siitä kuluu peltien rutistumiseen, mikä sopii kimmottomaan törmäykseen. |

## en/FY4/fy4-1/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 571 | The initial state selects case 1, where carts A and B start from the same point. | Press *Set up*: case 1 appears, where carts A and B start from the same point. |
| 572 | The initial state selects case 2, where cart C starts ahead of A in the positive direction. | Press *Set up*: case 2 appears, where cart C starts ahead of A in the positive direction. |
| 573 | The initial state selects case 3, where cart D moves towards the origin. | Press *Set up*: case 3 appears, where cart D moves towards the origin. |

## en/FY4/fy4-3/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 574 | The initial state sets the initial speed to $v_0 = 3.0\,\text{m/s}$ and the surface to carpet. | Press *Set up*: the initial speed is $v_0 = 3.0\,\text{m/s}$ and the surface is carpet. |

## en/FY4/fy4-7/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 575 | The initial state sets the mass to $m = 1.0\,\text{kg}$ and the ramp to gentle without friction, and locks them. | Press *Set up*: the mass is $m = 1.0\,\text{kg}$ and the ramp is gentle and frictionless. You cannot change these in this experiment. |
| 576 | The initial state sets $v_0 = 3.0\,\text{m/s}$, $m = 1.0\,\text{kg}$ and a frictionless ramp, and locks them. | Press *Set up*: $v_0 = 3.0\,\text{m/s}$, $m = 1.0\,\text{kg}$ and the ramp is frictionless. You cannot change these in this experiment. |
| 577 | The initial state sets $v_0 = 3.0\,\text{m/s}$, $m = 1.0\,\text{kg}$ and the gentle ramp, and locks them. | Press *Set up*: $v_0 = 3.0\,\text{m/s}$, $m = 1.0\,\text{kg}$ and the ramp is gentle. You cannot change these in this experiment. |
| 578 | The initial state sets $v_0 = 3.0\,\text{m/s}$ and the gentle ramp without friction, and locks them. | Press *Set up*: $v_0 = 3.0\,\text{m/s}$ and the ramp is gentle and frictionless. You cannot change these in this experiment. |

## en/FY4/fy4-12/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 579 | The initial state chooses case 1, in which the bodies move toward each other. | Press *Set up*: case 1 appears, in which the bodies move toward each other. |
| 580 | The initial state chooses case 3: the car starts from rest and the cyclist is $16\,\text{m}$ ahead. | Press *Set up*: case 3 appears. The car starts from rest and the cyclist is $16\,\text{m}$ ahead. |

## en/FY4/fy4-13/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 581 | The initial state selects a cart and a hanging mass of $0.50\,\text{kg}$ and weight $4.9\,\text{N}$. | Press *Set up*: a cart and a hanging body appear. The hanging body has a mass of $0.50\,\text{kg}$ and weight $4.9\,\text{N}$. |
| 582 | The initial state selects two hanging bodies, the mass $m_2$ of one of them is $0.50\,\text{kg}$. | Press *Set up*: two hanging bodies appear. The mass $m_2$ of one of them is $0.50\,\text{kg}$. |

## en/FY4/fy4-14/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 583 | The initial state chooses the belly-down position and a parachute that is not opened. | Press *Set up*: the jumper is in the belly-down position and the parachute is not opened. |
| 584 | The initial state chooses the mass $80\,\text{kg}$ and the belly-down position. | Press *Set up*: the mass is $80\,\text{kg}$ and the position is belly-down. |
| 585 | The initial state chooses the mass $80\,\text{kg}$ and a parachute that is not opened. | Press *Set up*: the mass is $80\,\text{kg}$ and the parachute is not opened. |

## en/FY4/fy4-17/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 586 | The initial state chooses water, a cube volume of $1.0\,\text{dm}^3$ and a rod that holds the cube completely under water. | Press *Set up*: the liquid is water, the volume of the cube is $1.0\,\text{dm}^3$ and a rod holds the cube completely under water. |
| 587 | The initial state chooses water, a volume of $1.0\,\text{dm}^3$ and release from the surface of the water. | Press *Set up*: the liquid is water, the volume of the cube is $1.0\,\text{dm}^3$ and the cube is released from the surface of the water. |
| 588 | The initial state chooses an aluminium cube, water and a rod. | Press *Set up*: an aluminium cube, water and the rod are selected. |
| 589 | The initial state chooses a steel cube and release from the surface of the water. | Press *Set up*: a steel cube is selected, and it is released from the surface of the water. |

## en/FY4/koe/figures.json

| # | Vanha | Uusi |
| --- | --- | --- |

## fi-easy/FY4/fy4-6/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 590 | Alkutila valitsee puu puulla -pinnat ja massan $2{,}0\,\text{kg}$. | Paina *Alkutila*: pintapari on puu puulla ja massa on $2{,}0\,\text{kg}$. |
| 591 | Alkutila valitsee puu puulla -pinnat ja kulman $35^\circ$, jolla laatikko liukuu. | Paina *Alkutila*: pintapari on puu puulla ja kulma on $35^\circ$. Tällä kulmalla laatikko liukuu. |

## fi-easy/FY4/fy4-7/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 592 | Alkutila asettaa massaksi $m = 1{,}0\,\text{kg}$ ja valitsee loivan rampin ilman kitkaa. | Paina *Alkutila*: massa on $m = 1{,}0\,\text{kg}$. Ramppi on loiva, eikä siinä ole kitkaa. |
| 593 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja kitkattoman rampin. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$ ja $m = 1{,}0\,\text{kg}$. Rampissa ei ole kitkaa. |
| 594 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja loivan rampin. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$ ja $m = 1{,}0\,\text{kg}$. Ramppi on loiva. |
| 595 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$ ja loivan rampin ilman kitkaa. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$. Ramppi on loiva, eikä siinä ole kitkaa. |

## fi-easy/FY4/fy4-8/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 596 | Mihin auton liike-energia siirtyy tai miksi se muuttuu? | Mihin auton liike-energia siirtyy tai millaiseksi energiaksi se muuttuu? |

## fi-easy/FY4/fy4-8/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 597 | **Kysytty:** a) auton liike-energia $E_\text{k}$ kolmella nopeudella; b) perustelu aineiston väitteelle ja liike-energioiden suhde; c) mihin auton liike-energia siirtyy tai miksi se muuttuu; d) ihmisen pysähtymismatka $s$ yksikössä $\text{m}$; e) miksi liike-energia ei yksin kerro henkilövahinkoja eli ihmisten vammoja | **Kysytty:** a) auton liike-energia $E_\text{k}$ kolmella nopeudella; b) perustelu aineiston väitteelle ja liike-energioiden suhde; c) mihin auton liike-energia siirtyy tai millaiseksi energiaksi se muuttuu; d) ihmisen pysähtymismatka $s$ yksikössä $\text{m}$; e) miksi liike-energia ei yksin kerro henkilövahinkoja eli ihmisten vammoja |

## fi-easy/FY4/fy4-8/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 598 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$ ja kaarevan radan ilman vastusvoimaa. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$ ja rata on kaareva. Vastusvoimaa ei ole. |
| 599 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$, massan $400\,\text{kg}$ ja kaarevan radan. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$, massa on $400\,\text{kg}$ ja rata on kaareva. |
| 600 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$, massan $400\,\text{kg}$ ja vastusvoiman $0\,\text{N}$. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$, massa on $400\,\text{kg}$ ja vastusvoima on $0\,\text{N}$. |

## fi-easy/FY4/fy4-10/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 601 | Alkutila valitsee tarranauhat. | Paina *Alkutila*: tarranauhat on valittu. |
| 602 | Alkutila valitsee jousipuskurin. | Paina *Alkutila*: jousipuskuri on valittu. |
| 603 | Alkutila valitsee räjähdyksen. | Paina *Alkutila*: räjähdys on valittu. |

## fi-easy/FY4/fy4-12/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 604 | Alkutila valitsee tapauksen 1, jossa kappaleet liikkuvat toisiaan kohti. | Paina *Alkutila*: näet tapauksen 1. Siinä kappaleet liikkuvat toisiaan kohti. |
| 605 | Alkutila valitsee tapauksen 3. | Paina *Alkutila*: näet tapauksen 3. |

## fi-easy/FY4/fy4-13/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 606 | Alkutila valitsee kärryn ja riippuvan punnuksen. | Paina *Alkutila*: näet kärryn ja riippuvan punnuksen. |
| 607 | Alkutila valitsee kaksi riippuvaa kappaletta. | Paina *Alkutila*: näet kaksi riippuvaa kappaletta. |

## fi-easy/FY4/koe/figures.json

| # | Vanha | Uusi |
| --- | --- | --- |

## lessons/FY4/koe/figures.py

| # | Vanha | Uusi |
| --- | --- | --- |
| 608 | Ruudukko on millisekunnin ja " "sadan metrin sekunnin neliössä välein.") | Ruudukon viivat ovat yhden " "millisekunnin ja sadan metrin sekunnin neliössä välein.") |
