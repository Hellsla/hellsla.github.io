# FY1: uusien tehtävien ehdotukset ohuille tavoitteille (luonnos, ei vielä hyväksytty)

10 tehtävää, jotta tavoitteilla fy1-1-t1, fy1-1-t3, fy1-2-t2 ja fy1-8-t1 on kolme päätehtävää. Vain suomeksi; mitään ei ole lisätty `exercises.json`-tiedostoihin. Science- ja pedagogy-reviewer tarkistivat luonnoksen kerran (2027-01-01), ja korjaukset on tehty; korjattua versiota ei ole tarkistettu uudelleen. Kuvia ei ole vielä piirretty. Kuvaan perustuvia on kolme (1-L2-08, 2-L2-10, 8-L3-06).

## fy1-1-L1-12

Taso 1 · tavoite fy1-1-t1 · järjestämistehtävä (`order`)

**Tehtävä:** Lasillinen vettä koostuu vesimolekyyleistä. Järjestä rakenteen osat suurimmasta pienimpään ($1$ = suurin).

Osat oikeassa järjestyksessä ja niiden palaute:
1. vesimolekyyli: Molekyyli koostuu atomeista.
2. happiatomi: Atomi on molekyylin osa.
3. happiatomin ydin: Ydin on atomin keskellä.
4. protoni: Protoni on ytimen osa.
5. kvarkki: Protoni koostuu kolmesta kvarkista.

**Vihje:** Kysy jokaisesta parista: kumpi on toisen sisällä?

**Ratkaisu**
**Kysytty:** osien järjestys suurimmasta pienimpään
**Periaate:** Aine koostuu sisäkkäisistä rakenteista: kukin osa on edellistä pienempi ja kuuluu siihen.
**Mallivastaus:** Vesimolekyyli, happiatomi, happiatomin ydin, protoni, kvarkki. Vesimolekyylissä on yksi happiatomi ja kaksi vetyatomia, atomin keskellä on ydin, ytimessä on protoneja ja neutroneja, ja protonissa on kolme kvarkkia.

## fy1-1-L2-08

Taso 2 · tavoite fy1-1-t1 · monivalinta · kuva

**Kuva:** Kaavamainen heliumatomi, ei mittakaavassa (keskellä 2 protonia, merkkinä plus, ja 2 neutronia; ulkopuolella 2 elektronia, merkkinä miinus): nuoli A osoittaa atomin keskellä olevaan koko hiukkasryppääseen, B ryppään ulkopuolella olevaan pieneen hiukkaseen, C yhteen ryppään plusmerkkiseen hiukkaseen ja D C:n suurennoksessa yhteen sen kolmesta osasta.

**Tehtävä:** Kuvassa on heliumatomin kaavakuva, joka ei ole mittakaavassa. Millä kirjaimilla merkityt osat ovat alkeishiukkasia eli hiukkasia, joilla ei tiettävästi ole pienempiä osia?

- **B ja D** (oikea). Palaute: Oikein: B on elektroni ja D kvarkki, eikä kummallakaan tiettävästi ole osia.
- Vain D. Palaute: Myös elektroni (B) on alkeishiukkanen.
- C ja D. Palaute: Protoni (C) koostuu kolmesta kvarkista, joten se ei ole alkeishiukkanen.
- A, B ja C. Palaute: Ydin (A) koostuu protoneista ja neutroneista, ja protoni (C) kvarkeista.

**Vihje:** Tunnista ensin, mikä rakenteen osa kukin kirjain on.

**Ratkaisu**
**Kysytty:** kuvan alkeishiukkaset
**Periaate:** Alkeishiukkasella ei tiettävästi ole pienempiä osia.
**Mallivastaus:** A on atomiydin, joka koostuu protoneista ja neutroneista. B on elektroni. C on protoni, joka koostuu kolmesta kvarkista. D on kvarkki. Alkeishiukkasia ovat siis B ja D.

