# Mikroskopia ja biologiset kuidut

> **Miksi** pinnalta löytynyt kuitu voi sopia tiettyyn kankaaseen mutta ei silti kerro, milloin tai miten se on pinnalle päätynyt?

[KUVA: csi09-hero]

## Ydinajatus

Vaatteista irtoaa koko ajan pieniä kuituja. Kun vaate koskettaa pintaa, kuituja siirtyy pinnalle, ja pinnalta ne voivat siirtyä edelleen seuraavaan käteen tai vaatteeseen. Kuitu on niin pieni, ettei sitä huomaa paljain silmin, mutta mikroskoopilla sen rakenne näkyy.

Tekstiilikuidut jaetaan alkuperän mukaan. **Kasvikuidut**, kuten puuvilla, ovat selluloosaa. **Eläinkuidut**, kuten villa, ovat keratiinia, samaa proteiinia kuin hiukset. **Tekokuidut**, kuten polyesteri ja nailon, ovat teollisesti valmistettuja polymeerejä. Alkuperä näkyy rakenteessa:

| Kuitu | Mistä se on | Miltä se näyttää mikroskoopissa |
|---|---|---|
| puuvilla | puuvillakasvin siemenen pintasolun pitkä uloke, yksi solu | litteä nauha, joka kiertyy; solu on painunut kuivuessaan kasaan |
| villa | lampaan karva | pinnassa limittäisiä suomuja kuin kattotiiliä |
| polyesteri, nailon | sulasta polymeeristä suuttimen läpi puristettu säie | sileä ja tasapaksu kuin lasisauva, ei solurakennetta |
| mikrokuitu | hyvin ohueksi valmistettu tekokuitu | sileä ja selvästi muita ohuempi |

[KUVA: csi09-kuitutyypit]

Sekoitekankaassa on kahta tai useampaa kuitua. Esimerkiksi villasekoitteesta irtoaa sekä suomupintaisia villakuituja että sileitä tekokuituja.

```pysahdy
Mikroskoopissa näkyy harmaa kuitu, jonka pinnassa on suomuja. Voiko se olla puuvillaa?
---
Ei. Suomut kuuluvat eläinkarvaan, kuten villaan. Puuvillakuitu on litteä, kiertyvä nauha ilman suomuja. Väri ei erota näitä kahta, rakenne erottaa.
```

Rakenne kertoo kuidun tyypin. Saman tyypin kuituja voi erottaa toisistaan värin ja **halkaisijan** avulla. Halkaisija on mitattava luku, mutta saman kankaan kuidut eivät ole kaikki yhtä paksuja. Siksi yhtä kuitua ei verrata yhteen lukuun vaan **jakaumaan**: moneen mittaukseen, niiden keskiarvoon ja hajontaan.

Tämä luku on kaksi oppituntia. Ensimmäisellä kalibroit mikroskoopin mittakaavan ja mittaat vertailukuitujen R-F1–R-F6 halkaisijoita. Toisella tutkit teippinäytteet T1–T4 (todiste EV-15) ja kokoat tutkintataululle fysiikan, kemian ja biologian tulokset.

## Kaava: Mittakaava ja jakauma

### Suurennus ja mittakaavan kalibrointi

Valomikroskoopin kokonaissuurennus on objektiivin ja okulaarin suurennusten tulo. Suurennus ei vielä kerro kohteen kokoa: kokoon tarvitaan mittakaava, joka kalibroidaan tunnetulla pituudella.

Okulaarissa voi olla asteikko, **okulaarimikrometri**. Sen jakoväleillä ei ole yksikköä, koska yhden jakovälin vastaama pituus riippuu objektiivista. Kalibroinnissa asteikkoa verrataan näytepöydällä olevaan tunnettuun pituuteen, esimerkiksi objektimikrometriin eli lasiin, johon on kaiverrettu tarkka asteikko:

```latex
k = \frac{L}{n_L}
```

