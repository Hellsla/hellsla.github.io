# FY3 ja FY4: kohdat, joista opettaja päättää (2026-12-23)

Selkosuomen loppuluku löysi 29 kohtaa, joissa sama vika on myös suomenkielisessä tekstissä. Tärkeimmät ovat tässä. Suomen tekstiä ei ole muutettu.
Kohdassa 20 vika on vain selkossa tai uusi teksti sanoisi enemmän kuin suomi.

- Kun hyväksyt kohdan, sama korjaus tehdään suomeen ja selkosuomeen, ja englanti tarkistetaan. Englantia ei luettu tässä.
- Polut ovat kansiossa `fysiikkalabra/content/fi/<kurssi>/`. Rivit: FY3 = haara #1769 (88d7f91b), FY4 = haara #1881 (de8167a7).
- Vastauksen voi antaa numeroina, esimerkiksi ”hyväksyn 1–19, 20 ei”.

## Fysiikka, laskut ja yksiköt

**1. fy4-7, ratkaisut rivi 96** (kuorma-auton ja henkilöauton liike-energia)
- NYT: Kaavassa on vain massojen suhde ja nopeus kerrotaan sillä, joten tonneja ei tarvitse muuttaa kilogrammoiksi
- UUSI: Kaavassa on vain massojen suhde ja nopeus kerrotaan sen neliöjuurella, joten tonneja ei tarvitse muuttaa kilogrammoiksi
- Miksi: ratkaisun oma kaava on $v_1 = v_2\sqrt{m_2/m_1}$. Nykyinen lause antaa kertoimeksi 10, kun oikea on noin 3,2.

**2. fy3-12, ratkaisut rivi 187** (jään sulaminen ja imetty teho)
- NYT: Sen kohdalla imetty teho kasvaa $0{,}54$-kertaisesti $90\,\tfrac{\text{W}}{\text{m}^2}$:iin nähden, eli
- UUSI: Sen kohdalla imetty teho kasvaa määrällä $0{,}54 \cdot 90\,\tfrac{\text{W}}{\text{m}^2}$, joten maapallon koko pinta-alaa kohti lisäys on
- Miksi: imetty teho ei tule 0,54-kertaiseksi. Lisäys on 0,54 · 90 W/m². Perässä oleva lasku on oikein.

**3. fy4-16, ratkaisut rivi 68** (pulkka, järkevyystarkistus)
- NYT: pysähtyminen kestää noin $6\,\text{s} : 0{,}8 \approx 7{,}5\,\text{s}$
- UUSI: pysähtyminen kestää noin $6\,\text{m/s} : 0{,}8\,\text{m/s}^2 \approx 7{,}5\,\text{s}$
- Miksi: jaettava on nopeus, ei aika. Yksiköt ovat väärin.

**4. fy3-13, ratkaisut rivi 189** (epäily, että pisteet eivät ole suoralla)
- NYT: Kahden paineen erotuksen epävarmuus on enintään $1{,}0\,\text{kPa}$, joten ensimmäinen ja viimeinen kasvu eroavat epävarmuutta enemmän:
- UUSI: Kahden paineen erotuksen epävarmuus on enintään $1{,}0\,\text{kPa}$, joten kahden kasvun eron epävarmuus on enintään $2{,}0\,\text{kPa}$. Ensimmäinen ja viimeinen kasvu eroavat tätäkin enemmän:
- Miksi: kasvujen eroa ($2{,}6\,\text{kPa}$) verrataan nyt yhden kasvun epävarmuuteen. Johtopäätös pysyy samana.

**5. fy3-3, ratkaisut rivi 288** (kuvaajan lukeminen)
- NYT: Pystyakselin leikkauspiste $p_0 = 75\,\text{kPa}$ luetaan ruudukon viivalta.
- UUSI: Paine $p_0 = 75\,\text{kPa}$ lämpötilassa $0\,{}^\circ\text{C}$ luetaan ruudukon viivalta.
- Miksi: tehtävän kuvassa pystyakseli on kohdassa −150 °C, joten 75 kPa ei ole pystyakselilla.

**6. fy4-7, ratkaisut rivi 358** (keskinopeus ja nopeusrajoitus)
- NYT: Yli puolet ajoneuvoista ylittää rajoituksen, ja siksi keskinopeus $82{,}3\,\text{km/h}$ on rajoitusta suurempi.
- UUSI: Yli puolet ajoneuvoista ylittää rajoituksen, ja myös keskinopeus $82{,}3\,\text{km/h}$ on rajoitusta suurempi.
- Miksi: ”siksi” on päättelyvirhe. Keskiarvo voi olla rajan alla, vaikka yli puolet ylittää rajan.

