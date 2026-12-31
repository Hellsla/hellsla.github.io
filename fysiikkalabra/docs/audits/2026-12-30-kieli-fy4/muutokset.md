# FY4: kaikki tehdyt muutokset, vanha → uusi (työjono 121.8, vaihe 2)

Tehty tiedostoista ohjelmalla (`git diff`), joten luettelo on täydellinen: 757 riviä, 130 tiedostoa. Kaavat ovat LaTeX-muodossa kuten tiedostossa.

## fi/FY4/fy4-1/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 1 | Juoksija kulkee tasaisella nopeudella suoraa rataa pitkin $120\,\text{m}$:n matkan $15\,\text{s}$:ssa liikkeen suuntaan, joka on valittu positiiviseksi. | Juoksija kulkee tasaisella nopeudella suoraa rataa pitkin $120\,\text{m}$:n matkan $15\,\text{s}$:ssa. Liikkeen suunta on valittu positiiviseksi. |
| 2 | Kärry liikkuu tasaisella $3{,}5\,\text{m/s}$:n nopeudella positiiviseen suuntaan $12\,\text{s}$ ajan. | Kärry liikkuu tasaisella $3{,}5\,\text{m/s}$:n nopeudella positiiviseen suuntaan $12\,\text{s}$:n ajan. |
| 3 | Oppilas laskee kärryn nopeuden $(t, x)$-kuvaajan suoralta, jonka pisteet ovat $(2{,}0\,\text{s};\, 5{,}0\,\text{m})$ ja $(6{,}0\,\text{s};\, 13\,\text{m})$. Oppilaan ratkaisu: $v = \dfrac{13\,\text{m}}{6{,}0\,\text{s}} = 2{,}2\,\text{m/s}$. Mikä virhe oppilaan ratkaisussa on? | Opiskelija laskee kärryn nopeuden $(t, x)$-kuvaajan suoralta, jonka pisteet ovat $(2{,}0\,\text{s};\, 5{,}0\,\text{m})$ ja $(6{,}0\,\text{s};\, 13\,\text{m})$. Opiskelijan ratkaisu: $v = \dfrac{13\,\text{m}}{6{,}0\,\text{s}} = 2{,}2\,\text{m/s}$. Mikä virhe opiskelijan ratkaisussa on? |
| 4 | Kuinka monta minuuttia hänellä kestää $1{,}2\,\text{km}$:n matka? | Kuinka monta minuuttia häneltä kuluu $1{,}2\,\text{km}$:n matkaan? |
| 5 | Piirrä robotin $(t, x)$-kuvaaja ja sen perusteella $(t, v)$-kuvaaja kuvaamalla jokaisen aikavälin nopeus. | Piirrä robotin $(t, x)$-kuvaaja. Määritä siitä nopeus jokaisella aikavälillä ja piirrä $(t, v)$-kuvaaja. |
| 6 | Vauhdissa lasketaan koko kuljettu matka, myös takaisin päin. | Keskivauhtia varten lasketaan koko kuljettu matka, myös paluumatka. |
| 7 | Pyöräilijä ajaa suoraa tietä itään $6{,}0\,\text{km}$ ajassa $20\,\text{min}$ ja kääntyy sitten heti takaisin ajaen saman $6{,}0\,\text{km}$:n matkan länteen ajassa $30\,\text{min}$. | Pyöräilijä ajaa suoraa tietä itään $6{,}0\,\text{km}$ ajassa $20\,\text{min}$, kääntyy sitten heti ja ajaa saman $6{,}0\,\text{km}$:n matkan takaisin länteen ajassa $30\,\text{min}$. |

## fi/FY4/fy4-1/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 8 | **Vastaus:** $8{,}0\,\text{m/s}$, kaksi merkitsevää numeroa kuten ajassa $15\,\text{s}$ (matka $120\,\text{m}$ ei rajoita tarkemmin). | **Vastaus:** $8{,}0\,\text{m/s}$, kaksi merkitsevää numeroa kuten ajassa $15\,\text{s}$ (matka $120\,\text{m}$ ei rajoita tarkkuutta). |
| 9 | **Vastaus:** $2{,}0\,\text{m/s}$, kaksi merkitsevää numeroa, koska paikka $24\,\text{m}$ on annettu metrin tarkkuudella ($4{,}0\,\text{m}$ desimetrin), joten erotus $20\,\text{m}$ on kahden numeron luku; aika $10\,\text{s}$ on myös kahdella numerolla. | **Vastaus:** $2{,}0\,\text{m/s}$, kaksi merkitsevää numeroa, koska paikka $24\,\text{m}$ on annettu metrin tarkkuudella ($4{,}0\,\text{m}$ desimetrin), joten erotus $20\,\text{m}$ on kahden numeron luku; aika $10\,\text{s}$ on myös annettu kahdella merkitsevällä numerolla. |
| 10 | **Vastaus:** $45\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $1{,}5\,\text{m/s}$ ja aika $20\,\text{s}$ ovat kahdella numerolla ja summa $15\,\text{m} + 30\,\text{m}$ on metrin tarkkuudella. | **Vastaus:** $45\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $1{,}5\,\text{m/s}$ ja aika $20\,\text{s}$ on annettu kahdella merkitsevällä numerolla ja summa $15\,\text{m} + 30\,\text{m}$ on metrin tarkkuudella. |
| 11 | **Vastaus:** $300\,\text{m}$ eli $3{,}0 \cdot 10^2\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $90\,\text{km/h}$ ja aika $12\,\text{s}$ ovat kahdella numerolla; muunnoskerroin $3{,}6$ on tarkka eikä rajoita. | **Vastaus:** $300\,\text{m}$ eli $3{,}0 \cdot 10^2\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $90\,\text{km/h}$ ja aika $12\,\text{s}$ on annettu kahdella merkitsevällä numerolla; muunnoskerroin $3{,}6$ on tarkka eikä rajoita. |
| 12 | **Periaate:** Nopeus on vakio, joten matka kuluu aina samalla vauhdilla. | **Periaate:** Nopeus on vakio, joten juoksija etenee koko ajan samalla vauhdilla. |
| 13 | **Järkevyys:** Nopeus $4{,}0\,\text{m/s}$ on $14{,}4\,\text{km/h}$, jolloin kilometri kuluu noin $4{,}2\,\text{min}$:ssa, joten $1{,}2\,\text{km}$ vie noin $1{,}2 \cdot 4{,}2\,\text{min} \approx 5\,\text{min}$, ja $5{,}0\,\text{min}$ sopii. | **Järkevyys:** Nopeus $4{,}0\,\text{m/s}$ on $14{,}4\,\text{km/h}$, jolloin kilometriin kuluu noin $4{,}2\,\text{min}$, joten $1{,}2\,\text{km}$ vie noin $1{,}2 \cdot 4{,}2\,\text{min} \approx 5\,\text{min}$, ja $5{,}0\,\text{min}$ sopii. |
| 14 | Keskinopeus olisi eri asia, koska se käyttäisi siirtymää, jossa suunta vaikuttaa. | Keskinopeus on eri asia, koska se lasketaan siirtymästä, johon suunta vaikuttaa. |
| 15 | **Vastaus:** $4{,}0\,\text{m/s}$, kaksi merkitsevää numeroa, koska ajat $20\,\text{min}$ ja $30\,\text{min}$ (summa $50\,\text{min}$) ovat kahdella numerolla; matkat $6{,}0\,\text{km}$ ovat myös kahdella, ja niiden summa $12{,}0\,\text{km}$ rajoittaa vähemmän. | **Vastaus:** $4{,}0\,\text{m/s}$, kaksi merkitsevää numeroa, koska ajat $20\,\text{min}$ ja $30\,\text{min}$ (summa $50\,\text{min}$) on annettu kahdella merkitsevällä numerolla; matkat $6{,}0\,\text{km}$ on myös annettu kahdella merkitsevällä numerolla, ja niiden summa $12{,}0\,\text{km}$ rajoittaa vähemmän. |
| 16 | **Vastaus:** $50\,\text{m}$ eli $5{,}0 \cdot 10^1\,\text{m}$, kaksi merkitsevää numeroa, koska nopeudet $1{,}5\,\text{m/s}$ ja $-1{,}2\,\text{m/s}$ ovat kahdella numerolla ja niiden erotus $2{,}7\,\text{m/s}$ myös. | **Vastaus:** $50\,\text{m}$ eli $5{,}0 \cdot 10^1\,\text{m}$, kaksi merkitsevää numeroa, koska nopeudet $1{,}5\,\text{m/s}$ ja $-1{,}2\,\text{m/s}$ on annettu kahdella merkitsevällä numerolla ja niiden erotus $2{,}7\,\text{m/s}$ myös. |
| 17 | Etumerkki on positiivinen, koska robotti on lopussa suuremmassa $x$:ssä kuin alussa. | Etumerkki on positiivinen, koska robotin paikkakoordinaatti $x$ on lopussa suurempi kuin alussa. |
| 18 | **Kysytty:** mikä virhe oppilaan nopeuden laskussa on. | **Kysytty:** mikä virhe opiskelijan nopeuden laskussa on. |
| 19 | **Mallivastaus:** Oppilas jakoi toisen pisteen paikan $13\,\text{m}$ sen ajalla $6{,}0\,\text{s}$ eikä laskenut erotuksia. | **Mallivastaus:** Opiskelija jakoi toisen pisteen paikan $13\,\text{m}$ sen ajalla $6{,}0\,\text{s}$ eikä laskenut erotuksia. |
| 20 | Oppilaan tapa toimisi vain, jos suora lähtisi origosta hetkellä nolla, mutta tässä alkupiste on $(2{,}0\,\text{s};\, 5{,}0\,\text{m})$. | Opiskelijan tapa toimisi vain, jos suora lähtisi origosta hetkellä nolla, mutta tässä alkupiste on $(2{,}0\,\text{s};\, 5{,}0\,\text{m})$. |
| 21 | Kärryn B nopeus on suurempi vauhdiltaan ($1{,}8\,\text{m/s} > 1{,}5\,\text{m/s}$), mutta se kulkee A:ta kohti negatiiviseen suuntaan. | Kärryn B vauhti on suurempi ($1{,}8\,\text{m/s} > 1{,}5\,\text{m/s}$), mutta se kulkee A:ta kohti negatiiviseen suuntaan. |
| 22 | **Vastaus:** $5{,}8\,\text{s}$, kaksi merkitsevää numeroa, koska nopeudet $1{,}5\,\text{m/s}$ ja $1{,}8\,\text{m/s}$ ovat kahdella numerolla. | **Vastaus:** $5{,}8\,\text{s}$, kaksi merkitsevää numeroa, koska nopeudet $1{,}5\,\text{m/s}$ ja $1{,}8\,\text{m/s}$ on annettu kahdella merkitsevällä numerolla. |
| 23 | Kärry on todellisessa paikassa $6{,}0\,\text{m}$ noin $7{,}0\,\text{s}$ kuluttua. | Kärry on todellisessa paikassa $6{,}0\,\text{m}$ noin $7{,}0\,\text{s}$:n kuluttua. |
| 24 | **Periaate:** Rekan liike on tasaista, joten sen $(t, x)$-pisteet sovitetaan suoralla, jonka kulmakerroin on nopeus ja leikkauskohta alkupaikka. Poliisiauton paikka on tasaisen liikkeen yhtälö, jossa aika lasketaan sen ohitushetkestä. | **Periaate:** Rekan liike on tasaista, joten sen $(t, x)$-pisteisiin sovitetaan suora, jonka kulmakerroin on nopeus ja leikkauskohta alkupaikka. Poliisiauton paikka saadaan tasaisen liikkeen yhtälöstä, jossa aika lasketaan ohitushetkestä. |
| 25 | auto liikkuu $4{,}0\,\text{s}$ ajan $1{,}0\,\text{m}$ sekunnissa negatiiviseen suuntaan, joten se siirtyy $4{,}0\,\text{m}$ alkupaikasta kohti origoa. | auto liikkuu $4{,}0\,\text{s}$:n ajan $1{,}0\,\text{m}$ sekunnissa negatiiviseen suuntaan, joten se siirtyy $4{,}0\,\text{m}$ alkupaikasta kohti origoa. |
| 26 | Siirtymä ei käy: se laskisi paluun miinusmerkillä vähennyksenä. | Siirtymä ei käy, koska siinä paluumatka pienentäisi tulosta. |
| 27 | **Järkevyys:** Välimatka kasvaa ristiin menon jälkeen nopeuksien erotuksella $$\begin{aligned} &2{,}0\,\text{m/s} - (-2{,}0\,\text{m/s}) \\ &= 4{,}0\,\text{m/s} \end{aligned}$$. | **Järkevyys:** Välimatka kasvaa kohtaamisen jälkeen nopeudella, joka on nopeuksien erotus eli $$\begin{aligned} &2{,}0\,\text{m/s} - (-2{,}0\,\text{m/s}) \\ &= 4{,}0\,\text{m/s} \end{aligned}$$. |

## fi/FY4/fy4-1/exit-ticket.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 28 | Jyrkemmin nouseva suora kuuluu suuremmalle nopeudelle positiiviseen suuntaan. | Jyrkemmin nouseva suora tarkoittaa suurempaa nopeutta positiiviseen suuntaan. |

## fi/FY4/fy4-1/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 29 | Mallin arvoissa kumpikin kärry siirtyy saman matkan $10\,\text{s}$ aikana: $20\,\text{m}$. | Mallin arvoissa kumpikin kärry siirtyy saman matkan $10\,\text{s}$:n aikana: $20\,\text{m}$. |
| 30 | Alkutila valitsee tapauksen 1, jossa kärryt A ja B lähtevät samasta kohdasta. | Paina *Alkutila*: näkyviin tulee tapaus 1, jossa kärryt A ja B lähtevät samasta kohdasta. |
| 31 | esimerkiksi $t = 4{,}0\,\text{s}$ hetkellä B on paikassa $16\,\text{m}$, ja $\dfrac{16\,\text{m}}{4{,}0\,\text{s}} = 4{,}0\,\text{m/s}$. | esimerkiksi hetkellä $t = 4{,}0\,\text{s}$ B on paikassa $16\,\text{m}$, ja $\dfrac{16\,\text{m}}{4{,}0\,\text{s}} = 4{,}0\,\text{m/s}$. |
| 32 | Alkutila valitsee tapauksen 2, jossa kärry C lähtee A:n edestä positiiviseen suuntaan katsottuna. | Paina *Alkutila*: näkyviin tulee tapaus 2, jossa kärry C lähtee positiiviseen suuntaan katsottuna A:n edestä. |
| 33 | Kärryjen nopeudet ovat $20\,\text{m/s}$ ja $0$, koska C lähtee $20\,\text{m}$:n päässä origosta. | Kärryjen nopeudet ovat $20\,\text{m/s}$ ja $0$, koska C lähtee $20\,\text{m}$:n päästä origosta. |
| 34 | Alkutila valitsee tapauksen 3, jossa kärry D ajaa kohti origoa. | Paina *Alkutila*: näkyviin tulee tapaus 3, jossa kärry D ajaa kohti origoa. |
| 35 | Lue D:n paikat kahdelta riviltä ja laske paikan muutos loppupaikka miinus alkupaikka. | Lue D:n paikat kahdelta riviltä ja laske paikan muutos eli loppupaikka miinus alkupaikka. |
| 36 | Virhe syntyy, koska nopeus on siirtymä jaettuna ajalla, ei loppupaikka jaettuna ajalla. | Nopeus on kuitenkin siirtymä jaettuna ajalla, ei loppupaikka jaettuna ajalla. |
| 37 | Niiden kummankin virhe vaikuttaa suhteellisesti paljon, koska väli on lyhyt. Valitse suoralta pisteet kaukaa toisistaan, niin virheet pienenevät. | Kummankin pisteen virhe vaikuttaa tulokseen paljon, koska pisteiden väli on lyhyt. Valitse suoralta kaksi kaukana toisistaan olevaa pistettä, niin virheiden vaikutus pienenee. |
| 38 | **Sijoitus:** $v = \dfrac{19\,\text{m} - 4{,}1\,\text{m}}{10\,\text{s} - 0\,\text{s}} = \dfrac{14{,}9\,\text{m}}{10\,\text{s}} \approx 1{,}5\,\text{m/s}$ ¶  ¶ **Vastaus:** $1{,}5\,\text{m/s}$, kaksi merkitsevää numeroa, koska kuvaajasta luettu paikka $19\,\text{m}$ on tarkka vain noin metrin, jolloin $\Delta x \approx 15\,\text{m}$ on kahden numeron luku. | **Sijoitus:** $v = \dfrac{19\,\text{m} - 4{,}1\,\text{m}}{10\,\text{s} - 0\,\text{s}} = \dfrac{14{,}9\,\text{m}}{10\,\text{s}} \approx 1{,}5\,\text{m/s}$ ¶  ¶ **Vastaus:** $1{,}5\,\text{m/s}$, kaksi merkitsevää numeroa, koska paikka $19\,\text{m}$ on luettu kuvaajasta vain noin metrin tarkkuudella, jolloin $\Delta x \approx 15\,\text{m}$ on kahden numeron luku. |
| 39 | Suoran paikan yhtälö on noin $x = 4{,}1\,\text{m} + 1{,}5\,\text{m/s} \cdot t$, ja hetkellä $t = 10\,\text{s}$ se antaa $19{,}1\,\text{m}$, mikä vastaa luettua arvoa $19\,\text{m}$. | Suoran yhtälö on noin $x = 4{,}1\,\text{m} + 1{,}5\,\text{m/s} \cdot t$, ja hetkellä $t = 10\,\text{s}$ se antaa $19{,}1\,\text{m}$, mikä vastaa luettua arvoa $19\,\text{m}$. |
| 40 | Sen jälkeen paikka myöhemmin on paikka yhdellä hetkellä plus nopeus kertaa kuluva aika: $x = x_2 + v\,\Delta t$. | Laske sitten myöhempi paikka lisäämällä tunnettuun paikkaan nopeuden ja kuluneen ajan tulo: $x = x_2 + v\,\Delta t$. |
| 41 | Lisäsit paikkaan $24\,\text{m}$ koko ajan $10{,}0\,\text{s}$ vaikutuksen. | Lisäsit paikkaan $24\,\text{m}$ siirtymän, jonka laskit koko $10{,}0\,\text{s}$:n ajalta. |
| 42 | Kysyttiin paikkaa hetkellä $10{,}0\,\text{s}$, joten nopeudella pitää vielä laskea, kuinka paljon paikka muuttuu. | Kysyttiin paikkaa hetkellä $10{,}0\,\text{s}$, joten nopeuden avulla pitää vielä laskea, kuinka paljon paikka muuttuu. |
| 43 | **Sijoitus:** $x = -12\,\text{m} + 2{,}5\,\text{m/s} \cdot 10\,\text{s} = -12\,\text{m} + 25\,\text{m} = 13\,\text{m}$ ¶  ¶ **Vastaus:** $13\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $2{,}5\,\text{m/s}$ ja aika $10\,\text{s}$ ovat kahdella numerolla ja summa $-12\,\text{m} + 25\,\text{m}$ on metrin tarkkuudella. | **Sijoitus:** $x = -12\,\text{m} + 2{,}5\,\text{m/s} \cdot 10\,\text{s} = -12\,\text{m} + 25\,\text{m} = 13\,\text{m}$ ¶  ¶ **Vastaus:** $13\,\text{m}$, kaksi merkitsevää numeroa, koska nopeus $2{,}5\,\text{m/s}$ ja aika $10\,\text{s}$ on annettu kahdella merkitsevällä numerolla ja summa $-12\,\text{m} + 25\,\text{m}$ on metrin tarkkuudella. |
| 44 | Sanon, että siirtymä on paikan muutos loppupaikka miinus alkupaikka, ja se on nolla, kun loppupaikka on sama kuin alkupaikka. Sanon, että matka on reitin pituus eikä riipu suunnasta. Sanon, että nopeus on kuvaajan kulmakerroin $\dfrac{\Delta x}{\Delta t}$: jyrkkyys kertoo suuruuden ja nousu tai lasku suunnan. Käytän käsitteitä paikka, siirtymä ja nopeus oikein. | Sanoin, että siirtymä on paikan muutos eli loppupaikka miinus alkupaikka, ja se on nolla, kun loppupaikka on sama kuin alkupaikka. Sanoin, että matka on reitin pituus eikä riipu suunnasta. Sanoin, että nopeus on kuvaajan kulmakerroin $\dfrac{\Delta x}{\Delta t}$: jyrkkyys kertoo suuruuden ja nousu tai lasku suunnan. Käytin käsitteitä paikka, siirtymä ja nopeus oikein. |

## fi/FY4/fy4-1/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 45 | Pyydä oppilaita sanomaan omin sanoin, miten siirtymä eroaa matkasta. | Pyydä opiskelijoita sanomaan omin sanoin, miten siirtymä eroaa matkasta. |

## fi/FY4/fy4-1/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 46 | > **Miksi** pyöräilijän kuljettu matka voi olla neljä kilometriä, vaikka hänen siirtymänsä on nolla? | > **Miksi** pyöräilijän kulkema matka voi olla neljä kilometriä, vaikka hänen siirtymänsä on nolla? |
| 47 | Mitä suurempi kulmakertoimen itseisarvo on, sitä suurempi on kappaleen vauhti, ja kulmakertoimen etumerkki kertoo liikkeen suunnan: nouseva suora tarkoittaa liikettä positiiviseen suuntaan, laskeva suora liikettä negatiiviseen suuntaan ja vaakasuora suora paikallaan oloa. | Mitä suurempi kulmakertoimen itseisarvo on, sitä suurempi on kappaleen vauhti, ja kulmakertoimen etumerkki kertoo liikkeen suunnan: nouseva suora tarkoittaa liikettä positiiviseen suuntaan, laskeva suora liikettä negatiiviseen suuntaan ja vaakasuora suora paikallaanoloa. |

## fi/FY4/fy4-2/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 48 | Mikä on pyöräilijän nopeus $3{,}0\,\text{s}$ jarrutuksen alkamisen jälkeen? | Mikä on pyöräilijän nopeus $3{,}0\,\text{s}$:n kuluttua jarrutuksen alkamisesta? |
| 49 | Oppilas ratkaisee tehtävän: kivi pudotetaan levosta kaivoon ja se putoaa pohjaan $2{,}0\,\text{s}$:ssa. | Opiskelija ratkaisee tehtävän: kivi pudotetaan levosta kaivoon ja se putoaa pohjaan $2{,}0\,\text{s}$:ssa. |
| 50 | Oppilaan ratkaisu: nopeus hetkellä $2{,}0\,\text{s}$ on $$\begin{aligned} &v = g\,t \\ &= 9{,}81\,\text{m/s}^2 \cdot 2{,}0\,\text{s} \\ &\approx 19{,}6\,\text{m/s} \end{aligned}$$ ¶  ¶ Syvyys on $s = v\,t = 19{,}6\,\text{m/s} \cdot 2{,}0\,\text{s} \approx 39\,\text{m}$. Mikä oppilaan ratkaisussa on virheellistä? | Opiskelijan ratkaisu: nopeus hetkellä $2{,}0\,\text{s}$ on $$\begin{aligned} &v = g\,t \\ &= 9{,}81\,\text{m/s}^2 \cdot 2{,}0\,\text{s} \\ &\approx 19{,}6\,\text{m/s} \end{aligned}$$ ¶  ¶ Syvyys on $s = v\,t = 19{,}6\,\text{m/s} \cdot 2{,}0\,\text{s} \approx 39\,\text{m}$. Mikä opiskelijan ratkaisussa on virheellistä? |
| 51 | Paikka ei kasva suoraan ajan mukana, joten $(t,x)$-kuvaajaan ei voi sovittaa suoraa. | Paikka ei muutu tasaisesti ajan mukana, joten $(t,x)$-kuvaajaan ei voi sovittaa suoraa. |
| 52 | Oppilas haluaa tutkia, onko kärryn kiihtyvyys koko matkan ajan vakio. | Opiskelija haluaa tutkia, onko kärryn kiihtyvyys koko matkan ajan vakio. |
| 53 | Videoanalyysi antaa kärryn paikan jokaisesta kuvasta, esimerkiksi kolmenkymmenen kerran sekunnissa. | Videoanalyysi antaa kärryn paikan jokaisesta kuvasta, esimerkiksi kolmekymmentä kertaa sekunnissa. |
| 54 | Valoporteilla, koska portit mittaavat nopeuden suoraan ja nopeudesta kiihtyvyys on aina vakio. | Valoporteilla, koska portit mittaavat nopeuden suoraan ja nopeudesta laskettu kiihtyvyys on aina vakio. |
| 55 | Alkunopeus on sama, mutta märällä tiellä nopeus pienenee $2{,}0\,\text{m/s}$ sekunnissa eikä $4{,}0\,\text{m/s}$, joten pysähtyminen kestää kaksi kertaa kauemmin. | Alkunopeus on sama, mutta märällä tiellä nopeus pienenee $2{,}0\,\text{m/s}$ sekunnissa eikä $4{,}0\,\text{m/s}$, joten pysähtyminen kestää kaksi kertaa niin kauan. |
| 56 | Ylös radalla on positiivinen suunta, ja kitka on pieni. | Positiivinen suunta on rataa pitkin ylöspäin, ja kitka on pieni. |

## fi/FY4/fy4-2/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 57 | **Järkevyys:** Jos juna kulkisi koko ajan $95\,\text{s}$ nopeudella $15{,}0\,\text{m/s}$, matka olisi $1425\,\text{m}$; kiihdytys ja jarrutus vievät tästä puolet omista osuuksistaan, $150\,\text{m} + 112{,}5\,\text{m}$, joten $$\begin{aligned} &1425\,\text{m} - 262{,}5\,\text{m} \\ &= 1162{,}5\,\text{m} \end{aligned}$$. | **Järkevyys:** Jos juna kulkisi koko $95\,\text{s}$:n ajan nopeudella $15{,}0\,\text{m/s}$, matka olisi $1425\,\text{m}$. Kiihdytyksen ja jarrutuksen aikana juna kulkee vain puolet siitä, mitä se kulkisi tällä nopeudella, joten matkasta puuttuu $150\,\text{m} + 112{,}5\,\text{m}$, ja matka on $$\begin{aligned} &1425\,\text{m} - 262{,}5\,\text{m} \\ &= 1162{,}5\,\text{m} \end{aligned}$$. |
| 58 | Laskeutumista on kulunut $0{,}18\,\text{s}$, ja $$9{,}72\,\text{m/s}^2 \cdot 0{,}18\,\text{s} \approx 1{,}8\,\text{m/s}$$. | Laskeutuminen on kestänyt $0{,}18\,\text{s}$, ja $$9{,}72\,\text{m/s}^2 \cdot 0{,}18\,\text{s} \approx 1{,}8\,\text{m/s}$$. |
| 59 | **Kysytty:** mikä oppilaan ratkaisussa on virheellistä. | **Kysytty:** mikä opiskelijan ratkaisussa on virheellistä. |
| 60 | Oikea matka saadaan keskinopeudesta: $\tfrac{1}{2} \cdot 19{,}6\,\text{m/s} \cdot 2{,}0\,\text{s} \approx 20\,\text{m}$, mikä on puolet oppilaan tuloksesta. | Oikea matka saadaan keskinopeudesta: $\tfrac{1}{2} \cdot 19{,}6\,\text{m/s} \cdot 2{,}0\,\text{s} \approx 20\,\text{m}$, mikä on puolet opiskelijan tuloksesta. |
| 61 | Tulos on alle loppunopeudella $27{,}8\,\text{m/s}$ koko ajan kuljettavan $222\,\text{m}$, kuten pitääkin, ja kiihtyvyys $5\,\text{m/s}^2$ vastaa noin puolta $g$:stä, mikä on tavallinen auton alkukiihtyvyys. | Tulos on pienempi kuin $222\,\text{m}$, jonka auto kulkisi, jos sen nopeus olisi koko ajan $27{,}8\,\text{m/s}$, kuten pitääkin, ja kiihtyvyys $5\,\text{m/s}^2$ vastaa noin puolta $g$:stä, mikä on tavallinen auton alkukiihtyvyys. |
| 62 | Sen jälkeen se palaa alas, koska kiihtyvyys osoittaa edelleen alas radalla. | Sen jälkeen se palaa alas, koska kiihtyvyys osoittaa edelleen rataa pitkin alas. |
| 63 | c) $(t,a)$-kuvaaja on vaakasuora suora arvossa $a \approx -0{,}81\,\text{m/s}^2$ koko aikavälin ajan, koska kiihtyvyys on vakio ja osoittaa alas radalla myös käännöshetkellä. $(t,x)$-kuvaaja on alaspäin aukeava paraabeli, joka lähtee origosta, nousee aluksi jyrkästi ja loivenee, saa huippunsa $x \approx 3{,}6\,\text{m}$ hetkellä $t \approx 3{,}0\,\text{s}$ (tangentti vaakasuora, koska $v = 0$) ja laskee sen jälkeen; kärry palaa lähtöpisteeseen hetkellä $2\,t_k \approx 6{,}0\,\text{s}$, joten lähdön jälkeen kuvaaja on positiivinen aineiston loppuun eli hetkeen $4{,}0\,\text{s}$ asti. | c) $(t,a)$-kuvaaja on vaakasuora suora arvossa $a \approx -0{,}81\,\text{m/s}^2$ koko aikavälin ajan, koska kiihtyvyys on vakio ja osoittaa rataa pitkin alas myös käännöshetkellä. $(t,x)$-kuvaaja on alaspäin aukeava paraabeli, joka lähtee origosta ja nousee aluksi jyrkästi, sitten loivemmin. Sen huippu $x \approx 3{,}6\,\text{m}$ on hetkellä $t \approx 3{,}0\,\text{s}$, jolloin tangentti on vaakasuora, koska $v = 0$. Sen jälkeen kuvaaja laskee. Kärry palaa lähtöpisteeseen hetkellä $2\,t_k \approx 6{,}0\,\text{s}$, joten lähdön jälkeen kuvaaja on positiivinen aineiston loppuun eli hetkeen $4{,}0\,\text{s}$ asti. |
| 64 | Puolet pienempi kiihtyvyys kaksinkertaistaa jarrutusajan, ja kun kolmion korkeus $v_0$ pysyy samana, myös pinta-ala kaksinkertaistuu. | Kun kiihtyvyys puolittuu, jarrutusaika kaksinkertaistuu, ja kun kolmion korkeus $v_0$ pysyy samana, myös pinta-ala kaksinkertaistuu. |
| 65 | Vastaus ”pysyy samana” unohtaa, että matka riippuu myös jarrutusajasta. Vastaus ”pienenee puoleen” lukee riippuvuuden väärin päin: pienempi kiihtyvyys pidentää pysähtymistä. Vastaus ”kasvaa 4-kertaiseksi” kasvattaa matkaa ajan neliössä mutta unohtaa, että kiihtyvyys puolittuu samalla. | Vastauksessa ”pysyy samana” on unohtunut, että matka riippuu myös jarrutusajasta. Vastauksessa ”pienenee puoleen” riippuvuus on luettu väärin päin: pienempi kiihtyvyys pidentää pysähtymisaikaa. Vastauksessa ”kasvaa 4-kertaiseksi” matkan on ajateltu kasvavan ajan neliössä, mutta on unohtunut, että kiihtyvyys puolittuu samalla. |
| 66 | **Kaava:** Valitaan alaspäin suunta positiiviseksi ja alkupaikka origoksi, jolloin $x_0 = 0$ ja $x = h$. | **Kaava:** Valitaan suunta alaspäin positiiviseksi ja alkupaikka origoksi, jolloin $x_0 = 0$ ja $x = h$. |
| 67 | Tulos annetaan silti kolmella, koska eri taulukoiden arvot poikkeavat toisistaan jo neljännessä numerossa, ja vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | Tulos annetaan silti kolmella, koska eri taulukoiden arvot poikkeavat toisistaan jo neljännessä numerossa, ja vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella. |
| 68 | Jupiterin putoamiskiihtyvyys on noin $2{,}53$-kertainen, ja aika on $\sqrt{2{,}53} \approx 1{,}59$ kertaa lyhyempi: $2{,}02\,\text{s} : 1{,}59 \approx 1{,}27\,\text{s}$. | Jupiterin putoamiskiihtyvyys on noin $2{,}53$-kertainen, joten aika saadaan jakamalla Maassa kuluva aika luvulla $\sqrt{2{,}53} \approx 1{,}59$: $2{,}02\,\text{s} : 1{,}59 \approx 1{,}27\,\text{s}$. |

## fi/FY4/fy4-2/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 69 | Vakio kiihtyvyys tarkoittaa, että nopeus kasvaa joka sekunti yhtä paljon, ei että matka pysyy samana. | Vakiokiihtyvyys tarkoittaa, että nopeus kasvaa joka sekunti yhtä paljon, ei että matka pysyy samana. |
| 70 | Kolme kertaa pidemmän matkan, koska kolmas sekunti on kolmas. | Kolme kertaa niin pitkän matkan, koska kyseessä on kolmas sekunti. |
| 71 | Viisi kertaa pidemmän matkan, koska keskinopeus on viisinkertainen. | Viisi kertaa niin pitkän matkan, koska keskinopeus on viisinkertainen. |
| 72 | Yhdeksän kertaa pidemmän matkan, koska matka kasvaa ajan neliössä. | Yhdeksän kertaa niin pitkän matkan, koska matka kasvaa ajan neliössä. |
| 73 | Sininen nuoli on nopeus ja oranssi kiihtyvyys, ja nuolen pituus kertoo suuruuden: nopeusnuolen mittakaava mukautuu liikkeen suurimpaan nopeuteen, joten pisin nuoli on aina tiellä näkyvissä, ja kiihtyvyysnuolella on oma kiinteä mittakaavansa. $(t,x)$-kuvaajan sininen katkoviiva on käyrän tangentti nykyhetkellä, ja $(t,v)$-kuvaajan varjostettu alue ulottuu hetkestä 0 nykyhetkeen; aika-akselin alapuolinen osa on tummempi. | Sininen nuoli on nopeus ja oranssi kiihtyvyys, ja nuolen pituus kertoo suuruuden. Nopeusnuolen mittakaava mukautuu liikkeen suurimpaan nopeuteen, joten pisinkin nuoli mahtuu näkyviin. Kiihtyvyysnuolella on oma kiinteä mittakaavansa. $(t,x)$-kuvaajan sininen katkoviiva on käyrän tangentti nykyhetkellä, ja $(t,v)$-kuvaajan varjostettu alue ulottuu hetkestä 0 nykyhetkeen; aika-akselin alapuolinen osa on tummempi. |
| 74 | Alkutila asettaa $v_0 = 0$ ja $a = 2{,}0\,\text{m/s}^2$ ja lukitsee ne. | Paina *Alkutila*: arvoiksi tulevat $v_0 = 0$ ja $a = 2{,}0\,\text{m/s}^2$, eikä niitä voi muuttaa tässä kokeessa. |
| 75 | Alkutila asettaa $v_0 = 6\,\text{m/s}$ ja $a = -2{,}0\,\text{m/s}^2$ ja lukitsee ne. | Paina *Alkutila*: arvoiksi tulevat $v_0 = 6\,\text{m/s}$ ja $a = -2{,}0\,\text{m/s}^2$, eikä niitä voi muuttaa tässä kokeessa. |
| 76 | Alkutila asettaa $v_0 = 0$ ja $a = 2{,}0\,\text{m/s}^2$ ja hetken $t = 3{,}0\,\text{s}$. $(t,x)$-kuvaajan sininen katkoviiva on käyrän tangentti kärryn nykyisessä pisteessä. | Paina *Alkutila*: arvoiksi tulevat $v_0 = 0$, $a = 2{,}0\,\text{m/s}^2$ ja $t = 3{,}0\,\text{s}$. $(t,x)$-kuvaajan sininen katkoviiva on käyrän tangentti kärryn nykyisessä pisteessä. |
| 77 | Laske kuvaajasta lukemillasi pisteillä tangentin kulmakerroin ja vastaa, mikä on kärryn hetkellinen nopeus tällä hetkellä. | Laske tangentin kulmakerroin kuvaajasta lukemiesi pisteiden avulla. Mikä on kärryn hetkellinen nopeus tällä hetkellä? |
| 78 | Kerron, että kiihtyvyys on nopeuden muutos sekunnissa ja että taulukoissa nopeus muuttui joka sekunti saman verran. Selitän pidemmät matkat sillä, että myöhemmän sekunnin aikana keskinopeus on suurempi, ja mainitsen matkat $1{,}0\,\text{m}$, $3{,}0\,\text{m}$ ja $5{,}0\,\text{m}$ tai niiden suhteen. Kerron, että kokeessa 2 kiihtyvyys oli $-2{,}0\,\text{m/s}^2$ myös silloin, kun nopeus oli nolla, ja kärry lähti sen jälkeen takaisin. Sanon, että luvut ovat simulaation mallin arvoja. | Kerroin, että kiihtyvyys on nopeuden muutos sekunnissa ja että taulukoissa nopeus muuttui joka sekunti saman verran. Selitin pidemmät matkat sillä, että myöhemmän sekunnin aikana keskinopeus on suurempi, ja mainitsin matkat $1{,}0\,\text{m}$, $3{,}0\,\text{m}$ ja $5{,}0\,\text{m}$ tai niiden suhteen. Kerroin, että kokeessa 2 kiihtyvyys oli $-2{,}0\,\text{m/s}^2$ myös silloin, kun nopeus oli nolla, ja kärry lähti sen jälkeen takaisin. Sanoin, että luvut ovat simulaation mallin arvoja. |
| 79 | Tässä nopeus kasvaa nollasta $12\,\text{m/s}$:iin, joten kertoimeksi kelpaa vain keskinopeus. | Tässä nopeus kasvaa nollasta $12\,\text{m/s}$:iin, joten laskussa on käytettävä keskinopeutta. |
| 80 | Noin $40\,\text{s}$:n lentoonlähtö ja kiihtyvyys noin $0{,}2\,g$ vastaavat matkustajakoneen kokemusta. | Noin $40\,\text{s}$:n lentoonlähtö ja noin $0{,}2\,g$:n kiihtyvyys ovat matkustajakoneelle tavallisia. |
| 81 | Sanon, että kiven kiihtyvyys on vakio $g = 9{,}81\,\text{m/s}^2$ alaspäin, joten nopeus kasvaa joka sekunti saman verran. Sanon, että myöhemmän sekunnin aikana kiven keskinopeus on suurempi, joten se kulkee samassa ajassa pidemmän matkan. Perustelen luvuilla, esimerkiksi ensimmäisen ja toisen sekunnin matkoilla tai $(t,v)$-kuvaajan pinta-aloilla. Mainitsen oletuksen, että ilmanvastus on pieni. | Sanoin, että kiven kiihtyvyys on vakio $g = 9{,}81\,\text{m/s}^2$ alaspäin, joten nopeus kasvaa joka sekunti saman verran. Sanoin, että myöhemmän sekunnin aikana kiven keskinopeus on suurempi, joten se kulkee samassa ajassa pidemmän matkan. Perustelin luvuilla, esimerkiksi ensimmäisen ja toisen sekunnin matkoilla tai $(t,v)$-kuvaajan pinta-aloilla. Mainitsin oletuksen, että ilmanvastus on pieni. |
| 82 | Matka on keskinopeus kertaa aika, joten kivi putoaa ensimmäisen sekunnin aikana $4{,}9\,\text{m}$ ja toisen aikana $14{,}7\,\text{m}$, kolme kertaa enemmän. $(t,v)$-kuvaajassa matkat ovat suoran alle jäävät pinta-alat, jotka kasvavat suhteessa $1 : 3 : 5 : 7$. | Matka on keskinopeus kertaa aika, joten kivi putoaa ensimmäisen sekunnin aikana $4{,}9\,\text{m}$ ja toisen aikana $14{,}7\,\text{m}$ eli kolme kertaa niin paljon. $(t,v)$-kuvaajassa matkat ovat suoran alle jäävät pinta-alat, jotka kasvavat suhteessa $1 : 3 : 5 : 7$. |

