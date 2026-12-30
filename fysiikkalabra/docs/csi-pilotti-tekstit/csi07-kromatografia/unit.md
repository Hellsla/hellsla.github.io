# Kromatografia ja dokumenttitutkimus

> **Miksi** kaksi mustaa kynänjälkeä voi näyttää paperilla täsmälleen samalta mutta erota toisistaan, kun vesi kulkee niiden läpi?

[KUVA: csi07-hero]

## Ydinajatus

Vesiliukoisen huopakynän musta muste on usein usean väriaineen seos, ja eri valmistajat käyttävät eri seoksia. Silmä näkee seoksen mustana, joten kaksi eri mustetta voi näyttää paperilla samalta.

**Kromatografia** on erotusmenetelmä, jossa seoksen aineet kulkevat eri matkan, koska ne viihtyvät eri tavoin kahdessa faasissa. **Liikkuva faasi** kuljettaa aineita mukanaan. **Paikallaan pysyvä faasi** eli stationaarifaasi pidättää niitä. Paperikromatografiassa liikkuva faasi on liuotin, joka nousee paperissa kapillaari-ilmiön vuoksi: neste imeytyy itsestään kuitujen välisiin kapeisiin rakoihin. Paikallaan pysyvä faasi on paperin selluloosakuidut ja niihin sitoutunut vesi.

[KUVA: csi07-faasit]

Jokainen väriaine jakautuu omalla tavallaan faasien kesken. Aine, joka liukenee hyvin liikkuvaan faasiin ja tarttuu heikosti paperiin, kulkee pitkälle. Aine, joka tarttuu paperiin voimakkaasti, jää lähelle lähtöviivaa. Kun liuotin on noussut tarpeeksi, seoksen aineet näkyvät erillisinä täplinä tai vyöhykkeinä. Tätä kuviota sanotaan kromatogrammiksi.

```pysahdy
Mustasta musteesta erottuu kromatogrammissa sininen ja keltainen vyöhyke. Mitä se kertoo musteesta?
---
Musteessa on ainakin kaksi väriainetta. Niitä voi olla enemmänkin, jos kaksi ainetta kulkee tällä liuottimella saman matkan.
```

Dokumenttitutkimuksessa kromatogrammia käytetään vertailuun: onko merkinnän muste samanlaista kuin jonkin tunnetun kynän muste? Vertailu vaatii luvun, jonka voi mitata ja toistaa. Se luku on $R_\text{f}$-arvo.

Tämä luku on kaksi oppituntia. Ensimmäisellä ajat kynien K1–K6 musteet ja mittaat niiden $R_\text{f}$-arvot ja toistettavuuden. Toisella vertaat lokikirjan merkintöjen musteita kyniin (todiste EV-12).

## Kaava: Rf-arvo

### Määritelmä

```latex
R_\text{f} = \frac{d_\text{aine}}{d_\text{liuotin}}
```

missä $d_\text{aine}$ on matka lähtöviivalta täplän keskikohtaan ja $d_\text{liuotin}$ matka lähtöviivalta liuotinrintamaan. Molemmat mitataan samassa yksikössä, joten $R_\text{f}$ on paljas luku väliltä $0$–$1$. Arvo $0$ tarkoittaa, että aine jäi lähtöviivalle, ja arvo $1$, että se kulki rintaman mukana.

[KUVA: csi07-rf]

Suhde lasketaan, koska liuotin ei nouse joka kerta yhtä pitkälle. Jos rintama nousee kaksi kertaa pidemmälle, täpläkin kulkee noin kaksi kertaa pidemmälle, ja suhde pysyy samana.

### Mistä Rf riippuu

$R_\text{f}$ ei ole aineen vakio. Se riippuu liuottimesta, paperista ja lämpötilasta. Siksi kahta $R_\text{f}$-arvoa saa verrata vain, jos ne on mitattu samalla liuottimella, samanlaisella paperilla ja samoissa oloissa. Luotettavin vertailu saadaan, kun näytteet ajetaan samalla paperilla vierekkäin.

```pysahdy
Kahdella täplällä on sama Rf vedessä. Ovatko ne varmasti samaa ainetta?
---
Eivät. Kaksi eri ainetta voi kulkea yhdellä liuottimella saman matkan. Toinen liuotin voi erottaa ne. Sama $R_\text{f}$ tarkoittaa ”ei eroa tässä kokeessa”.
```