**7. fy3-3, ratkaisut rivi 144** (veden jäähtyminen)
- NYT: Vesi hakeutuu kohti huoneen lämpötilaa, mutta ei ylitä sitä.
- UUSI: Vesi hakeutuu kohti huoneen lämpötilaa, mutta ei jäähdy sitä kylmemmäksi.
- Miksi: vesi on koko ajan huonetta lämpimämpää, joten ”ei ylitä” on väärin päin.

**8. fy3-3, ratkaisut rivi 228** (otsamittari)
- NYT: $\theta_\text{otsa,korj} = 37{,}6 - 0{,}6 = 37{,}0\,{}^\circ\text{C}$
- UUSI: $\theta_\text{otsa} = 37{,}6 - 0{,}6 = 37{,}0\,{}^\circ\text{C}$
- Miksi: tulos on lukema, jonka otsamittari näyttäisi, ei korjattu lukema.

**9. fy3-15, ratkaisut rivi 224**
- NYT: Kokonaishyötysuhde on sähkön ja kaukolämmön yhteisteho jaettuna polttoainetehosta.
- UUSI: Kokonaishyötysuhde on sähkön ja kaukolämmön yhteisteho jaettuna polttoaineteholla.
- Miksi: jakaja on ilmaistu väärin.

**10. fy3-13, ratkaisut rivi 94**
- NYT: Kummankin ääriviivan nollapaine lasketaan suoran kahdesta pisteestä
- UUSI: Kummankin ääriviivan nollapisteen lämpötila lasketaan suoran kahdesta pisteestä
- Miksi: laskettava suure on lämpötila, jossa paine on nolla.

## Tehtävä ja ratkaisu eivät vastaa toisiaan, tai teksti ei aukea

**11. fy4-9, ratkaisut rivit 195, 199, 200 ja 201** (tehtävä L3-05, koripallo)
- NYT: savipallon vertailuvoima / Savipallolle $v_2 = 0$ / c-kohdan savipallolle / savipallon liikemäärän muutos
- UUSI: lattialle jäävän pallon vertailuvoima / Lattialle jäävälle pallolle $v_2 = 0$ / c-kohdan lattialle jäävälle pallolle / lattialle jäävän pallon liikemäärän muutos
- Miksi: tehtävässä ei ole savipalloa. Sama virhe on myös englannissa (”clay ball”).

**12. fy4-12, tehtävät rivi 351 ja ratkaisut rivi 241** (auto ja pyöräilijä)
- NYT: lähtee liikkeelle $1{,}5\,\text{s}$ pyöräilijän ohituksen jälkeen / milloin pyöräilijän ohituksesta laskien? / hetkellä $8{,}7\,\text{s}$ pyöräilijän ohituksesta
- UUSI: lähtee liikkeelle $1{,}5\,\text{s}$ sen jälkeen, kun pyöräilijä on ohittanut pysäytysviivan / milloin hetkestä $t = 0$ laskien? / hetkellä $t = 8{,}7\,\text{s}$
- Miksi: ”pyöräilijän ohitus” voi tarkoittaa myös sitä, että auto ohittaa pyöräilijän, ja juuri sitä tehtävässä kysytään.

**13. fy4-11, ratkaisut rivi 206** (turvaväli)
- NYT: Autot eivät törmää, jos $d$ ja edellä ajavan pysähtymiskohta yltävät takana ajavan pysähtymiskohtaan;
- UUSI: Autot eivät törmää, jos välimatka $d$ ja edellä ajavan jarrutusmatka $s_1$ ovat yhteensä vähintään yhtä pitkät kuin takana ajavan pysähtymismatka $s_2$;
- Miksi: välimatka ja kohta eivät voi ”yltää”, joten ehto ei selviä.

**14. FY4:n koe, ratkaisut rivi 308** (yleisiä virheitä)
- NYT: Vaunun B voimaksi lasketaan vaunun A alkuperäisen liikemäärän muutos koko liikemäärästä.
- UUSI: Vaunun B voimaa laskettaessa liikemäärän muutokseksi otetaan vaunun A koko alkuperäinen liikemäärä.
- Miksi: virke on rikki. UUSI on tulkinta siitä, mitä virhettä tarkoitit; tarkista se.

**15. fy3-5, tehtävät rivi 333, c-kohta** (pyöräpumppu)
- NYT: Sama mäntä puristetaan nyt hitaasti samaan loppuasentoon niin, että
- UUSI: Sama mäntä työnnetään nyt hitaasti samaan loppuasentoon niin, että
- Miksi: puristuva aine on ilma, ei mäntä.

**16. fy4-1, ratkaisut rivi 54**
- NYT: joten matka $s = v\,\Delta t$ on yhtä suuri
- UUSI: joten matka $s = v\,\Delta t$ on yhtä suuri kuin siirtymä
- Miksi: virke katkeaa.

