# FY2: henkilökohtaisen oppimisen ohjaus (työjono 115.B)

Tavoitekartta `tavoitteet/fy2.json`: 24 väitettä, 8 lukua. Uusia tehtäviä tai tekstejä sivuille ei ole kirjoitettu.

## Ennen yhdistämistä: aiheiden nimet puuttuvat (jaettu muutos)

«Tänään sinulle» ja «Muistatko vielä?» näyttävät aiheen nimen avaimesta `harjoittelu.g_<tavoite>` (`lang/fi.json`, `fi-easy.json`, `en.json`). Nimet ovat vain FY4:llä, joten ilman niitä FY2:n rivi on «Harjoittele: » ilman aihetta. Muut ohjauksen osat toimivat. Ehdotus (opettajan hyväksyttäväksi, erilliseen PR:ään; tämä PR yhdistetään sen jälkeen):

| Avain | fi | fi-easy | en |
|---|---|---|---|
| `g_fy2-1-t1` | energialajit | energialajit | forms of energy |
| `g_fy2-1-t2` | energian säilymislain laskut | laskut energian säilymislailla | conservation of energy calculations |
| `g_fy2-1-t3` | miksi energia ei katoa | miksi energia ei katoa | why energy does not disappear |
| `g_fy2-2-t1` | energiaketjut | energiaketjut | energy chains |
| `g_fy2-2-t2` | energian yksiköt ja etuliitteet | energian yksiköt ja etuliitteet | energy units and prefixes |
| `g_fy2-2-t3` | energioiden suuruusluokat | energioiden suuruusluokat | orders of magnitude of energy |
| `g_fy2-3-t1` | tehon, energian ja ajan laskut | tehon, energian ja ajan laskut | power, energy and time |
| `g_fy2-3-t2` | teho, aika ja sähkölasku | teho, aika ja sähkölasku | power, time and the electricity bill |
| `g_fy2-3-t3` | kilowattitunnit ja sähkön hinta | kilowattitunnit ja sähkön hinta | kilowatt-hours and the price of electricity |
| `g_fy2-4-t1` | hyötysuhteen laskeminen | hyötysuhteen laskeminen | calculating efficiency |
| `g_fy2-4-t2` | miksi hyötysuhde alle 100 % | miksi hyötysuhde on alle 100 % | why efficiency stays below 100 % |
| `g_fy2-4-t3` | energiavirtakuvion lukeminen | energiavirtakuvion lukeminen | reading an energy flow diagram |
| `g_fy2-5-t1` | polttoaineesta vapautuva energia | polttoaineesta vapautuva energia | energy released by a fuel |
| `g_fy2-5-t2` | polttoaineiden ja ruoan energiasisältö | polttoaineiden ja ruoan energia | energy content of fuels and food |
| `g_fy2-5-t3` | vapautunut energia ja hyötyenergia | vapautunut energia ja hyötyenergia | released and useful energy |
| `g_fy2-6-t1` | voimalan energia ja keskiteho | voimalan energia ja keskiteho | a power plant's energy and average power |
| `g_fy2-6-t2` | sääriippuvuus ja säädettävyys | sääriippuvuus ja säätäminen | weather dependence and controllability |
| `g_fy2-6-t3` | tuotantotapojen vertailu | sähkön tuotantotapojen vertailu | comparing forms of production |
| `g_fy2-7-t1` | sähkön ja lämmön siirto | sähkön ja lämmön siirto | transfer of electricity and heat |
| `g_fy2-7-t2` | siirtohäviön laskeminen | siirtohäviön laskeminen | calculating transmission losses |
| `g_fy2-7-t3` | korkea jännite siirrossa | korkea jännite siirrossa | high voltage in transmission |
| `g_fy2-8-t1` | fossiiliset polttoaineet ja kasvihuoneilmiö | fossiiliset polttoaineet ja kasvihuoneilmiö | fossil fuels and the greenhouse effect |
| `g_fy2-8-t2` | päästön laskeminen | päästön laskeminen | calculating emissions |
| `g_fy2-8-t3` | energiavalinnan perusteleminen | energiavalinnan perusteleminen | justifying an energy choice |

## Toinen jaettu korjaus: englannin luvun 8 teorialinkki

`en/fy2-8.html#teoria-t2` jää tarttuvan vaihepalkin alle: englannin «Formula»-jakso on jaettu kappaleisiin toisin kuin suomen, joten ankkuri on jakson `##`-otsikossa (`h3`). `templates/site.css` (rivi 962) antaa vierityksen marginaalin vain kappaleen ja `h4`-otsikon ankkurille. Lisättävä sääntö (kokeiltu selaimessa, otsikko näkyy 390 ja 1280 px):

```css
.act-theory h3:has(>span[id^="teoria-"]){position:relative}.act-theory h3>span[id^="teoria-"]{position:absolute;top:0;scroll-margin-top:var(--sticky-top)}
```

