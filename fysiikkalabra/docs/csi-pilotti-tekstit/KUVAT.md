# Kuvat: CSI.03, CSI.07 ja CSI.09

Yhtään kuvaa ei ole vielä piirretty. Tekstissä kuvan paikka on merkitty rivillä `[KUVA: tunnus]`. Jokainen kuva odottaa hyväksyntääsi (suunnitelman päätös 8).

Yhteistä kaikille:

- Toteutus: avauskuvitus kuvituskuvana (`viewBox 0 0 1200 600`), muut inline-SVG:nä talon kuvapaletilla. Kaikki kuvan sisäiset merkinnät LaTeXina.
- Väri ei ole koskaan ainoa tuntomerkki: käyrillä on myös eri viivatyyli tai merkki, ja täplillä on nimi.
- Kuvissa ei ole ihmisiä (korkeintaan käsi ilman tuntomerkkejä). Kuvissa ei ole mitään tapauksen mittaustulosta: kaikki luvut ovat lukujen esimerkeistä tai yleisestä mallista.
- Lukuarvot: `tarkista.py`.

Mitat ovat SVG:n `viewBox`-yksiköitä.

## CSI.03 Lämpöjäljet ja lämpötilahistoria

### csi03-hero (avauskuvitus, 1200 × 600)

Koulun laboratoriopöytä sivulta. Vasemmalla kaksi samanlaista läpinäkyvää dekantterilasia, toisessa vettä noin kolmannes ja toisessa kaksi kolmannesta; kummastakin nousee ohut höyryvana. Kummassakin on lämpömittari, jonka pää on keskellä vettä. Laseista johtaa katse oikealle kannettavan tietokoneen näyttöön, jossa on kaksi laskevaa, loivenevaa käyrää ja niiden alla vaakasuora katkoviiva. Pöydällä on sekuntikello ja ruutuvihko. Tausta on rauhallinen harmaansininen; ei tekstiä, ei lukuja, ei ihmisiä.

**Alt:** Kuvitus: laboratoriopöydällä on kaksi lasia lämmintä vettä, toisessa vähän ja toisessa paljon. Kummassakin on lämpömittari. Vieressä tietokoneen näytöllä on kaksi laskevaa käyrää, jotka loivenevat kohti vaakasuoraa katkoviivaa. Pöydällä on sekuntikello ja vihko.

### csi03-koe (Tutkimus 1, 640 × 300)

Koejärjestely edestä. Kaksi samanlaista astiaa vierekkäin samalla pöydällä, välissä noin astian leveys. Vasemmassa veden pinta matalalla, oikeassa noin kaksi kertaa korkeammalla. Kummassakin lämpömittari pystyssä niin, että mittapää on veden keskellä eikä kosketa pohjaa. Astioiden välissä pöydällä kolmas lämpömittari ilmassa. Merkinnät: vasemman astian yllä $m_1$, oikean $m_2$, ilmassa olevan mittarin vieressä $T_\text{ymp}$, veden kohdalla $T$.

**Alt:** Koejärjestely: kaksi samanlaista astiaa, joista toisessa on vähän ja toisessa noin kaksi kertaa enemmän lämmintä vettä. Kummassakin on lämpömittari veden keskellä. Astioiden välissä kolmas lämpömittari mittaa huoneen lämpötilaa T ymp.

### csi03-kayra (Ydinajatus, 640 × 400)

Kuvaaja: vaaka-akseli $t$ ($\text{min}$) välillä $0$–$80$, asteikko $20\,\text{min}$ välein; pystyakseli $T$ (${}^\circ\text{C}$) välillä $10$–$70$, asteikko $10\,{}^\circ\text{C}$ välein. Yksi yhtenäinen käyrä $T = 20 + 40\,e^{-t/20}$: pisteet $(0;\ 60{,}0)$, $(20;\ 34{,}7)$, $(40;\ 25{,}4)$, $(60;\ 22{,}0)$, $(80;\ 20{,}7)$. Vaakasuora katkoviiva korkeudella $20$, merkintä $T_\text{ymp}$. Käyrän alkupisteessä merkintä $T_0$. Pystysuora ohut katkoviiva kohdassa $t = 20$ käyrältä akselille, akselilla merkintä $\tau$. Pystysuuntainen kaksipäinen nuoli kohdassa $t = 0$ katkoviivalta käyrälle, merkintä $T_0 - T_\text{ymp}$; toinen lyhyempi nuoli kohdassa $t = 20$, merkintä $0{,}37\,(T_0 - T_\text{ymp})$.