## fy1-1-L3-06

Taso 3 · tavoite fy1-1-t1 · lukuvastaus (`exact`)

**Tehtävä:** Vesimolekyylissä on kaksi vetyatomia ja yksi happiatomi. Kummankin vetyatomin ytimessä on yksi protoni eikä yhtään neutronia. Happiatomin ytimessä on $8$ protonia ja $8$ neutronia. Atomit ovat sähköisesti neutraaleja. Kuinka monesta alkeishiukkasesta molekyyli koostuu, kun protonissa ja neutronissa ajatellaan olevan vain kolme kvarkkia kummassakin?

**Vastaus:** 64 kpl, `"exact": true` (63 tai 65 ei kelpaa).

**Vihje:** Laske ensin protonit, neutronit ja elektronit. Mitkä niistä ovat alkeishiukkasia?

**Ratkaisu**
**Annettu:** kummassakin vetyatomissa 1 protoni; happiatomissa 8 protonia ja 8 neutronia
**Kysytty:** alkeishiukkasten lukumäärä $N$
**Periaate:** Alkeishiukkasia ovat kvarkit ja elektronit. Protonissa ja neutronissa on tässä mallissa kummassakin kolme kvarkkia. Neutraalissa atomissa on yhtä monta elektronia kuin protonia.
**Kaava:** $$\begin{aligned} N &= 3\,(N_\text{p} + N_\text{n}) + N_\text{e} \end{aligned}$$
**Muunnokset:** Ei tarvita: kaikki ovat lukumääriä.
**Sijoitus:** Protoneja on $N_\text{p} = 2\cdot 1 + 8 = 10$, neutroneja $N_\text{n} = 8$ ja elektroneja $N_\text{e} = 10$. $$\begin{aligned} N &= 3\cdot(10 + 8) + 10 \\ &= 64 \end{aligned}$$
**Vastaus:** $64$ alkeishiukkasta. Lukumäärä on tarkka, joten sitä ei pyöristetä.
**Järkevyys:** Kvarkkeja on $54$ ja elektroneja $10$. Molekyylissä on $18$ protonia ja neutronia.

## fy1-1-L1-13

Taso 1 · tavoite fy1-1-t3 · monivalinta

**Tehtävä:** Kiipeilijä roikkuu köyden varassa. Köysi kestää, koska sen kuitujen atomit ja molekyylit pysyvät kiinni toisissaan. Mikä perusvuorovaikutus pitää niitä yhdessä?

- **Sähkömagneettinen vuorovaikutus** (oikea). Palaute: Oikein: atomeja ja molekyylejä sitovat toisiinsa varattujen hiukkasten väliset sähköiset vuorovaikutukset.
- Gravitaatio. Palaute: Gravitaatio vetää kiipeilijää alas, mutta atomien välillä se on aivan liian heikko pitämään köyttä koossa.
- Vahva vuorovaikutus. Palaute: Vahva vuorovaikutus ulottuu vain atomiytimen kokoiselle etäisyydelle, ei atomista toiseen.
- Heikko vuorovaikutus. Palaute: Heikko vuorovaikutus aiheuttaa eräitä radioaktiivisia hajoamisia eikä pidä rakenteita koossa.

**Vihje:** Kuinka kaukana toisistaan vierekkäiset atomit ovat, ja mitkä vuorovaikutukset ulottuvat niin kauas tai ovat siellä kyllin voimakkaita?

**Ratkaisu**
**Kysytty:** köyden atomeja yhdessä pitävä perusvuorovaikutus
**Periaate:** Sähkömagneettinen vuorovaikutus sitoo elektronit atomeihin ja atomit molekyyleiksi. Myös arjen tukivoimat ja jännitysvoimat perustuvat siihen.
**Mallivastaus:** Sähkömagneettinen vuorovaikutus. Gravitaatio vetää kiipeilijää alaspäin, ja köyden rakenne kestää sen atomien välisten sähköisten vuorovaikutusten ansiosta.

