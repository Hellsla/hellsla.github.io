# FY6: korjauslistan ja ulkoisen arvion käsittely (työjono 110.6)

Kohdat FY6-01…FY6-29, ulkoisen arvion FY6-osan varmat virheet, yhteenvedon fy6-1, fy6-14 ja fy6-16, LOPS-06 sekä YO, KOE ja QA-03…05. Taulukot on koottu ryhmittäin; kohdan tila on myös `docs/AUDIT_PROGRESS.md`:ssä.

## Muutokset

### fy6-1, fy6-2

| kohta | NYT | UUSI (fi sanasta sanaan) | laskettu / luettu |
|---|---|---|---|
| FY6-01 | "I virta, Q poikkileikkauksen läpi kulkenut varaus"; ei keskivirtaa | "Q poikkileikkauksen läpi ajassa t kulkenut varaus"; "Jos virta vaihtelee, $I = \tfrac{Q}{t}$ antaa ajan $t$ keskivirran."; tiivistelmä "vaihtelevalla virralla kaava antaa keskivirran" | luettu |
| FY6-01 (en) | - | "If the current varies, I = Q/t gives the average current over the time t."; "for a varying current the formula gives the average current" | luettu |
| FY6-01 (selko) | - | "Jos virta vaihtelee, I = Q/t antaa ajan t keskivirran."; "Jos virta vaihtelee, kaava antaa keskivirran." | luettu |
| FY6-02 | "Aine, jossa varaukset eivät pääse liikkumaan, on eriste" (myös pysähdy, tiivistelmä, exit ticket, kalvo) | "...eivät pääse liikkumaan vapaasti paikasta toiseen, on eriste ... Jokaisen molekyylin varaukset voivat kuitenkin siirtyä hieman: molekyyli polarisoituu." (yhtenäinen fy6-10:n kanssa); muissa "eivät pääse liikkumaan vapaasti" | luettu |
| FY6-02 (en) | "not able to move" | "not able to move freely from place to place ... The charges of each molecule can, however, shift slightly: the molecule becomes polarised." | luettu |
| FY6-02 (selko) | sama kuin fi | "Jokaisen molekyylin varaukset voivat kuitenkin siirtyä vähän. Silloin sanotaan, että molekyyli polarisoituu." | luettu |
| FY6-03 | "jännitemittari pysäyttää virran" (tiivistelmä, ennusteen 2 palautteet, kriteeri) | "jännitemittari pienentää virran lähes nollaan" | luettu |
| FY6-03 (en, selko) | "stops the current" / "pysäyttää" | "reduces the current to almost zero" / "pienentää virran lähes nollaan" | luettu |
| FY6-04 | "Väärin kytkettynä virtamittari tekee oikosulun" | "Väärin kytkettynä pieniresistanssinen virtamittari voi aiheuttaa käytännössä oikosulun, ja jännitemittari pienentää virran lähes nollaan." Turvallisuusvaroitus ennallaan | luettu |
| FY6-04 (en) | "an ammeter makes a short circuit" | "Wrongly connected, a low-resistance ammeter can in practice cause a short circuit, and a voltmeter reduces the current to almost zero." | luettu |
| FY6-04 (selko) | - | "Väärin kytkettynä virtamittari, jonka resistanssi on pieni, voi aiheuttaa käytännössä oikosulun. Väärin kytketty jännitemittari pienentää virran lähes nollaan." | luettu |
| arvio fy6-1 / yhteenveto 19 (check-2) | "5400 C : 3600 s = 1,5 Ah" | "5400 C = 5400 As eli 5400 As : 3600 s/h = 1,5 Ah" (3 kieltä) | laskettu |
| arvio 1-23 (L3-05) | 0,019 mm/s·3600 s ≈ 69 mm; t = 5,2065·10^4 s = 14,46 h | 0,0192 mm/s·3600 s ≈ 69 mm; t ≈ 5,21·10^4 s ≈ 14,5 h; vastaus 14 h ennallaan (3 kieltä) | laskettu |
| vakavin 10 (1-10) | "Kerroin 6,2 on yli 3" | "Suuruusluokan raja on noin 3 (tarkemmin √10 ≈ 3,2; luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). Kerroin 6,2 on rajaa suurempi..." vaihtoehdot ja avain ennallaan (3 kieltä) | laskettu |
| vakavin 3 (teoria, pysähdy, kalvo) | lamppu sammuu, koska virta kulkee mittarin kautta | teoriaan "Jos piirissä on vain paristo ja lamppu, lampun jännite putoaa siksi, ettei todellinen paristo pysty pitämään jännitettään näin suurella virralla."; pysähdy/kalvo "...ja lampun jännite putoaa lähes nollaan" (3 kieltä, selkossa ei kalvoja) | päätelty |
| vakavin 3 (2-21 = L3-03) | "Lamppu sammui, koska sen läpi ei enää kulkenut virtaa." | "Näin suurella virralla paristo ei pystynyt pitämään jännitettään, joten lampun jännite putosi ja lamppu sammui, kunnes mittarin sulake paloi."; itsearviointi ja exercises.json-mallivastaus samoin (3 kieltä) | päätelty |
| vakavin 9 (teoria + esim. 1) | suht. virherajat 2 % ja 0,67 % (pyöristetyistä) | "Virheraja pyöristetään vasta lopputulokseen: suhteellinen virheraja sekä virherajojen suhde ja summa lasketaan pyöristämättömistä virherajoista."; esim. 1 "1,8 % ja 0,63 %"; kalvon muistiinpano samoin; lesson-answers.py:stä ex-*-r pois (3 kieltä) | laskettu |
| vakavin 9 (kentät L2-03, L3-02) | - | uusi mistakes-palaute arvoille 3,75 ja 0,16: "Pyöristit virherajat ennen jatkolaskua. Laske suhde/summa pyöristämättömistä virherajoista ja pyöristä vasta lopputulos." Vastaus ja toleranssi ennallaan (3 kieltä) | laskettu |
| arvio 2-13 (L2-05) | "29 mV ... 209 mV" | "30 mV ja 0,2 V (laskimen arvot 29,25 mV ja 209 mV)" (3 kieltä) | laskettu |
| arvio 2-23 (L3-05) | "neljää merkitsevää numeroa"; "sääntöstä" | "viittä"; "säännöstä" (en "five"; selko "Viittä", "säännöstä" oli jo oikein) | laskettu (117,71 = 5 numeroa) |
| arvio 2-3 (L1-03) | "eri suuruisten" | "erisuuruisten" (fi, selko) | luettu |

### fy6-3, fy6-4

| kohta | NYT | UUSI (fi sanasta sanaan) | laskettu / luettu |
|---|---|---|---|
| 3-12 (fy6-3-L2-02) ratkaisu | "puolivälissä ruudukon viivojen 0,10 A ja 0,20 A välissä" | "eli ruudukon viivalla, numeroitujen arvojen $0{,}10\,\text{A}$ ja $0{,}20\,\text{A}$ puolivälissä." | figures.py: ruutuväli 0,05 A; 1,0 : 0,15 = 6,7 Ω |
| 3-12 (selkosuomi) | "Se on keskellä ruudukon viivojen ... välissä." | "Siinä on ruudukon viiva. Se on numeroitujen arvojen $0{,}10\,\text{A}$ ja $0{,}20\,\text{A}$ puolivälissä." | luettu |
| 3-12 (en) | "halfway between the grid lines ..." | "on a grid line halfway between the labelled values ..." | luettu |
| 3-19 (L2-09), 3 kieltä | $\Omega\text{m}$, $\Omega\text{m}^2$ | $\Omega\cdot\text{m}$, $\Omega\cdot\text{m}^2$ (palautteen ≈ 1,7 ja ratkaisun MAFY 1,678 ennallaan) | luettu |
| 3-19 perusteluvaihtoehto, fi ja selkosuomi (en oli jo "square metres") | "muunnos metreiksi tehdään ennen laskua" | "muunnos neliömetreiksi tehdään ennen laskua" | luettu |
| fy6-3 L2-06 vastausrivi (näkyi "Kertaa, ...") | "$2{,}0$ kertaa, kaksi merkitsevää numeroa..." | "$2{,}0$. Jännitteellä $5{,}0\,\text{V}$ lampun resistanssi on $2{,}0$-kertainen jännitteeseen $1{,}0\,\text{V}$ verrattuna; kaksi merkitsevää numeroa kuten jännitteissä." | 20,2 : 10,2 = 1,98 |
| sama (selkosuomi) | sama | "$2{,}0$. Jännitteellä $5{,}0\,\text{V}$ lampun resistanssi on $2{,}0$ kertaa niin suuri kuin jännitteellä $1{,}0\,\text{V}$. Merkitseviä numeroita on kaksi kuten jännitteissä." | |
| sama (en) | "$2.0$ times, ..." | "$2.0$. At $5.0\,\text{V}$ the resistance of the lamp is $2.0$ times its resistance at $1.0\,\text{V}$; ..." | |
| fy6-3 L2-08 vastausrivi | "$40{,}0\,\Omega$ on taulukon vastuksen resistanssi, ..." | "$40{,}0\,\Omega$. Arvo on taulukon vastuksen resistanssi; kolme merkitsevää numeroa ..." (selkosuomi "Arvo on taulukon vastuksen resistanssi."; en "This is the resistance of the resistor of the table; ...") | luettu |
| fy6-3 valokuvan alt (fi) | "oranssin keltaisena" | "oranssinkeltaisena" | luettu |
| fy6-3 Koe 3 ja 4 alkutila, 3 kieltä (inquiry.json initial) | L 0.5, A 0.2; L 1, A 0.1 (näkyi "0,5 m", "1 m") | merkkijonot "0.50", "0.20"; "1.00", "0.10" | luettu; TESTAAMATTA selaimessa (test_inquiry/test_sims) |
| 4-2, 4-5, 4-8, 4-12 ratkaisun Kaava, 3 kieltä | "U = RI ⇒ U/R = U/R1 + U/R2" | "I = U/R, I1 = U/R1, I2 = U/R2" ja sitten "U/R = U/R1 + U/R2" (4-5: I = U/R, I1 = U/R1; 4-8: Ix) | johdettu |
| 4-17 ratkaisun Kaava, 3 kieltä | "U = RI ⇒ R = R1R2/(R1+R2); I = U/R" | "I = U/R; R = R1R2/(R1+R2)" | 18 Ω, 500 mA |
| 4-15 (L2-07) | "kuten jännitteissä ja virroissa" | "kaksi merkitsevää numeroa kuten jännitteessä $2{,}0\,\text{V}$ ja virrassa $83\,\text{mA}$" (selkosuomi sama; en "like the voltage $2.0\,\text{V}$ and the current $83\,\text{mA}$"). Ei viitata 60 Ω:n loppunollaan (B 1027) | luettu |
| 4-22 (fi) | "tavoitetta 470 Ω pienempi vastus on vain 100 Ω ja 390 Ω" | "tavoitetta $470\,\Omega$ pienempiä vastuksia ovat vain $100\,\Omega$ ja $390\,\Omega$" (selkosuomi ja en jo kunnossa) | luettu |
| 4-22, 3 kieltä | "suurempi kuin ... = 667 Ω" | "vähintään $\dfrac{1200 \cdot 1500}{2700}\,\Omega \approx 667\,\Omega$" (en "at least") | 666,7 Ω |
| 4-21 (L3-04) tehtävänanto ja datan otsikko | "ohmimittarilla", "ampeerimittarit", "Ampeerimittarien lukemat" | "yleismittarilla", "virtamittarit", "Virtamittarien lukemat" (selkosuomi sama; en "ohmmeter" -> "multimeter", "ammeters" ennallaan) | luettu |
| fy6-4 teorian pysähdy (fi) | "Sarjaankytketyistä vastuksista" | "Sarjaan kytketyistä vastuksista" | luettu |
| FY6-08, 4-13 (L2-05) Periaate | (ei mainintaa lasketun arvon epävarmuudesta) | lisäys: "Vertailu on suuntaa antava: myös lasketussa arvossa on mittausepävarmuutta, eikä saman mittarin lukemien virheitä voi pitää toisistaan riippumattomina." | 1013/1009: 0,4 %; 102,1/101,4: 0,7 % |
| FY6-08 (selkosuomi) | | "Vertailu on vain suuntaa antava. Myös lasketussa arvossa on mittausepävarmuutta. Saman mittarin lukemien virheet eivät myöskään ole toisistaan riippumattomia." | |
| FY6-08 (en) | | "The comparison is only indicative: the calculated value also has a measurement uncertainty, and the errors of readings from the same meter cannot be treated as independent." | |
| FY6-08 Vastaus | "joten mittaus tukee kytkentöjen kaavoja" | "joten mittaus ei ole ristiriidassa kytkentöjen kaavojen kanssa." (en "does not contradict") | |
| FY6-09 Sekakytkentä | "Ratkaisu etenee vaiheittain, sisältä ulospäin:" | "Ratkaisu etenee vaiheittain, sisältä ulospäin: korvataan kerrallaan yksi selvästi sarjaan tai rinnan kytketty osa yhdellä vastuksella (kaikki piirit eivät yksinkertaistu näin). Alla olevassa kytkennässä:" | luettu |
| FY6-09 (selkosuomi) | | "Ratkaisu etenee vaiheittain sisältä ulospäin. Korvaa kerrallaan yksi selvästi sarjaan tai rinnan kytketty osa yhdellä vastuksella. Kaikkia piirejä ei voi yksinkertaistaa näin. Alla olevassa kytkennässä:" | |
| FY6-09 (en) | | "... replace one part that is clearly in series or in parallel with a single resistor at a time (not every circuit can be simplified this way). In the circuit below:" | |
| FY6-09 Tiivistelmä | "ensin rinnakkaiset osat, sitten sarjaan kytketyt" | "Sekakytkennän kokonaisresistanssi lasketaan vaiheittain: korvaa kerrallaan yksi sarjaan tai rinnan kytketty osa yhdellä vastuksella." (selkosuomi ja en vastaavasti) | luettu |
| FY6-09, 4 (L2-08) Periaate | "Sekakytkennässä lasketaan ensin rinnakkainen osa..." | "Kytkennän D sekakytkennässä lasketaan ensin rinnakkainen osa ja sitten sarjaan kytketty vastus." (selkosuomi sama, en vastaava) | 100 + 165 = 265 Ω |
| Arvion kohta 28 (koordinaattorin lisäys): 4-13, 4-14, 4-15, 4-21, 4-22, 3 kieltä | "Kuvaajan lukeminen: Ei kuvaajaa; arvot luetaan ..." / "No graph; ..." | otsikko ja rivi poistettu; 4-15:n jatkovirke ("Jos pisteet piirrettäisiin ...") siirretty Järkevyys-kohdan loppuun. FY6-07:n sanamuotoihin ei koskettu | check_solutions fy6-4: 0 puutetta |

