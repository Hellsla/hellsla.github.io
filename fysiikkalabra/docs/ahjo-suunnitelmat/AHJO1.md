# Ahjo 1 – Teknologian perusteet: suunnitelma

Laadittu 22.12.2026 lähdepuusta (`jaksot/ahjo/jakso.json`, `jaksot/ahjo/kohteet/`, `scripts/ahjo.py`). Ehdotus opettajalle; mitään ei ole muutettu.

## 1. Nykytila

Kurssi on kirjoitettu kokonaan luonnoksena: 16 tuntia viidessä kokonaisuudessa, sivut `ahjo-1.html` ja `ahjo-1-tunti-N.html`, käännökset `en/` ja `fi-easy/jakso.json`. Kurssin tila on `plan_status: draft` ja rekisterissä `planning` (B 354). Jokaisella tunnilla on tavoite, Aloita heti, kolme tasoa (Kokeile, Muokkaa, Haasta itsesi), tuotos, tarvikkeet ja turvallisuusaiheet.

Merkinnät: **valmis** = teksti ja kaikki viitatut ohjeet ja aineistot ovat olemassa (luonnoksina); **puutteellinen** = jokin viitattu puuttuu tai riippuu testaamattomasta laitteesta; **puuttuu** = ei ole.

| Tunti | Aihe | Tila | Huomio (tiedosto) |
|---|---|---|---|
| 1 | Tervetuloa Ahjoon (LED-valo kuoressa) | valmis | `ahjo-projektipaivakirja.md`; lisähaaste `ahjo-valokortti.md` |
| 2 | Turvallinen työskentely | puutteellinen | ei ohjetta; nojaa turvallisuusaiheisiin, jotka ovat kaikki "valmisteilla" |
| 3 | 3D-mallinnuksen perusteet | valmis | `ahjo-3d-mallinnus.md`; `avaimenpera-pohja.stl` testaamaton |
| 4 | Mittatarkka malli | valmis | `sovitekoe.stl` testaamaton |
| 5 | Mallista tulosteeksi | puutteellinen | `ahjo-3d-tulostus.md`; tulostusajat ja profiili kokeilematta Ahjon tulostimilla, `palkki.stl` testaamaton |
| 6 | Tulosteen arviointi ja korjaaminen | puutteellinen | sama; `kalibrointikuutio.stl` testaamaton |
| 7 | Virtapiiri ja komponentit | valmis | `ahjo-led-piiri.md`, fy6-3 |
| 8 | Mittaaminen yleismittarilla | puutteellinen | vain fy6-2; Ahjon omaa yleismittariohjetta ei ole |
| 9 | Arduinon ensimmäinen ohjelma | valmis | `ahjo-arduino.md`; lisähaaste `ahjo-savelma.md` |
| 10 | Anturit ja syötteet | valmis | `ahjo-sarjaplotteri.md`, `sarjaplotteri.ino` testaamaton |
| 11 | Moottorit ja toimilaitteet | valmis | `ahjo-servo.md`, fy7-4; lisähaaste `ahjo-harjarobotti.md` |
| 12 | Robotti liikkeelle | puutteellinen | ei ohjetta (`ahjo-robotiikkasarja` on "planned"); `robotti-testi.ino`: "robottialusta ei ole vielä valittu, tarkista pinnit" |
| 13 | Robotin ohjelmointi | puutteellinen | sama |
| 14 | Miniprojektin suunnittelu | valmis | viisi vaihtoehtoa + oma idea |
| 15 | Miniprojekti | valmis | yksi kehityskierros |
| 16 | Esittely ja itsearviointi | puutteellinen | itsearviointi- ja vertaispalautepohjaa ei ole aloitusaineistoissa |

**Toimii:** tunnin rakenne (ensimmäinen onnistuminen 5–10 minuutissa), mittaava ote (sovitekoe, kuormituskoe, ennen ja jälkeen), arviointilinjaus "epäonnistunut kokeilu voi osoittaa erinomaista osaamista", ajokortin yhdeksän kohdan osaamislista, 12 pientä haastetta.

**Puuttuu koko kurssista:** opettajan ajankäyttö ja valmistelut tunneittain (kenttä `teacher` on vain Dronelabrassa); havaittavat arviointikriteerit (nyt kuusi otsikkoa ilman tasoja); selkosuomen ohjeet (`fi-easy/kohteet/` puuttuu, näytetään suomeksi); ohjeet `ahjo-juottaminen`, `ahjo-robotiikkasarja`, `ahjo-vr` (tila "planned"); yhdeksältä pieneltä haasteelta työohje; kaikki ohjeet ovat tilassa "luonnos, ei kokeiltu Ahjon laitteilla".

## 2. Osaamistavoitteet ja eteneminen