missä $k$ on kalibrointikerroin ($\text{µm}$ jakoväliä kohti), $L$ tunnettu pituus ($\text{µm}$) ja $n_L$ niiden jakovälien määrä, jotka vastaavat pituutta $L$. Kohteen koko on sen jälkeen

```latex
d = k\,n
```

missä $d$ on kohteen koko ($\text{µm}$) ja $n$ kohteen leveys jakoväleinä. **Jokaisella objektiivilla on oma kertoimensa.** Kun vaihdat objektiivia, vaihda kerroin.

[KUVA: csi09-kalibrointi]

Kuvasta mitattaessa periaate on sama. Tunnettu pituus kuvataan samalla objektiivilla ja samalla zoomauksella kuin kuidut, ja kuvamittarille annetaan kalibrointipisteiden tunnettu pituus. Yksi mikrometri on millimetrin tuhannesosa: $1\,\text{mm} = 1000\,\text{µm}$.

### Yhden mittauksen epävarmuus

Kuidun reuna luetaan asteikolta noin puolen jakovälin tarkkuudella, joten yhden mittauksen epävarmuus on

```latex
\Delta d = k\,\Delta n
```

missä $\Delta n$ on lukutarkkuus jakoväleinä. Suurempi suurennus antaa pienemmän kertoimen $k$ ja siksi pienemmän epävarmuuden.

### Keskiarvo ja keskihajonta

Kun samasta kankaasta mitataan monta kuitua, tulokset kootaan kahteen lukuun:

```latex
\overline{d} = \frac{d_1 + d_2 + \dots + d_N}{N}
\qquad
s = \sqrt{\frac{(d_1 - \overline{d})^2 + \dots + (d_N - \overline{d})^2}{N - 1}}
```

missä $\overline{d}$ on keskiarvo, $s$ otoskeskihajonta ja $N$ mittausten määrä. Keskihajonta kertoo, kuinka paljon yksittäiset kuidut tyypillisesti poikkeavat keskiarvosta. Se ei ole pelkkää mittausvirhettä: kuidut ovat oikeasti eri paksuisia. Taulukkolaskennassa funktiot ovat KESKIARVO ja KESKIHAJONTA.S.

```pysahdy
Miksi kuituja mitataan vähintään kaksikymmentä eikä kolmea?
---
Kolmen kuidun keskiarvo riippuu paljon siitä, mitkä kuidut sattuivat kohdalle. Suuremmassa otoksessa sattuma tasoittuu, ja jakauman muoto alkaa näkyä.
```

### Milloin kaksi kuitua erottuu

Kaksi kuitutyyppiä erottuu halkaisijan perusteella vain, jos niiden jakaumat eivät mene päällekkäin. Jos tutkittavan kuidun halkaisija on kahden jakauman yhteisellä alueella, oikea tulos on **ei voi erottaa halkaisijan perusteella**. Siksi järjestys on aina: ensin rakenne, sitten väri, vasta sitten halkaisija.

## Tutkimus 1: Mittakaava ja vertailukuidut {Tutkimus1}

**Tutkimuskysymys:** Miltä vertailukuidut R-F1–R-F6 näyttävät mikroskoopissa, ja mitkä niistä erottuvat halkaisijan perusteella?

**Välineet:** valomikroskooppi, vertailukuitupreparaatit R-F1–R-F6, mittakaava (okulaari- ja objektimikrometri tai kuvattava mitta-asteikko), puhelin tai tietokone kuvia varten, kuvamittari, taulukkolaskentaohjelma.

Vertailukuidut ovat tunnettuja: harmaa puuvillahanska (R-F1), sininen polyesterifleece (R-F2), vihreä nailon (R-F3), harmaa villasekoite (R-F4), vaaleansininen puuvillahuppari (R-F5) ja mikrokuituliina (R-F6).