### fy6-5–7

| kohta | NYT | UUSI (fi sanasta sanaan) | laskettu / luettu |
|---|---|---|---|
| fy6-5 varma virhe: yksiköt (teoria + 5 ratkaisua) | "kaikki suureet ovat perusyksiköissä" | "kaikki suureet ovat jo SI-yksiköissä ilman etuliitteitä" | luettu |
| sama (selkosuomi) | sama | "ovat jo SI-yksiköissä ilman etuliitteitä" | luettu |
| sama (en) | "all quantities are in base units" | "all quantities are already in SI units without prefixes" | luettu |
| sama virhe fy6-6 L3-01 (fi, fi-easy, en) | sama | sama kuin yllä | luettu |
| fy6-5-L3-04 ratkaisu (kaikki kielet) | "0,9 W", "0,3 W" | "0,90 W", "0,30 W" | laskettu |
| fy6-5-L1-01 (fi, fi-easy) | indeksit "tulo/lähtö" | "tulevat/lähtevät" (kuten teoriassa; en jo in/out) | luettu |
| fy6-5 Pohdinta (fi) | "Johto on paljas metallia" | "Johto on paljasta metallia" | luettu |
| "Oppilas" fy6-5, fy6-6, fy6-7 tehtävät, ratkaisut, kalvojen muistiinpanot (fi, fi-easy) | oppilas, oppilaan, oppilaat, oppilaiden | opiskelija, opiskelijan, opiskelijat, opiskelijoiden | luettu |
| FY6-11, fy6-5 teoria | "Kun silmukka kierretään, potentiaali palaa..." | "Kun tasavirtapiirin silmukka kierretään, potentiaali palaa..." | luettu |
| FY6-11 (en) | "When a loop is traversed" | "When a loop of a direct-current circuit is traversed" | luettu |
| fy6-6-L3-05 ratkaisu (kaikki kielet) | välilaskuissa 7,97 A, josta tulokset eivät seuraa | laskuissa "7{,}972\,\text{A}" (vastauksen proosassa yhä 7,97 A) | laskettu |
| fy6-6-L2-06 | "kuten virran ja jännitteen mittauksissa" | "kaksi merkitsevää numeroa kuten jännitteissä" (selkosuomi "kuten jännitteet") | laskettu / luettu |
| sama (en) | "like the measurements of the current and the voltage" | "like the voltages" | luettu |
| fy6-6 simulaation käyttöohje (fi, fi-easy) | "jomman kumman" | "jommankumman" | luettu |
| FY6-12, fy6-6 teoria | "Ajassa t komponentissa muuttuva sähköenergia on" | "Kun teho pysyy vakiona, ajassa $t$ komponentissa muuttuva sähköenergia on" | luettu |
| FY6-12, fy6-6 tiivistelmä | "Energia $E = Pt$." | "Vakioteholla energia on $E = Pt$." | luettu |
| FY6-12, fy6-6 kalvot (fi) | "Ajassa $t$ muuttuva sähköenergia:" | "Vakioteholla ajassa $t$ muuttuva sähköenergia:" | luettu |
| FY6-12 (en): teoria, tiivistelmä, kalvot | ilman vakiotehoa | "When the power stays constant, ...", "With constant power ..." | luettu |
| FY6-13, fy6-6 teoria | "...koska energia säilyy." | "...koska energia säilyy, kun johtimien ja lähteen resistanssit jätetään huomiotta." | luettu |
| FY6-13 (selkosuomi) | "Näin on, koska energia säilyy." | "Näin on, koska energia säilyy ja johtimien ja lähteen resistanssit jätetään huomiotta." | luettu |
| FY6-13 (en) | "because energy is conserved." | "...and the resistances of the wires and the source are neglected." | luettu |
| FY6-14, fy6-7 teoria | kiuas koko ajan nimellisteholla, ei sanottu | "Tässä kiukaan oletetaan toimivan koko ajan nimellistehollaan; todellisuudessa termostaatti katkoo sitä, joten energiaa kuluu vähemmän." | luettu |
| FY6-14 (selkosuomi) | sama | "Tässä oletetaan, että kiuas toimii koko ajan nimellistehollaan. Todellisuudessa termostaatti katkaisee kiukaan virran välillä, joten energiaa kuluu vähemmän." | luettu |
| FY6-14 (en) | sama | "Here the stove is assumed to run at its rated power all the time; in reality its thermostat switches it off at times, so less energy is used." | luettu |
| fy6-7-L2-08 (7-18) vastaus | "...luetaan 0,4 kW:n ja 0,25 h:n ruudukkoviivoilta." | "kaksi merkitsevää numeroa, koska arvot luetaan kuvaajasta; jäähdytysvaiheen teho $0{,}2\,\text{kW}$ luetaan ruutuvälin puolivälistä." (selkosuomi kahtena virkkeenä) | laskettu |
| sama (en) | grid lines | "read from the graph; the cooling power 0.2 kW is read halfway between two grid lines" | luettu |
| fy6-7-L1-03 (7-3), vakavin 8, B 1027 | "5,22 A, kolme merkitsevää numeroa kuten jännitteessä 230 V..." | "$5{,}2\,\text{A}$, kaksi merkitsevää numeroa kuten tehossa $1200\,\text{W}$." (en ja selkosuomi vastaavasti). HUOM: näytetty vastaus tarkkenee 5,22 -> 5,2; avain 5,217 ja toleranssi 0,02 ennallaan, 5,2 hyväksytään | laskettu |
| fy6-7-L2-05 (7-15), B 1027 | "...; tehoissa 110 W, 800 W ja 1200 W on enemmän numeroita." | lause poistettu (kaikki kielet) | luettu |
| fy6-7-L2-10 (7-20), suuruusluokan raja (README) | "Kerroin 5,8 on yli 3" | "Kerroin 5,8 on yli noin $3$ ($\sqrt{10} \approx 3{,}2$, luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*)" ratkaisussa; palautteessa "yli noin $3$" (fi, en; selkosuomen palautteessa lausetta ei ole) | laskettu |
| fy6-7 siirtotehtävän vastaus | "49,86 € ≈ 49,9 €; tiedot ovat kolmen merkitsevän numeron tarkkuudella..." | "$49{,}86\,\text{€}$; rahasumma ilmoitetaan sentin tarkkuudella." (kaikki kielet) | laskettu |
| fy6-7 Tutki 2: ratkaisu, palautteet, malli (kaikki kielet) | 468 kWh ja 122 kWh | 470 kWh ja 120 kWh; "52 · 9,0 kWh ≈ 470 kWh" | laskettu |
| fy6-7 kalvot (fi, en) | D ${n:save-sauna-kWh:3} (468) | :2 (470) | laskettu |

### fy6-8, fy6-9

**Huomio pääsessiolta:** ryhmän D lisäämä simulaation Mallin oletusten virke (litiumionikennon 4,2 V:n raja) on peruttu: se on turvallisuuteen liittyvä väite, jonka lähdettä ei ole luettu. Alla olevat "vakavin 4" -rivit ja kysymys 4 ovat siis **ehdotus, ei toteutettu**. NYT: virkettä ei ole. UUSI (ehdotus): "Todellisen litiumionikennon napajännitettä ei päästetä kennon sallitun ylärajan yli, joka on tyypillisesti noin $4{,}2\,\text{V}$. Mallissa tätä rajaa ei ole. Todellisessa pikalatauksessa kasvatetaan virtaa, ei loppujännitettä." Lähde: Tukes tai kennon datalehti, ei vielä luettu.

| kohta | NYT | UUSI (fi sanasta sanaan) | laskettu / luettu |
|---|---|---|---|
| FY6-16, fy6-8 Tiivistelmä | Sarjaan kytkettyjen paristojen lähdejännitteet ja sisäiset resistanssit summautuvat. | Kun sarjaan kytketyt paristot ovat samoin päin, niiden lähdejännitteet summautuvat; väärin päin olevan lähdejännite vähennetään. Sisäiset resistanssit summautuvat aina. | luettu (sama rajaus jo teoriassa) |
| FY6-16 (selkosuomi) | sama | Kun sarjaan kytketyt paristot ovat samoin päin, niiden lähdejännitteet summautuvat. Väärin päin olevan pariston lähdejännite vähennetään. Sisäiset resistanssit summautuvat aina. | luettu |
| FY6-16 (en) | The source voltages and the internal resistances of batteries in series are added. | When batteries in series are all the same way round, their source voltages are added; the source voltage of a reversed battery is subtracted. The internal resistances are always added. | luettu |
| FY6-17, fy6-9 teoria | (rajaus puuttui) | Koska jännite vaihtelee purkauksen aikana, näin laskettu energia on likiarvo. | luettu |
| FY6-17 (selkosuomi) | (puuttui) | Jännite vaihtelee purkauksen aikana. Siksi näin laskettu energia on likiarvo. | luettu |
| FY6-17 (en) | (puuttui) | Because the voltage varies during discharging, the energy calculated this way is an approximation. | luettu |
| FY6-17 Tiivistelmä (fi, selko) | Akun energia on $W = UQ$ wattitunteina | Akun energia on likimain $W = UQ$ wattitunteina | luettu |
| FY6-17 Tiivistelmä (en) | The energy of a battery is $W = UQ$ | The energy of a battery is approximately $W = UQ$ | luettu |
| liite-a 10, fy6-8 ja fy6-9 | suureet ovat perusyksiköissä | suureet ovat SI-yksiköissä (fy6-8 teoria + 4 ratkaisua, fy6-9 Esimerkki) | luettu |
| liite-a 10 (selko / en) | perusyksiköissä / base units | SI-yksiköissä / SI units | luettu |
| liite-a 20 (en) | of the battery is volts | of the battery is several volts (lesson.md, kalvot.json) | luettu |
| liite-a 20 (en) | flat-pack 4.5 V battery | a flat 4.5 V pocket battery (3LR12) | luettu |
| liite-a 19 (en; selko) | tehtävän 8-17 kuvan alt-teksti suomeksi: figures.json:n avain ei vastannut kuvaa | avain ja käännös korjattu: "The points calculated from the model are ..." / "Mallista lasketut pisteet ovat ..." (kuva ei muutu) | laskettu (figcat.render) |
| liite-a 44, fi-easy meta key_concepts napajännite | ... silloin, kun paristosta otetaan virtaa. Kun paristosta otetaan virtaa, se on pienempi kuin lähdejännite. | Pariston napojen välinen jännite. Kun paristosta otetaan virtaa, se on pienempi kuin lähdejännite. Ilman virtaa se on yhtä suuri kuin lähdejännite. | luettu |
| FY6.md vakavin 8 / tehtävä 9-2 | $1{,}080 \cdot 10^{4}\,\text{C}$, neljä merkitsevää numeroa (muunnos 3,000 Ah) | $1{,}1 \cdot 10^{4}\,\text{C}$, kaksi merkitsevää numeroa: kapasiteetti $3000\,\text{mAh}$ luetaan tässä kahden numeron arvoksi $3{,}0\,\text{Ah}$. (muunnos ja sijoitus 3,0) | laskettu; avain 10800 ja toleranssi 2 % ennallaan, 11000 poikkeaa 1,85 % |
| 9-2 (en) | four significant figures | two significant figures: the capacity 3000 mAh is read here as the two-figure value 3.0 Ah. | laskettu |
| sama, teoria (3 kieltä) | ≈ 19,3 Wh | ≈ 19 Wh | laskettu (19,25) |
| sama, Yleinen virhekäsitys (3 kieltä) ja kalvot (fi, en) | 45,6 Wh | 46 Wh (kalvossa {n:mis-laptop:2}) | laskettu |
| FY6.md vakavin 4, simulaation Mallin oletukset (fi) | (raja puuttui) | Todellisen litiumionikennon napajännitettä ei päästetä kennon sallitun ylärajan yli, joka on tyypillisesti noin $4{,}2\,\text{V}$. Mallissa tätä rajaa ei ole, ja yli $4{,}2\,\text{V}$:n laturi nostaa täyden kennon napajännitteen sen yli. Todellisessa pikalatauksessa kasvatetaan virtaa, ei loppujännitettä. | laskettu (4,4 / 4,6 / 5,0 V -> 4,24 / 4,28 / 4,36 V); 4,2 V yleistietoa, ei ulkoista lähdettä luettu |
| vakavin 4 (selko) | (puuttui) | Oikean litiumionikennon napajännite ei saa nousta kennon sallitun ylärajan yli. Raja on tyypillisesti noin 4,2 V. Mallissa tätä rajaa ei ole. Siksi yli 4,2 V:n laturi nostaa mallissa täyden kennon napajännitteen rajan yli. Oikeassa pikalatauksessa kasvatetaan virtaa, ei loppujännitettä. | sama |
| vakavin 4 (en) | (puuttui) | The terminal voltage of a real lithium-ion cell is not allowed to exceed the upper limit of the cell, typically about 4.2 V. The model has no such limit, and a charger above 4.2 V raises the terminal voltage of the full cell above it. Real fast charging increases the current, not the final voltage. | sama |
| arvion kohta 28, tehtävä 9-18 d (3 kieltä) | "...; tarkista sanamuoto aineistosta." ja "...; syytä tähän ei anneta, koska se jää tämän luvun fysiikan ulkopuolelle." | molemmat metalauseet poistettu; ohjeet itsessään ennallaan | luettu |