## Tarkistus

- Koko sivusto koottu paikallisesti; `FY2.html` suomeksi, selkosuomeksi ja englanniksi, 390 ja 1280 px: kaikkien 8 luvun paneelissa 3 väitettä, 71 eri linkkiä kieltä ja leveyttä kohti avattu, jokainen kohde löytyy, ei vaakavieritystä eikä JavaScript-virheitä. 1020 tarkistusta, 2 virhettä: yllä oleva englannin linkki.
- FY4: kaikki FY4:n sivut ovat tavulleen samat kuin ilman `fy2.json`:ää. Eroavat vain FY2:n sivut (ja `sw.js`).
- Kuvat: `paneeli-`, `tanaan-` ja `tulokset-` 390 ja 1280 px, esimerkkidata. `tanaan-`-kuvissa näkyy puuttuvien nimien vaikutus.

## Linkit

| Tavoite | Väite | Teoria («Lue teoria») | Simulaatio | Esimerkki | Pää- / sivutehtäviä |
|---|---|---|---|---|---|
| fy2-1-t1 | Tunnistan, missä muodossa energiaa kulloinkin on. | Seitsemän energialajia | – | – | 3 / 6 |
| fy2-1-t2 | Osaan laskea tuntemattoman energian energian säilymislain avulla. | missä $E_\text{alussa}$ … | exp-1 | siirto | 13 / 1 |
| fy2-1-t3 | Osaan selittää omin sanoin, miksi energia ei katoa vaan muuttuu. | Energian kuluttaminen on energian muuttumista | exp-2 | virhe | 5 / 3 |
| fy2-2-t1 | Osaan seurata energiaketjua alusta loppuun. | Energia muuttuu muodosta toiseen | – | esimerkki | 1 / 3 |
| fy2-2-t2 | Pystyn ilmoittamaan energian sopivalla etuliitteellä. | Muunnos tehdään korvaamalla … | simulaatio | virhe | 9 / 3 |
| fy2-2-t3 | Osaan verrata arjen ja yhteiskunnan energioiden suuruusluokkia kymmenpotenssien avulla. | Arjen energioiden suuruusluokat … | simulaatio | – | 6 / 4 |
| fy2-3-t1 | Osaan laskea tehon, energian tai ajan. | Teho on muuntuneen tai siirtyneen … | simulaatio | – | 13 / 4 |
| fy2-3-t2 | Osaan selittää laskulla, miksi sähkölasku riippuu sekä tehosta että ajasta. | Tyypillisiä tehoja ja sähkölasku | koe-1 | siirto | 2 / 4 |
| fy2-3-t3 | Pystyn laskemaan sähköenergian kilowattitunteina ja sen hinnan. | Kilowattitunti | koe-2 | esimerkki | 8 / 3 |
| fy2-4-t1 | Osaan laskea laitteen hyötysuhteen. | Hyötysuhde $\eta$ (eeta) … | koe-2 | esimerkki | 21 / 1 |
| fy2-4-t2 | Osaan selittää omin sanoin, miksi todellisen laitteen hyötysuhde jää alle $100\%$. | Energia ei katoa, mutta kaikki … | koe-1 | virhe | 1 / 2 |
| fy2-4-t3 | Pystyn lukemaan energiavirtakuviosta hyödyn ja häviöt. | Energian kulkua laitteen läpi … | simulaatio | – | 2 / 2 |
| fy2-5-t1 | Osaan laskea polttoaineesta vapautuvan energian. | Polttoaineen palaessa vapautuva … | – | esimerkki | 11 / 5 |
| fy2-5-t2 | Pystyn vertailemaan polttoaineiden ja ruoan energiasisältöä. | Ruoan energiasisältö ja lämpöarvo | – | – | 6 / 5 |
| fy2-5-t3 | Erotan vapautuneen energian ja hyötyenergian toisistaan. | – (koko Teoria-vaihe) | – | siirto | 5 / 1 |
| fy2-6-t1 | Osaan laskea voimalan vuosienergian tai keskitehon. | Nimellisteho ja keskiteho | – | esimerkki | 15 / 3 |
| fy2-6-t2 | Pystyn luokittelemaan voimaloita sääriippuvuuden ja säädettävyyden mukaan. | Kolme ominaisuutta: miten voimala toimii verkossa | – | – | 2 / 4 |
| fy2-6-t3 | Osaan vertailla tuotantotapoja perustellusti. | Vertailun kriteerit | – | – | 3 / 2 |
| fy2-7-t1 | Osaan kuvata kaaviolla, miten sähkö ja lämpö siirtyvät voimalaitokselta käyttäjälle. | Sähköverkko | – | – | 0 / 3 |
| fy2-7-t2 | Osaan laskea siirrossa häviävän energian. | Laskeminen häviöprosentista | – | esimerkki | 19 / 3 |
| fy2-7-t3 | Pystyn perustelemaan, miksi sähkö siirretään korkealla jännitteellä. | Miksi sähkö siirretään pitkät matkat korkealla jännitteellä | – | – | 2 / 2 |
| fy2-8-t1 | Osaan selittää omin sanoin, miksi fossiilisten polttoaineiden polttaminen voimistaa kasvihuoneilmiötä. | Polttoaineet yhdistävät energian ja ilmaston | koe-1 | – | 0 / 5 |
| fy2-8-t2 | Osaan laskea päästön päästökertoimen avulla. | Päästö saadaan kertomalla … | – | esimerkki | 16 / 6 |
| fy2-8-t3 | Pystyn perustelemaan energiavalinnan useilla perusteilla. | Päästöt eivät ole ainoa peruste | – | perustele | 1 / 4 |