1. Aloittakaa pienimmällä objektiivilla. Tarkentakaa ensin sillä ja vaihtakaa vasta sitten suurempaan. Karkeaa tarkennusta käytetään vain pienimmällä objektiivilla.
2. Kalibroikaa mittakaava sillä objektiivilla, jolla aiotte mitata. Kirjatkaa tunnettu pituus, sitä vastaavien jakovälien määrä ja kalibrointikerroin. Jos mittaatte kuvasta, kuvatkaa mitta-asteikko ja kalibroikaa kuvamittari sillä.
3. Tarkistakaa kalibrointi: mitatkaa asteikosta jokin toinen tunnettu väli ja verratkaa tulosta oikeaan arvoon.
4. Tutkikaa jokaista vertailukuitua ja kirjatkaa **rakenne ennen mittaamista**: pinta (sileä vai suomuinen), muoto (tasapaksu vai litteä ja kiertyvä) ja väri läpivalossa eli silloin, kun valo kulkee kuidun läpi. Piirtäkää tai kuvatkaa yksi tyypillinen kuitu.
5. Mitatkaa valitsemastanne vertailukuidusta $20$ eri kuidun halkaisija. Mitatkaa kuidun keskeltä kohdasta, jossa reunat ovat tarkat ja jossa kuitu ei risteä toisen kanssa. Litteästä kuidusta mitataan leveä kohta.
6. Laskekaa keskiarvo ja keskihajonta ja piirtäkää histogrammi.
7. Viekää tuloksenne luokan yhteiseen taulukkoon. Kun kaikki kuusi vertailukuitua on mitattu, verratkaa jakaumia: mitkä erottuvat halkaisijalla, mitkä vain rakenteella tai värillä?

| Vertailukuitu | Pinta | Muoto | Väri läpivalossa | $\overline{d}$ ($\text{µm}$) | $s$ ($\text{µm}$) | $N$ |
|---|---|---|---|---|---|---|
| R-F1 | | | | | | |
| … | | | | | | |

**Vähimmäistulos:** yhden objektiivin kalibrointikerroin ja yhden vertailukuidun rakennekuvaus sekä $20$ mittauksen keskiarvo ja keskihajonta. Jos mikroskooppi ei ole käytettävissä tai mittaus ei ehdi, opettaja antaa valmiit mikroskooppikuvat mittakaavoineen kuvamittarilla mitattavaksi.

**Tutkintakansioon:** kirjatkaa päiväkirjaan kalibrointikerroin, vertailukuitujen tuntomerkit ja jakaumat. Tämä on vertailuaineisto, johon seuraavan tunnin näytteitä verrataan.

## Tutkimus 2: Teippinäytteet {Tutkimus2}

**Tutkimuskysymys:** Mitä kuituja teippinäytteissä T1–T4 on, kuinka paljon, ja kuinka vahvasti ne sopivat vertailukuituihin?

**Aineisto:** todiste EV-15, jonka opettaja jakaa. Näytteet on otettu teipillä neljältä pinnalta: T1 vaunun kahvasta, T2 kylmälaukun kannen sisäreunasta, T3 vaunun yläpehmusteesta ja T4 lattialta tuuletinkaapin edestä. Mukana on myös kontrollinäyte, joka tutkitaan samalla tavalla kuin muut.