### fy6-10–12

| kohta | NYT | UUSI (fi sanasta sanaan) | laskettu / luettu |
|---|---|---|---|
| FY6-18 (teoria) | "...jakaa kosketuksessa yhteisen varauksensa tasan: jos varaukset ovat ensin..." | "Kaksi samanlaista metallipalloa jakaa kosketuksessa yhteisen varauksensa tasan, kun lähellä ei ole muita varauksia, jotka muuttaisivat jakaumaa: jos varaukset ovat ensin $+12\,\text{nC}$ ja $0\,\text{nC}$, ..." | luettu |
| FY6-18 (tiivistelmä, kalvo) | "...jakaa kosketuksessa yhteisen varauksensa tasan." | "Kaksi samanlaista metallipalloa jakaa kosketuksessa yhteisen varauksensa tasan, kun muut varaukset eivät muuta jakaumaa." | luettu |
| FY6-18 (fi-easy) | sama ilman rajausta | teoria: "Näin käy, kun lähellä ei ole muita varauksia, jotka muuttaisivat jakautumista."; tiivistelmä: "..., kun muut varaukset eivät vaikuta jakautumiseen." | luettu |
| FY6-18 (en) | "...in contact: ..." | "... in contact when there are no other charges nearby to change how it is distributed: ..."; summary/slide "..., when no other charges disturb the distribution." | luettu |
| FY6-19 (fi teoria) | "Kenttäviivat lähtevät positiivisista varauksista ja päättyvät negatiivisiin varauksiin." | lisätty: "Viiva voi myös jatkua tarkasteltavan alueen ulkopuolelle, jopa äärettömän kauas, tai tulla sieltä." | luettu |
| FY6-19 (fi tiivistelmä) | "...päättyvät negatiivisiin varauksiin, eivät leikkaa..." | "Kenttäviivat lähtevät positiivisista ja päättyvät negatiivisiin varauksiin tai jatkuvat äärettömän kauas (tai tulevat sieltä), eivät leikkaa toisiaan, ja niiden tiheys kertoo kentän voimakkuuden." | luettu |
| FY6-19 (fi kalvo) | "...päättyvät **negatiivisiin**." | "...päättyvät **negatiivisiin** tai jatkuvat äärettömän kauas." | luettu |
| FY6-19 (fi-easy, en) | sama | fi-easy "Viiva voi myös jatkua kuvan ulkopuolelle, vaikka äärettömän kauas, tai tulla sieltä."; en "A line can also continue outside the region you look at, even infinitely far, or come from there." + tiivistelmä, en-kalvo | luettu |
| FY6-20 | "Sähköinen voima on konservatiivinen kuten painovoima: ..." / tiivistelmä "Sähköinen voima on konservatiivinen, joten..." | "Paikallaan olevien varausten sähkökentässä sähköinen voima on konservatiivinen kuten painovoima: ..." / "Paikallaan olevien varausten kentässä sähköinen voima on konservatiivinen, joten..." | luettu |
| FY6-20 (fi-easy, en) | sama | "Kun kenttää aiheuttavat varaukset ovat paikallaan, sähköinen voima on konservatiivinen kuten painovoima."; "In the field of charges at rest the electric force is conservative..." | luettu |
| FY6-21 (teoria) | ei mainintaa | "Potentiaalienergian muutos on siis $\Delta E_\text{p} = -W_{AB}$." ja "Tässä $U$ on potentiaalieron suuruus eli positiivinen luku, toisin kuin etumerkillinen $U_{AB}$. Lauseke $\tfrac{1}{2}mv^2$ pätee, kun nopeus on paljon pienempi kuin valon nopeus." | luettu |
| FY6-21 (tiivistelmä) | "Kun varaus kulkee potentiaalieron $U$ läpi, kenttä tekee työn $qU$ ... $\tfrac{1}{2}mv^2 = \|q\|U$." (etumerkki väärin negatiiviselle q:lle, jos U on suuruus) | "Kun varaus siirtyy kohdasta $A$ kohtaan $B$, kenttä tekee reitistä riippumatta työn $W_{AB} = qU_{AB}$, missä $U_{AB} = V_A - V_B$, ja $\Delta E_\text{p} = -W_{AB}$. Kun levosta lähtenyt hiukkanen kulkee kiihdyttävän potentiaalieron läpi eikä muu voima tee työtä, sen liike-energia on $\tfrac{1}{2}mv^2 = \|q\|U$, missä $U$ on potentiaalieron suuruus ja $v$ paljon pienempi kuin valon nopeus." | luettu |
| FY6-21 (kalvo) | "...levosta lähtenyt hiukkanen saa:" | "...saa ($U$ on potentiaalieron suuruus):" | luettu |
| FY6-21 (fi-easy, en) | sama | vastaavat lauseet teoriaan, tiivistelmään (fi-easy kaksi luettelokohtaa) ja en-kalvoon | luettu |
| fy6-10 L2-10 ratkaisu | "$q_\text{A1} q_\text{A2} : r_\text{A}^2 = q_\text{A1} q_\text{B} : r_\text{B}^2$, koska vakio $k$ ja yhteinen varaus $20\,\text{nC}$ supistuvat." | "$\dfrac{q_\text{A}}{r_\text{A}^2} = \dfrac{q_\text{B}}{r_\text{B}^2}$, missä $q_\text{A} = 20\,\text{nC}$, koska vakio $k$ ja toinen varaus $q_\text{A}$ supistuvat." (3 kieltä) | laskettu |
| fy6-10 L2-09 ratkaisu | "noin 0,06 mN sen yli ... F = 5,06 mN" | "Käyrä on hieman viidennen millinewtonin ruudukkoviivan yläpuolella, joten $F \approx 5{,}1\,\text{mN}$"; sijoitus 5,1 mN -> 7,53e-7 C/m, 3,01e-8 C ≈ 30 nC; "Laskusta saadaan $30{,}1\,\text{nC}$, ..."; järkevyys "... 5,06 mN, joka vastaa lukemaa 5,1 mN". Avain 30 ennallaan (3 kieltä) | laskettu |
| fy6-10 L1-03 järkevyys | "Varaus $5\,\text{C}$ on pieni, mutta..." | "Coulombi on suuri varaus, ja salamassa niitä siirtyy viisi alle millisekunnissa, ..." (3 kieltä) | luettu |
| fy6-10 L2-05 vastaus | "kaksi merkitsevää numeroa kuten mittauksissa" | "kaksi merkitsevää numeroa, koska mittauksissa on usean prosentin hajonta" (3 kieltä) | laskettu (q 24,6–25,5 nC) |
| fy6-10 L3-04 | "koevaraus" | "testivaraus" tehtävänannossa ja ratkaisussa (fi, fi-easy; en oli jo "test charge") | luettu |
| fy6-12 inquiry, Sovella uuteen tilanteeseen (ionimoottori), järkevyys | ": 2 · 10^{-25} kg" ilman sulkeita | ": (2 \cdot 10^{-25}\,\text{kg})" (3 kieltä) | luettu |

### fy6-13, fy6-14

| kohta | NYT | UUSI (fi sanasta sanaan) | laskettu / luettu |
|---|---|---|---|
| FY6-23 (fy6-13 Tiivistelmä) | Latauksessa ja purkautumisessa virta on suurin alussa ja pienenee vähitellen nollaan, ja kondensaattorin jännite muuttuu yhä hitaammin. | Kun kondensaattoria ladataan vakiojännitelähteestä vastuksen kautta tai puretaan vastuksen kautta, virta on suurin alussa ja pienenee vähitellen nollaan, ja kondensaattorin jännite muuttuu yhä hitaammin. | luettu (tehtävä L3-04 lataa vakiovirralla, joten vanha virke oli liian yleinen) |
| FY6-23 (en) | In charging and discharging the current is greatest ... | When a capacitor is charged from a constant-voltage source through a resistor, or discharged through a resistor, the current is greatest at the start ... | luettu |
| FY6-23 (fi-easy) | Latauksessa ja purkautumisessa virta on ... | Kun kondensaattoria ladataan vakiojännitelähteestä vastuksen kautta tai puretaan vastuksen kautta, virta on suurin alussa ... | luettu |
| FY6-24 (fy6-14 teoria, lisätty) | Sen jälkeen pieni jännitteen lisäys kasvattaa virtaa paljon. | ... paljon. Virran kasvu on kuitenkin jatkuvaa, joten kynnysjännite on likimääräinen arvo eikä tarkka raja. | luettu (mallissa Shockleyn eksponentti) |
| FY6-24 (en) | | The current still grows continuously, so the threshold voltage is an approximate value and not a sharp limit. | luettu |
| FY6-24 (fi-easy) | | Virta ei kuitenkaan hyppää yhtäkkiä, vaan kasvaa vähitellen yhä nopeammin. Siksi kynnysjännite on likimääräinen arvo eikä tarkka raja. | luettu |
| FY6-24 (Tiivistelmä) | Virta alkaa kulkea, kun diodin jännite saavuttaa kynnysjännitteen: piidiodilla ... | Virta kasvaa merkittäväksi, kun diodin jännite on noin kynnysjännitteen suuruinen: piidiodilla ... | luettu |
| FY6-24 (en) | Current starts to flow when ... reaches the threshold voltage | The current becomes significant when the voltage of the diode is about the threshold voltage | luettu |
| FY6-24 (fi-easy) | Virta alkaa kulkea, kun ... | Virta kasvaa selvästi, kun diodin jännite on noin kynnysjännitteen suuruinen. | luettu |
| FY6-25 (Tiivistelmä) | estosuunnassa virtaa ei kulje ja koko lähteen jännite on diodin yli. | estosuunnassa virta on hyvin pieni, ja koko lähteen jännite on käytännössä diodin yli, kunhan jännite pysyy alle läpilyöntijännitteen. | luettu |
| FY6-25 (en) | in the reverse direction no current flows ... | in the reverse direction the current is very small and practically the whole voltage of the source is across the diode, as long as the voltage stays below the breakdown voltage. | luettu |
| FY6-25 (fi-easy) | Estosuunnassa virtaa ei kulje, ... | Estosuunnassa virta on hyvin pieni, ja koko lähteen jännite on käytännössä diodin yli. Tämä pätee, kun jännite pysyy alle läpilyöntijännitteen. | luettu |
| 14-9 = fy6-14-L2-01 Järkevyys | Etuvastus ei suojaa estosuunnassa olevaa LEDiä, koska vastuksen yli ei ole jännitettä. ... | Vastus ei pienennä LEDin yli olevaa estojännitettä, koska virtaa ei kulje. Tavallinen LED kestää estosuunnassa usein vain noin $5\,\text{V}$, joten $9{,}0\,\text{V}$ voi rikkoa sen. Jos tapahtuu läpilyönti, vastus rajoittaa virtaa, mutta LED voi silti vaurioitua. Siksi napaisuus tarkistetaan ennen kytkemistä. | laskettu (9,0 V − 5 V) : 470 Ω ≈ 8,5 mA |
| 14-9 (en) | The series resistor does not protect ... | The resistor does not reduce the reverse voltage across the LED, because no current flows. ... If a breakdown happens, the resistor limits the current, but the LED can still be damaged. ... | laskettu |
| 14-9 (fi-easy) | | Vastus ei pienennä LEDin yli olevaa estosuunnan jännitettä, koska virtaa ei kulje. ... Jos tapahtuu läpilyönti eli LED alkaa päästää virtaa estosuuntaan, vastus rajoittaa virtaa. LED voi silti vaurioitua. ... | laskettu |
| fy6-14-L3-05 termit (tehtävä 14-22) | työpiste; "Työpiste on se jännite, ...: kuormasuoran ja ominaiskäyrän leikkauspiste." | toimintapiste kaikkialla (tehtävänanto b, Kysytty, Vastaus, Järkevyys). Periaate: Toimintapiste on se jännite, jolla nämä kaksi virtaa ovat yhtä suuret. Vastuksen kautta tulevan virran kuvaaja jännitteen $U_\text{D}$ funktiona on suora, jota kutsutaan kuormasuoraksi, ja toimintapiste on sen ja ominaiskäyrän leikkauspiste. | luettu; vastaus 13,8 mA ennallaan |
| L3-05 (en) | ... the intersection of the load line and the characteristic curve. | The operating point is the voltage at which these two currents are equal. The graph of the current through the resistor against $U_\text{D}$ is a straight line, called the load line, and the operating point is where it crosses the characteristic curve. | luettu (en käytti jo "operating point") |
| L3-05 (fi-easy) | työpiste | toimintapiste; kuormasuora selitetty lyhyin virkkein | luettu |
| fy6-14 inquiry.json, koe 1 ja 2, taulukon otsikot (fi, en, fi-easy) | "U_R (V)" (R näkyi pystykirjaimena) | "$U_R$ (V)" | luettu scripts/inquiry.py tex_name: iso alaindeksi → \text{R} |
| fy6-14 teoria, toistettu virke (3 kieltä) | Hehkulampun metallilanka ... Lampun langan resistanssi kasvaa sen kuumetessa, joten lamppu rajoittaa itse virtaansa. | Ensimmäinen esiintymä poistettu; sama virke jää alaluvun "Miksi LED tarvitsee etuvastuksen" loppuun. | luettu |

### fy6-15, fy6-16