### Epävarmuus

$R_\text{f}$-arvon epävarmuus tulee kahdesta lähteestä. **Lukutarkkuus:** täplä on leveä ja rintama voi olla vino, joten etäisyydet tunnetaan vain noin millimetrin tarkkuudella. Suurin ja pienin mahdollinen arvo saadaan näin:

```latex
R_\text{f,max} = \frac{d_\text{aine} + \Delta d}{d_\text{liuotin} - \Delta d}
\qquad
R_\text{f,min} = \frac{d_\text{aine} - \Delta d}{d_\text{liuotin} + \Delta d}
```

missä $\Delta d$ on yhden etäisyyden lukutarkkuus. **Toistettavuus:** kun sama näyte ajetaan kolmesti, tulokset eroavat hieman. Silloin tulos on keskiarvo, ja epävarmuudeksi otetaan puolet vaihteluvälistä:

```latex
\Delta R_\text{f} = \frac{R_\text{f,suurin} - R_\text{f,pienin}}{2}
```

Epävarmuus pyöristetään ylöspäin. Jos toistettavuus on huonompi kuin lukutarkkuus, käytetään toistettavuutta.

### Milloin kaksi näytettä sopii yhteen

Kaksi kromatogrammia ovat **yhteensopivia**, jos niissä on yhtä monta komponenttia, komponentit ovat saman värisiä ja jokaisen komponentin $R_\text{f}$-välit menevät päällekkäin. Ne **eivät ole yhteensopivia**, jos selvä komponentti puuttuu toisesta tai jonkin komponentin välit eivät kohtaa. Jos näyte sopii kahteen kynään yhtä hyvin, oikea tulos on **ei voi erottaa**.

## Tutkimus 1: Kynien Rf-arvot {Tutkimus1}

**Tutkimuskysymys:** Mihin komponentteihin kynien K1–K6 musteet erottuvat, ja kuinka toistettava $R_\text{f}$-arvo on?

**Välineet:** suodatinpaperi tai kromatografiapaperi, kynät K1–K6 (koodattuina), lyijykynä, viivain, astia ja kansi, vesi, laimea suolaliuos, puhelin tai tietokone kuvaa varten, kuvamittari.

Liuottimina käytetään vain vettä ja suolaliuosta.

[KUVA: csi07-koe]

1. Vetäkää paperin alareunan suuntaisesti lyijykynällä lähtöviiva noin $2\,\text{cm}$ reunasta. Lyijykynän grafiitti ei liukene veteen, joten viiva pysyy paikallaan.
2. Merkitkää viivalle lyijykynällä kynien paikat tasavälein ja kirjoittakaa koodit yläreunaan.
3. Tehkää jokaisella kynällä pieni piste omalle paikalleen ja antakaa kuivua. Pieni piste antaa terävät vyöhykkeet, suuri piste leveät ja sotkuiset.
4. Kaatakaa astiaan liuotinta niin vähän, että pinta jää selvästi lähtöviivan alapuolelle. Jos pisteet uppoavat, muste liukenee astiaan eikä nouse paperiin.
5. Asettakaa paperi pystyyn niin, ettei se kosketa astian seiniä, ja peittäkää astia. Älkää liikuttako astiaa ajon aikana.
6. Kun rintama on noin $1\,\text{cm}$:n päässä yläreunasta tai opettaja antaa merkin, nostakaa paperi ja merkitkää rintama **heti** lyijykynällä. Rintama katoaa näkyvistä, kun paperi kuivuu.
7. Antakaa paperin kuivua ja valokuvatkaa se suoraan ylhäältä viivain vieressä.
8. Avatkaa kuva kuvamittarissa, valitkaa mitattavaksi $R_\text{f}$ ja osoittakaa pisteet mittarin ohjeen mukaan. Mitatkaa täplän keskikohtaan. Jos kuvamittaria ei ole, mitatkaa viivaimella paperista.
9. Kirjatkaa jokaisesta kynästä komponenttien lukumäärä, värit ja $R_\text{f}$-arvot.
10. Tehkää kolme ajoa samoissa oloissa. Kolme paperia voi ajaa samaan aikaan.
11. Laskekaa jokaiselle komponentille keskiarvo ja epävarmuus (puolet vaihteluvälistä).
12. Verratkaa vedellä ja suolaliuoksella saatuja kromatogrammeja: muuttuuko komponenttien määrä, järjestys tai $R_\text{f}$?