## fy1-1-L2-09

Taso 2 · tavoite fy1-1-t3 · väittämätehtävä (`statements`)

**Tehtävä:** Arvioi, ovatko väitteet tosia.

1. Salaman selittää gravitaatio, koska salama lyö pilvestä alaspäin. **Epätosi.** Palaute: Salama on sähkövarausten purkautuminen, joten se kuuluu sähkömagneettiseen vuorovaikutukseen.
2. Kuun gravitaatio aiheuttaa pääosan vuorovedestä. **Tosi.** Palaute: Kuu vetää merivettä ja Maata eri tavoin eri puolilla Maata.
3. Hiili-14-ytimen hajoaminen typpi-14-ytimeksi on sähkömagneettinen ilmiö, koska siinä syntyy elektroni. **Epätosi.** Palaute: Tässä beetahajoamisessa ytimen neutroni muuttuu protoniksi, ja sen aiheuttaa heikko vuorovaikutus.
4. Sähkömagneettinen vuorovaikutus pitää protonin kvarkit yhdessä, koska kvarkeilla on sähkövaraus. **Epätosi.** Palaute: Kvarkit sitoo toisiinsa vahva vuorovaikutus.

**Vihje:** Mieti, liittyykö ilmiö massoihin, sähkövarauksiin, ytimen hajoamiseen vai kvarkkeihin.

**Ratkaisu**
**Kysytty:** kunkin väitteen totuus
**Periaate:** Gravitaatio vaikuttaa massojen ja sähkömagneettinen vuorovaikutus varausten välillä. Vahva vuorovaikutus sitoo kvarkit, ja heikko aiheuttaa beetahajoamisen.
**Mallivastaus:** 1 epätosi (sähkömagneettinen), 2 tosi, 3 epätosi (heikko), 4 epätosi (vahva).

## fy1-1-L3-07

Taso 3 · tavoite fy1-1-t3 · sanallinen vastaus

**Tehtävä:** Astronautti leijuu avaruusasemalla, joka kiertää Maata noin $400\,\text{km}$:n korkeudella. Opiskelija väittää: ”Astronautti leijuu, koska avaruudessa ei ole gravitaatiota.” Onko väite oikein? Perustele aseman liikkeen avulla. Mikä perusvuorovaikutus pitää astronautin kehon molekyylit yhdessä?

**Vihje:** Mitä asemalle tapahtuisi, jos mikään ei vetäisi sitä kohti Maata?

**Ratkaisu**
**Kysytty:** arvio väitteestä sekä kaksi perusvuorovaikutusta
**Periaate:** Gravitaatio vaikuttaa kaikkien massallisten kappaleiden välillä ja ulottuu kauas. Atomeja ja molekyylejä sitoo sähkömagneettinen vuorovaikutus.
**Mallivastaus:** Väite on väärä. Gravitaatio pitää aseman radallaan: ilman sitä asema ei kiertäisi Maata vaan jatkaisi matkaansa suoraan eteenpäin. $400\,\text{km}$:n korkeudella Maan gravitaatio on vielä noin $90\,\%$ siitä, mitä se on maan pinnalla. Astronautti leijuu, koska hän ja asema ovat koko ajan vapaassa pudotuksessa: molemmat kiertävät Maata samaa rataa, joten astronautti ei paina lattiaa vasten. Kehon molekyylit pitää yhdessä sähkömagneettinen vuorovaikutus.

**Arvon perustelu:** $(6371 : 6771)^2 \approx 0{,}89$; Maan säde $6371\,\text{km}$ (MAFY). Gravitaation heikkeneminen etäisyyden neliössä ei kuulu FY1:een, joten luku annetaan vain mallivastauksessa.

## fy1-2-L1-11

Taso 1 · tavoite fy1-2-t2 · monivalinta