1. Kirjatkaa ennuste: mitä kuitutyyppejä odotatte löytävänne kultakin pinnalta, ja miksi? Käyttäkää tapausaineiston tietoja.
2. Tutkikaa ensin kontrollinäyte. Kirjatkaa, mitä siinä näkyy: teipin oma rakenne, ilmakuplat, pöly, mahdolliset kuidut.
3. Käykää jokainen näyte läpi järjestelmällisesti pienellä suurennuksella, kaista kerrallaan, jotta jokainen kuitu tulee lasketuksi kerran.
4. Tutkikaa jokainen kuitu suuremmalla suurennuksella ja kirjatkaa järjestyksessä rakenne, väri ja halkaisija.
5. Luokitelkaa jokainen kuitu: mihin vertailukuituun se sopii rakenteen, värin ja halkaisijan perusteella? Käyttäkää myös luokkia *ei voi erottaa* (sopii kahteen) ja *ei tunnistettu* (ei sovi mihinkään).
6. Kootkaa taulukko: kuitutyyppien lukumäärät näytteittäin. Laskekaa halkaisijan keskiarvo ja keskihajonta niille tyypeille, joita näytteessä on useita.
7. Verratkaa lukumääriänne toisen ryhmän tuloksiin samasta näytteestä. Ero kertoo laskennan ja luokittelun epävarmuudesta.
8. Verratkaa tulosta ennusteeseen ja kontrolliin. Kirjatkaa havainto ensin ilman tulkintaa.

| Näyte | R-F1 | R-F2 | R-F3 | R-F4 | R-F5 | R-F6 | ei voi erottaa | ei tunnistettu |
|---|---|---|---|---|---|---|---|---|
| T1 | | | | | | | | |
| … | | | | | | | | |
| kontrolli | | | | | | | | |

**Vähimmäistulos:** kontrollin ja yhden teippinäytteen kuitutyypit ja lukumäärät. Luokka jakaa näytteet niin, että jokainen näyte tulee tutkituksi.

**Tutkintakansioon:** rivi tutkintataululle kuitutuloksesta. Täyttäkää sen jälkeen taulun rivit kaikista kolmesta tutkimuksesta: lämpöhistoria (fysiikka), musteet (kemia) ja kuidut (biologia). Kirjoittakaa lopuksi yhdessä, **mitä nämä kolme tulosta eivät vielä kerro**.

## Esimerkki 1: Kalibrointi ja kuidun halkaisija

Mikroskoopin $40\times$-objektiivilla okulaarimikrometrin $50$ jakoväliä vastaa objektimikrometrin pituutta $0{,}10\,\text{mm}$. Samalla objektiivilla kuidun leveys on $9{,}0$ jakoväliä, ja reunat luetaan puolen jakovälin tarkkuudella.

Mikä on kuidun halkaisija epävarmuuksineen?

<!-- vaihe -->

**Annettu ja kysytty.** Tunnettu pituus $L = 0{,}10\,\text{mm}$ vastaa $n_L = 50$ jakoväliä. Kuidun leveys on $n = 9{,}0$ jakoväliä ja lukutarkkuus $\Delta n = 0{,}5$ jakoväliä. Kysytään halkaisijaa $d$ ja sen epävarmuutta.

<!-- vaihe -->

**Periaate.** Okulaarin asteikko on pelkkä viivoitin ilman yksikköä. Kalibrointi kertoo, kuinka monta mikrometriä yksi jakoväli vastaa tällä objektiivilla. Sama kerroin muuntaa sekä kuidun leveyden että lukutarkkuuden mikrometreiksi.

<!-- vaihe -->

**Kaava.** $k = \dfrac{L}{n_L}$, $d = k\,n = \dfrac{L\,n}{n_L}$ ja $\Delta d = k\,\Delta n$.

<!-- vaihe -->

**Muunnokset.** $L = 0{,}10\,\text{mm} = 0{,}10 \cdot 1000\,\text{µm} = 100\,\text{µm}$.

<!-- vaihe -->

**Sijoitus.** $k = \dfrac{100\,\text{µm}}{50} = 2{,}0\,\text{µm}$ jakoväliä kohti. $d = 2{,}0\,\text{µm} \cdot 9{,}0 = 18\,\text{µm}$ ja $\Delta d = 2{,}0\,\text{µm} \cdot 0{,}5 = 1{,}0\,\text{µm}$.

<!-- vaihe -->

**Vastaus.** Kuidun halkaisija on $18 \pm 1\,\text{µm}$.

<!-- vaihe -->