| Kynä | Komponentti (väri) | $R_\text{f}$, ajo 1 | ajo 2 | ajo 3 | keskiarvo $\pm$ epävarmuus |
|---|---|---|---|---|---|
| K1 | | | | | |
| … | | | | | |

**Vähimmäistulos:** jokaisen kynän selvimmän komponentin $R_\text{f} \pm$ epävarmuus vedessä kolmesta ajosta. Jos ajo ei ehdi kuivua tai epäonnistuu, opettaja antaa valmiit kromatogrammikuvat mitattavaksi.

**Tutkintakansioon:** kirjatkaa päiväkirjaan $R_\text{f}$-taulukko ja se, mitkä kynät erottuvat toisistaan selvästi ja mitkä eivät. Tämä on menetelmän testi: se kertoo, kuinka pienen eron menetelmänne pystyy näkemään.

## Tutkimus 2: Lokikirjan musteet {Tutkimus2}

**Tutkimuskysymys:** Minkä kynien musteiden kanssa lokikirjan merkintöjen musteet ovat yhteensopivia, ja kuinka vahva vertailu on?

**Aineisto:** todiste EV-12. Siihen kuuluu lokikirjan sivun jäljennös, jossa on viisi merkintää (M1–M5), ja kynät K1–K6. Jäljennöksestä ei voi tehdä kromatografiaa, koska siinä ei ole alkuperäistä mustetta. Siksi opettaja jakaa jokaisesta merkinnästä **mustenäytteen**: paperiliuskan, joka jäljittelee merkinnästä otettua näytettä. Kynien omistajat kerrotaan vasta, kun olette lukinneet tuloksenne.

1. Katsokaa jäljennöstä ja kirjatkaa ennuste: mitkä merkinnät näyttävät samalla kynällä kirjoitetuilta? Kirjatkaa myös, mihin ennuste perustuu.
2. Ajakaa mustenäytteet M1–M5 samalla liuottimella ja samalla tavalla kuin kynät edellisellä tunnilla. Tehkää kolme ajoa.
3. Jos mahdollista, ajakaa kynät K1–K6 uudelleen samassa astiassa samaan aikaan. Olot voivat olla eri kuin edellisellä tunnilla.
4. Mitatkaa jokaisen merkinnän komponentit ja $R_\text{f}$-arvot epävarmuuksineen.
5. Verratkaa jokaista merkintää jokaiseen kynään koko kuvion perusteella: komponenttien määrä, värit ja $R_\text{f}$-välit. Täyttäkää taulukko merkinnöillä *sopii*, *ei sovi* tai *ei voi erottaa*.
6. **Lukitkaa tulos:** kirjatkaa taulukko Tutkintakansioon ennen kuin opettaja kertoo kynien omistajat. Lukittua taulukkoa ei muuteta.
7. Kun koodit on purettu, verratkaa tulosta jäljennöksen merkintöihin ja henkilöiden lausuntoihin. Onko niissä väitteitä, joita tulos tukee tai ei tue? Kirjatkaa havainto ensin ilman tulkintaa.
8. Arvioikaa vertailun vahvuus jokaiselle parille: kuinka monta komponenttia täsmää, kuinka selvästi muut kynät eroavat ja kuinka toistettava tulos oli.

| | K1 | K2 | K3 | K4 | K5 | K6 |
|---|---|---|---|---|---|---|
| M1 | | | | | | |
| … | | | | | | |

**Vähimmäistulos:** yhden ajon perusteella jokaiselle merkinnälle luettelo kynistä, joiden kanssa se on yhteensopiva. Kolme ajoa ja epävarmuudet ovat laajennus.

**Tutkintakansioon:** yksi rivi tutkintataululle. Kirjatkaa yhteensopivat parit, vertailun vahvuus, mitä tulos tukee ja mitä vastaan se puhuu ja se, mitä tuloksesta ei voi päätellä.

## Esimerkki 1: Rf-arvo ja lukutarkkuus

Vihreän tussin kromatogrammissa sininen täplä on kulkenut lähtöviivalta $23\,\text{mm}$ ja liuotinrintama $82\,\text{mm}$. Kumpikin etäisyys tunnetaan tarkkuudella $\pm 1\,\text{mm}$.