**Tehtävä:** Opiskelija pyöräilee kouluun. Karttapalvelun mukaan matka on $1{,}2\,\text{km}$, ja sekuntikello näyttää ajaksi $251\,\text{s}$. Laskin antaa keskinopeudeksi $4{,}780876\,\text{m/s}$. Miten tulos kannattaa ilmoittaa?

- **$4{,}8\,\text{m/s}$** (oikea). Palaute: Oikein: matkassa on kaksi merkitsevää numeroa, joten tuloksessakin on kaksi.
- $4{,}780876\,\text{m/s}$. Palaute: Laskimen kaikki numerot antavat ymmärtää, että matka tunnettaisiin millimetrien tarkkuudella.
- $4{,}78\,\text{m/s}$. Palaute: Ajassa on kolme merkitsevää numeroa, mutta matkassa vain kaksi. Epätarkin tieto ratkaisee.
- $5\,\text{m/s}$. Palaute: Pyöristit liikaa: yksi merkitsevä numero hukkaa tietoa, joka lähtöarvoissa on.

**Vihje:** Kummassa lähtöarvossa on vähemmän merkitseviä numeroita?

**Ratkaisu**
**Kysytty:** tuloksen sopiva esitystapa
**Periaate:** Jakolaskun tulos annetaan niin monella merkitsevällä numerolla kuin epätarkimmassa lähtöarvossa on.
**Mallivastaus:** $4{,}8\,\text{m/s}$. Matkassa $1{,}2\,\text{km}$ on kaksi merkitsevää numeroa ja ajassa $251\,\text{s}$ kolme, joten tulos pyöristetään kahteen.

## fy1-2-L2-10

Taso 2 · tavoite fy1-2-t2 · monivalinta · kuva

**Kuva:** Urheilukellon näyttö: matka $5{,}02\,\text{km}$, aika $27{:}14$ (minuutit ja sekunnit).

**Tehtävä:** Kuvassa on urheilukellon näyttö lenkin jälkeen. Mikä on juoksijan keskinopeus ilmoitettuna niin monella merkitsevällä numerolla kuin näytön lukemat oikeuttavat?

- **$3{,}07\,\text{m/s}$** (oikea). Palaute: Oikein: matkassa on kolme merkitsevää numeroa ja ajassa neljä, joten tulokseen tulee kolme.
- $3{,}1\,\text{m/s}$. Palaute: Pyöristit liikaa: matkassa $5{,}02\,\text{km}$ on kolme merkitsevää numeroa.
- $3{,}0722\,\text{m/s}$. Palaute: Matkassa on vain kolme merkitsevää numeroa, joten viisi numeroa antaa liian tarkan kuvan.
- $3{,}08\,\text{m/s}$. Palaute: Luit ajan $27{:}14$ desimaalilukuna $27{,}14\,\text{min}$. Se on $27\,\text{min}\ 14\,\text{s} = 1634\,\text{s}$.

**Vihje:** Muunna ensin aika sekunneiksi. Vertaa sitten matkan ja ajan merkitsevien numeroiden määrää.

**Ratkaisu**
**Annettu:** $s = 5{,}02\,\text{km}$, $t = 27\,\text{min}\ 14\,\text{s}$
**Kysytty:** keskinopeus $v$ yksikössä $\text{m/s}$
**Periaate:** Keskinopeus on matka jaettuna ajalla. Tulokseen tulee yhtä monta merkitsevää numeroa kuin epätarkimmassa lähtöarvossa.
**Kaava:** $$\begin{aligned} v &= \frac{s}{t} \end{aligned}$$
**Muunnokset:** $s = 5020\,\text{m}$ ja $t = 27\cdot60\,\text{s} + 14\,\text{s} = 1634\,\text{s}$.
**Sijoitus:** $$\begin{aligned} v &= \frac{5020\,\text{m}}{1634\,\text{s}} \\ &= 3{,}0722\ldots\,\text{m/s} \end{aligned}$$
**Vastaus:** $v \approx 3{,}07\,\text{m/s}$. Matkassa $5{,}02\,\text{km}$ on kolme merkitsevää numeroa ja ajassa neljä.
**Järkevyys:** $3{,}07\,\text{m/s}$ on noin $11\,\text{km/h}$, joka on tavallinen lenkkivauhti.