**Alt:** Kuvaaja: lämpötila T ajan t funktiona. Käyrä alkaa arvosta T nolla 60 celsiusastetta, laskee aluksi jyrkästi ja loivenee kohti vaakasuoraa katkoviivaa T ymp 20 celsiusastetta. Aikavakion tau eli 20 minuutin kohdalla lämpötilaero ympäristöön on pienentynyt 37 prosenttiin alkuperäisestä.

### csi03-ln (Kaava: Suora kuvaaja, 640 × 400)

Kuvaaja: vaaka-akseli $t$ ($\text{min}$) välillä $0$–$80$; pystyakseli $\ln\,(T - T_\text{ymp})$ välillä $-1$–$4$, asteikko yhden välein. Laskeva suora pisteiden $(0;\ 3{,}69)$ ja $(80;\ -0{,}31)$ kautta (sama malli kuin kuvassa csi03-kayra). Suoran vieressä kulmakerroinkolmio: vaakasivu $\Delta t$, pystysivu $\Delta \ln$, ja merkintä $k = -\tfrac{1}{\tau}$. Pystyakselin leikkauspisteessä merkintä $\ln\,(T_0 - T_\text{ymp})$.

**Alt:** Kuvaaja: lämpötilaeron luonnollinen logaritmi ajan funktiona. Pisteet ovat laskevalla suoralla. Suoran kulmakerroin on miinus yksi jaettuna aikavakiolla tau, ja suora leikkaa pystyakselin kohdassa logaritmi alun lämpötilaerosta.

### csi03-esim1 (Esimerkki 1, 640 × 400)

Kuvaaja: vaaka-akseli $t$ ($\text{min}$) välillä $0$–$24$, asteikko $4\,\text{min}$ välein; pystyakseli $\ln\,(T - T_\text{ymp})$ välillä $2{,}6$–$3{,}8$, asteikko $0{,}2$ välein. Kuusi mittauspistettä täytettyinä ympyröinä: $(0;\ 3{,}584)$, $(4;\ 3{,}431)$, $(8;\ 3{,}270)$, $(12;\ 3{,}131)$, $(16;\ 2{,}976)$, $(20;\ 2{,}821)$. Sovitettu suora $y = 3{,}582 - 0{,}0380\,t$ ohuena viivana akselilta akselille. Suoralta luetut kaksi pistettä $(0;\ 3{,}58)$ ja $(20;\ 2{,}82)$ avoimina neliöinä ja niiden välinen kulmakerroinkolmio: $\Delta t = 20\,\text{min}$, $\Delta y = -0{,}76$.

**Alt:** Kuvaaja: kuusi mittauspistettä, lämpötilaeron logaritmi ajan funktiona nollasta kahteenkymmeneen minuuttiin. Pisteet ovat lähellä laskevaa suoraa. Suoralta luetaan pisteet 0 minuuttia, 3,58 ja 20 minuuttia, 2,82, joista kulmakerroin lasketaan.

## CSI.07 Kromatografia ja dokumenttitutkimus

### csi07-hero (avauskuvitus, 1200 × 600)

Lähikuva pöydältä. Vasemmalla avoin lokikirja, jonka sivulla on viisi riviä mustaa käsialaa niin sumeana, ettei tekstiä voi lukea. Kirjan vieressä kuusi mustaa huopakynää rivissä, rungoissa valkoiset teipit ilman luettavaa tekstiä. Oikealla lasiastia, jossa paperiliuska seisoo pystyssä: alhaalla lyijykynäviiva ja sen yläpuolella mustista pisteistä nousevat väriraidat (sinistä, violettia, keltaista). Astian pohjalla vähän vettä. Ei ihmisiä, ei luettavaa tekstiä.

**Alt:** Kuvitus: pöydällä on avoin lokikirja, jossa on mustalla kynällä kirjoitettuja rivejä, ja sen vieressä kuusi mustaa huopakynää. Oikealla lasiastiassa seisoo paperi, jossa mustista pisteistä on noussut sinisiä, violetteja ja keltaisia raitoja.

### csi07-faasit (Ydinajatus, 640 × 360)

