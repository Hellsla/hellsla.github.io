# Kolme tärkeintä ensin (FY9-valmentaja, luonnos 25.12.2026)

Vain luonnos: sivuston koodi ja tekstit eivät ole muuttuneet. Kuvat `puhelin-*.png` (390 px) ja `tietokone-*.png`: `nyt`, `A`, `B`, `ei-tietoja`, `yksi-taito-*`. Esimerkkiloki on keksitty (`shoot.js`), tavoite M–C; valinta on laskettu valmentajan omalla mallilla (`mock.js`).

**A:** kolme riviä, vain ensimmäinen auki (3 linkkiä). **B:** kaikki auki (2 linkkiä). Kumpikin korvaa nykyisen *Seuraava tehtävä* -kortin.

## Mitä loki tietää
Jokaisesta yrityksestä tallentuu: aika, tehtävä, oikein / lähellä / väärin tai itse annettu pisteosuus, ensimmäinen yritys, avattujen vihjeiden määrä ja osunut väärä vaihtoehto tai tehtäväkohtainen virhe. Lisäksi opiskelijan itse valitsema vaikein vaihe.

**Automaattista virhelajia (etumerkki, kertaluokka, aika- tai lämpötilayksikkö) ei tallenneta**, eikä väärää yksikköä. "Yksikönmuunnos unohtui kahdesti" ei siis ole tosi millään nykyisellä tiedolla. Muunnoksista voidaan puhua vain, kun opiskelija on itse merkinnyt vaiheen *Muunnokset*.

## Valintasääntö
*Taito* = luvun yksikkö × osaamisalue (esim. Voimat: käsitteet).
1. Mukaan solut, joiden tila on **Harjoittele**, tai **Kehittyy**, jos tavoite ei pidä sitä riittävänä (nykyinen sääntö: B–A: riittää aina; M–C: riittää muualla kuin käsitteissä, laskuissa ja kuvaajissa; L–E ja ei tavoitetta: ei riitä).
2. Lisäksi näyttöä: solun kuudessa viimeisessä ensimmäisessä yrityksessä vähintään **2 hutia** (väärin, lähellä, vasta vihjeen jälkeen, itsearvio alle 0,8), tai sama virhe on osunut kahdesti. Yksi väärä vastaus ei nosta taitoa listalle.
3. Järjestys: Harjoittele ennen Kehittyy-tilaa → huteja eniten → heikoin painotettu tulos → kertaus erääntynyt → kurssin järjestys. Yksi taito yksikköä kohti. Valitut FY-kurssit rajaavat kuten nyt.
4. **Syy**, ensimmäinen joka pätee: *Sama virhe N kertaa: {tehtävä}.* · *Merkitsit vaikeimmaksi vaiheeksi ”{vaihe}” N tehtävässä.* (vaihe on merkitty tehtävälle, joten se koskee yksikköä) · *Ensimmäinen yritys väärin N/M tehtävässä.* · *Annoit itsellesi alle puolet pisteistä N tehtävässä.* · *Ei vielä onnistunut ilman apua N/M tehtävässä.*
5. **Linkit:** solun tehtävät, joita ei ole tehty 7 päivään, ei lähtötasotestin kohtia; ensin hutien jatkotehtävät, sitten helpoin taso ja automaattisesti tarkistettavat. A: 2–3 (kolmas, jos yhteensä enintään 12 min), B: 2. **Aika** = tehtäväindeksin minuuttien summa.

**Tilat.** Ei tietoja: nykyinen diagnoosikortti ja yksi lause. Yksi tai kaksi taitoa: otsikko *Tärkein ensin* / *Kaksi tärkeintä ensin* ja nykyinen suositus rivinä *Sen jälkeen: …*. Jos yhtään taitoa ei täyty mutta näyttöä on, näytetään nykyinen kortti.

## Mitä muuttuu, ettei sivu paisu
- *Seuraava tehtävä* -kortti ja *Ohita* pois, kun lista näkyy.
- *Harjoittele vapaasti*, *YO-sekoitin*, *Minikokeet* yhdeksi linkkiriviksi (toteutuksessa *Minikokeet* avaa nykyisen laatikon).
- Osaaminen-välilehdeltä pois **Osaamisalueet**: samat tilat ovat jo Osaamiskartassa.
- *Toistuvat virheet* jää: siellä on virheen palauteteksti.

Silti näkymä pitenee puhelimella nykyisestä: päättyy kohdassa 641 px → **A 874 px**, B 998 px. A:ssa kaikki kolme taitoa näkyvät ensimmäisellä ruudulla.

## Tavoitearvosanan näkyminen
Yksi rivi otsikon alla: *Tavoite M–C: käsitteet, laskut ja kuvaajat painottuvat. Muuta* · *L–E: myös kehittyvät taidot ovat listalla.* · *B–A: vain Harjoittele-tilan taidot.* · ilman tavoitetta vain *Aseta tavoite*. Ei arvosanaennustetta. Toteutuksessa myös linkit noudattaisivat nykyisiä rajoja (B–A: ei pitkiä tehtäviä, kun lyhyitä on).

## Uudet tekstit (vaativat luvan)
Otsikon kolme muotoa, viisi syylausetta, neljä tavoiteriviä, *Sen jälkeen:*, *Minikokeet*, *Tee ensin lähtötasotesti. Sen jälkeen näet tässä, mistä kertaus kannattaa aloittaa.* Osaamisalueen lyhyet nimet (käsitteet, laskut, kuvaajat …). Käännökset en ja selkosuomi.

## Rajat ja työmäärä
Vain tämän laitteen tiedot; ei tekoälyä, pisteitä eikä lähetyksiä; järjestys näkyy numeroina ja tekstinä, ei värinä. Toteutus on yksi jaettu PR (yksin): `valmentaja.js`, `valmentaja.py`, `lang/*`, `site.css`, kultaiset lokit `test_valmentaja_coach.py`:hyn ja *Ohita*-testien päivitys.

## Avoimet kysymykset
1. A vai B?
2. Riittääkö kaksi hutia, vai näytetäänkö jo yksi?
3. Kurssisivun *Jatka*-painike käyttää nykyistä suositusta. Pitäisikö sen osoittaa listan ensimmäiseen tehtävään?
4. Tallennetaanko jatkossa virhelaji (yksikkö, etumerkki)? Se olisi oma pieni lokimuutos, ja vasta sen jälkeen syy voisi nimetä yksikkövirheen.

## Suositus
**A.** Se näyttää kolme taitoa yhdellä silmäyksellä, pitenee vähiten ja pitää linkit yhden painalluksen päässä. Toteutetaan nykyisellä lokilla; virhelajin tallennus erikseen, jos haluat sen.