Simulaatiolinkki on vain simulaatioon tai sillä tehtävään kokeeseen: luvuissa 5–7 ei ole simulaatiota, ja aineistokohtiin ei linkitetä nimellä «Tutki simulaatiolla». Esimerkki on «–», jos mikään Esimerkit-vaiheen laatikko ei opeta juuri tätä väitettä.

## Väitteet, joilla on alle 3 päätehtävää

| Tavoite | Väite | Päätehtäviä | Tehtäväidea |
|---|---|---|---|
| fy2-2-t1 | Osaan seurata energiaketjua alusta loppuun. | 1 (L2-03) | Energiaketju Auringosta pyöräilijään aukkoineen: valitse joka vaiheen energialaji ja laske lopuksi veteen tai liikkeeseen päätyvä osuus. |
| fy2-3-t2 | Osaan selittää laskulla, miksi sähkölasku riippuu sekä tehosta että ajasta. | 2 (L2-05, L3-02) | Kaksi laitetta, joilla eri teho ja käyttöaika: laske kummankin kuukauden hinta ja perustele, miksi pienitehoisempi maksaa enemmän. |
| fy2-4-t2 | Osaan selittää omin sanoin, miksi todellisen laitteen hyötysuhde jää alle $100\%$. | 1 (L1-06) | Selitystehtävä: miksi moottorin hyötysuhde ei voi olla 100 %, vaikka energia säilyy; nimeä häviöt ja minne ne päätyvät. |
| fy2-4-t3 | Pystyn lukemaan energiavirtakuviosta hyödyn ja häviöt. | 2 (L2-09, L3-03) | Uusi energiavirtakuvio (esim. lämpövoimala), josta luetaan hyöty ja kaksi eri häviötä. |
| fy2-6-t2 | Pystyn luokittelemaan voimaloita sääriippuvuuden ja säädettävyyden mukaan. | 2 (L1-07, L3-04) | Taulukko viidestä voimalasta: luokittele sääriippuvaisiin ja säädettäviin ja valitse, mikä kattaa tyynen pakkasillan. |
| fy2-7-t1 | Osaan kuvata kaaviolla, miten sähkö ja lämpö siirtyvät voimalaitokselta käyttäjälle. | 0 | Järjestä voimalaitos, muuntajat, voimalinja, lämpöputki ja koti kaavioksi ja merkitse, missä sähkö ja missä lämpö kulkee. |
| fy2-7-t3 | Pystyn perustelemaan, miksi sähkö siirretään korkealla jännitteellä. | 2 (L1-06, L2-06) | Sama teho kahdella jännitteellä: laske virta kummassakin ja perustele, miksi häviö on pienempi suurjännitteellä. |
| fy2-8-t1 | Osaan selittää omin sanoin, miksi fossiilisten polttoaineiden polttaminen voimistaa kasvihuoneilmiötä. | 0 | Selitystehtävä: järjestä vaiheet (fossiilinen hiili → CO₂ ilmakehään → lämpösäteilyn imeytyminen → lämpeneminen) ja selitä, miksi biomassan hiili eroaa. |
| fy2-8-t3 | Pystyn perustelemaan energiavalinnan useilla perusteilla. | 1 (L3-02) | Vertaa kahta energiavalintaa taulukosta (päästö, maankäyttö, säädettävyys, hinta) ja perustele valinta vähintään kahdella perusteella. |

Kun päätehtäviä ei ole (fy2-7-t1, fy2-8-t1), ohjaus neuvoo kertaamaan teorian ja esimerkin eikä tarjoa tehtävää. `ohjaus.js` voi silti valita tällaisen tavoitteen päivän kolmen joukkoon (kun arvio on epävarma) ja pudottaa sen vasta näytettäessä, jolloin rivejä on yksi vähemmän; korjaus olisi jaetussa `templates/ohjaus.js`:ssä.

Vähän tehtäviä (3): fy2-1-t1, fy2-6-t3.