## fi/FY4/fy4-2/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 83 | Arvo on Maan pinnalla. Levosta peräkkäisten sekuntien matkat ovat $1 : 3 : 5$. | Arvo pätee Maan pinnalla. Levosta lähtevän kappaleen matkat peräkkäisinä sekunteina suhtautuvat toisiinsa kuin $1 : 3 : 5$. |

## fi/FY4/fy4-2/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 84 | Kiihtyvyys voi olla olemassa silloinkin, kun nopeus on hetken nolla. | Kiihtyvyys voi poiketa nollasta silloinkin, kun nopeus on hetken nolla. |
| 85 | Juuren alla $\text{m}^2/\text{s}^2$, joten juuri on yksikössä $\text{m/s}$ ja aika sekunteina. | Juuren alla olevan lausekkeen yksikkö on $\text{m}^2/\text{s}^2$, joten juuren yksikkö on $\text{m/s}$ ja aika saadaan sekunteina. |
| 86 | - Tasaisesti kiihtyvässä liikkeessä $(t,v)$-kuvaaja on suora, jonka kulmakerroin on kiihtyvyys ja jonka ja aika-akselin väliin jäävä etumerkillinen pinta-ala on siirtymä; aika-akselin alapuolinen osa ($v &lt; 0$) lasketaan negatiivisena. | - Tasaisesti kiihtyvässä liikkeessä $(t,v)$-kuvaaja on suora, ja sen kulmakerroin on kiihtyvyys. Suoran ja aika-akselin väliin jäävä etumerkillinen pinta-ala on siirtymä; aika-akselin alapuolinen osa ($v &lt; 0$) lasketaan negatiivisena. |

## fi/FY4/fy4-3/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 87 | Kumoavat voimat vaikuttavat samaan kappaleeseen. | Toisensa kumoavat voimat vaikuttavat samaan kappaleeseen. |
| 88 | Tukivoiman vastavoima on voima, jonka tukivoiman aiheuttaja saa osakseen kirjalta. | Tukivoiman vastavoima on voima, jolla kirja vaikuttaa tukivoiman aiheuttajaan. |
| 89 | Lapsi vetää kelkkaa köydellä vaakasuoraan ja kelkka liikkuu suoraan tasaisella nopeudella. | Lapsi vetää kelkkaa köydellä vaakasuoraan, ja kelkka liikkuu suoraan tasaisella nopeudella. |
| 90 | Oppilas vetää köyttä, jonka toinen pää on kiinni seinässä. Voima-anturi A on oppilaan päässä ja voima-anturi B seinän päässä. | Opiskelija vetää köyttä, jonka toinen pää on kiinni seinässä. Voima-anturi A on opiskelijan päässä ja voima-anturi B seinän päässä. |
| 91 | Oppilas perustelee: | Opiskelija perustelee: |
| 92 | Voimat ovat vastakkaiset ja yhtä suuret, joten ne kumoavat toisensa eikä nyrkin liike muutu." ¶  ¶ Mikä virhe oppilaan päättelyssä on? | Voimat ovat vastakkaiset ja yhtä suuret, joten ne kumoavat toisensa eikä nyrkin liike muutu." ¶  ¶ Mikä virhe opiskelijan päättelyssä on? |
| 93 | Tämä jakaa voimat massojen suhteessa, ikään kuin raskaampi auto työntäisi voimakkaammin. | Tässä voimat on jaettu massojen suhteessa, ikään kuin raskaampi auto työntäisi voimakkaammin. |
| 94 | Tämä olettaa, että vain liikkuva auto voi työntää. | Tässä on oletettu, että vain liikkuva auto voi työntää. |
| 95 | Lue molemmat hetket ja vähennä ne. | Lue molemmat hetket ja laske niiden erotus. |
| 96 | Vastaa suuruus kilonewtoneina ja kerro suunta sanoin; vain suuruus tarkistetaan. | Anna suuruus kilonewtoneina ja kerro suunta sanoin; vain suuruus tarkistetaan. |
| 97 | c) Oppilas sanoo: | c) Opiskelija sanoo: |
| 98 | Oppilas vetää kärryä vaakasuoralla pöydällä köydellä. Köyden päässä kädessä on voima-anturi, ja liikeanturi mittaa kärryn nopeuden. | Opiskelija vetää kärryä vaakasuoralla pöydällä köydellä. Köyden siinä päässä, josta opiskelija vetää, on voima-anturi, ja liikeanturi mittaa kärryn nopeuden. |

## fi/FY4/fy4-3/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 99 | Ylempi kirja ei kuitenkaan koske pöytää: pöytään kohdistuu sen painon suuruinen voima alemman kirjan kautta voimaparien ketjuna. | Ylempi kirja ei kuitenkaan koske pöytää: pöytään kohdistuu sen painon suuruinen voima alemman kirjan välityksellä. |
| 100 | **Periaate:** Köysi on levossa, joten ensimmäisen lain mukaan siihen vaikuttavien voimien summa on nolla: seinän voima köyteen on yhtä suuri kuin oppilaan voima köyteen. | **Periaate:** Köysi on levossa, joten ensimmäisen lain mukaan siihen vaikuttavien voimien summa on nolla: seinän voima köyteen on yhtä suuri kuin opiskelijan voima köyteen. |
| 101 | Oppilaan voima $\overline{F}_\text{A}$ köyden vasemmasta päästä vasemmalle ja seinän voima $\overline{F}_\text{S}$ oikeasta päästä oikealle, yhtä pitkinä. | Opiskelijan voima $\overline{F}_\text{A}$ köyden vasemmasta päästä vasemmalle ja seinän voima $\overline{F}_\text{S}$ oikeasta päästä oikealle, yhtä pitkinä. |
| 102 | **Kysytty:** mikä virhe oppilaan päättelyssä on. | **Kysytty:** mikä virhe opiskelijan päättelyssä on. |
| 103 | **Mallivastaus:** Oppilas ottaa huomioon kaksi voimaa, nyrkin voiman seinään ja seinän voiman nyrkkiin, mutta ne vaikuttavat eri kappaleisiin. | **Mallivastaus:** Opiskelija ottaa huomioon kaksi voimaa, nyrkin voiman seinään ja seinän voiman nyrkkiin, mutta ne vaikuttavat eri kappaleisiin. |
| 104 | **Järkevyys:** Tien voima $480\,\text{N}$ on yhtä suuri kuin kaikkien vastusten summa $$\begin{aligned} &410\,\text{N} + 40\,\text{N} + 30\,\text{N} \\ &= 480\,\text{N} \end{aligned}$$, joten koko järjestelmä liikkuu tasaisella nopeudella. | **Järkevyys:** Tien voima $480\,\text{N}$ on yhtä suuri kuin kaikkien vastusten summa $$\begin{aligned} &410\,\text{N} + 40\,\text{N} + 30\,\text{N} \\ &= 480\,\text{N} \end{aligned}$$, joten koko systeemi liikkuu tasaisella nopeudella. |
| 105 | Oppilasta ei vedä kärry vaan köysi. **Kuvaajan lukeminen:** Nopeus kasvaa hetkestä $t = 0$ alkaen arvosta $0$ arvoon $0{,}69\,\text{m/s}$ ja pysyy sitten hetkistä $t = 4{,}0\,\text{s}$ alkaen lähes samana, noin $0{,}70\,\text{m/s}$. Kokonaisvoima on nolla hetkistä $t = 4{,}0\,\text{s}$ alkaen. | Opiskelijaa ei vedä kärry vaan köysi. **Kuvaajan lukeminen:** Nopeus kasvaa hetkestä $t = 0$ alkaen arvosta $0$ arvoon $0{,}69\,\text{m/s}$ ja pysyy sitten hetkestä $t = 4{,}0\,\text{s}$ alkaen lähes samana, noin $0{,}70\,\text{m/s}$. Kokonaisvoima on nolla hetkestä $t = 4{,}0\,\text{s}$ alkaen. |
| 106 | Köysi puolestaan vetää oppilaan kättä taaksepäin, ja käsi vetää köyttä yhtä suurella voimalla eteenpäin. | Köysi puolestaan vetää opiskelijan kättä taaksepäin, ja käsi vetää köyttä yhtä suurella voimalla eteenpäin. |
| 107 | Massat $12\,\text{t}$ ja $1{,}2\,\text{t}$ eivät muuta tätä: vastaus $F_{\text{HK}} = \tfrac{1}{10}\,F_{\text{KH}}$ pitää voimaa kappaleen ominaisuutena, joka kasvaa massan mukana. | Massat $12\,\text{t}$ ja $1{,}2\,\text{t}$ eivät muuta tätä: vastaus $F_{\text{HK}} = \tfrac{1}{10}\,F_{\text{KH}}$ perustuu siihen, että voimaa pidetään kappaleen ominaisuutena, joka kasvaa massan mukana. |
| 108 | Vastaus $F_{\text{HK}} = 0$ olettaa, että vain liikkuva kappale voi työntää, vaikka voima syntyy kosketuksesta eikä vaadi liikettä. | Vastauksessa $F_{\text{HK}} = 0$ oletetaan, että vain liikkuva kappale voi työntää, vaikka voima syntyy kosketuksesta eikä vaadi liikettä. |
| 109 | **Vastaus:** $0{,}10\,\text{s}$, kuvaajan mittapisteväli on $0{,}01\,\text{s}$, joten aika luetaan noin sadasosasekunnin tarkkuudella. | **Vastaus:** $0{,}10\,\text{s}$, kuvaajan mittauspisteiden väli on $0{,}01\,\text{s}$, joten aika luetaan noin sadasosasekunnin tarkkuudella. |

## fi/FY4/fy4-3/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 110 | Miten voimat vertautuvat törmäyksen aikana? | Kumpi voimista on törmäyksen aikana suurempi, vai ovatko ne yhtä suuret? |
| 111 | Raskas kärry B ei vaikuta kevyeen kärryyn A voimalla, vaan vain pysähtyy ja pysäyttää sen; voima on vain kärryn A voima kärryyn B. | Raskas kärry B vain pysäyttää kevyen kärryn A eikä vaikuta siihen voimalla: ainoa voima on kärryn A voima kärryyn B. |
| 112 | Voimaa ei synny yhdensuuntaisesti: kun kärry A työntää kärryä B, myös B työntää kärryä A. | Voima ei koskaan synny vain yhteen suuntaan: kun kärry A työntää kärryä B, myös B työntää kärryä A. |
| 113 | Alkutila asettaa lähtönopeudeksi $v_0 = 3{,}0\,\text{m/s}$ ja pinnaksi maton. | Paina *Alkutila*: lähtönopeus on $v_0 = 3{,}0\,\text{m/s}$ ja pinta on matto. |
| 114 | Kirjaa liukumatka ainakin kahdella pinnalla, joiden kitkavoimat eroavat kaksinkertaisesti, esimerkiksi puulattialla ja jäällä. | Kirjaa liukumatka ainakin kahdella pinnalla, joista toisen kitkavoima on kaksi kertaa niin suuri kuin toisen, esimerkiksi puulattialla ja jäällä. |
| 115 | Jatkoit liukumatkaa tasaisin askelin. | Kasvatit liukumatkaa tasaisin askelin. |
| 116 | Vastaus kertoo, että irrotuksen jälkeen laatikkoon ei vaikuta eteenpäin vievää voimaa: jäljellä ovat paino, tukivoima ja kitka. Vastaus kertoo, että laatikko hidastuu kitkan takia ja että pienempi kitka antaa pidemmän liukumatkan. Vastaus käyttää simulaation lukemaa, esimerkiksi liukumatkaa kahdella pinnalla tai kitkattoman pinnan loppunopeutta. Vastaus päättelee, että ilman kitkaa nopeus pysyisi samana, koska kokonaisvoima olisi nolla. | Kerroin, että irrotuksen jälkeen laatikkoon ei vaikuta eteenpäin vievää voimaa: jäljellä ovat paino, tukivoima ja kitka. Kerroin, että laatikko hidastuu kitkan takia ja että pienempi kitka antaa pidemmän liukumatkan. Käytin simulaation lukemaa, esimerkiksi liukumatkaa kahdella pinnalla tai kitkattoman pinnan loppunopeutta. Päättelin, että ilman kitkaa nopeus pysyisi samana, koska kokonaisvoima olisi nolla. |
| 117 | Valinnainen jatko: vastaus nimeää painon vastavoimaksi lampun vetovoiman Maahan ylöspäin ja jännitysvoiman vastavoimaksi lampun voiman johtoon alaspäin. Valinnainen jatko: vastaus perustelee, että vastavoimat vaikuttavat Maahan ja johtoon, eivät lamppuun, joten ne eivät kuulu lampun voimakuvioon. | Valinnainen jatko: nimesin painon vastavoimaksi lampun vetovoiman Maahan ylöspäin ja jännitysvoiman vastavoimaksi lampun voiman johtoon alaspäin. Valinnainen jatko: perustelin, että vastavoimat vaikuttavat Maahan ja johtoon, eivät lamppuun, joten ne eivät kuulu lampun voimakuvioon. |

## fi/FY4/fy4-3/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 118 | Kun kaksi kappaletta vaikuttavat toisiinsa, niiden välillä on **vuorovaikutus**: käsi työntää laatikkoa, naru vetää pulkkaa ja Maa vetää omenaa. | Kun kaksi kappaletta vaikuttaa toisiinsa, niiden välillä on **vuorovaikutus**: käsi työntää laatikkoa, naru vetää pulkkaa ja Maa vetää omenaa. |
| 119 | Pystysuunnassa paino ja jään tukivoima eli jään kiveä ylöspäin tukeva, pintaa vastaan kohtisuora voima kumoavat toisensa. | Pystysuunnassa paino ja jään tukivoima kumoavat toisensa. Tukivoima on pintaa vastaan kohtisuora voima, jolla jää tukee kiveä ylöspäin. |
| 120 | Saman työnnön voi tarkastella kahdella tavalla. | Samaa työntöä voi tarkastella kahdella tavalla. |
| 121 | Siksi kun systeeminä ovat A ja B yhdessä, vuorovaikutusparin voimia ei piirretä systeemin voimakuvioon, jossa on vain ulkopuoliset voimat. | Siksi vuorovaikutusparin voimia ei piirretä systeemin voimakuvioon, kun systeeminä ovat A ja B yhdessä: kuviossa on vain ulkopuoliset voimat. |
| 122 | Ensimmäisen lain mukaan näin ei ole: liukuvaan curlingkiveen ei vaikuta mikään eteenpäin, ja se hidastuu vain kitkan takia. | Ensimmäisen lain mukaan näin ei ole: liukuvaan curlingkiveen ei vaikuta mikään eteenpäin osoittava voima, ja se hidastuu vain kitkan takia. |

## fi/FY4/fy4-4/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 123 | Hidastuessaan hissi saa kiihtyvyyden alas, vaikka se liikkuu yhä ylöspäin. | Kun hissi hidastuu, sen kiihtyvyys osoittaa alas, vaikka se liikkuu yhä ylöspäin. |
| 124 | Köyden voima on painoa suurempi vain nousua aloittaessa. | Köyden voima on painoa suurempi vain nousun alkaessa. |
| 125 | Vastauslaatikkoon kärryn massa. | Kirjoita vastauslaatikkoon kärryn massa. |
| 126 | b) Mitkä suureet piti pitää vakioina, jotta mittaukset ovat vertailukelpoisia? Vastauslaatikkoon vetävän voiman suuruus. | b) Mitkä suureet piti pitää vakioina, jotta mittaukset olisivat vertailukelpoisia? Kirjoita vastauslaatikkoon vetävän voiman suuruus. |
| 127 | Vastauslaatikkoon köyden jännitysvoiman suuruus. | Kirjoita vastauslaatikkoon köyden jännitysvoiman suuruus. |
| 128 | Oppilas laskee kärryn kiihtyvyyden. | Opiskelija laskee kärryn kiihtyvyyden. |
| 129 | Jos rivin luulee virheelliseksi, ajattelee, että kaikki kappaleeseen vaikuttavat voimat lasketaan yhteen samanmerkkisinä. | Rivi voi näyttää virheelliseltä, jos ajattelee, että kaikki kappaleeseen vaikuttavat voimat lasketaan yhteen samanmerkkisinä. |
| 130 | Tämä syntyy, kun tonnit jäävät kiloiksi: $400\,\text{kg} \cdot 0{,}37\,\text{m/s}^2 \approx 150\,\text{N}$. | Tähän päädytään, kun tonnit luetaan kilogrammoiksi: $400\,\text{kg} \cdot 0{,}37\,\text{m/s}^2 \approx 150\,\text{N}$. |
| 131 | Mikä päättely tuottaa vastauksesi? | Miten päättelit vastauksesi? |
| 132 | Luvun $80$ jakaminen luvulla $60$ antaisi $1{,}3$ ja voimaksi $5{,}3\cdot10^{5}\,\text{N}$, $3{,}6$ kertaa liikaa. | Luvun $80$ jakaminen luvulla $60$ antaisi $1{,}3$ ja voimaksi $5{,}3\cdot10^{5}\,\text{N}$, joka on $3{,}6$-kertainen oikeaan arvoon verrattuna. |
| 133 | Vaakasuora kokonaisvoima antaa kiihtyvyyden: $ma \approx 1{,}5\cdot10^{5}\,\text{N}$, noin $26$ kertaa pienempi kuin paino. | Vaakasuora kokonaisvoima antaa kiihtyvyyden: $ma \approx 1{,}5\cdot10^{5}\,\text{N}$, ja paino on noin $26$ kertaa niin suuri. |
| 134 | Kuinka kauan lastatulta autolta kestää kiihtyä levosta nopeuteen $36\,\text{km/h}$? | Kuinka kauan lastatulta autolta kuluu kiihdytykseen levosta nopeuteen $36\,\text{km/h}$? |
| 135 | Vastauslaatikkoon kitkavoiman suuruus. | Kirjoita vastauslaatikkoon kitkavoiman suuruus. |
| 136 | Vastauslaatikkoon c)-kohdan tukivoima. | Kirjoita vastauslaatikkoon c)-kohdan tukivoima. |

## fi/FY4/fy4-4/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 137 | **Järkevyys:** Kokonaisvoima on hieman yli kaksi kertaa niin monta newtonia kuin massa on kilogrammoja, joten kiihtyvyys on hieman yli $2\,\text{m/s}^2$. | **Järkevyys:** Kokonaisvoiman lukuarvo on hieman yli kaksi kertaa niin suuri kuin massan lukuarvo, joten kiihtyvyys on hieman yli $2\,\text{m/s}^2$. |
| 138 | **Järkevyys:** Massa kasvaa $2{,}5$-kertaiseksi, joten kiihtyvyys pienenee $2{,}5$-kertaisesti ja aika pitenee $2{,}5$-kertaiseksi: $2{,}5\cdot 8{,}0\,\text{s} = 20\,\text{s}$. | **Järkevyys:** Massa kasvaa $2{,}5$-kertaiseksi, joten kiihtyvyys jaetaan luvulla $2{,}5$ ja aika pitenee $2{,}5$-kertaiseksi: $2{,}5\cdot 8{,}0\,\text{s} = 20\,\text{s}$. |
| 139 | **Järkevyys:** Hidastuvuus on $18\,\text{N} : 30\,\text{kg} = 0{,}60\,\text{m/s}^2$, joten nopeus pienenee sekunnissa $0{,}6\,\text{m/s}$, ja $4{,}0\,\text{m/s}$ kuluu noin seitsemässä sekunnissa. | **Järkevyys:** Hidastuvuus on $18\,\text{N} : 30\,\text{kg} = 0{,}60\,\text{m/s}^2$, joten nopeus pienenee sekunnissa $0{,}6\,\text{m/s}$, ja nopeus $4{,}0\,\text{m/s}$ pienenee nollaan noin seitsemässä sekunnissa. |
| 140 | Väite, jonka mukaan köyden voima on aina painoa suurempi, pätee vain nousua aloittaessa. | Väite, jonka mukaan köyden voima on aina painoa suurempi, pätee vain nousun alkaessa. |
| 141 | **Järkevyys:** Kiekon paino on $0{,}170\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \approx 1{,}67\,\text{N}$, joten isku on noin $40$ kertaa painon suuruinen, kun kiihtyvyys on noin $40$ kertaa putoamiskiihtyvyys: $400 : 9{,}81 \approx 41$. | **Järkevyys:** Kiekon paino on $0{,}170\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \approx 1{,}67\,\text{N}$, joten iskun voima on noin $40$ kertaa niin suuri kuin paino, kun kiihtyvyys on noin $40$ kertaa niin suuri kuin putoamiskiihtyvyys: $400 : 9{,}81 \approx 41$. |
| 142 | Kulmakertoimen ja suoran mielekkyyden edellytys on, että vain massa muuttuu: vetävän voiman, alustan ja kitkan pitää pysyä samoina. | Kuvaajasta tulee suora vain, jos pelkkä massa muuttuu: vetävän voiman, alustan ja kitkan pitää pysyä samoina. |
| 143 | Köyden täytyy vetää ylöspäin painoa enemmän, jotta kokonaisvoima osoittaa ylös. | Köyden täytyy vetää ylöspäin painoa suuremmalla voimalla, jotta kokonaisvoima osoittaa ylös. |
| 144 | **Kysytty:** onko oppilaan laskussa virhe ja millä rivillä, kun lasketaan vaakasuoraan työnnetyn ostoskärryn kiihtyvyys $a$. | **Kysytty:** onko opiskelijan laskussa virhe ja millä rivillä, kun lasketaan vaakasuoraan työnnetyn ostoskärryn kiihtyvyys $a$. |
| 145 | Taulukon arvo $g = 1{,}622\,\text{m/s}^2$ on tarkempi kuin kiihtyvyys; eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | Taulukon arvo $g = 1{,}622\,\text{m/s}^2$ on tarkempi kuin kiihtyvyys; eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella. |
| 146 | Kokonaisvoima on tässä nettovoima: veto miinus vierintä- ja ilmanvastus. | Kokonaisvoima on tässä vetovoima, josta on vähennetty vierimisvastus ja ilmanvastus. |

## fi/FY4/fy4-4/exit-ticket.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 147 | Montako kertaa suuremmaksi kiihtyvyys muuttuu? Neljä kertaa suuremmaksi. | Kuinka moninkertaiseksi kiihtyvyys muuttuu? Nelinkertaiseksi. |

## fi/FY4/fy4-4/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 148 | Mikä ratkaisee, kuinka nopeasti kappaleen nopeus muuttuu, ja miksi sama moottori ei vie lastattua autoa yhtä nopeasti vauhtiin? | Mikä ratkaisee, kuinka nopeasti kappaleen nopeus muuttuu, ja miksi sama moottori ei kiihdytä lastattua autoa yhtä nopeasti? |
| 149 | Kertaa: voimat paikallaan olevaan kappaleeseen | Kertaa: paikallaan olevaan kappaleeseen vaikuttavat voimat |
| 150 | Kiihtyvyys kaksinkertaistuu: nopeus kasvaa joka sekunti kaksi kertaa enemmän. | Kiihtyvyys kaksinkertaistuu: nopeus kasvaa joka sekunti kaksi kertaa niin paljon. |
| 151 | Kärry saavuttaa kaksi kertaa suuremman nopeuden ja jatkaa sitten tasaisesti. | Kärry saavuttaa kaksi kertaa niin suuren nopeuden ja jatkaa sitten tasaisesti. |
| 152 | Mallin arvoissa sama $1{,}0\,\text{kg}$:n kärry kiihtyy $1{,}0\,\text{m/s}^2$ voimalla $1{,}0\,\text{N}$ ja $2{,}0\,\text{m/s}^2$ voimalla $2{,}0\,\text{N}$. | Mallin arvoissa saman $1{,}0\,\text{kg}$:n kärryn kiihtyvyys on $1{,}0\,\text{m/s}^2$ voimalla $1{,}0\,\text{N}$ ja $2{,}0\,\text{m/s}^2$ voimalla $2{,}0\,\text{N}$. |
| 153 | Sama voima muuttaa kaksi kertaa massiivisemman kappaleen nopeutta puolet hitaammin. | Kun massa kaksinkertaistuu, sama voima antaa kappaleelle vain puolet alkuperäisestä kiihtyvyydestä. |
| 154 | Kiihtyvyys on nolla siihen asti, kunnes kärry pysähtyy, ja osoittaa sitten vasemmalle. | Kiihtyvyys on nolla, kunnes kärry pysähtyy, ja osoittaa sitten vasemmalle. |
| 155 | Alkutila valitsee massan $1{,}0\,\text{kg}$ ja kärryn levosta, ja naru vetää oikealle. | Paina *Alkutila*: massa on $1{,}0\,\text{kg}$, kärry lähtee levosta ja naru vetää oikealle. |
| 156 | Alkutila valitsee voiman $1{,}0\,\text{N}$ ja kärryn levosta, ja naru vetää oikealle. | Paina *Alkutila*: voima on $1{,}0\,\text{N}$, kärry lähtee levosta ja naru vetää oikealle. |
| 157 | Alkutila valitsee voiman $2{,}0\,\text{N}$, massan $1{,}0\,\text{kg}$ ja kärryn, joka liikkuu alussa oikealle. | Paina *Alkutila*: voima on $2{,}0\,\text{N}$, massa on $1{,}0\,\text{kg}$ ja kärry liikkuu alussa oikealle. |
| 158 | Vastaus kertoo, että kiihtyvyys kaksinkertaistuu, kun kokonaisvoima kaksinkertaistuu ja massa pysyy samana. Vastaus kertoo, että kiihtyvyys puolittuu, kun massa kaksinkertaistuu ja voima pysyy samana. Vastaus käyttää omia simulaation lukemia, esimerkiksi kahta kiihtyvyyttä ja niiden suhdetta. Vastaus selittää kuorma-auton hitaamman kiihtymisen suuremmalla massalla eikä painolla, jonka tien tukivoima kumoaa. | Kerroin, että kiihtyvyys kaksinkertaistuu, kun kokonaisvoima kaksinkertaistuu ja massa pysyy samana. Kerroin, että kiihtyvyys puolittuu, kun massa kaksinkertaistuu ja voima pysyy samana. Käytin omia simulaation lukemia, esimerkiksi kahta kiihtyvyyttä ja niiden suhdetta. Selitin kuorma-auton hitaamman kiihtymisen suuremmalla massalla enkä painolla, jonka tien tukivoima kumoaa. |
| 159 | Kun tien voima renkaisiin on sama, kiihtyvyys on yhtä monta kertaa pienempi. | Kun tien voima renkaisiin on sama, kiihtyvyys pienenee samassa suhteessa kuin massa kasvaa. |
| 160 | Kiihtyvyys $1\,\text{m/s}^2$ tarkoittaa, että kärryn nopeus kasvaa sekunnissa $1\,\text{m/s}$:lla, mikä sopii reippaaseen työntöön. | Kiihtyvyys $1\,\text{m/s}^2$ tarkoittaa, että kärryn nopeus kasvaa joka sekunti $1\,\text{m/s}$, mikä sopii reippaaseen työntöön. |

## fi/FY4/fy4-4/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 161 | **C:** kiihtyvyys puolittuu, joten suora on puolet loivempi. | **C:** kiihtyvyys puolittuu, joten suoran kulmakerroin puolittuu. |
| 162 | Vasta sitten paljasta ratkaisu ja vaunun B kiihtyvyysnuoli. | Vasta sitten paljasta ratkaisu ja kärryn B kiihtyvyysnuoli. |

## fi/FY4/fy4-4/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 163 | Kun sama kokonaisvoima vaikuttaa kaksi kertaa massiivisempaan kärryyn, kiihtyvyys puolittuu. | Kun sama kokonaisvoima vaikuttaa kärryyn, jonka massa on kaksinkertainen, kiihtyvyys puolittuu. |
| 164 | Kuvaajassa kumpikin massa antaa origon kautta kulkevan suoran, ja raskaamman kärryn suora on puolet loivempi. | Kuvaajassa kumpikin massa antaa origon kautta kulkevan suoran, ja raskaamman kärryn suoran kulmakerroin on puolet kevyemmän kärryn suoran kulmakertoimesta. |
| 165 | Esimerkiksi tasaisella nopeudella nousevaa elementtiä köysi vetää painon suuruisella voimalla, ja voimat kumoavat toisensa, mutta painon unohtava lasku antaisi kiihtyvyydeksi silloinkin noin $9{,}8\,\text{m/s}^2$. | Esimerkiksi tasaisella nopeudella nousevaa elementtiä köysi vetää painon suuruisella voimalla, ja voimat kumoavat toisensa, mutta jos paino unohdettaisiin, kiihtyvyydeksi saataisiin silloinkin noin $9{,}8\,\text{m/s}^2$. |

## fi/FY4/fy4-5/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 166 | Miten lattian tukivoima $N$ suhtautuu laatikon painoon $G$? | Onko lattian tukivoima $N$ yhtä suuri kuin laatikon paino $G$ vai sitä suurempi tai pienempi? |
| 167 | Ajatus, että liike tarvitsee eteenpäin osoittavan kokonaisvoiman, ei pidä: nopeus on vakio, joten kokonaisvoima on nolla ja $F = F_\mu$. | Ajatus, että liike tarvitsee eteenpäin osoittavan kokonaisvoiman, ei pidä paikkaansa: nopeus on vakio, joten kokonaisvoima on nolla ja $F = F_\mu$. |
| 168 | Ylhäältä katsottuna kitkattomalla jäällä lepää kappale, jonka massa on $2{,}5\,\text{kg}$. Kappaleeseen vaikuttaa kuvassa kaksi vaakasuoraa voimaa. | Kitkattomalla jäällä on kappale, jonka massa on $2{,}5\,\text{kg}$. Kuvassa kappale on piirretty ylhäältä katsottuna, ja siihen vaikuttaa kaksi vaakasuoraa voimaa. |
| 169 | Curlingkivi, jonka massa on $19\,\text{kg}$, irtoaa heittäjän kädestä nopeudella $2{,}0\,\text{m/s}$ ja liukuu suoraan, kunnes se pysähtyy $20\,\text{s}$ kuluttua. | Curlingkivi, jonka massa on $19\,\text{kg}$, irtoaa heittäjän kädestä nopeudella $2{,}0\,\text{m/s}$ ja liukuu suoraan, kunnes se pysähtyy $20\,\text{s}$:n kuluttua. |
| 170 | Nosto kestää $8{,}0\,\text{s}$ ja siinä on kolme vaihetta: kuorma kiihtyy hetkien $0{,}0\,\text{s}$ ja $2{,}0\,\text{s}$ välillä, liikkuu tasaisella nopeudella hetkien $2{,}0\,\text{s}$ ja $6{,}0\,\text{s}$ välillä ja hidastuu pysähtymiseen hetkien $6{,}0\,\text{s}$ ja $8{,}0\,\text{s}$ välillä. | Nosto kestää $8{,}0\,\text{s}$, ja siinä on kolme vaihetta: kuorma kiihtyy hetkien $0{,}0\,\text{s}$ ja $2{,}0\,\text{s}$ välillä, liikkuu tasaisella nopeudella hetkien $2{,}0\,\text{s}$ ja $6{,}0\,\text{s}$ välillä ja hidastuu pysähtymiseen hetkien $6{,}0\,\text{s}$ ja $8{,}0\,\text{s}$ välillä. |

## fi/FY4/fy4-5/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 171 | Jos tukivoimaksi saisi painoa suuremman, kiihtyvyyden suunta olisi valittu nopeuden mukaan, mikä on yleinen virhe. | Jos tukivoimaksi saa painoa suuremman arvon, kiihtyvyyden suunta on valittu nopeuden mukaan. Se on yleinen virhe. |
| 172 | **Mallivastaus:** Laatikkoon vaikuttavat kolme voimaa. | **Mallivastaus:** Laatikkoon vaikuttaa kolme voimaa. |
| 173 | **Kysytty:** miten lattian tukivoima $N$ suhtautuu laatikon painoon $G$, kun laatikkoa vedetään narulla vinosti ylöspäin eikä se liiku. | **Kysytty:** onko lattian tukivoima $N$ yhtä suuri kuin laatikon paino $G$ vai sitä suurempi tai pienempi, kun laatikkoa vedetään narulla vinosti ylöspäin eikä se liiku. |
| 174 | Korkeus on myös suurimman nopeuden ja ajan tulo: kiihdytys- ja hidastusvaihe kattavat yhdessä saman matkan kuin tasainen nopeus ajassa $2{,}0\,\text{s}$, joten $h = v_\text{max}\cdot 6{,}0\,\text{s} = 2{,}397\,\text{m/s}\cdot 6{,}0\,\text{s} = 14{,}4\,\text{m}$. | Korkeus on myös suurimman nopeuden ja ajan tulo: kiihdytys- ja hidastusvaiheessa kuorma nousee yhteensä saman matkan kuin tasaisella nopeudella ajassa $2{,}0\,\text{s}$, joten $h = v_\text{max}\cdot 6{,}0\,\text{s} = 2{,}397\,\text{m/s}\cdot 6{,}0\,\text{s} = 14{,}4\,\text{m}$. |

## fi/FY4/fy4-5/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 175 | Miten jään tukivoima $N$ vertautuu pulkan painoon $G$? | Onko jään tukivoima $N$ yhtä suuri kuin pulkan paino $G$ vai sitä suurempi tai pienempi? |
| 176 | Pystysuuntaisten voimien summa on nolla, mutta pystysuunnassa vaikuttavat kaksi voimaa ja narun voiman pystykomponentti: paino alas, tukivoima ylös ja pystykomponentti ylös. | Pystysuuntaisten voimien summa on nolla, mutta pystysuunnassa vaikuttaa kaksi voimaa ja narun voiman pystykomponentti: paino alas, tukivoima ylös ja pystykomponentti ylös. |
| 177 | Alkutila valitsee vedon, voiman $F = 100\,\text{N}$ ja massan $20\,\text{kg}$, jolloin pulkan paino on $196\,\text{N}$. | Paina *Alkutila*: pulkkaa vedetään voimalla $F = 100\,\text{N}$ ja sen massa on $20\,\text{kg}$, joten pulkan paino on $196\,\text{N}$. |
| 178 | Alkutila valitsee työnnön, voiman $F = 100\,\text{N}$ ja massan $20\,\text{kg}$. | Paina *Alkutila*: pulkkaa työnnetään voimalla $F = 100\,\text{N}$ ja sen massa on $20\,\text{kg}$. |
| 179 | Kahvan voiman pystykomponentti osoittaa alas, joten jään on tuettava painon lisäksi sitä. | Kahvan voiman pystykomponentti osoittaa alas, joten jään tukivoiman on kumottava painon lisäksi myös se. |
| 180 | Vastaus kertoo, että narun voima jaetaan vaakakomponenttiin $F\cos\alpha$ ja pystykomponenttiin $F\sin\alpha$. Vastaus kertoo, että pystykomponentti kannattelee osan painosta, joten tukivoima on $G - F\sin\alpha$. Vastaus kertoo, että vain vaakakomponentti kiihdyttää pulkkaa, joten $a = \dfrac{F\cos\alpha}{m}$ pienenee kulman kasvaessa. Vastaus käyttää simulaation lukemaa, esimerkiksi tukivoimaa tai kiihtyvyyttä kahdella eri kulmalla. | Kerroin, että narun voima jaetaan vaakakomponenttiin $F\cos\alpha$ ja pystykomponenttiin $F\sin\alpha$. Kerroin, että pystykomponentti kannattelee osan painosta, joten tukivoima on $G - F\sin\alpha$. Kerroin, että vain vaakakomponentti kiihdyttää pulkkaa, joten $a = \dfrac{F\cos\alpha}{m}$ pienenee kulman kasvaessa. Käytin simulaation lukemaa, esimerkiksi tukivoimaa tai kiihtyvyyttä kahdella eri kulmalla. |
| 181 | Mitkä niistä ovat pystysuoria tai niillä on pystykomponentti? | Mitkä niistä ovat pystysuoria, ja millä niistä on pystykomponentti? |
| 182 | Vaakasuunnasta kitka on $F\cos\alpha \approx 1{,}7\,\text{N}$, pienempi kuin vaa'an voima, kuten vinossa vedossa pitääkin. | Vaakasuunnan yhtälöstä kitkaksi saadaan $F\cos\alpha \approx 1{,}7\,\text{N}$, joka on pienempi kuin vaa'an voima, kuten vinossa vedossa pitääkin. |
| 183 | Jos kala laskettaisiin alas samalla kiihtyvyydellä, siima tarvitsisi vain $m(g - a) \approx 17\,\text{N}$. | Jos kala laskettaisiin alas samalla kiihtyvyydellä, siiman jännitysvoimaksi riittäisi $m(g - a) \approx 17\,\text{N}$. |
| 184 | Vinot vaijerit tarvitsevat enemmän, koska vain osa voimasta on pystysuuntaista, joten $51\,\text{N} > 39\,\text{N}$ on järkevä. Mitä loivemmassa vaijerit ovat, sitä suurempi jännitysvoima tarvitaan. | Vinoissa vaijereissa jännitysvoiman on oltava suurempi, koska vain osa voimasta on pystysuuntaista, joten $51\,\text{N} > 39\,\text{N}$ on järkevä. Mitä loivemmassa kulmassa vaijerit ovat, sitä suurempi jännitysvoima tarvitaan. |

