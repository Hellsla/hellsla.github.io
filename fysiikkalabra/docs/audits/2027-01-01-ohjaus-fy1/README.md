# Oppimisen ohjaus FY1: tavoitekartta (työjono 115.B)

`tavoitteet/fy1.json` avaa FY4:n ohjauksen (B 1245, B 1246; valinnat B 1152, B 1166, B 1236–1238) FY1:n 24 tavoitteelle. Uusia tehtäviä tai lukujen tekstejä ei ole kirjoitettu, eikä jaettuun koodiin ole koskettu.

## Puuttuu: aiheiden nimet (jaettu muutos, erillinen PR)

`lang/fi.json`, `en.json` ja `fi-easy.json`: `harjoittelu.g_<tavoite>` on vain FY4:llä. Ilman FY1:n 24 nimeä kohdat "Tänään sinulle" ja "Muistatko vielä?" näyttävät tyhjän nimen (`tanaan-390.png`). Ehdotus: [`nimet.md`](nimet.md). Nimet ovat opiskelijalle näkyvää tekstiä, joten ne hyväksyy opettaja (vrt. B 1238). **Ne yhdistetään ennen tätä PR:ää.**

## Mihin linkit vievät

| Tavoite | Teoria («Lue teoria») | Simulaatio | Esimerkki | Tehtäviä (pää / sivu) |
|---|---|---|---|---|
| fy1-1-t1 | Aine koostuu sisäkkäisistä rakenteista | exp-1 | – | 0 / 3 |
| fy1-1-t2 | Suuruusluokka kertoo karkean koon | simulaatio | example | 12 / 10 |
| fy1-1-t3 | Neljä perusvuorovaikutusta | – | vuorovaikutukset | 0 / 0 |
| fy1-2-t1 | Etuliitteet ja kymmenpotenssit | koe-1 | virhe | 10 / 9 |
| fy1-2-t2 | Merkitsevät numerot | – | merkitsevat | 1 / 2 |
| fy1-2-t3 | Tähtitieteessä kilometri … | koe-2 | esimerkki | 3 / 1 |
| fy1-3-t1 | Virheet jaetaan kolmeen … | exp-2 | karkea | 3 / 3 |
| fy1-3-t2 | Toistetun mittauksen paras arvio … | exp-1 | esimerkki | 7 / 7 |
| fy1-3-t3 | Toistettavuus ja oikeellisuus | data | virhe | 5 / 2 |
| fy1-4-t1 | Suora sovitetaan, pisteitä ei yhdistetä | simulaatio | esimerkki | 6 / 3 |
| fy1-4-t2 | Lineaarisen mallin kuvaaja on suora … | koe-1 | kuvaajasta | 11 / 5 |
| fy1-4-t3 | Jos pisteet kaareutuvat … | koe-3 | – | 3 / 0 |
| fy1-5-t1 | Oletetaan, että kappale on tarkastelun … | simulaatio | esimerkki | 13 / 3 |
| fy1-5-t2 | Nopeus kuvaajasta | aineisto | – | 4 / 4 |
| fy1-5-t3 | Suoraan verrannollisuus | koe-2 | virhe | 3 / 0 |
| fy1-6-t1 | Kiihtyvyys kertoo, kuinka nopeasti … | simulaatio | example | 11 / 1 |
| fy1-6-t2 | Putoavan kappaleen $(t, v)$ … | data | – | 8 / 1 |
| fy1-6-t3 | Massa ei vaikuta putoamiseen | exp-2 | – | 3 / 2 |
| fy1-7-t1 | Aineen tiheys on massan ja tilavuuden suhde … | neste | esimerkki | 19 / 3 |
| fy1-7-t2 | Massa on suoraan verrannollinen tilavuuteen | alumiini | – | 3 / 0 |
| fy1-7-t3 | Tiheys kertoo, mistä aineesta on kyse | metalli | – | 3 / 3 |
| fy1-8-t1 | Tutkimuskysymys ja hypoteesi | – | suunnittele | 1 / 3 |
| fy1-8-t2 | Muuttujat | reilu-koe | esimerkki | 6 / 2 |
| fy1-8-t3 | Raportti | poytakirja | – | 8 / 7 |

## Alle kolme päätehtävää: tehtäväideat (opettajan hyväksyttäväksi, ei kirjoitettu)

| Tavoite | Väite | Päätehtäviä | Idea |
|---|---|---|---|
| fy1-1-t1 | Osaan kuvata aineen rakenteen molekyyleistä kvarkkeihin. | 0 | Järjestä vesimolekyyli, happiatomi, ydin, protoni ja kvarkki suurimmasta pienimpään ja kerro, mikä koostuu mistäkin. |
| fy1-1-t3 | Tunnistan neljä perusvuorovaikutusta arjen ilmiöistä. | 0 | Monivalinta: mikä vuorovaikutus pitää kirjan pöydällä, Kuun radallaan, protonit ytimessä tai aiheuttaa beetahajoamisen, perusteluineen. |
| fy1-2-t2 | Ilmoitan tuloksen järkevällä tarkkuudella. | 1 | Laske pyöräilijän keskinopeus annetuista mittauksista ja valitse oikea merkitsevien numeroiden määrä perusteluineen. |
| fy1-8-t1 | Osaan muotoilla tutkimuskysymyksen ja testattavan hypoteesin. | 1 | Annetaan epämääräinen ajatus ("heiluri on outo"); valitse tai kirjoita mitattava kysymys ja perusteltu hypoteesi, joka voidaan osoittaa vääräksi. |

Tarkistin (`scripts/tavoitteet.py`) varoittaa jo alle neljästä: kolme päätehtävää on tavoitteilla fy1-2-t3, fy1-3-t1, fy1-4-t3, fy1-5-t3, fy1-6-t3, fy1-7-t2 ja fy1-7-t3.

## Luokittelun huomiot

- `fy1-1-L1-06` (malli ja havainto) ja `fy1-3-L1-10` (ammeen veden massan arvio) eivät mittaa yhtään itsearvion väitettä. Ne ovat sivutehtävinä (fy1-1-t1, fy1-3-t2), koska jokaisen tehtävän on oltava jossakin tavoitteessa.
- Kun tavoitteella ei ole päätehtävää (fy1-1-t1, fy1-1-t3), paneeli neuvoo "Kertaa teoria ja esimerkki" eikä tarjoa tehtävää. fy1-1-t1:llä ei ole omaa esimerkkiä.
- Esimerkki on `–`, jos mikään luvun esimerkeistä ei opeta juuri tätä väitettä.

## Tarkistukset (paikallinen koko sivuston rakennus)

- FY1-moduulisivu fi, en ja fi-easy, leveydet 1280 ja 390 px: 8 saraketta, jokaisessa 3 tavoitetta, kaikki paneelin linkit (88 / ajo) löytävät ankkurinsa ja avautuvat näkyviin, ei vaakavieritystä, ei selainvirheitä.
- FY4: 65 tiedostoa (moduuli- ja lukusivut kolmella kielellä, `ohjaus.js`, `harjoittelu.js`) tavulleen samat kuin ilman karttaa. Koko rakennuksessa muuttui 27 sivua, kaikki FY1:n.

## Kuvat

![Luvun 1 paneeli, 1280 px](paneeli-1280.png)
![Näytä edistyminen, 390 px](nakyma-390.png)
![Luvun 5 paneeli, 390 px](paneeli5-390.png)
![Tänään sinulle ilman aiheiden nimiä, 390 px](tanaan-390.png)