| kohta | NYT | UUSI (fi sanasta sanaan) | laskettu / luettu |
|---|---|---|---|
| vakavin 1, fy6-16 teoria | autolle jää jokaisessa vaiheessa noin 12 A eli noin 8,3 kW | autolle jää jokaisessa vaiheessa enintään $11{,}96\,\text{A}$. Turvalliseen suuntaan pyöristettynä latausvirta saa olla $11\,\text{A}$, eli latausteho on noin $7{,}6\,\text{kW}$. (B 1028; tehtävä 16-11 ja hyväksymisalue B 595 ennallaan) | laskettu 25 − 9000/690 = 11,96; 690·11 = 7590 W |
| vakavin 1 (en) | about 12 A … about 8.3 kW | at most $11.96\,\text{A}$ is left for the car in each phase. Rounded to the safe side, the charging current may be $11\,\text{A}$, so the charging power is about $7.6\,\text{kW}$. | laskettu |
| vakavin 1 (selko) | noin 12 A eli noin 8,3 kW | autolle jää jokaisessa vaiheessa enintään $11{,}96\,\text{A}$. Raja pyöristetään turvalliseen suuntaan eli alaspäin. Latausvirta saa siis olla $11\,\text{A}$, ja latausteho on noin $7{,}6\,\text{kW}$. | laskettu |
| 16 Tutki-mallivastaus (fi, selko, en) | noin 12 A:iin | Kuormanhallinta pienentää latausvirran $11\,\text{A}$:iin saunan ajaksi. | luettu |
| 16 kalvot (fi, en) | noin 12 A | kiukaan kanssa autolle jää $11\,\text{A}$. | luettu |
| FY6-29 teoria | (ei ehtoa) | Tämä edellyttää, että auton oma laturi osaa ottaa virran kaikista kolmesta vaiheesta. (selko: Tämä onnistuu vain, jos…; en: This requires that the car’s own charger can draw current from all three phases.) | luettu |
| FY6-29 tiivistelmä | …kolme kertaa nopeammin. | …kolme kertaa nopeammin, jos auto osaa käyttää kaikkia kolmea vaihetta ja hyötysuhde on sama. (selko sama; en: …if the car can use all three phases and the efficiency is the same.) | luettu |
| 16-13 a vastaus | Huipputeho on kello 19–20; "Kuvaajan lukeminen" | **Taulukon lukeminen:** …; a) Huipputeho on $6{,}8\,\text{kW}$ kello $19\text{–}20$. (selko sama; en: Reading the table; The peak power is 6.8 kW at 19–20.) | luettu |
| 16-15 perustelu | kaksi merkitsevää numeroa kuten tehoissa | kaksi merkitsevää numeroa, koska osa tehoista, kuten $8{,}7\,\text{kW}$ ja $1{,}4\,\text{kW}$, on annettu kahdella numerolla ja puolisuunnikkailla saadaan likiarvo. (selko, en vastaavasti) | laskettu 22,85 |
| 16-17 perustelu | kuten kuvaajasta luetuissa arvoissa (2, 5, 7, 3 kW) | kaksi merkitsevää numeroa kuten energiassa $17\,\text{kWh}$ ja hinnassa $16\,\text{snt/kWh}$. (selko, en vastaavasti) | laskettu 2,72 |
| 16-20 muunnos | t = 7.00 − 22.00 = 9,0 h | kello $22.00\text{–}7.00$ on $t = 2{,}0\,\text{h} + 7{,}0\,\text{h} = 9{,}0\,\text{h}$ (selko sama; en: the time 22.00–7.00 is t = …) | laskettu |
| 16-22 b tehtävänanto (fi) | Kuinka suuri latausvirta asemalle saa enintään antaa | Kuinka suuren latausvirran asemalle saa enintään antaa (selko ja en jo kunnossa) | luettu |
| 16 Esitiedot (curriculum.json, meta selko ja en) | Vakioteholla $E = Pt$ | Vakioteholla $W = Pt$, ja laitteen virta verkossa on $I = P : U$. (selko: Kun teho on vakio, $W = Pt$; en: At constant power $W = Pt$) | luettu |
| 16 avauskuvan tekstivastine (lesson.md, figures.py, figures.json; kuva ennallaan) | etuoven alla olevaan latausliitäntään | etulokasuojassa olevaan latausliitäntään (en: on the front wing) | luettu kuvasta |
| 16 lesson-answers.py | – | car-max-A-shown 11, car-max-W-shown 7590 | laskettu |
| 15 esimerkki 1, järkevyys | 4500 W : 200 V ≈ 22 A | $4500\,\text{W} : 200\,\text{V} = 22{,}5\,\text{A}$ (selko sama, en 22.5) | laskettu |
| 15-8 järkevyys | tuhansia kertoja suurempia | …mutta salaman ja suurjännitejohtojen jännitteet ylittävät sen. (selko: Salaman ja suurjännitejohtojen jännitteet ovat kuitenkin sitä suurempia.; en: …exceed it.) | laskettu (20 kV > 6 kV) |
| 15-17 perustelu | kuten sulakkeen nimellisvirrassa 16 A ja kuvaajan luvussa | kaksi merkitsevää numeroa kuten kuvaajasta luetussa tehossa $4000\,\text{W}$. (selko, en vastaavasti) | luettu |
| 15-18 b vastaus (B 1027) | 3,48 A, kolme numeroa kuten 230 V | $3{,}5\,\text{A}$, kaksi merkitsevää numeroa kuten muissakin luvun laitteiden tehoista lasketuissa virroissa. (selko, en vastaavasti; avain 3,478261 ja toleranssi ennallaan, c-kohta käyttää pyöristämätöntä arvoa) | laskettu |
| 15-23 kieli (fi) | hänen virtatien resistanssinsa | hänen virtatiensä resistanssi | luettu |

### koe, Sovella, rutiinit, kortit

| kohta | NYT | UUSI (fi sanasta sanaan) | laskettu / luettu |
|---|---|---|---|
| liite-a 15: koe- ja sovella-johdanto | "Arvioi laskutehtävissä lyhyesti myös, onko tulos järkevä." sekä sivun ingressissä (lang) että intro-kentässä | virke poistettu intro-kentästä, ingressi jää | luettu |
| liite-a 15 (fi-easy, en) | sama kaksoisvirke | poistettu koe- ja sovella-introsta | luettu |
| k1 j (KOE-06, FY6-26) | laitteiden virran laskutapa sanomatta | "…tehot ovat ottotehoja verkosta. Laske virta tässä mallissa kaavalla $I = P : U$." | laskettu |
| k1 j (fi-easy, en) | sama | selkosuomessa sama lisäys; en "In this model, calculate the current with $I = P : U$." | luettu |
| k3 a (liite-a 14, B 1027) | 13,6 mA, data 2 merk. num. | vastaus: "Lähtöarvoissa on kaksi merkitsevää numeroa, joten myös $14\,\text{mA}$ kelpaa."; rasti: "…myös kahden merkitsevän numeron tarkkuus $14\,\text{mA}$ kelpaa." | laskettu (13,64) |
| k3 c (liite-a 14) | 136 mW ja 74 mW | lisätty "Kahden merkitsevän numeron tarkkuudella tehot ovat $0{,}14\,\text{W}$ ja $0{,}074\,\text{W}$." | laskettu |
| k3 (fi-easy, en) | sama | vastaavat lisäykset | laskettu |
| k7 c (liite-a 40) | "Kuinka suuri teho muuttuu … sisäenergiaksi"; "sisäenergiaksi muuttuu noin 110 W" | "Kuinka suurella teholla energiaa muuttuu tällöin sisäenergiaksi akuston sisäisessä resistanssissa ja kaapelissa yhteensä?"; "…ja energiaa muuttuu sisäenergiaksi noin $110\,\text{W}$:n teholla: …" | laskettu (114 W) |
| k7 d ratkaisu (liite-a 40) | "Sisäenergiaksi muuttuu satoja kilowatteja" | "Energiaa muuttuu sisäenergiaksi satojen kilowattien teholla, …" ja jakoavaimen kohdalla "…kilowattien teholla" | luettu |
| k7 c/d (fi-easy, en) | sama | vastaavat | luettu |
| k7 d tehtävä (liite-a 13) | "Akuston nimellisjännite on noin 51 V" paljastaa a-kohdan | "Käytä akuston jännitteenä a-kohdan nimellisjännitettä. Tasajännitteen suojajänniteraja on …" (fi, fi-easy, en) | laskettu (6400 A) |
| rutiini sulake (FY6-26) | I = P:U -oletus sanomatta | Periaate + "Tässä mallissa virta on $I=P:U$, kuten lämmittävissä laitteissa." (3 varianttia; fi, fi-easy, en) | luettu |
| rutiini sähkön hinta (FY2-03) | "Sähkö laskutetaan kulutetun energian mukaan." | "Kulutettu energia laskutetaan kilowattituntihinnan mukaan. Perusmaksuja ei tässä lasketa." (fi-easy, en vastaavasti) | luettu |
| rutiini virheraja (ryhmän A linjaus) | "yhteen merkitsevään numeroon" | "Virheraja pyöristetään kuten virhearvio yhteen merkitsevään numeroon, tai kahteen, jos ensimmäinen numero on 1." (fi-easy, en). Lukuarvot ennallaan: vastaukset 0,007–0,009 V ja 0,4–0,9 mA eivät ala 1:llä | laskettu |
| kortti Jännite (FY6-07) | "potentiaaliero", U = W/q | "Kahden pisteen välillä siirtyvä energia varausyksikköä kohti.", $U = E/Q$ | luettu (fy6-1) |
| kortti Sähkövirta (FY6-01) | "Varauksen kulkeutuminen aikayksikköä kohti." | "Johtimen poikkileikkauksen läpi aikayksikössä kulkeva varaus. Jos virta muuttuu, $Q : t$ on keskimääräinen virta." | luettu |
| kortti Kirchhoffin virtalaki | "Solmuun…" | "Haarautumispisteeseen tulevien virtojen summa on yhtä suuri kuin siitä lähtevien." (en ennallaan) | luettu |
| kortti Kirchhoffin jännitelaki | "jännitteiden summa on nolla" | "Tasavirtapiirin suljetussa silmukassa potentiaalin nousujen ja laskujen summa on nolla." | luettu |
| kortti Ohmin laki | "kun resistanssi on vakio" | "Metallijohtimen virta on suoraan verrannollinen jännitteeseen, kun johtimen lämpötila pysyy samana." | luettu |
| kortti Sähköteho | "Sähkövirran tekemä työ aikayksikössä." | "Sähköenergia, joka komponentissa muuttuu muihin muotoihin aikayksikössä." | luettu |
| kortti Joulen laki | "lämpöteho" | "Vastuksessa sisäenergiaksi muuttuva teho." | luettu |
| kortti Diodi (FY6-25) | "vain toiseen suuntaan" | "…käytännössä vain yhteen suuntaan." | luettu |
| kortti Nimellisteho (FY6-14) | nimellisteho = ottoteho | "Laitteen arvokilpeen merkitty teho. Laitteen hetkellinen ottoteho verkosta voi poiketa siitä." | luettu |
| kortti Nimellisjännite (FY6-17) | W = UQ | "…sillä lasketaan akun energian likiarvo.", $W \approx UQ$ | luettu |
| kortti Potentiaaliero (FY6-20) | "kenttä tekee…" | "…sähköstaattisessa kentässä kenttä tekee varaukseen työn $qU$ reitistä riippumatta." | luettu |
| kortti Kolmivaihesähkö (FY6-28) | "tasaisella kuormalla kolminkertainen", 3UI | "…Kun vaiheissa kulkee sama virta ja tehokerroin on noin 1, teho on $3UI$, missä $U$ on vaihejännitteen tehollisarvo." | luettu (fy6-16) |
| samat kortit (en) | vastaavat | käännetty (kortit/en/fy6.json); fi-easy-kortteja ei ole | luettu |

## Arvion havainnot

### fy6-1, fy6-2

| luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu |
|---|---|---|---|---|
| fy6-1 | Testaa 3 | korjattu | C:s = A | laskettu |
| fy6-1 | 1-23 järkevyys ja sijoitus | korjattu | pyöristetyt välitulokset | laskettu |
| fy6-1 | 1-10 | korjattu (vain ratkaisu, B-sääntö) | README:n suuruusluokkasääntö | laskettu |
| fy6-2 | 2-23 kaksi virhettä, 2-13, 2-3 | korjattu | ks. yllä | laskettu |
| fy6-2 | tavutus mittau-salue | ei korjattu (jaettu) | tavutuksen poikkeuslista on skripteissä | ei tarkistettu selaimessa |
| fy6-2 | 2-21 ja väärän kytkennän kuva | korjattu tekstillä; kuva ennallaan | sarjavastus olisi tehtävän muutos | päätelty |
| fy6-2 | virherajan pyöristys | korjattu teoria ja esim. 1; kenttien hyväksyntä odottaa opettajaa | toleranssia ei muutettu; L2-10 (2,98, tol 0,12) hyväksyy jo 2,7 | laskettu |

### fy6-3, fy6-4

| luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu |
|---|---|---|---|---|
| fy6-3 | 3-12 ruudukko | korjattu | ruutuväli 0,05 A | luettu figures.py |
| fy6-3 | 3-19 yksikkömerkintä | korjattu | arvot ennallaan, merkintä yhtenäistetty | luettu |
| fy6-3 | Koe 3/4 desimaalit | korjattu (vaatii testausta) | näyttö kuten tehtävätekstissä | luettu |
| fy6-3 | 3-19 "metreiksi" | korjattu | | luettu |
| fy6-3 | vastausrivien katkelmat | korjattu | | luettu |
| fy6-3 | "oranssin keltaisena" | korjattu | | luettu |
| fy6-4 | 4-15 merkitsevät numerot | korjattu | | luettu |
| fy6-4 | 4-17 ym. "U = RI ⇒" | korjattu | | johdettu |
| fy6-4 | 4-22 "suurempi kuin 667" | korjattu | | 666,7 Ω |
| fy6-4 | "Sarjaankytketyistä" | korjattu | | luettu |
| fy6-4 | 4-22 "vastus on vain" | korjattu | vain fi | luettu |
| fy6-4 | 4-21 mittarien nimet | korjattu | | luettu |