## fi/FY4/fy4-5/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 185 | Naru kantaa painosta vain pystykomponenttinsa verran, ei puolta (D). | Naru kannattelee painosta vain jännitysvoiman pystykomponentin verran, ei puolta (D). |
| 186 | Anna oppilaiden piirtää voimakuvio ennen paljastusta. | Anna opiskelijoiden piirtää voimakuvio ennen paljastusta. |
| 187 | Kysy ennen voimakuviota, mitkä voimat tulevat. | Kysy ennen voimakuviota, mitkä voimat siihen piirretään. |
| 188 | Oppilaat päättelevät ensin N:n ja G:n järjestyksen kaikissa kolmessa. | Opiskelijat päättelevät ensin N:n ja G:n järjestyksen kaikissa kolmessa. |

## fi/FY4/fy4-5/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 189 | Ylöspäin osoittava osa kannattelee laatikkoa, joten lattian ei tarvitse tukea sitä yhtä paljon kuin paikallaan seistessä. | Ylöspäin osoittava osa kannattelee laatikkoa, joten lattian ei tarvitse tukea sitä yhtä paljon kuin silloin, kun laatikko vain seisoo paikallaan. |
| 190 | Voimakuvio piirretään aina samoilla kahdeksalla vaiheella. | Voimakuvio piirretään aina samoissa kahdeksassa vaiheessa. |
| 191 | Kitkan nuoli alkaa kosketuspinnan kulmasta kappaleen ulkopuolelle tai päättyy siihen. Sitä ei piirretä kappaleen sivua pitkin sivun keskeltä. | Kitkan nuoli lähtee kosketuspinnan kulmasta kappaleesta poispäin tai päättyy kulmaan. Sitä ei piirretä alkamaan sivun keskeltä eikä kulkemaan kappaleen sivua pitkin. |
| 192 | **Liikeyhtälö.** Vasta nyt valitaan akselit ja kirjoitetaan Newtonin toinen laki komponenteittain kuvion voimista ja etumerkeistä. | **Liikeyhtälö.** Vasta nyt valitaan akselit ja kirjoitetaan Newtonin toinen laki komponenteittain kuvion voimien ja niiden suuntien perusteella. |
| 193 | Esimerkiksi kevään 2025 heliumpallotehtävässä puuttuva, ylimääräinen tai väärään suuntaan piirretty voima vei kaikki voimakuvion pisteet, ja nopeuden tai kiihtyvyyden piirtäminen pallon voimaksi samoin. | Esimerkiksi kevään 2025 heliumpallotehtävässä puuttuva, ylimääräinen tai väärään suuntaan piirretty voima vei kaikki voimakuvion pisteet, ja samoin kävi, jos nopeus tai kiihtyvyys oli piirretty pallon voimaksi. |

## fi/FY4/fy4-6/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 194 | Kappale on levossa $30^\circ$:n kaltevalla tasolla. | Kappale on levossa kaltevalla tasolla, jonka kaltevuuskulma on $30^\circ$. |
| 195 | Lattia ei ole jäätä, ja kerroin $0{,}5$ on yli kolmekymmentä kertaa suurempi. | Lattia ei ole jäätä, ja kerroin $0{,}5$ on yli kolmekymmentä kertaa niin suuri kuin jäällä. |
| 196 | Pulkka lähtee levosta liukumaan $20^\circ$:n kaltevuuskulman mäessä ja saavuttaa $4{,}0\,\text{s}$:ssa nopeuden $8{,}0\,\text{m/s}$. | Pulkka lähtee levosta liukumaan alas mäkeä, jonka kaltevuuskulma on $20^\circ$, ja saavuttaa $4{,}0\,\text{s}$:ssa nopeuden $8{,}0\,\text{m/s}$. |
| 197 | Alla on esimerkkiaineisto: puupalikan liukukitka mitattu eri tukivoimilla. | Alla on esimerkkiaineisto, jossa puupalikan liukukitka on mitattu eri tukivoimilla. |
| 198 | Oppilaat vetivät puupalikkaa vaakasuoralla pöydällä jousivaa'alla vaakasuoraan ja tasaisella nopeudella. Palikan päälle lisättiin painoja, ja jokaisella massalla luettiin vaa'an näyttämä veto. | Opiskelijat vetivät puupalikkaa vaakasuoralla pöydällä jousivaa'alla vaakasuoraan ja tasaisella nopeudella. Palikan päälle lisättiin punnuksia, ja jokaisella massalla luettiin vaa'an näyttämä veto. |
| 199 | Palikan ja painojen yhteismassa $m$ ja vaa'an veto $F$ | Palikan ja punnusten yhteismassa $m$ ja vaa'an veto $F$ |
| 200 | Piirrä $(t, F)$-kuvaaja ja lue taulukosta suurin lukema lähtökitkaksi ja tasaisen liikkeen aikainen vetovoima. | Piirrä $(t, F)$-kuvaaja. Lue taulukosta lähtökitka, joka on suurin lukema, ja vetovoima tasaisen liikkeen aikana. |
| 201 | Palikan tukivoimalla ei ole mittauspistettä, joten lue kitkavoima kuvaajaan sovitetulta suoralta. | Palikan tukivoiman kohdalla ei ole mittauspistettä, joten lue kitkavoima kuvaajaan sovitetulta suoralta. |
| 202 | Avolava-auton lavalla on $50\,\text{kg}$:n laatikko, joka ei ole kiinnitetty. | Avolava-auton lavalla on $50\,\text{kg}$:n laatikko, jota ei ole kiinnitetty. |
| 203 | Kuinka suuri olisi laatikon kiihtyvyys samalla rinteellä ja samalla pinnalla Kuun pinnalla, jossa putoamiskiihtyvyys on $1{,}62\,\text{m/s}^2$? | Kuinka suuri laatikon kiihtyvyys olisi samanlaisella rinteellä Kuussa, jossa putoamiskiihtyvyys on $1{,}62\,\text{m/s}^2$? Rinteen pinta on samanlainen kuin Maassa. |
| 204 | c) Märkä tie viettää alamäkeen $6{,}0^\circ$:n kulmassa. | c) Märkä tie viettää alaspäin $6{,}0^\circ$:n kulmassa. |
| 205 | Oppilas ratkaisi tehtävän näin: | Opiskelija ratkaisi tehtävän näin: |
| 206 | Liikeyhtälö rinteen suuntaan on $mg\sin\alpha - \mu mg = ma$, joten $a = g(\sin\alpha - \mu) \approx 1{,}5\,\text{m/s}^2$.” ¶  ¶ a) Selitä oppilaan virhe ja piirrä laatikon voimakuvio. | Liikeyhtälö rinteen suuntaan on $mg\sin\alpha - \mu mg = ma$, joten $a = g(\sin\alpha - \mu) \approx 1{,}5\,\text{m/s}^2$.” ¶  ¶ a) Selitä opiskelijan virhe ja piirrä laatikon voimakuvio. |

## fi/FY4/fy4-6/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 207 | Maan kiihtyvyydestä saadaan $\mu$, ja Kuussa sama laki antaa uuden kiihtyvyyden. | Laatikon kiihtyvyydestä Maassa saadaan $\mu$, ja Kuussa sama laki antaa uuden kiihtyvyyden. |
| 208 | **Vastaus:** $0{,}33\,\text{m/s}^2$, kaksi merkitsevää numeroa kuten Maan kiihtyvyydessä $2{,}0\,\text{m/s}^2$. **Järkevyys:** Sekä paino että kitka ovat Kuussa noin kuudesosan Maan arvosta, joten myös kiihtyvyys on noin kuudesosa. | **Vastaus:** $0{,}33\,\text{m/s}^2$, kaksi merkitsevää numeroa kuten laatikon kiihtyvyydessä Maassa, $2{,}0\,\text{m/s}^2$. **Järkevyys:** Sekä paino että kitka ovat Kuussa noin kuudesosa Maan arvosta, joten myös kiihtyvyys on noin kuudesosa. |
| 209 | **Vastaus:** $0{,}47$, kaksi merkitsevää numeroa kuten kulmien keskiarvon tarkkuus antaa. | **Vastaus:** $0{,}47$, kaksi merkitsevää numeroa, koska kulmat on luettu asteen tarkkuudella. |
| 210 | **Annettu:** $m = 20\,\text{kg}$, $\alpha = 30^\circ$, $\mu = 0{,}35$, laatikko lähtee levosta, $t = 3{,}0\,\text{s}$; oppilaan ratkaisussa $N = mg$ ja tulos $1{,}5\,\text{m/s}^2$; $g = 9{,}81\,\text{m/s}^2$ **Kysytty:** oppilaan virhe, oikea kiihtyvyys $a$ ja matka $s$ ajassa $3{,}0\,\text{s}$ yksikössä $\text{m}$ **Periaate:** Oppilas käytti tukivoimana koko painoa, $N = mg$. | **Annettu:** $m = 20\,\text{kg}$, $\alpha = 30^\circ$, $\mu = 0{,}35$, laatikko lähtee levosta, $t = 3{,}0\,\text{s}$; opiskelijan ratkaisussa $N = mg$ ja tulos $1{,}5\,\text{m/s}^2$; $g = 9{,}81\,\text{m/s}^2$ **Kysytty:** opiskelijan virhe, oikea kiihtyvyys $a$ ja matka $s$ ajassa $3{,}0\,\text{s}$ yksikössä $\text{m}$ **Periaate:** Opiskelija käytti tukivoimana koko painoa, $N = mg$. |
| 211 | Oppilaan kitka $\mu mg$ on siksi liian suuri ja kiihtyvyys liian pieni. | Opiskelijan kitka $\mu mg$ on siksi liian suuri ja kiihtyvyys liian pieni. |
| 212 | **Vastaus:** oppilaan virhe on $N = mg$ rinteellä, oikea tukivoima on $N = mg\cos\alpha \approx 170\,\text{N}$ ja oikea kiihtyvyys $a \approx 1{,}9\,\text{m/s}^2$. | **Vastaus:** opiskelijan virhe on $N = mg$ rinteellä, oikea tukivoima on $N = mg\cos\alpha \approx 170\,\text{N}$ ja oikea kiihtyvyys $a \approx 1{,}9\,\text{m/s}^2$. |
| 213 | **Järkevyys:** Oppilaan kiihtyvyys $1{,}5\,\text{m/s}^2$ on liian pieni, koska hän laski kitkan $\mu mg = 69\,\text{N}$ liian suureksi; oikea kitka on $\mu mg\cos\alpha = 59\,\text{N}$. | **Järkevyys:** Opiskelijan kiihtyvyys $1{,}5\,\text{m/s}^2$ on liian pieni, koska hän laski kitkan $\mu mg = 69\,\text{N}$ liian suureksi; oikea kitka on $\mu mg\cos\alpha = 59\,\text{N}$. |
| 214 | Kerroin $0{,}014$ on MAFY-taulukosta (*Kitkakertoimia*, teräs–jää, liukukitkakerroin); eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella. | Arvo $0{,}014$ löytyy MAFY-taulukosta *Kitkakertoimia* (teräs–jää, liukukitkakerroin); eri taulukoiden arvot poikkeavat hieman, ja vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella. |

## fi/FY4/fy4-6/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 215 | Suoraan ylöspäin, painoa vastakkaiseen suuntaan. | Suoraan ylöspäin, painoon nähden vastakkaiseen suuntaan. |
| 216 | Pinnat ovat samanlaiset, mutta toinen laatikko on kaksi kertaa raskaampi. | Pinnat ovat samanlaiset, mutta toisen laatikon massa on kaksi kertaa niin suuri kuin toisen. |
| 217 | Kuvaaja merkitsee kitkavoiman jokaisella kokeilemallasi kulmalla. | Kuvaajaan tulee näkyviin kitkavoima jokaisella kokeilemallasi kulmalla. |
| 218 | Alkutila valitsee puu puulla -pinnat ja massan $2{,}0\,\text{kg}$. | Paina *Alkutila*: pintapari on puu puulla ja massa on $2{,}0\,\text{kg}$. |
| 219 | $\mu_0 = \tan\alpha_0$, missä $\alpha_0$ on viimeisen paikallaan pysymiskulman ja ensimmäisen liukumiskulman puoliväli. | $\mu_0 = \tan\alpha_0$, missä $\alpha_0$ on kahden kulman keskiarvo: viimeisen, jolla laatikko pysyy paikallaan, ja ensimmäisen, jolla se liukuu. |
| 220 | Alkutila valitsee puu puulla -pinnat ja kulman $35^\circ$, jolla laatikko liukuu. | Paina *Alkutila*: pintapari on puu puulla ja kulma on $35^\circ$. Tällä kulmalla laatikko liukuu. |
| 221 | Vastaus muuttaa yhtä suuretta kerrallaan ja kertoo, mitkä arvot pidetään samoina. Vastaus valitsee arvot niin, että laatikko liukuu jokaisessa kokeessa, ja kirjaa kolme kiihtyvyyttä. Vastaus kertoo, mitä kokeesta voi päätellä ja mitä ei: muiden suureiden vaikutusta ei tutkittu, ja luvut ovat mallin arvoja. | Muutin yhtä suuretta kerrallaan ja kerroin, mitkä arvot pidin samoina. Valitsin arvot niin, että laatikko liukuu jokaisessa kokeessa, ja kirjasin kolme kiihtyvyyttä. Kerroin, mitä kokeesta voi päätellä ja mitä ei: muiden suureiden vaikutusta ei tutkittu, ja luvut ovat mallin arvoja. |
| 222 | Vastaus kertoo, että levossa lepokitka on yhtä suuri kuin rinteen suuntainen komponentti $G_x = mg\sin\alpha$ ja kasvaa kulman mukana. Vastaus kertoo, että tukivoima $N = mg\cos\alpha$ ja siksi lepokitkan yläraja $\mu_0 N$ pienenevät kulman kasvaessa, ja liukuminen alkaa, kun $G_x$ ylittää ylärajan. Vastaus kertoo, että sekä rinteen suuntainen komponentti että kitka ovat verrannollisia massaan, joten massa supistuu. Vastaus käyttää simulaation lukemia, esimerkiksi kitkaa kahdella kulmalla tai kiihtyvyyttä kahdella massalla. | Kerroin, että levossa lepokitka on yhtä suuri kuin rinteen suuntainen komponentti $G_x = mg\sin\alpha$ ja kasvaa kulman mukana. Kerroin, että tukivoima $N = mg\cos\alpha$ ja siksi lepokitkan yläraja $\mu_0 N$ pienenevät kulman kasvaessa, ja liukuminen alkaa, kun $G_x$ ylittää ylärajan. Kerroin, että sekä rinteen suuntainen komponentti että kitka ovat verrannollisia massaan, joten massa supistuu. Käytin simulaation lukemia, esimerkiksi kitkaa kahdella kulmalla tai kiihtyvyyttä kahdella massalla. |
| 223 | Sekä $G_x$ että kitka ovat verrannollisia massaan, joten massa supistuu, ja kulmalla $35^\circ$ kiihtyvyys on $3{,}22\,\text{m/s}^2$ kaikilla massoilla, mikä näkyy koe 2:n taulukossa. Rajakulman riippumattomuus massasta seuraa ehdosta $\tan\alpha_0 = \mu_0$, jossa massaa ei ole; sitä ei mitattu. | Sekä $G_x$ että kitka ovat verrannollisia massaan, joten massa supistuu, ja kulmalla $35^\circ$ kiihtyvyys on $3{,}22\,\text{m/s}^2$ kaikilla massoilla, mikä näkyy kokeen 2 taulukossa. Rajakulma ei riipu massasta, koska massaa ei ole ehdossa $\tan\alpha_0 = \mu_0$. Tätä ei mitattu simulaatiolla. |

## fi/FY4/fy4-6/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 224 | Painon ja komponentin $G_y$ välinen kulma on sama $\alpha$ kuin rinteen kaltevuuskulma, koska kumpikin on kohtisuorassa omaa vastinsuoraansa vastaan: paino vaakatasoa ja $G_y$ rinnettä. | Painon ja komponentin $G_y$ välinen kulma on sama $\alpha$ kuin rinteen kaltevuuskulma, koska paino on kohtisuorassa vaakatasoa vastaan ja $G_y$ kohtisuorassa rinnettä vastaan. |

## fi/FY4/fy4-7/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 225 | Oppilas laski sukeltajan mekaanisen energian näin: ”$E_\text{mek}$ $= \tfrac{1}{2}\,mv^2 + mgh$ $= \tfrac{1}{2} \cdot 70\,\text{kg} \cdot (4{,}0\,\text{m/s})^2$ $+ 70\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \cdot 1{,}5\,\text{m}$ $\approx 1590\,\text{J}$.” ¶  ¶ a) Selitä oppilaan virhe. | Opiskelija laski sukeltajan mekaanisen energian näin: ”$E_\text{mek}$ $= \tfrac{1}{2}\,mv^2 + mgh$ $= \tfrac{1}{2} \cdot 70\,\text{kg} \cdot (4{,}0\,\text{m/s})^2$ $+ 70\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \cdot 1{,}5\,\text{m}$ $\approx 1590\,\text{J}$.” ¶  ¶ a) Selitä opiskelijan virhe. |
| 226 | d) Toinen oppilas valitsee nollatasoksi pöydän pinnan, joka on $1{,}00\,\text{m}$ lattian yläpuolella. | d) Toinen opiskelija valitsee nollatasoksi pöydän pinnan, joka on $1{,}00\,\text{m}$ lattian yläpuolella. |

## fi/FY4/fy4-7/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 227 | Jos nopeus sijoitettaisiin kilometreinä tunnissa, tulos olisi lähes $13$ kertaa liian suuri, koska $3{,}6^2 \approx 13$. | Jos nopeus sijoitettaisiin kilometreinä tunnissa, tulos olisi lähes $13$-kertainen oikeaan verrattuna, koska $3{,}6^2 \approx 13$. |
| 228 | Kaupunkivauhtinen kuorma-auto kantaa siis yhtä paljon liike-energiaa kuin moottoritienopeutta hieman ylittävä henkilöauto. | Kaupunkivauhtia ajavalla kuorma-autolla on siis yhtä paljon liike-energiaa kuin henkilöautolla, joka ajaa hieman yli moottoritienopeuden. |
| 229 | **Kysytty:** oppilaan virhe ja sukeltajan mekaaninen energia $E_\text{mek}$ jouleina | **Kysytty:** opiskelijan virhe ja sukeltajan mekaaninen energia $E_\text{mek}$ jouleina |
| 230 | Oppilas sijoitti kaavaan syvyyden positiivisena lukuna ja sai positiivisen potentiaalienergian. | Opiskelija sijoitti kaavaan syvyyden positiivisena lukuna ja sai positiivisen potentiaalienergian. |
| 231 | Virhe: oppilas käytti syvyyttä positiivisena korkeutena, vaikka $h &lt; 0$ nollatason alapuolella. | Virhe: opiskelija käytti syvyyttä positiivisena korkeutena, vaikka $h &lt; 0$ nollatason alapuolella. |
| 232 | Oppilaan positiivinen tulos $1590\,\text{J}$ ei voi pitää paikkaansa, koska nollatason alapuolella potentiaalienergia pienentää mekaanista energiaa. | Opiskelijan positiivinen tulos $1590\,\text{J}$ ei voi pitää paikkaansa, koska nollatason alapuolella potentiaalienergia pienentää mekaanista energiaa. |

## fi/FY4/fy4-7/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 233 | Kun hänen nopeutensa rampin juurella kaksinkertaistuu arvosta $3{,}0\,\text{m/s}$ arvoon $6{,}0\,\text{m/s}$, hän nousee neljä kertaa korkeammalle. | Kun hänen nopeutensa rampin juurella kaksinkertaistuu arvosta $3{,}0\,\text{m/s}$ arvoon $6{,}0\,\text{m/s}$, hän nousee neljä kertaa niin korkealle. |
| 234 | Kolme kertaa korkeammalle, koska nopeus on kolminkertainen. | Kolme kertaa niin korkealle, koska nopeus on kolminkertainen. |
| 235 | Mallin arvoissa kärry nousee nopeudella $1{,}0\,\text{m/s}$ korkeudelle $0{,}051\,\text{m}$ ja nopeudella $3{,}0\,\text{m/s}$ korkeudelle $0{,}46\,\text{m}$, eli yhdeksän kertaa korkeammalle. Kuusi kertaa korkeammalle, koska nopeuden kerroin kaksinkertaistuu nousukorkeudessa: $3 \cdot 2 = 6$. | Mallin arvoissa kärry nousee nopeudella $1{,}0\,\text{m/s}$ korkeudelle $0{,}051\,\text{m}$ ja nopeudella $3{,}0\,\text{m/s}$ korkeudelle $0{,}46\,\text{m}$, eli yhdeksän kertaa niin korkealle. Kuusi kertaa niin korkealle, koska nopeuden kerroin kaksinkertaistuu nousukorkeudessa: $3 \cdot 2 = 6$. |
| 236 | Kolminkertaisella nopeudella kärry nousee kolme kertaa pidempään ja sen keskinopeus on kolminkertainen, joten korkeus on $3 \cdot 3 = 9$-kertainen. | Kolminkertaisella nopeudella kärryn nousu kestää kolme kertaa niin kauan, ja kärryn keskinopeus on kolminkertainen, joten korkeus on $3 \cdot 3 = 9$-kertainen. |
| 237 | Yhdeksän kertaa korkeammalle, koska nousukorkeus kasvaa nopeuden neliössä. | Yhdeksän kertaa niin korkealle, koska nousukorkeus kasvaa nopeuden neliössä. |
| 238 | Alle kolme kertaa korkeammalle, koska ramppi hidastaa nopeaa kärryä voimakkaammin. | Alle kolme kertaa niin korkealle, koska ramppi hidastaa nopeaa kärryä voimakkaammin. |
| 239 | Alkutila asettaa massaksi $m = 1{,}0\,\text{kg}$ ja loivan rampin ilman kitkaa ja lukitsee ne. | Paina *Alkutila*: massa on $m = 1{,}0\,\text{kg}$ ja ramppi on loiva ja kitkaton. Näitä ei voi muuttaa tässä kokeessa. |
| 240 | Kuinka monta kertaa korkeammalle kärry nousee nopeudella $3{,}0\,\text{m/s}$ kuin nopeudella $1{,}0\,\text{m/s}$? | Kuinka monta kertaa niin korkealle kärry nousee nopeudella $3{,}0\,\text{m/s}$ kuin nopeudella $1{,}0\,\text{m/s}$? |
| 241 | Kysytään, monta kertaa korkeammalle nopeampi kärry nousee: suurempi korkeus jaetaan pienemmällä. **Annettu:** taulukosta nousukorkeudet $h_1 = 0{,}051\,\text{m}$ nopeudella $v_1 = 1{,}0\,\text{m/s}$ ja $h_3 = 0{,}459\,\text{m}$ nopeudella $v_3 = 3{,}0\,\text{m/s}$; kitkaa ei ole, ja massa ja ramppi ovat samat ¶  ¶ **Kysytty:** korkeuksien suhde $\tfrac{h_3}{h_1}$ eli kuinka monta kertaa korkeammalle nopeampi kärry nousee (ei yksikköä) ¶  ¶ **Periaate:** Kokeessa muutettiin vain alkunopeutta, joten korkeuksien ero johtuu nopeudesta. | Kysytään, kuinka monta kertaa niin korkealle nopeampi kärry nousee kuin hitaampi: suurempi korkeus jaetaan pienemmällä. **Annettu:** taulukosta nousukorkeudet $h_1 = 0{,}051\,\text{m}$ nopeudella $v_1 = 1{,}0\,\text{m/s}$ ja $h_3 = 0{,}459\,\text{m}$ nopeudella $v_3 = 3{,}0\,\text{m/s}$; kitkaa ei ole, ja massa ja ramppi ovat samat ¶  ¶ **Kysytty:** korkeuksien suhde $\tfrac{h_3}{h_1}$ eli kuinka monta kertaa niin korkealle nopeampi kärry nousee kuin hitaampi (ei yksikköä) ¶  ¶ **Periaate:** Kokeessa muutettiin vain alkunopeutta, joten korkeuksien ero johtuu nopeudesta. |
| 242 | **Sijoitus:** $\dfrac{h_3}{h_1} = \dfrac{0{,}459\,\text{m}}{0{,}051\,\text{m}} \approx 9{,}0$ ¶  ¶ **Vastaus:** $9{,}0$ kertaa korkeammalle. | **Sijoitus:** $\dfrac{h_3}{h_1} = \dfrac{0{,}459\,\text{m}}{0{,}051\,\text{m}} \approx 9{,}0$ ¶  ¶ **Vastaus:** $9{,}0$ kertaa niin korkealle. |
| 243 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja kitkattoman rampin ja lukitsee ne. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja ramppi on kitkaton. Näitä ei voi muuttaa tässä kokeessa. |
| 244 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja loivan rampin ja lukitsee ne. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja ramppi on loiva. Näitä ei voi muuttaa tässä kokeessa. |
| 245 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$ ja loivan rampin ilman kitkaa ja lukitsee ne. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$ ja ramppi on loiva ja kitkaton. Näitä ei voi muuttaa tässä kokeessa. |
| 246 | Kerron, että kolminkertaisella nopeudella kärry nousi yhdeksän kertaa korkeammalle, eli nousukorkeus ja liike-energia kasvavat nopeuden neliössä. Kerron, että loivassa ja jyrkässä rampissa nousukorkeus ja paluunopeus olivat samat, joten painovoiman potentiaalienergia riippuu vain korkeudesta. Kerron, että kitkan kanssa kärry nousi matalammalle ja palasi hitaammin, koska osa mekaanisesta energiasta muuttui sisäenergiaksi. Sanon, että luvut ovat simulaation mallin arvoja. | Kerroin, että kolminkertaisella nopeudella kärry nousi yhdeksän kertaa niin korkealle, eli nousukorkeus ja liike-energia kasvavat nopeuden neliössä. Kerroin, että loivassa ja jyrkässä rampissa nousukorkeus ja paluunopeus olivat samat, joten painovoiman potentiaalienergia riippuu vain korkeudesta. Kerroin, että kitkan kanssa kärry nousi matalammalle ja palasi hitaammin, koska osa mekaanisesta energiasta muuttui sisäenergiaksi. Sanoin, että luvut ovat simulaation mallin arvoja. |
| 247 | Nopeutta ei korota toiseen, jolloin tulos on $18\,000\,\text{J}$. | Nopeutta ei koroteta toiseen, jolloin tulos on $18\,000\,\text{J}$. |
| 248 | Jousipyssyn jousi jännitetään ja pallo ammutaan. | Lelupyssyn jousi jännitetään, ja jousi ampuu pallon liikkeelle. |
| 249 | Kumpaan voimaan liittyy potentiaalienergia? | Liittyykö potentiaalienergia jousivoimaan, kitkaan, molempiin vai ei kumpaankaan? |
| 250 | Selitä alun ilmiö: miksi kaksi kertaa nopeampi rullalautailija nousee rampissa neljä kertaa korkeammalle? | Selitä alun ilmiö: miksi rullalautailija nousee rampissa neljä kertaa niin korkealle, kun hänen nopeutensa kaksinkertaistuu? |
| 251 | Sanon, että lautailijan liike-energia muuttuu nousussa potentiaalienergiaksi. Perustelen, että liike-energia $\tfrac{1}{2}\,m v^2$ on verrannollinen nopeuden neliöön, joten kaksinkertaisella nopeudella sitä on neljä kertaa enemmän. Perustelen, että potentiaalienergia $m g h$ on verrannollinen korkeuteen, joten nelinkertainen energia riittää nelinkertaiseen korkeuteen. Mainitsen oletuksen, että kitka ja ilmanvastus ovat pieniä. | Sanoin, että lautailijan liike-energia muuttuu nousussa potentiaalienergiaksi. Perustelin, että liike-energia $\tfrac{1}{2}\,m v^2$ on verrannollinen nopeuden neliöön, joten kaksinkertaisella nopeudella sitä on neljä kertaa niin paljon. Perustelin, että potentiaalienergia $m g h$ on verrannollinen korkeuteen, joten nelinkertainen energia riittää nelinkertaiseen korkeuteen. Mainitsin oletuksen, että kitka ja ilmanvastus ovat pieniä. |

## fi/FY4/fy4-7/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 252 | Kysy: miksi kaksi kertaa nopeampi rullalautailija nousee rampissa neljä kertaa korkeammalle? | Kysy: miksi rullalautailija nousee rampissa neljä kertaa niin korkealle, kun hänen nopeutensa kaksinkertaistuu? |

## fi/FY4/fy4-7/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 253 | > **Miksi** kaksi kertaa nopeampi rullalautailija nousee rampissa neljä kertaa korkeammalle? | > **Miksi** rullalautailija nousee rampissa neljä kertaa niin korkealle, kun hänen nopeutensa kaksinkertaistuu? |
| 254 | Kaksinkertaisella nopeudella kärry nousee siis neljä kertaa korkeammalle, ja siihen tarvitaan neljä kertaa niin paljon energiaa. **Liike-energia on verrannollinen nopeuden neliöön.** Massa ei muuta nousukorkeutta, mutta kaksi kertaa raskaamman kärryn nostaminen samalle korkeudelle vaatii kaksinkertaisen energian. | Kaksinkertaisella nopeudella kärry nousee siis neljä kertaa niin korkealle, ja siihen tarvitaan neljä kertaa niin paljon energiaa. **Liike-energia on verrannollinen nopeuden neliöön.** Massa ei muuta nousukorkeutta, mutta kaksi kertaa niin raskaan kärryn nostaminen samalle korkeudelle vaatii kaksinkertaisen energian. |
| 255 | - Potentiaalienergia liittyy konservatiiviseen voimaan, kuten painovoimaan tai jousivoimaan, joka palauttaa energian liike-energiaksi ja jonka energia riippuu vain paikasta, ei reitistä. | - Potentiaalienergia liittyy konservatiiviseen voimaan, kuten painovoimaan tai jousivoimaan. Konservatiivinen voima palauttaa energian liike-energiaksi, ja siihen liittyvä potentiaalienergia riippuu vain kappaleen paikasta, ei reitistä. |

## fi/FY4/fy4-8/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 256 | Oppilas ratkaisee tehtävän: | Opiskelija ratkaisee tehtävän: |
| 257 | Kuinka suuren työn kitka tekee laatikkoon?" ¶  ¶ Oppilaan ratkaisu: $$\begin{aligned} &W = -F_\mu h \\ &= -8{,}0\,\text{N} \cdot 1{,}5\,\text{m} \\ &= -12\,\text{J} \end{aligned}$$. Mikä oppilaan ratkaisussa on virheellistä? | Kuinka suuren työn kitka tekee laatikkoon?" ¶  ¶ Opiskelijan ratkaisu: $$\begin{aligned} &W = -F_\mu h \\ &= -8{,}0\,\text{N} \cdot 1{,}5\,\text{m} \\ &= -12\,\text{J} \end{aligned}$$. Mikä opiskelijan ratkaisussa on virheellistä? |
| 258 | Oppilaan etumerkki on oikein. | Opiskelijan etumerkki on oikein. |
| 259 | Oppilaat tutkivat heilurin energiaa valoportilla. | Opiskelijat tutkivat heilurin energiaa valoportilla. |
| 260 | Oppilaat määrittävät kitkavoiman kokeella. | Opiskelijat määrittävät kitkavoiman kokeella. |
| 261 | Paino ja tukivoima eivät ole ainoita voimia: kelkkaan vaikuttaa myös suuruudeltaan vakio kitka, joka on liikkeen suuntaa vastaan. | Painon ja tukivoiman lisäksi kelkkaan vaikuttaa kitka, jonka suuruus on vakio ja joka osoittaa liikettä vastaan. |
| 262 | Mihin auton liike-energia siirtyy tai miksi se muuttuu? d) Aineisto ilmoittaa, että kun auto törmää kiinteään esteeseen nopeudella $50\,\text{km/h}$, ihmiseen, jonka massa on $80\,\text{kg}$, vaikuttava törmäysvoima ”on $3\,000\,\text{kg}$”. | Mihin auton liike-energia siirtyy tai millaiseksi energiaksi se muuttuu? d) Aineistossa auto törmää kiinteään esteeseen nopeudella $50\,\text{km/h}$. Aineiston mukaan ihmiseen, jonka massa on $80\,\text{kg}$, vaikuttaa silloin törmäysvoima, joka ”on $3\,000\,\text{kg}$”. |
| 263 | Rinteen alapäästä hän liukuu vaakasuoralla lumella pysähtymiseen asti ja mittaa pysähtymiseen kuluneen matkan $s$. | Rinteen alapäästä hän liukuu vaakasuoralla lumella pysähtymiseen asti ja mittaa pysähtymismatkan $s$. |
| 264 | a) Laske pallon mekaaninen energia jokaisessa ylimmässä kohdassa sekä se osuus, jonka pallo säilyttää kustakin kimmahduksesta. | a) Laske pallon mekaaninen energia jokaisessa ylimmässä kohdassa sekä se osuus mekaanisesta energiasta, jonka pallo säilyttää kussakin kimmahduksessa. |

## fi/FY4/fy4-8/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 265 | Liike-energia on verrannollinen nopeuden neliöön, joten kaksinkertaisesta nopeudesta jarrutusmatka olisi nelinkertainen. | Liike-energia on verrannollinen nopeuden neliöön, joten kaksinkertaisella nopeudella jarrutusmatka olisi nelinkertainen. |
| 266 | **Kysytty:** mikä oppilaan ratkaisussa on virheellistä | **Kysytty:** mikä opiskelijan ratkaisussa on virheellistä |
| 267 | **Mallivastaus:** Oppilas on kertonut kitkavoiman lankun päiden korkeuserolla, vaikka kitkan työhön tarvitaan laatikon kulkema matka pitkin lankkua. | **Mallivastaus:** Opiskelija on kertonut kitkavoiman lankun päiden korkeuserolla, vaikka kitkan työhön tarvitaan laatikon kulkema matka pitkin lankkua. |
| 268 | Oppilaan tulos $-12\,\text{J}$ on itseisarvoltaan liian pieni. | Opiskelijan tulos $-12\,\text{J}$ on itseisarvoltaan liian pieni. |
| 269 | Suora kulkee origon kautta, joten sen kulmakerroin saadaan yhdestä suoralta luettavasta pisteestä: suora kulkee pisteiden joukon lomassa pisteen $(0{,}30\,\text{m};\ 5{,}86\,\text{m}^2/\text{s}^2)$ kautta, joten kulmakerroin on $k = 5{,}86\,\text{m}^2/\text{s}^2 : 0{,}30\,\text{m} = 19{,}53\,\text{m/s}^2$. | Suora kulkee origon kautta, joten sen kulmakerroin saadaan yhdestä suoralta luettavasta pisteestä: suora kulkee mittauspisteiden välistä ja pisteen $(0{,}30\,\text{m};\ 5{,}86\,\text{m}^2/\text{s}^2)$ kautta, joten kulmakerroin on $k = 5{,}86\,\text{m}^2/\text{s}^2 : 0{,}30\,\text{m} = 19{,}53\,\text{m/s}^2$. |
| 270 | Yksittäinen mittaus antaa samaa suuruusluokkaa: $h = 0{,}30\,\text{m}$ ja $v = 2{,}41\,\text{m/s}$ antavat $g = v^2 : (2h) = 9{,}68\,\text{m/s}^2$. | Yksittäinen mittaus antaa saman suuruusluokan tuloksen: $h = 0{,}30\,\text{m}$ ja $v = 2{,}41\,\text{m/s}$ antavat $g = v^2 : (2h) = 9{,}68\,\text{m/s}^2$. |
| 271 | Yksittäisestä mittauksesta saadaan samaa: $v_0 = 2{,}0\,\text{m/s}$ antaa $F_\mu = m v_0^2 : (2s) = 0{,}50 \cdot 4{,}0 : 1{,}76\,\text{N} = 1{,}14\,\text{N}$. | Yksittäinen mittaus antaa lähes saman tuloksen: $v_0 = 2{,}0\,\text{m/s}$ antaa $F_\mu = m v_0^2 : (2s) = 0{,}50 \cdot 4{,}0 : 1{,}76\,\text{N} = 1{,}14\,\text{N}$. |
| 272 | **Kysytty:** a) auton liike-energia $E_\text{k}$ kolmella nopeudella; b) perustelu aineiston väitteelle ja liike-energioiden suhde; c) mihin auton liike-energia siirtyy tai miksi se muuttuu; d) ihmisen pysähtymismatka $s$ yksikössä $\text{m}$; e) miksi liike-energia ei yksin ennusta henkilövahinkoja | **Kysytty:** a) auton liike-energia $E_\text{k}$ kolmella nopeudella; b) perustelu aineiston väitteelle ja liike-energioiden suhde; c) mihin auton liike-energia siirtyy tai millaiseksi energiaksi se muuttuu; d) ihmisen pysähtymismatka $s$ yksikössä $\text{m}$; e) miksi liike-energia ei yksin ennusta henkilövahinkoja |
| 273 | Pieni osa siirtyy ääneen ja irtoavien osien liike-energiaksi. | Pieni osa muuttuu äänen energiaksi ja irtoavien osien liike-energiaksi. |

