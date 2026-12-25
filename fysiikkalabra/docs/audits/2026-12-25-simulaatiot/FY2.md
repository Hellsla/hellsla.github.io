# FY2: simulaatioiden lukijan raportti (työjono 111.1)

Viisi simulaatiota (fy2-5:ssä, fy2-6:ssa ja fy2-7:ssä ei ole simulaatiota). Luettu haaran `claude/korjauslista-fy2` tila (3ae07b3ff). Haara `claude/korjauslista-selain` ei muuta näitä simulaatioita. Vain suomenkieliset tekstit luettiin.

**Tulos:** P0 2 (molemmat pieniä) · P1 2 · P2 2. Laskentamallit ovat oikein kaikissa viidessä; P0-viat ovat näytössä ja painikkeessa. Jokainen havainto on toistettu kahdesti: lukijan ajossa ja erillisessä tarkistusajossa.

## Havainnot

| Simulaatio | Havaittu ongelma (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|---|
| fy2-1 | `assets/sims/fy2/fy2-1/sim.js:63`: energian summan lukema vaihtelee yhdellä joulella kesken ajon. Toisto ilman kitkaa, t = 0…16 s puolen sekunnin välein: h₀ = 1,0 m → 490 J 27 kertaa ja 491 J 6 kertaa; h₀ = 3,0 m → 1471 J 31 ja 1472 J 2 kertaa; h₀ = 2,0 m → aina 981 J. Oma lasku: mgh₀ = 490,5 J ja 1471,5 J, tasan pyöristysrajalla. | P0 (pieni) | Pyöristä summa ensin sadasosiin: `Math.round(Math.round((a[0]+a[1]+a[2])*100)/100)`. Suurin laskentavirhe on 0,0026 J, joten tämä riittää. | Luku opettaa, että summa pysyy samana, ja juuri se luku muuttuu. Itse malli on oikein; vika on pyöristyksessä. | h₀ = 1 ja 3 m, kaikki kitkat, t = 0…16 s: `Ekok` saa vain yhden arvon. | korjaus |
| fy2-2 | `assets/sims/fy2/fy2-2/sim.js:114–115`, `content/fi/FY2/fy2-2/inquiry.json:104`: painike "10 kertaa enemmän" vie oletustilasta 10^7,5 kohtaan 10^9 eli 10^1,5 ≈ 32-kertaiseksi, ja "10 kertaa vähemmän" vain kohtaan 10^7 eli noin kolmasosaan. Käyttöohje: "yksi painallus on yksi kymmenpotenssi". Syy: 7,5 pyöristetään ensin 8:aan. | P0 (pieni) | `setL(L + 1)` ja `setL(L - 1)`. | Luvun ydinasia on, että yksi askel on tasan kymmenkertainen. | Bensiini valittuna: ylös → L = 8,5, alas takaisin → 7,5. | korjaus |
| fy2-4 | `assets/sims/fy2/fy2-4/sim.js:120`: puhelimella (360 px) Koe 1:n sisällä P_o-nimiö menee laitteen laatikon päälle. Mitattu: canvas 229 px, nimiön oikea reuna 81,2 px, laatikon vasen reuna 64,9 px. | P1 | Nosta nimiö laatikon yläpuolelle, kun teksti on leveämpi kuin vapaa tila. | Nimiö on kokeen lähtöarvo. `test_sims.py` mittaa vain sivun leveyden, ei kokeen sisälle siirtynyttä kapeampaa kuvaa. | Aloita koe 1 leveydellä 360: nimiö ei leikkaa laatikkoa. | korjaus, kuvapari 360 px |
| fy2-8 | `assets/sims/fy2/fy2-8/sim.js:85–90`: *Alkutila* palauttaa pitoisuuden 420 ppm mutta ei lämpötilaa. Toisto: 560 ppm 9 s, sitten *Alkutila* → "+17 °C (jäähtyy)". Ensimmäisellä kerralla oikein "+15 °C (lämpenee)". Tekstit: "Simulaatio alkaa … +15 °C:sta" ja maapallo lämpenee yhä. | P1 | T = 15 °C, kun kokeen alkutila asetetaan. Tason vaihto ei saa nollata lämpötilaa. | Opiskelija näkee nykytilanteessa päinvastaisen suunnan kuin palaute kertoo. | 560 ppm → Alkutila → T < 15,5 ja tila "lampenee". | korjaus |
| fy2-8 | `content/fi/FY2/fy2-8/inquiry.json:124` (kokeen johdanto): "Testaa ennuste 1", vaikka taulukon lämpötilat −18, 14, 16 ja 17 °C on annettu simulaatiolle valmiina. Tieto on vain suljetussa Mallin oletukset -laatikossa. | P2 (mallin tulos todisteena) | "Vertaa ennustettasi 1 lähdearvoihin. Simulaatio ei laske lämpötiloja, vaan ne on annettu sille valmiina (lähteet: *Mallin oletukset*). Kuva näyttää, mitä lämpösäteilylle tapahtuu." Sitten nykyinen teksti sanasta "Muuta" alkaen. | Annettu lähtöarvo ei voi vahvistaa eikä kumota ennustetta. fy2-4 kertoo vastaavan asian kokeen tekstissä. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy2-8 | `content/fi/FY2/fy2-8/inquiry.json:116` (mallilaatikko): ei kerrota, etteivät molekyylien määrät ole mittakaavassa. Tasolla 420 ppm kuvassa on 6 CO₂-molekyyliä 29:stä eli 21 %; tekstin mukaan osuus on alle puoli promillea. | P2 | "Molekyylien määrät eivät ole mittakaavassa: hiilidioksidia on todellisuudessa alle puoli promillea ilman molekyyleistä, ja kuvaan niitä on piirretty paljon enemmän, jotta ne näkyvät." | Avauskysymys on juuri, miten näin pieni osa ilmakehästä vaikuttaa. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy2-3 | Ei vikoja. Tarkistettu: E = Pt neljässä tilassa (1 min…24 h), kuvaajan pisteiden pikselipaikat, molemmat kokeet, ennusteen vastaukset 15 h ja 30 min. | – | – | – | – | – |

## Yhdenmukaisuus (kohta 5)

- Käyttöohje, Mallin oletukset ja Laskennan selitys ovat kaikissa viidessä. Nopeusvalinta on sama (0,5 · 1 · 2) kaikissa liikkuvissa; fy2-2:ssa ei ole liikettä.
- Alusta-painike on vain fy2-1:ssä. fy2-8:ssa sen puute näkyy opiskelijalle (ks. havainto Alkutilasta).
- Voimanuolia ei ole missään näistä viidestä.

## Epävarmat

- fy2-2: kohdetta ei ole lukittu, joten ohjeen vastaisesti valittu pieni energia kirjautuu taulukkoon nollana ("0,00 EJ"). Ohjeen mukaan tehtynä näin ei käy.
- fy2-3: puhelimella kokeen sisällä nimiöiden rivilaatikot menevät 3–7 px päällekkäin, mutta kirjaimet eivät kuvassa kosketa toisiaan.
- fy2-4: samassa tilassa nimiöt "auton bensiinimoottori" ja "P_a = 15 kW (liike)" menevät laatikkoina 46 × 6 px päällekkäin; kirjainten kosketusta ei varmistettu.

## Kysymykset opettajalle

1. fy2-8: hyväksytäänkö kokeen johdannon ja mallilaatikon uudet lauseet (taulukossa)?
2. fy2-1: otetaanko avoin tehtävä käyttöön?

## Inventaario

Lukemat ja ohjaimet on luettu ajetulta sivulta, väitteiden määrä tiedostosta `tests/sims/<luku>.json`.

| Simulaatio | Ohjaimet · lukemat · kuvaaja · vienti · laatikot · testit |
|---|---|
| fy2-1 | Hetki t 0–16 s (0,5) · Alkukorkeus 1,0–3,0 m (0,5) · Kitka (3) · Nopeus (3) · Aloita/Tauko, Alusta · lukemat t, h, v, E_p, E_k, E_lämpö, summa · kuvaaja kyllä: pinotut energiat ajan funktiona · Kopioi taulukko kyllä, CSV ei · kolme laatikkoa · testissä 48 väitettä; ei testata summan pysymistä ajan yli muilla kuin h₀ 2,0 m |
| fy2-2 | Kohde (28 vaihtoehtoa) · ▲ ja ▼ · ei nopeusvalintaa (mikään ei liiku) · lukemat nimi, E potenssina ja etuliitteellä, lähde · kuvaaja: logaritminen asteikko · Kopioi taulukko kyllä, CSV ei · kolme laatikkoa · testeissä arvot viidelle kohteelle, painikkeet tasaluvuista ja alueen päät; ei testata painiketta kohteen valinnan jälkeen |
| fy2-3 | Laite A ja B (7) · Käyttöaika t_A, t_B 1–1440 min (1) · Nopeus (3) · lukemat P, E (J ja kWh) · kuvaaja kyllä: E(t) molemmille · Kopioi taulukko kyllä, CSV ei · kolme laatikkoa · testissä 23 väitettä; ei testata pisteiden paikkaa kuvaajassa |
| fy2-4 | Laite (6) · Otettu teho (lamppu 10–100 W, ledi 2–40 W, keitin 500–3000 W, sähkömoottori 100–5000 W, bensiinimoottori 10–100 kW, paneeli 100–2000 W) · Aika 1–600 s · Nopeus (3) · lukemat η, P_o, P_a, P_h, E_o, E_a, E_h · kuvaaja ei (energiavirtakuvio mittakaavassa) · Kopioi taulukko kyllä, CSV ei · kolme laatikkoa · testit kattavat kaikki laitteet; ei testata nuolten paksuutta eikä kokeen sisälle siirtynyttä kapeaa kuvaa |
| fy2-8 | Kasvihuonekaasut (0, 280, 420, 560 ppm) · Nopeus (3) · ei painikkeita · lukemat taso, T nyt, suunta, asettuva T · kuvaaja ei (lämpömittari −30…+30 °C) · Kopioi taulukko kyllä, CSV ei · kolme laatikkoa · testissä 18 väitettä; ei testata Alkutilaa toisen tason jälkeen |

## Tarkistukset simulaatioittain

Tilat on laskettu itse ja verrattu `simState`-arvoihin ajamalla sivua Chromiumissa. Koordinaattorin pyytämät kohdat 2, 4, 5 ja 7.

### fy2-1 Energialajit ja energian säilyminen

**Malli.** 50 kg:n pistemäinen skeittari paraabelilla h = 3,0·(x/4,5)², levosta korkeudelta h₀. Kiihtyvyys radan suunnassa −g·sinα − μg·sgn(v). Kitkavoima on vakio μmg (μ = 0; 0,04; 0,10), ei μN: Mallin oletukset kertoo tämän ("jokaisella liukumetrillä yhtä paljon"). E_p = mgh, E_k = ½mv², E_lämpö = μmg·matka, summataan erikseen. RK4, askel 2 ms, ajo lasketaan valmiiksi 16 s:iin, joten nopeusvalinta ja kuvataajuus eivät vaikuta tulokseen. Pätevyys: ei ilmanvastusta, ei irtoamista radasta.

**Omat laskut.** oma Python (kaarenpituus, keskipistemenetelmä, askel 0,1 ms)

| tila | oma lasku E_p / E_k / E_lämpö | simState |
|---|---|---|
| h₀ 2,0, ei kitkaa, t = 1; 2; 3 s | 63,1/917,9/0; 862,3/118,7/0; 424,3/556,7/0 | 63/918/0; 862/119/0; 424/557/0 |
| h₀ 2,0, pieni, t = 8; 16 s | 89,0/380,5/511,5; 21,2/122,0/837,8 | 89/380/512; 21/122/838 |
| h₀ 3,0, suuri, t = 2; 5; 16 s | 736,7/282,9/451,8; 517,8/81,5/872,3; 0,6/0/1470,9 | 736/283/452; 517/82/873; 1/0/1471 |
| h₀ 1,0, ei kitkaa, t = 4 s | 461,2/29,3/0 (yhteensä 490,5) | 461/29/0 (yhteensä 490) |

**Animaatio, kuvaaja ja lukemat.** Pylväs, kuvaaja, skeittarin korkeus ja lukemat käyvät yhteen (kuvat 1280 px: h₀ 2,0, pieni kitka, 8 s; 360 px: h₀ 3,0, suuri kitka, 5 s). Alkukorkeuden vaihto kesken ajon palauttaa t = 0 ja pysäyttää. Voimanuolia ei ole.

**Tekstit ja kokeet.** Molemmat kokeet ajettu Alkutila- ja Kirjaa-painikkeilla: lukot oikein, t vapaa, taulukon luvut täsmälleen samat kuin mallivastauksessa (63/918, 862/119, 424/557; 981, 469 ja 143 J; 512 ja 838 J). Ennusteiden palautteet pitävät. Pomppivan pallon taulukko: 0,60 − 0,31 = 0,29 oikein.

**Todiste ja aineisto.** kunnossa. "Arvot ovat simulaation laskemia mallin arvoja, eivät mittauksia"; pallotaulukossa "simuloitu esimerkkiaineisto, ei oikea koe".

### fy2-2 Energian suuruusluokat

**Malli.** 28 kohdetta, E = m·10^k J kiinteinä pyöristettyinä arvoina; pystyasteikko log₁₀E, 150 px kymmenpotenssia kohti, ikkuna ±1,2 potenssia. Ei aikaa eikä dynamiikkaa. Alue 10⁻¹⁹…10^26,6 J.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| fotoni 550 nm | hc/λ = 3,61·10⁻¹⁹ J | 3,6·10⁻¹⁹ |
| litra bensiiniä | 43 · 0,75 = 32,3 MJ | 32 MJ |
| kilo U-235 | 3,2·10⁻¹¹ · 2,56·10²⁴ = 8,19·10¹³ J | 8,2·10¹³ |
| Aurinko Maahan 1 h | 1361·π·(6,371·10⁶)²·3600 = 6,25·10²⁰ J | 6,2·10²⁰ |
| Olkiluoto 3, vrk; Suomen sähkö, vrk; maanjäristys M 9 | 1,38·10¹⁴; 7,87·10¹⁴; 2,0·10¹⁸ | 1,4·10¹⁴; 7,9·10¹⁴; 2,0·10¹⁸ |

Myös AA-paristo 13,5 kJ (1,4·10⁴), kaasupullo 506 MJ (5,1·10⁸), lento 2,15·10¹² (2·10¹²) ja tankkeri 4,2·10¹⁵ täsmäävät.

**Animaatio, kuvaaja ja lukemat.** Pisteet, askelmat ja lukemat samassa kohdassa (kuvat 1280 px bensiini, 360 px salama). Kaikki 28 kohdetta valittu: E ja näkymän keskikohta oikein.

**Tekstit ja kokeet.** Molemmat kokeet ajettu: ruoka 10,0 MJ, bensiini 32,0 MJ (suhde 3,2), banaani 0,450, suklaa 4,40; Aurinko 1 h 620 EJ ja ihmiskunta 620 EJ. Ennusteiden palautteet ja mallivastaus täsmäävät; tuhat vuotta vastaa noin 42 vuorokautta, teksti "noin 40". Käyttöohjeen painikelause ei pidä paikkaansa (ks. Havainnot).

**Todiste ja aineisto.** kunnossa. Arviot on merkitty renkaalla, ja jokaisella arvolla on lähde; ketju on "laskettu malli, ei mittaus".

### fy2-3 Teho

**Malli.** E = P·t vakioteholla, t minuutteina 1–1440 → sekunteina; 1 kWh = 3,6 MJ. Kiekko pyörii P/4000 kierrosta sekunnissa · nopeusvalinta (vain kuva). Pätevyys: tasainen teho, ei termostaattia eikä jääkaapin katkokäyntiä (sanottu mallilaatikossa).

**Omat laskut.**

| tila | oma lasku | simState / lukema |
|---|---|---|
| oletus: kuivain 1800 W, 5 min; lamppu 10 W, 60 min | 540 kJ = 0,15 kWh; 36 kJ = 0,01 kWh | samat |
| lamppu 900 min | 10 · 54 000 s = 540 kJ | 540 |
| kiuas 8000 W, 1440 min | 691,2 MJ = 192 kWh | 691 MJ, 192 kWh |
| lamppu 1 min | 600 J = 1,67·10⁻⁴ kWh | 600 J, 0,000167 kWh |

**Animaatio, kuvaaja ja lukemat.** Pikselitarkistus tilassa kuivain 5 min ja lamppu 900 min: B-piste lasketussa kohdassa (15 h, 540/600 kJ) ja A-piste kohdassa 0,083 h ovat oikean värisiä. Akselit ja yksiköt (J, kJ, MJ) vaihtuvat oikein. Kuvat 1280 px (kiuas 24 h) ja 360 px katsottu.

**Tekstit ja kokeet.** Koe 1 ajettu: 60 min 36,0; 899 min 539; 900 min 540; 901 min 541; 1440 min 864 kJ, A aina 540 kJ. Vain 900 min antaa yhtä suuret lukemat. Koe 2: 10 min 0,333; 30 min 1,00; 60 min 2,00 kWh. Lukot oikein, vetämällä päästään 15 min välein eli myös arvoihin 900 ja 30. Ennusteen palautteet, vastaukset 15 h ja 30 min sekä mallivastauksen 864 kJ täsmäävät. Mittaritaulukko (40, 20 ja 1,6 kJ / 20 s) on laskettu oikein.

**Todiste ja aineisto.** kunnossa. "Simulaation lukemat ovat mallin arvoja, eivät mittauksia"; mittaritaulukossa "esimerkkiaineisto, ei mittaus".

### fy2-4 Hyötysuhde

**Malli.** P_a = ηP_o, P_h = P_o − P_a, E = P·t, η laitekohtainen vakio (0,05; 0,30; 0,90; 0,90; 0,25; 0,20). P_a + P_h = P_o aina. Ei aikakehitystä: nopeus muuttaa vain kuvan liikettä. η ei riipu kuormasta (sanottu mallilaatikossa).

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| hehkulamppu 60 W, 10 s | 3 / 57 W; 600 / 30 / 570 J | samat |
| bensiinimoottori 100 kW, 600 s | 25 / 75 kW; 60 / 15 / 45 MJ | samat |
| keitin 3000 W, 600 s | 2700 / 300 W; 1,80 / 1,62 / 0,18 MJ | samat |
| paneeli 2000 W, 600 s | 400 / 1600 W; 1,2 / 0,24 / 0,96 MJ | samat |

**Animaatio, kuvaaja ja lukemat.** Nuolten paksuus mitattu pikseleistä (aurinkopaneeli, x = 500): vihreä 20,4 px (lasku 20). Oranssille väriraja antoi 72 px (lasku 80), koska nuolen reunan tummennus jää rajan ulkopuolelle; koodin paksuus on 80 px. Lukemat ja kuva samat kaikilla laitteilla. Kuvat 1280 px (hehkulamppu) ja 360 px (moottori) katsottu.

**Tekstit ja kokeet.** Koe 1 ajettu: 10 s 600 000 / 150 000 / 450 000 J; 20 s, 7 s ja 600 s antavat saman osuuden 75 %. Koe 2: 400 / 20,0 J ja 800 / 40,0 J, P_a = 2 W, suhde 5 %. Lukot oikein. Ennusteet (15 / 45 kW; 2 / 38 W), vihjeet ja mallivastaukset täsmäävät. Alun lamput: 60 W · 5 % = 10 W · 30 % = 3 W, eli yhtä paljon valoa kuten teksti sanoo.

**Todiste ja aineisto.** Kunnossa ja esimerkillinen: koe 1 sanoo "Simulaatio ei mittaa hyötysuhdetta moottorista vaan laskee energiat tyypillisellä hyötysuhteella, jonka se saa lähtötietona".

### fy2-8 Kasvihuoneilmiö

**Malli.** Laadullinen havainnollistus. Tasojen lämpötilat ovat annettuja lähdearvoja (−18, +14, +16, +17 °C), eivät laskettuja. T lähestyy arvoa eksponentiaalisesti, aikavakio 3 s (tarkka kaava, ei riipu askeleesta; nopeus muuttaa vain tahtia). Lämpösäteilyä lähtee suhteessa (T/255 K)⁴, imeytyvä osuus 0 / 0,80 / 0,84 / 0,88, uusi suunta ylös tai alas todennäköisyydellä 1/2.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| 0 ppm | (1361·0,7/(4σ))^¼ = 254,6 K = −18,6 °C | −18 |
| 420 ppm | 14 + 3·log₂(420/280) = 15,8 °C | 16 |
| 560 ppm | 14 + 3 = 17 °C | 17 |
| puoliintumisaika | 3 s·ln 2 = 2,1 s | 13,78 → −2,40 °C noin 2,1–2,2 s:ssa (lasku 2,08 s:lle −2,1); calc-teksti "noin kahdessa sekunnissa" pitää |

**Animaatio, kuvaaja ja lukemat.** Lämpömittarin pinta mitattu pikseleistä neljässä tasossa: 280,8 / 178,9 / 172,1 / 169,8 px, lasku 280,0 / 178,7 / 172,3 / 169,2. Lukema ja mittari samat. Auringon säteilyn tahti on sama kaikilla tasoilla, kuten palaute sanoo. Kuvat 1280 px ja 360 px katsottu.

**Tekstit ja kokeet.** Koe ajettu: −18,0 / 14,0 / 16,0 / 17,0 °C. Taulukkoon kirjautuu asettuva arvo, joten odottaminen ei muuta sitä. Asettuminen vie normaalilla nopeudella enintään noin 20 s. Kysymyksen vaihtoehdot ja palautteet sopivat kuvaan, paitsi ks. Havainnot.

**Todiste ja aineisto.** Mallilaatikko sanoo suoraan "Simulaatio on havainnollistus, ei laskumalli. Se ei laske lämpötilaa". Kokeen omassa tekstissä tätä ei sanota (ks. Havainnot). Päästökertoimet ovat IPCC:n mediaaneja, "eivät yhden voimalan mittauksia": kunnossa.

## Ehdotukset (tekstit opettajan hyväksyttäviksi)

**fy2-1, avoin tehtävä: Kuinka suuri osa energiasta ehtii muuttua?** (ajettu)

> Valitse *pieni kitka*. Tutki, vaikuttaako alkukorkeus siihen, kuinka suuri osa alkuenergiasta on muuttunut lämpöenergiaksi kahdeksassa sekunnissa. Päätä itse, mitkä alkukorkeudet valitset (vähintään kolme), laske osuus E_lämpö : E prosentteina ja selitä tulos sen avulla, mitä *Mallin oletukset* kertoo kitkasta.

*Mallivastaus.* Pidin kitkan ja ajan t = 8,0 s samoina ja muutin vain alkukorkeutta. Kun h₀ = 1,0 m, lämpöenergiaa oli 337 J ja kokonaisenergiaa 491 J, joten osuus oli noin 69 %. Kun h₀ = 2,0 m, luvut olivat 512 J ja 981 J eli noin 52 %. Kun h₀ = 3,0 m, luvut olivat 613 J ja 1472 J eli noin 42 %. Korkeammalta lähtevä skeittari tuottaa enemmän lämpöenergiaa, mutta sen osuus alkuenergiasta on pienempi. Mallissa kitka muuttaa jokaisella metrillä yhtä paljon energiaa lämpöenergiaksi, joten lämpöenergia kertoo kuljetun matkan. Kun alkuenergia kolminkertaistuu, matka kasvaa samassa ajassa vain noin 1,8-kertaiseksi (613 : 337). Luvut ovat mallin arvoja, eivät mittauksia.

*Miksi juuri tähän:* opiskelija valitsee itse muutettavan suureen arvot, ja tulos (osuus pienenee) on eri suuntainen kuin moni arvaa. Edellyttää, että fy2-1:n pyöristysvika on korjattu.

Muihin (fy2-2, fy2-3, fy2-4, fy2-8): ei ehdotusta.

## Korjaukset (haara `claude/sim-fy2`, 2026-12-25)

| Havainto | Tila | Muutos | Testi (kaatuu vanhalla koodilla) |
|---|---|---|---|
| fy2-1 summa 490/491 J, 1471/1472 J (P0) | korjattu | `sim.js`: näytettävä kokonaisenergia lasketaan alkuenergiasta mgh₀ (490,5 → 491, 1471,5 → 1472); osat pyöristetään suurimman jäännöksen menetelmällä niin, että ne summautuvat siihen | `tests/sims/fy2-1.json`: h₀ 1–3 m × kitkat × t 0–16 s, yksi summa ja osat = summa (vanha koodi: 6 virhettä) |
| fy2-2 ▲/▼ ei ollut tasan ×10 (P0) | korjattu | `sim.js`: `setL(L ± 1)` | `tests/sims/fy2-2.json`: 7,5 → 8,5 → 7,5; aiempi testi odotti virheellistä arvoa 9 ja on päivitetty |
| fy2-4 P_o-nimiö laatikon päällä kapeassa kuvassa (P1) | korjattu | `sim.js`: leveä nimiö nousee laatikon yläpuolelle | `tests/sims/fy2-4.json` (229 px); kuvapari `kuvat/fy2-4-360-{nyt,uusi}.png` |
| fy2-8 Alkutila ei palauttanut lämpötilaa (P1) | korjattu | `sim.js`: kokeen Alkutila-painike aloittaa lämpötilan uudelleen +15 °C:sta; pitoisuuden vaihto ei nollaa sitä | `tests/sims/fy2-8.json` |
| fy2-8 kokeen johdanto ja mallilaatikko (P2) | vaatii päätöksen | ei muutettu: uudet lauseet odottavat opettajaa (taulukko yllä) | – |
| fy2-1 avoin tehtävä (ehdotus) | vaatii päätöksen | ei toteutettu; summan pyöristysvika, jota se edellytti, on korjattu | – |

`python3 scripts/test_sims.py fy2-1 fy2-2 fy2-4 fy2-8`: PASS kolmella kielellä.

## Opettajan päätökset B 1038–1040 (toteutettu haarassa, odottaa koordinaattorin näyttöä ennen katselmointeja)

| Päätös | Muutos |
|---|---|
| B 1038 avoin tehtävä | fy2-1 `avoin-1` kokeen 2 jälkeen, valinnainen; fi raportin tekstillä (suureet LaTeXina), en ja selko käännetty. Luvut ajettu korjatulla simulaatiolla: 337/491, 512/981, 613/1472 J (69, 52, 42 %), samat kuin raportissa |
| B 1039 värit | fy2-1: E_p sininen → vihreä `#2b8a3e`, E_k vaaleanoranssi → `#e8590c` (samat kuin fy4-7:ssä), lämpö punainen rasteroitu ennallaan; simulaatio, teoria-, tehtävä- ja kalvokuvat; tekstit ”sininen” → ”vihreä” (simulaation huomautus `lang/*.json` `sims.fy2-1`, pred-2-palaute, fy2-1 tehtävän ratkaisu). Kuvaparit `kuvat/fy2-1-{sim,kuvat}-{nyt,uusi}.png` |
| B 1040 sanamuodot | fy2-1 ”Mallin arvot tukevat tätä” → ”Mallissa käy juuri näin” (2 kohtaa); fy2-3 ja fy2-4 kokeiden ”kolme mittausta” / ”mittauksillani” → ”simulaation lukemat”. Ei muutettu: ”eivät mittauksia” -varaukset, fy2-2:n lähdearvoihin viittaavat ”kumoavat”, esimerkkiaineistot, jaetun käyttöliittymän ”Kirjaa mittaus” |
| fy2-8:n lause | Mallilaatikkoon lause molekyylimäärien mittakaavasta (3 kieltä). Kokeen johdannon ehdotettu uusi virke (”Vertaa ennustettasi 1 lähdearvoihin …”) ei ole toteutettu. Riviä hyvaksynnat.md:ssä tälle lauseelle en löytänyt |
