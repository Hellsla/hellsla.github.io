# FY8: simulaatioiden luenta (työjono 111.4)

Lukija: haara `claude/sim-luku-4`, 2026-12-25. Vain raportti: koodia, tekstejä ja kuvia ei muutettu.
Luettu tila: `claude/korjauslista-fy7`, `-fy8` ja `-selain` yhdistettynä paikallisesti (ilman ristiriitoja) ja rakennettuna `build.py --all`:lla. Rivinumerot ovat tästä tilasta, polut kansiosta `fysiikkalabra/`.

## P0-viat ensin

Yksikään simulaation laskema lukema ei ollut väärä. Molemmat P0-viat ovat vääriä lukuja teksteissä.

| Luku | Vika | Lasku |
|---|---|---|
| fy8-5 | Ennusteen 1 palautteet: ulkopuolella 82, osuudet 90,1–91,8 % | Ajettu: k = 920, 901, 909, 903, joten ulkopuolella 1000 − 920 = 80 ja osuudet 90,1–92,0 %. **Syntyi haarassa `claude/korjauslista-selain`**, joka tarkensi rajan R (0,1404 → 0,1408 nm); tekstit pitää korjata samalla |
| fy8-14 | ”suurillakin N:n arvoilla noin kolmasosa janoista” | Ajettu: N = 500, 1000, 2000: 28,4; 28,4; 27,7 %, eli runsas neljäsosa. 32 % on vain N = 200:n arvo |

## Satunnaisuus

fy8-9:ssä elinaika arvotaan eksponenttijakaumasta, τ = −(T½ : ln 2)·ln u, joten hajoamistodennäköisyys välillä Δt on tarkasti 1 − e^(−λΔt) eikä riipu aika-askeleesta tai animaation nopeudesta. Arvonnat ovat siemennettyjä (fy8-5, 8-9, 8-11, 8-12, 8-14), joten tekstien esimerkkiluvut toistuvat.

## Mallin tulos ja kokeellinen todiste

Arvot nimetään mallin arvoiksi. Poikkeus on fy8-6, jossa simuloituja kynnysjännitteitä sanotaan mitatuiksi (P2).

## Miten luettiin

Luvut fy8-1–8 ja fy8-9–16 luki kumpikin oma lukuagentti (koodi, tekstit, omat laskut, ajot, kuvat). Tämän raportin kokoaja toisti itse molemmat P0-viat ja tarkisti P1-viat ajamalla, kuvasta tai koodista; myös ehdotusten mallivastausten simulaatioluvut ajettiin uudelleen. Pelkästään lukuagentin varassa ovat fy8-13:n välähdysten laskenta, fy8-11:n fissiopaikkojen laskelma (koodi luettu, lukuja ei toistettu) sekä virheettömiksi merkityt kohdat ja ”Tarkistettu”-kappaleiden luvut. Englannin- ja helpotetun suomen tekstit katsottiin vain P0-vikojen ja fy8-6:n kohdalta. fy8-10:n atomimassoja ei voitu verrata AME2020-tiedostoon.

## Vikojen määrät

P0 2 · P1 10 · P2 4 · epävarmoja taulukoissa 1. Ehdotukset eivät ole mukana määrissä.

| Luku | P0 | P1 | P2 | Epävarma | Ehdotus |
|---|---|---|---|---|---|
| fy8-1 | – | – | 2 | – | on |
| fy8-2 | – | 1 | – | – | – |
| fy8-3 | – | 2 | – | – | – |
| fy8-4 | – | – | – | – | – |
| fy8-5 | 1 | – | – | – | – |
| fy8-6 | – | – | 1 | – | – |
| fy8-7 | – | – | – | 1 | on |
| fy8-8 | – | 2 | – | – | – |
| fy8-9 | – | – | – | – | on |
| fy8-10 | – | – | – | – | – |
| fy8-11 | – | 1 | – | – | – |
| fy8-12 | – | – | – | – | on |
| fy8-13 | – | 2 | – | – | – |
| fy8-14 | 1 | 2 | – | – | – |
| fy8-15 | – | – | – | – | – |
| fy8-16 | – | – | 1 | – | – |

Toisto: `run.py <id> '<askeleet>'` tarkoittaa lukijan ajuria, joka avaa rakennetun luvun sivun (1280 px, ellei toisin mainita), asettaa
säätimet kutsulla `simAdapter.set({...})` ja lukee `window.simState`:n ja lukemarivin samasta kuvasta; samat asetukset voi antaa selaimen konsolissa.
Ajuria ei ole viety repoon.

## Simulaatiot

### fy8-1 Valosähköinen ilmiö ja fotoni
**Tarkistettu:** Malli E = hc/λ, E_k,max = E − W, I = I_sat(1 − eU/E_k,max), I_sat = 20 nA · intensiteetti. Oma / simulaatio: Na 405 nm 50 % 3,0617 eV ja 0,7017 eV / 3,06172 ja 0,70172; Zn 200 nm, 100 %, U = 1 V: 1,860 eV ja 9,247 nA / 1,85998 ja 9,24722; Na 650 nm 1,908 eV, ei irtoa / 1,90769, n = 0. Kokeiden luvut ajettu: n = 8 ja 16 (20 %, 40 %), 0,70 eV; 300, 400, 500, 520, 530 nm → 1,77; 0,74; 0,12; 0,02 eV; ei irtoa. Raja-aallonpituus 525,4 nm. Kaikki täsmäävät teksteihin. Kuvat (oletus, Zn 200 nm, 390 px): pylväät, lukemat ja elektronit samassa tilassa; jarrutusjännitteen merkit + levyllä ja − kerääjällä oikein. Tekstit puhuvat mallin arvoista.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Jarrutusjännite, virta ja pysäytysjännite ovat simulaatiossa, mutta mikään koe ei käytä niitä: U on lukittu arvoon 0 V kaikissa kolmessa kokeessa (content/fi/FY8/fy8-1/inquiry.json:119–125, 171–177, 224–230) | P2 | Valinnainen tehtävä, ks. ehdotus | Teoria käsittelee pysäytysjännitteen (lesson.md:185–190) | `test_inquiry.py` | opettajan päätös |
| Mallilaatikko (inquiry.json:109) ei kerro, että keräävän levyn oma irrotustyö (kosketuspotentiaali) jätetään pois. Todellisessa putkessa mitattu pysäytysjännite on (hf − W_kerääjä)/e, ei (hf − W_katodi)/e | P2 | Yksi virke mallilaatikkoon: ”Metallien välinen kosketuspotentiaali jätetään huomiotta.” | Mallin pätevyysraja; lukiokäsittelyssä tavallinen yksinkertaistus, ei virhe | – | opettajan päätös |