## fi/FY4/fy4-8/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 274 | Liike-energia on verrannollinen nopeuden neliöön, joten kaksinkertainen nopeus antaa $2^2 = 4$ kertaa suuremman liike-energian (luku *Liike-energia, potentiaalienergia ja mekaaninen energia*). | Liike-energia on verrannollinen nopeuden neliöön, joten kaksinkertainen nopeus antaa $2^2 = 4$ kertaa niin suuren liike-energian (luku *Liike-energia, potentiaalienergia ja mekaaninen energia*). |
| 275 | Raskaammalla vaunulla on alussa kaksinkertainen potentiaalienergia, ja sen liikuttamiseen tarvitaan kaksinkertainen liike-energia. | Raskaammalla vaunulla on alussa kaksinkertainen potentiaalienergia, mutta se tarvitsee samaan nopeuteen myös kaksinkertaisen liike-energian. |
| 276 | Kevyttä vaunua on helpompi kiihdyttää, mutta sitä myös kiihdyttää pienempi paino. | Kevyttä vaunua on helpompi kiihdyttää, mutta myös sitä kiihdyttävä paino on pienempi. |
| 277 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$ ja kaarevan radan ilman vastusvoimaa. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$ ja rata on kaareva, eikä vastusvoimaa ole. |
| 278 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$, massan $400\,\text{kg}$ ja kaarevan radan. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$, massa on $400\,\text{kg}$ ja rata on kaareva. |
| 279 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$, massan $400\,\text{kg}$ ja vastusvoiman $0\,\text{N}$. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$, massa on $400\,\text{kg}$ ja vastusvoima on $0\,\text{N}$. |
| 280 | Vastaus kertoo, että ilman vastusvoimaa vaunu nousi lähtökorkeudelle eli mekaaninen energia säilyi. Vastaus kertoo, että vastusvoiman kanssa mekaaninen energia pieneni tulon $F_\text{vast}\,s$ verran, ja käyttää omaa simulaation lukemien riviä. Vastaus selittää massan merkityksettömyyden sillä, että sekä potentiaalienergia että liike-energia ovat verrannollisia massaan. Vastaus kertoo, että hävinnyt mekaaninen energia muuttui sisäenergiaksi eikä kadonnut. | Kerroin, että ilman vastusvoimaa vaunu nousi lähtökorkeudelle eli mekaaninen energia säilyi. Kerroin, että vastusvoiman kanssa mekaaninen energia pieneni tulon $F_\text{vast}\,s$ verran, ja käytin omaa simulaation lukemien riviä. Perustelin, ettei massa vaikuta nopeuteen: sekä potentiaalienergia että liike-energia ovat verrannollisia massaan. Kerroin, että mekaanista energiaa muuttui sisäenergiaksi eikä energiaa kadonnut. |
| 281 | Hävinnyt mekaaninen energia muuttui pyörien, kiskojen ja ilman sisäenergiaksi. | Vastusvoiman tekemän työn verran mekaanista energiaa muuttui pyörien, kiskojen ja ilman sisäenergiaksi. |
| 282 | Ylös heitetty pallo nousee korkeammalle, mutta sen liike-energia muuttuu ensin potentiaalienergiaksi ja takaisin. | Ylös heitetty pallo nousee korkeammalle, mutta sen liike-energia muuttuu ensin potentiaalienergiaksi ja sitten takaisin liike-energiaksi. |
| 283 | Vastaus kertoo, että ketjuhissin tekemä työ antaa junalle sen mekaanisen energian ja että sen jälkeen mikään ei lisää sitä. Vastaus kertoo, että ilman häviöitä juna pääsisi enintään lähtökorkeudelle, koska mekaaninen energia säilyy, ja että myöhemmän mäen on oltava tätä matalampi, jotta huipulla jää liike-energiaa. Vastaus kertoo, että vierimisvastus ja ilmanvastus tekevät negatiivista työtä, joka kasvaa kuljetun matkan mukana, joten mekaaninen energia pienenee koko ajan. Vastaus kertoo, että mekaaninen energia muuttuu sisäenergiaksi eikä katoa. | Kerroin, että ketjuhissin tekemä työ antaa junalle sen mekaanisen energian ja että sen jälkeen mikään ei lisää sitä. Kerroin, että ilman häviöitä juna pääsisi enintään lähtökorkeudelle, koska mekaaninen energia säilyy, ja että myöhemmän mäen on oltava tätä matalampi, jotta huipulla jää liike-energiaa. Kerroin, että vierimisvastus ja ilmanvastus tekevät negatiivista työtä, joka kasvaa kuljetun matkan mukana, joten mekaaninen energia pienenee koko ajan. Kerroin, että mekaaninen energia muuttuu sisäenergiaksi eikä katoa. |

## fi/FY4/fy4-8/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 284 | Potentiaalienergia $mgh$ ja liike-energia $\tfrac12 mv^2$ vaihtavat muotoaan. | Potentiaalienergia $mgh$ ja liike-energia $\tfrac12 mv^2$ muuttuvat toisikseen. |
| 285 | Oppilaat piirtävät ensin itse voimakuvion. | Opiskelijat piirtävät ensin itse voimakuvion. |

## fi/FY4/fy4-8/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 286 | Kaikki vaunuun vaikuttavat voimat eivät muuta sen energiaa. Paino tekee työtä, kun vaunu laskee tai nousee, ja juuri tämä työ muuttaa potentiaalienergiaa liike-energiaksi ja takaisin. | Vain osa vaunuun vaikuttavista voimista muuttaa sen energiaa. Paino tekee työtä, kun vaunu laskee tai nousee, ja juuri tämä työ muuttaa potentiaalienergiaa liike-energiaksi tai liike-energiaa potentiaalienergiaksi. |
| 287 | Kaksi vaunua, joista toinen on kaksi kertaa raskaampi, lähtee levosta saman mäen huipulta kitkattomalle radalle. | Kaksi vaunua, joista toinen on kaksi kertaa niin raskas kuin toinen, lähtee levosta saman mäen huipulta kitkattomalle radalle. |
| 288 | Painon eli painovoiman ja kitkan eron muistat luvusta *Liike-energia, potentiaalienergia ja mekaaninen energia*: paino on **konservatiivinen voima**. | Luvusta *Liike-energia, potentiaalienergia ja mekaaninen energia* muistat, miten paino eli painovoima ja kitka eroavat toisistaan: paino on **konservatiivinen voima**. |

## fi/FY4/fy4-9/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 289 | Vastauslaatikkoon liikemäärän suuruus. | Kirjoita vastauslaatikkoon liikemäärän suuruus. |
| 290 | Vastauslaatikkoon keskimääräinen voima. | Kirjoita vastauslaatikkoon keskimääräinen voima. |
| 291 | Vastauslaatikkoon b-kohdan tulos. | Kirjoita vastauslaatikkoon b-kohdan tulos. |
| 292 | Vastauslaatikkoon nopeuden muutoksen suuruus. | Kirjoita vastauslaatikkoon nopeuden muutoksen suuruus. |
| 293 | Pysähtymisaika on $0{,}05\,\text{s}$, sata kertaa lyhyempi. | Pysähtymisaika on $0{,}05\,\text{s}$, vain sadasosa tästä. |
| 294 | Pysähtymisaika on $0{,}05\,\text{s}$, kymmenen kertaa lyhyempi. | Pysähtymisaika on $0{,}05\,\text{s}$, vain kymmenesosa tästä. |
| 295 | Aika on kymmenen kertaa liian lyhyt, ja voima tulee kymmenkertaiseksi. Mikä päättely tuottaa vastauksesi? | Aika on vain kymmenesosa oikeasta, ja voima tulee kymmenkertaiseksi. Miten päättelit vastauksesi? |
| 296 | Kiihtyvyys on noin $89\,\text{m/s}^2$ ja $ma \approx 6{,}2\cdot10^{3}\,\text{N}$, noin yhdeksän kertaa paino. | Kiihtyvyys on noin $89\,\text{m/s}^2$ ja $ma \approx 6{,}2\cdot10^{3}\,\text{N}$, joten voima on noin yhdeksänkertainen painoon verrattuna. |
| 297 | Aika vaikuttaa: sama liikemäärä $310\,\text{kg}\cdot\text{m/s}$ pysähtyy ajassa $0{,}5\,\text{s}$ voimalla $620\,\text{N}$ mutta ajassa $0{,}05\,\text{s}$ voimalla $6{,}2\cdot10^{3}\,\text{N}$. | Aika vaikuttaa: sama liikemäärä $310\,\text{kg}\cdot\text{m/s}$ pienenee nollaan ajassa $0{,}5\,\text{s}$ voimalla $620\,\text{N}$ mutta ajassa $0{,}05\,\text{s}$ voimalla $6{,}2\cdot10^{3}\,\text{N}$. |
| 298 | Vastauslaatikkoon b-kohdan tulos. | Kirjoita vastauslaatikkoon b-kohdan tulos. |

## fi/FY4/fy4-9/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 299 | **Järkevyys:** Pallon paino on vain $$\begin{aligned} &0{,}046\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 0{,}45\,\text{N} \end{aligned}$$, joten mailan voima on yli $10\,000$ kertaa suurempi ja painon jättäminen huomiotta oli perusteltua. | **Järkevyys:** Pallon paino on vain $$\begin{aligned} &0{,}046\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 0{,}45\,\text{N} \end{aligned}$$, joten mailan voima on yli $10\,000$-kertainen painoon verrattuna ja painon jättäminen huomiotta oli perusteltua. |
| 300 | **Järkevyys:** Aika on $80 : 6{,}0 \approx 13$ kertaa pidempi, joten voima on noin $13$ kertaa pienempi: $67\,\text{N} : 5{,}0\,\text{N} \approx 13$. | **Järkevyys:** Aika on $80 : 6{,}0 \approx 13$-kertainen, joten metallipuskurin voima on noin $13$ kertaa niin suuri kuin vaahtomuovipuskurin: $67\,\text{N} : 5{,}0\,\text{N} \approx 13$. |
| 301 | c) Sama liikemäärän muutos pysäytettiin ajassa $\Delta t_\text{e} = 0{,}025\,\text{s}$: $F_\text{ka} = \dfrac{981\,\text{N}\cdot\text{s}}{0{,}025\,\text{s}} = 39\,240\,\text{N}$. | c) Sama liikemäärän muutos tapahtuu ajassa $\Delta t_\text{e} = 0{,}025\,\text{s}$: $F_\text{ka} = \dfrac{981\,\text{N}\cdot\text{s}}{0{,}025\,\text{s}} = 39\,240\,\text{N}$. |
| 302 | Järkevyys: raekiven paino on $0{,}020\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 0{,}20\,\text{N}$, noin $2000$ kertaa pienempi kuin katon voima, joten painon jättäminen huomiotta oli perusteltua. | Järkevyys: raekiven paino on $0{,}020\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 0{,}20\,\text{N}$, ja katon voima on noin $2000$ kertaa niin suuri, joten painon jättäminen huomiotta oli perusteltua. |
| 303 | Massa on yhtälössä $m = \dfrac{F\,\Delta t}{\Delta v}$ tulo ja osamäärä. | Massan yhtälössä $m = \dfrac{F\,\Delta t}{\Delta v}$ on vain tulo ja osamäärä. |
| 304 | Voima on yhdeksänkertainen paino ($mg \approx 690\,\text{N}$). | Voima on noin yhdeksänkertainen painoon verrattuna ($mg \approx 690\,\text{N}$). |

## fi/FY4/fy4-9/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 305 | Alkutila valitsee $1{,}0\,\text{kg}$:n kärryn, alkunopeuden $2{,}0\,\text{m/s}$ ja muovautuvan puskurin, johon kärry pysähtyy. | Paina *Alkutila*: kärryn massa on $1{,}0\,\text{kg}$, alkunopeus on $2{,}0\,\text{m/s}$ ja puskuri on muovautuva, joten kärry pysähtyy siihen. |
| 306 | Alkutila valitsee $1{,}0\,\text{kg}$:n kärryn, alkunopeuden $2{,}0\,\text{m/s}$ ja keskikovan puskurin. | Paina *Alkutila*: kärryn massa on $1{,}0\,\text{kg}$, alkunopeus on $2{,}0\,\text{m/s}$ ja puskuri on keskikova. |
| 307 | Alkutila valitsee alkunopeuden $2{,}0\,\text{m/s}$, keskikovan puskurin ja pysähtyvän kärryn. | Paina *Alkutila*: alkunopeus on $2{,}0\,\text{m/s}$, puskuri on keskikova ja kärry pysähtyy siihen. |
| 308 |  | Paina joka kerta *Käynnistä* ja kirjaa mittaus, kun kärry on pysähtynyt. |
| 309 | Vastaus kertoo, että impulssi oli joka ajossa yhtä suuri kuin kärryn liikemäärän muutos, ja käyttää omaa simulaation lukemien riviä. Vastaus kertoo, että puskurin kovuus ei muuttanut impulssia, koska liikemäärän muutos oli sama. Vastaus kertoo, että pehmeä puskuri pidensi törmäysaikaa ja pienensi suurinta voimaa. Vastaus kertoo, että kimpoaminen kaksinkertaisti liikemäärän muutoksen ja siksi myös impulssin. | Kerroin, että impulssi oli joka ajossa yhtä suuri kuin kärryn liikemäärän muutos, ja käytin omaa simulaation lukemien riviä. Kerroin, että puskurin kovuus ei muuttanut impulssia, koska liikemäärän muutos oli sama. Kerroin, että pehmeä puskuri pidensi törmäysaikaa ja pienensi suurinta voimaa. Kerroin, että kimpoaminen kaksinkertaisti liikemäärän muutoksen ja siksi myös impulssin. |
| 310 | Neljä kertaa pidempi aika antoi neljäsosan voimasta. | Nelinkertainen aika antoi neljäsosan voimasta. |
| 311 | Kymmenen kertaa lyhyempi aika antaisi kymmenkertaisen voiman. | Kymmenesosa ajasta antaisi kymmenkertaisen voiman. |
| 312 | Vastaus kertoo, että hyppääjä osuu kumpaankin alustaan samalla nopeudella ja pysähtyy, joten liikemäärän muutos on sama. Vastaus kertoo, että impulssiperiaatteen mukaan hyppääjään kohdistuvan kokonaisvoiman impulssi on silloin sama. Vastaus kertoo, että patja painuu kasaan ja pidentää pysähtymisaikaa. Vastaus päättelee impulssista $I = F\,\Delta t$, että pidempi aika tarkoittaa pienempää keskimääräistä voimaa, eikä väitä patjan pienentävän impulssia. | Kerroin, että hyppääjä osuu kumpaankin alustaan samalla nopeudella ja pysähtyy, joten liikemäärän muutos on sama. Kerroin, että impulssiperiaatteen mukaan hyppääjään kohdistuvan kokonaisvoiman impulssi on silloin sama. Kerroin, että patja painuu kasaan ja pidentää pysähtymisaikaa. Päättelin impulssista $I = F\,\Delta t$, että pidempi aika tarkoittaa pienempää keskimääräistä voimaa, enkä väittänyt patjan pienentävän impulssia. |
| 313 | Paksu patja painuu kasaan kymmenien senttimetrien matkalta, ja pysähtyminen kestää monta kertaa kauemmin. | Paksu patja painuu kasaan kymmenien senttimetrien matkalta, ja pysähtyminen kestää paljon kauemmin. |

## fi/FY4/fy4-9/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 314 | **C** yhtä suuren | **C** kumpikin yhtä suuren |
| 315 | Anna oppilaiden valita positiivinen suunta ennen ratkaisua. | Anna opiskelijoiden valita positiivinen suunta ennen ratkaisua. |
| 316 | Järkevyys: pallon paino on noin $0{,}57\,\text{N}$, noin $1500$ kertaa pienempi. | Järkevyys: pallon paino on noin $0{,}57\,\text{N}$, ja mailan voima on noin $1500$ kertaa niin suuri. |

## fi/FY4/fy4-9/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 317 | Paksu patja painuu kasaan kymmenien senttimetrien matkalta, joten pysähtyminen kestää monta kertaa kauemmin kuin kovalla maalla, jossa keho pysähtyy muutamassa senttimetrissä. | Paksu patja painuu kasaan kymmenien senttimetrien matkalta, joten pysähtyminen kestää monta kertaa niin kauan kuin kovalla maalla, jossa keho pysähtyy muutamassa senttimetrissä. |
| 318 | Sanoin: kappaleen liikemäärä muuttuu yhtä paljon kuin kokonaisvoima antaa sille impulssia. | Sanoin: kappaleen liikemäärän muutos on yhtä suuri kuin kokonaisvoiman sille antama impulssi. |
| 319 | **Järkevyys.** Pallon paino on $0{,}058\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 0{,}57\,\text{N}$, noin $1500$ kertaa pienempi kuin mailan voima, joten painon jättäminen huomiotta oli perusteltua. | **Järkevyys.** Pallon paino on $0{,}058\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 0{,}57\,\text{N}$, ja mailan voima on noin $1500$ kertaa niin suuri, joten painon jättäminen huomiotta oli perusteltua. |

## fi/FY4/fy4-10/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 320 | Kuinka suuri on osuman kohteena olleen pallon nopeus törmäyksen jälkeen? | Kuinka suuri on aluksi levossa olleen pallon nopeus törmäyksen jälkeen? |
| 321 | Vastauslaatikkoon tulee osan c) osuus prosentteina. | Vastauslaatikkoon tulee kohdan c) osuus prosentteina. |
| 322 | Vaunujen nopeudet törmäyksen molemmin puolin | Vaunujen nopeudet ennen törmäystä ja sen jälkeen |
| 323 | Vastauslaatikkoon tulee osan c) tulos. | Vastauslaatikkoon tulee kohdan c) tulos. |
| 324 | Oppilas ratkaisee tehtävän: ilmatyynyradalla $0{,}60\,\text{kg}$:n vaunu liikkuu oikealle nopeudella $0{,}80\,\text{m/s}$ ja $0{,}20\,\text{kg}$:n vaunu vasemmalle nopeudella $0{,}40\,\text{m/s}$. | Opiskelija ratkaisee tehtävän: ilmatyynyradalla $0{,}60\,\text{kg}$:n vaunu liikkuu oikealle nopeudella $0{,}80\,\text{m/s}$ ja $0{,}20\,\text{kg}$:n vaunu vasemmalle nopeudella $0{,}40\,\text{m/s}$. |
| 325 | Oppilaan ratkaisu: $v' = \dfrac{0{,}60 \cdot 0{,}80 + 0{,}20 \cdot 0{,}40}{0{,}60 + 0{,}20}\,\text{m/s}$ $= 0{,}70\,\text{m/s}$. | Opiskelijan ratkaisu: $v' = \dfrac{0{,}60 \cdot 0{,}80 + 0{,}20 \cdot 0{,}40}{0{,}60 + 0{,}20}\,\text{m/s}$ $= 0{,}70\,\text{m/s}$. |
| 326 | Oppilas laskee vaunun B nopeuden törmäyksen jälkeen, kun oikealle on positiivinen suunta. | Opiskelija laskee vaunun B nopeuden törmäyksen jälkeen, kun oikealle on positiivinen suunta. |
| 327 | Jos rivin luulee virheelliseksi, ajattelee, että myös levossa olevalla vaunulla olisi liikemäärää. | Rivi voi näyttää virheelliseltä, jos ajattelee, että myös levossa olevalla vaunulla olisi liikemäärää. |
| 328 | Jos rivin luulee virheelliseksi, ajattelee, että kimpoamisessa pitäisi käyttää liike-energiaa eikä liikemäärää. | Rivi voi näyttää virheelliseltä, jos ajattelee, että kimpoamisessa pitäisi käyttää liike-energiaa eikä liikemäärää. |
| 329 | Jos rivin luulee virheelliseksi, ajattelee, että miinusmerkin pitäisi olla plusmerkki, vaikka kimpoamisen etumerkki kuuluu nopeuteen $v_\text{A}'$ rivillä 3. | Rivi voi näyttää virheelliseltä, jos ajattelee, että miinusmerkin pitäisi olla plusmerkki, vaikka kimpoamisen etumerkki kuuluu nopeuteen $v_\text{A}'$ rivillä 3. |
| 330 | Autot jäivät kiinni toisiinsa ja liukuivat yhdessä jarrutusjäljen mukaisesti $8{,}0\,\text{m}$ pysähtymiseen. | Autot jäivät kiinni toisiinsa ja liukuivat jarrutusjäljen mukaan yhdessä $8{,}0\,\text{m}$ ennen pysähtymistään. |
| 331 | Vastauslaatikkoon tulee osan b) tulos yksikössä $\text{km/h}$. | Vastauslaatikkoon tulee kohdan b) tulos yksikössä $\text{km/h}$. |
| 332 | Oppilaat tutkivat kitkan vaikutusta törmäykseen. | Opiskelijat tutkivat kitkan vaikutusta törmäykseen. |
| 333 | Oppilas laski ensimmäisen mittauspisteen avulla kokonaisliikemäärän törmäyksen jälkeen ja päätteli, ettei liikemäärä säily. | Opiskelija laski ensimmäisen mittauspisteen avulla kokonaisliikemäärän törmäyksen jälkeen ja päätteli, ettei liikemäärä säily. |
| 334 | Mikä oppilaan päättelyssä oli vialla? Vastauslaatikkoon tulee osan b) kitkavoima. | Mikä opiskelijan päättelyssä oli vialla? Vastauslaatikkoon tulee kohdan b) kitkavoima. |

## fi/FY4/fy4-10/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 335 | **Järkevyys:** Kivääri on $6400$ kertaa niin raskas kuin luoti, joten sen nopeus on $6400$ kertaa pienempi: $$\begin{aligned} &180\,\text{m/s} : 6400 \\ &\approx 0{,}028\,\text{m/s} \end{aligned}$$. | **Järkevyys:** Kivääri on $6400$ kertaa niin raskas kuin luoti, joten sen nopeus saadaan jakamalla luodin nopeus luvulla $6400$: $$\begin{aligned} &180\,\text{m/s} : 6400 \\ &\approx 0{,}028\,\text{m/s} \end{aligned}$$. |
| 336 | Liike-energiaa ei voi käyttää törmäyksen yli, koska törmäys on kimmoton. | Liike-energian ei voi olettaa säilyvän törmäyksessä, koska törmäys on kimmoton. |
| 337 | **Järkevyys:** Astronautti on $40$ kertaa niin raskas kuin työkalu, joten hänen nopeutensa on $40$ kertaa pienempi: $4{,}0\,\text{m/s} : 40 = 0{,}10\,\text{m/s}$. | **Järkevyys:** Astronautti on $40$ kertaa niin raskas kuin työkalu, joten hänen nopeutensa saadaan jakamalla työkalun nopeus luvulla $40$: $4{,}0\,\text{m/s} : 40 = 0{,}10\,\text{m/s}$. |
| 338 | Väite, että liike-energia säilyy ja liikemäärä pienenee, on päinvastoin kuin oikein: täysin kimmottomassa törmäyksessä liikemäärä säilyy ja liike-energia pienenee. | Väite, että liike-energia säilyy ja liikemäärä pienenee, on päinvastainen kuin oikea väite: täysin kimmottomassa törmäyksessä liikemäärä säilyy ja liike-energia pienenee. |
| 339 | **Järkevyys:** Luistelija on $35 : 2{,}0 = 17{,}5$ kertaa niin raskas kuin pallo, joten hänen nopeutensa on $17{,}5$ kertaa pienempi: $6{,}0\,\text{m/s} : 17{,}5 = 0{,}34\,\text{m/s}$. | **Järkevyys:** Luistelija on $35 : 2{,}0 = 17{,}5$ kertaa niin raskas kuin pallo, joten hänen nopeutensa saadaan jakamalla pallon nopeus luvulla $17{,}5$: $6{,}0\,\text{m/s} : 17{,}5 = 0{,}34\,\text{m/s}$. |
| 340 | **Annettu:** $m_1 = 0{,}60\,\text{kg}$, $v_1 = +0{,}80\,\text{m/s}$ (oikealle), $m_2 = 0{,}20\,\text{kg}$, $v_2 = -0{,}40\,\text{m/s}$ (vasemmalle); vaunut jäävät kiinni toisiinsa; oppilaan tulos $0{,}70\,\text{m/s}$ **Kysytty:** oppilaan virhe ja oikea yhteinen nopeus $v'$ etumerkkeineen yksikössä $\text{m/s}$ | **Annettu:** $m_1 = 0{,}60\,\text{kg}$, $v_1 = +0{,}80\,\text{m/s}$ (oikealle), $m_2 = 0{,}20\,\text{kg}$, $v_2 = -0{,}40\,\text{m/s}$ (vasemmalle); vaunut jäävät kiinni toisiinsa; opiskelijan tulos $0{,}70\,\text{m/s}$ **Kysytty:** opiskelijan virhe ja oikea yhteinen nopeus $v'$ etumerkkeineen yksikössä $\text{m/s}$ |
| 341 | **Mallivastaus virheestä:** Oppilas unohti vasemmalle liikkuvan vaunun nopeuden etumerkin ja laski sen liikemäärän positiivisena, vaikka vaunu liikkuu vastakkaiseen suuntaan kuin positiivinen suunta. | **Mallivastaus virheestä:** Opiskelija unohti vasemmalle liikkuvan vaunun nopeuden etumerkin ja laski sen liikemäärän positiivisena, vaikka vaunu liikkuu vastakkaiseen suuntaan kuin positiivinen suunta. |
| 342 | Oppilaan tulos on liian suuri, ja se vastaisi tilannetta, jossa molemmat vaunut liikkuvat oikealle. | Opiskelijan tulos on liian suuri, ja se vastaisi tilannetta, jossa molemmat vaunut liikkuvat oikealle. |
| 343 | **Kysytty:** mikä oppilaan laskun riveistä on väärin, kun lasketaan vaunun B nopeus $v_\text{B}'$ törmäyksen jälkeen ja oikealle on positiivinen suunta | **Kysytty:** mikä opiskelijan laskun riveistä on väärin, kun lasketaan vaunun B nopeus $v_\text{B}'$ törmäyksen jälkeen ja oikealle on positiivinen suunta |
| 344 | Oikealla tuloksella se on $$\begin{aligned} &0{,}50\,\text{kg} \cdot 0{,}60\,\text{m/s} \\ &= 0{,}30\,\text{kg}\cdot\text{m/s} \end{aligned}$$, oppilaan tuloksella vain $0{,}18\,\text{kg}\cdot\text{m/s}$, mikä on mahdotonta. | Oikealla tuloksella se on $$\begin{aligned} &0{,}50\,\text{kg} \cdot 0{,}60\,\text{m/s} \\ &= 0{,}30\,\text{kg}\cdot\text{m/s} \end{aligned}$$, opiskelijan tuloksella vain $0{,}18\,\text{kg}\cdot\text{m/s}$, mikä on mahdotonta. |
| 345 | Vain kitka tekee työtä, joten energiaperiaatteen mukaan liike-energia muuttuu kitkan tekemäksi työksi. | Vain kitka tekee työtä, joten energiaperiaatteen mukaan liike-energian pieneneminen on yhtä suuri kuin kitkan tekemän työn itseisarvo. |
| 346 | Autot jäävät kiinni toisiinsa, joten törmäys on täysin kimmoton, eikä liike-energiaa voi käyttää törmäyksen yli. **Kaava:** Liukumisessa liike-energia muuttuu kitkan tekemäksi työksi: $E_\text{k} = W$, missä $E_\text{k} = \tfrac12 mv^2$, $W = F_\mu s$, $F_\mu = \mu N$ ja $N = (m_\text{A} + m_\text{B})\,g$, joten $\tfrac12 (m_\text{A} + m_\text{B})\,v'^2 = \mu\,(m_\text{A} + m_\text{B})\,g\,s$ ja $v' = \sqrt{2 \mu g s}$. | Autot jäävät kiinni toisiinsa, joten törmäys on täysin kimmoton eikä liike-energian voi olettaa säilyvän siinä. **Kaava:** Liukumisessa liike-energian pieneneminen on yhtä suuri kuin kitkan tekemän työn itseisarvo: $E_\text{k} = W$, missä $E_\text{k} = \tfrac12 mv^2$, $W = F_\mu s$, $F_\mu = \mu N$ ja $N = (m_\text{A} + m_\text{B})\,g$, joten $\tfrac12 (m_\text{A} + m_\text{B})\,v'^2 = \mu\,(m_\text{A} + m_\text{B})\,g\,s$ ja $v' = \sqrt{2 \mu g s}$. |
| 347 | Malli on karkea, koska se olettaa kitkakertoimen vakioksi ja jättää huomiotta esimerkiksi sen, että auto A on voinut jarruttaa ennen törmäystä, jolloin sen todellinen nopeus oli ollut tulosta suurempi. | Malli on karkea, koska se olettaa kitkakertoimen vakioksi ja jättää huomiotta esimerkiksi sen, että auto A on voinut jarruttaa ennen törmäystä, jolloin sen todellinen nopeus olisi ollut tulosta suurempi. |
| 348 | Liikemäärän säilymislakia voi käyttää vain törmäyksen yli, joten tarvitaan nopeus heti törmäyksen jälkeen, ei myöhemmän hetken nopeus. | Liikemäärän säilymislakia voi soveltaa vain itse törmäykseen, joten tarvitaan nopeus heti törmäyksen jälkeen, ei myöhemmän hetken nopeus. |
| 349 | Oppilaan käyttämä ensimmäinen mittauspiste antaisi $$\begin{aligned} &0{,}60 \cdot 0{,}88\,\text{kg}\cdot\text{m/s} \\ &= 0{,}528\,\text{kg}\cdot\text{m/s} \end{aligned}$$, mikä on $12\,\%$ liian pieni. | Opiskelijan käyttämä ensimmäinen mittauspiste antaisi $$\begin{aligned} &0{,}60 \cdot 0{,}88\,\text{kg}\cdot\text{m/s} \\ &= 0{,}528\,\text{kg}\cdot\text{m/s} \end{aligned}$$, mikä on $12\,\%$ liian pieni. |
| 350 | **Mallivastaus virheestä:** Oppilaan päättely oli väärin, koska ensimmäinen mittauspiste on hetkellä $0{,}06\,\text{s}$ törmäyksen jälkeen, ja siihen mennessä kitka on jo ehtinyt hidastaa vaunuja. | **Mallivastaus virheestä:** Opiskelijan päättely oli väärin, koska ensimmäinen mittauspiste on hetkellä $0{,}06\,\text{s}$ törmäyksen jälkeen, ja siihen mennessä kitka on jo ehtinyt hidastaa vaunuja. |
| 351 | Oppilaan havaitsema liikemäärän pieneneminen johtui kitkan impulssista mittausvälillä, ei itse törmäyksestä. | Opiskelijan havaitsema liikemäärän pieneneminen johtui kitkan impulssista mittausvälillä, ei itse törmäyksestä. |
| 352 | **Kuvaajan lukeminen:** Törmäyshetkellä $2{,}0\,\text{s}$ nopeudet vaihtuvat. | **Kuvaajan lukeminen:** Törmäyshetkellä $2{,}0\,\text{s}$ nopeudet muuttuvat. |
| 353 | **Järkevyys:** Liike-energiasta $0{,}054\,\text{J}$ muuttuu $0{,}036\,\text{J}$ eli kaksi kolmasosaa, mikä sopii täysin kimmottomaan törmäykseen (yhteen jäävät kappaleet menettävät massojen suhteessa $$\begin{aligned} &m_\text{B}/(m_\text{A} + m_\text{B}) \\ &= 0{,}60/0{,}90 \end{aligned}$$ liike-energiasta). | **Järkevyys:** Liike-energiasta $0{,}054\,\text{J}$ muuttuu $0{,}036\,\text{J}$ eli kaksi kolmasosaa, mikä sopii täysin kimmottomaan törmäykseen (kun kappaleet jäävät yhteen, liike-energiasta muuttuu muuksi energiaksi osuus $$\begin{aligned} &m_\text{B}/(m_\text{A} + m_\text{B}) \\ &= 0{,}60/0{,}90 \end{aligned}$$). |

## fi/FY4/fy4-10/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 354 | Alkutila valitsee tarranauhat, vaunun 1 massaksi $0{,}40\,\text{kg}$ ja nopeudeksi $0{,}60\,\text{m/s}$ ja jättää vaunun 2 levolle. | Paina *Alkutila*: valittuina ovat tarranauhat, vaunun 1 massa on $0{,}40\,\text{kg}$ ja nopeus $0{,}60\,\text{m/s}$, ja vaunu 2 on paikallaan. |
| 355 | Alkutila valitsee jousipuskurin, vaunun 1 massaksi $0{,}40\,\text{kg}$ ja nopeudeksi $0{,}60\,\text{m/s}$ ja jättää vaunun 2 levolle. | Paina *Alkutila*: valittuna on jousipuskuri, vaunun 1 massa on $0{,}40\,\text{kg}$ ja nopeus $0{,}60\,\text{m/s}$, ja vaunu 2 on paikallaan. |
| 356 | Alkutila valitsee räjähdyksen ja vaunun 1 massaksi $0{,}40\,\text{kg}$. | Paina *Alkutila*: valittuna on räjähdys, ja vaunun 1 massa on $0{,}40\,\text{kg}$. |
| 357 | Vastaus kertoo simulaation lukemien avulla, että kokonaisliikemäärä oli sama ennen ja jälkeen kummassakin kokeessa. Vastaus kertoo, että liike-energia säilyi kimmoisassa törmäyksessä mutta pieneni täysin kimmottomassa, ja sanoo, mihin energia meni. Vastaus perustelee säilymisen sillä, että puskurit työntävät vaunuja yhtä suurilla vastakkaissuuntaisilla voimilla yhtä kauan, joten impulssit ja liikemäärien muutokset ovat yhtä suuret ja vastakkaissuuntaiset. Vastaus mainitsee ehdon: ulkoiset voimat eivät muuta liikemäärää, koska paino ja tukivoima kumoavat toisensa ja kitka jätetään huomiotta. | Kerroin simulaation lukemien avulla, että kokonaisliikemäärä oli sama ennen ja jälkeen kummassakin kokeessa. Kerroin, että liike-energia säilyi kimmoisassa törmäyksessä mutta pieneni täysin kimmottomassa, ja sanoin, mihin energia meni. Perustelin säilymisen sillä, että puskurit työntävät vaunuja yhtä suurilla vastakkaissuuntaisilla voimilla yhtä kauan, joten impulssit ja liikemäärien muutokset ovat yhtä suuret ja vastakkaissuuntaiset. Mainitsin ehdon: ulkoiset voimat eivät muuta liikemäärää, koska paino ja tukivoima kumoavat toisensa ja kitka jätetään huomiotta. |
| 358 | **Järkevyys:** Vene on $2{,}4$ kertaa niin raskas kuin poika, joten sen nopeus on $2{,}4$ kertaa pienempi: $2{,}4\,\text{m/s} : 2{,}4 = 1{,}0\,\text{m/s}$. | **Järkevyys:** Vene on $2{,}4$ kertaa niin raskas kuin poika, joten sen nopeus saadaan jakamalla pojan nopeus luvulla $2{,}4$: $2{,}4\,\text{m/s} : 2{,}4 = 1{,}0\,\text{m/s}$. |
| 359 | Vastaus kertoo, että liikemäärä säilyy, koska pallot työntävät toisiaan yhtä suurilla vastakkaissuuntaisilla voimilla ja pöydän kitkan impulssi on törmäyksen aikana merkityksettömän pieni. Vastaus kertoo, että biljardipallojen törmäys on lähes kimmoisa, joten myös liike-energia säilyy. Vastaus perustelee, että samanmassaisilla palloilla kumpikin ehto täyttyy vain, kun pallot vaihtavat nopeuksia. Vastaus kertoo, että savipallot jatkaisivat yhdessä puolella alkunopeudesta ja puolet liike-energiasta muuttuisi sisäenergiaksi. | Kerroin, että liikemäärä säilyy, koska pallot työntävät toisiaan yhtä suurilla vastakkaissuuntaisilla voimilla ja pöydän kitkan impulssi on törmäyksen aikana merkityksettömän pieni. Kerroin, että biljardipallojen törmäys on lähes kimmoisa, joten myös liike-energia säilyy. Perustelin, että samanmassaisilla palloilla kumpikin ehto täyttyy vain, kun pallot vaihtavat nopeuksia. Kerroin, että savipallot jatkaisivat yhdessä puolella alkunopeudesta ja puolet liike-energiasta muuttuisi sisäenergiaksi. |