**17. fy4-9, tehtävät rivi 485** (L3-05)
- NYT: Vastauslaatikkoon b-kohdan tulos.
- UUSI: Vastauslaatikkoon tulee b-kohdan tulos.
- Miksi: verbi puuttuu. Selkosuomi on jo oikein.

**18. fy3-4, tehtävät rivi 346** (palaute väärään vastaukseen)
- NYT: pinta-alaksi on otettu $1\,\text{m}^2$, kun $100\,\text{cm}^2 = 0{,}01\,\text{m}^2$. Silloin $F = 1{,}01\cdot10^{5}\,\text{N}$, sata kertaa liikaa.
- UUSI: pinta-alaksi on otettu $1\,\text{m}^2$, vaikka $100\,\text{cm}^2 = 0{,}01\,\text{m}^2$. Väärällä pinta-alalla saadaan $F = 1{,}01\cdot10^{5}\,\text{N}$, sata kertaa liikaa.
- Miksi: ”silloin” näyttää viittaavan oikeaan pinta-alaan.

**19. fy4-10, tutkimus rivi 306** (palaute)
- NYT: samanmassainen vaihtaa nopeutta
- UUSI: samanmassaiset vaunut vaihtavat nopeudet keskenään
- Miksi: ”vaihtaa nopeutta” tarkoittaa, että nopeus muuttuu.

## Vain selkosuomi: saako selko sanoa enemmän kuin suomi?

**20. Kuusi lisäystä selkosuomeen.** Vakiohyväksyntä A1 koskee vain tekstiä, joka sanoo saman kuin suomi, joten nämä eivät ole muutostiedostoissa.

| Kohta (`content/fi-easy/FY4/`) | NYT | UUSI | Miksi |
|---|---|---|---|
| fy4-7 meta.json:25, potentiaalienergia | Energiaa, joka kappaleella on korkeuden takia. Sen arvo riippuu siitä, mihin nollataso valitaan. | Energiaa, joka kappaleella on korkeuden takia tai jousella venytyksen tai puristuksen takia. Korkeuteen liittyvän energian arvo riippuu siitä, mihin nollataso valitaan. | Määritelmästä puuttuu jousi, jonka luku opettaa. |
| fy4-10 meta.json:35, räjähdys | Levossa olevat kappaleet lähtevät liikkeelle eri suuntiin. Yhteinen liikemäärä pysyy nollana. | Yhdessä oleva systeemi hajoaa osiin, ja osien liike-energia kasvaa. Yhteinen liikemäärä pysyy samana. | Luvussa on myös raketti, joka liikkuu jo ennen räjähdystä. |
| fy4-3 exercises.json:350, noste | Ympäröivän ilman noste on $4{,}35\,\text{kN}$. | Ympäröivä ilma myös nostaa palloa ylöspäin. Tämän voiman nimi on noste, ja sen suuruus on $4{,}35\,\text{kN}$. | Sanaa noste ei ole vielä selitetty. |
| fy4-3 exercises.json:140, noste | Hänen painonsa on $720\,\text{N}$, ja veden noste on yhtä suuri. | Hänen painonsa on $720\,\text{N}$. Vesi nostaa häntä ylöspäin yhtä suurella voimalla. Tämän voiman nimi on noste. | Sama syy. |
| fy4-17 exercises.json:212, syväys | Mitä laivan syväykselle tapahtuu? | Mitä laivan syväykselle tapahtuu? Syväys tarkoittaa sitä, kuinka syvällä laivan pohja on veden pinnan alapuolella. | Tehtävä riippuu sanasta, jota ei selitetä. |
| fy4-4 exercises.json:214, oikeudenmukainen mittaus | jotta mittaus on oikeudenmukainen? | jotta mittaus on reilu eli tulokseen vaikuttaa vain tutkittava suure? | ”Oikeudenmukainen” on oppijalle moraalinen sana. |
| sovella/tasks.json:287, mitoittaa | Minkä ohjaajan arvion mukaan jarru kannattaa mitoittaa? | Minkä ohjaajan arvion mukaan jarru kannattaa mitoittaa eli suunnitella riittävän vahvaksi? | Kysymyksen avainsanaa ei selitetä. |

## Muut

Loput 12 kohtaa, joissa vika on myös suomessa, ovat pieniä kielivirheitä tai epätarkkoja sanoja. Ne ovat raportin `FY3-4.md` riveillä 23, 37, 39, 59, 61, 77, 86, 112, 140, 149, 151 ja 160 (merkintä ”fi”). Rivi 151 on kuvan kuvausteksti, joka tulee tiedostosta `figures.py`.