**Järkevyys.** Kuitu on noin viidesosa pituudesta $0{,}10\,\text{mm}$, mikä sopii siihen, että yksittäistä kuitua tuskin erottaa paljain silmin. Epävarmuus on noin $6\,\%$, joten kahden mikrometrin eroa kahden kuidun välillä ei voi pitää todellisena yhden mittauksen perusteella.

## Esimerkki 2: Kaksi jakaumaa ja yksi tuntematon kuitu

Kahdesta vertailukankaasta A ja B on mitattu kummastakin $20$ kuidun halkaisija ($\text{µm}$). Yhden mittauksen epävarmuus on $\pm 1\,\text{µm}$.

| Kangas | Mittaukset ($\text{µm}$) |
|---|---|
| A | $16, 18, 17, 19, 15, 18, 20, 17, 16, 18, 19, 17, 18, 16, 21, 17, 18, 19, 17, 18$ |
| B | $24, 27, 22, 26, 25, 29, 23, 26, 24, 28, 25, 27, 23, 26, 25, 24, 30, 26, 25, 27$ |

Erottuvatko kankaat halkaisijan perusteella? Kumpaan kankaaseen sopii tuntematon kuitu, jonka halkaisija on $21 \pm 1\,\text{µm}$ ja jonka rakenne on sama kuin kummankin kankaan kuiduilla?

<!-- vaihe -->

**Annettu ja kysytty.** Kaksi $20$ mittauksen sarjaa ja tuntematon kuitu $21 \pm 1\,\text{µm}$. Kysytään jakaumien keskiarvot ja keskihajonnat, erottuvatko jakaumat ja mihin tuntematon kuitu sopii.

<!-- vaihe -->

**Periaate.** Kangasta kuvaa jakauma, ei yksi luku. Keskiarvo kertoo jakauman paikan ja keskihajonta leveyden. Yksittäistä kuitua verrataan koko jakaumaan: sen pienimpään ja suurimpaan arvoon, ei pelkkään keskiarvoon.

<!-- vaihe -->

**Kaava.** $\overline{d} = \dfrac{d_1 + \dots + d_N}{N}$ ja $s = \sqrt{\dfrac{(d_1 - \overline{d})^2 + \dots + (d_N - \overline{d})^2}{N - 1}}$, kun $N = 20$.

<!-- vaihe -->

**Muunnokset.** Ei tarvita: kaikki arvot ovat mikrometreinä.

<!-- vaihe -->

**Sijoitus.** Kangas A: mittausten summa on $354\,\text{µm}$, joten $\overline{d} = \dfrac{354\,\text{µm}}{20} = 17{,}7\,\text{µm}$, ja taulukkolaskenta antaa $s = 1{,}5\,\text{µm}$. Kangas B: summa on $512\,\text{µm}$, joten $\overline{d} = \dfrac{512\,\text{µm}}{20} = 25{,}6\,\text{µm}$ ja $s = 2{,}0\,\text{µm}$.

Kankaan A mittaukset ovat välillä $15$–$21\,\text{µm}$ ja kankaan B välillä $22$–$30\,\text{µm}$.

[KUVA: csi09-esim2]

<!-- vaihe -->

**Vastaus.** Kankaat erottuvat halkaisijan perusteella keskimäärin selvästi: keskiarvojen ero on noin $8\,\text{µm}$ ja hajonnat noin $2\,\text{µm}$. Tuntematon kuitu on silti rajatapaus. Sen halkaisija voi olla $20$–$22\,\text{µm}$, mikä on kankaan A paksuimpien ja kankaan B ohuimpien kuitujen alueella. Tulos on: sopii paremmin kankaaseen A, mutta kangasta B ei voi sulkea pois yhden kuidun perusteella.

<!-- vaihe -->