## fi/FY4/fy4-10/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 360 | Voiko säilymislakia käyttää törmäyksen yli? | Voiko säilymislakia soveltaa törmäykseen? |
| 361 | Korosta: laki pätee vain törmäyksen yli. | Korosta: lakia sovelletaan vain itse törmäykseen. |
| 362 | Kimmoisat: teräskuulat, biljardipallot lähes. | Lähes kimmoisia: teräskuulat ja biljardipallot. |
| 363 | **Kitka jätetään huomiotta.** Oppilas saa: | **Kitka jätetään huomiotta.** Opiskelija saa: |

## fi/FY4/fy4-10/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 364 | Se, minkä toinen vaunu saa liikemäärää, on täsmälleen se, minkä toinen menettää. | Toinen vaunu saa täsmälleen sen liikemäärän, jonka toinen menettää. |
| 365 | Törmäävät autot taas kokevat tien kitkan, mutta törmäys kestää vain sekunnin murto-osan. | Törmääviin autoihin taas vaikuttaa tien kitka, mutta törmäys kestää vain sekunnin murto-osan. |
| 366 | Sen täyttävät esimerkiksi parit $0$ ja $0{,}60\,\text{m/s}$ sekä $0{,}30$ ja $0{,}30\,\text{m/s}$. | Ehdon täyttävät esimerkiksi parit $0$ ja $0{,}60\,\text{m/s}$ sekä $0{,}30$ ja $0{,}30\,\text{m/s}$. |
| 367 | Kun ulkoiset voimat vaikuttavat, liikemäärän säilymislakia käytetään vain itse törmäyksen tai räjähdyksen yli, lyhyen ajan alusta loppuun. | Kun ulkoiset voimat vaikuttavat, liikemäärän säilymislakia sovelletaan vain itse törmäykseen tai räjähdykseen eli lyhyeen aikaan sen alusta loppuun. |

## fi/FY4/fy4-11/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 368 | Vyöhön kiinnitetty $70{,}0\,\text{kg}$:n matkustaja liikkuu auton suhteen ja auton mukana yhteensä $0{,}600\,\text{m}$ ennen kuin hän pysähtyy. | Törmäyksen alusta pysähtymiseen vyöhön kiinnitetty $70{,}0\,\text{kg}$:n matkustaja liikkuu tien suhteen yhteensä $0{,}600\,\text{m}$. |

## fi/FY4/fy4-11/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 369 | Jos matkustaja pysähtyisi ilman vyötä muutaman senttimetrin matkalla, voima olisi kymmeniä kertoja suurempi. | Jos matkustaja pysähtyisi ilman vyötä muutaman senttimetrin matkalla, voima olisi kymmeniä kertoja niin suuri. |

## fi/FY4/fy4-11/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 370 | Kaksinkertaisen nopeuden pysäyttäminen kestää kaksi kertaa kauemmin, ja koko sen ajan auto liikkuu kaksi kertaa nopeammin. | Kaksinkertaisesta nopeudesta pysähtyminen kestää kaksi kertaa niin kauan, ja koko sen ajan auton nopeus on kaksinkertainen. |
| 371 | Jarrutusmatka kasvaa mallin arvoissa $10{,}7\,\text{m}$:stä $42{,}9\,\text{m}$:iin eli nelinkertaiseksi: pysäyttäminen kestää kaksi kertaa kauemmin, ja sen ajan auto liikkuu kaksi kertaa nopeammin. | Jarrutusmatka kasvaa mallin arvoissa $10{,}7\,\text{m}$:stä $42{,}9\,\text{m}$:iin eli nelinkertaiseksi: pysähtyminen kestää kaksi kertaa niin kauan, ja sen ajan auton nopeus on kaksinkertainen. |
| 372 | Alkutila valitsee reaktioajan $1{,}0\,\text{s}$, kuivan tien eikä estettä. | Paina *Alkutila*: reaktioaika on $1{,}0\,\text{s}$ ja tie on kuiva, eikä tiellä ole estettä. |
| 373 | Alkutila valitsee reaktioajan $1{,}0\,\text{s}$, kuivan tien ja pysähtyneen auton $25\,\text{m}$:n päähän. | Paina *Alkutila*: reaktioaika on $1{,}0\,\text{s}$, tie on kuiva ja pysähtynyt auto on $25\,\text{m}$:n päässä. |
| 374 | Alkutila valitsee nopeuden $80\,\text{km/h}$, reaktioajan $1{,}0\,\text{s}$ eikä estettä. | Paina *Alkutila*: nopeus on $80\,\text{km/h}$ ja reaktioaika $1{,}0\,\text{s}$, eikä tiellä ole estettä. |
| 375 | Kuinka monikertainen jarrutusmatka on jäisellä tiellä kuivaan tiehen verrattuna? | Kuinka moninkertainen jarrutusmatka on jäisellä tiellä kuivaan tiehen verrattuna? |
| 376 | Kuinka monikertainen matkustajaan kohdistuva keskimääräinen voima on ilman vyötä verrattuna vyöhön ja turvatyynyyn? | Kuinka moninkertainen matkustajaan kohdistuva keskimääräinen voima on ilman vyötä verrattuna vyöhön ja turvatyynyyn? |
| 377 | Vastaus erottaa reaktiomatkan ja jarrutusmatkan ja kertoo, että reaktiomatka kaksinkertaistuu ja jarrutusmatka nelinkertaistuu, kun nopeus kaksinkertaistuu. Vastaus käyttää omia lukuja, esimerkiksi $s_\text{j}$ $10{,}7\,\text{m}$ ja $42{,}9\,\text{m}$ nopeuksilla $50$ ja $100\,\text{km/h}$. Vastaus selittää, että suuremmalla nopeudella reaktiomatka vie suuremman osan matkasta esteeseen, joten jarrutukseen jää liian vähän matkaa. Vastaus kertoo kokeen 2 törmäysnopeuden, noin $41\,\text{km/h}$, ja sanoo, että luvut ovat mallin arvoja. | Erotin reaktiomatkan ja jarrutusmatkan ja kerroin, että reaktiomatka kaksinkertaistuu ja jarrutusmatka nelinkertaistuu, kun nopeus kaksinkertaistuu. Käytin omia lukuja, esimerkiksi $s_\text{j}$ $10{,}7\,\text{m}$ ja $42{,}9\,\text{m}$ nopeuksilla $50$ ja $100\,\text{km/h}$. Selitin, että suuremmalla nopeudella reaktiomatka vie suuremman osan matkasta esteeseen, joten jarrutukseen jää liian vähän matkaa. Kerroin kokeen 2 törmäysnopeuden, noin $41\,\text{km/h}$, ja sanoin, että luvut ovat mallin arvoja. |
| 378 | Jarrutusmatka kasvoi $10{,}7\,\text{m}$:stä $42{,}9\,\text{m}$:iin eli nelinkertaiseksi, koska kaksinkertaisen nopeuden poistaminen kestää kaksi kertaa kauemmin ja auto liikkuu sen ajan kaksi kertaa nopeammin. | Jarrutusmatka kasvoi $10{,}7\,\text{m}$:stä $42{,}9\,\text{m}$:iin eli nelinkertaiseksi, koska kaksinkertaisesta nopeudesta pysähtyminen kestää kaksi kertaa niin kauan ja auton nopeus on sen ajan kaksinkertainen. |
| 379 | Tulos on yli kymmenkertainen siihen, mitä Liikenneturvan laskuri antaa. | Tulos on yli kymmenkertainen Liikenneturvan laskurin antamaan arvoon verrattuna. |
| 380 | Suuremman nopeuden poistaminen vie siksi kauemmin, ja sen ajan auto liikkuu nopeammin: jarrutusmatka kertautuu luvulla $1{,}4^2 \approx 2$. | Suuremmasta nopeudesta pysähtyminen kestää siksi kauemmin, ja sen ajan auto liikkuu nopeammin: jarrutusmatka kasvaa noin kaksinkertaiseksi, koska $1{,}4^2 \approx 2$. |
| 381 | Vastaus kertoo, että matkustajan liikemäärän muutos $m\,\Delta v$ on sama vyön kanssa ja ilman, koska nopeus muuttuu samasta arvosta nollaan. Vastaus käyttää impulssiperiaatetta $F_\text{ka}\,\Delta t = m\,\Delta v$: pidempi törmäysaika tarkoittaa pienempää keskimääräistä voimaa. Vastaus kertoo, miten vyö pidentää aikaa: matkustaja hidastuu auton rypistyvän keulan mukana eikä osu sisustaan täydellä nopeudella. Vastaus mainitsee, että turvatyyny jakaa voiman suurelle alalle ja toimii oikein vain, kun vyö pitää matkustajan paikallaan. | Kerroin, että matkustajan liikemäärän muutos $m\,\Delta v$ on sama vyön kanssa ja ilman, koska nopeus muuttuu samasta arvosta nollaan. Käytin impulssiperiaatetta $F_\text{ka}\,\Delta t = m\,\Delta v$: pidempi törmäysaika tarkoittaa pienempää keskimääräistä voimaa. Kerroin, miten vyö pidentää aikaa: matkustaja hidastuu auton rypistyvän keulan mukana eikä osu sisustaan täydellä nopeudella. Mainitsin, että turvatyyny jakaa voiman suurelle alalle ja toimii oikein vain, kun vyö pitää matkustajan paikallaan. |

## fi/FY4/fy4-11/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 382 | **C:** pysäyttäminen kestää $2$ kertaa kauemmin, ja auto liikkuu sen ajan $2$ kertaa nopeammin. | **C:** pysähtyminen kestää $2$ kertaa niin kauan, ja auton nopeus on sen ajan $2$ kertaa niin suuri. |
| 383 | Oletukset: vaakasuora tie, vakio hidastuvuus, ilmanvastus jätetään huomiotta. | Oletukset: tie on vaakasuora, hidastuvuus on vakio ja ilmanvastus jätetään huomiotta. |
| 384 | b) Vakio hidastuvuus, ilmanvastus jätetään huomiotta | b) Hidastuvuus on vakio, ja ilmanvastus jätetään huomiotta |
| 385 | Oppilaat vastaavat ensin parille. | Opiskelijat vastaavat ensin parille. |

## fi/FY4/fy4-11/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 386 | > **Miksi** $100\,\text{km/h}$:n nopeudella ajavan auton pysähtymismatka on lähes kolminkertainen $50\,\text{km/h}$:n nopeuteen verrattuna, ja miksi turvavyö suojaa, kun pysähtyminen ei ehdi onnistua? | > **Miksi** auton pysähtymismatka on nopeudella $100\,\text{km/h}$ lähes kolme kertaa niin pitkä kuin nopeudella $50\,\text{km/h}$, ja miksi turvavyö suojaa, kun auto ei ehdi pysähtyä? |
| 387 | Kun hidastuvuus on sama, kaksinkertaisen nopeuden pysäyttäminen kestää kaksi kertaa kauemmin, ja koko tämän ajan auto liikkuu kaksi kertaa nopeammin. Jarrutusmatka on siksi neljä kertaa pidempi. | Kun hidastuvuus on sama, kaksinkertaisesta nopeudesta pysähtyminen kestää kaksi kertaa niin kauan, ja koko tämän ajan auton nopeus on kaksinkertainen. Jarrutusmatka on siksi nelinkertainen. |
| 388 | Kun liikemäärän muutos on sama, vain sitä, kuinka pitkä on **törmäysaika** $\Delta t$ eli aika, jossa matkustaja pysähtyy, voidaan muuttaa. | Kun liikemäärän muutos on sama, voidaan vaikuttaa vain **törmäysaikaan** $\Delta t$ eli aikaan, jossa matkustaja pysähtyy. |

## fi/FY4/fy4-12/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 389 | Oppilas ratkaisi seuraavan tehtävän. | Opiskelija ratkaisi seuraavan tehtävän. |
| 390 | Oppilaan ratkaisu: ”Ohitushetkellä nopeudet ovat yhtä suuret, joten $a\,t = v$ ja $t = 4{,}0 : 2{,}0 = 2{,}0\,\text{s}$.” ¶  ¶ Selitä, mikä oppilaan ratkaisussa on väärin, ja laske oikea ohitushetki. | Opiskelijan ratkaisu: ”Ohitushetkellä nopeudet ovat yhtä suuret, joten $a\,t = v$ ja $t = 4{,}0 : 2{,}0 = 2{,}0\,\text{s}$.” ¶  ¶ Selitä, mikä opiskelijan ratkaisussa on väärin, ja laske oikea ohitushetki. |
| 391 | Vastauslaatikkoon tulee osan b) pienin etäisyys $d$. | Vastauslaatikkoon tulee kohdan b) pienin etäisyys $d$. |
| 392 | c) Mikä on auton nopeus ohitushetkellä ja noudattaako malli nopeusrajoitusta? | c) Mikä on auton nopeus ohitushetkellä, ja noudattaako auto mallissa nopeusrajoitusta? |
| 393 | Vastauslaatikkoon tulee osan b) ohituspaikka. | Vastauslaatikkoon tulee kohdan b) ohituspaikka. |

## fi/FY4/fy4-12/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 394 | Kärry A on kulkenut $30\,\text{m}$ ja B $10\,\text{m}$, ja A on kolme kertaa nopeampi. | Kärry A on kulkenut $30\,\text{m}$ ja B $10\,\text{m}$, ja A:n nopeus on kolme kertaa niin suuri kuin B:n. |
| 395 | **Järkevyys:** Nopeusero on $18\,\text{km/h} = 5{,}0\,\text{m/s}$, joten henkilöauto lähestyy $5{,}0\,\text{m}$ sekunnissa ja $150\,\text{m}$ kuluu $30\,\text{s}$:ssa. | **Järkevyys:** Nopeusero on $18\,\text{km/h} = 5{,}0\,\text{m/s}$, joten henkilöauto lähestyy $5{,}0\,\text{m}$ sekunnissa ja välimatka $150\,\text{m}$ pienenee nollaan $30\,\text{s}$:ssa. |
| 396 | **Kysytty:** mikä oppilaan ratkaisussa on väärin; oikea ohitushetki $t$ yksikössä $\text{s}$ | **Kysytty:** mikä opiskelijan ratkaisussa on väärin; oikea ohitushetki $t$ yksikössä $\text{s}$ |
| 397 | **Mallivastaus virheestä:** Oppilas asetti nopeudet yhtä suuriksi, mutta kohtaamisessa yhtä suuria ovat paikat, ei nopeudet. | **Mallivastaus virheestä:** Opiskelija asetti nopeudet yhtä suuriksi, mutta kohtaamisessa yhtä suuria ovat paikat, ei nopeudet. |
| 398 | Kuvaajassa 2 nopeus pienenee kaarevasti, vaikka tasaisesti hidastuvan nopeus on suora. | Kuvaajassa 2 nopeus pienenee kaarevasti, vaikka tasaisesti hidastuvan liikkeen nopeuskuvaaja on suora. |
| 399 | Etäisyys $300\,\text{m}$ riittää laskennallisesti, ja varaa jää $33\,\text{m}$, mutta ohituksen lopussa se on vain noin $0{,}7\,\text{s}$ kahden auton yhteisellä lähestymisnopeudella $\left(33\,\text{m} : 49\,\text{m/s}\right)$. | Etäisyys $300\,\text{m}$ riittää laskennallisesti, ja varaa jää $33\,\text{m}$, mutta ohituksen lopussa kahden auton yhteisellä lähestymisnopeudella se vastaa vain noin $0{,}7\,\text{s}$:n aikaa $\left(33\,\text{m} : 49\,\text{m/s}\right)$. |
| 400 | Lopuksi auton nopeus verrataan rajoitukseen, jotta nähdään, onko malli todellisuudessa järkevä. | Lopuksi auton nopeutta verrataan rajoitukseen, jotta nähdään, onko malli todellisuudessa järkevä. |
| 401 | Malli ei siis noudata rajoitusta. | Auto ei siis mallissa noudata rajoitusta. |

## fi/FY4/fy4-12/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 402 | Miten kappaleiden nopeudet ovat keskenään ohitushetkellä? | Kumpi on ohitushetkellä nopeampi, vai ovatko nopeudet yhtä suuret? |
| 403 | Nopeudet voi verrata heti, kun tunnetaan hetki: se on se hetki, jolloin paikat ovat samat. | Nopeuksia voi verrata heti, kun ohitushetki tunnetaan: se on hetki, jolloin paikat ovat samat. |
| 404 | Alkutila valitsee tapauksen 1, jossa kappaleet liikkuvat vastakkain. | Paina *Alkutila*: näkyviin tulee tapaus 1, jossa kappaleet liikkuvat vastakkain. |
| 405 | A on kulkenut $40\,\text{m}$ ja B $20\,\text{m}$, kaksi kertaa lyhyemmän matkan, koska B on kaksi kertaa hitaampi. | A on kulkenut $40\,\text{m}$ ja B $20\,\text{m}$ eli puolet A:n matkasta, koska B:n nopeus on puolet A:n nopeudesta. |
| 406 | Alkutila valitsee tapauksen 3: | Paina *Alkutila*: näkyviin tulee tapaus 3: |
| 407 | Sanon, että kohtaaminen tarkoittaa samaa paikkaa samalla hetkellä, ei samaa nopeutta. Sanon, että auto oli aluksi pyöräilijää hitaampi, joten etumatka kasvoi, kunnes nopeudet olivat yhtä suuret. Sanon, että sen jälkeen auto oli nopeampi ja pienensi etumatkaa, kunnes se oli nolla: silloin auto on nopeampi. Viittaan taulukkoni lukemiin, esimerkiksi nopeuksiin $16\,\text{m/s}$ ja $6{,}0\,\text{m/s}$ ohitushetkellä. | Sanoin, että kohtaaminen tarkoittaa samaa paikkaa samalla hetkellä, ei samaa nopeutta. Sanoin, että auto oli aluksi pyöräilijää hitaampi, joten etumatka kasvoi, kunnes nopeudet olivat yhtä suuret. Sanoin, että sen jälkeen auto oli nopeampi ja pienensi etumatkaa, kunnes se oli nolla: silloin auto oli nopeampi. Viittasin taulukkoni lukemiin, esimerkiksi nopeuksiin $16\,\text{m/s}$ ja $6{,}0\,\text{m/s}$ ohitushetkellä. |
| 408 | Samalla hetkellä kuorma-auto ajaa viivan ohi tasaisella nopeudella $12\,\text{m/s}$. Moottoripyörä lähtee liikkeelle samaan suuntaan ja kiihtyy tasaisesti kiihtyvyydellä $3{,}0\,\text{m/s}^2$. | Se lähtee liikkeelle samalla hetkellä, kun kuorma-auto ajaa viivan ohi tasaisella nopeudella $12\,\text{m/s}$. Moottoripyörä kulkee samaan suuntaan kuin kuorma-auto ja kiihtyy tasaisesti kiihtyvyydellä $3{,}0\,\text{m/s}^2$. |
| 409 | **Järkevyys:** Kappaleet lähestyvät toisiaan nopeudella $$\begin{aligned} &2{,}0\,\text{m/s} + 3{,}0\,\text{m/s} \\ &= 5{,}0\,\text{m/s} \end{aligned}$$, joten $30\,\text{m}$ kuluu ajassa $6{,}0\,\text{s}$. | **Järkevyys:** Kappaleet lähestyvät toisiaan nopeudella $$\begin{aligned} &2{,}0\,\text{m/s} + 3{,}0\,\text{m/s} \\ &= 5{,}0\,\text{m/s} \end{aligned}$$, joten välimatka $30\,\text{m}$ pienenee nollaan ajassa $6{,}0\,\text{s}$. |
| 410 | Sanon, että etumatka kasvaa niin kauan kuin pyöräilijä on nopeampi kuin auto. Sanon, että etumatka on suurimmillaan hetkellä, jolloin nopeudet ovat yhtä suuret. Sanon, että sen jälkeen auto on nopeampi ja pienentää etumatkaa, ja ohitus on hetki, jolloin etumatka on nolla. Erotan toisistaan hetken, jolloin nopeudet ovat samat, ja hetken, jolloin paikat ovat samat. | Sanoin, että etumatka kasvaa niin kauan kuin pyöräilijä on nopeampi kuin auto. Sanoin, että etumatka on suurimmillaan hetkellä, jolloin nopeudet ovat yhtä suuret. Sanoin, että sen jälkeen auto on nopeampi ja pienentää etumatkaa, ja ohitus on hetki, jolloin etumatka on nolla. Erotin toisistaan hetken, jolloin nopeudet ovat samat, ja hetken, jolloin paikat ovat samat. |

## fi/FY4/fy4-12/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 411 | Milloin auto saavuttaa hänet, ja miksi se kestää? | Milloin auto saavuttaa hänet, ja miksi siihen kuluu niin kauan? |
| 412 | Vasta sen jälkeen auto **kuroo** sen umpeen: | Vasta nopeampana auto **kuroo** etumatkan umpeen: |

## fi/FY4/fy4-12/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 413 | Negatiivinen juuri kuvaisi hetkeä ennen lähtöä, eikä se kuulu tilanteeseen; kaksi positiivista juurta voi olla kaksi kohtaamista. | Negatiivinen juuri kuvaisi hetkeä ennen lähtöä, eikä se kuulu tilanteeseen; jos positiivisia juuria on kaksi, kappaleet voivat kohdata kaksi kertaa. |
| 414 | Jos esimerkiksi jarruttava auto on jo pysähtynyt, se pysyy paikallaan, ja yhtälö kirjoitetaan uudelleen auton pysähtymispaikalla. | Jos esimerkiksi jarruttava auto on jo pysähtynyt, se pysyy paikallaan, ja yhtälöön merkitään auton paikaksi sen pysähtymispaikka. |

## fi/FY4/fy4-13/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 415 | Kaksi samanlaista kappaletta, kummankin massa on $3{,}0\,\text{kg}$, roikkuu kevyen langan päissä kevyen ja kitkattoman väkipyörän yli. | Kaksi samanlaista kappaletta, kummankin massa on $3{,}0\,\text{kg}$, roikkuu kevyen langan päissä. Lanka kulkee kevyen ja kitkattoman väkipyörän yli. |
| 416 | Miten langan jännitysvoima $T$ ja punnuksen paino $G_2$ suhtautuvat toisiinsa? | Onko langan jännitysvoima $T$ pienempi, yhtä suuri vai suurempi kuin punnuksen paino $G_2$? |
| 417 | Piirrettäessä kärryn voimakuviota kysytään, mitkä voimat vaikuttavat kärryyn pöydän suunnassa. Mikä väite on oikein? | Kärrystä piirretään voimakuvio. Mitkä voimat vaikuttavat kärryyn pöydän suunnassa? |
| 418 | Kevyen ja venymättömän langan päissä roikkuu väkipyörän yli kappaleet, joiden massat ovat $0{,}50\,\text{kg}$ ja $1{,}0\,\text{kg}$. | Väkipyörän yli kulkevan kevyen ja venymättömän langan päissä roikkuu kaksi kappaletta, joiden massat ovat $0{,}50\,\text{kg}$ ja $1{,}0\,\text{kg}$. |
| 419 | Oppilaan ratkaisu: | Opiskelijan ratkaisu: |
| 420 | Siitä ratkaisin $a = \dfrac{m_2 g}{m_1} = 2{,}5\,\text{m/s}^2$.” ¶  ¶ Etsi virhe oppilaan ratkaisusta ja laske oikea kiihtyvyys. | Siitä ratkaisin $a = \dfrac{m_2 g}{m_1} = 2{,}5\,\text{m/s}^2$.” ¶  ¶ Etsi virhe opiskelijan ratkaisusta ja laske oikea kiihtyvyys. |
| 421 | Veturin massaa ei lasketa mukaan, ja veturi vetää ensimmäistä vaunua molemmissa järjestyksissä samalla voimalla. | Veturin massaa ei lasketa mukaan. Veturi vetää ensimmäistä vaunua koko ajan samalla voimalla, myös kun vaunujen järjestystä muutetaan kohdassa c. |
| 422 | Perustele ja laske kärryn nopeus tällä hetkellä. | Perustele ja laske kärryn nopeus hetkellä, jolloin punnus osuu lattiaan. |

## fi/FY4/fy4-13/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 423 | Voima $3{,}0\,\text{N}$ ja massa $1{,}5\,\text{kg}$ antavat kaksi kertaa sen, ja tulo $1{,}5\,\text{kg} \cdot 2{,}0\,\text{m/s}^2 = 3{,}0\,\text{N}$ palauttaa voiman. | Voima $3{,}0\,\text{N}$ ja massa $1{,}5\,\text{kg}$ antavat kaksi kertaa niin suuren kiihtyvyyden, ja tulo $1{,}5\,\text{kg} \cdot 2{,}0\,\text{m/s}^2 = 3{,}0\,\text{N}$ palauttaa voiman. |
| 424 | **Järkevyys:** Jännitysvoima on yhden kappaleen paino, ei kahden kappaleen painojen summa $59\,\text{N}$: lanka kannattelee kumpaakin päästään yhdellä voimalla. | **Järkevyys:** Jännitysvoima on yhden kappaleen paino, ei kahden kappaleen painojen summa $59\,\text{N}$: lanka kannattelee kumpaakin kappaletta samalla voimalla. |
| 425 | **Periaate:** Kärryt liikkuvat yhdessä saman kiihtyvyyden suuruudella. | **Periaate:** Kärryt liikkuvat yhdessä, joten niiden kiihtyvyys on sama. |
| 426 | Raskaampi $m_2$ laskee ja kevyempi $m_1$ nousee samalla kiihtyvyyden suuruudella $a$, koska lanka on venymätön, ja lanka vetää kumpaakin voimalla $T$. | Raskaampi $m_2$ laskee ja kevyempi $m_1$ nousee. Kiihtyvyyden suuruus $a$ on kummallakin sama, koska lanka on venymätön, ja lanka vetää kumpaakin voimalla $T$. |
| 427 | **Periaate:** Kelkat liikkuvat yhdessä saman kiihtyvyyden suuruudella $a$. | **Periaate:** Kelkat liikkuvat yhdessä, joten niillä on sama kiihtyvyys $a$. |
| 428 | **Kysytty:** miten langan jännitysvoima $T$ ja punnuksen paino $G_2$ suhtautuvat toisiinsa, kun punnus laskee kiihtyen. | **Kysytty:** onko langan jännitysvoima $T$ pienempi, yhtä suuri vai suurempi kuin punnuksen paino $G_2$, kun punnus laskee kiihtyen. |
| 429 | Tarkistuksena samasta mittauksesta lasketaan $T$ punnuksen liikeyhtälöstä, jossa $T$ on vastakkaissuuntainen painoon. | Tarkistuksena samasta mittauksesta lasketaan $T$ punnuksen liikeyhtälöstä, jossa $T$ on painoon nähden vastakkaissuuntainen. |
| 430 | **Vastaus:** $3{,}4\,\text{N}$, kaksi merkitsevää numeroa, koska kaksi yhtälöä antaa $3{,}41\,\text{N}$ ja $3{,}49\,\text{N}$, jotka eroavat noin $2\,\%$, joten vain kaksi ensimmäistä numeroa on luotettavia. | **Vastaus:** $3{,}4\,\text{N}$. Kaksi yhtälöä antaa arvot $3{,}41\,\text{N}$ ja $3{,}49\,\text{N}$, jotka eroavat toisistaan noin $2\,\%$, joten tulos annetaan kahden merkitsevän numeron tarkkuudella. |
| 431 | **Annettu:** kärry $m_1 = 2{,}0\,\text{kg}$, punnus $m_2 = 0{,}50\,\text{kg}$, $g = 9{,}81\,\text{m/s}^2$; kitka ja ilmanvastus jätetään huomiotta, lanka ja väkipyörä ovat kevyet; oppilaan tulos $2{,}5\,\text{m/s}^2$ **Kysytty:** oppilaan ratkaisun virhe ja oikea kiihtyvyys $a$ yksikössä $\text{m/s}^2$ | **Annettu:** kärry $m_1 = 2{,}0\,\text{kg}$, punnus $m_2 = 0{,}50\,\text{kg}$, $g = 9{,}81\,\text{m/s}^2$; kitka ja ilmanvastus jätetään huomiotta, lanka ja väkipyörä ovat kevyet; opiskelijan tulos $2{,}5\,\text{m/s}^2$ **Kysytty:** opiskelijan ratkaisun virhe ja oikea kiihtyvyys $a$ yksikössä $\text{m/s}^2$ |
| 432 | Oppilaan yhtälöt $T = m_1 a$ ja $m_2 g - T = m_2 a$ ovat oikeat, mutta ratkaisussa on virhe. | Opiskelijan yhtälöt $T = m_1 a$ ja $m_2 g - T = m_2 a$ ovat oikeat, mutta ratkaisussa on virhe. |
| 433 | Oppilas unohti punnuksen massan, eli koko liikkuvan systeemin massan $m_1 + m_2$. | Opiskelija unohti punnuksen massan: koko liikkuvan systeemin massa on $m_1 + m_2$. |
| 434 | Oppilaan tulos oli liian suuri, koska hän jakoi vain kärryn massalla. | Opiskelijan tulos oli liian suuri, koska hän jakoi vain kärryn massalla. |
| 435 | Oppilaan arvolla $a = 2{,}45\,\text{m/s}^2$ olisi $T = m_1 a = 4{,}9\,\text{N}$ ja $m_2 g - T \approx 0$, mutta punnuksen liikeyhtälö vaatisi $m_2 a = 1{,}2\,\text{N}$, joten arvo on väärä. | Opiskelijan arvolla $a = 2{,}45\,\text{m/s}^2$ olisi $T = m_1 a = 4{,}9\,\text{N}$ ja $m_2 g - T \approx 0$, mutta punnuksen liikeyhtälö vaatisi $m_2 a = 1{,}2\,\text{N}$, joten arvo on väärä. |
| 436 | Kytkin vaunujen 1 ja 2 välillä vetää vaunua 2 eteenpäin ja sen takana olevat vaunut 2 ja 3 vastustavat sitä, joten kytkimen voima kiihdyttää kaikkia sen takana olevia vaunuja. | Vaunujen 1 ja 2 välinen kytkin vetää eteenpäin vaunua 2 ja samalla sen perässä kulkevaa vaunua 3, joten kytkimen voima kiihdyttää kaikkia kytkimen takana olevia vaunuja. |
| 437 | **Kuvaajan lukeminen:** Nopeus kasvaa tasaisesti noin $2{,}5\,\text{m/s}$ jokaisella viiden sekunnin välillä ($2{,}46$; $2{,}57$; $2{,}45$; $2{,}54\,\text{m/s}$), joten $(t, v)$-kuvaaja on lähes suora ja kiihtyvyys on vakio. | **Kuvaajan lukeminen:** Nopeus kasvaa tasaisesti noin $2{,}5\,\text{m/s}$ jokaisen viiden sekunnin aikana ($2{,}46$; $2{,}57$; $2{,}45$; $2{,}54\,\text{m/s}$), joten $(t, v)$-kuvaaja on lähes suora ja kiihtyvyys on vakio. |
| 438 | Aika lyhenee, kun punnus kasvaa, mikä on järkevää, koska kiihtyvyys kasvaa. | Aika lyhenee, kun punnuksen massa kasvaa, mikä on järkevää, koska kiihtyvyys kasvaa. |
| 439 | **Järkevyys:** Neljä massaa ovat $0{,}88$–$0{,}93\,\text{kg}$, eli ne poikkeavat keskiarvosta enintään $4\,\%$, ja ero on satunnaisvaihtelua, ei suuntautunutta. | **Järkevyys:** Neljä massaa ovat $0{,}88$–$0{,}93\,\text{kg}$, eli ne poikkeavat keskiarvosta enintään $4\,\%$, ja poikkeamat ovat satunnaisvaihtelua, eikä niillä ole selvää suuntaa. |

## fi/FY4/fy4-13/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 440 | Miten langan jännitysvoima $T$ vertautuu punnuksen painoon $G_2$? | Onko langan jännitysvoima $T$ pienempi, yhtä suuri vai suurempi kuin punnuksen paino $G_2$? |
| 441 | Väkipyörän yli kulkevan langan päissä roikkuu kappaleet, joiden massat ovat $0{,}30\,\text{kg}$ ja $0{,}50\,\text{kg}$ ja painot $2{,}9\,\text{N}$ ja $4{,}9\,\text{N}$. | Väkipyörän yli kulkevan langan päissä roikkuu kaksi kappaletta, joiden massat ovat $0{,}30\,\text{kg}$ ja $0{,}50\,\text{kg}$ ja painot $2{,}9\,\text{N}$ ja $4{,}9\,\text{N}$. |
| 442 | Kummallekin kappaleelle on oma voimakuvio. | Kummallakin kappaleella on oma voimakuvio. |
| 443 | Kahden riippuvan kappaleen tilanteessa yhtä suuret massat eivät lähde liikkeelle. | Jos kahden riippuvan kappaleen massat ovat yhtä suuret, kappaleet eivät lähde liikkeelle. |
| 444 | Alkutila valitsee kärryn ja riippuvan punnuksen, jonka massa on $0{,}50\,\text{kg}$ ja paino $4{,}9\,\text{N}$. | Paina *Alkutila*: näkyviin tulevat kärry ja riippuva punnus, jonka massa on $0{,}50\,\text{kg}$ ja paino $4{,}9\,\text{N}$. |
| 445 | Kun kärryn massa on $1{,}0\,\text{kg}$, taulukon mukaan jännitysvoima on $T$. | Lue taulukosta jännitysvoima $T$, kun kärryn massa on $1{,}0\,\text{kg}$. |
| 446 | Alkutila valitsee kaksi riippuvaa kappaletta, joista toisen massa $m_2$ on $0{,}50\,\text{kg}$. | Paina *Alkutila*: näkyviin tulee kaksi riippuvaa kappaletta, joista toisen massa $m_2$ on $0{,}50\,\text{kg}$. |
| 447 | Vastaus kertoo, että punnus kiihtyy alas, joten sen kokonaisvoima $G_2 - T$ osoittaa alas ja $T &lt; G_2$. Vastaus kertoo, että kärryyn vaikuttaa vaakasuunnassa vain lanka, joten $T = m_1 a$ ja raskaampi kärry kiihtyy vähemmän. Vastaus kertoo, että kiihtyvyyden pienentyessä punnuksen kokonaisvoima $G_2 - T = m_2 a$ pienenee, jolloin $T$ lähestyy painoa $G_2$. Vastaus käyttää simulaation lukemaa, esimerkiksi jännitysvoimaa kahdella eri kärryn massalla. | Kerroin, että punnus kiihtyy alas, joten sen kokonaisvoima $G_2 - T$ osoittaa alas ja $T &lt; G_2$. Kerroin, että kärryyn vaikuttaa vaakasuunnassa vain lanka, joten $T = m_1 a$ ja raskaampi kärry kiihtyy vähemmän. Kerroin, että kiihtyvyyden pienentyessä punnuksen kokonaisvoima $G_2 - T = m_2 a$ pienenee, jolloin $T$ lähestyy painoa $G_2$. Käytin simulaation lukemaa, esimerkiksi jännitysvoimaa kahdella eri kärryn massalla. |
| 448 | Oppilas tutkii kärryn ja riippuvan punnuksen liikettä. | Opiskelija tutkii kärryn ja riippuvan punnuksen liikettä. |
| 449 | Kärryä vetää lanka, ja kiihtyvän punnuksen jännitysvoima on painoa pienempi. | Kärryä vetää lanka, ja kun punnus kiihtyy alas, langan jännitysvoima on punnuksen painoa pienempi. |
| 450 | **Järkevyys:** Jännitysvoima on pienempi kuin punnuksen paino $$\begin{aligned} &0{,}50\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 4{,}9\,\text{N} \end{aligned}$$, kuten kiihtyvän punnuksen pitääkin. | **Järkevyys:** Jännitysvoima on pienempi kuin punnuksen paino $$\begin{aligned} &0{,}50\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 4{,}9\,\text{N} \end{aligned}$$, kuten pitääkin, kun punnus kiihtyy alas. |
| 451 | Kiihtyvän punnuksen jännitysvoima on painoa pienempi, ja punnuksen yhtälö on $m_2 g - T = m_2 a$. | Kun punnus kiihtyy alas, langan jännitysvoima on punnuksen painoa pienempi, ja punnuksen yhtälö on $m_2 g - T = m_2 a$. |
| 452 | Väkipyörän yli kulkevan langan päissä roikkuu kappaleet, joiden massat ovat $2{,}0\,\text{kg}$ ja $4{,}0\,\text{kg}$. | Väkipyörän yli kulkevan langan päissä roikkuu kaksi kappaletta, joiden massat ovat $2{,}0\,\text{kg}$ ja $4{,}0\,\text{kg}$. |
| 453 | Väkipyörän yli kulkevan langan päissä roikkuu kappaleet, joiden massat ovat $0{,}40\,\text{kg}$ ja $0{,}80\,\text{kg}$. | Väkipyörän yli kulkevan langan päissä roikkuu kaksi kappaletta, joiden massat ovat $0{,}40\,\text{kg}$ ja $0{,}80\,\text{kg}$. |
| 454 | Kevyempi nousee ja raskaampi laskee samalla kiihtyvyyden suuruudella $a$. | Kevyempi nousee ja raskaampi laskee niin, että kiihtyvyyksien suuruus $a$ on sama. |

## fi/FY4/fy4-13/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 455 | Pöydällä on mitta-asteikko ja sekuntikello, ja oppilas seisoo pöydän vieressä." class="fig-hero" style="max-width:100%;font-size:24px"> | Pöydällä on mitta-asteikko ja sekuntikello, ja opiskelija seisoo pöydän vieressä." class="fig-hero" style="max-width:100%;font-size:24px"> |
| 456 | **Voimakuvio.** Kummallekin kappaleelle on oma voimakuvio. | **Voimakuvio.** Kummallakin kappaleella on oma voimakuvio. |
| 457 | - Kiihtyvän riippuvan kappaleen jännitysvoima ei ole sen paino: kärryn ja punnuksen tapauksessa $T &lt; m_2 g$, ja kahdella riippuvalla kappaleella $T$ on painojen välissä. | - Kun riippuva kappale kiihtyy, langan jännitysvoima ei ole yhtä suuri kuin kappaleen paino: kärryn ja punnuksen tapauksessa $T &lt; m_2 g$, ja kahdella riippuvalla kappaleella $T$ on painojen välissä. |