**Inventaario:** ohjaimet: λ 200–700 nm, intensiteetti 0–100 %, U 0–4 V, metalli, nopeus (0,5/1/2) · lukemat f, E, W, E_k,max, n, I, U_s · kuvaaja: energiapylväät E (eV) 0–7 · vienti: Kopioi taulukko; `export` ei · mallilaatikko on (puuttuu kosketuspotentiaali) · testit 46 väitettä; ei testata virtaa eikä jarrutusjännitteen vaikutusta
**Ehdotus (P2), valinnainen avoin tehtävä ”Pysäytysjännite virran kuvaajasta”:** Natriumlevyä valaistaan 405 nm:n valolla. Älä käytä pysäytysjännitteen lukemaa ennen c-kohtaa. a) Kirjaa virta jarrutusjännitteillä $0\,\text{V}$, $0{,}20\,\text{V}$, $0{,}40\,\text{V}$ ja $0{,}60\,\text{V}$, kun intensiteetti on $50\,\%$. Piirrä kuvaaja $(U, I)$ ja määritä jännite, jolla virta loppuu. b) Toista intensiteetillä $100\,\%$. Mikä muuttuu, mikä ei? c) Vertaa tulosta fotonin energiaan $3{,}06\,\text{eV}$ ja irrotustyöhön $2{,}36\,\text{eV}$. d) Miksi mallin kuvaaja on suora, ja voiko sen perusteella päätellä, että todellisenkin valokennon kuvaaja on suora?
*Mallivastaus:* a) Virrat ovat $10{,}0\,\text{nA}$, $7{,}1\,\text{nA}$, $4{,}3\,\text{nA}$ ja $1{,}4\,\text{nA}$. Sovitetun suoran kulmakerroin on $-14{,}3\,\tfrac{\text{nA}}{\text{V}}$, ja suora leikkaa jänniteakselin kohdassa $U_\text{s} \approx 0{,}70\,\text{V}$. b) Virrat ovat $20{,}0\,\text{nA}$, $14{,}3\,\text{nA}$, $8{,}6\,\text{nA}$ ja $2{,}9\,\text{nA}$, kulmakerroin $-28{,}5\,\tfrac{\text{nA}}{\text{V}}$ ja leikkauskohta edelleen $0{,}70\,\text{V}$. Kaksinkertainen fotonimäärä kaksinkertaistaa virran, mutta nopeimpien elektronien energia ei muutu. c) $eU_\text{s} = 0{,}70\,\text{eV}$ ja $hf - W = 3{,}06\,\text{eV} - 2{,}36\,\text{eV} = 0{,}70\,\text{eV}$, joten arvot ovat samat. d) Mallissa elektronien liike-energiat on oletettu tasaisesti jakautuneiksi nollasta suurimpaan arvoon, joten virta pienenee tasaisesti. Suoruus on siis mallin oletus eikä kokeellinen tulos. Todellisessa kennossa energiat jakautuvat toisin, ja kuvaaja on kaareva.

### fy8-2 Spektrit paljastavat atomin energiatasot
**Tarkistettu:** E_n = −13,6 eV/n², λ = hc/ΔE. Oma / simulaatio: 3→2 1,8889 eV, 656,5 nm / 1,88889 ja 656,469; 1→6 absorptio 13,222 eV, 93,78 nm / 13,2222 ja 93,7813; 6→4 0,4722 eV, 2626 nm / 0,472222 ja 2625,88. Kokeen 1 arvot 656, 486, 434, 410 nm (välit 170, 52, 24) ja kokeen 2 arvot 122, 103, 97, 95, 94 nm täsmäävät teksteihin. Kuvat: nuolen suunta (emissio alas, absorptio ylös), elektronin taso, spektrin merkki ja lukemat samat; yli 900 nm nuoli reunassa kuten calc kertoo. Johtopäätös sanoo suoraan, että tasot olivat annettua aineistoa.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Kokeen 2 viisi absorptioviivaa piirtyvät leveällä näytöllä kahtena palkkina: asteikko 520 px / 820 nm = 0,634 px/nm, viivan leveys 4 px (assets/sims/fy8/fy8-2/sim.js:200). Viivat 93,8; 95,0; 97,3; 102,6 nm ovat 0,8; 1,4 ja 3,4 px:n päässä toisistaan, joten ne sulautuvat; vain 121,6 nm erottuu. Toisto: `run.py fy8-2 '[{"set":{"tila":"absorptio","na":"1","ny":"2"}},{"set":{"ny":"3"}},{"set":{"ny":"4"}},{"set":{"ny":"5"}},{"set":{"ny":"6"},"shot":"b"}]'` | P1 | Kapeampi viiva UV-alueelle ei riitä (0,8 px): suurennettu UV-osa (90–130 nm, kuten fy8-3) tai virke howto-tekstiin, että lähekkäiset UV-viivat yhtyvät kuvassa | Howto lupaa viivan jokaisesta siirtymästä; opiskelija näkee kaksi viittä vastaan | kuvatesti: erillisten viivojen määrä | opettajan päätös |

**Inventaario:** ohjaimet: tila, ylempi ja alempi taso, nopeus (0,5/1/2), Tyhjennä spektri · lukemat E_y, E_a, ΔE, λ ja alue · kuvaaja: tasokaavio E (eV), spektri λ 80–900 nm · vienti: Kopioi taulukko; `export` ei · mallilaatikko on · testit 42 väitettä; ei testata viivojen erottuvuutta

### fy8-3 Vetyatomin energiatasot ja Bohrin malli
**Tarkistettu:** Emissio, resonanssiabsorptio (±0,03 eV, tasot n ≤ 30) ja ionisaatio E_k = hf + E_a. Oma / simulaatio: 3→2 656,5 nm / 656,469; 14,00 eV perustilasta E_k = 0,40 eV / 0,4; 5,00 eV tilasta n = 2 E_k = 1,60 eV / 1,6; 11,00 eV menee läpi. Kokeiden 1–3 luvut (hf 1,889; 2,550; 2,856; 3,022 eV; 656,5–410,3 nm; 121,6 ja 102,6 nm; 10,20 → n = 2, 12,10 → n = 3) täsmäävät. Mallilaatikon väli 13,20–13,55 eV laskettu: jokainen 0,05 eV:n askel osuu tasoon. Kuvat: elektroni, nuoli ja kaavio samassa tilassa.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Howto (content/fi/FY8/fy8-3/inquiry.json:152) sanoo ”Oranssi kolmio näyttää nykyisen fotonin paikan”, mutta kolmio puuttuu, kun λ on osien 90–130, 380–750 ja 1000–1900 nm ulkopuolella (sim.js:21 ja 235). Näin on 153:lla fotonin energian 281 liukuarvosta, myös kokeen 3 arvolla 14,00 eV (88,6 nm). Toisto: `run.py fy8-3 '[{"set":{"mode":"abs","na":2,"Ef":5},"shot":"e5"}]'` (248,0 nm, ei kolmiota) | P1 | Howtoon ”, jos se osuu johonkin osaan”, tai nuoli lähimmän osan reunaan | Teksti lupaa enemmän kuin kuva näyttää | simState: kolmion x tai null | – |
| Kun kaksi tasoa on toleranssissa, valitaan alempi eikä lähin (sim.js:63). Perustilasta 13,55 eV → lukema n = 14 (13,5306 eV, ero 0,019), lähin on n = 16 (13,5469 eV, ero 0,003); 13,45 eV → n = 9 (ero 0,018), lähin n = 10 (ero 0,014) | P1 | Valitse pienin \|E_m − E_a − hf\| | Tarkin osuma on perustellumpi; ei vaikuta minkään kokeen arvoihin | 13,55 eV → nEnd 16 | – |