## fy1-8-L2-08

Taso 2 · tavoite fy1-8-t1 · sanallinen vastaus

**Tehtävä:** Opiskelija haluaa tutkia puhelimensa latautumista ja kirjoittaa tutkimuskysymykseksi: ”Onko pikalaturi hyvä?” Miksi kysymykseen ei voi vastata mittaamalla? Muotoile parempi tutkimuskysymys ja siihen testattava hypoteesi perusteluineen.

**Vihje:** Mitä muutat, ja mitä mittaat?

**Ratkaisu**
**Kysytty:** kysymyksen puute, uusi tutkimuskysymys ja hypoteesi
**Periaate:** Tutkimuskysymykseen voi vastata mittaamalla. Hypoteesi on perusteltu ennuste, jonka mittaus voi osoittaa vääräksi.
**Mallivastaus:** Sana ”hyvä” ei kerro, mitä mitataan. Parempi kysymys on esimerkiksi: ”Kuinka monta prosenttiyksikköä puhelimen akun varaus kasvaa $30$ minuutissa pikalaturilla ja kuinka monta tavallisella laturilla?” Muutettava muuttuja on laturi ja mitattava muuttuja varauksen kasvu. Hypoteesi: ”Pikalaturilla varaus kasvaa $30$ minuutissa enemmän kuin tavallisella laturilla, koska pikalatausta tukeva puhelin ottaa siitä suuremman tehon.” Hypoteesi osoittautuu vääräksi, jos varaus kasvaa pikalaturilla yhtä paljon tai vähemmän. Puhelin, latausjohto, käyttö latauksen aikana ja lähtövaraus pidetään samoina.

## fy1-8-L3-06

Taso 3 · tavoite fy1-8-t1 · sanallinen vastaus · kuva

**Kuva:** Kumilenkki on pingotettu viivaimen päähän ja venytetty taaksepäin; merkittynä venytys $x$ ja lattiaan merkittynä lennon pituus $d$.

**Tehtävä:** Kuvassa on koejärjestely, jossa kumilenkki ammutaan viivaimen päästä. Kirjoita tutkimuskysymys, johon järjestelyllä voi vastata, ja siihen hypoteesi perusteluineen. Kerro lopuksi, millainen mittaustulos osoittaisi hypoteesisi vääräksi.

**Vihje:** Kuvaan on merkitty kaksi pituutta. Kumman voit valita itse?

**Ratkaisu**
**Kysytty:** tutkimuskysymys, hypoteesi ja hypoteesin kumoava tulos
**Periaate:** Tutkimuskysymys yhdistää muutettavan ja mitattavan suureen. Hypoteesista seuraa jotain mitattavaa, joka voi osoittautua vääräksi.
**Mallivastaus:** Tutkimuskysymys: ”Miten kumilenkin lennon pituus $d$ riippuu venytyksestä $x$, kun lenkki, ampumakorkeus ja suunta pidetään samoina?” Hypoteesi: ”Mitä suurempi venytys $x$ on, sitä pidemmälle lenkki lentää, koska enemmän venytetty kumi vetää voimakkaammin, joten lenkki lähtee nopeammin.” Hypoteesi osoittautuisi vääräksi, jos $d$ ei kasvaisi, kun $x$ kasvaa, tai jos se pienenisi, ja ero olisi selvästi mittausepävarmuutta suurempi. Muukin perusteltu hypoteesi kelpaa, jos mittaus voi kumota sen.