## fi/FY4/fy4-14/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 458 | Oppilas ratkaisi kokonaisvoiman suuruuden näin: "Hyppääjä liikkuu alas, joten kokonaisvoima osoittaa alas ja sen suuruus on $mg + F_\text{v} = 2089\,\text{N}$." ¶  ¶ Etsi oppilaan ajatusvirhe ja laske kokonaisvoiman suuruus oikein. | Opiskelija ratkaisi kokonaisvoiman suuruuden näin: "Hyppääjä liikkuu alas, joten kokonaisvoima osoittaa alas ja sen suuruus on $mg + F_\text{v} = 2089\,\text{N}$." ¶  ¶ Etsi opiskelijan ajatusvirhe ja laske kokonaisvoiman suuruus oikein. |
| 459 | Oppilaat pudottivat korkealta paperikartioita, jotka olivat samanmuotoisia mutta joiden massa kasvoi, kun niitä oli sisäkkäin useampi. | Opiskelijat pudottivat korkealta samanmuotoisia paperikartioita. Raskaammat kartiot tehtiin panemalla useita kartioita sisäkkäin. |
| 460 | b) Kuinka monta kertaa suurempi tämä ilmanvastus on kuin kartioon 1 vaikuttava, ja mitä vertailu kertoo ilmanvastuksen riippuvuudesta nopeudesta? | b) Kuinka moninkertainen tämä ilmanvastus on kartioon 1 vaikuttavaan verrattuna, ja mitä vertailu kertoo ilmanvastuksen riippuvuudesta nopeudesta? |
| 461 | Kuvaajassa ovat hänen nopeutensa alaspäin mittauspisteet ajan funktiona. | Kuvaajan mittauspisteet esittävät hänen nopeuttaan alaspäin ajan funktiona. |
| 462 | Päättele kuvaajasta, mihin nopeus lähestyy ja kuinka suuri ilmanvastus on silloin. | Päättele kuvaajasta, mitä arvoa nopeus lähestyy ja kuinka suuri ilmanvastus on silloin. |

## fi/FY4/fy4-14/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 463 | **Järkevyys:** Kokonaisvoima on pienempi kuin paino $19{,}6\,\text{N}$ mutta positiivinen, joten kivi kiihtyy vielä alaspäin, nyt hitaammin kuin ilman ilmaa. | **Järkevyys:** Kokonaisvoima on pienempi kuin paino $19{,}6\,\text{N}$ mutta positiivinen, joten kivi kiihtyy vielä alaspäin, nyt hitaammin kuin ilman ilmanvastusta. |
| 464 | **Järkevyys:** Ilmanvastus on noin $1{,}4$ kertaa paino $5{,}9\,\text{N}$, joten ylöspäin jää noin $2\,\text{N}$ ja kiihtyvyys on noin $2\,\text{N} : 0{,}6\,\text{kg} \approx 3{,}3\,\text{m/s}^2$. | **Järkevyys:** Ilmanvastus on noin $1{,}4$ kertaa painon ($5{,}9\,\text{N}$) suuruinen, joten ylöspäin jää noin $2\,\text{N}$ ja kiihtyvyys on noin $2\,\text{N} : 0{,}6\,\text{kg} \approx 3{,}3\,\text{m/s}^2$. |
| 465 | Siksi nouseva pallo hidastuu nopeammin kuin ilman ilmaa. | Siksi nouseva pallo hidastuu nopeammin kuin ilman ilmanvastusta. |
| 466 | Eteenpäin positiiviseksi valittuna $\Sigma F = F - F_\text{v} - F_\text{r} = 0$ ja $F = F_\text{v} + F_\text{r}$ | Kun positiivinen suunta on eteenpäin, $\Sigma F = F - F_\text{v} - F_\text{r} = 0$ ja $F = F_\text{v} + F_\text{r}$ |
| 467 | **Annettu:** $m = 60{,}0\,\text{kg}$, ilmanvastus $F_\text{v} = 1500\,\text{N}$, hyppääjä liikkuu alas; oppilaan tulos $2089\,\text{N}$; $g = 9{,}81\,\text{m/s}^2$ **Kysytty:** kokonaisvoiman suuruus $\Sigma F$ yksikössä $\text{N}$ ja oppilaan virhe | **Annettu:** $m = 60{,}0\,\text{kg}$, ilmanvastus $F_\text{v} = 1500\,\text{N}$, hyppääjä liikkuu alas; opiskelijan tulos $2089\,\text{N}$; $g = 9{,}81\,\text{m/s}^2$ **Kysytty:** kokonaisvoiman suuruus $\Sigma F$ yksikössä $\text{N}$ ja opiskelijan virhe |
| 468 | Oppilas lisäsi ilmanvastuksen painoon, ikään kuin se osoittaisi alas liikkeen mukana. | Opiskelija lisäsi ilmanvastuksen painoon, ikään kuin se osoittaisi alas liikkeen mukana. |
| 469 | **Kysytty:** a) ilmanvastus $F_\text{v}$ kartioon 4 rajanopeudella yksikössä $\text{N}$; b) kuinka monta kertaa suurempi se on kuin kartioon 1 vaikuttava | **Kysytty:** a) ilmanvastus $F_\text{v}$ kartioon 4 rajanopeudella yksikössä $\text{N}$; b) kuinka moninkertainen se on kartioon 1 vaikuttavaan verrattuna |
| 470 | b) Ilmanvastus on $4{,}0$ kertaa suurempi, mutta nopeus vain noin $2{,}1$ kertaa suurempi. | b) Ilmanvastus on $4{,}0$-kertainen mutta nopeus vain noin $2{,}1$-kertainen. |
| 471 | **Järkevyys:** Ilmanvastus on kolmisen kertaa paino, joten kokonaisvoima on noin kaksi painoa ylöspäin ja kiihtyvyys noin $2g \approx 20\,\text{m/s}^2$. | **Järkevyys:** Ilmanvastus on noin kolme kertaa painon suuruinen, joten ylöspäin osoittava kokonaisvoima on noin kaksi kertaa painon suuruinen ja kiihtyvyys noin $2g \approx 20\,\text{m/s}^2$. |
| 472 | **Järkevyys:** Kiihtyvyydellä $g$ pisara saavuttaisi nopeuden $8{,}0\,\text{m/s}$ ajassa $$\begin{aligned} &8{,}0\,\text{m/s} : 9{,}81\,\text{m/s}^2 \\ &= 0{,}82\,\text{s} \end{aligned}$$ eli muutamassa metrissä, vaikka matkaa on $1500\,\text{m}$. | **Järkevyys:** Kiihtyvyydellä $g$ pisara saavuttaisi nopeuden $8{,}0\,\text{m/s}$ ajassa $$\begin{aligned} &8{,}0\,\text{m/s} : 9{,}81\,\text{m/s}^2 \\ &= 0{,}82\,\text{s} \end{aligned}$$, ja siinä ajassa se putoaisi vain muutaman metrin, vaikka matkaa on $1500\,\text{m}$. |
| 473 | Nopeus kasvaa edelleen, joten kulmakerroin eli kiihtyvyys on positiivinen alas. | Nopeus kasvaa edelleen, joten kulmakerroin eli kiihtyvyys on positiivinen eli osoittaa alas. |

## fi/FY4/fy4-14/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 474 | Näin kävisi ilman ilmaa: $40\,\text{s}$:ssa nopeus olisi lähes $400\,\text{m/s}$. | Näin kävisi ilman ilmanvastusta: $40\,\text{s}$:ssa nopeus olisi lähes $400\,\text{m/s}$. |
| 475 | Mallin arvoissa ilmanvastus kasvaa varjon auetessa hetkeksi noin $3{,}9\,\text{kN}$:iin, viisinkertaiseksi painoon verrattuna. | Mallin arvoissa ilmanvastus kasvaa varjon auetessa hetkeksi noin $3{,}9\,\text{kN}$:iin eli viisi kertaa painon suuruiseksi. |
| 476 |  | Simulaatiossa varjon voi avata myös pää edellä, jolloin nykäys on paljon tavallista suurempi. Oikeassa hypyssä näin ei tehdä: ennen varjon avaamista hyppääjä kääntyy vatsa alaspäin ja hidastaa vauhtia. |
| 477 | Alkutila valitsee asennon vatsa alaspäin ja varjon, jota ei avata. | Paina *Alkutila*: hyppääjän asento on vatsa alaspäin, eikä varjoa avata. |
| 478 | Alkutila valitsee massan $80\,\text{kg}$ ja asennon vatsa alaspäin. | Paina *Alkutila*: massa on $80\,\text{kg}$ ja asento on vatsa alaspäin. |
| 479 | Kun varjo avataan, hypyn suurin ilmanvastus on taulukossa noin viisi kertaa paino. | Kun varjo avataan, hypyn suurin ilmanvastus on taulukossa noin viisi kertaa painon suuruinen. |
| 480 | Alkutila valitsee massan $80\,\text{kg}$ ja varjon, jota ei avata. | Paina *Alkutila*: massa on $80\,\text{kg}$, eikä varjoa avata. |
| 481 | Vastaus kertoo, että ilmanvastus kasvaa nopeuden kasvaessa, kunnes se on yhtä suuri kuin paino, ja silloin kokonaisvoima on nolla. Vastaus käyttää omia simulaation lukemia: hypyn lopussa $F_\text{v} = G$, ja $100\,\text{kg}$:n hyppääjän loppunopeus on suurempi kuin $60\,\text{kg}$:n. Vastaus selittää suuremman loppunopeuden suuremmalla painolla, jonka kumoaminen vaatii suuremman ilmanvastuksen ja siksi suuremman nopeuden. Vastaus kertoo, että varjon auetessa ilmanvastus on painoa suurempi, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu liikkuen yhä alas. | Kerroin, että ilmanvastus kasvaa nopeuden kasvaessa, kunnes se on yhtä suuri kuin paino, ja silloin kokonaisvoima on nolla. Käytin itse simulaatiosta lukemiani arvoja: hypyn lopussa $F_\text{v} = G$, ja $100\,\text{kg}$:n hyppääjän loppunopeus on suurempi kuin $60\,\text{kg}$:n. Selitin suuremman loppunopeuden suuremmalla painolla, jonka kumoaminen vaatii suuremman ilmanvastuksen ja siksi suuremman nopeuden. Kerroin, että varjon auetessa ilmanvastus on painoa suurempi, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu liikkuen yhä alas. |
| 482 | Kokeessa 2 varjon avaaminen kasvatti ilmanvastuksen hetkeksi noin $3{,}9\,\text{kN}$:iin, noin viisinkertaiseksi painoon $785\,\text{N}$ verrattuna. | Kokeessa 2 varjon avaaminen kasvatti ilmanvastuksen hetkeksi noin $3{,}9\,\text{kN}$:iin eli noin viisi kertaa painon ($785\,\text{N}$) suuruiseksi. |
| 483 | Pystysuoraan putoavalla rajanopeudella $F_\text{v} = G$, mutta rinteessä ilmanvastus kumoaa vain osan painon rinteen suuntaisesta komponentista, koska myös kitka vastustaa liikettä. | Kun kappale putoaa pystysuoraan rajanopeudella, $F_\text{v} = G$, mutta rinteessä ilmanvastus kumoaa vain osan painon rinteen suuntaisesta komponentista, koska myös kitka vastustaa liikettä. |
| 484 | ```voimakuvio ¶ pinta -30 ¶ G 735,75 ¶ N 637,2 ¶ F_mu 64,0 ylös ¶ F_v 303,875 150 ¶ a 0 ¶ akselit -30 ¶ komponentit G ¶ ``` ¶  ¶ **Kaava:** $mg\sin\alpha - F_\mu - F_\text{v} = 0$, joten $F_\text{v} = mg\sin\alpha - F_\mu$ ¶  ¶ **Muunnokset:** Suureet ovat SI-yksiköissä, ja kulma on asteina laskimen asteasetuksella, joten muunnoksia ei tarvita. | ```voimakuvio ¶ pinta -30 ¶ G 735,75 ¶ N 637,2 ¶ F_mu 64,0 ylös ¶ F_v 303,875 150 ¶ a 0 ¶ akselit -30 ¶ komponentit G ¶ ``` ¶  ¶ **Kaava:** $mg\sin\alpha - F_\mu - F_\text{v} = 0$, joten $F_\text{v} = mg\sin\alpha - F_\mu$ ¶  ¶ **Muunnokset:** Suureet ovat SI-yksiköissä, ja kulma syötetään laskimeen asteina, joten muunnoksia ei tarvita. |
| 485 | Kumipallo heitetään korkealta sillalta suoraan alas niin suurella nopeudella, että se on suurempi kuin pallon rajanopeus. | Kumipallo heitetään korkealta sillalta suoraan alas nopeudella, joka on suurempi kuin pallon rajanopeus. |

## fi/FY4/fy4-14/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 486 | Anna oppilaiden piirtää ensin voimakuvio itse. | Anna opiskelijoiden piirtää ensin voimakuvio itse. |
| 487 | avataan 20 s kohdalla. | avataan 20 s:n kohdalla. |
| 488 | Lopuksi: piirrä voimakuvio rajanopeudella uudella, pienellä nopeudella varjon varassa. | Lopuksi: piirrä voimakuvio, kun hyppääjä laskeutuu varjon varassa uudella, pienellä rajanopeudella. |

## fi/FY4/fy4-14/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 489 | **Järkevyys.** Ilmanvastus on lähes kolme kertaa paino $834\,\text{N}$, joten ylöspäin jää noin kaksi painon verran kokonaisvoimaa. | **Järkevyys.** Ilmanvastus on lähes kolme kertaa painon ($834\,\text{N}$) suuruinen, joten ylöspäin osoittava kokonaisvoima on noin kaksi kertaa painon suuruinen. |
| 490 | Se on suurempi suurella poikkipinta-alalla ja huonosti virtaviivaisella muodolla. | Se on sitä suurempi, mitä suurempi kappaleen poikkipinta-ala on ja mitä huonommin virtaviivainen sen muoto on. |

## fi/FY4/fy4-15/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 491 | Yksi kuutiometri vettä, jonka massa on $1000\,\text{kg}$, putoaa voimalaitoksen turbiinin läpi $24{,}0\,\text{m}$ korkeammalta yläaltaasta alaveteen. | Yksi kuutiometri vettä, jonka massa on $1000\,\text{kg}$, putoaa voimalaitoksen turbiinin läpi yläaltaasta alaveteen, jonka pinta on $24{,}0\,\text{m}$ alempana. |
| 492 | Kahdella vesivoimalalla on sama virtaama ja sama hyötysuhde, mutta toisen putouskorkeus on kaksinkertainen toiseen verrattuna. Voimalan teho on kaksinkertaisen putouksen voimalassa kaksinkertainen. | Kahdella vesivoimalalla on sama virtaama ja sama hyötysuhde, mutta toisen putouskorkeus on kaksi kertaa niin suuri kuin toisen. Myös tämän voimalan teho on kaksi kertaa niin suuri kuin toisen. |
| 493 | Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa enemmän potentiaalienergiaa. | Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa niin paljon potentiaalienergiaa. |
| 494 | Vesi virtaa korkeammalta pudotessaan kaksi kertaa nopeammin, joten turbiinin läpi kulkee kaksi kertaa enemmän vettä. | Korkeammalta pudotessaan vesi virtaa kaksi kertaa niin nopeasti, joten turbiinin läpi kulkee kaksi kertaa niin paljon vettä. |
| 495 | Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa enemmän potentiaalienergiaa. | Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa niin paljon potentiaalienergiaa. |
| 496 | Tuulivoimalan roottorin läpi virtaa tietyn hetken kuluessa ilmaa, jonka massa on $2{,}50\cdot 10^{3}\,\text{kg}$ ja nopeus $12{,}0\,\text{m/s}$. | Tuulivoimalan roottorin läpi virtaa tietyssä ajassa ilmaa, jonka massa on $2{,}50\cdot 10^{3}\,\text{kg}$ ja nopeus $12{,}0\,\text{m/s}$. |
| 497 | b) Kuinka monta kertaa suurempi sähköteho voimalalla on toukokuussa kuin elokuussa? | b) Kuinka moninkertainen voimalan sähköteho on toukokuussa elokuuhun verrattuna? |
| 498 | Oppilas laski tuulivoimalan sähkötehon ja sai oudon pienen tuloksen. | Opiskelija laski tuulivoimalan sähkötehon ja sai oudon pienen tuloksen. |
| 499 | Pinta-ala on $A = \pi r^2 = 2827\,\text{m}^2$ ja teho $P = \tfrac{1}{2}\eta\rho A v$ $= 0{,}5 \cdot 0{,}40 \cdot 1{,}25 \cdot 2827 \cdot 7{,}0$ $= 4948\,\text{W}$ $\approx 4{,}9\,\text{kW}$.” ¶  ¶ Selitä, mikä oppilaan kaavassa on virhe, ja laske voimalan oikea sähköteho. | Pinta-ala on $A = \pi r^2 = 2827\,\text{m}^2$ ja teho $P = \tfrac{1}{2}\eta\rho A v$ $= 0{,}5 \cdot 0{,}40 \cdot 1{,}25 \cdot 2827 \cdot 7{,}0$ $= 4948\,\text{W}$ $\approx 4{,}9\,\text{kW}$.” ¶  ¶ Selitä, mikä opiskelijan kaavassa on virhe, ja laske voimalan oikea sähköteho. |
| 500 | Silloin mukana on vain häiriöttömän tuulen sekunnissa pyyhkäisypinta-alan läpi kuljettaman ilman massa $\rho A v$, mutta myös ilmakilogramman liike-energia $\tfrac{1}{2}v^2$ kasvaa nopeuden mukana, joten $P \propto v^3$. Kun nopeus on $10\,\text{m/s}$, lukuarvo $10^3$ on $100$ kertaa $10$. | Silloin mukana on vain sen ilman massa $\rho A v$, jonka häiriötön tuuli kuljettaa sekunnissa pyyhkäisypinta-alan läpi, mutta myös ilmakilogramman liike-energia $\tfrac{1}{2}v^2$ kasvaa nopeuden mukana, joten $P \propto v^3$. Kun nopeus on $10\,\text{m/s}$, lukuarvo $10^3$ on $100$ kertaa niin suuri kuin $10$. |
| 501 | Silloin mukana on vain ilmakilogramman liike-energia $\tfrac{1}{2}v^2$, mutta myös häiriöttömän tuulen sekunnissa pyyhkäisypinta-alan läpi kuljettaman ilman massa $\rho A v$ kasvaa nopeuden mukana, joten $P \propto v^3$. | Silloin mukana on vain ilmakilogramman liike-energia $\tfrac{1}{2}v^2$, mutta myös sen ilman massa $\rho A v$, jonka häiriötön tuuli kuljettaa sekunnissa pyyhkäisypinta-alan läpi, kasvaa nopeuden mukana, joten $P \propto v^3$. |
| 502 | Lue kuvaajasta sähköteho molemmilla nopeuksilla ja laske, kuinka monta kertaa suuremmaksi teho kasvaa. Vertaa tulosta arvoon, jonka antaisi teho verrannollisena nopeuden kolmanteen potenssiin, ja selitä ero. | Lue kuvaajasta sähköteho molemmilla nopeuksilla ja laske, kuinka moninkertaiseksi teho kasvaa. Vertaa tulosta arvoon, jonka saisit, jos teho olisi verrannollinen nopeuden kolmanteen potenssiin, ja selitä ero. |
| 503 | Kysyttiin, kuinka monta kertaa suuremmaksi teho kasvaa. | Kysyttiin, kuinka moninkertaiseksi teho kasvaa. |
| 504 | Arvioi ensin päässä, minkä suuruusluokan teho on tuulessa yhden neliömetrin läpi virtaavalla ilmalla. | Arvioi ensin päässä, mitä suuruusluokkaa yhden neliömetrin läpi virtaavan ilman teho on. |
| 505 | Mikä päättely tuottaa vastauksesi? | Miten päättelit vastauksesi? |
| 506 | $\tfrac{1}{2}\rho A v^2 \approx 125\,\text{N}$ on voiman yksikköä, ei tehoa. | Lausekkeen $\tfrac{1}{2}\rho A v^2 \approx 125\,\text{N}$ yksikkö on voiman yksikkö, ei tehon. |
| 507 | Tuulen keskinopeus voimalan kohdalla kasvaa $6{,}0\,\text{m/s}$:sta $9{,}0\,\text{m/s}$:iin, kun voimala rakennetaan korkeammalle tornille. | Tuulen keskinopeus voimalan kohdalla kasvaa $6{,}0\,\text{m/s}$:sta $9{,}0\,\text{m/s}$:iin, kun voimalan torni rakennetaan korkeammaksi. |
| 508 | Kuinka monta kertaa suurempi on voimalan sähköteho voimakkaammalla tuulella? | Kuinka moninkertaiseksi voimalan sähköteho kasvaa? |
| 509 | Kuinka monta kertaa suuremman sähkötehon uusi voimala saa samalla tuulen nopeudella, kun hyötysuhde on sama ja kumpikaan ei saavuta nimellistehoaan? | Kuinka moninkertainen uuden voimalan sähköteho on vanhaan verrattuna samalla tuulen nopeudella, kun hyötysuhde on sama ja kumpikaan ei saavuta nimellistehoaan? |
| 510 | c) Kuinka monta tuntia varastoitu potentiaalienergia riittäisi $40{,}0\,\text{MW}$:n kulutukselle, kun turbiinin ja generaattorin häviöt jätetään tässä huomiotta? | c) Kuinka monta tuntia varastoitu potentiaalienergia riittäisi $40{,}0\,\text{MW}$:n kulutukseen, kun turbiinin ja generaattorin häviöt jätetään tässä huomiotta? |

## fi/FY4/fy4-15/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 511 | Kun nollatasoksi valitaan alaveden pinta, yläaltaan veden potentiaalienergia on $mgh$, ja juuri sen verran se pienenee pudotessaan alaveteen. | Kun nollatasoksi valitaan alaveden pinta, yläaltaan veden potentiaalienergia on $mgh$, ja juuri sen verran se pienenee, kun vesi putoaa alaveteen. |
| 512 | **Kysytty:** kuinka monta kertaa suurempi sähköteho $P_2$ on kuin $P_1$, suhdeluku $x$ **Periaate:** Sähköteho on osuus $\eta$ häiriöttömän tuulen sekunnissa pyyhkäisypinta-alan läpi kuljettaman ilman liike-energiasta. Kun tuuli on nopeampi, ilmaa virtaa sekunnissa enemmän suhteessa $v$ ja jokaisella kilogrammalla on liike-energiaa enemmän suhteessa $v^2$, joten teho on verrannollinen kuutioon $v^3$, kun $\eta$, $\rho$ ja $A$ pysyvät samoina. | **Kysytty:** kuinka moninkertainen sähköteho $P_2$ on tehoon $P_1$ verrattuna, suhdeluku $x$ **Periaate:** Sähköteho on osuus $\eta$ sen ilman liike-energiasta, jonka häiriötön tuuli kuljettaa sekunnissa pyyhkäisypinta-alan läpi. Kun tuuli on nopeampi, sekunnissa virtaavan ilman massa on verrannollinen nopeuteen $v$ ja kilogramman liike-energia sen neliöön $v^2$, joten teho on verrannollinen kuutioon $v^3$, kun $\eta$, $\rho$ ja $A$ pysyvät samoina. |
| 513 | **Vastaus:** noin $3{,}4$ kertaa suurempi, kaksi merkitsevää numeroa kuten tuulen nopeuksissa $6{,}0\,\text{m/s}$ ja $9{,}0\,\text{m/s}$. **Järkevyys:** Ilmaa virtaa $1{,}5$ kertaa enemmän ja jokaisella kilogrammalla on $1{,}5^2 = 2{,}25$ kertaa enemmän liike-energiaa: $1{,}5 \cdot 2{,}25 \approx 3{,}4$. | **Vastaus:** noin $3{,}4$-kertainen, kaksi merkitsevää numeroa kuten tuulen nopeuksissa $6{,}0\,\text{m/s}$ ja $9{,}0\,\text{m/s}$. **Järkevyys:** Ilmaa virtaa $1{,}5$ kertaa niin paljon ja jokaisella kilogrammalla on $1{,}5^2 = 2{,}25$ kertaa niin paljon liike-energiaa: $1{,}5 \cdot 2{,}25 \approx 3{,}4$. |
| 514 | **Kysytty:** kuinka monta kertaa suurempi uuden voimalan sähköteho $P_2$ on kuin vanhan $P_1$, suhdeluku $x$ | **Kysytty:** kuinka moninkertainen uuden voimalan sähköteho $P_2$ on vanhan tehoon $P_1$ verrattuna, suhdeluku $x$ |
| 515 | **Vastaus:** noin $3{,}9$ kertaa suurempi, kaksi merkitsevää numeroa kuten halkaisijassa $82\,\text{m}$. | **Vastaus:** noin $3{,}9$-kertainen, kaksi merkitsevää numeroa kuten halkaisijassa $82\,\text{m}$. |
| 516 | **Mallivastaus:** Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa enemmän potentiaalienergiaa. | **Mallivastaus:** Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa niin paljon potentiaalienergiaa. |
| 517 | **Annettu:** halkaisija $d = 60\,\text{m}$, tuulen nopeus $v = 7{,}0\,\text{m/s}$, ilman tiheys $\rho = 1{,}25\,\text{kg/m}^3$, hyötysuhde $\eta = 0{,}40$; oppilaan tulos $4{,}9\,\text{kW}$ **Kysytty:** oppilaan virhe ja oikea sähköteho $P$ yksikössä $\text{kW}$ | **Annettu:** halkaisija $d = 60\,\text{m}$, tuulen nopeus $v = 7{,}0\,\text{m/s}$, ilman tiheys $\rho = 1{,}25\,\text{kg/m}^3$, hyötysuhde $\eta = 0{,}40$; opiskelijan tulos $4{,}9\,\text{kW}$ **Kysytty:** opiskelijan virhe ja oikea sähköteho $P$ yksikössä $\text{kW}$ |
| 518 | Oppilas käytti nopeutta ensimmäisessä potenssissa. | Opiskelija käytti nopeutta ensimmäisessä potenssissa. |
| 519 | Pinta-ala on $A = \pi \cdot (30\,\text{m})^2 = 2827\,\text{m}^2$, kuten oppilaalla. | Pinta-ala on $A = \pi \cdot (30\,\text{m})^2 = 2827\,\text{m}^2$, kuten opiskelijalla. |
| 520 | **Mallivastaus virheestä:** Oppilaan kaavassa tuulen nopeus on ensimmäisessä potenssissa, vaikka sen pitää olla kolmannessa potenssissa. | **Mallivastaus virheestä:** Opiskelijan kaavassa tuulen nopeus on ensimmäisessä potenssissa, vaikka sen pitää olla kolmannessa potenssissa. |
| 521 | Oikea teho on $7{,}0^2 = 49$ kertaa oppilaan tulos. **Järkevyys:** Oppilaan tulos $4948\,\text{W}$ kerrottuna luvulla $49$ on $242\,452\,\text{W}$, sama kuin oikea tulos. | Oikea teho on $7{,}0^2 = 49$ kertaa opiskelijan tulos. **Järkevyys:** Opiskelijan tulos $4948\,\text{W}$ kerrottuna luvulla $49$ on $242\,452\,\text{W}$, sama kuin oikea tulos. |
| 522 | Tuplaus tukee tulosta: nopeudesta $4\,\text{m/s}$ nopeuteen $8\,\text{m/s}$ teho kasvaa $650 : 80 \approx 8{,}1$-kertaiseksi, ja $2^3 = 8$. | Myös nopeuden kaksinkertaistuminen tukee tulosta: nopeudesta $4\,\text{m/s}$ nopeuteen $8\,\text{m/s}$ teho kasvaa $650 : 80 \approx 8{,}1$-kertaiseksi, ja $2^3 = 8$. |

## fi/FY4/fy4-15/exit-ticket.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 523 | Erotus, noin $6\,\text{MW}$, ei päädy sähköksi: se muuttuu kitkassa putkissa, turbiinissa ja generaattorissa sisäenergiaksi, ja osa jää alaveteen purkautuvan veden liike-energiaksi. | Erotus, noin $6\,\text{MW}$, ei päädy sähköksi: kitka muuttaa siitä osan putkissa, turbiinissa ja generaattorissa sisäenergiaksi, ja osa jää alaveteen purkautuvan veden liike-energiaksi. |
| 524 | Toisen putouskorkeus on kaksi kertaa toisen putouskorkeus. | Toisen putouskorkeus on kaksi kertaa niin suuri kuin toisen. |
| 525 | Korkeamman voimalan virtaama on puolet toisen virtaamasta. Teho on verrannollinen tuloon $Qh$, joten kun $h$ kaksinkertaistuu ja teho pysyy samana, $Q$ puolittuu: jokainen kuutiometri antaa kaksi kertaa enemmän energiaa. | Sen voimalan virtaama, jonka putouskorkeus on suurempi, on puolet toisen virtaamasta. Teho on verrannollinen tuloon $Qh$, joten kun $h$ kaksinkertaistuu ja teho pysyy samana, $Q$ puolittuu: jokainen kuutiometri antaa kaksi kertaa niin paljon energiaa. |

## fi/FY4/fy4-15/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 526 | Kuinka monta kertaa suurempi on yhden ilmakuution liike-energia kovemmalla tuulella? Neljä kertaa suurempi, koska liike-energia riippuu nopeuden neliöstä. | Kuinka moninkertaiseksi yhden ilmakuutiometrin liike-energia kasvaa? Nelinkertaiseksi, koska liike-energia riippuu nopeuden neliöstä. |
| 527 | Kaksi kertaa suurempi, koska nopeus kaksinkertaistuu. | Kaksinkertaiseksi, koska nopeus kaksinkertaistuu. |
| 528 | Kaksinkertainen nopeus antaa $2^2 = 4$ kertaa suuremman liike-energian. Kahdeksan kertaa suurempi, koska nopeus on kaavassa kolmannessa potenssissa. | Kaksinkertainen nopeus antaa $2^2 = 4$ kertaa niin suuren liike-energian. Kahdeksankertaiseksi, koska nopeus on kaavassa kolmannessa potenssissa. |
| 529 | Kuinka monta kertaa suurempi on sähköteho voimakkaammalla tuulella? Noin kaksi kertaa, koska tuulen nopeus kaksinkertaistuu. | Kuinka moninkertainen sähköteho on voimakkaammalla tuulella heikompaan verrattuna? Noin kaksinkertainen, koska tuulen nopeus kaksinkertaistuu. |
| 530 | Kaksinkertainen tuuli tuo roottorin läpi sekunnissa kaksi kertaa enemmän ilmaa, ja lisäksi jokaisella ilmakilogrammalla on nelinkertainen liike-energia. Noin neljä kertaa, koska liike-energia riippuu nopeuden neliöstä. | Kun tuulen nopeus kaksinkertaistuu, roottorin läpi virtaa sekunnissa kaksi kertaa niin paljon ilmaa, ja lisäksi jokaisella ilmakilogrammalla on nelinkertainen liike-energia. Noin nelinkertainen, koska liike-energia riippuu nopeuden neliöstä. |
| 531 | Kaksinkertaisella tuulella roottorin läpi virtaa sekunnissa myös kaksi kertaa enemmän ilmaa, joten teho kasvaa $2 \cdot 4 = 8$ -kertaiseksi. | Kun tuulen nopeus kaksinkertaistuu, roottorin läpi virtaa sekunnissa myös kaksi kertaa niin paljon ilmaa, joten teho kasvaa $2 \cdot 4 = 8$ -kertaiseksi. |
| 532 | Noin kahdeksan kertaa, koska sekä ilman määrä että sen liike-energia kasvavat. | Noin kahdeksankertainen, koska sekä ilman määrä että sen liike-energia kasvavat. |
| 533 | Sekunnissa roottorin läpi virtaa kaksi kertaa enemmän ilmaa, ja jokaisella kilogrammalla on nelinkertainen liike-energia: $2 \cdot 4 = 8$. | Sekunnissa roottorin läpi virtaa kaksi kertaa niin paljon ilmaa, ja jokaisella kilogrammalla on nelinkertainen liike-energia: $2 \cdot 4 = 8$. |
| 534 | Sama Vuoksen vesi virtaa sekä Tainionkosken että Imatran voimalaitoksen läpi, mutta Imatran teho on noin kolme kertaa suurempi. | Sama Vuoksen vesi virtaa sekä Tainionkosken että Imatran voimalaitoksen läpi, mutta Imatran teho on noin kolme kertaa niin suuri kuin Tainionkosken. |
| 535 | Imatran putouskorkeus on $24\,\text{m}$ ja Tainionkosken $7{,}8\,\text{m}$, noin kolme kertaa pienempi. | Imatran putouskorkeus on $24\,\text{m}$ ja Tainionkosken $7{,}8\,\text{m}$ eli noin kolmasosa siitä. |
| 536 | Imatran turbiinien hyötysuhde on noin kolme kertaa parempi kuin Tainionkosken. | Imatran turbiinien hyötysuhde on noin kolme kertaa niin suuri kuin Tainionkosken. |
| 537 | Imatralla vesi putoaa noin kolme kertaa korkeammalta. | Imatralla veden putouskorkeus on noin kolme kertaa niin suuri kuin Tainionkoskella. |
| 538 | Ero syntyy siitä, että Imatralla vesi putoaa noin kolme kertaa korkeammalta. | Ero syntyy siitä, että Imatralla veden putouskorkeus on noin kolme kertaa niin suuri kuin Tainionkoskella. |
| 539 | Kuinka monta kertaa suurempi on sähköteho tuulen nopeudella $10\,\text{m/s}$ kuin nopeudella $5\,\text{m/s}$? | Kuinka monta kertaa niin suuri sähköteho on tuulen nopeudella $10\,\text{m/s}$ kuin nopeudella $5\,\text{m/s}$? |
| 540 | Kysytään, kuinka monta kertaa suurempi teho on: jaa tehot, $1285\,\text{kW} : 144\,\text{kW}$. **Annettu:** taulukosta $P_{5} = 144\,\text{kW}$, kun $v = 5\,\text{m/s}$, ja $P_{10} = 1285\,\text{kW}$, kun $v = 10\,\text{m/s}$ ¶  ¶ **Kysytty:** kuinka monta kertaa suurempi $P_{10}$ on kuin $P_{5}$, suhdeluku $x$ ilman yksikköä ¶  ¶ **Periaate:** Kertoimen saa, kun suurempi teho jaetaan pienemmällä. | Kysytään, kuinka moninkertainen teho on: jaa tehot, $1285\,\text{kW} : 144\,\text{kW}$. **Annettu:** taulukosta $P_{5} = 144\,\text{kW}$, kun $v = 5\,\text{m/s}$, ja $P_{10} = 1285\,\text{kW}$, kun $v = 10\,\text{m/s}$ ¶  ¶ **Kysytty:** kuinka moninkertainen $P_{10}$ on tehoon $P_{5}$ verrattuna, suhdeluku $x$ ilman yksikköä ¶  ¶ **Periaate:** Kertoimen saa, kun suurempi teho jaetaan pienemmällä. |
| 541 | Imatran suhde on noin kolme kertaa suurempi, joten Imatra käyttää vettä paremmin hyödyksi. | Imatran suhde on noin kolme kertaa niin suuri kuin Tainionkosken, joten Imatra käyttää vettä paremmin hyödyksi. |
| 542 | Vastaus kertoo, että vesivoimalan teho on verrannollinen putouskorkeuteen, ja perustelee sen Vuoksen voimalaitosten tehojen ja putouskorkeuksien suhteella. Vastaus selittää, että korkeammalta putoavalla vedellä on enemmän potentiaalienergiaa kilogrammaa kohden ($mgh$). Vastaus kertoo, että tuulivoimalan teho kasvaa tuulen nopeuden kaksinkertaistuessa noin kahdeksankertaiseksi (taulukossa noin $8{,}9$-kertaiseksi), ja käyttää taulukon arvoja. Vastaus selittää kahdeksankertaistumisen sillä, että ilmaa virtaa sekunnissa kaksi kertaa enemmän ja jokaisella kilogrammalla on nelinkertainen liike-energia. | Kerroin, että vesivoimalan teho on verrannollinen putouskorkeuteen, ja perustelin sen Vuoksen voimalaitosten tehojen ja putouskorkeuksien suhteella. Selitin, että korkeammalta putoavalla vedellä on enemmän potentiaalienergiaa kilogrammaa kohden ($mgh$). Kerroin, että tuulivoimalan teho kasvaa tuulen nopeuden kaksinkertaistuessa noin kahdeksankertaiseksi (taulukossa noin $8{,}9$-kertaiseksi), ja käytin taulukon arvoja. Selitin kahdeksankertaistumisen sillä, että ilmaa virtaa sekunnissa kaksi kertaa niin paljon ja jokaisella kilogrammalla on nelinkertainen liike-energia. |
| 543 | Imatran putouskorkeus $24\,\text{m}$ on noin kolme kertaa Tainionkosken $7{,}8\,\text{m}$, ja Imatran teho $192\,\text{MW}$ on noin kolme kertaa Tainionkosken $62\,\text{MW}$. | Imatran putouskorkeus $24\,\text{m}$ on noin kolme kertaa niin suuri kuin Tainionkosken $7{,}8\,\text{m}$, ja Imatran teho $192\,\text{MW}$ on noin kolme kertaa niin suuri kuin Tainionkosken $62\,\text{MW}$. |
| 544 | Kaksinkertaisella tuulella roottorin läpi virtaa sekunnissa kaksi kertaa enemmän ilmaa, ja jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$ neljä kertaa enemmän, joten teho kasvaa noin $2 \cdot 4 = 8$ -kertaiseksi. | Kun tuulen nopeus kaksinkertaistuu, roottorin läpi virtaa sekunnissa kaksi kertaa niin paljon ilmaa, ja jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$ neljä kertaa niin paljon, joten teho kasvaa noin $2 \cdot 4 = 8$ -kertaiseksi. |
| 545 | Putouskorkeus on tässä noin $58$ kertaa Imatran $24\,\text{m}$, joten virtaamaa tarvitaan kymmeniä kertoja vähemmän. | Putouskorkeus on tässä noin $58$ kertaa niin suuri kuin Imatralla ($24\,\text{m}$), joten samaan tehoon riittää vain murto-osa Imatralla tarvittavasta virtaamasta. |
| 546 | Selitä tuulen liike-energian avulla, miksi toinen voimala tuottaa yli kaksi kertaa suuremman tehon, vaikka tuuli on vain kolmanneksen voimakkaampi. Vastaus kertoo, että suuremmalla tuulen nopeudella roottorin läpi virtaa sekunnissa enemmän ilmaa, suhteessa $8 : 6$. Vastaus kertoo, että jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$ suhteessa $(8 : 6)^2$ enemmän. Vastaus yhdistää nämä tehoksi $P \propto v^3$ ja laskee kertoimen $(8 : 6)^3 \approx 2{,}4$. Vastaus mainitsee ehdon: voimalat ovat samanlaiset (sama roottori ja hyötysuhde), ja tuuli on pienempi kuin nopeus, jolla voimala saavuttaa nimellistehonsa. | Selitä tuulen liike-energian avulla, miksi toinen voimala tuottaa yli kaksi kertaa niin suuren tehon kuin ensimmäinen, vaikka tuuli on vain kolmanneksen voimakkaampi. Kerroin, että suuremmalla tuulen nopeudella roottorin läpi virtaa sekunnissa enemmän ilmaa, suhteessa $8 : 6$. Kerroin, että jokaisen ilmakilogramman liike-energia $\tfrac{1}{2}mv^2$ kasvaa suhteessa $(8 : 6)^2$. Yhdistin nämä tehoksi $P \propto v^3$ ja laskin kertoimen $(8 : 6)^3 \approx 2{,}4$. Mainitsin ehdon: voimalat ovat samanlaiset (sama roottori ja hyötysuhde), ja tuulen nopeus on pienempi kuin se nopeus, jolla voimala saavuttaa nimellistehonsa. |
| 547 | Kun tuuli on $8\,\text{m/s}$ eikä $6\,\text{m/s}$, roottorin läpi virtaa sekunnissa $8 : 6 \approx 1{,}33$ kertaa enemmän ilmaa. Lisäksi jokaisella ilmakilogrammalla on liike-energiaa $\tfrac{1}{2}mv^2$, joka on $(8 : 6)^2 \approx 1{,}78$ kertaa suurempi. | Kun tuuli on $8\,\text{m/s}$ eikä $6\,\text{m/s}$, roottorin läpi virtaa sekunnissa $8 : 6 \approx 1{,}33$ kertaa niin paljon ilmaa. Lisäksi jokaisen ilmakilogramman liike-energia $\tfrac{1}{2}mv^2$ on $(8 : 6)^2 \approx 1{,}78$ kertaa niin suuri. |
| 548 | Tämä pätee, kun voimalat ovat samanlaiset eli roottorin pinta-ala ja hyötysuhde ovat samat, ja tuuli on pienempi kuin nopeus, jolla voimala saavuttaa nimellistehonsa. | Tämä pätee, kun voimalat ovat samanlaiset eli roottorin pinta-ala ja hyötysuhde ovat samat, ja tuulen nopeus on pienempi kuin se nopeus, jolla voimala saavuttaa nimellistehonsa. |