**Inventaario:** ohjaimet: Siirtymä/Lähetä fotoni, tilanne, n_y, n_a, hf, nopeus (0,5/1/2), Tyhjennä spektri · lukemat tasot, hf, λ, tulos · kuvaaja: tasokaavio E (eV) katkaistulla akselilla, kolmiosainen spektri · vienti: Kopioi taulukko; `export` ei · mallilaatikko on · testit 34 väitettä; ei testata kolmiota eikä lähimmän tason valintaa

### fy8-4 Valo ja elektroni aaltoina ja hiukkasina
**Tarkistettu:** Jakauma cos²(πx/2 mm)·sinc²(πx/10 mm) välillä ±12 mm, 480 väliä. Oma integraali / simulaation odotusarvo laskentavälille: yksi rako x₀ = 1,0 mm 4,267 % / 4,26721; kaksi rakoa 1,0 mm 0,275 % / 0,270982 (välijako 0,05 mm); 0 mm 8,533 % / 8,53708; 10 mm 0,001 % / 0,00109. Kokeet ajettu: 43 ja 3 fotonia, 3 ja 43 elektronia tuhannesta, kuten teksteissä. 20 000 osumalla 4,35 %, 0,24 % ja 8,79 %, eli odotetun hajonnan sisällä. Kuvat: osumat, pylväät, katkoviiva ja laskentakaista kohdakkain; reitin mittaus poistaa raidat. Comptonin taulukko laskettu (λ_C = 2,426 pm): 0,0718; 0,0735; 0,0752; 0,0760 nm täsmäävät.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Ei vikoja | – | – | – | – | – |