### fy6-5–7

| luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu |
|---|---|---|---|---|
| fy6-5 | perusyksiköt, 5-20, 5-1, Pohdinta, "oppilas" | korjattu | ks. Muutokset | laskettu / luettu |
| fy6-5 | käsitekortti "Solmuun tulevien virtojen summa" | ei muutettu | kortit kuuluvat toiselle agentille | luettu |
| fy6-6 | 6-22, 6-14, "jomman kumman" | korjattu | ks. Muutokset | laskettu |
| fy6-7 | 7-18, siirto, nollat (7-3, 7-15), Tutki 2 | korjattu | ks. Muutokset | laskettu |
| fy6-7 | 7-20 suuruusluokka | korjattu (raja ja viittaus) | README:n sääntö; vaihtoehdot ennallaan | laskettu |

### fy6-8, fy6-9

| luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu |
|---|---|---|---|---|
| fy6-9 | 9-2 ja mAh-arvot (varma) | korjattu | yksi lukutapa koko sivulla (B 1027); testitehtävän 9000 C ei väitä numeromäärää, ennallaan | laskettu |
| fy6-9 | vakavin 4 (todennäköinen; pyydetty) | korjattu mallin oletuksiin | Koe 3:n jännitteet ja oletusarvo ennallaan (muutos = päätös) | laskettu |
| fy6-9 | 9-18 d metalauseet (yhteenveto 28) | korjattu | koordinaattorin lisäys | luettu |
| fy6-8 | liite-a 10, 19, 20 | korjattu (19: loppusivun YO-tehtävien suomenkieliset kuvaukset jaettuihin) | yllä | luettu |
| fy6-8 | liite-a 23 (selko VAPAAEHTOINEN/VALINNAINEN) | jaettuihin | lang/fi-easy.json | luettu |
| fy6-8 | liite-a 42, 43, 44 (pituudet, termit) | ei korjattu | todennäköisiä tai tyylillisiä; poikkeus napajännitteen määritelmä yllä | luettu |

### fy6-10–12

| luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu |
|---|---|---|---|---|
| fy6-10 | 10-19 (=L2-10) määrittelemättömät q_A1, q_A2 | korjattu | ks. yllä | laskettu |
| fy6-10 | 10-18 (=L2-09) lukema 0,06 mN | korjattu | avain ei muutu | laskettu |
| fy6-10 | 10-3 (=L1-03) "5 C on pieni" | korjattu | | luettu |
| fy6-10 | 10-14 (=L2-05) "kuten mittauksissa" | korjattu (vain perustelu, B 1027) | data ennallaan | laskettu |
| fy6-10 | testivaraus/koevaraus | korjattu | | luettu |
| fy6-11 | teoriakuva "Homogeeninen kenttä" (data-fig plates): F-merkin valkoinen tausta katkaisee kenttäviivan (F') | odottaa opettajaa (kuvan muutos) | NYT: figures.py:247 f.tex(x+12, y+38, F, bg=True). UUSI-ehdotus: merkintä kahden viivan väliin (esim. x+8) ilman taustaa; sama kaikkiin kieliin | luettu koodista + kuvakaappaus ilman KaTeXia; katkeamaa KaTeX-leveydellä ei nähty selaimessa |
| fy6-12 | Esimerkki 3 järkevyys, sulkeet | korjattu | arviossa "Esimerkki 3", lähteessä inquiry.json:n sovellustehtävä; sqrt(4e-16 : 2e-25) = 4,5e4 m/s | laskettu |

### fy6-13, fy6-14

| luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu |
|---|---|---|---|---|
| fy6-14 | teorian kuva ominaiskäyrät | odottaa opettajaa | Pitää paikkansa: piidiodin käyrä (x ≈ 250–267 px) kulkee selitetekstien "punainen LED" ja "sininen LED" läpi (teksti alkaa x = 144). Kuvan muutos vaatii päätöksen. | luettu SVG-koordinaateista, ei katsottu selaimessa |
| fy6-14 | 14-9 Järkevyys | korjattu | ks. Muutokset | laskettu |
| fy6-14 | termit 14-22 | korjattu | ks. Muutokset | luettu |
| fy6-14 | alaindeksi R taulukoissa | korjattu | Arvio piti paikkansa (vaikka lainausta ei ollut vahvistettu) | luettu |
| fy6-14 | sama virke kahdesti | korjattu | | luettu |
| fy6-13 | liite A | ei havaintoja | liite-a.md mainitsee fy6-13:n vain luettujen sivujen luettelossa; yhteenveto samoin | luettu |

### fy6-15, fy6-16

| luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu |
|---|---|---|---|---|
| fy6-15 | esim. 1 v.7 | korjattu | 22,5 | laskettu |
| fy6-15 | 15-8 | korjattu | "tuhansia" ei päde johdoille | laskettu |
| fy6-15 | merkitsevät numerot 15-17, 15-18 (vakavin 8) | korjattu | vain perustelut ja näytetty pyöristys | laskettu |
| fy6-15 | 15-23 kieli | korjattu | kielioppi | luettu |
| fy6-16 | 16-11 (vakavin 1) | korjattu teoriassa | 11 A on opettajan B 595 mukainen; teoria yhtenäistetty tehtävään | laskettu |
| fy6-16 | 16-13 a | korjattu | 6,8 kW puuttui | luettu |
| fy6-16 | 16-20 (vakavin 6) | korjattu | epätosi yhtälö | laskettu |
| fy6-16 | merkitsevät 16-15, 16-17 | korjattu | perustelu väärä | laskettu |
| fy6-16 | merkitsevät 16-9 | ei pidä paikkaansa | 16-9 luetut arvot ovat 11 ja 5,5 kW (kaksi numeroa); 2, 5, 7, 3 kuuluvat 16-17:ään | laskettu |
| fy6-16 | latausasema-tavutus | odottaa (jaettu) | ks. Jaettuihin tiedostoihin | luettu (ei toistettu selaimessa) |
| fy6-16 | 16-22 b | korjattu (fi) | | luettu |
| fy6-16 | Esitiedot E = Pt | korjattu | W = Pt | luettu |
| fy6-16 | avauskuva | korjattu tekstivastine; pylväs odottaa opettajaa | ristikkopylväs on kuvassa oikeasti, tekstivastine sanoo "sähkölinjan pylväs"; tavallinen pylväs olisi kuvamuutos | luettu kuvasta |

### koe, Sovella, rutiinit, kortit

| luku | tehtävä | korjattu / ei pidä paikkaansa / odottaa opettajaa | perustelu | laskettu / luettu |
|---|---|---|---|---|
| koe | 7 d paljastaa 7 a | korjattu | liite-a 13 | laskettu |
| koe | 3 tarkkuus | korjattu sanamuodolla, lähtöarvot ja toleranssi ennallaan | B 1027 | laskettu |
| koe | johdannon kaksoisvirke | korjattu | liite-a 15 | luettu |
| koe | teho/energia | korjattu | liite-a 40 | laskettu |
| koe | "suojajänniteraja 120 V" | odottaa opettajaa | turvallisuustermi, virallista lähdettä ei luettu | luettu |
| koe | 2 d kertoo menetelmän ja pisteyttää sen | ei muutettu (todennäköinen ongelma) | kysymys opettajalle | luettu |
| koe | "Esimerkkiaineisto.", 120 min / 70 p, kattavuus (liite-a 40–41) | ei muutettu | makuasia / uusi tehtävä vaatii päätöksen | luettu |
| kortit | FY6.md: jännite, virta, Ohm, solmu, jännitelaki, teho/Joule | korjattu | yllä | luettu |
| kortit | puuttuvat kortit (fy6-5 potentiaali, haarautumispiste ym.; fy6-11 kenttäkäsitteet) | odottaa opettajaa | uudet kortit | luettu |
| kortit (ryhmä E) | metallipallot, kenttäviivojen päätös, konservatiivisuus, qU-suuruus, "koevaraus" | ei aihetta muutokseen | yhdessäkään FY6-kortissa ei ole näitä väitteitä eikä sanaa koevaraus | luettu |
| kortit (ryhmä A) | fy6-1:n korttien sanasto | jo kunnossa edellä tehtyjen korjausten jälkeen | vain Jännite ja Sähkövirta ovat fy6-1:n kortteja | luettu |

## Listan tilat

### fy6-1, fy6-2

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY6-01 | korjattu (sanaa "netto" ei lisätty: vain tasavirta) | content/{fi,fi-easy,en}/FY6/fy6-1/lesson.md | lint, check_i18n, check_latex |
| FY6-02 | korjattu | fy6-1 lesson.md, exit-ticket.json, kalvot.json (fi, en) | sama |
| FY6-03 | korjattu | fy6-2 lesson.md, inquiry.json | sama |
| FY6-04 | korjattu | fy6-2 lesson.md (tiivistelmä); teoria erottaa jo ihanteellisen ja todellisen mittarin; turvaohje ennallaan | sama |

Ajetut tarkistukset (kaikkien muutosten jälkeen): lint_lesson fy6-1 0 virhettä (5 vanhan tyyppistä pituusvaroitusta), fy6-2 0 virhettä (7 pituus-/taulukkovaroitusta); answers.py ja lesson-answers.py ajautuvat; check_i18n en ja fi-easy 0 virhettä; check_latex omille kuudelle kansiolle OK; needs.py check 0 virhettä. **check_lesson.py EI ajettu loppuun** (keskeytetty koordinaattorin ohjeesta): pääsession ajettava fy6-1 ja fy6-2 (erityisesti kalvon "eristeessä eivät pääse vapaasti" mahtuminen).

### fy6-3, fy6-4

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY6-05 | jo kunnossa | fy6-3 lesson.md: R = U : I on määritelmä jokaisessa pisteessä (Ominaiskäyrä-alaluku), Ohmin laki ehdolla "lämpötila pysyy samana", "Etsi virhe" erottaa tangentin; differentiaalista resistanssia ei lisätä | luettu |
| FY6-06 | jo kunnossa | fy6-3 inquiry.json koe-4 (valinnainen) tutkii poikkipinta-alan vaikutusta avoimella kysymyksellä, simulaatiossa A-säädin | luettu, simulaatiota ei ajettu |
| FY6-08 | korjattu | fy6-4 exercises/solutions.md (3 kieltä), L2-05 | answers.py, lint, i18n, latex, check_solutions |
| FY6-09 | korjattu | fy6-4 lesson.md (teoria, tiivistelmä), solutions.md L2-08 (3 kieltä) | lint, i18n, latex |

### fy6-5–7

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY6-10 | jo kunnossa | fy6-5 teoria, kaavalaatikko (ΔV = 0 johtimessa) ja tiivistelmä sanovat, että resistanssittoman johtimen eri kohdissa on sama potentiaali | luettu |
| FY6-11 | korjattu | fy6-5/lesson.md, 3 kieltä; induktiota ei mainita | lint, i18n |
| FY6-12 | korjattu (fy6-6); fy6-7 jo kunnossa | fy6-6 lesson.md, kalvot.json; fy6-7 sanoo vakiotehon teoriassa, Ydinajatuksessa ja tiivistelmässä | lint, i18n |
| FY6-13 | korjattu | fy6-6/lesson.md, 3 kieltä | lint, i18n |
| FY6-14 | korjattu | fy6-7/lesson.md, 3 kieltä; fy6-6 sanoo jo, että merkitty teho on teho nimellisjännitteellä | lint, i18n |

### fy6-8, fy6-9

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY6-15 | jo kunnossa | content/*/FY6/fy6-8/lesson.md (Kaava: E ja Rs oletetaan vakioiksi, todellisella muuttuvat; oikosulkuvirtaa ei mitata) ja inquiry.json model; yhtään oikosulkukoetta ei ohjeisteta (haku tehtävistä, inquirysta) | haku |
| FY6-16 | korjattu (tiivistelmä); teoria jo kunnossa | lesson.md 3 kieltä; rinnankytkennän "vain samanlaisia ja yhtä täysiä" on jo teoriassa ja kalvoissa; valmistajan ohjeista ks. kysymys | lint, i18n, latex |
| FY6-17 | korjattu | fy6-9 lesson.md 3 kieltä; kortti fy6-nimellisjannite jo "likiarvo"; valmistajan Wh-arvoa ei lisätty (ei välttämätön) | lint, i18n, latex |

### fy6-10–12

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY6-02 (fy6-10:n osuus) | jo kunnossa | content/*/FY6/fy6-10/lesson.md: "Eristeessä elektronit eivät pääse liikkumaan vapaasti paikasta toiseen, mutta jokaisen molekyylin varaukset siirtyvät hieman: molekyyli **polarisoituu**." fy6-1:n muotoilu (toinen ryhmä) yhtenäistettävä tähän | luettu |
| FY6-18 | korjattu | fy6-10 lesson.md (3 kieltä), kalvot.json (fi, en) | lint 0 err, i18n 0 err, LaTeX ok |
| FY6-19 | korjattu | fy6-11 lesson.md (3 kieltä), kalvot.json (fi, en) | sama |
| FY6-20 | korjattu | fy6-12 lesson.md (3 kieltä) | sama |
| FY6-21 | korjattu | fy6-12 lesson.md (3 kieltä), kalvot.json (fi, en) | sama |

### fy6-13, fy6-14

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY6-22 | jo kunnossa | content/*/FY6/fy6-13/lesson.md "Levykondensaattori": ehto (pieni etäisyys, homogeeninen kenttä, ei reunoja, eriste täyttää välin) on kaavan vieressä, samoin kalvoissa ja simulaation Mallin oletuksissa. Tiivistelmään ei lisätty (B: lukiotasolla ei johda väärään soveltamiseen). | luettu |
| FY6-23 | korjattu | content/{fi,fi-easy,en}/FY6/fy6-13/lesson.md Tiivistelmä; teoriassa vastus jo mainittu | lint, i18n, latex |
| FY6-24 | korjattu | content/*/FY6/fy6-14/lesson.md teoria ja Tiivistelmä. FY8-6-yhtenäistys kuuluu FY8:lle. | lint, i18n, latex |
| FY6-25 | korjattu | content/*/FY6/fy6-14/lesson.md Tiivistelmä; teorian läpilyöntirajaus säilytetty | lint, i18n, latex |

### fy6-15, fy6-16

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY6-26 | jo kunnossa | fy6-15 lesson.md Kaava: moottoreissa ja elektroniikassa todellinen virta voi olla suurempi kuin P:U; fy6-16 Kaava: teho lasketaan kuten tasajännitteellä | luettu; ei muutosta |
| FY6-27 | vaatii testausta | Tukesin sivuja ei voitu lukea (WebFetch HTTP 403 2026-12-25: tukes.fi/-/lataa-sahkoautosi-turvallisesti, /kodin-sahkoturvallisuus/mita-sahkotoita-saan-tehda-itse, /kodin-sahkoturvallisuus/sahko-pihapiirissa-ja-ulkona, /-/ala-kayta-pistorasiaan-kytkettavaa-aurinkopaneelia). Hakutulosten otteet eivät ole luettu lähde. Sivuja ei muutettu, tarkistuspäivää ei merkitty | ei testattu |
| FY6-28 | jo kunnossa | fy6-16 Kaava: tasainen kuorma, P = 3UI, U vaihe–nolla 230 V; 400 V -vaihtoehtokaavaa ei lisätty (ei tarvita soveltamiseen); kortti fy6-kolmivaihesahko mainitsee jo tehollisarvon ja tehokertoimen | luettu |
| FY6-29 | korjattu | fy6-16 lesson.md fi, fi-easy, en (yksi lause + tiivistelmän ehto) | check_i18n |

### koe, Sovella, rutiinit, kortit

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY6-01 (kortit) | korjattu | kortit fi, en | concept_cards check ok |
| FY6-07 | korjattu | sama | sama |
| FY6-14, 17, 20, 25, 28 (kortit) | korjattu | sama | sama |
| FY6-26 | korjattu omissa tiedostoissa | k1 j, rutiini sulake | rutiini.py check ok |
| FY6-03/04 (mittarit) | jo kunnossa omissa tiedostoissa | kokeessa ja korteissa ei ristiriitaisia mittariväitteitä | luettu |
| FY6-12 (E = Pt) | jo kunnossa omissa tiedostoissa | koe, sovella, rutiinit | luettu |

## Kysymykset opettajalle

### fy6-1, fy6-2

1. L2-03 ja L3-02: hyväksytäänkö kentissä myös pyöristetyillä rajoilla saadut 3,75 ja 0,16? Ehdotus: ei (teoria sanoo nyt säännön, palaute ohjaa).
2. L3-03 (2-21) ja väärän kytkennän kuva: piirissä vain paristo ja lamppu; lampun sammuminen riippuu pariston sisäisestä ja mittarin resistanssista. NYT: selitys pariston jännitteen putoamisella. Vaihtoehto UUSI: lisätään piiriin sarjavastus (tehtävän muutos).
3. Koe 1 (fy6-2), "lampun rinnalle": mallissa mittarin virta 136,4 mA < 200 mA, sulake ei pala, eikä mallivastaus kerro mittarin kohtaloa. Ehdotus: mallivastaukseen "mittari näyttää noin 136 mA, sulake ei pala".
4. Sulakesääntö (simulaation teksti: sulake palaa, kun virta ylittää alueen) vs. L2-06 (OL yli 200 mA). Ehdotus: sulakkeen nimellisvirta aluetta suurempi (simulaation muutos).
5. Virherajan pyöristys lähimpään (esim. 0,0823 -> 0,08) pienentää "enimmäisrajaa". Ehdotus: säilytetään FY1-sääntö.

### fy6-3, fy6-4

| nro | kysymys | ehdotus |
|---|---|---|
| 1 | fy6-3 teoria (ja kalvo "aineet"): "Siksi sen resistanssi on suuri, ja juuri lanka lämpenee." Päättely ei yksin päde (vakiojännitteellä suurempi R lämpenee vähemmän). | Perustele sarjaankytkennällä: johdossa ja langassa sama virta, joten suurin osa jännitteestä on langassa. |
| 2 | fy6-3 Ennuste 1:n vaihtoehtokuvaajat: piirretty 0,11 A -> 0,17 A, simulaatio 0,18 -> 0,25 A, I-akselilla ei lukuja (arvion havainto, en tarkistanut piirrosta). | Kuvan muutos: akselin luvut ja mallin arvot. |
| 3 | fy6-3 3-15 b: epävarmuuden arviointitapaa (R_max - R_min) : 2 ei opeteta ennen tehtävää. | Vihje tehtävään tai lyhyt maininta teoriaan. |

### fy6-5–7

| tehtävä | NYT | UUSI-ehdotus |
|---|---|---|
| fy6-5-L2-08 (5-16) | vaihtoehto "Virta ei kulu vastuksissa, joten haaroista palaa miinusnapaan yhteensä 0,30 A." on tosi mutta arvioidaan vääräksi | "...joten jokaisesta haarasta palaa 0,30 A" (muuttaa vaihtoehtoa) |
| fy6-5-L2-05 (5-13) | virheellisyyden perustelu "koska se on pienempi kuin haaravirtojen summa" | "koska haaramittarien lukemat vastaavat Ohmin lakia" |
| fy6-6-L3-04 | "teho kasvaa kummassakin yhtä paljon (1,21-kertaiseksi)", "rajallaan jo valmiiksi" | "samassa suhteessa", "lähempänä rajaansa" |
| fy6-7 teoria | "Jääkaappi käy vuorokauden ympäri" (kompressori käy mallissa 8 h) | "on kytkettynä vuorokauden ympäri" |
| fy6-7-L1-04 | 350 kWh luetaan kolmeksi numeroksi (vastaus 52,5 €) | B 1027:n mukaan nollat voisi lukea ei-merkitseviksi; ei muutettu (laskun lukema on asiayhteys) |

### fy6-8, fy6-9

**Huomio pääsessiolta:** ryhmän D lisäämä simulaation Mallin oletusten virke (litiumionikennon 4,2 V:n raja) on peruttu: se on turvallisuuteen liittyvä väite, jonka lähdettä ei ole luettu. Alla olevat "vakavin 4" -rivit ja kysymys 4 ovat siis **ehdotus, ei toteutettu**. NYT: virkettä ei ole. UUSI (ehdotus): "Todellisen litiumionikennon napajännitettä ei päästetä kennon sallitun ylärajan yli, joka on tyypillisesti noin $4{,}2\,\text{V}$. Mallissa tätä rajaa ei ole. Todellisessa pikalatauksessa kasvatetaan virtaa, ei loppujännitettä." Lähde: Tukes tai kennon datalehti, ei vielä luettu.

| nro | asia | ehdotus |
|---|---|---|
| 1 | fy6-9 valokuva: kennoissa lukee "60Ah Dummy Bolt" (katsoin kuvan), kuvateksti sanoo "Jokaisen kennon kapasiteetti on 60 Ah" | "Sähköauton akun kennojen näyttelykappaleita. Kuvan kennotyypin kapasiteetti on $60\,\text{Ah}$." |
| 2 | fy6-9 Kaava: "Akun kapasiteetti eli varaus, jonka vakiovirta siirtää ajassa t" määrittelee kapasiteetiksi minkä tahansa varauksen | "Kapasiteetti on varaus, jonka akku luovuttaa täydestä tyhjäksi. Vakiovirralla:" |
| 3 | FY6-16 turvallisuus: lisätäänkö rinnankytkentään valmistajan ohjeet (turvallisuusohjeen muutos; virallista lähdettä en lukenut) | NYT "Rinnan kytketään vain samanlaisia ja yhtä täysiä paristoja: ..." UUSI lisäksi "Noudata pariston valmistajan ohjeita." |
| 4 | vakavin 4: riittääkö mallin oletusten virke (suljetussa laatikossa), vai muutetaanko Koe 3:n jännitealue tai oletusarvo | pidä nykyiset |
| 5 | 9-18 d: mallivastauksen latausohjeita ei ole tarkistettu Tukesin aineistosta (metalause poistettu, ohjeet ennallaan) | tarkistus Tukesin sivulta ennen julkaisua |

### fy6-10–12

| kysymys (todennäköinen ongelma, ei muutettu) |
|---|
| 11-17 (L2-07): taulukon voimat (8 cm: 3,7 % pudotus, pää 33,0 uN) eivät vastaa luvun levymallia (arvion mukaan <0,1 % ja noin 45 uN; en ajanut mallia). Vaihdetaanko data (vastaus muuttuisi)? Vastauksen päätelmä "joten kenttä on homogeeninen" nojaa keskiarvoon eikä poikkeamiin. |
| 11-23 (L3-05): vaakalevyillä "poikkeuttaa sivuun / sivusuunnassa", pitäisikö olla "pystysuunnassa"? |
| 11-13 ja 11-22 d: ilmanpuhdistimen hiukkanen ei ilmassa kiihdy tasaisesti (rajanopeus). Lisätäänkö yksi virke? |
| 11-22 (L3-04): alkeisvaraus kolmella numerolla kaksinumeroisista massoista (avain 1,6017e-19). |
| 12-20 (L3-03): 4,3 mm on erotus 20 mm − 15,7 mm; näytetäänkö "noin 4 mm"? |
| 12-15 (L2-07): "kolmen numeron hajonta" ei selitä ±3 %:n hajontaa; kaksi vai kolme numeroa? |
| 10: tavoitteita (kenttäviivat, influenssi) ja 2D-superpositiota ei harjoitella; testitehtävä 3 toistaa L2-09:n (nyt kuvaaja sama). Uudet tehtävät? |
| 12: tasapotentiaalipinnasta/reittiriippumattomuudesta ei tehtävää. Uusi tehtävä? |

### fy6-13, fy6-14

| kysymys | NYT | UUSI (ehdotus) |
|---|---|---|
| Saako fy6-14:n ominaiskäyräkuvan selitteen siirtää? (lessons/FY6/fy6-14/figures.py, ominaiskayra) | Selite kuvan vasemmassa yläosassa; piidiodin käyrä kulkee sanan "LED" läpi. | Selite kuvaajan alle (kuvan korkeus kasvaa noin 90 px), käyrät ja asteikot ennallaan. |
| Lampun selitys "lamppu rajoittaa itse virtaansa" on puolitotuus (arvion todennäköinen ongelma, muuttaisi opetettavaa sisältöä; myös testitehtävän 3 mallivastaus). Muutetaanko? | Hehkulampun langan resistanssi kasvaa langan kuumetessa, joten lamppu rajoittaa itse virtaansa. | Hehkulampun langalla on resistanssi, joka on mitoitettu lampun jännitteelle, joten virta jää sopivaksi. LEDillä tällaista virtaa rajoittavaa resistanssia ei ole. |

### fy6-15, fy6-16

| kysymys | NYT | UUSI (ehdotus) | lähde |
|---|---|---|---|
| 15-22 c, turvallisuus: riittääkö "16 A < 20,5 A" | "16 A:n sulake sopii tälle johdolle" | lisää: "kun virta pysyy enintään nimellisvirrassa; pieni ylikuorma voi jatkua pitkään" | Tukes: ei luettu (403) |
| 15-23, vikavirtasuojan raja | suoja laukeaa, kun virta ylittää 30 mA; 17 mA ei laukaise | "oletetaan, että suoja laukeaa vasta 30 mA:n virralla (todellinen suoja laukeaa viimeistään silloin)" | Tukes: ei luettu; muuttaa opetettavaa sisältöä |
| 15-23 Periaate | "Sama virta kulkee ihmisen ja vikavirtasuojan läpi" | "Ihmisen läpi kulkeva virta on se virtojen ero, jonka vikavirtasuoja havaitsee." | luvun oma teoria |
| 16 teoria, asennusjärjestys | kaapeli → mittari → keskus, keskuksessa ensin pääsulakkeet | pääsulakkeet ennen mittaria; mittarin lisääminen kuvaan olisi kuvamuutos | ei tarkistettu viranomaislähteestä |
| 16-7 ja 16-14: yksivaiheinen 7,4 kW (32 A) | lähtöarvo 7,4 kW | 3,7 kW tai kolmivaiheinen asema (tehtävän arvojen muutos) | laskettu 7400/230 = 32 A |
| 16 keskuskuva | vikavirtasuoja vain latausryhmässä | suoja myös pistorasiaryhmään (kuvamuutos) | teoria fy6-15: uusissa asennuksissa pistorasiaryhmät suojataan; Tukes ei luettu |
| 16 avauskuva | ristikkopylväs ja savupiippu (kiuas on sähkökiuas) | tavallinen pienjännitepylväs, savu pois (kuvamuutos) | kuva |

### koe, Sovella, rutiinit, kortit

| nro | NYT | ehdotus |
|---|---|---|
| 1 | Koe k7: "tasajännitteen suojajänniteraja on 120 V" (tehtävä, ratkaisu, rasti) | Termiksi "pienoisjännitteen yläraja" tms. Virallinen lähde (Tukes / SFS 6000) pitää lukea ennen muutosta; en lukenut |
| 2 | k2 d: "Etsi virta, jolla jännitteiden summa on 6,0 V" | Poistetaanko vihje tehtävänannosta (helpottaa/vaikeuttaa, siksi ei tehty) |
| 3 | Koe: tehtävävalinnalla 2, 3, 7 sähköstatiikka vain monivalinnoissa g–i; ei monisilmukkaista Kirchhoffia, resistiivisyyttä eikä voimien vektorisummaa; 120 min / 70 p | Pidetäänkö ennallaan (ehdotus: kyllä; muutos vaatisi uuden tehtävän) |
| 4 | LOPS-06: mikään luettu FY6-tehtävä tai tutkimus ei pyydä rakentamaan oikeaa piiriä ja mittaamaan sitä | Uusi työ: paristo (enintään 4,5 V), lamppu/vastus ja yleismittari, fy6-2:n jälkeen; turvallisuusohje kirjoitettaisiin erikseen |
| 5 | Uudet käsitekortit (fy6-5, fy6-11) | Lisätäänkö |

## Jaettuihin tiedostoihin

### fy6-1, fy6-2

- Tavutus: sana "mittausalue" tavuttuu Mit-tau-sa-lue; poikkeus "mittaus-alue" tavutuksen poikkeuslistaan (scripts/, tablefit.py tai sen käyttämä tavuttaja; tarkkaa kohtaa en selvittänyt).
- Muistikortit (toisen agentin / jaettu): fy6-1:n "Kahden pisteen välinen sähköinen potentiaaliero", U = W/q ja "Varauksen kulkeutuminen aikayksikköä kohti" eivät vastaa luvun sanastoa (arvion todennäköinen ongelma; lähdettä en muuttanut).

### fy6-3, fy6-4

| tiedosto | tarve |
|---|---|
| (ei mitään) | |

### fy6-5–7

| tiedosto | muutos |
|---|---|
| ei mitään | |

### fy6-8, fy6-9

| asia |
|---|
| lang/fi-easy.json: kc_optional "Vapaaehtoinen" vs optional "Valinnainen" |
| fy6-8 (en): sivun lopun YO-tehtävien kuvaukset suomeksi (YO-hakemiston jaettu aineisto; en tutkinut lähdettä) |

### fy6-10–12

| tiedosto | muutos |
|---|---|
| ei mitään | |

### fy6-13, fy6-14

| tiedosto | asia |
|---|---|
| (ei mitään) | Korteissa (kortit/fy6.json, fy6-13 ja fy6-14) ei korjattavaa näihin kohtiin. |

### fy6-15, fy6-16

| asia | ehdotus |
|---|---|
| "latausasema" voi arvion mukaan katketa "latau-sasema" (fy1-1, fy1-7, fy6-16) | tavutuksen poikkeus lataus-asema jaettuun tavutukseen (templates/ tai scripts/); en toistanut selaimessa |
| curriculum.json | muutin vain fy6-16:n prior-rivin (oma kurssi); muut agentit saattavat muokata samaa tiedostoa |

### koe, Sovella, rutiinit, kortit

| tiedosto | asia |
|---|---|
| (ei muutostarpeita) | – |

## Sama virhe muualla

### fy6-1, fy6-2

- content/*/FY6/rutiinit/fy6-r-virheraja: tarkistettava sama pyöristyssääntö (en lukenut).
- fy6-1 L2-06 piiri B käyttää "lähes koko virta kulkee johdon kautta" -päättelyä; paksulla johdolla johtopäätös pätee, ei muutettu.

### fy6-3, fy6-4

| paikka | huomio |
|---|---|
| FY6/FY7 fi | hain "U = RI ⇒" rinnankytkennässä, "Sarjaankytket...", "ohmimittar", $\Omega\text{m}$: fy6-3/4:n ulkopuolella ei vastaavaa (fy6-1:n "ampeerimittari" on kelvollinen termi) |
| kortit/fy6.json | en muokannut; arvion kortti fy6-3 "kun resistanssi on vakio" (todennäköinen ongelma) kuuluu korttiagentille |

### fy6-5–7

| missä | mitä |
|---|---|
| content/*/FY6/sovella/solutions.md (fi rivit 111, 226) | "perusyksiköissä" |
| content/fi/FY6/sovella/tasks.json (rivit 10, 17) | "Oppilas" |
| fy6-10, fy6-12, fy6-13, fy6-15 exercises/solutions.md | "perusyksiköissä" (tarkista, onko johdannaisyksiköitä) |

### fy6-8, fy6-9

| virhe | missä |
|---|---|
| "perusyksiköissä" / "base units" (V, Ω) | fy6-1, fy6-5, fy6-6, fy6-10, fy6-12, fy6-13, fy6-15 ja FY6 sovella (fi, fi-easy, en) |

### fy6-10–12

| missä | mitä |
|---|---|
| muistikortit (toinen agentti) | tarkista fy6-10/11/12-korteista: metallipallojen tasanjako, "kenttäviivat päättyvät negatiivisiin", "sähköinen voima on konservatiivinen", W = qU / \|q\|U, "koevaraus" |
| fy6-11 L1-06 ratkaisu ja inquiry tarkista 1 -palaute | "lähtevät positiivisista ja päättyvät negatiivisiin": jätetty, asiayhteydessä (levyt, varaukset) oikein |
| fy6-10 answers.py, L2-09 | kommentti ja lasku käyttävät mallin arvoa 5,06 mN (30,0 nC); ratkaisu näyttää nyt lukeman 5,1 mN (30,1 ≈ 30 nC); ei muutettu |

### fy6-13, fy6-14

| paikka | havainto |
|---|---|
| FY8-6 / FY8-12 (lista) | kynnysjännitteen sanamuoto yhtenäistettävä FY6-14:n uuden virkkeen kanssa; en tarkistanut FY8:n tekstejä |
| FY6 muut inquiry.json | "U_R (V)" -otsikoita ei löytynyt muualta FY6:sta |
| fy6-14 teoria "Kuvaajan negatiivinen jännite ... siellä virta on nolla" | jätetty: koskee piirrettyä mallikuvaajaa |

### fy6-15, fy6-16

| paikka | huomio |
|---|---|
| kortit/fy6.json fy6-sahkoenergia (fy6-7) | kaava E = Pt = UIt, fy6-16 käyttää W; korttien agentin/opettajan päätös (kuuluu fy6-7:n merkintään) |
| vakavin 8: fy6-7 ja fy6-9 merkitsevät numerot | ei minun lukujani |

### koe, Sovella, rutiinit, kortit

| paikka | huomio (ei muokattu) |
|---|---|
| fy6-7/lesson.md rivi 12 | "Teho kertoo, kuinka nopeasti laite ottaa sähköenergiaa verkosta" nimellistehon yhteydessä (FY6-14); lukuryhmän tiedosto |
| check_i18n: content/fi-easy/FY6/fy6-12/lesson.md | "formulas differ from Finnish" (-$\Delta E...$); lukuryhmän tiedosto, työ saattoi olla kesken ajohetkellä |

## Kattavuus

### fy6-1, fy6-2

Laskin itse: 1-10, 1-23, check-2, fy6-2 esimerkki 1, L2-03, L2-05, L3-02, L3-05 (numeromäärä), L3-03:n päättely; answers.py ja lesson-answers.py ajettu. Muut fy6-1/fy6-2 tehtävät ja ratkaisut vain luin (fi); en- ja selkoversioista vain muutetut kohdat. En testannut: selain/ulkoasu (check_lesson kesken), simulaatiot, katselmoinnit. review/-tiedostoihin ei koskettu.

### fy6-3, fy6-4

| mitä | miten |
|---|---|
| Lasketut | answers.py ja lesson-answers.py (fy6-3, fy6-4) ajettu läpi; itse tarkistin muutosten luvut (3-12, L2-06, 4-13, 4-15, 4-22, 4-17) |
| Vain luetut | fy6-3 ja fy6-4 teoria, tutkimus, tehtävät ja ratkaisut (fi); en ja selkosuomi vain muutettujen kohtien osalta; kalvot ja exit-ticket luettu |
| Ajetut tarkistukset | lint_lesson (0 virhettä; vanhoja varoituksia), check_i18n (0), check_latex (ok), check_solutions (0 puutetta), needs.py check (0 virhettä), JSON-jäsennys |
| EI testattu | check_lesson keskeytetty (vain lint, latex, i18n ehtivät läpi fy6-3:lle): build, check_layout (360/390/768/1280; pidentyneet Kaava-rivit 4-2/4-5/4-8/4-12 pitää katsoa 360 px:llä), test_sims, test_inquiry (Koe 3/4 merkkijonoarvot). Katselmointeja ei ajettu |

### fy6-5–7

| alue | tieto |
|---|---|
| Laskettu itse | muutosten luvut: fy6-5 L3-04; fy6-6 L3-05 (7,972 A, 152,5 W, 1681 W, 1834 W), L2-06; fy6-7 L1-03, L2-08 (0,45 €), L2-10, siirto, Tutki 2 |
| Vain luettu | muut fy6-5...7 tehtävät suomeksi; en ja selkosuomi vain muutoskohdista ja hauista |
| Testit | lint_lesson (0 virhettä, vain sanamäärävaroituksia), check_i18n (0 virhettä), answers.py ja lesson-answers.py (ajuivat), needs.py check (0 virhettä), check_latex (fy6-5...7 kunnossa). check_lesson.py keskeytetty koordinaattorin pyynnöstä ennen valmistumista (selaintestit ja asettelu ajamatta; pääsessio ajaa ne) |
| Ei testattu | katselmointeja ei ajettu; review/-tiedostoihin ei koskettu; muutokset vanhentavat lukujen ja tehtäväsarjojen katselmoinnit |

### fy6-8, fy6-9

| asia |
|---|
| Ajettu: answers.py ja lesson-answers.py (fy6-8, fy6-9), lint_lesson (0 virhettä; pituusvaroituksia), check_i18n (0 virhettä), check_latex (ok), needs.py check (0 virhettä). |
| Itse laskettu: 9-2, 19,25 Wh, 45,6 Wh, täyden kennon napajännitteet. Muut fy6-9 tehtävät ja ratkaisut luettu; fy6-8 teoria, esimerkki ja havaintojen kohdat luettu, muita ratkaisuja vain haulla. |
| Ei ajettu: check_lesson.py, selaintestit ja esikatselu (koneen kuorma noin 25, oma build keskeytetty). Ei katselmointeja. |

### fy6-10–12

| kohde | tieto |
|---|---|
| laskettu itse | fy6-10 L2-05 (rivien Fr^2 ja q), L2-09, L2-10; fy6-12 ionimoottorin järkevyys |
| vain luettu | muut fy6-10/11/12-tehtävät ja ratkaisut (ei ulkoisen arvion ulkopuolista tarkistuslaskentaa) |
| ajettu | lint_lesson (0 virhettä; varoitukset pituudesta), answers.py, lesson-answers.py, check_i18n --lesson (0 virhettä), check_latex luvuittain, needs.py check (0 virhettä), JSON-jäsennys |
| ei testattu | check_lesson: build, simulaatio-, inquiry-, valintapaikka- ja asettelutarkistukset (360–1280 px) kesken: kone ylikuormitettu rinnakkaisista buildeista (load 32 / 4 ydintä), ensimmäinen build ei valmistunut ~17 min:ssa, joten pysäytin oman ajoni. Kalvojen asettelu pidentyneillä riveillä tarkistamatta |
| katselmoinnit | ei ajettu; review/-tiedostoja ei muutettu |

### fy6-13, fy6-14

| asia | tila |
|---|---|
| Laskettu itse | vain 14-9:n läpilyöntivirta; muiden tehtävien lukuarvot tarkistaa answers.py (ajettu molemmille luvuille, lisäksi lesson-answers.py) |
| Luettu | fy6-13 ja fy6-14 suomenkielinen teoria, ratkaisut (fy6-13 osittain: L2-09 ja L1-11 loppuosa), inquiry ja kalvot; tehtävänannot osin katkaistuina; en ja fi-easy vain muutetut kohdat |
| Ajettu, läpi | lint_lesson (0 virhettä, vanhat varoitukset), check_i18n --lesson (0 virhettä), check_latex molempien lukujen kaikki kielet, needs.py check (0 virhettä, 99 vanhaa varoitusta) |
| EI TESTATTU | check_lesson.py kokonaisuutena, build, test_inquiry, test_sims, check_layout (yksikään leveys): kone oli ruuhkautunut muiden ajoista (load noin 18, 4 ydintä) ja ajot katkesivat aikarajaan. check_choices ilmoitti vain, ettei site/:ssä ole sivuja. Aja pääsessiossa: check_lesson.py fy6-13 ja fy6-14, erityisesti fy6-14 L3-05 ratkaisu 360 px:llä. |
| Katselmoinnit | ei ajettu; muutokset vanhentavat molempien lukujen katselmoinnit (fy6-14 myös tehtäväsarjan) |
| review/ | ei muutettu; ei commitoitu |

### fy6-15, fy6-16

| alue | kattavuus |
|---|---|
| laskettu itse | muutettujen kohtien luvut (yllä) |
| luettu | fy6-15 ja fy6-16 teoria, tehtävät, ratkaisut (fi), inquiry, exit ticket; en/selko vain muutetut kohdat ja haut. Kaikkia 45 tehtävää en laskenut uudelleen |
| ajettu, läpäisi | lint_lesson fy6-15 ja fy6-16 (0 virhettä; varoitukset pituus- ja värivaroituksia), check_i18n --lesson molemmat (lopuksi 0 virhettä), answers.py ja lesson-answers.py molemmat, figures.py (ajan tasalla), needs.py check (0 virhettä), check_latex (6 kansiota: ok). Lint ajettiin ennen en-rivin 16-20 viimeistä korjausta |
| ei ajettu loppuun | check_lesson (layout, inquiry-testit) keskeytetty koordinaattorin pyynnöstä; pääsessio ajaa. review/checks.txt ei päivittynyt. Katselmointeja ei ajettu |
| opettajan hyväksyntä | muuttunut suomenkielinen teksti ja avauskuvan tekstivastine vaativat tavallisen hyväksynnän |

### koe, Sovella, rutiinit, kortit

| kohde | mitä tehtiin |
|---|---|
| Koe k1 e, j; k2–k7 | laskin itse (Python), kaikki täsmäsivät avaimiin ja ratkaisuihin toleranssissa; lessons/FY6/koe/answers.py ajettu |
| Koe k1 a–d, f–i | luettu ja päätelty, ei laskettavaa |
| Sovella s1–s4 | laskin itse kaikki lukuarvot; täsmäsivät |
| Pisteet | osakohtien rastit = osan pisteet (ei MISMATCH-rivejä); valintasääntöjen maksimi 20+30+20 = 70 = max_points; practice.py check OK 3 kielellä |
| Rutiinit | 19 pohjaa (fi) luettu; rutiini.py check ok; käännöksistä tarkistettu muutetut kohdat |
| Kortit | fi luettu, en muutetut kortit; concept_cards check ok |
| Kuvat | 4 webp-pohjaa (k1-switch, k3, k6, s2) ja 3 ratkaisukuvaajaa (SVG ilman KaTeXia) katsottu; k1-battery, k1-charging, s1-circuit, s3-field, rutiinien kuvat ja kuvalähteet/oikeudet EI tarkistettu |
| Testit | check_latex ok (FY6 koe, sovella, rutiinit, 3 kieltä); needs.py check 0 virhettä; lint_lesson/check_lesson ei ajettu (kohdistuvat lukuihin); sivujen rakennusta ja selaintestiä EI tehty (kone ylikuormittunut, oma build keskeytetty) |

## YO, KOE, LOPS, QA

### koe, Sovella, rutiinit, kortit

| tunnus | tila | mitä tarkistettiin ja mitä ei |
|---|---|---|
| YO-01 | jo kunnossa (otos) | ratkaisuissa "Kaava ratkaistuna"; ei käyty jokaista kohtaa rivi riviltä tästä näkökulmasta |
| YO-02 | korjattu osin | yksiköt ja pyöristys luettu; k3:n tarkkuus korjattu |
| YO-03 | jo kunnossa | k2 a, k6 b, s1 a: opiskelija piirtää kuvaajan aineistosta |
| YO-04 | jo kunnossa | k2, k6, s1: kulmakertoimen ja vakiotermin tulkinta |
| YO-05 | vaatii päätöksen | kokeessa ja Sovellassa ei tehtävää, jossa voimakuvio pitää piirtää (s3 a: muut voimat arvioidaan sanallisesti) |
| YO-06 | jo kunnossa (otos) | perustelut ratkaisuissa ja rasteissa |
| YO-07 | jo kunnossa | k3 b, k6 d–e, s1 d |
| YO-08 | jo kunnossa | useita monivaiheisia (k4, k5, k7); k2 d:n menetelmävihje, kysymys 2 |
| YO-09 | jo kunnossa osin | k1 e (energia), k4 (liike ja sähkö), k7 (energia) |
| YO-10 | jo kunnossa | k3 c–d, k6 e, k7 d–e, s1 d, s3 c |
| KOE-01 | osin | kattavuus luettu (kysymys 3); ei virallisten LOPS-tekstien matriisia |
| KOE-02 | tehty | ks. Kattavuus |
| KOE-03 | jo kunnossa | pisteet ja valintarakenne tarkistettu |
| KOE-04 | osin | vaihtoehtoiset tarkkuudet lisätty k3:een; muita menetelmiä ei käyty kattavasti |
| KOE-05 | osin | ks. Kuvat |
| KOE-06 | korjattu | k1 j oletus; k7 d jännite |
| KOE-07 | vaatii päätöksen | 120 min / 70 p (YTL:ssä väljempi); kysymys 3 |
| KOE-08 | jo kunnossa | laadullisia kohtia ja aineistoja on |
| KOE-09 | jo kunnossa | johdannossa jatkovirheperiaate |
| KOE-10 | ei tarkistettu | palautetekstit tulevat jaetuista tiedostoista |
| LOPS-06 | osin, puute ehdotuksena | Mittaaminen: fy6-2 (teoria, tehtävät fy6-2-L1-01…08, simulaatiot), fy6-3 ja fy6-4 (mittarit piirissä; fy6-4-L1-04), fy6-5 (potentiaalimittaus simulaatiossa), fy6-8-L1-06 (napajännite), koe k1 a–b, k3 b, sovella s1. Turvallisuus: fy6-15 (mm. L1-06, L1-07), fy6-16, fy6-8 (oikosulku), koe k1 j, k7 d. Oikean piirin rakentamista ei harjoitella (kysymys 4). Virallisia LOPS-tekstejä ei luettu; tehtävät etsitty sanahaulla |
| QA-03 | tehty omille tiedostoille | ks. Kattavuus |
| QA-04 | osin | ks. Kuvat |
| QA-05 | osin | avaimet ja toleranssit laskettu; kenttiä ei kokeiltu selaimessa |

Huomio pääsessiolle: FY6-sovellan ja FY6-kokeen arvioinnit olivat HEADissa ajan tasalla (kaikki 3 kieltä), ja nyt ne ovat vanhentuneet (status draft). Build poistaa silloin sivut FY6-sovella ja FY6-koe julkaistulta sivustolta, kunnes arvioinnit on ajettu (tai muutos peruttu). Sovellassa muutos on vain johdannon kaksoisvirke: sen voi perua, jos sovellaa ei haluta arvioida uudelleen. Rutiinien (sulake, sahkon-hinta, virheraja) arviointisormenjälkiä en tarkistanut.


## STYLE-FY5-8: FY6:n seitsemän tekstikorjausta

Lähde: `STYLE-FY5-8.md` (haara claude/korjauslista-style-fy5-8). Kaikki seitsemän hyväksytty, ei hylättyjä.

| kohta | muutos | kielet |
|---|---|---|
| fy6-5 solutions 39 | lauseen loppuun piste (630 V Ω, 2100 Ω²) | fi, fi-easy, en |
| fy6-5 solutions 184 | "Lasku 6 V" → "Jännite 6 V" (en: A voltage of 6 V) | fi, fi-easy, en |
| fy6-5 solutions 189 | "lähteiden yhteinen teho ja vastusten yhteinen teho ovat molemmat" | fi (fi-easy, en olivat kunnossa) |
| fy6-8 inquiry:485 | mallivastauksen lause selkeytetty (puolet sisäisen resistanssin jännitteestä, ryhmän resistanssi R_s:2) | fi, fi-easy, en |
| fy6-11 exercises:148, solutions:77 | "suuruusluokaltaan 10⁴ V", "noin kymmenen kilovoltin luokka" | fi, fi-easy, en |
| fy6-11 solutions:34 | "kuten levyilläkin" | fi (fi-easy, en olivat kunnossa) |
| fy6-15 lesson:82 | "Ihmistä sulake suojaa vain" | fi (fi-easy, en olivat kunnossa) |

## PED-08: valmiit ehdotukset (opettaja päättää; sivuille ei lisätty mitään)

Jokaisessa luvussa yksi alun tavoite ei näy Testaa ja arvioi -osion kysymyksissä. Paikka: osion viimeisen tehtävän (`tarkistus-3`) jälkeen, ennen Pohdintatehtävää, tai pohdintatehtävän toiseksi kysymykseksi. Luvut on laskettu.

**fy6-4** (tavoite: sekakytkennän virrat ja jännitteet). Laskutehtävä: "9,0 V:n paristoon on kytketty 60 Ω:n vastus sarjaan 90 Ω:n ja 45 Ω:n rinnankytkennän kanssa. Kuinka suuri virta kulkee 45 Ω:n vastuksen läpi? Vastaa milliampeereina." Vastaus 67 mA (R_rinn = 30 Ω, R = 90 Ω, I = 0,10 A, U_rinn = 3,0 V, I = 3,0 V : 45 Ω). Palautteet: oikein "Ratkaisit kytkennän vaiheittain."; 100 mA "Tämä on pääjohdon virta. Se jakautuu rinnakkaisiin haaroihin."; 200 mA "45 Ω:n vastuksen yli ei ole koko pariston jännite."

**fy6-7** (tavoite: sähkölasku). Laskutehtävä: "Mittarin lukema on kuun alussa 8 120 kWh ja lopussa 8 320 kWh. Energia maksaa 15 snt/kWh ja perusmaksu on 8,00 €. Kuinka suuri lasku on?" Vastaus 38 € (200 kWh · 0,15 € + 8,00 €). Palautteet: 30 € "Perusmaksu puuttuu."; 1 256 € "Kulutus on lukemien erotus, ei loppulukema."; 3 008 € "Muunna sentit euroiksi."

**fy6-9** (tavoite: miksi latausvirta pienenee). Käsitetehtävä: "Akkua ladataan vakiojännitteisellä laturilla. Miksi latausvirta pienenee akun täyttyessä?" Vaihtoehdot: (oikein) "Akun lähdejännite kasvaa, joten laturin ja akun jännite-ero pienenee." (I = (U_lat − E) : R_kok); (väärä) "Laturista loppuu energia." → "Laturi saa energiaa verkosta."; (väärä) "Virtaa kuluu akussa, joten sitä on vähemmän jäljellä." → "Virta ei kulu: sama virta kulkee koko piirissä."

**fy6-10** (tavoite: kenttäviivat). Käsitetehtävä: "Mikä kuvaa negatiivisen pistevarauksen sähkökenttää?" Vaihtoehdot: (oikein) "Kenttäviivat tulevat joka suunnasta kohti varausta ja ovat tiheimmässä varauksen lähellä, missä kenttä on voimakkain."; (väärä) "Viivat lähtevät varauksesta ulospäin." → "Näin piirretään positiivisen varauksen kenttä."; (väärä) "Viivat ovat ympyröitä varauksen ympärillä." → "Pistevarauksen kentän suunta on säteen suuntainen."

**fy6-14** (tavoite: etuvastus). Laskutehtävä: "LED kytketään 9,0 V:n lähteeseen. LEDin jännite on 2,0 V ja sen virraksi halutaan 15 mA. Kuinka suuri etuvastus tarvitaan?" Vastaus 4,7 · 10² Ω (R = (9,0 − 2,0) V : 0,015 A). Palautteet: 600 Ω "Vähennä LEDin jännite lähteen jännitteestä."; 130 Ω "Vastuksen yli on lähteen ja LEDin jännitteiden erotus, ei LEDin jännite."; 0,47 Ω "Muunna milliampeerit ampeereiksi."

**fy6-15** (tavoitteet: ryhmäjohdon virta ja kehon virta; kaksi vaihtoehtoa, valitse toinen tai molemmat). (a) "Samaan 16 A:n sulakkeella suojattuun ryhmäjohtoon (230 V) on kytketty 2 000 W:n ja 1 200 W:n laitteet. Kuinka suuri on kokonaisvirta, ja ylittyykö sulakkeen nimellisvirta?" Vastaus 14 A, ei ylity (3 200 W : 230 V). Palaute 8,7 A: "Molempien laitteiden virta lasketaan yhteen." (b) "Märällä iholla virtatien resistanssi on noin 1,0 kΩ. Kuinka suuri virta kulkee kehon läpi, jos kosketusjännite on 230 V?" Vastaus noin 0,23 A, hengenvaarallinen. Palaute 230 A: "Muunna kilo-ohmit ohmeiksi." Luvut ovat luvun omia; kuivan ihon tapausta ei esitetä turvallisena.

## Jaettuihin tiedostoihin (lisäys)

- `scripts/round.py` (esitarkistus) etsii moduulia `zxing_cpp`, mutta paketti `zxing-cpp` asentaa moduulin `zxingcpp`: round.py keskeytyy, vaikka paketti on asennettu. Kierretty tässä istunnossa väliaikaisella shimillä, jaettua tiedostoa ei muutettu.

## fy6-12: elektronin 40-kertainen hidastus (koordinaattorin lisäys)

Ei muutosta. NYT: *Käyttöohje*-laatikko kertoo jo kaikilla kolmella kielellä (myös mainissa): "Elektronin liike näytetään 40 kertaa hitaampana kuin protonin ja alfahiukkasen; vertaa todellisia aikoja lukemista." UUSI (vain jos opettaja haluaa lauseen Mallin oletukset -laatikkoon): sama lause siirrettynä, ei toistettuna.

## Katselmointien viimeistelyhuomiot (eivät estäneet; ei muutettu)

- **Koe k7 d (mainissa jo ennestään, koskee turvallisuuskuvausta → opettaja):** "voi vapauttaa suuren osan siitä valokaarena ja lämpönä" ja "hetkessä". 51,2 V · 6,4 kA ≈ 330 kW, joten 10 kWh vapautuisi noin kahdessa minuutissa, pääosin kennoissa. Ehdotus: energia vapautuu hyvin nopeasti, suurimmaksi osaksi kennoissa ja osaksi valokaaressa.
- Koe k1 j: lisätty lause "Laske virta tässä mallissa kaavalla I = P : U" nimeää menetelmän monivalinnassa (pedagogiikka).
- Sovella s4 d (fi, fi-easy): "kondensaattorin varattu energia" → "varastoitunut energia".
- Rutiinit: fy6-r-sulake ei mainitse, että pieni ylikuorma voi kestää pitkään ennen sulakkeen palamista; fy6-r-sahkon-hinta (en) käyttää "snt/kWh".
- fy6-1 L3-05 b: näyttää 14,5 h ja vastaa 14 h (pyöristämätön 14,46 h); fy6-10 L3-02 "perusyksiköissä" (muualla "SI-yksiköissä").
- Ulkoasu (kokeen ja rutiinien katselmointi): fy6-k3:n päällekkäiset murtolausekkeet 390 px:llä ja k6:n tasapainonimiö koskettaa kuvan reunaa; sulake-rutiinin monivalinnan palaute alkaa kiinni *Tarkista*-napissa (jaettu tyyli).