## fi/FY4/fy4-15/kalvot.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 549 | **C:** ilmaa virtaa sekunnissa $2$ kertaa enemmän, ja jokaisella kilogrammalla on $4$ kertaa enemmän liike-energiaa: $2 \cdot 4 = 2^3 = 8$. | **C:** ilmaa virtaa sekunnissa $2$ kertaa niin paljon, ja jokaisella kilogrammalla on $4$ kertaa niin paljon liike-energiaa: $2 \cdot 4 = 2^3 = 8$. |

## fi/FY4/fy4-15/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 550 | > **Miksi** sama Vuoksen vesi antaa Imatralla kolme kertaa suuremman tehon kuin Tainionkoskella? | > **Miksi** sama Vuoksen vesi antaa Imatralla kolme kertaa niin suuren tehon kuin Tainionkoskella? |
| 551 | Imatran putouskorkeus on noin kolme kertaa suurempi, ja niin on sen tehokin. | Imatran putouskorkeus on noin kolme kertaa niin suuri kuin Tainionkosken, ja niin on sen tehokin. |
| 552 | Ajassa $t$ häiriötön tuuli, jonka nopeus on $v$, kuljettaisi roottorin pyyhkäisypinta-alan $A = \pi r^2$ läpi ilman, joka täyttää lieriön, jonka pituus on $vt$. | Ajassa $t$ häiriötön tuuli, jonka nopeus on $v$, kuljettaisi roottorin pyyhkäisypinta-alan $A = \pi r^2$ läpi ilmamäärän, joka täyttää lieriön, jonka pituus on $vt$. |
| 553 | Häiriöttömän tuulen tehovirta pyyhkäisypinta-alan läpi on siis $P_\text{tuuli} = \tfrac{1}{2}\rho A v^3$. | Häiriöttömän tuulen teho pyyhkäisypinta-alan läpi on siis $P_\text{tuuli} = \tfrac{1}{2}\rho A v^3$. |
| 554 | Kun tuulen nopeus kaksinkertaistuu, pyyhkäisypinta-alan läpi kulkee sekunnissa kaksi kertaa enemmän ilmaa, ja jokaisella ilmakilogrammalla on neljä kertaa enemmän liike-energiaa. | Kun tuulen nopeus kaksinkertaistuu, pyyhkäisypinta-alan läpi kulkee sekunnissa kaksi kertaa niin paljon ilmaa, ja jokaisella ilmakilogrammalla on neljä kertaa niin paljon liike-energiaa. |
| 555 | Isomman roottorin pinta-ala on $(120 : 82)^2 \approx 2{,}14$ kertaa suurempi, joten tehon pitäisi olla noin $2{,}14 \cdot 1{,}02\,\text{MW} \approx 2{,}2\,\text{MW}$. | Isomman roottorin pinta-ala on $(120 : 82)^2 \approx 2{,}14$ kertaa niin suuri, joten tehon pitäisi olla noin $2{,}14 \cdot 1{,}02\,\text{MW} \approx 2{,}2\,\text{MW}$. |
| 556 | Toinen virhe on olettaa, että kaksinkertainen tuuli antaa kaksinkertaisen tehon. | Toinen virhe on olettaa, että kaksinkertainen tuulen nopeus antaa kaksinkertaisen tehon. |

## fi/FY4/fy4-16/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 557 | Hissi lähtee pohjakerroksesta ylöspäin ja kiihtyy $0{,}80\,\text{m/s}^2$. | Hissi lähtee pohjakerroksesta ylöspäin ja kiihtyy kiihtyvyydellä $0{,}80\,\text{m/s}^2$. |
| 558 | Miten vaa'an lukema on verrattuna lukemaan, kun hissi on paikallaan? | Onko vaa'an lukema silloin suurempi, pienempi vai yhtä suuri kuin hissin ollessa paikallaan? |
| 559 | Mekaaninen energia silti pienenee, koska ilmanvastus tekee matkalla negatiivista työtä, vaikka sen suuruus on painon suuruinen. | Mekaaninen energia silti pienenee, koska ilmanvastus tekee matkalla negatiivista työtä, vaikka ilmanvastus on painon suuruinen. |
| 560 | Oppilas laskee pulkan liukukitkavoiman suoralla rinteellä. | Opiskelija laskee pulkan liukukitkavoiman suoralla rinteellä. |
| 561 | Oppilaan ratkaisu: ”Tukivoima on yhtä suuri kuin paino, $N = mg$, joten kitkavoima on $$\begin{aligned} &F_\mu = \mu mg \\ &= 0{,}200 \cdot 20{,}0\,\text{kg} \\ &\cdot 9{,}81\,\text{m/s}^2 \\ &= 39{,}2\,\text{N} \end{aligned}$$.” ¶  ¶ Piirrä pulkan voimakuvio ja etsi oppilaan ratkaisun virhe. | Opiskelijan ratkaisu: ”Tukivoima on yhtä suuri kuin paino, $N = mg$, joten kitkavoima on $$\begin{aligned} &F_\mu = \mu mg \\ &= 0{,}200 \cdot 20{,}0\,\text{kg} \\ &\cdot 9{,}81\,\text{m/s}^2 \\ &= 39{,}2\,\text{N} \end{aligned}$$.” ¶  ¶ Piirrä pulkan voimakuvio ja etsi opiskelijan ratkaisun virhe. |
| 562 | Pulkka liukuu vaakasuoralla lumella ilman, että sitä työnnetään. | Pulkka liukuu vaakasuoralla lumella, ilman että sitä työnnetään. |
| 563 | Oppilas määrittää puisen laatikon ja laudan välisen liukukitkakertoimen. | Opiskelija määrittää puisen laatikon ja laudan välisen liukukitkakertoimen. |
| 564 | Oppilaat laskivat pulkalla samaa suoraa rinnettä, joka jatkuu tasaisena lumikenttänä. | Opiskelijat laskivat pulkalla samaa suoraa rinnettä, joka jatkuu tasaisena lumikenttänä. |
| 565 | Matkan lukeman epävarmuus on $\Delta x = 1{,}0\,\text{m}$ jokaiselle lukemalle. | Jokaisen matkalukeman epävarmuus on $\Delta x = 1{,}0\,\text{m}$. |
| 566 | Lähtökorkeus vaikuttaa matkaan, koska korkeuden kaksinkertaistus pidensi matkaa yli $19\,\text{m}$. | Lähtökorkeus vaikuttaa matkaan, koska korkeuden kaksinkertaistaminen pidensi matkaa yli $19\,\text{m}$. |
| 567 | Lähtökorkeus vaikuttaa matkaan, koska korkeuden kaksinkertaistus pidensi matkaa yli $19\,\text{m}$. | Lähtökorkeus vaikuttaa matkaan, koska korkeuden kaksinkertaistaminen pidensi matkaa yli $19\,\text{m}$. |
| 568 | Pulkka laskee suoraa rinnettä alas ja jatkaa vaakasuoralle kentälle, jonka päässä on aita $25{,}0\,\text{m}$:n päässä rinteen juuresta. | Pulkka laskee suoraa rinnettä alas ja jatkaa vaakasuoralle kentälle, jolla on aita $25{,}0\,\text{m}$:n päässä rinteen juuresta. |
| 569 | a) Laske hyppääjän putoama matka välillä $0$–$3{,}0\,\text{s}$ summaamalla jokaisen aikavälin keskinopeus kertaa aikaväli. | a) Laske hyppääjän putoama matka välillä $0$–$3{,}0\,\text{s}$: kerro jokaisen aikavälin keskinopeus aikavälin pituudella ja laske tulot yhteen. |
| 570 | Käytä energiaperiaatetta ja oleta, että ilmanvastus on matkan yli keskiarvonsa suuruinen. | Käytä energiaperiaatetta ja oleta, että ilmanvastus on koko matkan ajan keskiarvonsa suuruinen. |

## fi/FY4/fy4-16/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 571 | **Järkevyys:** Ilmanvastus on noin $2{,}4$ kertaa paino $883\,\text{N}$, joten ylöspäin jää noin $1{,}4$ painon verran eli noin $1{,}2\,\text{kN}$. | **Järkevyys:** Ilmanvastus on noin $2{,}4$ kertaa painon ($883\,\text{N}$) suuruinen, joten ylöspäin osoittava kokonaisvoima on noin $1{,}4$ kertaa painon suuruinen eli noin $1{,}2\,\text{kN}$. |
| 572 | Paino tekee työtä potentiaalienergian kautta, tukivoima ei tee työtä, ja liukukitka tekee negatiivisen työn koko rinteen matkalla. | Painon työ otetaan huomioon potentiaalienergian muutoksena, tukivoima ei tee työtä, ja liukukitka tekee negatiivisen työn koko rinteen matkalla. |
| 573 | **Järkevyys:** Hidastusvaiheessa lukema on $800\,\text{N}$, joten hidastuvuus on $$\begin{aligned} &(800 - 735{,}75)\,\text{N} \\ &: 75{,}0\,\text{kg} \\ &\approx 0{,}86\,\text{m/s}^2 \end{aligned}$$, ja nopeus $2{,}3\,\text{m/s}$ häviää noin $2{,}7\,\text{s}$:ssa, mikä vastaa kuvaajan hidastusvaihetta noin hetkestä $6{,}0\,\text{s}$ hetkeen $8{,}7\,\text{s}$. | **Järkevyys:** Hidastusvaiheessa lukema on $800\,\text{N}$, joten hidastuvuus on $$\begin{aligned} &(800 - 735{,}75)\,\text{N} \\ &: 75{,}0\,\text{kg} \\ &\approx 0{,}86\,\text{m/s}^2 \end{aligned}$$, ja nopeus $2{,}3\,\text{m/s}$ pienenee nollaan noin $2{,}7\,\text{s}$:ssa, mikä vastaa kuvaajan hidastusvaihetta noin hetkestä $6{,}0\,\text{s}$ hetkeen $8{,}7\,\text{s}$. |
| 574 | **Järkevyys:** Ilmanvastus on noin kolme kertaa paino $687\,\text{N}$, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu, kuten pitää. | **Järkevyys:** Ilmanvastus on noin kolme kertaa painon ($687\,\text{N}$) suuruinen, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu, kuten pitää. |
| 575 | **Kysytty:** miten vaa'an lukema on verrattuna lukemaan, kun ylöspäin liikkuva hissi hidastaa pysähtyäkseen. | **Kysytty:** onko vaa'an lukema suurempi, pienempi vai yhtä suuri kuin levossa, kun ylöspäin liikkuva hissi hidastaa pysähtyäkseen. |
| 576 | **Annettu:** $m = 20{,}0\,\text{kg}$, $\alpha = 30{,}0\,{}^\circ$, $\mu = 0{,}200$, pulkka liukuu rinnettä alas; oppilaan tulos $39{,}2\,\text{N}$; $g = 9{,}81\,\text{m/s}^2$ **Kysytty:** oppilaan virhe ja oikea liukukitkavoima $F_\mu$ yksikössä $\text{N}$ | **Annettu:** $m = 20{,}0\,\text{kg}$, $\alpha = 30{,}0\,{}^\circ$, $\mu = 0{,}200$, pulkka liukuu rinnettä alas; opiskelijan tulos $39{,}2\,\text{N}$; $g = 9{,}81\,\text{m/s}^2$ **Kysytty:** opiskelijan virhe ja oikea liukukitkavoima $F_\mu$ yksikössä $\text{N}$ |
| 577 | Oppilas oletti, että tukivoima kumoaa koko painon, mikä pätee vain vaakasuoralla pinnalla. | Opiskelija oletti, että tukivoima kumoaa koko painon, mikä pätee vain vaakasuoralla pinnalla. |
| 578 | Kohtisuoraan rinnettä ei kiihtyvyyttä, joten $\Sigma F_y = 0$: $N - mg\cos\alpha = 0$ ja $N = mg\cos\alpha$, joten $F_\mu = \mu N = \mu mg\cos\alpha$ | Rinnettä vastaan kohtisuorassa suunnassa ei ole kiihtyvyyttä, joten $\Sigma F_y = 0$: $N - mg\cos\alpha = 0$ ja $N = mg\cos\alpha$, joten $F_\mu = \mu N = \mu mg\cos\alpha$ |
| 579 | Oppilaan virhe oli kirjoittaa $N = mg$ rinteellä; oikein $N = mg\cos\alpha$. | Opiskelijan virhe oli kirjoittaa $N = mg$ rinteellä; oikein $N = mg\cos\alpha$. |
| 580 | Oppilaan tulos $39{,}2\,\text{N}$ on liian suuri tekijällä $1 : \cos 30{,}0\,{}^\circ \approx 1{,}15$, ja $34{,}0\,\text{N}\cdot 1{,}155 \approx 39{,}2\,\text{N}$. | Opiskelijan tulos $39{,}2\,\text{N}$ on $1 : \cos 30{,}0\,{}^\circ \approx 1{,}15$ kertaa oikean tuloksen suuruinen, ja $34{,}0\,\text{N}\cdot 1{,}155 \approx 39{,}2\,\text{N}$. |
| 581 | Kerroin $0{,}08$ on pieni, kuten liukuvalle pulkalle lumella pitääkin, ja se on pienempi kuin $1$. | Kerroin $0{,}08$ on pieni, kuten lumella liukuvan pulkan kitkakertoimen pitääkin olla, ja se on pienempi kuin $1$. |
| 582 | Potentiaalienergian väheneminen kuluu kitkan tekemään negatiiviseen työhön, ensin rinteessä ja sitten tasaisella. | Kitka muuttaa potentiaalienergian sisäenergiaksi, ensin rinteessä ja sitten tasaisella. |
| 583 | Kitka kuluttaa rinteessä korkeuden verran $0{,}060\cdot 15{,}85\,\text{m} = 0{,}95\,\text{m}$ ja tasaisella $0{,}150\cdot 20{,}0\,\text{m} = 3{,}00\,\text{m}$, yhteensä $3{,}95\,\text{m}$ kuten pitää. | Kitkan kuluttama energia vastaa rinteessä korkeuseroa $0{,}060\cdot 15{,}85\,\text{m} = 0{,}95\,\text{m}$ ja tasaisella korkeuseroa $0{,}150\cdot 20{,}0\,\text{m} = 3{,}00\,\text{m}$, yhteensä $3{,}95\,\text{m}$ kuten pitää. |
| 584 | **Järkevyys:** Keskimääräinen ilmanvastus on noin $2{,}9$ kertaa paino $765\,\text{N}$, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu. | **Järkevyys:** Keskimääräinen ilmanvastus on noin $2{,}9$ kertaa painon ($765\,\text{N}$) suuruinen, joten kokonaisvoima osoittaa ylös ja hyppääjä hidastuu. |
| 585 | Hississä paino on levyn lukema vain, kun hissi ei kiihdy, joten kiihtyvyys saadaan lukeman ja painon erotuksesta. | Hississä levyn lukema on painon suuruinen vain, kun hissi ei kiihdy, joten kiihtyvyys saadaan lukeman ja painon erotuksesta. |

## fi/FY4/fy4-16/exit-ticket.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 586 | Miksi levosta lähtevän pulkan pysähtymiskohdan vaakamatka mäen huipusta ei riipu pulkan massasta? | Miksi vaakasuora matka mäen huipusta pysähtymiskohtaan ei riipu levosta lähtevän pulkan massasta? |

## fi/FY4/fy4-16/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 587 | Jokainen ratkaisu alkaa voimakuviosta, ja oppilas valitsee kysymyksen mukaan liikeyhtälön tai energiaperiaatteen: hississä vaaka mittaa tukivoimaa $N = m(g + a)$, rajanopeudella ilmanvastuksen työ on $-mgh$, ja suoralla rinteellä liukukitkan työ $-\mu mgx$ riippuu vaakamatkasta, joten pulkka pysähtyy vaakamatkan $h/\mu$ päähän huipusta. | Jokainen ratkaisu alkaa voimakuviosta, ja opiskelija valitsee kysymyksen mukaan liikeyhtälön tai energiaperiaatteen: hississä vaaka mittaa tukivoimaa $N = m(g + a)$, rajanopeudella ilmanvastuksen työ on $-mgh$, ja suoralla rinteellä liukukitkan työ $-\mu mgx$ riippuu vaakamatkasta, joten pulkka pysähtyy vaakamatkan $h/\mu$ päähän huipusta. |
| 588 | Tutki-vaiheen taulukossa $30^\circ$:n rinteeltä tuleva pulkka on juurella nopeudessa $9{,}87\,\text{m/s}$ ja $10^\circ$:n rinteeltä tuleva vain $7{,}14\,\text{m/s}$. | Tutki-vaiheen taulukossa $30^\circ$:n rinteeltä tulevan pulkan nopeus juurella on $9{,}87\,\text{m/s}$ ja $10^\circ$:n rinteeltä tulevan vain $7{,}14\,\text{m/s}$. |
| 589 | Tämä pätisi ilman kitkaa: silloin kumpikin olisi juurella nopeudessa $\sqrt{2gh}$. Kitka kuitenkin tekee negatiivista työtä koko rinteen matkalla, ja taulukossa juurinopeudet eroavat selvästi. | Tämä pätisi ilman kitkaa: silloin kummankin nopeus juurella olisi $\sqrt{2gh}$. Kitka kuitenkin tekee negatiivista työtä koko rinteen matkalla, ja taulukossa nopeudet rinteen juurella eroavat selvästi. |
| 590 | Taulukossa juurinopeudet eivät ole samat. | Taulukossa nopeudet rinteen juurella eivät ole samat. |
| 591 | Vastaus kertoo, että vaaka mittaa tukivoimaa ja että lukema on painoa suurempi, kun kiihtyvyys osoittaa ylös, ja pienempi, kun se osoittaa alas, mutta tasaisella nopeudella sama kuin levossa. Vastaus käyttää kuvaajan lukuja, esimerkiksi $650\,\text{N}$ lähdössä ja noin $589\,\text{N}$ tasaisella nopeudella. Vastaus selittää, että jyrkässä rinteessä kitka tekee vähemmän negatiivista työtä, koska tukivoima ja kitka ovat pienempiä ja matka lyhyempi. Vastaus toteaa taulukosta, että $x_1 + x_2$ on joka rivillä $60\,\text{m}$, ja kertoo, että taulukon luvut ovat mallin arvoja. | Kerroin, että vaaka mittaa tukivoimaa ja että lukema on painoa suurempi, kun kiihtyvyys osoittaa ylös, ja pienempi, kun se osoittaa alas, mutta tasaisella nopeudella sama kuin levossa. Käytin kuvaajan lukuja, esimerkiksi $650\,\text{N}$ lähdössä ja noin $589\,\text{N}$ tasaisella nopeudella. Selitin, että jyrkässä rinteessä kitka tekee vähemmän negatiivista työtä, koska tukivoima ja kitka ovat pienempiä ja matka lyhyempi. Totesin taulukosta, että $x_1 + x_2$ on joka rivillä $60\,\text{m}$, ja kerroin, että taulukon luvut ovat mallin arvoja. |
| 592 | Keskimääräinen ilmanvastus on $45\,\text{kJ} / 40\,\text{m} \approx 1{,}1\,\text{kN}$, noin $1{,}5$-kertainen paino ($765\,\text{N}$), joten hyppääjä hidastuu, kuten tehtävässä. | Keskimääräinen ilmanvastus on $45\,\text{kJ} / 40\,\text{m} \approx 1{,}1\,\text{kN}$, noin $1{,}5$ kertaa painon ($765\,\text{N}$) suuruinen, joten hyppääjä hidastuu, kuten tehtävässä. |
| 593 | Enemmän kuin $60\,\text{kg}$ sitä enemmän, mitä nopeammin hissi liikkuu. | Enemmän kuin $60\,\text{kg}$, ja sitä enemmän, mitä nopeammin hissi liikkuu. |
| 594 | Hissi lähtee alaspäin ja kiihtyy $1{,}20\,\text{m/s}^2$. | Hissi lähtee alaspäin ja kiihtyy kiihtyvyydellä $1{,}20\,\text{m/s}^2$. |

## fi/FY4/fy4-16/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 595 | Kun hissi lähtee ylös ja kiihtyy $1{,}0\,\text{m/s}^2$, $60{,}0\,\text{kg}$:n ihmisen tukivoima on $649\,\text{N}$ eli pyöristettynä $650\,\text{N}$ kuten kuvaajassa, ja vaaka näyttää $66\,\text{kg}$. | Kun hissi lähtee ylös ja kiihtyy kiihtyvyydellä $1{,}0\,\text{m/s}^2$, $60{,}0\,\text{kg}$:n ihmisen tukivoima on $649\,\text{N}$ eli pyöristettynä $650\,\text{N}$ kuten kuvaajassa, ja vaaka näyttää $66\,\text{kg}$. |
| 596 | **Yksikkömuunnokset.** Ei tarvita: suureet ovat SI-yksiköissä, kitkakerroin on yksikötön ja kulma on asteina laskimen asteasetuksella. | **Yksikkömuunnokset.** Ei tarvita: suureet ovat SI-yksiköissä, kitkakerroin on yksikötön ja kulma syötetään laskimeen asteina. |
| 597 | Levosta korkeudelta $h$ lähtenyt pulkka pysähtyy vaakamatkan $h/\mu$ päähän huipusta, kun rata on suorista osuuksista, kitkakerroin on sama koko matkalla, muut voimat eivät tee työtä eikä osuuksien liitoskohdissa häviä energiaa. | Levosta korkeudelta $h$ lähtenyt pulkka pysähtyy vaakamatkan $h/\mu$ päähän huipusta, kun rata koostuu suorista osuuksista, kitkakerroin on sama koko matkalla, muut voimat eivät tee työtä eikä osuuksien liitoskohdissa häviä energiaa. |

## fi/FY4/fy4-16/meta.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 598 | Voimakuvio: soveltavan tunnin tilanteissa oppilas piirtää voimakuvion itse ennen liikeyhtälöä. | Voimakuvio: soveltavan tunnin tilanteissa opiskelija piirtää voimakuvion itse ennen liikeyhtälöä. |

## fi/FY4/fy4-17/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 599 | Oppilas laski nosteen näin: "Noste on syrjäytetyn veden paino, joten $F_\text{noste} = \rho V g = 19{,}6\,\text{N}$." ¶  ¶ Etsi oppilaan ajatusvirhe ja laske noste oikein. | Opiskelija laski nosteen näin: "Noste on syrjäytetyn veden paino, joten $F_\text{noste} = \rho V g = 19{,}6\,\text{N}$." ¶  ¶ Etsi opiskelijan ajatusvirhe ja laske noste oikein. |
| 600 | Kuvaajassa on vaa'an lukema $T$ sen mukaan, kuinka syvällä kappaleen alapinta on veden pinnan alapuolella. | Kuvaajassa on vaa'an lukema $T$ kappaleen alapinnan syvyyden funktiona. Syvyys mitataan veden pinnasta. |
| 601 | Joessa vesi on makeaa ja meressä suolaista, jolloin meriveden tiheys on $1{,}02 \cdot 10^3\,\text{kg/m}^3$ eli hieman makeaa vettä suurempi. | Joessa vesi on makeaa ja meressä suolaista. Meriveden tiheys on $1{,}02 \cdot 10^3\,\text{kg/m}^3$ eli hieman suurempi kuin makean veden. |
| 602 | Mitä laivan syväykselle tapahtuu? | Miten laivan syväys eli rungon pohjan syvyys veden pinnasta muuttuu? |
| 603 | Suolaisen veden tiheys on suurempi, joten sama paino kannatetaan pienemmällä syrjäytetyllä tilavuudella. Noste on edelleen yhtä suuri kuin laivan paino, mutta laiva ei tarvitse yhtä syvää upotusta. | Suolaisen veden tiheys on suurempi, joten laivan paino kumoutuu jo pienemmällä syrjäytetyllä tilavuudella. Noste on edelleen yhtä suuri kuin laivan paino, mutta laivan ei tarvitse olla yhtä syvällä. |
| 604 | Kuution sivu on $0{,}200\,\text{m}$, ja se on kokonaan veden alla niin, että yläpinta on $0{,}150\,\text{m}$ syvyydessä. | Kuution sivu on $0{,}200\,\text{m}$, ja se on kokonaan veden alla niin, että yläpinta on $0{,}150\,\text{m}$:n syvyydessä. |

## fi/FY4/fy4-17/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 605 | **Kysytty:** noste $F_\text{noste}$ yksikössä $\text{N}$ ja oppilaan virhe | **Kysytty:** noste $F_\text{noste}$ yksikössä $\text{N}$ ja opiskelijan virhe |
| 606 | Oppilas käytti koko tilavuutta $V$, vaikka kelluva kappale syrjäyttää vain veden alla olevan osansa verran. Oppilaan tulos olisi oikea vain kokonaan veden alla olevalle kappaleelle. | Opiskelija käytti koko tilavuutta $V$, vaikka kelluva kappale syrjäyttää vain veden alla olevan osansa verran. Opiskelijan tulos olisi oikea vain kokonaan veden alla olevalle kappaleelle. |
| 607 | Oppilaan virhe oli käyttää koko tilavuutta syrjäytetyn tilavuuden tilalla; hänen tuloksensa $19{,}6\,\text{N}$ on kaksinkertainen. | Opiskelijan virhe oli käyttää koko tilavuutta syrjäytetyn tilavuuden tilalla; hänen tuloksensa $19{,}6\,\text{N}$ on kaksinkertainen. |
| 608 | Lautan massaa ei ole annettu, joten nuolten pituus on yhtä suuri mutta ei mitoitettu. | Lautan massaa ei ole annettu, joten nuolet piirretään yhtä pitkiksi, mutta niiden pituus ei perustu laskettuun arvoon. |
| 609 | Metrin syvyys on sopiva painavalle, mutta matalalle proomulle. | Metrin syvyys on sopiva painavalle mutta matalalle proomulle. |
| 610 | Joessa laiva syrjäyttää tilavuuden $V_1 = \dfrac{G}{\rho_1 g}$ ja meressä $V_2 = \dfrac{G}{\rho_2 g}$, ja koska $\rho_2 = 1{,}02 \cdot 10^3\,\text{kg/m}^3$ on suurempi kuin $\rho_1 = 1000\,\text{kg/m}^3$, tilavuus on pienempi, noin kaksi prosenttia. | Joessa laiva syrjäyttää tilavuuden $V_1 = \dfrac{G}{\rho_1 g}$ ja meressä $V_2 = \dfrac{G}{\rho_2 g}$, ja koska $\rho_2 = 1{,}02 \cdot 10^3\,\text{kg/m}^3$ on suurempi kuin $\rho_1 = 1000\,\text{kg/m}^3$, tilavuus on noin kaksi prosenttia pienempi. |
| 611 | **Järkevyys:** Kymmenen kuutiometriä ilmaa painaa noin $13\,\text{kg}$, ja helium painaa siitä vain noin $1{,}8\,\text{kg}$. | **Järkevyys:** Kymmenen kuutiometriä ilmaa painaa noin $13\,\text{kg}$, ja sama tilavuus heliumia vain noin $1{,}8\,\text{kg}$. |
| 612 | Kuorman massa $9{,}1\,\text{kg}$ on tällainen. | Kuorman massa $9{,}1\,\text{kg}$ sopii tähän. |
| 613 | Jäävuoren massaa ei ole annettu, joten nuolten pituus on yhtä suuri mutta ei mitoitettu. | Jäävuoren massaa ei ole annettu, joten nuolet piirretään yhtä pitkiksi, mutta niiden pituus ei perustu laskettuun arvoon. |
| 614 | Massaa ei ole annettu, joten nuolten pituus on yhtä suuri mutta ei mitoitettu. | Massaa ei ole annettu, joten nuolet piirretään yhtä pitkiksi, mutta niiden pituus ei perustu laskettuun arvoon. |
| 615 | **Järkevyys:** Noste on $\dfrac{1000}{600} = 1{,}67$ kertaa paino, joten kokonaisvoima on $0{,}67$ kertaa paino ja kiihtyvyys on $0{,}67g \approx 6{,}5\,\text{m/s}^2$. | **Järkevyys:** Noste on $\dfrac{1000}{600} = 1{,}67$ kertaa painon suuruinen, joten kokonaisvoima on $0{,}67$ kertaa painon suuruinen ja kiihtyvyys on $0{,}67g \approx 6{,}5\,\text{m/s}^2$. |

## fi/FY4/fy4-17/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 616 | Noste otetaan mukaan voimakuvioon ja liikeyhtälöön: simulaatiosta nähdään, että noste on syrjäytetyn nesteen paino ja riippuu syrjäytetystä tilavuudesta eikä kappaleen aineesta, että kelluvalla kappaleella $F_\text{noste} = G$ ja veden alla on tiheyksien suhteen verran tilavuutta ja että kokonaan veden alla noste ei riipu syvyydestä. | Noste otetaan mukaan voimakuvioon ja liikeyhtälöön: simulaatiosta nähdään, että noste on syrjäytetyn nesteen paino ja riippuu syrjäytetystä tilavuudesta eikä kappaleen aineesta, että kelluvalla kappaleella $F_\text{noste} = G$ ja veden alla oleva osuus tilavuudesta on tiheyksien suhde ja että kokonaan veden alla noste ei riipu syvyydestä. |
| 617 | Kellumisessa noste on yhtä suuri kuin paino, ja siitä seuraa, että veden alla on tiheyksien suhde $\dfrac{450}{1000} = 0{,}45$. | Kellumisessa noste on yhtä suuri kuin paino, ja siitä seuraa, että veden alla oleva osuus on tiheyksien suhde $\dfrac{450}{1000} = 0{,}45$. |
| 618 | Veden alla on tiheyksien suhde $\dfrac{450}{1000} = 0{,}45$, eli $45\,\%$. | Veden alla oleva osuus on tiheyksien suhde $\dfrac{450}{1000} = 0{,}45$, eli $45\,\%$. |
| 619 | Alumiinikuutiota pidetään tangolla veden alla, ja sitä työnnetään yhä syvemmälle, kunnes se on kokonaan veden alla. | Alumiinikuutio lasketaan tangon varassa vähitellen veteen, kunnes se on kokonaan veden alla. |
| 620 | Noste pienenee, koska kuutio on vaikeampi pitää paikallaan. | Noste pienenee, koska kuutiota on vaikeampi pitää paikallaan. |
| 621 | *Alusta* palauttaa kuution lähtöön. | *Alusta* palauttaa kuution lähtötilanteeseen. |
| 622 | Alkutila valitsee veden, kuution tilavuuden $1{,}0\,\text{dm}^3$ ja tangon, joka pitää kuution kokonaan veden alla. | Paina *Alkutila*: nesteenä on vesi, kuution tilavuus on $1{,}0\,\text{dm}^3$ ja tanko pitää kuution kokonaan veden alla. |
| 623 | Paino sen sijaan vaihtelee, ja tangon voima on painon ja nosteen erotus: mäntykuution tanko painaa alas ja teräskuution tanko vetää ylös. | Paino sen sijaan vaihtelee, ja tangon voima on painon ja nosteen erotus: tanko painaa mäntykuutiota alas ja vetää teräskuutiota ylös. |
| 624 | Alkutila valitsee veden, tilavuuden $1{,}0\,\text{dm}^3$ ja vapautuksen veden pinnalta. | Paina *Alkutila*: nesteenä on vesi, kuution tilavuus on $1{,}0\,\text{dm}^3$ ja kuutio vapautetaan veden pinnalta. |
| 625 | Kelluvalla kuutiolla noste on painon suuruinen, ja veden alla on tiheyksien suhteen verran tilavuutta. | Kelluvalla kuutiolla noste on painon suuruinen, ja veden alla oleva osuus tilavuudesta on tiheyksien suhde. |
| 626 | Alkutila valitsee alumiinikuution, veden ja tangon. | Paina *Alkutila*: valittuina ovat alumiinikuutio, vesi ja tanko. |
| 627 | Alkutila valitsee teräskuution ja vapauttamisen veden pinnalta. | Paina *Alkutila*: valittuna on teräskuutio, joka vapautetaan veden pinnalta. |
| 628 | Elohopean tiheys on suurempi kuin teräksen, joten noste on painon suuruinen jo osittain upoksissa. | Elohopean tiheys on suurempi kuin teräksen, joten noste on painon suuruinen jo silloin, kun kuutio on osittain upoksissa. |
| 629 | Elohopeassa nostetta on paljon, koska elohopea on tiheää: koko kuution upottaessa noste olisi $133\,\text{N}$, suurempi kuin paino $76{,}5\,\text{N}$. | Elohopeassa nostetta on paljon, koska elohopea on tiheää: jos koko kuutio olisi upoksissa, noste olisi $133\,\text{N}$, suurempi kuin paino $76{,}5\,\text{N}$. |
| 630 | Vastaus kertoo, että noste on syrjäytetyn veden paino ja riippuu syrjäytetystä tilavuudesta eikä kuution aineesta tai painosta; omana lukemana esimerkiksi sama noste $9{,}81\,\text{N}$ männyllä ja teräksellä. Vastaus kertoo, että kelluvalla kuutiolla noste on yhtä suuri kuin paino ja kokonaisvoima on nolla. Vastaus kertoo, että veden alla oleva osuus on kuution ja veden tiheyksien suhde, omalla simulaation lukemalla perusteltuna (männyllä $45{,}0\,\%$, jäällä $91{,}7\,\%$). Vastaus selittää, miksi alumiinikuutio ei kellu: sen paino on suurempi kuin noste silloinkin, kun kuutio on kokonaan veden alla. | Kerroin, että noste on syrjäytetyn veden paino ja riippuu syrjäytetystä tilavuudesta eikä kuution aineesta tai painosta, ja käytin omaa lukemaani, esimerkiksi samaa nostetta $9{,}81\,\text{N}$ männyllä ja teräksellä. Kerroin, että kelluvalla kuutiolla noste on yhtä suuri kuin paino ja kokonaisvoima on nolla. Kerroin, että veden alla oleva osuus on kuution ja veden tiheyksien suhde, ja perustelin sen simulaation lukemalla (männyllä $45{,}0\,\%$, jäällä $91{,}7\,\%$). Selitin, miksi alumiinikuutio ei kellu: sen paino on suurempi kuin noste silloinkin, kun kuutio on kokonaan veden alla. |
| 631 | Vene on makeassa vedessä, ja se voi kellua korkeintaan niin, että koko vene on veden alla. | Vene on makeassa vedessä. Kuorma on suurimmillaan, kun vene kelluu vielä mutta on juuri ja juuri kokonaan veden alla. |
| 632 | Kysytään lisäkuormaa, jonka vene voi kantaa oman massansa lisäksi: noste vastaa kokonaisuutta $\rho V$. | Kysytään lisäkuormaa, jonka vene voi kantaa oman massansa lisäksi: noste kannattelee veneen ja kuorman yhteistä massaa, joka on $\rho V$. |