Mikä on sinisen väriaineen $R_\text{f}$-arvo epävarmuuksineen?

<!-- vaihe -->

**Annettu ja kysytty.** $d_\text{aine} = 23\,\text{mm}$, $d_\text{liuotin} = 82\,\text{mm}$, lukutarkkuus $\Delta d = 1\,\text{mm}$. Kysytään $R_\text{f}$ ja sen epävarmuus.

<!-- vaihe -->

**Periaate.** $R_\text{f}$ on aineen ja liuottimen kulkemien matkojen suhde. Suurin mahdollinen arvo saadaan, kun aineen matka on suurimmillaan ja liuottimen matka pienimmillään, ja pienin arvo päinvastoin.

<!-- vaihe -->

**Kaava.** $R_\text{f} = \dfrac{d_\text{aine}}{d_\text{liuotin}}$, $R_\text{f,max} = \dfrac{d_\text{aine} + \Delta d}{d_\text{liuotin} - \Delta d}$ ja $R_\text{f,min} = \dfrac{d_\text{aine} - \Delta d}{d_\text{liuotin} + \Delta d}$.

<!-- vaihe -->

**Muunnokset.** Ei tarvita: molemmat matkat ovat millimetreinä, ja yksikkö supistuu pois.

<!-- vaihe -->

**Sijoitus.** $R_\text{f} = \dfrac{23\,\text{mm}}{82\,\text{mm}} = 0{,}280$, $R_\text{f,max} = \dfrac{24\,\text{mm}}{81\,\text{mm}} = 0{,}296$ ja $R_\text{f,min} = \dfrac{22\,\text{mm}}{83\,\text{mm}} = 0{,}265$.

<!-- vaihe -->

**Vastaus.** $R_\text{f} = 0{,}28 \pm 0{,}02$. Ääriarvot poikkeavat keskiarvosta noin $0{,}016$, ja epävarmuus pyöristetään ylöspäin.

<!-- vaihe -->

**Järkevyys.** Arvo on välillä $0$–$1$, ja täplä on kulkenut vähän yli neljäsosan rintaman matkasta, kuten kuvassakin. Kolmas desimaali ei ole merkitsevä, koska jo toinen on epävarma.

## Esimerkki 2: Sopiiko näyte kynään

Kutsukortin allekirjoituksesta otetaan mustenäyte X. Sitä verrataan kahteen kynään, A ja B. Kaikki ajetaan samalla paperilla vedessä kolme kertaa. Näytteen X sinisen komponentin $R_\text{f}$-arvot ovat $0{,}28$, $0{,}31$ ja $0{,}26$. Muut tulokset on jo laskettu:

| | Komponentti 1 | Komponentti 2 |
|---|---|---|
| Näyte X | sininen, lasketaan | keltainen, $0{,}74 \pm 0{,}03$ |
| Kynä A | sininen, $0{,}30 \pm 0{,}03$ | keltainen, $0{,}71 \pm 0{,}03$ |
| Kynä B | sininen, $0{,}29 \pm 0{,}03$ | punainen, $0{,}52 \pm 0{,}04$ |

[KUVA: csi07-esim2]

Kumman kynän musteen kanssa näyte X on yhteensopiva?

<!-- vaihe -->

**Annettu ja kysytty.** Näytteen X sinisen komponentin kolme $R_\text{f}$-arvoa ja taulukon muut tulokset. Kysytään X:n sinisen komponentin tulos epävarmuuksineen ja se, kumpaan kynään X sopii.

<!-- vaihe -->

**Periaate.** Toistojen tulos on keskiarvo, ja epävarmuus on puolet vaihteluvälistä. Kaksi mustetta ovat yhteensopivia, jos komponentit ovat samat ja jokaisen komponentin $R_\text{f}$-välit menevät päällekkäin.

<!-- vaihe -->

**Kaava.** $\overline{R_\text{f}} = \dfrac{R_1 + R_2 + R_3}{3}$ ja $\Delta R_\text{f} = \dfrac{R_\text{f,suurin} - R_\text{f,pienin}}{2}$. Kaksi väliä menevät päällekkäin, jos arvojen ero on enintään epävarmuuksien summa.

<!-- vaihe -->