**Inventaario:** ohjaimet: Käynnistä/Tauko, +1000 osumaa, Tyhjennä, hiukkaset, raot, reitin mittaus, x₀, nopeus (0,5/1/**4**; useimmissa simulaatioissa nopea = 2, sama 4 myös fy4-11 ja fy6-12) · lukemat N, n, n : N · kuvaaja: osumia, x (mm) −12…12 · vienti: Kopioi taulukko; `export` ei · mallilaatikko on (ei sano suoraan, että fotoneilla ja elektroneilla on sama kaava, vaan että mittakaava on sama) · testit 22 väitettä; ei testata histogrammin muotoa

### fy8-5 Aaltomekaaninen atomimalli ja orbitaalit
**Tarkistettu:** Tiheydet 1s, 2s, 2p_z ja vakiotiheysraja. Oma / simulaatio: 1s 90 % 0,1408 nm / 0,140793; 1s 50 % 0,0707 / 0,0707538; 2s 90 % 0,4831 nm, rako 0,0961–0,1177 / 0,483109, 0,0960732–0,117737; 2p 90 % 0,4829 / 0,482898; 2p 50 % 0,3083 / 0,308328. Yleisimmät etäisyydet 0,05; 0,27; 0,23 nm (teoria 0,053; 0,277; 0,212). Kuvat: raja, pisteet ja histogrammi samassa tilassa. Kokeen 2 luvut täsmäävät, kokeen 1 palautteessa on vika.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Ennusteen 1 palautteet eivät enää vastaa simulaatiota. Teksti: ”ensimmäisessä 1000 mittauksen sarjassa rajan ulkopuolelle osui 82” ja osuus ”90,1–91,8 %” (content/fi/FY8/fy8-5/inquiry.json:58, 62, 67; samat rivit en ja fi-easy). Simulaatio: k = 920, ulkona **80**, osuus **92,0 %**; sarjat 1–4: 92,0; 90,1; 90,9; 90,3 %. Toisto: `run.py fy8-5 '[{"set":{"N":"1000"}},{"click":"Uusi"},{"click":"Uusi"},{"click":"Uusi"}]'` | P0 (väärä luku) | 82 → 80 ja 91,8 → 92,0 kolmessa palautteessa ja kolmella kielellä; myös lessons/FY8/fy8-5/lesson-answers.py:78 (918, 901, 908, 903 → 920, 901, 909, 903) | Syy on selainhaaran säderistikon korjaus (R 0,1404 → 0,1408 nm). Oma toteutus arvonnasta: vanha ristikko antaa 918/82, uusi 920/80. Raja on nyt oikea, tekstit jäivät vanhoiksi. Kymmenen mittauksen luvut 8, 9, 9, 10 pätevät yhä | tests/sims/fy8-5.json: N = 1000, siemen 1 → k = 920 | korjattava ennen selainhaaran yhdistämistä tai sen mukana |

**Inventaario:** ohjaimet: Uusi mittaussarja, tila, mittauksia, kynnys 50–95 %; ei nopeutta (staattinen kuva) · lukemat N, k, N − k, osuus, yleisin r, R · kuvaaja: osumia, r (nm) 0–0,8 · vienti: Kopioi taulukko; `export` ei · mallilaatikko on · testit 26 väitettä; ei testata palautteessa mainittuja 1000 mittauksen lukuja

### fy8-6 LEDin valo ja Planckin vakion mittaaminen
**Tarkistettu:** I = (s/R)·ln(1 + e^((U−U_k)/s)). Oma / simulaatio: 630 nm 2,00 V 6,73 mA / 6,72873; 2,40 V 28,89 / 28,8889; 3,50 V 90,0 / 90,0 (varoitus näkyy); 525 nm 2,20 V 0,109 / 0,108585. Kokeen 1 (17,8; 13,9; 11,1; 0,11; 0; 0 mA) ja kokeen 2 kaikki luvut täsmäävät. Aineiston sovitus itse: m = 4,0539e-15 V/Hz, b = −0,0500 V, h = 6,494e-34 J s (−1,99 %), kuten ratkaisussa. Origoon pakotettuna h = 6,36e-34, joten väite kulmakertoimen vääristymisestä pitää. Kuvat: kytkentä (A sarjassa, V rinnan, diodi myötäsuuntaan), mittarit, kuvaaja ja lukemat samat.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| ”Etsi virhe” kutsuu simuloitua aineistoa mitatuksi: ”Tämän luvun aineistossa mitattu kynnysjännite …” ja ”tässä mitatut kynnysjännitteet …” (content/fi/FY8/fy8-6/inquiry.json:306, 310). Saman luvun aineistotehtävän lähdemerkintä sanoo: ”simulaation mallin kynnysjännitteet, eivät oikean mittauksen tuloksia” | P2 | 306: ”Tämän luvun aineistossa mallin kynnysjännite on …”; 310: ”tässä kynnysjännitteet eivät ole …” | Simuloitu ja mitattu aineisto pidetään erillään. Luku noin 0,1 V pitää (erot 0,06–0,12 V) | – | opettajan päätös; sama sanamuoto en-tiedostossa riveillä 306 ja 310 ja fi-easy-tiedostossa rivillä 310 |

**Inventaario:** ohjaimet: LED, U 0–3,50 V, Tyhjennä kuvaaja; ei nopeutta (staattinen) · lukemat U, I, λ, varoitus yli 30 mA · kuvaaja: I (mA) 0–30, U (V) 0–3,5 · vienti: Kopioi taulukko; `export` ei · mallilaatikko on · testit 30 väitettä; ei testata aineistotehtävän sovitusta simulaatiosta

### fy8-7 Laser ja kvanttirakenteet
**Tarkistettu:** Tasapainomalli. Oma / simulaatio: kolme tasoa 0,5 W N₂ = 33,33 % / 33,3333; 5,0 W 55 % ja 170 mW / 55,0 ja 170; kaksi tasoa 5,0 W 5/11 = 45,45 % / 45,4545; ilman peilejä 5,0 W 83,33 % / 83,3333, P = 0. Kynnys 0,55/0,45 = 1,222 W, ja säteen teho on kynnyksellä jatkuva (0 mW). Kokeiden 1–3 luvut (12,5; 35; 80; 125 mW; 33,3; 40,0; 45,5 %) täsmäävät. Kuvat: palkit, kuvaaja, säde ja lukemat samassa tilassa. Kvanttipisteiden energiat 2,58 ja 2,00 eV oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Kaksitasoisessa aineessa pumppausvalo on piirretty vihreänä ja emittoitu fotoni punaisena (sim.js:139–148, värit eivät riipu tasojen määrästä). Ennusteen 2 mukaan pumppausfotonin energia on täsmälleen tasojen erotus, jolloin pumppaus- ja emissiofotonin väri on sama. Toisto: `run.py fy8-7 '[{"set":{"levels":"2","P":5},"wait":1500,"shot":"two"}]'` | P1 (epävarma: kuva ja teksti ovat todetusti ristiriidassa, mutta väri voi olla tarkoitettu pelkäksi tunnukseksi) | Kaksitasoisessa tilassa pumppausnuolet ja lamppu punaisiksi, tai virke howtoon: ”Pumppauslampun vihreä on tunnusväri.” | Sama väri on juuri syy siihen, että pumppausvalo myös stimuloi | kuvapari | opettajan päätös |

**Inventaario:** ohjaimet: Tauko/Jatka, laseraine, peilit, P_p 0–5,0 W, nopeus (0,5/1/2) · lukemat N₂, N₁, inversio, P_ulos · kuvaaja: P_ulos (mW) 0–200, P_p (W) 0–5 · vienti: Kopioi taulukko; `export` ei · mallilaatikko on (ei kerro, mihin loppuosa pumppaustehosta menee) · testit 30 väitettä; ei testata animaation värejä
**Ehdotus (P2), mallin rajat ”Mihin pumppausteho menee?”:** Kolmitasoinen laser, peilit paikallaan. a) Laske hyötysuhde $\tfrac{P_\text{ulos}}{P_\text{p}}$ pumppaustehoilla $1{,}5\,\text{W}$, $2{,}0\,\text{W}$, $3{,}0\,\text{W}$ ja $5{,}0\,\text{W}$. b) Miksi hyötysuhde kasvaa pumppaustehon mukana? Kuinka suureksi se voi mallissa tulla? c) Mihin muu energia menee todellisessa laserissa, ja mitä tästä mallista puuttuu?
*Mallivastaus:* a) Säteen tehot ovat $12{,}5\,\text{mW}$, $35\,\text{mW}$, $80\,\text{mW}$ ja $170\,\text{mW}$, joten hyötysuhteet ovat $0{,}83\,\%$, $1{,}8\,\%$, $2{,}7\,\%$ ja $3{,}4\,\%$. b) Kynnykseen asti, noin $1{,}22\,\text{W}$, sädettä ei synny lainkaan. Kynnyksen jälkeen jokainen lisäwatti kasvattaa säteen tehoa $45\,\text{mW}$. Kynnykseen kuluva osuus pienenee, kun pumppausteho kasvaa, joten hyötysuhde lähestyy arvoa $\tfrac{45\,\text{mW}}{1\,\text{W}} = 4{,}5\,\%$ mutta ei ylitä sitä. c) Energia säilyy, joten $5{,}0\,\text{W}$:n pumppauksessa loput $4{,}83\,\text{W}$ menee muualle: osa lampun valosta ei absorboidu, siirtymässä $E_3 \to E_2$ energiaa muuttuu aineen sisäenergiaksi, spontaani emissio lähettää fotoneja joka suuntaan, ja valoa häviää myös peileissä ja aineessa. Malli ei laske näitä osuuksia eikä aineen lämpenemistä. Todellinen laserkide lämpenee ja sitä pitää jäähdyttää. Hyötysuhteen luvut kuvaavat mallin valittuja vakioita eivätkä mitattua laseria.

### fy8-8 Atomiydin ja radioaktiivinen hajoaminen
**Tarkistettu:** Aineisto, ei laskentaa. Uraani-238:n sarjan kaikki 15 ydintä ja 14 hajoamista ajettu ja tarkistettu omasta tiedosta (ei verkosta): 8 alfaa ja 6 beetaa, Z ja A säilyvät joka yhtälössä (238 = 206 + 8·4; 92 = 82 + 16 − 6). Vaiheet 0, 4 ja 14: N = 146, 140, 124 / simulaatio samat. Pysyvien ruutujen paikat oikein. Karttanuolten suunnat oikein (alfa kaksi alas ja kaksi vasemmalle, beeta yksi ylös ja yksi vasemmalle). Koboltti-60: 1173,2 + 1332,5 = 2505,7 keV, rekyyli 0,028 keV; Tc-99m 8,826 pm oikein.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Leveällä näytöllä lähtevä hiukkanen katoaa kuvan oikeasta reunasta ennen animaation puoliväliä (sim.js:138: ydin x = 527, kuvan leveys 600, loppupaikka x ≈ 641). U-238:n alfahiukkanen alkaa leikkautua kohdassa t = 0,42, ja sen keskikohta on ulkona kohdassa t = 0,51; näkyvä aika normaalinopeudella on noin 0,4–0,6 s 1,6 sekunnista. Toisto: `run.py fy8-8 '[{"click":"Hajoa","wait":600,"shot":"t2"},{"set":{"k":0}},{"click":"Hajoa","wait":850,"shot":"t3"}]'`. 390 px:n kuvassa hiukkanen näkyy (keskellä oleva ydin) | P1 | Leveässä asettelussa hiukkaset ylös ja alas (kulma noin −90° ja +90°, tarkista ytimen merkintä) tai lyhyempi matka | Howto: ”oikealla ydin lähettää hiukkasen”; hiukkanen on kuvan tärkein tapahtuma | hiukkasen x + säde < 600 koko animaation ajan | kuvapari opettajalle |
| Ytimen ja hiukkasten värejä ei selitetä: punainen = protoni, harmaa = neutroni, sininen = elektroni, valkoinen rengas = antineutriino (howto ja model inquiry.json:115–116, selite lang/fi.json fy8-8 `selite`) | P1 | Howtoon: ”Punaiset pallot ovat protoneja ja harmaat neutroneja. Beeta miinus -hajoamisessa sininen piste on elektroni ja valkoinen antineutriino.” | Kuvassa ei ole nimiöitä, ja johtopäätös pyytää selittämään, mitä ytimestä lähtee | – | teksti opettajalle, kolme kieltä |

**Inventaario:** ohjaimet: Hajoa, vaihe k 0–14, nopeus (0,5/1/2), Alusta · lukemat nuklidi, Z, N, A, seuraava hajoamistapa, edellinen yhtälö · kuvaaja: nuklidikartta N (122–147), Z (81–93) · vienti: Kopioi taulukko; `export` ei · mallilaatikko on · testit 42 väitettä; ei testata hiukkasten näkyvyyttä

### fy8-9 Hajoamislaki ja puoliintumisaika
**Tarkistettu:** Ytimen elinaika arvotaan kaavalla τ = −(T½/ln 2)·ln u, joten hajoamistodennäköisyys välillä Δt on tarkasti 1 − e^(−λΔt) eikä riipu animaation askeleesta tai nopeudesta; siemen 1000·sarja + 42. Oma toteutus / simulaatio: 1600 ydintä, T½ 20 s, sarja 1, t = 0, 20, 40, 60 s: 1600, 792, 399, 208 / samat; T½ 10 s, sarja 3, t = 120 s: 0 / 0 (odotus 0,39); T½ 40 s, sarja 5, t = 120 s: 196 / 196 (odotus 200). 1600 ytimen kaikki viisi sarjaa hetkillä 5–120 s poikkeavat odotuksesta enintään 1,7σ. Kokeet 1–3: 792, 399, 208; 7, 12, 13, 7, 10 (0,35–0,65); 792, 800, 783, 815, 805 (0,489–0,509): kaikki tekstien luvut täsmäävät. Protaktiniumsovitus itse laskettuna: A = 376,57, C = 0,010127 1/s, B = 5,54, T½ = 68,4 s (teksti 68,4 s). Kuvat (60 s; 20 ydintä kesken ajon, 12 kiekkoa = N 12): kuva, kuvaaja ja lukemat samassa tilassa. Aineisto on merkitty simuloiduksi.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Ei vikoja | – | – | – | – | – |

**Inventaario:** ohjaimet Käynnistä/Tauko, Ytimiä alussa, T½, Aika, Arvonta, Nopeus · lukemat t, t : T½, N, N₀ − N, N : N₀ · kuvaaja N(t), t 0–120 s, N 0–N₀ · vienti Kopioi taulukko, `export` ei · mallilaatikko on · testit 23 väitettä; ei testata sarjaa 4 (20 ydintä), sarjoja 2 ja 5 (1600 ydintä) eikä arvonnan tilastollista oikeellisuutta

**Ehdotus (P2):** Perustelu: simulaatio on ainoa, jossa näytteen kokoa ja arvontaa voi muuttaa erikseen, ja kokeet 2–3 vertaavat vain kahta ääripäätä.
*Avoin tehtävä.* Kuinka suuri näytteen on oltava, jotta yhden puoliintumisajan jälkeen jäljellä oleva osuus poikkeaa puolesta korkeintaan muutaman prosenttiyksikön? Suunnittele tutkimus simulaatiolla: päätä, mitä muutat, mitä pidät vakiona ja kuinka monta arvontaa teet. Kokoa mallin arvot taulukkoon ja perustele vastauksesi. Kerro myös, mitä viisi arvontaa ei riitä osoittamaan.
*Mallivastaus.* Muutan ytimien määrää $N_0$ ja pidän vakiona puoliintumisajan $20\,\text{s}$ ja ajan $t = 20\,\text{s}$. Kullakin määrällä käyn läpi kaikki viisi sarjaa.

| $N_0$ | $N$ sarjoissa 1–5 | osuus $N : N_0$ | suurin poikkeama puolesta |
|---|---|---|---|
| $20$ | $7$, $12$, $13$, $7$, $10$ | $0{,}35$–$0{,}65$ | $0{,}15$ |
| $100$ | $49$, $51$, $51$, $48$, $54$ | $0{,}48$–$0{,}54$ | $0{,}04$ |
| $400$ | $198$, $211$, $200$, $203$, $192$ | $0{,}480$–$0{,}528$ | $0{,}028$ |
| $1600$ | $792$, $800$, $783$, $815$, $805$ | $0{,}489$–$0{,}509$ | $0{,}011$ |

Vaihtelu pienenee, kun ytimiä on enemmän. Näissä arvonnoissa $400$ ydintä riitti siihen, että poikkeama oli alle $3$ prosenttiyksikköä, ja $1600$ ytimellä se oli noin yhden prosenttiyksikön. Kahdellakymmenellä ytimellä poikkeama oli jopa $15$ prosenttiyksikköä, joten niin pienestä näytteestä puoliintumisaikaa ei voi määrittää luotettavasti. Viisi arvontaa on vähän: kuudes voisi poiketa enemmän, joten tulos kertoo vaihtelun suuruusluokan eikä tarkkaa rajaa. Luvut ovat mallin arvoja eivätkä mittauksia.

### fy8-10 Massavaje ja ytimen sidosenergia
**Tarkistettu:** Δm = Z·m_H + N·m_n − m, E_B = Δm·931,5 MeV; laskin kaikki 32 ydintä itse sekä mallin vakioilla että CODATA-tarkkuudella (931,494 MeV): E_B/A eroaa enintään 0,0001 MeV. Oma / simulaatio: He-4 0,030377 u, 28,30 MeV, 7,074 MeV / samat; H-2 0,002388 u, 2,224, 1,112 / samat; U-238 1,934203 u, 1801,7, 7,570 / samat. Suurin arvo Ni-62 8,795, sitten Fe-56 8,790. Kokeiden, ennusteiden ja mallivastauksen kaikki luvut täsmäävät (Li-7 5,607; C-12 7,680; O-16 7,976; Ag-107 8,554; Pb-208 7,868). Kuvat H-2 ja U-238: vaaka kallistuu raskaampien erillisten nukleonien puolelle (enintään 7,5°, teksti kertoo liioittelusta), pisteet oikeilla paikoilla. Po-210: Q = 5,408 MeV täsmää. Atomimassoja ei voitu verrata AME2020-tiedostoon (verkkoesto), vain muistinvaraisesti.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Ei vikoja | – | – | – | – | Epävarma: Zr-90 (89,904698 u) ja Th-232 (232,038056 u) voivat poiketa AME2020:stä 1–2 µu; vaikutus E_B/A:han alle 0,00003 MeV, ei näy lukemissa |

**Inventaario:** ohjaimet Näytä kaikki ytimet / Näytä vain tutkitut, Ydin (32), Tyhjennä kuvaaja · lukemat Z, N, A, massat, Δm, E_B, E_B/A · kuvaaja E_B/A (0–10 MeV) massaluvun (0–250) funktiona · vienti Kopioi taulukko, `export` ei · mallilaatikko on · testit 22 väitettä; ei testata Li-7, C-12, O-16, Ag-107 eikä Pb-208 (kokeiden arvoja)

### fy8-11 Fissio, fuusio ja ydinvoima
**Tarkistettu:** P_f = (1,2 − 0,008s)/2,5, 2 tai 3 neutronia, k = 1,2 − 0,008s; siemen 1000·(sarja + 2) + 7. Oma toteutus / simulaatio (sarja 1): s = 0 %, g = 20: 39 387 / 39 387 (N₀k^g 38 338); s = 25 %: 934 / 934; s = 50 %: 7 / 7; s = 100 %, g = 20: 0 / 0; s = 0 %, g = 30: 245 176 / 245 176; s = 20 %, g = 10, 20, 30: 1437, 1987, 3264 / samat, malli 3243. Kun k = 1, hajonnaksi tulee √(1000·20·1,6) ≈ 180, joten 934 on tavallinen arvo. Tekstien luvut (176 sukupolvea, 173 MeV, 1,77·10²⁰ 1/s, 1,5 mg) täsmäävät. Kuvaajan asteikko riittää myös arvolle 245 176; kuva, kuvaaja ja lukemat ovat samassa sukupolvessa.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy8/fy8-11/sim.js:136–150`: fissiovälähdykset syntyvät satunnaisiin kohtiin, enimmäkseen veteen eivätkä polttoainesauvoihin, ja "säätösauvaan" katoava neutroni katoaa yleensä muualla kuin sauvan kohdalla. Toisto: s = 30 %, Nopeus hidas, Käynnistä, tauko noin 2,2 s:n kohdalla. Laskettu sukupolven 0 piirretyistä 160 neutronista: ks. rivi "Laskelma" alla | P1 (lievä) | Siirrä fission loppupiste lähimpään polttoainesauvaan ja absorption loppupiste sisällä olevaan säätösauvaan | Kuva antaa käsityksen, että vesi halkeaa; howto lupaa, että neutroni "katoaa säätösauvaan". Mallilaatikko tosin sanoo, ettei malli kuvaa todellisia ratoja, eikä mikään lukema ole väärä | Tarkista, että jokainen fate 1 päättyy polttoainesauvan x-alueelle ja fate 2 sauvan alueelle syvyydelle s | Opettajan päätös, riittääkö mallilaatikon maininta |

**Laskelma** (sukupolvi 0, sarja 1, 160 piirrettyä neutronia, kanvas 600 × 400, välähdyksen keskipiste): s = 30 %: fissioita 60, joista polttoainesauvan kohdalla 17; säätösauvaan katoavia 19, joista sauvan kohdalla 2; s = 100 %: fissioita 29, joista polttoainesauvan kohdalla 8; säätösauvaan katoavia 48, joista sauvan kohdalla 8.

**Inventaario:** ohjaimet Käynnistä/Tauko, Säätösauvat s, Sukupolvi g, Arvonta (3), Nopeus · lukemat k, N₀k^g, g, N, F, N_g : N_{g−1} · kuvaaja N(g), g 0–30, N-asteikko vaihtuu (2000–4 000 000) · vienti Kopioi taulukko, `export` ei · mallilaatikko on (viivästyneet neutronit mainittu puuttuviksi) · testit 19 väitettä; ei testata F:ää, suhdetta N_g : N_{g−1}, s = 100 %:a eikä kuvaajan asteikkoa

### fy8-12 Ionisoiva säteily ja elimistö
**Tarkistettu:** T: alfa 0, beeta e^(−6,6x) kantamaan 1,1 g/cm² asti, gamma (1/2)^(d/d½); 6000 jaksoa, p = 0,1·T ja 4/6000. Vakiot itse: μ/ρ(2,28 MeV) ≈ 17/2,28^1,14 = 6,6 cm²/g, kantama 0,53·2,28 − 0,106 = 1,10 g/cm² = 4,1 mm Al; 662 keV: Pb 5,5 mm, Al 34 mm. Oma toteutus / simulaatio (1. mittaus): gamma ilman estettä 590 / 590 (odotus 604); gamma, Pb 20 mm 57 / 57 (odotus 52,2); alfa, paperi 5 / 5; beeta, paperi 550 / 550; gamma, paperi 577 / 577; Al 5 mm: alfa 9, beeta 4, gamma 535 / samat; Pb 5, 10, 15 mm: 332, 175, 89 / samat. Nettoluvut 586, 328, 171 ja suhde 0,29 täsmäävät. Tilastollisesti järkeviä (viisi toistoa asetusta kohti Poisson-rajoissa). Kuvat (Pb 20 mm, alfa + paperi): laskuri, lukema ja aika samat; alfat pysähtyvät paperiin. Esiliina 5,57 % täsmää.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| Ei vikoja | – | – | – | – | – |

**Inventaario:** ohjaimet Mittaa, Lähde, Este, Levyjä n, Nopeus (ei Taukoa eikä aikaliukua; mittaus kestää 10 s) · lukemat lähde, este ja d, t, N kertyvä, valmis N · kuvaaja ei · vienti Kopioi taulukko, `export` ei · mallilaatikko on (kuollut aika, ilma, jarrutussäteily mainittu) · testit 26 väitettä; ei testata Pb 15 mm (89) eikä alfaa alumiinin takana (9), jotka molemmat ovat teksteissä

**Ehdotus (P2):** Perustelu: ainoa FY8:n simulaatio, jossa saman mittauksen toisto antaa eri tuloksen, mutta mikään tehtävä ei käytä toistoa.
*Avoin tehtävä.* Määritä simulaatiolla alumiinin puoliintumispaksuus gammasäteilylle. Levyjä on enintään $20$ eli $20\,\text{mm}$, mikä ei riitä puolittamaan säteilyä. Suunnittele, mitä mittaat ja montako kertaa, laske tulos ja arvioi, kuinka luotettava se on.
*Mallivastaus.* Valitsen gammalähteen ja alumiinin ja mittaan kolme kertaa ilman levyjä ja kolme kertaa $20\,\text{mm}$:n takana. Vähennän jokaisesta tuloksesta taustan, $4$ pulssia.

| Mittaus | $d = 0$ | $d = 20\,\text{mm}$ | $d_{1/2}$ tästä parista |
|---|---|---|---|
| 1 | $590$ | $405$ | $36{,}5\,\text{mm}$ |
| 2 | $587$ | $387$ | $33{,}0\,\text{mm}$ |
| 3 | $619$ | $403$ | $32{,}0\,\text{mm}$ |

Nettokeskiarvot ovat $594{,}7$ ja $394{,}3$ pulssia. Yhtälöstä $I = I_0 \left(\tfrac{1}{2}\right)^{d/d_{1/2}}$ saadaan $d_{1/2} = d\,\dfrac{\ln 2}{\ln(I_0/I)} = 20\,\text{mm} \cdot \dfrac{0{,}693}{\ln(594{,}7 : 394{,}3)} = 34\,\text{mm}$. Yksittäisistä pareista tulos vaihtelee välillä $32$–$37\,\text{mm}$, koska pulssit syntyvät satunnaisesti: $400$ pulssin mittauksessa tavallinen vaihtelu on noin $\sqrt{400} = 20$ pulssia eli $5\,\%$. Siksi yksi mittaus ei riitä ja tulos kannattaa ilmoittaa noin $34\,\text{mm}$:nä parin millimetrin epävarmuudella. Mallilaatikon mukaan malliin on ohjelmoitu arvo $34\,\text{mm}$, joten tehtävä testaa mittausmenetelmän eikä alumiinin ominaisuutta. Luvut ovat mallin arvoja.
(Toisto: mittaukset tehdään peräkkäin muuttamatta välillä muita säätimiä; säätimen siirto aloittaa sarjan alusta.)

### fy8-13 Säteilyannos ja säteilyturvallisuus Suomessa
**Tarkistettu:** Ḣ = 40·(1/r²)·(1/2)^(d/6 mm), H = Ḣt/60. Oma / simulaatio: r = 1 m, d = 0: 40,0 / 40,0; r = 4 m, 60 min: 2,50 µSv/h ja 2,50 µSv / samat; r = 1 m, d = 30 mm, 60 min: 1,25 ja 1,25 / samat; r = 3 m, d = 12 mm, 15 min: 1,111 ja 0,278 / 1,11 ja 0,278. Kokeiden arvot (40,0; 10,0; 4,44; 2,50 ja 40,0; 20,0; 10,0; 5,00; 1,25) täsmäävät. Tehtävät: 12,5 µSv ja väärien vastausten luvut 37,5, 25, 50, 750 täsmäävät; 4 + 0,8 + 1,1 = 5,9 mSv.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `assets/sims/fy8/fy8-13/sim.js:141–154`: ikkunan välähdykset harvenevat etäisyyden mukaan paljon hitaammin kuin annosnopeus. Ajettu (Nopeus nopea, d = 0, 5 s, kaksi kierrosta; välähdykset laskettu `flashes.push`-kutsuista): r = 1, 2, 4 m: 88/81, 33/35, 18/16 välähdystä sekunnissa eli 1 : 0,40 : 0,20. Lukema 40,0 : 10,0 : 2,50 = 1 : 0,25 : 0,063. Oma lasku: osuus 2·atan(11/(120r − 36))/0,9 = 0,289; 0,120; 0,055 | P1 | Lisää mallilaatikkoon esimerkiksi: "Kuva on kaksiulotteinen, joten mittariin osuvien fotonien määrä vähenee kuvassa hitaammin kuin todellisuudessa." Tai arvo osumat suhteessa 1/r² | Kuva on taso, jossa osumat vähenevät noin kuin 1/r, mutta calc-laatikko selittää neliölain juuri ikkunaan osuvien fotonien osuudella. Välähdyksiä laskeva opiskelija saa kaksinkertaisella etäisyydellä 0,40 eikä 0,25. Mallilaatikko sanoo, että fotonit vain havainnollistavat; lukemat ovat oikein | Välähdysten suhde r = 1 ja 2 m noin 4, jos osumat korjataan | Teksti opettajalle |
| `sim.js:134`: kun r = 4,0 m, Suurenna-painike peittää annosnopeuden yksikön lopun ("µSv/h", h peittyy). Toisto: r = 4, leveys 1280. Mitattu kanvaksen yksiköissä: teksti x 494–598, y 10–25; painike x 572–612, y −25–15. Leveydellä 390 ei päällekkäin | P1 (lievä) | Rajaa tekstin oikea reuna noin arvoon 565 tai laske teksti noin 8 yksikköä | r = 4,0 m on kokeen 1 pakollinen mittauspiste; arvo näkyy silti lukemarivillä | Nimiöiden ja `.sim-expand`-painikkeen päällekkäisyys, r = 4, 1280 px (nykyinen testi vertaa vain nimiöitä keskenään) | – |

**Epävarma:** r = 1,0 m ja d = 30 mm: mittarin ikkuna on piirretty lyijylevyn reunan päälle (levy päättyy kohtaan x = 161, ikkunan vasen reuna on 153). Ikkuna on kuvassa noin 0,2 m lähempänä lähdettä kuin asteikolta luettava r, joka mitataan telineeseen. Ei vaikuta lukemiin.
**Inventaario:** ohjaimet Käynnistä aika/Tauko, Etäisyys, Lyijyä, Oleskeluaika, Nopeus · lukemat r, d, läpäisy-%, Ḣ, t, H · kuvaaja ei (asteikko r 0–4 m) · vienti Kopioi taulukko, `export` ei · mallilaatikko on; puuttuu kuvan kaksiulotteisuus · testit 24 väitettä; ei testata kuvan fotoneja

### fy8-14 Säteily lääketieteessä ja teknologiassa
**Tarkistettu:** Tasainen merkkiaine ellipsissä, kasvain 25 % (σ 0,8 cm), 41 × 41 pisteen takaisinprojektio. Oma toteutus / simulaatio: N = 10: (6, −1), 4,12 cm, 30 % / samat; N = 20: 1,0 cm, 20 % / samat; N = 50: 1,0 cm, 30 % / samat; N = 200: 0 cm, 32 % / samat; N = 2000: 0 cm, 27,7 % / 0 cm, 28 %; kaksi kasvainta, N = 2000: (−7, −2), 44,2 % / sama; ei kasvainta, N = 200: (−5, 1) / sama. 200 muuta arvontaa: kirkkain kohta enintään 1 cm:n päässä 38 %:ssa (N = 20), 74 %:ssa (50) ja 97 %:ssa (200), joten "kymmeniä" ja maininta sattumasta pitävät. Pitoisuuden "monikymmenkertainen" = noin 30 (1 cm:n säteellä). Röntgentaulukko, 772 MBq, 1,24·10²⁰ Hz ja lyijyn 3,9 mm / 0,26 mm täsmäävät.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `content/fi/FY8/fy8-14/inquiry.json:88, 96, 191`: "Suurillakin N:n arvoilla kasvaimen kautta kulki vain noin kolmasosa janoista". Simulaatio: N = 500: 28,4 %, 1000: 28,4 %, 1500: 27,7 %, 2000: 27,7 % (lukema 28 %). Oma odotusarvo 60 000 janasta: 26,8 % | P0 (lievä, väärä luku) | "…kulki vain runsas neljäsosa janoista ($N = 2000$: $28\,\%$)"; N = 200:n arvo $32\,\%$ jää ennalleen | Suurilla N:n arvoilla osuus lähestyy noin 27 %:a, ei 33 %:a; 32 % on N = 200:n satunnaisvaihtelua. Päätelmä (vain osa janoista) ei muutu | Uusi väite: N = 2000, osuus 27,7 (N = 1000: 28,4 on jo testissä) | en ja fi-easy: samat rivit 88, 96 ja 191, sama virhe |
| `assets/sims/fy8/fy8-14/sim.js:255–259`: kuvan akseleilta puuttuvat asteikkomerkit kohdista 0 ja 15; vain −15:n merkki piirtyy kummallakin akselilla. Toisto: mikä tahansa tila, esim. N = 200 | P1 | Siirrä `p.stroke(...INKC); p.strokeWeight(1.5);` silmukan sisään | `lab()` kutsuu `p.noStroke()`, joten ensimmäisen kierroksen jälkeen viivat eivät piirry | Pikselitesti kohdista (IX + 20,5·IC, IY + G·IC + 3) ja (IX + 35,5·IC, sama) | – |
| `sim.js:119` ja `lang/fi.json:2813, 2828`: kun Ilmaisu = yksittäiset fotonit, liukusäätimen teksti on yhä "Koinsidensseja N = 200", mutta lukema "Havaittuja fotoneja N = 200" | P1 (lievä) | Vaihda säätimen teksti tilan mukaan, esim. "Havaittuja fotoneja $N$" | Yksittäisten fotonien tilassa ei ole koinsidensseja, joten sama N saa kaksi ristiriitaista nimeä | Säätimen teksti, kun ilmaisu = 0 | Uusi kieliavain kolmeen kieleen, teksti opettajalle |

**Inventaario:** ohjaimet Käynnistä keruu/Tauko, Koinsidensseja N, Potilas, Ilmaisu, Nopeus · lukemat N, kirkkain kohta (x, y), etäisyys kasvaimesta, osuus janoista · kuva x, y −20…20 cm (ei kuvaajaa) · vienti Kopioi taulukko, `export` ei · mallilaatikko on (vaimeneminen, sironta, satunnaiset koinsidenssit, positronin matka) · testit 21 väitettä; ei testata osuutta N = 2000:lla, asteikkomerkkejä eikä säätimen tekstiä yksittäisten fotonien tilassa

### fy8-15 Standardimalli
Ei simulaatiota: `meta.json` "sim": false, eikä luvun teksteissä (inquiry.json, lesson.md, exit-ticket.json, kalvot.json, exercises/) mainita simulaatiota.

### fy8-16 Maailmankaikkeuden kehitys
**Tarkistettu:** v = 70d + oma liike, z = v/c, λ = 656,3(1 + z), 1/H₀. Oma / simulaatio: galaksi 1: v 1800, z 0,00600, Δλ 3,94 nm, λ 660,2 nm / samat; galaksi 8: 19 030, 0,06348, 41,66, 698,0 / samat; 1/H₀ = 24,4; 14,0; 9,8 ·10⁹ a, kun H₀ = 40, 70, 100 / samat. Kaikki kahdeksan galaksia laskettu ja ajettu. Sovitus origon kautta 69,83 (teksti 69,8); suoran 70 yläpuolella galaksit 1, 3, 5, 7 ja alapuolella 2, 4, 6, 8, kuten teksti sanoo. Ajan 1/H₀ ja tehtävien luvut (256,9 Mpc, 242,4, 13,6 mrd a) täsmäävät. Kuvat (1280 ja 390 px): spektrin Hα kohdassa 698 nm, piste (275; 19,0) ja lukemat samat; aalto kulkee galaksista Linnunrataan ja venyy matkalla.

| Havainto (tiedosto:rivi, toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|
| `content/fi/FY8/fy8-16/inquiry.json:204`: johtopäätöksen mallivastaus sanoo "kaikki galaksit olisivat olleet samassa paikassa ajan 1/H₀ … sitten". Ennusteen 2 palaute samassa luvussa: "Alkuräjähdys ei ollut räjähdys yhdessä pisteessä, vaan avaruus alkoi laajeta kaikkialla." | P2 | "…kaikkien galaksien väliset etäisyydet olisivat olleet lähes nolla ajan $\tfrac{1}{H_0} \approx 14$ miljardia vuotta sitten" | Sanamuoto tukee juuri sitä keskipistekäsitystä, jonka ennuste 2 korjaa. Laskettu aika on oikein | Ei tarvita (teksti) | Teksti opettajalle |

**Inventaario:** ohjaimet Galaksi (8), Suoran kulmakerroin H₀, Nopeus, Tyhjennä kuvaaja · lukemat d, λ₀, λ, Δλ, z, v, H₀, 1/H₀ · kuvaaja v (0–21·10³ km/s) etäisyyden d (0–300 Mpc) funktiona · vienti Kopioi taulukko, `export` ei · mallilaatikko on (keksityt galaksit, pieni z, liioiteltu venymä) · testit 28 väitettä; ei testata galakseja 2, 5, 6 ja 7

## Kysymykset opettajalle

1. fy8-11: siirretäänkö fissiot kuvassa polttoainesauvoihin, vai riittääkö mallilaatikon maininta, ettei malli kuvaa todellisia ratoja?
2. fy8-13: lisätäänkö mallilaatikkoon lause kuvan kaksiulotteisuudesta, vai korjataanko fotonien osumat neliölain mukaisiksi?
3. fy8-2: suurennetaanko UV-osa, jotta kokeen 2 viisi viivaa erottuvat, vai riittääkö lause käyttöohjeeseen?
4. fy8-7: onko pumppausvalon vihreä pelkkä tunnusväri myös kaksitasoisessa aineessa?
5. Otetaanko tehtäväehdotukset käyttöön: fy8-1, fy8-7, fy8-9, fy8-12?