## fi/FY4/fy4-17/lesson.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 633 | Nesteessä olevaan kappaleeseen vaikuttavat painon ja nosteen lisäksi tarvittaessa lanka tai pohja ja liikkuvaan kappaleeseen nesteen vastus. | Nesteessä olevaan kappaleeseen vaikuttavat paino ja noste. Lisäksi siihen voi vaikuttaa lanka tai pohja, ja liikkuvaan kappaleeseen vaikuttaa myös nesteen vastus. |
| 634 | Jos noste ja paino ovat yhtä suuret, kokonaan veden alla oleva levossa oleva kappale pysyy paikallaan; sen keskitiheys on sama kuin nesteen. Voimat määräävät kiihtyvyyden suunnan, eivät aina sen hetken liikesuuntaa. | Jos noste ja paino ovat yhtä suuret, kokonaan veden alla levossa oleva kappale pysyy paikallaan; sen keskitiheys on sama kuin nesteen. Voimat määräävät kiihtyvyyden suunnan, mutta kappale voi hetkellisesti liikkua toiseen suuntaan. |
| 635 | Jos kappale vapautetaan, liikeyhtälö on heti vapautushetkellä, kun nesteen vastus on vielä nolla, $F_\text{noste} - G = ma$ positiivisen suunnan ollessa ylös: tiheämpi kuin neste uppoaa ja harvempi nousee. | Jos kappale vapautetaan, liikeyhtälö on heti vapautushetkellä, kun nesteen vastus on vielä nolla, $F_\text{noste} - G = ma$ positiivisen suunnan ollessa ylös: nestettä tiheämpi kappale uppoaa ja harvempi nousee. |
| 636 | Se ei riipu kappaleen aineesta, eikä syvyydestä, kun kappale on kokonaan nesteessä ja nesteen tiheys ja $g$ ovat vakiot. | Se ei riipu kappaleen aineesta eikä syvyydestä, kun kappale on kokonaan nesteessä ja nesteen tiheys ja $g$ ovat vakiot. |

## fi/FY4/koe/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 637 | Nopeus on verrannollinen korkeuden neliöjuureen: nelinkertainen korkeus antaa $\sqrt{4} = 2$ kertaa suuremman nopeuden eli $2v$. | Nopeus on verrannollinen korkeuden neliöjuureen: nelinkertainen korkeus antaa $\sqrt{4} = 2$ kertaa niin suuren nopeuden eli $2v$. |
| 638 | Vastaus $53\,\text{N}$ unohtaa nosteen, $20\,\text{N}$ on pelkkä noste, ja $73\,\text{N}$ syntyy, jos noste lasketaan painon kanssa samaan suuntaan. | Vastaus $53\,\text{N}$ syntyy, jos noste unohtuu, $20\,\text{N}$ on pelkkä noste, ja $73\,\text{N}$ syntyy, jos noste lasketaan painon kanssa samaan suuntaan. |
| 639 | Laatikko hidastuu tien suhteen noin $2{,}9\,\text{m/s}^2$, vähemmän kuin auto. | Laatikon hidastuvuus tien suhteen on noin $2{,}9\,\text{m/s}^2$ eli pienempi kuin auton. |
| 640 | Nopeus on kuitenkin lausekkeessa $\mu = \tfrac{v^2}{2gs}$ toisessa potenssissa, joten sen osuus kertoimen epävarmuudesta on noin $4\,\%$, kaksi kertaa matkan osuus. | Nopeus on kuitenkin lausekkeessa $\mu = \tfrac{v^2}{2gs}$ toisessa potenssissa, joten sen osuus kertoimen epävarmuudesta on noin $4\,\%$ eli kaksi kertaa niin suuri kuin matkan osuus. |
| 641 | **Järkevyys:** Liikkuva massa kasvaa $2{,}5$-kertaiseksi, joten nopeus pienenee $2{,}5$-osaan: $1{,}5\,\text{m/s} : 2{,}5 = 0{,}60\,\text{m/s}$. | **Järkevyys:** Liikkuva massa kasvaa $2{,}5$-kertaiseksi, joten uusi nopeus saadaan jakamalla alkuperäinen nopeus luvulla $2{,}5$: $1{,}5\,\text{m/s} : 2{,}5 = 0{,}60\,\text{m/s}$. |
| 642 | **Järkevyys:** Voima on noin $60$ kertaa päämallin paino $49\,\text{N}$. | **Järkevyys:** Voima on noin $60$ kertaa päämallin painon ($49\,\text{N}$) suuruinen. |
| 643 | **Periaate:** Nopeus $v$ pysähtyy painuman matkalla $s$. | **Periaate:** Päämalli pysähtyy nopeudesta $v$ painuman matkalla $s$. |
| 644 | Koska kuvaajan muoto pysyy samana, myös huippuarvo on yhtä monta kertaa keskiarvo kuin mittauksessa. | Koska kuvaajan muoto pysyy samana, myös huippuarvon ja keskiarvon suhde on sama kuin mittauksessa. |
| 645 | **Sijoitus:** Mitattu kypärä: $a_1 = \dfrac{\left(5{,}42\,\tfrac{\text{m}}{\text{s}}\right)^2}{2 \cdot 0{,}024\,\text{m}} \approx 613\,\tfrac{\text{m}}{\text{s}^2}$, joten huippuarvo on $\tfrac{950}{613} \approx 1{,}55$ kertaa keskiarvo. | **Sijoitus:** Mitattu kypärä: $a_1 = \dfrac{\left(5{,}42\,\tfrac{\text{m}}{\text{s}}\right)^2}{2 \cdot 0{,}024\,\text{m}} \approx 613\,\tfrac{\text{m}}{\text{s}^2}$, joten huippuarvo on $\tfrac{950}{613} \approx 1{,}55$ kertaa keskiarvon suuruinen. |
| 646 | **Järkevyys:** Painuma pienenee $2{,}4$-osaan, joten kiihtyvyys kasvaa $2{,}4$-kertaiseksi: $2{,}4 \cdot 950\,\tfrac{\text{m}}{\text{s}^2} = 2280\,\tfrac{\text{m}}{\text{s}^2}$, sama tulos. | **Järkevyys:** Uusi painuma on mitattu painuma jaettuna luvulla $2{,}4$, joten kiihtyvyys kasvaa $2{,}4$-kertaiseksi: $2{,}4 \cdot 950\,\tfrac{\text{m}}{\text{s}^2} = 2280\,\tfrac{\text{m}}{\text{s}^2}$, sama tulos. |
| 647 | Törmäyksessä pysäytettävä liike-energia kasvaa nopeuden neliössä. | Törmäyksessä pysähtyvän pään liike-energia on verrannollinen nopeuden neliöön. |

## fi/FY4/koe/tasks.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 648 | Miten vaa'an henkilöön kohdistaman tukivoiman suuruus $N$ suhtautuu henkilön painon suuruuteen $G$ hidastumisen aikana? | Vaaka kohdistaa henkilöön tukivoiman $N$, ja henkilön paino on $G$. Mikä väite voimien suuruuksista pitää paikkansa hidastumisen aikana? |
| 649 | Miksi turvatyyny suojaa kuljettajan päätä paremmin kuin rattiin osuminen? | Miksi kuljettajan pää vammautuu vähemmän, kun se osuu turvatyynyyn eikä rattiin? |
| 650 | Määritä vaunun kiihtyvyys sen kiihdyttäessä. | Määritä vaunun kiihtyvyys kiihdytyksen aikana. |
| 651 | Kuinka suuri kokonaisvoima vaunuun vaikuttaa sen kiihdyttäessä? | Kuinka suuri kokonaisvoima vaunuun vaikuttaa kiihdytyksen aikana? |
| 652 | Ilmanvastusta laatikkoon ei oteta huomioon. | Laatikkoon vaikuttavaa ilmanvastusta ei oteta huomioon. |
| 653 | Tässä tehtävässä kypärä läpäisee iskutestin, jos päämallin suurin kiihtyvyys on enintään $2450\,\text{m/s}^2$ eli $250$ kertaa putoamiskiihtyvyys. | Tässä tehtävässä kypärä läpäisee iskutestin, jos päämallin suurin kiihtyvyys on enintään $2450\,\text{m/s}^2$ eli $250$ kertaa putoamiskiihtyvyyden suuruinen. |
| 654 | $F \approx 3{,}1\,\text{kN}$, noin $60$ kertaa päämallin paino. | $F \approx 3{,}1\,\text{kN}$, noin $60$ kertaa päämallin painon suuruinen. |

## fi/FY4/rutiinit/fy4-r-energiahavio.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 655 | He lähtevät levosta ja laskevat rinnettä, jonka korkeusero on ${{h}}\,\text{m}$. | Kelkkailija lähtee levosta ja laskee rinnettä, jonka korkeusero on ${{h}}\,\text{m}$. |
| 656 | **Periaate.** Valitaan nollataso alas. | **Periaate.** Valitaan nollataso laskun alapäähän. |
| 657 | **Järkevyys.** Häviö ja liike-energia ovat yhteensä alun potentiaalienergia: ${{a}}\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$. | **Järkevyys.** Häviön ja liike-energian summa on yhtä suuri kuin alun potentiaalienergia: ${{a}}\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$. |
| 658 | He lähtevät levosta ja laskevat lumista mäkeä, jonka korkeusero on ${{h}}\,\text{m}$. | Laskija lähtee levosta ja laskee lumista mäkeä, jonka korkeusero on ${{h}}\,\text{m}$. |
| 659 | **Periaate.** Valitaan nollataso alas. | **Periaate.** Valitaan nollataso laskun alapäähän. |
| 660 | **Järkevyys.** Häviö ja liike-energia ovat yhteensä alun potentiaalienergia: ${{a}}\cdot1000\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$. | **Järkevyys.** Häviön ja liike-energian summa on yhtä suuri kuin alun potentiaalienergia: ${{a}}\cdot1000\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$. |

## fi/FY4/rutiinit/fy4-r-energianopeus.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 661 | alun liike-energia ja potentiaalienergia ovat yhteensä yhtä suuret kuin lopun liike-energia. | alun liike-energian ja potentiaalienergian summa on yhtä suuri kuin lopun liike-energia. |
| 662 | **Järkevyys.** Nopeus kasvaa korkeuden mukana, mutta ei suoraan: nelinkertainen korkeus antaa kaksinkertaisen nopeuden. | **Järkevyys.** Nopeus kasvaa korkeuden mukana, mutta ei ole siihen suoraan verrannollinen: nelinkertainen korkeus antaa kaksinkertaisen nopeuden. |

## fi/FY4/rutiinit/fy4-r-kalteva-taso.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 663 | Siksi tukivoima on yhtä suuri kuin painon tätä suuntaa vastaava komponentti $G_y$. | Siksi tukivoima on yhtä suuri kuin painon rinnettä vastaan kohtisuora komponentti $G_y$. |
| 664 | Painon ja kohtisuoran komponentin $G_y$ välinen kulma on $\alpha$, joten rinteen suuntainen komponentti $G_x$ on kulman $\alpha$ vastakkainen sivu: käytä siniä. | Painon ja kohtisuoran komponentin $G_y$ välinen kulma on $\alpha$, joten rinteen suuntainen komponentti $G_x$ on kulman $\alpha$ vastainen kateetti: käytä siniä. |
| 665 | Tukivoima vastaa rinnettä vastaan kohtisuoraa komponenttia $G_y$, joka on kulman $\alpha$ viereinen sivu: käytä kosinia. | Tukivoima vastaa rinnettä vastaan kohtisuoraa komponenttia $G_y$, joka on kulman $\alpha$ viereinen kateetti: käytä kosinia. |

## fi/FY4/rutiinit/fy4-r-kiihtyva-matka.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 666 | Auton nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Pyöräilijän nopeus on ${{v0}}\,\text{m/s}$, ja hän kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Raitiovaunun nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Kuinka pitkän matkan se kulkee tänä aikana? | Auton nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Pyöräilijän nopeus on ${{v0}}\,\text{m/s}$, ja hän kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Raitiovaunun nopeus on ${{v0}}\,\text{m/s}$, ja se kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Kuinka pitkä on tänä aikana kuljettu matka? |
| 667 | alkunopeuden suorakulmio ja nopeuden kasvun kolmio. | alkunopeutta vastaavan suorakulmion ja nopeuden kasvua vastaavan kolmion alojen summa. |
| 668 | Auto lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Pyöräilijä lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Kelkka lähtee levosta mäestä ja kiihtyy tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ ajan ${{t}}\,\text{s}$. Kuinka pitkän matkan se kulkee tänä aikana? | Auto lähtee levosta ja kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Pyöräilijä lähtee levosta ja kiihdyttää ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Kelkka lähtee levosta mäestä ja kiihtyy ${{t}}\,\text{s}$:n ajan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Kuinka pitkä on tänä aikana kuljettu matka? |
| 669 | Matka on $(t, v)$-kuvaajan alle jäävä kolmion ala. | Matka on $(t, v)$-kuvaajan alle jäävän kolmion ala. |
| 670 | Auto lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ matkan ${{s}}\,\text{m}$. Pyöräilijä lähtee levosta ja kiihdyttää tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ matkan ${{s}}\,\text{m}$. Kelkka lähtee levosta mäestä ja kiihtyy tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$ matkan ${{s}}\,\text{m}$. | Auto lähtee levosta ja kiihdyttää ${{s}}\,\text{m}$:n matkan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Pyöräilijä lähtee levosta ja kiihdyttää ${{s}}\,\text{m}$:n matkan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. Kelkka lähtee levosta mäestä ja kiihtyy ${{s}}\,\text{m}$:n matkan tasaisesti kiihtyvyydellä ${{acc}}\,\text{m/s}^2$. |
| 671 | Kiihtyvän osan ala on kolmio, joten siitä otetaan puolet: $\dfrac{1}{2}at^2$. | Kiihtyvän osan matka on kolmion ala, ja kolmion ala on puolet kannan ja korkeuden tulosta: $\dfrac{1}{2}at^2$. |
| 672 | Kiihtyvän osan termi on $\dfrac{1}{2}at^2$: nopeuden kasvu $at$ kertautuu vielä ajalla. | Kiihtyvän osan termi on $\dfrac{1}{2}at^2$: nopeuden kasvu $at$ kerrotaan vielä ajalla. |
| 673 | Levosta lähtevän matka on kolmion ala, joten siitä otetaan puolet: $\dfrac{1}{2}at^2$. | Levosta lähtevän kappaleen matka on kolmion ala, ja kolmion ala on puolet kannan ja korkeuden tulosta: $\dfrac{1}{2}at^2$. |

## fi/FY4/rutiinit/fy4-r-kohtaaminen.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 674 | **Järkevyys.** Toisiaan kohti liikuttaessa välimatka lyhenee nopeuksien summan verran sekunnissa, joten aika on lyhyempi kuin yksin liikkuvalla kappaleella. | **Järkevyys.** Toisiaan kohti liikuttaessa välimatka lyhenee nopeuksien summan verran sekunnissa, joten aika on lyhyempi kuin se aika, jonka yksi kappale tarvitsisi koko välimatkaan. |
| 675 | **Järkevyys.** Välimatka lyhenee vain nopeuksien erotuksen verran sekunnissa, joten saavuttaminen kestää kauemmin kuin matka $d$ nopeamman omalla nopeudella. | **Järkevyys.** Välimatka lyhenee vain nopeuksien erotuksen verran sekunnissa, joten saavuttaminen kestää kauemmin kuin matkan $d$ kulkeminen nopeamman kappaleen nopeudella. |

## fi/FY4/rutiinit/fy4-r-kuvaajanopeus.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 676 | Kärry A jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry A jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 677 | Kärry B jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry B jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 678 | Kärry A jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry A jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 679 | Kärry B jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry B jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 680 | Kärry A jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry A jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |
| 681 | Kärry B jatkaa samalla nopeudella myös kuvan jälkeen. | Kärry B jatkaa samalla nopeudella myös kuvaajan viimeisen hetken jälkeen. |

## fi/FY4/rutiinit/fy4-r-kytketyt.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 682 | Laskemalla yhtälöt yhteen $T$ supistuu pois: $m_2g=(m_1+m_2)a$, joten $a=\dfrac{m_2g}{m_1+m_2}$. | Kun yhtälöt lasketaan yhteen, $T$ kumoutuu: $m_2g=(m_1+m_2)a$, joten $a=\dfrac{m_2g}{m_1+m_2}$. |
| 683 | Yhteenlaskettuina $a=\dfrac{m_2g}{m_1+m_2}$, ja kärryn yhtälöstä $T=m_1a=\dfrac{m_1m_2g}{m_1+m_2}$. | Kun yhtälöt lasketaan yhteen, saadaan $a=\dfrac{m_2g}{m_1+m_2}$, ja kärryn yhtälöstä $T=m_1a=\dfrac{m_1m_2g}{m_1+m_2}$. |

## fi/FY4/rutiinit/fy4-r-pysahtymismatka.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 684 | Tielle vierii pallo, ja kuljettaja reagoi ${{tr}}\,\text{s}$ kuluttua. | Tielle vierii pallo, ja kuljettaja reagoi ${{tr}}\,\text{s}$:n kuluttua. |
| 685 | **Periaate.** Reaktioajan ajan nopeus on vakio, ja jarrutuksessa se pienenee tasaisesti nollaan. | **Periaate.** Reaktioaikana nopeus on vakio, ja jarrutuksessa se pienenee tasaisesti nollaan. |
| 686 | Jarrutusmatkasta puuttuu kerroin 2 nimittäjästä. | Jarrutusmatkan lausekkeen nimittäjästä puuttuu kerroin 2. |

## fi/FY4/sovella/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 687 | Pisteiden pieni heilunta suoran molemmin puolin on mittauksen satunnaista vaihtelua. | Pisteiden pieni hajonta suoran molemmin puolin on mittauksen satunnaista vaihtelua. |
| 688 | Tukivoima on $y$-akselin suuntaan ja kitka $x$-akselia vastaan. | Tukivoima osoittaa $y$-akselin suuntaan ja kitka $x$-akselin negatiiviseen suuntaan. |
| 689 | Voiteiden ero $0{,}045 - 0{,}030 = 0{,}015$ on monta kertaa suurempi. | Voiteiden ero $0{,}045 - 0{,}030 = 0{,}015$ on moninkertainen näihin verrattuna. |
| 690 | Kun se jätetään pois, kaikki hidastava vaikutus lasketaan kitkan ansioksi, ja kumpikin kitkakerroin saadaan todellista suuremmaksi. | Kun se jätetään pois, kaiken hidastavan vaikutuksen oletetaan johtuvan kitkasta, ja kumpikin kitkakerroin saadaan todellista suuremmaksi. |
| 691 | c-kohdan arvo $0{,}030$ on siis noin $0{,}006$ liian suuri, eli virhe on noin viidesosa c-kohdan arvosta, koska siinä ilmanvastuksen hidastava vaikutus laskettiin kitkan ansioksi. | c-kohdan arvo $0{,}030$ on siis noin $0{,}006$ liian suuri, eli virhe on noin viidesosa c-kohdan arvosta, koska siinä ilmanvastuksen hidastavan vaikutuksen oletettiin johtuvan kitkasta. |
| 692 | Vastusvoiman työ on oletuksen mukaan sama kuin kevyellä laskijalla, mutta potentiaalienergia on massan mukana suurempi. | Vastusvoiman työ on oletuksen mukaan sama kuin kevyellä laskijalla, mutta potentiaalienergia on suurempi, koska massa on suurempi. |
| 693 | **Järkevyys:** Nopeus on kevyen laskijan $11{,}2\,\text{m/s}$:n ja kitkattoman mallin $17{,}2\,\text{m/s}$:n välissä, kuten pitääkin: sama vastustyö vie raskaalta laskijalta pienemmän osan energiasta. | **Järkevyys:** Nopeus on kevyen laskijan $11{,}2\,\text{m/s}$:n ja kitkattoman mallin $17{,}2\,\text{m/s}$:n välissä, kuten pitääkin: vastusvoiman työ on sama, joten raskaan laskijan energiasta kuluu siihen pienempi osa. |
| 694 | - b-kohdassa koko potentiaalienergian ja liike-energian erotus jaetaan korkeudella $15{,}0\,\text{m}$ eikä vastusvoiman kulkemalla matkalla $180\,\text{m}$. | - b-kohdassa potentiaalienergian ja liike-energian erotus jaetaan korkeudella $15{,}0\,\text{m}$ eikä vastusvoiman kulkemalla matkalla $180\,\text{m}$. |
| 695 | Liike-energia pienenee törmäyksessä noin $158\,\text{kJ}$:sta noin $91\,\text{kJ}$:en: noin $40\,\%$ siitä kuluu peltien rutistumiseen, mikä sopii kimmottomaan törmäykseen. | Liike-energia pienenee törmäyksessä noin $158\,\text{kJ}$:sta noin $91\,\text{kJ}$:een: noin $40\,\%$ siitä kuluu peltien rutistumiseen, mikä sopii kimmottomaan törmäykseen. |

## fi/FY4/sovella/tasks.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 696 | Luin kulmakertoimen tai muun suureen kuvaajalta kahdesta kaukana toisistaan olevasta merkitystä suoran pisteestä, tai sovitin suoran laskimella ja kirjoitin kulmakertoimen. | Luin kulmakertoimen tai muun suureen kuvaajalta kahden suoralle merkityn, kaukana toisistaan olevan pisteen avulla, tai sovitin suoran laskimella ja kirjoitin kulmakertoimen. |

## en/FY4/fy4-1/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 697 | The initial state selects case 1, where carts A and B start from the same point. | Press *Set up*: case 1 appears, where carts A and B start from the same point. |
| 698 | The initial state selects case 2, where cart C starts ahead of A in the positive direction. | Press *Set up*: case 2 appears, where cart C starts ahead of A in the positive direction. |
| 699 | The initial state selects case 3, where cart D moves towards the origin. | Press *Set up*: case 3 appears, where cart D moves towards the origin. |

## en/FY4/fy4-3/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 700 | The initial state sets the initial speed to $v_0 = 3.0\,\text{m/s}$ and the surface to carpet. | Press *Set up*: the initial speed is $v_0 = 3.0\,\text{m/s}$ and the surface is carpet. |

## en/FY4/fy4-6/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 701 | **Answer:** $0.47$, two significant figures, as the precision of the mean of the angles gives. | **Answer:** $0.47$, two significant figures, because the angles were read to the nearest degree. |

## en/FY4/fy4-7/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 702 | The initial state sets the mass to $m = 1.0\,\text{kg}$ and the ramp to gentle without friction, and locks them. | Press *Set up*: the mass is $m = 1.0\,\text{kg}$ and the ramp is gentle and frictionless. You cannot change these in this experiment. |
| 703 | The initial state sets $v_0 = 3.0\,\text{m/s}$, $m = 1.0\,\text{kg}$ and a frictionless ramp, and locks them. | Press *Set up*: $v_0 = 3.0\,\text{m/s}$, $m = 1.0\,\text{kg}$ and the ramp is frictionless. You cannot change these in this experiment. |
| 704 | The initial state sets $v_0 = 3.0\,\text{m/s}$, $m = 1.0\,\text{kg}$ and the gentle ramp, and locks them. | Press *Set up*: $v_0 = 3.0\,\text{m/s}$, $m = 1.0\,\text{kg}$ and the ramp is gentle. You cannot change these in this experiment. |
| 705 | The initial state sets $v_0 = 3.0\,\text{m/s}$ and the gentle ramp without friction, and locks them. | Press *Set up*: $v_0 = 3.0\,\text{m/s}$ and the ramp is gentle and frictionless. You cannot change these in this experiment. |
| 706 | The spring of a spring gun is compressed and a ball is shot. | The spring of a toy gun is compressed, and the spring shoots a ball into motion. |

## en/FY4/fy4-9/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 707 |  | Press *Start* each time and record the measurement when the cart has stopped. |

## en/FY4/fy4-10/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 708 | Kinetic energy cannot be used across the collision, because the collision is inelastic. | Kinetic energy cannot be assumed to be conserved in the collision, because the collision is inelastic. |
| 709 | Only friction does work, so according to the work–energy principle the kinetic energy changes into the work done by friction. | Only friction does work, so according to the work–energy principle the decrease in kinetic energy is equal to the absolute value of the work done by friction. |
| 710 | The cars stick together, so the collision is perfectly inelastic, and kinetic energy cannot be used across the collision. **Formula:** In the sliding the kinetic energy changes into the work done by friction: $E_\text{k} = W$, where $E_\text{k} = \tfrac12 mv^2$, $W = F_\mu s$, $F_\mu = \mu N$ and $N = (m_\text{A} + m_\text{B})\,g$, so $\tfrac12 (m_\text{A} + m_\text{B})\,v'^2 = \mu\,(m_\text{A} + m_\text{B})\,g\,s$ and $v' = \sqrt{2 \mu g s}$. | The cars stick together, so the collision is perfectly inelastic, and kinetic energy cannot be assumed to be conserved in it. **Formula:** In the sliding the decrease in kinetic energy is equal to the absolute value of the work done by friction: $E_\text{k} = W$, where $E_\text{k} = \tfrac12 mv^2$, $W = F_\mu s$, $F_\mu = \mu N$ and $N = (m_\text{A} + m_\text{B})\,g$, so $\tfrac12 (m_\text{A} + m_\text{B})\,v'^2 = \mu\,(m_\text{A} + m_\text{B})\,g\,s$ and $v' = \sqrt{2 \mu g s}$. |

## en/FY4/fy4-11/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 711 | A $70.0\,\text{kg}$ passenger wearing a belt moves, relative to the car and with the car, a total of $0.600\,\text{m}$ before stopping. | From the start of the collision until coming to a stop, a $70.0\,\text{kg}$ passenger wearing a belt moves a total of $0.600\,\text{m}$ relative to the road. |

## en/FY4/fy4-12/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 712 | The initial state chooses case 1, in which the bodies move toward each other. | Press *Set up*: case 1 appears, in which the bodies move toward each other. |
| 713 | The initial state chooses case 3: the car starts from rest and the cyclist is $16\,\text{m}$ ahead. | Press *Set up*: case 3 appears. The car starts from rest and the cyclist is $16\,\text{m}$ ahead. |

## en/FY4/fy4-13/figures.json

| # | Vanha | Uusi |
| --- | --- | --- |

## en/FY4/fy4-13/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 714 | The initial state selects a cart and a hanging mass of $0.50\,\text{kg}$ and weight $4.9\,\text{N}$. | Press *Set up*: a cart and a hanging body appear. The hanging body has a mass of $0.50\,\text{kg}$ and weight $4.9\,\text{N}$. |
| 715 | The initial state selects two hanging bodies, the mass $m_2$ of one of them is $0.50\,\text{kg}$. | Press *Set up*: two hanging bodies appear. The mass $m_2$ of one of them is $0.50\,\text{kg}$. |

## en/FY4/fy4-14/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 716 |  | In the simulation, the parachute can also be opened while the skydiver is falling head first, and then the jolt is much stronger than usual. This is not done in a real jump: before opening the parachute, the skydiver turns belly down and slows down. |
| 717 | The initial state chooses the belly-down position and a parachute that is not opened. | Press *Set up*: the jumper is in the belly-down position and the parachute is not opened. |
| 718 | The initial state chooses the mass $80\,\text{kg}$ and the belly-down position. | Press *Set up*: the mass is $80\,\text{kg}$ and the position is belly-down. |
| 719 | The initial state chooses the mass $80\,\text{kg}$ and a parachute that is not opened. | Press *Set up*: the mass is $80\,\text{kg}$ and the parachute is not opened. |

## en/FY4/fy4-17/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 720 | What happens to the draught of the ship? | How does the draught of the ship, that is, the depth of the bottom of the hull below the water surface, change? |

## en/FY4/fy4-17/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 721 | An aluminium cube is held on a rod under water and pushed deeper and deeper until it is completely under water. | An aluminium cube on a rod is lowered gradually into water until it is completely under water. |
| 722 | The initial state chooses water, a cube volume of $1.0\,\text{dm}^3$ and a rod that holds the cube completely under water. | Press *Set up*: the liquid is water, the volume of the cube is $1.0\,\text{dm}^3$ and a rod holds the cube completely under water. |
| 723 | The initial state chooses water, a volume of $1.0\,\text{dm}^3$ and release from the surface of the water. | Press *Set up*: the liquid is water, the volume of the cube is $1.0\,\text{dm}^3$ and the cube is released from the surface of the water. |
| 724 | The initial state chooses an aluminium cube, water and a rod. | Press *Set up*: an aluminium cube, water and the rod are selected. |
| 725 | The initial state chooses a steel cube and release from the surface of the water. | Press *Set up*: a steel cube is selected, and it is released from the surface of the water. |
| 726 | The boat is in fresh water, and it can float at most so that the whole boat is under water. | The boat is in fresh water. The load is greatest when the boat still floats but is only just completely under water. |

## en/FY4/koe/figures.json

| # | Vanha | Uusi |
| --- | --- | --- |

## fi-easy/FY4/fy4-6/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 727 | Vastauksessa on kaksi merkitsevää numeroa, koska kulmien keskiarvon tarkkuus on sen verran. | Vastauksessa on kaksi merkitsevää numeroa, koska kulmat on luettu asteen tarkkuudella. |

## fi-easy/FY4/fy4-6/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 728 | Alkutila valitsee puu puulla -pinnat ja massan $2{,}0\,\text{kg}$. | Paina *Alkutila*: pintapari on puu puulla ja massa on $2{,}0\,\text{kg}$. |
| 729 | Alkutila valitsee puu puulla -pinnat ja kulman $35^\circ$, jolla laatikko liukuu. | Paina *Alkutila*: pintapari on puu puulla ja kulma on $35^\circ$. Tällä kulmalla laatikko liukuu. |

## fi-easy/FY4/fy4-7/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 730 | Alkutila asettaa massaksi $m = 1{,}0\,\text{kg}$ ja valitsee loivan rampin ilman kitkaa. | Paina *Alkutila*: massa on $m = 1{,}0\,\text{kg}$. Ramppi on loiva, eikä siinä ole kitkaa. |
| 731 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja kitkattoman rampin. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$ ja $m = 1{,}0\,\text{kg}$. Rampissa ei ole kitkaa. |
| 732 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$, $m = 1{,}0\,\text{kg}$ ja loivan rampin. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$ ja $m = 1{,}0\,\text{kg}$. Ramppi on loiva. |
| 733 | Alkutila asettaa $v_0 = 3{,}0\,\text{m/s}$ ja loivan rampin ilman kitkaa. | Paina *Alkutila*: $v_0 = 3{,}0\,\text{m/s}$. Ramppi on loiva, eikä siinä ole kitkaa. |
| 734 | Jousipyssyn jousi jännitetään ja pallo ammutaan. | Lelupyssyn jousi jännitetään, ja jousi ampuu pallon liikkeelle. |

## fi-easy/FY4/fy4-8/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 735 | Mihin auton liike-energia siirtyy tai miksi se muuttuu? | Mihin auton liike-energia siirtyy tai millaiseksi energiaksi se muuttuu? |

## fi-easy/FY4/fy4-8/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 736 | **Kysytty:** a) auton liike-energia $E_\text{k}$ kolmella nopeudella; b) perustelu aineiston väitteelle ja liike-energioiden suhde; c) mihin auton liike-energia siirtyy tai miksi se muuttuu; d) ihmisen pysähtymismatka $s$ yksikössä $\text{m}$; e) miksi liike-energia ei yksin kerro henkilövahinkoja eli ihmisten vammoja | **Kysytty:** a) auton liike-energia $E_\text{k}$ kolmella nopeudella; b) perustelu aineiston väitteelle ja liike-energioiden suhde; c) mihin auton liike-energia siirtyy tai millaiseksi energiaksi se muuttuu; d) ihmisen pysähtymismatka $s$ yksikössä $\text{m}$; e) miksi liike-energia ei yksin kerro henkilövahinkoja eli ihmisten vammoja |

## fi-easy/FY4/fy4-8/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 737 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$ ja kaarevan radan ilman vastusvoimaa. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$ ja rata on kaareva. Vastusvoimaa ei ole. |
| 738 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$, massan $400\,\text{kg}$ ja kaarevan radan. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$, massa on $400\,\text{kg}$ ja rata on kaareva. |
| 739 | Alkutila valitsee lähtökorkeuden $10\,\text{m}$, massan $400\,\text{kg}$ ja vastusvoiman $0\,\text{N}$. | Paina *Alkutila*: lähtökorkeus on $10\,\text{m}$, massa on $400\,\text{kg}$ ja vastusvoima on $0\,\text{N}$. |

## fi-easy/FY4/fy4-9/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 740 |  | Paina joka kerta *Käynnistä* ja kirjaa mittaus, kun kärry on pysähtynyt. |

## fi-easy/FY4/fy4-10/exercises/solutions.md

| # | Vanha | Uusi |
| --- | --- | --- |
| 741 | Liike-energiaa ei voi käyttää törmäyksen yli, koska törmäys on kimmoton. | Liike-energian ei voi olettaa säilyvän törmäyksessä, koska törmäys on kimmoton. |
| 742 | Energiaperiaatteen mukaan liike-energia muuttuu kitkan tekemäksi työksi. (2) Törmäys. | Energiaperiaatteen mukaan liike-energian pieneneminen on yhtä suuri kuin kitkan tekemän työn itseisarvo. (2) Törmäys. |
| 743 | Siksi liike-energiaa ei voi käyttää törmäyksen yli. **Kaava:** Liukumisessa liike-energia muuttuu kitkan tekemäksi työksi: $E_\text{k} = W$. | Siksi liike-energian ei voi olettaa säilyvän siinä. **Kaava:** Liukumisessa liike-energian pieneneminen on yhtä suuri kuin kitkan tekemän työn itseisarvo: $E_\text{k} = W$. |

## fi-easy/FY4/fy4-10/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 744 | Alkutila valitsee tarranauhat. | Paina *Alkutila*: tarranauhat on valittu. |
| 745 | Alkutila valitsee jousipuskurin. | Paina *Alkutila*: jousipuskuri on valittu. |
| 746 | Alkutila valitsee räjähdyksen. | Paina *Alkutila*: räjähdys on valittu. |

## fi-easy/FY4/fy4-11/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 747 | Ennen kuin matkustaja pysähtyy, hän liikkuu yhteensä $0{,}600\,\text{m}$. Tähän matkaan kuuluu sekä auton liike että hänen liikkeensä auton suhteen. | Törmäyksen alusta pysähtymiseen matkustaja liikkuu tien suhteen yhteensä $0{,}600\,\text{m}$. |

## fi-easy/FY4/fy4-12/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 748 | Alkutila valitsee tapauksen 1, jossa kappaleet liikkuvat toisiaan kohti. | Paina *Alkutila*: näet tapauksen 1. Siinä kappaleet liikkuvat toisiaan kohti. |
| 749 | Alkutila valitsee tapauksen 3. | Paina *Alkutila*: näet tapauksen 3. |

## fi-easy/FY4/fy4-13/figures.json

| # | Vanha | Uusi |
| --- | --- | --- |

## fi-easy/FY4/fy4-13/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 750 | Alkutila valitsee kärryn ja riippuvan punnuksen. | Paina *Alkutila*: näet kärryn ja riippuvan punnuksen. |
| 751 | Alkutila valitsee kaksi riippuvaa kappaletta. | Paina *Alkutila*: näet kaksi riippuvaa kappaletta. |

## fi-easy/FY4/fy4-14/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 752 |  | Simulaatiossa varjon voi avata myös pää edellä. Silloin nykäys on paljon tavallista suurempi. Oikeassa hypyssä näin ei tehdä. Ennen varjon avaamista hyppääjä kääntyy vatsa alaspäin ja hidastaa vauhtia. |

## fi-easy/FY4/fy4-17/exercises/exercises.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 753 | Mitä laivan syväykselle tapahtuu? | Miten laivan syväys muuttuu? |

## fi-easy/FY4/fy4-17/inquiry.json

| # | Vanha | Uusi |
| --- | --- | --- |
| 754 | Alumiinikuutiota pidetään tangolla veden alla. Kuutiota työnnetään yhä syvemmälle, kunnes se on kokonaan veden alla. | Alumiinikuutio lasketaan tangon varassa vähitellen veteen, kunnes se on kokonaan veden alla. |
| 755 | Vene voi kellua korkeintaan niin, että koko vene on veden alla. | Kuorma on suurimmillaan, kun vene kelluu vielä mutta on juuri ja juuri kokonaan veden alla. |

## fi-easy/FY4/koe/figures.json

| # | Vanha | Uusi |
| --- | --- | --- |

## lessons/FY4/fy4-13/figures.py

| # | Vanha | Uusi |
| --- | --- | --- |
| 756 | "ja oppilas seisoo pöydän vieressä.") | "ja opiskelija seisoo pöydän vieressä.") |

## lessons/FY4/koe/figures.py

| # | Vanha | Uusi |
| --- | --- | --- |
| 757 | Ruudukko on millisekunnin ja " "sadan metrin sekunnin neliössä välein.") | Ruudukon viivat ovat yhden " "millisekunnin ja sadan metrin sekunnin neliössä välein.") |