Kaaviokuva paperista poikkileikkauksena, voimakkaasti suurennettuna. Vaakasuuntaisia vaaleanruskeita selluloosakuituja (paikallaan pysyvä faasi), joiden pinnalla ohut vaaleansininen vesikerros. Kuitujen välissä alhaalta ylös osoittava leveä nuoli: liikkuva faasi. Kaksi erilaista väriainehiukkasta: ympyrät (merkintä ”väriaine 1”) pääosin liikkuvan faasin nuolessa ja ylempänä; kolmiot (”väriaine 2”) pääosin kiinni kuitujen pinnassa ja alempana. Merkinnät LaTeX-tekstinä: $\text{liikkuva faasi}$, $\text{paikallaan pysyvä faasi}$, $\text{väriaine 1}$, $\text{väriaine 2}$.

**Alt:** Kaaviokuva: paperin selluloosakuidut ja niihin sitoutunut vesi ovat paikallaan pysyvä faasi, ja kuitujen välissä ylöspäin nouseva liuotin on liikkuva faasi. Väriaine 1 on enimmäkseen liikkuvassa faasissa ja on kulkenut pitkälle. Väriaine 2 on enimmäkseen kiinni kuiduissa ja on jäänyt alemmas.

### csi07-koe (Tutkimus 1, 640 × 420)

Koejärjestely sivulta. Läpinäkyvä astia, päällä kansi. Astiassa paperi pystyssä, ei kosketa seiniä. Paperin alaosassa vaakasuora lyijykynäviiva, jolla kuusi pientä mustaa pistettä; pisteiden yllä paperin yläreunassa koodit K1–K6. Liuottimen pinta selvästi viivan alapuolella. Merkinnät: $\text{kansi}$, $\text{paperi}$, $\text{lähtöviiva (lyijykynä)}$, $\text{liuottimen pinta}$, ja mitta lähtöviivan ja paperin alareunan välillä $\approx 2\,\text{cm}$.

**Alt:** Koejärjestely: kannellisessa astiassa seisoo paperi, jonka alaosassa on lyijykynällä vedetty lähtöviiva ja sillä kuusi mustepistettä, kynät K1–K6. Astian pohjalla on liuotinta, jonka pinta on lähtöviivan alapuolella.

### csi07-rf (Kaava: Määritelmä, 480 × 560)

Yksi kromatogrammi pystyssä, mittakaavassa (1 mm = 5 yksikköä). Alhaalla lähtöviiva, sen päällä pieni musta piste. Sininen soikea täplä, jonka keskikohta on $23\,\text{mm}$ lähtöviivan yläpuolella. Ylhäällä vaakasuora lyijykynäviiva liuotinrintamana $82\,\text{mm}$ lähtöviivan yläpuolella. Vasemmalla kaksipäinen mittanuoli lähtöviivalta täplän keskelle, merkintä $d_\text{aine}$; oikealla mittanuoli lähtöviivalta rintamaan, merkintä $d_\text{liuotin}$. Merkinnät $\text{lähtöviiva}$, $\text{liuotinrintama}$ ja täplän vieressä $\text{sininen}$.

**Alt:** Kromatogrammi: lähtöviivalta on noussut sininen täplä. Matka d aine mitataan lähtöviivalta täplän keskikohtaan ja matka d liuotin lähtöviivalta liuotinrintamaan. Täplä on kulkenut vähän yli neljäsosan rintaman matkasta.

### csi07-esim2 (Esimerkki 2, 640 × 480)

Kolme kaistaa samalla paperilla, yhteinen lähtöviiva alhaalla ja yhteinen liuotinrintama ylhäällä (rintaman korkeus = 1). Kaistojen otsikot $\text{X}$, $\text{A}$, $\text{B}$. Täplien keskikohdat rintaman korkeuden osina: X sininen $0{,}28$ ja keltainen $0{,}74$; A sininen $0{,}30$ ja keltainen $0{,}71$; B sininen $0{,}29$ ja punainen $0{,}52$. Jokaisen täplän vieressä värin nimi tekstinä ja epävarmuusjana pystysuuntaan ($\pm 0{,}03$; B:n punaisella $\pm 0{,}04$).

**Alt:** Kolme kromatogrammia rinnakkain. Näytteessä X ja kynässä A on sininen täplä alhaalla ja keltainen ylhäällä lähes samoilla korkeuksilla. Kynässä B on sininen täplä samalla korkeudella mutta keltaisen sijasta punainen täplä keskellä.

## CSI.09 Mikroskopia ja biologiset kuidut

### csi09-hero (avauskuvitus, 1200 × 600)

Vasemmalla koulun valomikroskooppi, jonka näytepöydällä on objektilasi ja siinä pala kirkasta teippiä. Mikroskoopin vieressä pieniä läpinäkyviä pusseja, joissa valkoiset tarrat ilman luettavaa tekstiä. Kuvan oikea puolisko on pyöreä näkökenttä: vaalealla taustalla kolme erilaista kuitua ristikkäin, yksi litteä ja kiertyvä, yksi suomupintainen, yksi sileä ja tasapaksu. Ei ihmisiä, ei luettavaa tekstiä.