Mitä opiskelija osaa **itse**, ilman valmista ohjetta edessään:

- **Tunnin 1 jälkeen:** saa LEDin syttymään nappiparistolla ja selittää, miksi se toimii vain yhteen suuntaan; valitsee kuoren materiaalin kokeilemalla ja perustelee valinnan; tekee päivätyn päiväkirjamerkinnän.
- **Puolivälissä (tunnin 8 jälkeen):** mallintaa mittatarkan osan ja valitsee välyksen sovitekokeen perusteella; valitsee täytön ja tulostussuunnan ja näyttää kuormituskokeella, mitä valinta teki; kytkee LED-piirin kytkentäkuvasta; mittaa jännitteen rinnan ja virran sarjaan oikealla alueella.
- **Lopussa:** kirjoittaa Arduino-ohjelman, joka lukee anturia ja ohjaa toimilaitetta; mittaa robotin nopeuden toistoilla; suunnittelee laitteen, jolla on onnistumisen mittari, ja tekee yhden kehityskierroksen (testi, muutos, uusi testi); täyttää ajokortin osaamislistan.

**Ohjeen seuraamisen välttäminen.** Aloita heti saa olla valmis malli, mutta Kokeile-tasolle lisätään jokaiselle tunnille kaksi pakollista riviä: *Ennusta ennen kuin kokeilet* (yksi lause) ja *Päätä ja perustele* (alla). Päätös kirjataan päiväkirjaan, ja se on tunnin näyttö.

| Tunti | Opiskelijan oma suunnittelupäätös |
|---|---|
| 1 | kuoren materiaali ja muoto: mikä hajottaa valon parhaiten |
| 2 | mikä vaara ohjekorttiin nostetaan ensimmäiseksi ja miksi |
| 3 | reiän paikka ja koko: kestääkö avaimenperä |
| 4 | välys: mikä rengas on "sopiva" ja mihin käyttöön |
| 5 | täyttö ja tulostussuunta, ennuste kantokyvystä ennen koetta |
| 6 | mikä yksi asetus muutetaan ja mistä kohdasta mitataan |
| 7 | etuvastuksen arvo: mitä tapahtuu suuremmalla ja pienemmällä |
| 8 | mittausalue ja mittarin paikka piirissä |
| 9 | oma valorytmi: mitkä viiveet ja miksi |
| 10 | kynnysarvo: mikä lukema on "pimeä" omien mittausten perusteella |
| 11 | mekanismin kulmat ja varren pituus |
| 12 | kuormatilan paikka ja muoto |
| 13 | ajo- ja kääntöajat; mihin törmäyskytkin sijoitetaan |
| 14–16 | ongelma, mittari, mitä jätetään pois; mikä muutos tehdään testin perusteella |

## 3. Tuntirunko (16 × 75 min)

Runko säilyy nykyisenä. Yhteinen ajankäyttö, joka kirjataan tunneille kenttään `teacher`:

| Vaihe | min | Sisältö |
|---|---|---|
| Aloita heti | 10 | ensimmäinen onnistuminen valmiilla mallilla, kytkennällä tai ohjelmalla |
| Ennusta ja päätä | 5 | ennuste ja oma päätös päiväkirjaan |
| Kokeile | 20 | kaikille yhteinen työ, jolla tunnin tavoite saavutetaan |
| Muokkaa tai Haasta itsesi | 25 | oma muunnelma; kokeneelle vaativampi jatko |
| Koonti | 10 | Mitä sait aikaan, parin kanssa vertailu, päiväkirja |
| Siivous | 5 | työpiste, laitteet, paristot takaisin |

| Kokonaisuus | Tunnit | Projekti ja tuotos |
|---|---|---|
| Tutustu ja kokeile | 1–2 | valo omassa kuoressa; kuvallinen ohjekortti yhdestä laitteesta |
| Suunnittele ja 3D-tulosta | 3–6 | avaimenperä, sovitettu kansi tai tulppa, kuormitettu palkki, ennen ja jälkeen -vertailu |
| Elektroniikka ja Arduino | 7–11 | LED-piiri, mittaustaulukko, oma valorytmi, anturiin reagoiva laite, servomekanismi |
| Robotiikka | 12–13 | robotti, joka kantaa kuorman; neliö ja törmäyskytkin |
| Oma projekti | 14–16 | miniprojekti: suunnitelma, yksi kehityskierros, esittely |

