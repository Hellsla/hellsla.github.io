# TSC Mission Projects: toteutettavuus Ahjossa (työjono 98.4)

Päivä 2026-12-16 · vain docs · opas opettajalle · pohja `main` 2026-12-16 ja projektisivujen A1–A3 haara `claude/98-3a-tsc-projektisivut-a` (PR #1503, luettu, ei muutettu).
Perusta: toimeksianto `docs/briefs/tsc-pedagoginen-kehitys-2026-12-16.md` osio 6 (+ osiot 5 ja 7), auditointi `docs/audits/2026-12-16-tsc-pedagoginen/README.md` osio 6 ja §3.2 rivi 98.4.
Mitään sivua, kurssisisältöä, skriptiä tai mallia ei muutettu.

## 0. Mitä tämä opas olettaa ja mitä ei

**Vahvistettu (opettaja, B 465, kirjaus tulossa `docs/hyvaksynnat.md`:een): Ahjossa on micro:bit, Raspberry Pi, Vernier-anturit ja 3D-tulostin ("nämä on").**
Ainoa muu käytetty lähtö on se, mitä TSC-sivut jo sanovat tavallisina luokkahuonevälineinä (kupit, lämpömittari, viivain, mittakannu, ajastin, pöytälamppu, teippi, pahvi, paperi, taulukkolaskenta).
**Päivitys (opettaja, B 467, kirjaus tulossa):** laitemäärät eivät ole rajoite (välineitä on riittävästi); **robottialusta on olemassa, tyyppiä ei kerrottu**; oppitunnin pituus 75 min on vahvistettu. Mallit ja versiot eivät silti ole tiedossa, ja ilmanpaineanturin tyyppi on avoin (B 468: anturi on).
**Ei vahvistettu eikä oleteta:** robottialustan tyyppi, moottorit ja anturit, kamerat, Arduino, muut kortit, ultraääni- tai etäisyysanturit, moottorit ja ohjaimet, aurinkokennot, volttimittarit, tuuletin, ilmanpaineanturi, voimamittari, määrät, mallit (esim. micro:bit V1 vai V2, mitkä Vernier-anturit ja mikä liitäntälaite), hinnat, toimitusajat ja saatavuus.
Näistä ei kirjoiteta lupauksia; ne ovat kysymyksiä luvussa 7. Ei lupauksia rahoituksesta, matkoista tai opintopisteistä.
Huom: kurssin lessonit 5 ja 7 puhuvat "boardista" (blueprintin hyväksytty linja "micro:bit tai Arduino"); vain micro:bit on vahvistettu.

Lähtötiedot kurssista (sivuilta): 16 oppituntia × 75 min (vahvistettu, B 467); rakennus L7, testi L8, data L9; 4 vaihetta; lessonit 5, 6 ja 12 sanovat, ettei juottamista eikä lämmitystä (juottokolvi, liimapyssy, kuumailmapuhallin) ole; L7 `resources` sanoo 3D-tulostuksesta: "vain jos koulussa on tulostin ja opettaja sallii; tulostus on usein hitaampaa kuin oppitunti".
Projektisivut on tehty vain A1–A3:lle (PR #1503). B1–D3:sta on vain kortti (tutkimuskysymys) ja missionin johdanto; niiden välinetarpeet alla ovat **päätelmiä kortin kysymyksestä, ei sivun tekstiä**, ja ne on merkitty niin. Kun B–D-sivut tehdään (98.3b–d), niiden "What you need" -lista pitää tarkistaa tätä opasta vasten.

## 1. Välinematriisi

Merkinnät: **●** projektin tarvitsema ja vahvistettu laite / **○** hyödyllinen mutta vapaaehtoinen / **–** ei tarvita / **?** tarvitaan, mutta laitetta ei ole vahvistettu.
"Tavalliset välineet" = ne, jotka sivut jo luettelevat tai joita jokaisessa luokassa on (vaihtoehdoissa nimetty tarkemmin).

| Projekti | micro:bit | Raspberry Pi | Vernier-anturit | 3D-tulostin | Tavalliset luokkahuonevälineet | Ei vahvistettua, mutta kortti/sivu tarvitsee |
|---|---|---|---|---|---|---|
| **A1** Keep the habitat warm | ○ lämpötilan kirjaus (L5 build A) | – | ○ lämpötilaprobe | – | ● identtiset kupit kansineen, lämpömittari, eristemateriaalit, teippi, viivain, mittakannu, ajastin, tarjotin, haalea vesi ≤ 50 °C (sivu) | – (sivun mukaan toimii tavallisilla välineillä) |
| **A2** Self-regulating greenhouse | ● lämpötila + valo, kirjaus, LED-"ohjain" | – | ○ lämpö- ja valoanturi | – | ● läpinäkyvä laatikko kansineen, ikkunalauta, kello, paperilokilomake (aloittelijaversio) | ? tuuletin (LED korvaa; "LED testaa vain ohjelman logiikan"), ? paristo/USB-lähde |
| **A3** Power for Mars | ○ jännitteen luku | – | ○ jänniteprobe | ○ kulmatuki | ● viivain, kulmamitta, pöytälamppu | ? pieni aurinkokenno, ? kiinteä vastus, ? volttimittari |
| **B1** Send a sensor up the hill | ○ kirjaus micro:bitillä (micro:bitissä ei ole omaa ilmanpaineanturia; päätelmä) | ○ anturin luku | ○ jos anturi on Vernier-malli | ○ kotelo | ● kirjauslomake, kerrosten/mäen korkeuden mittaus | ● ilmanpaineanturi (Ahjossa on, B 468; **tyyppi: opettaja vahvistaa**); korkeuden mittaus (mittanauha, portaat) |
| **B2** Finland and Florida from space | – | ○ jos halutaan oma analyysiohjelma | – | – | ● tietokone ja avoin satelliittidata (verkkoyhteys) | – |
| **B3** The strongest satellite frame | – | – | ○ voima-anturi, jos on | ○ kehysosat | ● pahvi, puutikut, teippi, liima, punnukset, vaaka, viivain | ? voima-anturi (muuten punnukset); ? 3D-tulostuksen aika |
| **C1** Rover that dodges obstacles | ○ ohjaus, jos alusta sallii | ○ | – | ○ osat | ● pahvi/muovi esteet, mittanauha, ajastin | ● robottialusta (olemassa, tyyppi ei tiedossa); **? etäisyysanturi ja ohjelmointitapa: kysymys** |
| **C2** Map a disaster area | – | ○ | – | – | ● ruudukko (paperi/lattia), tietokone; **simulaatio** (kortti: "in a simulation") | – |
| **C3** Deliver the load | ○ | ○ | – | ○ osat | ● rata (teippi), kuorma, ajastin | ● robottialusta (olemassa, tyyppi ei tiedossa); **? linjasensori: kuuluuko alustaan, kysymys** |
| **D1** Catch the faulty sensor | ○ datan tuotto | ○ analyysi Pythonilla | ○ datan tuotto | – | ● tietokone, taulukkolaskenta; data voi olla annettu tai A/B-projektien lokista | – |
| **D2** The screen mission control needs | – | ○ näyttö/käyttöliittymä | – | – | ● paperi tai tietokone, ajastin, virhelaskenta | – |
| **D3** Rules or AI? | – | ○ | – | – | ● taulukkolaskenta/skenaario | – |

Luettavissa: kuusi projektia (A1, B2, C2, D1, D2, D3) toimii kokonaan tavallisilla välineillä ja tietokoneella; A2 ja A3 toimivat perusvälineillä ja varaversiolla, mutta täysi versio vaatii vahvistamattomia osia (A3: kenno ja mittari; A2: tuuletin); B1 tehdään Ahjon ilmanpaineanturilla, jonka tyyppiä ei tiedetä; C1 ja C3 tehdään robottialustalla, jonka tyyppiä ei tiedetä (anturit ja ohjelmointitapa selviävät kysymyksellä 5); B3 toimii punnuksilla.
Aloittelijaversiot (jokaiselle kortille vaatimus "vähintään yksi edullinen ja matalan kynnyksen versio", osio 6): A1–A3 sivuilla on; B1–D3:lle ehdotus luvussa 4.

## 2. Turvallisuus

Perusta: opettajan päätös B 463 kohta 4: **kaikki kokeet ovat turvallisia ja toteutettavissa tavallisessa luokassa; ei vaarallisia olosuhteita (tyhjiö, kryogeeninen, korkea lämpötila ym.)**. Ahjon turvallisuusaiheet pysyvät "valmisteilla", kunnes koulun vastuuhenkilöt hyväksyvät ne (`fysiikkalabra/CLAUDE.md`); tämä opas ei sano mitään laitteen turvallisesta käytöstä, jota ei ole luettu sen valmistajan ohjeista tai koulun vastuuhenkilöiltä. Alla vain se, mikä kurssisivuilla jo on, ja ne kohdat, joissa vastuuhenkilön lupa tarvitaan.

| Aihe | Mitä sivut jo sanovat / mitä opas ehdottaa | Päättäjä |
|---|---|---|
| Lämmin vesi (A1) | Vain haalea vesi, enintään 50 °C, ei kiehuvaa; kupit tarjottimella; roiskeet heti pois; johdot ja anturilaatikot pois vedestä | sivu valmis (PR #1503) |
| Sähkö | Enintään 5 V, vain USB tai paristot, ei koskaan verkkovirtaa (L7); A2 ja A3 toistavat | sivut valmiit |
| Juottaminen | Kurssilla ei juoteta (L5, L6, L12 "no soldering"). Opas ei ehdota juottamista yhdellekään projektille | – |
| Lämmitys ja kuumat työkalut | Ei juottokolvia, liimapyssyä eikä kuumailmapuhallinta (L12); A3: lamppu pois paperin ja kankaan luota, kuumaan polttimoon ei kosketa, LED-lamppu on viileämpi | sivut/lessonit valmiit |
| Paristot ja akut | Sivuilla vain paristot ja USB. Litium- ja LiPo-akkuja ei ole sivuilla eikä niitä ehdoteta; jos joku ryhmä haluaisi käyttää, päätös kuuluu koulun vastuuhenkilöille | koulun vastuuhenkilö |
| 3D-tulostin | Kuumat osat, liikkuvat osat, tulostuksen ilmanvaihto ja jätteet: ohjeet **vain** valmistajan käyttöohjeesta ja koulun vastuuhenkilöiltä. Opiskelijat eivät käytä tulostinta ilman opettajan lupaa ja valvontaa (L7: "agree with your teacher"). Opas ei kirjoita tulostimelle käyttösääntöjä | koulun vastuuhenkilö + opettaja |
| Raspberry Pi | Pi saa virtansa oikeasta virtalähteestä, jonka opettaja antaa; opiskelijat eivät käsittele verkkovirtaa | opettaja |
| Vernier-anturit | Pidä anturit ja liitäntälaite kuivana, ellei anturin oma ohje sano muuta (vain A1 on kosteuden vieressä); käytä anturia sen datalehden rajoissa (esim. lämpötila-alue) | opettaja |
| Lamppu, pimennetty huone (A3) | Älä katso suoraan kirkkaaseen lamppuun tai Aurinkoon; pidä kulkutie vapaana | sivu valmis |
| Askartelutyökalut | Vain työkalut, jotka opettaja on näyttänyt; leikkaa alustalla, kehosta poispäin (L7) | sivut valmiit |
| Drone-aiheet | Vain simulaatiossa; maarobotit ovat turvallisia; lentoa ei ohjelmoida eikä kamerakopteria ohjata (Ahjon rajaus, `fysiikkalabra/CLAUDE.md`) | pysyvä rajaus |

**Löydös (98.18:n tarkistukseen):** yksikään projektikortti ei vaadi vaarallisia olosuhteita. Lähimpänä rajaa ovat A1 (lämmin vesi, jo ≤ 50 °C), A2 (suljettu laatikko voi kuumeta auringossa yli 50 °C; sivu käskee pitää paristot ja kortin laatikon ulkopuolella) ja 3D-tulostus (kuuma suutin; koulun ohje ratkaisee).

## 3. Aikataulu, rakennusaika ja opettajan valmistelu

Rakennus ja testi mahtuvat kolmeen oppituntiin (75 min vahvistettu): L7 (rakennus, 75 min), L8 (testi, 75 min) ja L9 (data); suunnittelu on L6. Ennen L7:ää projekti pitää olla valittu ja välineet paikalla.
Vain A1:lle sivu antaa luvut: yksi kierros 10 min jäähtymistä + noin 3 min täyttöä = noin 13 min; kolme ainetta + paljas kuppi × kolme toistoa = 12 ajoa; neljällä kupilla yhtä aikaa 3 kierrosta, noin 39 min, plus kuppien lämpötilan tasaantuminen kierrosten välillä. Tämä mahtuu yhteen testitunnin 75 minuutista, kun kupit on rakennettu etukäteen.
Muiden projektien rakennus- ja testiaikoja sivuilla ei ole. Alla on **dokumentin laatijan arvio kortin ja A1–A3-sivujen rakenteesta, ei mittaus eikä vahvistettu aika**; merkittävät kohdat tulee tarkistaa kun B–D-sivut kirjoitetaan.

| Projekti | Rakennus (arvio) | Testi/data | Opettajan valmistelu |
|---|---|---|---|
| A1 | Kevyt: 5 kuppia, kääre, teippi, kansiin reiät (sivu: "ask your teacher to make it") | 12 ajoa ≈ 39 min (sivu) | Kupit, kannet reikineen, eristeaineiden leikkaus, lämpömittarit/anturit, haalea vesi |
| A2 | Keskiraskas: anturit + ohjelma + laatikko; **MVP vain kirjaa**, sääntö lisätään datan jälkeen (sivu) | Päivän mittaus (sivu: koko päivä tai niin pitkään kuin voi); L8 ei riitä, ajo jää tuntien ulkopuolelle | micro:bit-ohjelman pohja (L5 build A), paristot/USB, ikkunalauta; ilman korttia paperilokilomake |
| A3 | Kevyt–keskiraskas: kenno + vastus + jännitteen luku + kulmatuki | Kulmasarja kahdesti, lyhyt | Kenno, vastukset, volttimittari tai jännitteen luku; pimennys; (3D-tulostettu kulmatuki valinnainen, tulostusaika ennen tuntia) |
| B1 | Riippuu anturin tyypistä (kortti; ei sivua) | Mittaus rakennuksessa/mäellä: aikaa liikkua | Anturin ohjelmapohja ja testaus ennen tuntia; kirjausohjelma |
| B2 | Ei rakennusta | Datan haku ja analyysi | Dataportaalin linkit (tarkistettava sivun kirjoituksessa), tietokoneet, verkkoyhteys |
| B3 | Kevyt: kehys pahvista/tikuista | Kuormitustesti, punnukset | Materiaalierä, punnukset ja vaaka; (tulostetut osat etukäteen) |
| C1 | **Tuntematon**: riippuu alustan tyypistä ja ohjelmoinnista | Esteradan teko ja toistot | Alustan ohjelmapohja ja testaus ennen tuntia; varana simulaatio tai pahvimalli |
| C2 | Ei rakennusta | Simulaatio ja reittivertailu | Ruudukko/ohjelmapohja |
| C3 | **Tuntematon**: alusta ja linjan seuranta | Rata ja toistot | Alustan ohjelmapohja ja testaus ennen tuntia; varana simulaatio tai malli |
| D1–D3 | Ei rakennusta | Datasarja, vertailu, laskenta | Annettu data tai A/B-lokit; taulukko- tai Python-pohja; D2:ssa käyttöliittymäluonnos |

Opettajan valmistelun yhteinen osa: ryhmäjako ja projektien jako (jos ryhmät valitsevat samoja projekteja, välineet loppuvat; katso luku 5), laitteiden testaus ennen tuntia, ohjelmapohjat valmiiksi (micro:bitille L5 build A ja B).

## 4. Varasuunnitelma, jos laitetta ei ole ("ilman laitteita")

Periaate (osio 6): yhden laitteen puute ei pysäytä ryhmää; jokaisesta projektista on matalan kynnyksen versio, ja kallista tai vaikeasti saatavaa laitetta ei tehdä edellytykseksi. Alla ehdotukset; **jokainen on ehdotus, ei vielä hyväksytty sisältö**.

| Projekti | Jos laite puuttuu | Mitä oppilas silti tekee | Säilyykö mitattava suure ja parannus? |
|---|---|---|---|
| A1 | Ei puutu: toimii lämpömittarilla ja ajastimella | – | Kyllä |
| A2 | Ei korttia: lämpömittari + paperilokilomake 30 min välein (sivun aloittelijaversio) | Kirjaa päivän lämpötilan ja laskee alueen sisällä olevat lukemat | Kyllä; sääntöä ei rakenneta vaan kuvataan paperilla |
| A3 | Ei kennoa/mittaria: laskennallinen versio $P \propto \cos\theta$ taulukkolaskennalla ja julkaistulla aurinkodatalla (sivun Mars-osa) | Kulmasarjan laskenta ja kuvaaja | Osin: mittausta ei ole, parannus tehdään mallissa |
| B1 | Anturi ei sovellu tai on varattu: analysoidaan annettu tai julkaistu ilmanpaine–korkeus-datasarja; tai lasketaan odotettu muutos kerroksittain | Kuvaaja, mittaustarkkuuden pohdinta ("kuinka pieni muutos havaitaan") | Osin |
| B2 | Ei puutu | – | Kyllä |
| B3 | Ei 3D-tulostinta: pahvi/tikku/teippi-kehys; ei voima-anturia: punnuksilla | Rakennus, testaus rikkoutumiseen asti sopivalla kuormalla | Kyllä (suure on massa tai kuorma ennen taipumista) |
| C1 | Alusta ei sovellu (anturit/ohjelmointi) tai on varattu: **simulaatio** tai pahvirover, jota liikutetaan käsin ja jonka "päätökset" kirjataan sääntötaulukkoon | Suunnittelee havaintosäännön, vertaa toistoja | Osin: mittaus on simulaation/päätösten, ei fyysinen ajo |
| C2 | Ei puutu (simulaatio) | – | Kyllä |
| C3 | Alusta ei sovellu tai on varattu: simulaatio tai käsin ajettu "vaunu", reitti ja kuorman pysyvyys ajastetaan | Reittivalinta, toistot | Osin |
| D1–D3 | Ei puutu | – | Kyllä |

**Yhteinen sääntö:** kortin tutkimuskysymys säilyy, ja tulos pysyy vertailukelpoisena toisen tiimin kanssa vain, jos vertailtavat tiimit käyttävät samaa mittaustapaa; muuten tulosvertailu rajataan (esim. vertaillaan suunnittelusääntöä, ei nopeutta).

## 5. Noin 30 opiskelijaa: ryhmät ja laitemäärä

Opettajan vastaus (B 467): **laitemäärät eivät ole rajoite, välineitä on riittävästi.** Tarkkoja määriä, ryhmämäärää tai malleja ei ole annettu, eikä niitä arvata; auditoinnin 6–10 ryhmää on oletus, ei tieto. Alla minimilaite per ryhmä näyttää, mitä yksi ryhmä tarvitsee, mutta määrä ei rajoita projektien valintaa. Laite, jonka mallia ei tiedetä (ilmanpaineanturi, robottialustan anturit), pysyy kysymyksenä.

| Projekti | Minimilaite per ryhmä (sivuista tai kortista) | Lukumäärä jos kaikki valitsevat tämän |
|---|---|---|
| A1 | Sivu: yksi lämpömittari tai anturi jokaista kuppia kohti; "fewer: move them in the same order" (siis vähintään 1 per ryhmä) | 1–5 per ryhmä |
| A2 | 1 micro:bit + lämpö- ja valoanturi tai paperilomake | 1 per ryhmä |
| A3 | 1 kenno, 1 vastus, 1 mittari/lukija, 1 lamppu, 1 kulmatuki | 1 per ryhmä |
| B1 | 1 ilmanpaineanturi (Ahjossa on; tyyppi opettajalta) | 1 per ryhmä |
| B2, C2, D1–D3 | Tietokone | 1 per ryhmä tai 1 per pari |
| B3 | Ei laitetta; materiaali | – |
| C1, C3 | 1 robottialusta (tyyppi ei tiedossa) | 1 per ryhmä |

Varmuuden vuoksi (osio 6): jos jokin laite joskus loppuu kesken, käytä vuorottelua (osa ryhmistä mittaa L8:n alussa, osa lopussa, muut tekevät data-analyysiä) ja luvun 4 varaversiota, jotta yksi laite ei pysäytä ryhmää.
Ryhmäkoko on kurssin sivuilla "team"; yksittäisiä rooleja (mission lead jne.) on jo kortteissa, joten kolmen–viiden hengen ryhmä sopii kaikkiin projekteihin, mutta tämä on luku sivuilta, ei vahvistettu ryhmäjako.

## 6. Mitkä projektit tarvitsevat vielä vahvistuksen

Vahvistetut: micro:bit, Raspberry Pi, Vernier-anturit, 3D-tulostin + tavalliset luokkahuonevälineet.

- **Täysin tehtävissä jo nyt (mitään ei puutu):** A1, B2, C2, D1, D2, D3 (tavalliset välineet ja tietokone; A1 myös lämpömittarilla).
- **Tehtävissä, mutta yksi osa on vahvistamaton:** A2 (tuuletin; LED korvaa, paperiaineisto toimii), A3 (kenno ja mittari; laskennallinen versio toimii).
- **Tehtävissä robottialustalla (B 467: alusta on olemassa, tyyppi ei tiedossa):** C1 (rover, esteiden väistö) ja C3 (linjaa seuraava vaunu). Oletus, ei tieto: alusta liikkuu ja on ohjelmoitavissa; esteen tunnistus (C1) ja linjan seuranta (C3) vaativat anturit, joiden olemassaolo on kysymys. Jos anturia ei ole, projekti tehdään yksinkertaisemmalla mittauksella (esim. ajoaika ja toistettavuus) tai luvun 4 varaversiolla.
- **B1 (ilmanpaine) on tehtävissä Ahjon ilmanpaineanturilla (B 468: anturi on, tyyppiä ei kerrottu; mallia ei oleteta).** Tarvitsee: anturin tyyppi ja miten se luetaan (micro:bitillä, Pi:llä vai Vernierillä); opettaja vahvistaa. Vaihtoehto: julkaistu ilmanpaine–korkeus-datasarja (luku 4).
- **B3**: voima-anturi voi olla Vernier-anturi; punnukset riittävät, jos ei.
- Kohdat ovat tilannekuva, ei kieltoja: kun opettaja vahvistaa lisälaitteita, kohdat päivitetään. Mitään tästä ei saa kirjoittaa projektisivuille lupauksena.

## 7. Kysymykset opettajalle

(Lyhyt lista. Vastatut poistettu B 467:n jälkeen: laitemäärät ja ryhmät eivät rajoita, robottialusta on olemassa, oppitunti on 75 min.)

1. **micro:bit:** versio (V1/V2) ja onko anturi- tai liitäntäkortteja? Onko Arduinoa (blueprint hyväksyi "micro:bit tai Arduino", vain micro:bit on vahvistettu)?
2. **Raspberry Pi:** malli (esim. 4 vai 5), näytöt, näppäimistöt, virtalähteet?
3. **Vernier:** mitkä anturimallit ja mikä liitäntälaite? Erityisesti lämpötila, ilmanpaine tai korkeus, jännite ja voima.
4. **Ilmanpaineanturi (B1):** mikä tyyppi ja miten se luetaan (micro:bit, Pi vai Vernier)?
5. **Robottialusta (C1, C3):** mikä tyyppi, miten ohjelmoidaan, ja onko siinä tai sen kanssa etäisyysanturi (C1) ja linjasensori (C3)? Jos ei, riittääkö yksinkertaisempi mittaus tai simulaatio?
6. **A2 ja A3:** onko aurinkokenno, vastuksia, volttimittari ja tuuletin, vai riittääkö laskennallinen A3 ja LED A2:ssa?
7. **Turvallisuus ja 3D-tulostin:** kuka saa käyttää ja valvoa tulostinta, ja onko koulun vastuuhenkilöiden lupa jo olemassa sen käytölle oppitunnilla? Pitääkö akkujen ja Pi:n käytölle odottaa vastuuhenkilöiden hyväksyntää, ennen kuin projektisivut mainitsevat niitä?
8. **Esivalmistelu:** tekeekö opettaja tai Ahjon henkilökunta etukäteen kannet, tulosteet ja ohjelmapohjat? Onko rakennus- ja mittausaikaa oppituntien ulkopuolella (esim. A2:n päivän mittaus)?