**Alt:** Kuvitus: valomikroskooppi, jonka näytepöydällä on teippinäyte objektilasilla, ja vieressä näytepusseja. Oikealla pyöreässä näkökentässä näkyy kolme erilaista kuitua: litteä ja kiertyvä, suomupintainen sekä sileä ja tasapaksu.

### csi09-kuitutyypit (Ydinajatus, 720 × 360)

Neljä pystysuuntaista kuitua rinnakkain, jokaisesta pätkä, piirrettynä samassa mittakaavassa viivapiirroksina: (1) puuvilla: litteä nauha, jossa kaksi kierrettä; (2) villa: lieriö, jonka pinnassa limittäisiä suomuja, suomujen reunat osoittavat ylöspäin; (3) polyesteri tai nailon: sileä tasapaksu lieriö; (4) mikrokuitu: sileä lieriö, selvästi muita ohuempi. Jokaisen alla nimi: $\text{puuvilla}$, $\text{villa}$, $\text{polyesteri, nailon}$, $\text{mikrokuitu}$. Ei mittalukuja: paksuudet ovat vain suuntaa antavia, ja kuvatekstissä lukee ”Paksuudet eivät ole mittakaavassa keskenään lukuun ottamatta sitä, että mikrokuitu on muita ohuempi.”

**Alt:** Neljä kuitua mikroskoopissa nähtynä. Puuvilla on litteä, kiertyvä nauha. Villan pinnassa on limittäisiä suomuja. Polyesteri ja nailon ovat sileitä ja tasapaksuja. Mikrokuitu on sileä ja selvästi muita ohuempi.

### csi09-kalibrointi (Kaava: Suurennus ja mittakaavan kalibrointi, 640 × 400)

Pyöreä näkökenttä. Vaakasuunnassa kaksi päällekkäin asettuvaa asteikkoa: ylempänä okulaarimikrometri ($50$ jakoväliä, joka kymmenes viiva pidempi, numerot $0$–$50$), alempana objektimikrometrin viivat, joista kaksi vierekkäistä osuu okulaarin viivojen $0$ ja $50$ kohdalle. Objektimikrometrin viivojen välissä mittanuoli ja merkintä $L = 0{,}10\,\text{mm}$; okulaariasteikon yllä merkintä $n_L = 50$. Näkökentän alaosassa vinossa yksi kuitu, jonka leveys on $9$ jakoväliä, ja sen kohdalla merkintä $n = 9$.

**Alt:** Mikroskoopin näkökenttä kalibroinnin aikana. Okulaarin asteikon 50 jakoväliä osuu objektimikrometrin kahden viivan väliin, jonka pituus L on 0,10 millimetriä. Samalla asteikolla kuidun leveys on 9 jakoväliä.

### csi09-esim2 (Esimerkki 2, 640 × 400)

Kaksi histogrammia samalla akselilla. Vaaka-akseli $d$ ($\text{µm}$) välillä $14$–$32$, luokan leveys $2\,\text{µm}$ (luokka sisältää alarajansa); pystyakseli lukumäärä välillä $0$–$10$. Kangas A (yhtenäinen täyttö): luokat $14$–$16$: $1$; $16$–$18$: $8$; $18$–$20$: $9$; $20$–$22$: $2$. Kangas B (vinoviivoitus): $22$–$24$: $3$; $24$–$26$: $7$; $26$–$28$: $7$; $28$–$30$: $2$; $30$–$32$: $1$. Keskiarvot pystysuorina katkoviivoina kohdissa $17{,}7$ ja $25{,}6$, merkinnät $\overline{d}_\text{A}$ ja $\overline{d}_\text{B}$. Tuntematon kuitu: piste kohdassa $21$ akselin yläpuolella ja vaakasuora epävarmuusjana $20$–$22$, merkintä $\text{tuntematon}$. Selite: $\text{kangas A}$, $\text{kangas B}$.

**Alt:** Kaksi histogrammia kuitujen halkaisijoista. Kankaan A kuidut ovat välillä 15–21 mikrometriä, keskiarvo 17,7. Kankaan B kuidut ovat välillä 22–30 mikrometriä, keskiarvo 25,6. Tuntematon kuitu, 21 plus miinus 1 mikrometriä, on jakaumien välisellä rajalla.