**Eriyttäminen.** *Aloittelija:* Kokeile ja Muokkaa riittävät tunnin tavoitteeseen; aloitusaineisto (STL, valmis ohjelma, taulukkopohja) on aina saatavilla; parityö. *Kokenut:* saa ohittaa Aloita heti -vaiheen näyttämällä taidon opettajalle kahdessa minuutissa; tekee Haasta itsesi -tason, pienen haasteen tai syventävän osan (3D-skannaus, juottaminen, aurinkopaneelin teho, P-säätö); miniprojektissa mittarin pitää olla luku, ja testi toistetaan kolmesti. Kokenutta ei käytetä apuopettajana tunnista toiseen.

## 4. Arviointi

Nykyiset kuusi arviointikohtaa muutetaan havaittaviksi. Tasot ovat samat kuin projektipäiväkirjan ohjeessa (alkava, kehittyvä, hyvä, erinomainen).

| Kriteeri | Havaittava osaaminen (taso hyvä) | Näyttö |
|---|---|---|
| Turvallinen työskentely | irrottaa virran ennen kytkentämuutosta; testaa robotin ensin pyörät ilmassa; palauttaa paristot | opettajan havainto, ajokortin kohdat 1–5 |
| Mittatarkka valmistus | mittaa työntömitalla, ilmoittaa mitan yksiköineen, vertaa malliin | tuntien 4 ja 6 taulukot |
| Sähkö ja mittaaminen | kytkee mittarin oikein kysymättä; selittää sarja- ja rinnankytkennän eron | tunnin 8 mittaukset, suullinen kysymys |
| Ohjelmointi | muuttaa valmista ohjelmaa ja kertoo, mitä muutos teki | tuntien 9–11 ohjelmat |
| Kokeilu ja kehittäminen | ennuste, testi, yksi perusteltu muutos, uusi testi | miniprojektin kehityskierros |
| Dokumentointi | päivätty merkintä joka tunnilta: tavoite, päätös, seuraava askel | projektipäiväkirja |

- **Itsearviointi:** ajokortin osaamislista (9 kohtaa) täytetään kahdesti, tunnilla 8 ja 16: "osaan itse / osaan avustettuna / en vielä", ja jokaiseen "osaan itse" -kohtaan viite päiväkirjan merkintään.
- **Vertaisarviointi:** kymmenellä tunnilla on jo Yhdessä-tehtävä. Lisätään kaksi rakenteista kohtaa, tunneille 6 ja 16: kaksi havaintoa ja yksi kysymys toisen työstä kortilla. Vertaispalaute ei vaikuta arvosanaan.

## 5. Fysiikan yhteydet

Sivulla on nyt linkit lukuihin fy6-1, fy6-2, fy6-3, fy6-14, fy6-15 ja fy7-4. Linkit ovat lisälukemista, eivät esitietoja.

| Tunti | Luku | Tila |
|---|---|---|
| 1, 7 | fy6-1 Virtapiiri, fy6-3 Ohmin laki, fy6-14 Diodi ja LED | linkitetty |
| 7 | fy6-4 Vastusten sarja- ja rinnankytkennät | lisätään |
| 8 | fy6-2 Mittaukset virtapiirissä; fy6-9 Akut (pariston kesto) | fy6-2 linkitetty, fy6-9 lisätään |
| 4, 6 | fy1-3 Mittaaminen ja mittauksen luotettavuus | lisätään |
| 5 | fy5-2 Kappaleen tasapaino (päistään tuettu palkki), fy1-7 Tiheys (täyttö ja massa) | lisätään |
| 10 | fy6-4 (jännitteenjako), fy1-4 Graafinen esitys | lisätään |
| 11 | fy7-4 Sähkömoottori; fy5-1 Momentti (servon varsi) | fy7-4 linkitetty, fy5-1 lisätään |
| 12–13 | fy1-5 Tasainen liike, fy4-6 Kitka | lisätään |
| 14–16 | fy1-8 Oma kokeellinen tutkimus | lisätään |
| haasteet | fy5-7 Värähtelyn suureet (summerin sävelmä), fy8-6 LEDin valo (syventävä) | lisätään |

FY2:een ja FY3:een ei ole luontevaa yhteyttä muualla kuin syventävässä aurinkopaneelityössä (fy2-3 Teho).

## 6. Turvallisuus

**Sivulla on:** 12 yleistä turvallisuusaihetta (`ahjo-turvallisuus.html`), kaikki tilassa "valmisteilla" ja vain otsikkotasolla (kenttä `covers`); tuntien lyhyet turvallisuushuomautukset (tunnit 1, 3, 5, 6, 8, 12, 13, 16); ohjeiden osio "Turvallisuus ja perehdytys"; ajokortin osaamislista luonnoksena; kolmiportainen malli (ajokortti, tilan perehdytys, laitekohtainen käyttölupa).

**Puuttuu:** jokaisen aiheen varsinainen hyväksytty ohje, hyväksyjä ja päivämäärä; 3D-tulostimen laitekohtainen perehdytys; tunnin 2 sisältö riippuu näistä.