**Muunnokset.** Ei tarvita: $R_\text{f}$ on paljas luku.

<!-- vaihe -->

**Sijoitus.** $\overline{R_\text{f}} = \dfrac{0{,}28 + 0{,}31 + 0{,}26}{3} = 0{,}283$ ja $\Delta R_\text{f} = \dfrac{0{,}31 - 0{,}26}{2} = 0{,}025$. Näytteen X sininen komponentti on siis $0{,}28 \pm 0{,}03$.

Vertailu kynään A: sinisten ero on $0{,}02$ ja keltaisten $0{,}03$, kummassakin epävarmuuksien summa on $0{,}06$. Välit menevät päällekkäin. Vertailu kynään B: siniset sopivat (ero $0{,}01$), mutta B:ssä ei ole keltaista komponenttia ja X:ssä ei ole punaista.

<!-- vaihe -->

**Vastaus.** Näyte X on yhteensopiva kynän A musteen kanssa. Se ei ole yhteensopiva kynän B musteen kanssa, koska toinen komponentti on eri.

<!-- vaihe -->

**Järkevyys.** Pelkän sinisen komponentin perusteella X sopisi molempiin kyniin: yksi täsmäävä täplä ei riitä, vaan verrataan koko kuviota. Tulos ei myöskään kerro, että allekirjoitus on tehty juuri kynällä A. Samaa mustetta on kaikissa saman mallin kynissä, ja jollakin kolmannella kynällä voi olla sama kuvio. Tulos sulkee pois kynän B, ja se on vertailun vahvin osa.

## Mitä todiste kertoo ja mitä se ei kerro {Todiste}

Kromatogrammi vertaa musteita, ei ihmisiä. Tulos voi tukea väitettä tai olla tukematta sitä, mutta se ei kerro, kuka kirjoitti.

| Tuloksesta voi päätellä | Tuloksesta ei voi päätellä |
|---|---|
| onko näytteen muste yhteensopiva vertailukynän musteen kanssa näissä oloissa | että merkintä on tehty juuri sillä kynällä: samaa mustetta on muissakin kynissä |
| mitkä kynät voidaan sulkea pois, koska kuvio on selvästi eri | kuka kynää käytti |
| kuinka pienen eron menetelmä pystyy erottamaan | milloin merkintä kirjoitettiin |
| | onko tekstiä muutettu tai lisätty jälkikäteen |

Poissulkeminen on vahvempi tulos kuin yhteensopivuus. Jos kuviot eroavat selvästi yli toistettavuuden, näytteet eivät ole samaa mustetta. Jos ne eivät eroa, syy voi olla sama muste tai se, ettei menetelmä erota näitä kahta mustetta toisistaan.

Vertailu tehdään koodeilla, jotta odotukset eivät ohjaa tulkintaa. Kun tietää, kenen kynä on kyseessä, epäselvän täplän näkee helposti sellaisena kuin toivoo. Siksi tulos lukitaan ennen koodien purkua.

## Yleisiä virheitä {Virheet}

- **Lähtöviiva tussilla.** Tussin muste lähtee liikkeelle ja sotkee kromatogrammin. Viiva vedetään lyijykynällä.
- **Liuotinta liikaa.** Jos pisteet ovat liuottimen pinnan alla, muste liukenee astiaan.
- **Mittaus paperin reunasta.** Etäisyydet mitataan lähtöviivalta, ei paperin alareunasta.
- **Rintama merkitsemättä.** Kuivasta paperista rintamaa ei enää näe, eikä $R_\text{f}$-arvoa voi laskea.
- **Vertailu eri oloissa.** Vedessä ja suolaliuoksessa mitattuja $R_\text{f}$-arvoja ei voi verrata keskenään.
- **Yksi täplä riittää.** Vertailussa katsotaan koko kuviota: komponenttien määrää, värejä ja jokaista $R_\text{f}$-arvoa.
- **Sama kuvio, sama kynä.** Yhteensopivuus tarkoittaa samanlaista mustetta, ei samaa kynää eikä samaa kirjoittajaa.

## Kertaa tarvittaessa {Kertaa}

- Mittauksen epävarmuus ja toistot: [*Mittaaminen ja mittauksen luotettavuus*](fy1-3.html).
- Poolisuus, liukoisuus ja seosten erottaminen: kemian oppikirjasi.
