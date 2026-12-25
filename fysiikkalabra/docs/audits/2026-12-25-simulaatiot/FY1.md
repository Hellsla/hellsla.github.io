# FY1: simulaatioiden lukijan raportti (työjono 111.1)

Kuusi simulaatiota (fy1-7:ssä ja fy1-8:ssa ei ole simulaatiota). Luettu haaran `claude/korjauslista-fy1` tila (d7e6b7cc8). Haara `claude/korjauslista-selain` ei muuta näitä simulaatioita. Vain suomenkieliset tekstit luettiin.

**Tulos:** P0 0 · P1 6 · P2 6. Yhtälöt, yksiköt ja ääritapaukset ovat oikein kaikissa kuudessa. Jokainen havainto on toistettu kahdesti: lukijan ajossa ja erillisessä tarkistusajossa.

## Havainnot

| Simulaatio | Havaittu ongelma (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|---|
| fy1-1 | `content/fi/FY1/fy1-1/inquiry.json:136, 190, 236`: koetaulukko näyttää suuruusluokan eksponentin desimaaleilla. Toisto: kirjaa Koe 1:ssä vetyatomi ja protoni → "−10,0" ja "−15,0"; Koe 2: Maa "7,00". Mallivastaus sanoo, että taulukon eksponentit ovat kokonaislukuja. | P2 | `"decimals": 0` kolmeen `kohdeExp`-sarakkeeseen (kenttä on jo olemassa). | Suuruusluokka on tässä luvussa kokonainen kymmenpotenssi; taulukko näyttää sen mittaustuloksena. | Vetyatomin rivillä lukee "−10". | korjaus kolmeen kieleen |
| fy1-1 | `assets/sims/fy1/fy1-1/sim.js:261–262`: puhelimella valitun kohteen oma nimi puuttuu kuvasta. Toisto 360 px: valitse "Maan radan säde (1 AU)" → kuvassa vain "Saturnuksen radan säde"; valitse Saturnuksen rata → kuvassa vain "Neptunuksen radan säde". Kaikki 43 kohdetta ajettu: 360 px:ssä kaksi puuttuu, 1280 px:ssä ei yhtään. | P1 | Lähintä kohdetta ei saa valita poistettavaksi, kun nimiä karsitaan. | Lukema nimeää toisen kohteen kuin kuva. | 360 px: jokaisen valinnan jälkeen `labels` sisältää valitun kohteen nimen. | korjaus, kuvapari 360 px |
| fy1-2 | `content/fi/FY1/fy1-2/inquiry.json:62, 71, 154, 217, 236`: tekstit nojaavat lukuihin, joita opiskelija ei näe. Toisto: 1.1.2026 taulukko 142 (teksti 142,2 AU); 15.2.2026 lukema 143 AU (teksti 142,6 AU, JPL 143,05 AU); n = 9 taulukko 3336 (teksti "Taulukossa … 3340 s"). | P2 | `vAU`-sarakkeeseen `"decimals": 1`, Voyager-lukemaan yksi desimaali, riville 154 "3336 s (noin 3340 s)". | Mallin ja JPL:n arvon ero katoaa pyöristykseen, vaikka palaute puhuu juuri siitä. | Koe 2, 1.1.2026 → "142,2". | korjaus |
| fy1-2 | `assets/sims/fy1/fy1-2/sim.js:165` ja `content/fi/FY1/fy1-2/inquiry.json:177`: Voyager 2 katoaa kuvasta, kun päivää vaihdetaan Koe 2:n ohjeen mukaan. Toisto: paina *Voyager 2*, vaihda päiväksi 1.1.2030 → näkymä jää 145,3 AU:hun, luotain on 155,1 AU:ssa eli 421 000 px sivussa. Oma lasku: jo yksi päivä siirtää 15,341 · 86 400/3474 = 382 px. | P1 | Näkymä seuraa luotainta, jos se oli luotaimen kohdalla; tai ohjeeseen "paina päivän vaihdon jälkeen uudelleen *Voyager 2*". | Kohde katoaa juuri mittauksen hetkellä. Taulukon arvot ovat oikein. | Hyppy, päivän vaihto → \|vx − x\| < 1. | valinta: koodi vai ohje |
| fy1-2 | `assets/sims/fy1/fy1-2/sim.js:170`: alkutilassa ja *Alusta*-painikkeen jälkeen liu'un otsikko on d = 10^6,00 km, mutta lukema d = 0 km. | P1 | Kun d < 10⁶ km, otsikko "d < 10⁶ km". | Samalla merkillä on kaksi arvoa yhtä aikaa heti sivun avautuessa. | Alusta → otsikossa ei ole 10^6,00. | korjaus |
| fy1-2 | `content/fi/FY1/fy1-2/inquiry.json:115`: Käyttöohje lupaa vierityksen hiiren pyörällä ja nuolinäppäimillä, mutta ne toimivat vasta, kun kuvaa on napsautettu (`sim.js:132–134`, tarkoituksellista). Pyörä testattiin keinotekoisella tapahtumalla, näppäimet luettiin koodista. | P1 | "Napsauta ensin kuvaa, niin voit vierittää myös hiiren pyörällä ja nuolinäppäimillä." | Ohjetta seuraamalla vierii sivu eikä kuva. | ei (teksti) | teksti opettajalle |
| fy1-3 | `assets/sims/fy1/fy1-3/sim.js:145–150, 179`: vihreä T-viiva kulkee tunnuksen t̄ läpi, kun keskiarvo osuu oikeaan arvoon. Toisto: n = 40, sys = 0 → t̄ ei ole luettavissa (kuva suurennettu ja katsottu). | P1 | Aloita T-viiva t̄-rivin alapuolelta, kuten musta viiva. | Tämä on Koe 1:n lopputulos: viivojen yhtyminen pitäisi nähdä. | n = 40, sys = 0 → T-viivan yläpää on t̄-tunnuksen alapuolella. | korjaus, kuvapari |
| fy1-3 | `content/fi/FY1/fy1-3/inquiry.json` (exp-1, exp-2) ja `templates/inquiry.js:394`: toistojen määrä näkyy taulukossa "1,00", "5,00", "40,0". | P2 | Muutettavan suureen sarakkeelle oma `decimals`, n:lle 0. | Lukumäärä on tarkka kokonaisluku, ja luku opettaa tarkkuuden merkitsemistä. | Koe 1:n ensimmäinen solu on "1". | jaettu tiedosto (jono 111.10) |
| fy1-3 | `assets/sims/fy1/fy1-3/sim.js:24`: n = 40 → lukema t̄ − T = −0,000 s (tarkka arvo −0,0005 s). | P2 (lievä) | Etumerkki pyöristetystä luvusta; nolla ilman merkkiä. | Miinusmerkki lupaa suunnan, jota näytetty tarkkuus ei kerro. | n = 40, sat 0,15, sys 0 → ei "−0,000". | korjaus |
| fy1-5 | `lang/fi.json:844–845`, `assets/sims/fy1/fy1-5/sim.js:69–70`: lukemissa on kaksi eri arvoa samalle merkille Δs. Toisto: s₀ = 6 m, v = 2 m/s, t = 8 s → "Matka alusta Δs = 16,0 m" ja heti alla "Δs/Δt = 8,0 m / 4,0 s". | P2 | "Kulmakolmio 2 s…6 s: Δs : Δt = 8,0 m : 4,0 s = 2,0 m/s." | Koe 2 pyytää kirjaamaan Δs:n juuri hetkellä 8 s. | t = 8 s → kulmakerroinrivillä on aikaväli 2–6 s. | teksti opettajalle, 3 kieltä |
| fy1-6 | `assets/sims/fy1/fy1-6/sim.js:172–186`: tyhjiössä A:n oranssi viiva, pisteet ja rengas jäävät kokonaan B:n sinisten alle. Toisto: tyhjiö, 1,0 ja 8,0 kg, t = 4,0 s → kuvaajassa 0 oranssia ja 919 sinistä pikseliä. | P1 | A leveämpänä alle (noin 7 px) ja suurempi rengas, tai B katkoviivana. | Kokeiden 1 ja 2 päähavainto on, että A ja B kulkevat samaa suoraa; nyt A näyttää puuttuvan. Lukemat ja pallot ovat oikein. | Tyhjiö, t = 4 s → oransseja pikseleitä > 0. | ulkoasun muutos: kuvapari opettajalle |
| fy1-6 | `content/fi/FY1/fy1-6/lesson.md:43`: "Tässä luvussa se otetaan koetulokseksi, jonka tutkit itse." Opiskelija tutkii sitä vain simulaatiossa, jonka tyhjiöhaara on v = gt ilman massaa. Saman luvun exp-2-palaute sanoo: "ei todista asiaa". | P2 (mallin tulos kokeellisena todisteena) | "Tässä luvussa se otetaan koetulokseksi: sen osoittavat tyhjiössä tehdyt kokeet, kuten Kuussa pudotetut vasara ja sulka. Simulaatiossa näet, mitä malli ennustaa." | Ainoa kohta luvussa, joka sekoittaa mallin ja mittauksen. | ei (teksti) | teksti opettajalle, 3 kieltä |
| fy1-4 | Ei vikoja. Tarkistettu: d kuudessa tilassa pienimmän neliösumman kaavalla, kaikki kolme koetta, pisteiden pikselipaikat. Testin selite `tests/sims/fy1-4.json:80` mainitsee väärän luvun (0,285, väite 0,29297 on oikein); ei näy opiskelijalle. | – | – | – | – | – |

## Yhdenmukaisuus (kohta 5)

- Käyttöohje, Mallin oletukset ja Laskennan selitys ovat kaikissa kuudessa.
- Toistonopeuden nimi vaihtelee: "Nopeus" (fy1-1, fy1-2, fy1-3), "Toistonopeus" (fy1-5), "Nopeus (toisto)" (fy1-6). Kahdessa viimeisessä tarkenne on perusteltu, koska niissä on myös kappaleen nopeus v, mutta nimen pitäisi olla sama. Ehdotus: "Toistonopeus" myös fy1-6:een.
- fy1-2:n kertoimet 1, 100 ja 10 000 ovat aihekohtaisia ja perusteltuja (valon matka kestää tunteja).
- Nopeusnuoli on samaa sinistä (#1971c2) fy1-5:ssä ja fy1-6:ssa. fy1-6:n pallo B on lähes samaa sinistä kuin nopeusnuolet; se ei kuvissa sekoittanut lukemia.

## Epävarmat

- fy1-2: jos päivää vaihdetaan kesken valon matkan, pulssi pysähtyy vanhan päivän kohtaan. Matka ja aika ovat silti oikein, joten tätä ei kirjattu viaksi.

## Kysymykset opettajalle

1. fy1-6: saako A:n viivan piirtää leveämpänä B:n alle (kuvapari tehdään ensin)?
2. fy1-6: hyväksytäänkö `lesson.md:43`:n uusi lause (taulukossa)?
3. fy1-5: hyväksytäänkö lukeman uusi sanamuoto "Kulmakolmio 2 s…6 s"?
4. fy1-2: seuraako näkymä luotainta päivän vaihtuessa (suositus), vai riittääkö lisäys ohjeeseen?
5. Otetaanko ehdotetut tehtävät (fy1-3, fy1-6) käyttöön?

## Inventaario

Lukemat ja ohjaimet on luettu ajetulta sivulta, väitteiden määrä tiedostosta `tests/sims/<luku>.json`.

| Simulaatio | Ohjaimet · lukemat · kuvaaja · vienti · laatikot · testit |
|---|---|
| fy1-1 | Näkymän leveys L −34…27,5 (askel 0,1), Suunta, Nopeus (hidas/normaali/nopea), Siirry kohteeseen (43), Käynnistä, Alusta, Lähennä, Loitonna; veto, rulla ja näppäimet kuvassa · lukemat W, lähin kohde ja koko, näkyvät kohteet · kuvaaja ei (kokojen kartta kuvan alla) · simulaatiossa ei vientiä; kokeissa Kopioi taulukko, ei CSV-vientiä · laatikot Käyttöohje, Mallin oletukset, Laskennan selitys · 234 väitettä; en löytänyt testiä, joka vaatisi lähimmän kohteen nimen 360 px:ssä tai tarkistaisi koetaulukon lukumuodon. |
| fy1-2 | d = 10^n km, n 6…11 (askel 0,01; vedettäessä 0,1), päivä 5.11.2018–31.12.2100, Nopeus 1/100/10 000, Matkusta, Alusta, nuolipainikkeet, 10 hyppypainiketta; veto, rulla ja näppäimet · lukemat keskikohta (km, AU, aika), valon matka, Voyager 2 · kuvaaja ei (logaritminen alapalkki) · simulaatiossa ei vientiä; kokeissa Kopioi taulukko, ei CSV-vientiä · laatikot Käyttöohje, Mallin oletukset, Laskennan selitys · 67 väitettä; en löytänyt testiä kohdille "luotain näkyy päivän vaihdon jälkeen" ja "otsikko vastaa lukemaa Auringossa". |
| fy1-3 | Toistoja n 1…40, Satunnaisvirhe 0…0,30 s (0,05), Systemaattinen virhe −0,30…+0,30 s (0,05), Nopeus, Käynnistä, Alusta · lukemat viimeisin, t̄, min, max, Δt, t̄ − T · kuvaaja kyllä, pistekuvio aika-akselilla · simulaatiossa ei vientiä; kokeissa Kopioi taulukko, ei CSV-vientiä · laatikot Käyttöohje, Mallin oletukset, Laskennan selitys · 42 väitettä; testit tarkistavat pisteiden ja tunnusten välin, mutta en löytänyt testiä t̄-tunnuksen ja T-viivan päällekkäisyydelle enkä koetaulukon lukumuodolle. |
| fy1-4 | aineisto (1–3) · k (0…1,2 m/s; 0…2 g/ml; −3…1 °C/min; askel 0,01) · b (−0,5…1 m, askel 0,01; 0…150 g, askel 0,5; 0…120 °C, askel 0,5) · valintaruutu ”Näytä laskettu paras suora” · ei painikkeita, ei nopeusvalintaa (ei liikettä) · lukemat d ja parhaan suoran k, b, d · kuvaaja kyllä (pisteet, oma suora, paras suora) · vienti: Kopioi taulukko, ei CSV · laatikot Käyttöohje, Mallin oletukset, Laskennan selitys · testit 30 väitettä. Testaamatta: pisteiden ja suoran paikka kuvassa. Yhden testin selite on väärin (`tests/sims/fy1-4.json:80` ”d = 0,285 m”; väitteen arvo 0,29297 on oikea); ei näy opiskelijalle. |
| fy1-5 | s₀ 0…10 m (1) · v 0,5…5 m/s (0,5) · t 0…10 s (0,5) · Toistonopeus hidas/normaali/nopea · Käynnistä/Tauko, Alusta · lukemat t, s, Δs, kulmakerroin (kun t ≥ 6 s käyty) · kuvaaja kyllä, (t, s) · vienti: Kopioi taulukko, ei CSV · laatikot Käyttöohje, Mallin oletukset, Laskennan selitys · testit 44 väitettä. Testaamatta: auton ja kuvaajan pikselipaikat. |
| fy1-6 | ympäristö tyhjiö/ilma · m_A ja m_B 0,1…10 kg (0,1) · t 0…4 s (0,5) · Nopeus (toisto) hidas/normaali/nopea · Pudota/Tauko, Alusta · lukemat t, v ja v : t kummallekin · kuvaaja kyllä, (t, v) ja katkoviiva v = gt · vienti: Kopioi taulukko, ei CSV · laatikot Käyttöohje, Mallin oletukset, Laskennan selitys · testit 34 väitettä. Testaamatta: kuvaajan viivojen näkyvyys ja pikselipaikat. |

## Tarkistukset simulaatioittain

Tilat on laskettu itse ja verrattu `simState`-arvoihin ajamalla sivua Chromiumissa. Koordinaattorin pyytämät kohdat 2, 4, 5 ja 7.

### fy1-1 Maailmankaikkeuden mittasuhteet

**Malli.** Näkymän leveys W = 10^L m on 560 px; kohde, jonka koko on d, piirretään leveydelle d/W·560 px (radoilla halkaisija 2r). Suuruusluokka n = pyöristys(log10 d). Lähin kohde on se, jonka piirros on lähimpänä 150 px:ä logaritmisesti. Kohde lasketaan näkyväksi, kun koko on noin 1/1200–3,5 × W. Ei aikariippuvaa fysiikkaa: nopeus muuttaa vain zoomin vauhtia, eikä tila L riipu aika-askeleesta. L = −34…27,5. Koot ovat pyöristettyjä kirjallisuusarvoja.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| L = 1 (oletus) | W = 10 m, palkki 560 px; ihminen log10 1,7 = 0,23 → n = 0 | W = 10, palkkiPx = 560, human, n = 0 |
| L = 7,7 | W = 5,012·10⁷ m; palkki 560·10^−0,7 = 111,73 px; Maa log 7,10 → 7 | 5,0119·10⁷; 111,735; earth, 7 |
| L = 27,5 (ylin) | palkki 560·10^−0,5 = 177,09 px; 8,8·10²⁶ → log 26,94 → 27 | 177,088; universe, 27 |
| L = −34 (alin) | palkki 560 px; 1,6·10⁻³⁵ → log −34,80 → −35 | 560; planck, −35 |

**Animaatio, kuvaaja ja lukemat.** Kaikki 43 valikon kohdetta ajettiin (1280 px): jokaisessa lähin kohde on valittu kohde. Mittakaavapalkki, lukemat ja kartan merkki vastaavat L:ää, ja Alusta palauttaa kaiken (L = 1). Kuvat katsottu: 1280 px oletus, 360 px L = 13 ja L = −9. Oletustilassa kuvassa on viides, haalea nimi (muurahainen, 0,28 px), vaikka lukema sanoo "4 kohdetta"; tämä on häivytys, ei vika. Voimanuolia ei ole.

**Tekstit ja kokeet.** Kokeet 1, 2 ja 3 ajettiin sivun omilla painikkeilla (Alkutila, valikko, Kirjaa). Tulos: vesimolekyyli −10, vetyatomi −10, protoni −15, kvarkki −18; Maa 7, Aurinko 9, Neptunuksen rata 13, Linnunrata 21, maailmankaikkeus 27; Planck −35, hius −4. Ennusteiden 1 (5) ja 2 (8), vastausten 5 ja −4, etäisyyksien 31, 42 ja 62, "noin 6 suuruusluokkaa" ja "62 pikseliä" luvut täsmäävät. Alkutilat riittävät mittaukseen.

**Todiste ja aineisto.** Kunnossa. Palautteet sanovat "mallin arvoissa" ja "mallin arvot tukevat". Laatikossa kerrotaan, mitkä koot on mitattu, määritelty tai arvioitu, ja kohta "Miten koot on saatu selville?" erottaa mittauksen mallista.

### fy1-2 Suureet, yksiköt ja SI-järjestelmä

**Malli.** Pituusmittakaava 1 px = 3474 km. Näkymän keskikohta d = x·3474 km, d(AU) = d/149 597 870,7 km, t = d/c, c = 299 792,458 km/s. Voyager 2: d = 119,0 AU + 15,341 km/s·(pvm − 5.11.2018). Pätevyys: planeetat samalla suoralla keskietäisyyksillä; luotaimen nopeus vakio (oma arvio hidastumisesta 2018–2026 noin 0,08 km/s, teksti "noin 0,1"). Valon matka lasketaan simuloidussa ajassa: s = c·t joka vauhdilla, joten tulos ei riipu nopeusvalinnasta.

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| Aurinko (oletus) | d = 0, t = 0 | dKm = 0, tLight = 0 |
| n = 6 | 0,0066846 AU; 3,33564 s | 0,0066846; 3,33564 |
| n = 9 | 6,68459 AU; 3335,641 s | 6,68459; 3335,641 |
| n = 11 | 668,459 AU; 333 564,1 s | 668,459; 333 564,1 |
| Voyager 1.1.2026 | 142,1605 AU; 19,7052 h | 142,1605; 19,7052 |
| Voyager 31.12.2100 | 384,858 AU; 53,3461 h | 384,858; 53,3461 |
| valon matka, 10 000-kertainen | 2,968845·10⁹ km : c = 9903,0 s | tTrip = 9903,0 s |

**Animaatio, kuvaaja ja lukemat.** Kuva, lukemat ja alapalkki vastaavat toisiaan: Maa 3,7 px, Kuu 384 400/3474 = 110,6 px Maasta (kuvassa 110,7 px), Jupiter 41 px, mittakaava 100 px = 3,47·10⁵ km. Vauhdin vaihto kesken matkan säilyttää s = ct, ja Alusta palauttaa kaiken. Kuvat katsottu: Maa 1280 px, Jupiter 360 px, Voyager päivän vaihdon jälkeen. Jos päivä vaihdetaan kesken matkan, pulssi pysähtyy vanhan päivän kohdalle (142 AU, uusi paikka 252 AU); s ja t ovat silti oikein, joten en laske tätä viaksi.

**Tekstit ja kokeet.** Kokeet 1 ja 2 ajettiin sivun omilla painikkeilla. Suunta ja kerroin 10 pitävät, samoin 33,4 s, 334 s, 6,68 AU, 19,7 h, "noin 7 AU tunnissa" (7,21), "yli 1200 AU viikossa" (1212) ja 142-kertainen aika. Voyager-taulukon neljä riviä laskettiin uudelleen: kaikki oikein. Kaksi lukua poikkeaa siitä, mitä opiskelija näkee (ks. Havainnot).

**Todiste ja aineisto.** Kunnossa. "Mallin laskemia arvoja, eivät mittauksia"; JPL:n luku on erotettu havainnoksi.

### fy1-3 Mittaaminen ja mittauksen luotettavuus

**Malli.** t_i = T + Δt_sys + Δt_sat·g_i, pyöristys 0,01 s, T = 2,40 s, g on kiinteä 40 luvun sarja (keskiarvo −0,0005). Keskiarvo, vaihteluvälin puolikas (max − min)/2 ja t̄ − T. Ei liikeyhtälöä: kuulan vieriminen on kuvitus, joten tulos ei riipu aika-askeleesta eikä nopeudesta. Pätevyys: systemaattinen virhe on vakio ja satunnaisvirheet riippumattomia.

**Omat laskut.** (Python, oma pyöristys):

| tila | oma lasku | simState |
|---|---|---|
| n = 1, sat 0,15, sys 0 (oletus) | 2,18; ero −0,22; puolikas 0 | 2,18; −0,22; 0 |
| n = 5, sat 0,15, sys 0 | 2,476; puolikas 0,25 | 2,476; 0,25 |
| n = 40, sat 0,15, sys 0 | 2,3995; puolikas 0,26 | 2,3995; 0,26 |
| n = 40, sat 0,15, sys +0,30 | 2,6995; puolikas 0,26 | 2,6995; 0,26 |
| n = 40, sat 0,30, sys +0,30 (ääri) | 2,70025; min 2,22; max 3,27 | 2,70025; 2,22; 3,27 |
| n = 40, sat 0,30, sys −0,30 (ääri) | 2,10025; min 1,62; max 2,67 | 2,10025; 1,62; 2,67 |

**Animaatio, kuvaaja ja lukemat.** Akseli 1,4–3,4 s = 30–510 px, joten T on kohdassa 270,0 px ja tunnuksen T keskikohta ajossa 270,0 px. Ääriarvot 1,62 ja 3,27 mahtuvat akselille. Satunnaisvirheen muutos kesken ajon laskee kaikki lukemat uudelleen, ja lukemat vastaavat uutta tilaa; ajo pysähtyy arvoon n = 40. Alusta palauttaa vain n:n, ei virheliukuja: kokeiltuna sama tapa fy1-5:ssä, fy1-6:ssa ja fy2-1:ssä, joten ei vika. Kuvat katsottu: 1280 px n = 40, 360 px ääritila. Voimanuolia ei ole.

**Tekstit ja kokeet.** Kokeet 1–3 ajettiin sivun omilla painikkeilla. Koe 1: ero −0,220, 0,0760 ja −0,000500; puolikas 0, 0,250 ja 0,260. Koe 2: 2,48, 2,77 ja 2,70. Koe 3: 0,0850, 0,260 ja 0,525, suhde 6,18 ≈ 6,2. Ennusteiden palautteet, johtopäätöksen malli ja aloituksen luvut 2,18; 2,45; 2,68; 2,67; 2,40 täsmäävät. Lukitukset ja alkutilat ovat oikein.

**Todiste ja aineisto.** Kunnossa. "Arvot ovat simulaation laskemia mallin arvoja, eivät oikean kokeen mittauksia"; lämpömittarin luvut on merkitty esimerkkiaineistoksi, ja arviointikohta vaatii nimeämään luvut mallin arvoiksi.

### fy1-4 Graafinen esitys ja suoran sovittaminen

**Malli.** Suora y = kx + b; poikkeama e_i = y_i − (k x_i + b); d = √(Σe_i²/N); vertailusuora on pienimmän neliösumman suora (k = S_xy/S_xx, b = ȳ − k x̄). Kolme kiinteää esimerkkiaineistoa, ei satunnaisuutta, ei aikaa eikä aika-askelta. Pätee, kun virhe on vain y:ssä; aineisto 3 on tarkoituksella kaareva.

**Omat laskut.**

| tila | oma lasku (Python) | simState |
|---|---|---|
| 1, k 0,30, b 0 (oletus) | d = 0,75829 m | 0,7583 |
| 1, k 1,20, b 0 (ääri) | d = 2,75862 m | 2,7586 |
| 2, k 0,80, b 0 | d = 61,34547 g | 61,3455 |
| 2, k 0,80, b 61,5 | d = 1,23153 g | 1,2315 |
| 3, k −3, b 80 (ääri) | d = 20,69089 °C | 20,6909 |
| 3, k −1,90, b 80 | d = 5,79704 °C | 5,7970 |

**Animaatio, kuvaaja ja lukemat.** Kuvassa pisteet, suora ja poikkeamajanat; lukema d ja koetaulukko samat (0,119; 0,122; 0,436 m; 61,3; 1,23 g; 5,80 °C). Pikselit (aineisto 3, 360 px): pisteet (15; 45,3) ja (20; 38,3) sinisiä ja suoran kohta (27,5; 27,75) oranssi akseliasteikon mukaisessa paikassa. Kuvat katsottu: aineisto 2 (1280 px) ja 3 (360 px). Aineiston vaihto vaihtaa liukujen alueet ja alkuarvot oikein, myös kokeesta toiseen siirryttäessä. Voimanuolia ei ole.

**Tekstit ja kokeet.** Kokeet 1, 2 ja 3 ajettu Alkutila- ja Kirjaa-painikkeilla; lukitukset sallivat mittauksen, ja minimi on säätimen arvoilla saavutettavissa.
- Koe 1: pienin d = 0,119 m (k = 0,49); k 0,30 → 0,758; 0,40 → 0,379; 0,60 → 0,436. Ennusteen 1 palautteet (0,38; 0,44; 0,12) ja mallivastaus täsmäävät. Pisteitä molemmin puolin: poikkeamat +0,1 −0,2 +0,1 +0,1 −0,1 −0,1 (k = 0,50).
- Koe 2: b 0 → 61,3 g; b 61,0 → 1,26 g; b 61,5 → 1,23 g (pienin). ”Noin 61 g” ja ”noin 1 g” täsmäävät.
- Koe 3: pienin d 5,8 °C (k = −1,90); poikkeamat +10,0 −0,9 −5,7 −6,2 −3,7 +0,9 +7,0, eli päissä ylhäällä ja keskellä alhaalla, kuten teksti sanoo.
- Peräkkäisten pisteiden kulmakertoimet 0,2; 0,8; 0,5; 0,3; 0,5 oikein. Lähtölipussa, teoriassa ja tehtävissä ei viitata simulaation lukemiin.

**Todiste ja aineisto.** kunnossa. Palautteet sanovat ”Esimerkkiaineisto tukee/kumoaa”, mallilaatikko ”eivät oikeita mittauksia” ja mallivastaus ”esimerkkiaineiston mallin laskemia”.

### fy1-5 Tasainen liike – nopeus, paikka ja kuvaajat

**Malli.** S = s₀ + vt, Δs = vt, v vakio ja positiivinen (0,5…5 m/s), s₀ 0…10 m, t 0…10 s, joten s enintään 60 m = asteikon yläraja. Paikka lasketaan suoraan hetkestä t, joten aika-askel ja toistonopeus eivät vaikuta tulokseen. Ei kiihdytystä, ei kitkaa, ei negatiivista suuntaa (kerrottu mallilaatikossa).

**Omat laskut.**

| tila | oma lasku | simState |
|---|---|---|
| s₀ 0, v 2, t 0 (oletus) | s = 0, Δs = 0 | 0; 0 |
| s₀ 10, v 5, t 10 (ääri) | s = 60, Δs = 50 | 60; 50 |
| s₀ 0, v 0,5, t 6 (hitain) | s = 3, Δs = 3 | 3; 3 |
| s₀ 3, v 4,5, t 6,5 | s = 32,25, Δs = 29,25 | 32,25; 29,25 |
| s₀ 6, v 2, t 8 | s = 22, Δs = 16 | 22; 16 |

**Animaatio, kuvaaja ja lukemat.** S₀ 3, v 4,5, t 6,5: kuvaajan viiva on laskettujen pikselien kohdalla (t 4,5 ja 5 oranssi; 9 px sivussa ja t 8,5 kohdalla valkoinen). Auton keskikohta, viivaimen lukema ja kuvaajan rengas samat (22 m, 60 m). Nopeusnuoli 14 px/(m/s) auton yllä, suunta +s. Nopeuden vaihto kesken ajon nollaa ajan ja viivan; Tauko pitää hetken (1,501 s → 3,003 m), Alusta nollaa. Taulukko kirjaa myös tauolla olevan tarkan hetken (8,32 s; 22,6; 16,6). Kuvat: koe 2 (1280 px), ääri (360 px).

**Tekstit ja kokeet.** Kokeet 1 ja 2 ajettu. Koe 1: 4,0; 8,0; 16,0 m, s : t = 2,0. Koe 2: 10; 14; 22 m ja Δs 4; 8; 16 m, s : t = 5,0; 3,5; 2,75. Ennusteet 1 ja 2, palautteet, mallivastaus ja teorian 14 m täsmäävät. Aineisto-osan suora laskettu: v = 0,49 m/s, s₀ = 0,44 m (teksti 0,5 ja 0,4). Lukitukset sallivat mittauksen.

**Todiste ja aineisto.** kunnossa. ”Mallin arvot tukevat/kumoavat”, ”eivät mittauksia”, aineisto merkitty esimerkkiaineistoksi. Voyager-vertailu on oikeaa havaintoa, eikä sitä sekoiteta simulaatioon.

### fy1-6 Putoamiskiihtyvyys: v = gt

**Malli.** Tyhjiö: v = gt, y = gt²/2, g = 9,81 m/s². Ilma: dv/dt = g − (K/m)v², K = ½·1,2·0,47·π·0,10² = 0,008859 kg/m; v = v_T tanh(gt/v_T), v_T = √(mg/K), y = (v_T²/g) ln cosh(gt/v_T). Suljettu ratkaisu, joten aika-askel ja toistonopeus eivät vaikuta. Suunta alas positiivinen, t 0…4 s, y enintään 78,5 m (asteikko 80 m). Vastuskerroin on vakio 0,47 ja noste jätetty pois; oikealla sileällä pallolla kerroin pienenisi suurilla nopeuksilla (ei haittaa luvun päätelmää).

**Omat laskut.** (ilma laskettu erikseen numeerisesti, RK4, 40 000 askelta):

| tila | oma lasku | simState |
|---|---|---|
| tyhjiö, 1 ja 8 kg, t 0 | v = 0 | 0; 0 |
| tyhjiö, 1 ja 8 kg, t 4 | 39,24 m/s; 78,48 m | 39,24; 78,48 (A ja B) |
| ilma, 0,1 kg, t 4 | 10,5108 m/s; 34,274 m | 10,511; 34,274 |
| ilma, 1,0 kg, t 4 | 27,5263 m/s; 65,065 m | 27,526; 65,065 |
| ilma, 10 kg, t 4 | 37,5169 m/s; 76,726 m | 37,517; 76,726 |

**Animaatio, kuvaaja ja lukemat.** Pallon keskikohta, asteikko, kuvaajan rengas ja lukemat samat (ilma t 4: 65 m ja 27,5; 77 m ja 37,5). Tyhjiön viiva kulkee lasketussa pikselissä (2,5 s; 24,5 m/s). Nopeusnuoli 1,4 px/(m/s) alaspäin, pallon vieressä (nopeus, ei voima). Pudota pysähtyy lukittuun hetkeen, Alusta palauttaa kokeen lukitun hetken 3,0 s. Kuvat: tyhjiö t 4 ja koe 3 (1280 px), tyhjiö t 3 (360 px). 

**Tekstit ja kokeet.** Kokeet 1–3 ajettu taulukkoon asti. Koe 1: 9,81; 19,6; 29,4; 39,2 (kasvu 9,8, tehtävän avain 9,81 ± 2 % käy). Koe 2: 29,4 massoilla 0,5; 3,0; 8,0 kg. Koe 3: B 10,5; 27,5; 37,5 ja A 27,5. Ennusteet, palautteet, mallivastaus ja arvo 39,2 täsmäävät. Alkutilat ja lukitukset sallivat mittaukset.

**Todiste ja aineisto.** inquiry.json kunnossa (`exp-2`: ”ei todista asiaa vaan näyttää, mitä malli antaa”; `johtopaatos.model`: ”toistavat kaavan … eivätkä todista sitä”). Teoriateksti on ristiriidassa tämän kanssa: ks. Havainnot.

## Ehdotukset (tekstit opettajan hyväksyttäviksi)

**fy1-6, mallin rajat: Kuinka kauan kaava v = gt kelpaa ilmassa?** (ajettu)

> Valitse ympäristöksi ilma ja massoiksi m_A = 1,0 kg ja m_B = 10 kg. Sovitaan, että kaava v = gt kelpaa, kun pallon nopeus on enintään 5 % pienempi kuin gt. Lue nopeudet puolen sekunnin välein. Mihin hetkeen asti kaava kelpaa kummallekin pallolle? Miksi raja on eri, vaikka pallot ovat samankokoiset?

*Mallivastaus.* Pallon A nopeus on hetkellä 1,0 s 9,5 m/s, kun gt = 9,8 m/s: ero on noin 3 %. Hetkellä 1,5 s nopeus on 13,8 m/s ja gt = 14,7 m/s: ero on noin 6 %. Kaava kelpaa pallolle A siis noin yhden sekunnin ajan. Pallon B nopeus on vielä hetkellä 4,0 s 37,5 m/s, kun gt = 39,2 m/s: ero on noin 4 %, joten kaava kelpaa koko tarkastellun ajan. Ilmanvastus riippuu pallon koosta ja nopeudesta, joten samankokoisilla palloilla se on samalla nopeudella yhtä suuri. Se hidastaa kevyttä palloa enemmän kuin raskasta, joten kevyellä pallolla raja tulee vastaan aikaisemmin. Luvut ovat mallin arvoja, eivät mittauksia.

*Miksi juuri tähän:* simulaatiossa on valmiina ilma ja kaksi massaa, ja luku käyttää muuten vain tyhjiön kaavaa.

**fy1-3, päättely: Yksi osuma vai keskiarvo?** (ajettu)

> Aseta satunnaisvirheeksi 0,15 s ja systemaattiseksi virheeksi +0,20 s. Lue keskiarvo, kun n = 1, n = 5 ja n = 40. Oppilas sanoo: "Yksi mittaus oli lähimpänä oikeaa aikaa 2,40 s, joten yksi mittaus on luotettavampi kuin 40 mittauksen keskiarvo." Onko hän oikeassa? Perustele mallin arvoilla. Kerro myös, miten toimisit oikeassa kokeessa, jossa oikeaa aikaa ei tunneta.

*Mallivastaus.* Keskiarvot ovat 2,38 s (n = 1), 2,676 s (n = 5) ja 2,60 s (n = 40). Erot oikeaan aikaan ovat −0,02 s, +0,28 s ja +0,20 s. Yksi mittaus osui lähelle sattumalta: sen satunnaisvirhe oli −0,22 s, ja se kumosi lähes kokonaan systemaattisen virheen +0,20 s. Seuraava yksittäinen mittaus voi olla kaukana, sillä 40 mittauksen vaihteluvälin puolikas on 0,26 s. Oppilas ei ole oikeassa. 40 mittauksen keskiarvossa satunnaisvirhe on lähes kumoutunut, ja jäljelle jää systemaattinen virhe 0,20 s. Oikeassa kokeessa en tietäisi, mikä tulos osui lähelle. Siksi toistaisin mittauksen, laskisin keskiarvon ja tarkistaisin kellon tunnetulla vertailuajalla. Jos kello näyttää joka kerta 0,20 s liikaa, vähennän sen: 2,60 s − 0,20 s = 2,40 s.

*Miksi juuri tähän:* satunnais- ja systemaattinen virhe kumoavat toisensa sattumalta heti ensimmäisellä mittauksella, mitä nykyiset kokeet eivät näytä.

Muihin (fy1-1, fy1-2, fy1-4, fy1-5): ei ehdotusta.

## Korjattu (claude/sim-fy1)

Neljä P1-havaintoa. Jokaisella on testi, joka epäonnistui vanhalla koodilla ja meni läpi uudella (`scripts/test_sims.py fy1-1 fy1-2 fy1-3 fy1-6`, kieliversiot mukana). Kuvat ovat kansiossa `kuvat/fy1/` (`-nyt` ennen korjausta, `-uusi` jälkeen).

| Simulaatio | Korjaus (tiedosto) | Testi | Kuvapari |
|---|---|---|---|
| fy1-1 | `assets/sims/fy1/fy1-1/sim.js`: lukeman nimeämän (lähimmän) kohteen nimeä ei poisteta, kun nimiä karsitaan. | `tests/sims/fy1-1.json`: 294 px leveä simulaatio (360 px näyttö), neljä hyppykohdetta; valitun nimi on `labels`-listassa. | `fy1-1-nyt.png`, `fy1-1-uusi.png` (360 px, valittuna Maan radan säde) |
| fy1-2 | `assets/sims/fy1/fy1-2/sim.js` ja `lang/{fi,en,fi-easy}.json` (`etaisyys_alle`): kun d < 10⁶ km, liu'un otsikko on d < 10⁶ km. | `tests/sims/fy1-2.json`: alkutila, *Alusta* ja n = 6. Vanha alkutilan väite, joka vaati otsikon 10^6,00, vaatii nyt otsikon d < 10⁶. | ei (tekstimuutos) |
| fy1-3 | `assets/sims/fy1/fy1-3/sim.js`: T-viiva alkaa t̄-rivin alapuolelta. | `tests/sims/fy1-3.json`: t̄-rivin kohdalla x = T ei ole vihreitä pikseleitä. | `fy1-3-nyt.png`, `fy1-3-uusi.png` (n = 40, sys = 0) |
| fy1-6 | `assets/sims/fy1/fy1-6/sim.js`: A:n viiva 7 px B:n alla, A:n pisteet ja rengas suuremmat, selite samoin; hehkut piirretään ennen viivoja. | `tests/sims/fy1-6.json`: tyhjiö, t = 4 s; viivalla ja renkaassa on oransseja pikseleitä. | `fy1-6-nyt.png`, `fy1-6-uusi.png` |

Huomattavaa: fy1-3:ssa, kun keskiarvo on täsmälleen oikeassa arvossa, musta keskiarvoviiva peittää vihreän katkoviivan. Tunnukset T ja t̄ näkyvät päällekkäin omilla riveillään.