Kaikki alla olevat ovat uusia tai tarkennettavia ohjeita:

- **OPETTAJA PÄÄTTÄÄ:** kuka koulussa hyväksyy turvallisuusaiheet ja missä järjestyksessä (Ahjo 1 tarvitsee aiheet saannot, perehdytys, valvonta, tyokalut, elektroniikka, 3d-tulostus, sailytys, onnettomuus).
- **OPETTAJA PÄÄTTÄÄ:** saako opiskelija käynnistää tulostuksen itse ja milloin; tulostimen valvonta tunnin jälkeen.
- **OPETTAJA PÄÄTTÄÄ:** nappiparistojen jako ja palautus (lasketaanko ne), ja robotin moottoriakun tai -pariston käsittely.
- **OPETTAJA PÄÄTTÄÄ:** suojalasien käyttö kuormituskokeessa (palkki voi katketa) ja leikkaavien työkalujen käyttö kuorta tehdessä.
- **OPETTAJA PÄÄTTÄÄ:** syventävä juottaminen: kuuluuko se Ahjo 1:een ja millä perehdytyksellä.

## 7. Tarvikkeet (yleisellä tasolla)

3D-tulostimet ja viipalointiohjelma, mallinnusohjelma selaimessa, työntömitat; Arduino-perussarjat, koekytkentälevyt, LEDit, vastukset, valovastukset, summerit, servot, potentiometrit, yleismittarit, paristokotelot ja nappiparistot; robottialusta (opettajan mukaan on, B 467; tyyppi ei ole tiedossa); askartelutarvikkeet (pahvi, teippi, pingispallot); vaaka, mittanauha, sekuntikello; opiskelijan tietokone. Määrät, mallit ja hankinnat eivät kuulu tähän suunnitelmaan.

## 8. Toteutus työjonon riveinä

Kaikki kolme kurssia ovat samassa tiedostossa `jaksot/ahjo/jakso.json` (ja kahdessa käännöksessä), joten niiden sisältö-PR:t ajetaan peräkkäin, yksi työntekijä kerrallaan. `scripts/ahjo.py` on jaettu tiedosto: sen muutos ajetaan yksin ja ensin.

**Yhteiset rivit (kaikille kolmelle kurssille)**

| Rivi | Sisältö | Laji | Riippuu |
|---|---|---|---|
| S1 | Suunnitelmat ja opettajan päätökset repoon (`docs/`), B-rivi hyväksynnästä | docs | opettajan päätökset |
| S2 | `ahjo.py`: arvioinnin kriteeritaulukko (kriteeri, näyttö, tasot) ja rivit "Ennusta" ja "Päätä ja perustele" oppitunnille; testit | jaettu, yksin | S1 |
| S3 | Itsearviointi- ja vertaispalautepohja aloitusaineistoihin (`assets/shared/ahjo/aloitus/`, `starters`) | sisältö | S1 |

**Ahjo 1**

| Rivi | Sisältö | Riippuu |
|---|---|---|
| A1.1 | Kokonaisuus 1 (tunnit 1–2): ennuste, päätös, `teacher`-kenttä; fi, en, fi-easy | S2 |
| A1.2 | Kokonaisuus 2 (tunnit 3–6): sama; FY-linkit fy1-3, fy5-2, fy1-7 | A1.1 |
| A1.3 | Kokonaisuus 3 (tunnit 7–11): sama; FY-linkit; yleismittarin oma ohje `ahjo-yleismittari` | A1.2 |
| A1.4 | Kokonaisuus 4 (tunnit 12–13): ohje `ahjo-robotiikkasarja`, `robotti-testi.ino` oikealle alustalle | A1.3, opettajan tieto alustasta |
| A1.5 | Kokonaisuus 5 (tunnit 14–16) ja arvioinnin kriteeritaulukko, itse- ja vertaisarviointi | A1.4, S3 |
| A1.6 | Aloitusaineistojen "testaamaton"-merkinnät pois sitä mukaa kuin opettaja on kokeillut ne | opettajan laitetesti |
| A1.7 | Selkosuomen ohjeet (`fi-easy/kohteet/`), Ahjo 1:n kymmenen ohjetta | A1.5 |
| A1.8 | Turvallisuusaiheet tilaan "hyväksytty" (hyväksyjä, päivämäärä), kun koulu on hyväksynyt ne | koulun hyväksyntä |
| A1.9 | `plan_status: approved`, rekisterin tila | opettajan hyväksyntä |

Jokainen rivi on yksi pieni PR, jossa on kolme kieliversiota ja oppitunnin tavallinen katselmointi. Rivit A1.6 ja A1.8 eivät estä muita.
