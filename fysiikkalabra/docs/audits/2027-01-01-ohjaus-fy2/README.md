# FY2: henkilökohtaisen oppimisen ohjaus (työjono 115.B)

Tavoitekartta `tavoitteet/fy2.json`: 24 väitettä, 8 lukua. Uusia tehtäviä tai tekstejä sivuille ei ole kirjoitettu.

## Jaetut muutokset (#2281, `main`)

Aiheiden nimet `harjoittelu.g_fy2-*` (B 1248) ja käännösten teoriaankkurit tulivat jaetussa PR:ssä. Hyväksytyt nimet ovat `lang/*.json`-tiedostoissa; [`nimet.md`](nimet.md) on aiempi ehdotus, ja kaksi nimeä muuttui (`g_fy2-1-t2`, `g_fy2-4-t2`). Englannin `Formula`-jakso luvussa 8 on jaettu kappaleisiin toisin kuin suomen, joten `fy2-8-t2`:n «Lue teoria» vie englanniksi jakson alkuun (`tavoitteet.py` varoittaa).

## Tarkistus

- `main` yhdistetty (6519b04a0). `tavoitteet.py`: 0 virhettä; `test_tavoitteet.py` ja `test_harjoittelu.py`: läpi.
- Koko sivusto koottu; `FY2.html` suomeksi, selkosuomeksi ja englanniksi, 390 ja 1280 px: 1020 tarkistusta, 0 virhettä (8 lukua, 3 väitettä kussakin, 71 eri linkkiä kieltä ja leveyttä kohti, ei vaakavieritystä eikä JavaScript-virheitä).
- FY4: ennen `main`-yhdistämistä FY4:n sivut olivat tavulleen samat kuin ilman `fy2.json`:ää.
- Kuvat: `paneeli-`, `tanaan-` ja `tulokset-` 390 ja 1280 px, esimerkkidata.
- Uusien tehtävien luonnokset: [`ehdotukset.md`](ehdotukset.md). Niitä ei ole lisätty tavoitekarttaan.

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