**Järkevyys.** Histogrammissa jakaumat ovat vierekkäin lähes koskettaen, joten rajan lähellä oleva kuitu jää väistämättä epävarmaksi. Kaksikymmentä mittausta ei myöskään näytä kankaan ohuinta ja paksuinta kuitua: suuremmassa otoksessa jakaumat todennäköisesti limittyisivät. Jos samalta pinnalta löytyisi kymmenen kuitua, joiden keskiarvo on lähellä $18\,\text{µm}$, tulos olisi paljon vahvempi kuin yhden kuidun perusteella.

## Mitä todiste kertoo ja mitä se ei kerro {Todiste}

Kuitu on jälki kosketuksesta, mutta se ei kerro, kenen kosketuksesta, milloin tai miksi. Tulos voi tukea väitettä tai olla tukematta sitä.

| Tuloksesta voi päätellä | Tuloksesta ei voi päätellä |
|---|---|
| millaisia kuituja pinnalla oli näytteenottohetkellä | milloin kuitu päätyi pinnalle: kuitu voi olla päivien takaa |
| sopiiko kuitu rakenteeltaan, väriltään ja halkaisijaltaan johonkin vertailukankaaseen | että kuitu on juuri tietystä vaatteesta: samaa kangasta on monessa vaatteessa |
| mitä kuitutyyppejä tästä näytteestä ei löytynyt | tuliko kuitu suoraan vaatteesta vai välikäden kautta, esimerkiksi toisen pinnan tai käden mukana |
| oliko kontrollissa kuituja, eli voiko osa löydöistä olla käsittelystä | että pintaan ei koskettu, jos kuituja ei löytynyt: kaikista vaatteista ei irtoa kuituja, eikä teippi kerää kaikkea |

Kontrollinäyte on samaa teippiä, jota on käsitelty samalla tavalla kuin muita näytteitä mutta jolla ei ole otettu näytettä tutkittavalta pinnalta. Se kertoo, mitä teippiin päätyy pelkästä käsittelystä. Jos kontrollissa on kuituja, samanlaisia kuituja näytteissä ei voi pitää pinnalta peräisin olevina ilman lisäperusteita.

Lukumäärä vahvistaa tulosta enemmän kuin yksittäinen osuma. Monta saman tyypin kuitua samalla pinnalla on vahvempi havainto kuin yksi, mutta sekään ei ajoita kosketusta. Kirjoita tulos muodossa ”näytteessä oli … kuitua, jotka sopivat vertailukuituun …”, älä muodossa ”henkilö X koski pintaan”.

## Yleisiä virheitä {Virheet}

- **Kerroin jää vaihtamatta.** Kun objektiivi vaihtuu, kalibrointikerroin vaihtuu. Väärä kerroin antaa moninkertaisen virheen.
- **Mittaus epätarkasta kohdasta.** Epätarkan kuidun reunalla on leveä varjo, ja halkaisijasta tulee liian suuri.
- **Sama kuitu monta kertaa.** Jakaumaan tarvitaan eri kuituja, ei yhden kuidun toistoja.
- **Väri ensin.** Väri näyttää läpivalossa erilaiselta kuin kankaassa. Rakenne katsotaan ensin.
- **Keskihajonta on mittausvirhe.** Se kuvaa pääosin kuitujen todellista vaihtelua.
- **Sama tyyppi, sama vaate.** Kuitutyyppi kertoo kankaan lajin, ei yksittäistä vaatetta eikä sen käyttäjää.
- **Ei löytynyt, ei siis ollut.** Puuttuva kuitu ei osoita, ettei kosketusta tapahtunut.

## Kertaa tarvittaessa {Kertaa}

- Mittauksen epävarmuus ja toistot: [*Mittaaminen ja mittauksen luotettavuus*](fy1-3.html).
- Toinen tapa mitata ohuen kuidun paksuus: [*Hiuksen paksuuden määrittäminen*](fy10-hiuksen-paksuus.html).
- Solun rakenne, kasvi- ja eläinsolun erot: biologian oppikirjasi.
