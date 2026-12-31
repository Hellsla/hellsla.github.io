## fy1-3-L1-01
**Annettu:** $t_1 = 0{,}52\,\text{s}$, $t_2 = 0{,}48\,\text{s}$, $t_3 = 0{,}55\,\text{s}$, $t_4 = 0{,}49\,\text{s}$; mittauksia on $n = 4$
**Kysytty:** mittaussarjan keskiarvo $\bar{t}$ yksikössä $\text{s}$
**Periaate:** Jokaisessa mittauksessa on satunnaisvirhe, joka heittää tulosta milloin mihinkin suuntaan. Kun tulokset lasketaan yhteen ja summa jaetaan mittausten lukumäärällä, heitot kumoavat osin toisensa. Siksi keskiarvo on parempi arvio kuin yksittäinen tulos.
**Kaava:** $$\begin{aligned} \bar{t} &= \dfrac{\sum t_i}{n} \\ &= \dfrac{t_1 + t_2 + t_3 + t_4}{4} \end{aligned}$$
**Muunnokset:** Kaikki ajat ovat sekunteina, joten yksiköitä ei tarvitse muuntaa.
**Sijoitus:** Summa on $0{,}52\,\text{s} + 0{,}48\,\text{s} + 0{,}55\,\text{s} + 0{,}49\,\text{s} = 2{,}04\,\text{s}$, joten $\bar{t} = \dfrac{2{,}04\,\text{s}}{4} = 0{,}51\,\text{s}$
**Vastaus:** $0{,}51\,\text{s}$, kaksi merkitsevää numeroa kuten mittaustuloksissa (jakaja $4$ on tarkka lukumäärä).
**Järkevyys:** Keskiarvon täytyy olla pienimmän tuloksen $0{,}48\,\text{s}$ ja suurimman tuloksen $0{,}55\,\text{s}$ välissä, ja $0{,}51\,\text{s}$ on. Tarkistus takaperin: $4 \cdot 0{,}51\,\text{s} = 2{,}04\,\text{s}$ on tulosten summa.

## fy1-3-L1-02
**Annettu:** oikea arvo (vertailupituus) $x_\text{oikea} = 20{,}0\,\text{cm}$, mittaustulos $x = 20{,}3\,\text{cm}$
**Kysytty:** mittausvirhe $x - x_\text{oikea}$ etumerkkeineen yksikössä $\text{cm}$
**Periaate:** Mittausvirhe on mittaustuloksen ja oikean arvon erotus. Etumerkki kertoo suunnan: plus tarkoittaa, että tulos on liian suuri, ja miinus, että se on liian pieni.
**Kaava:** Mittausvirhe on tuloksen ja oikean arvon erotus: $$\begin{aligned} &\text{mittausvirhe} \\ &= x - x_\text{oikea} \end{aligned}$$
**Muunnokset:** Molemmat pituudet ovat senttimetreinä, joten muunnoksia ei tarvita.
**Sijoitus:** $x - x_\text{oikea} = 20{,}3\,\text{cm} - 20{,}0\,\text{cm} = +0{,}3\,\text{cm}$
**Vastaus:** $+0{,}3\,\text{cm}$ eli tulos on liian suuri. Erotus tunnetaan vain yhden desimaalin tarkkuudella, koska molemmat pituudet on annettu yhdellä desimaalilla.
**Järkevyys:** Tulos $20{,}3\,\text{cm}$ on suurempi kuin oikea arvo $20{,}0\,\text{cm}$, joten virheen pitää olla positiivinen. Suhteessa pituuteen virhe on $\dfrac{0{,}3\,\text{cm}}{20{,}0\,\text{cm}} \approx 1{,}5\,\%$, mikä on mittanauhalle suuri virhe (nauhalla päästään tavallisesti noin millimetrin tarkkuuteen), joten syy on todennäköisesti systemaattinen, esimerkiksi kulunut nauhan alkupää tai väärä nollakohta.

## fy1-3-L1-03
**Annettu:** kuvan viisi tulosta aika-akselilla; pienin tulos $t_\text{min} = 12{,}2\,\text{s}$ ja suurin $t_\text{max} = 12{,}9\,\text{s}$
**Kysytty:** vaihteluvälin puolikas $\Delta t$ yksikössä $\text{s}$
**Periaate:** Tulosten hajonta kertoo satunnaisvirheen suuruudesta. Yksinkertaisin arvio on vaihteluvälin eli suurimman ja pienimmän tuloksen erotuksen puolikas, koska yksittäinen tulos voi poiketa keskikohdasta kumpaan suuntaan tahansa. Vaihteluvälin määräävät vain kaksi ääripäätä, joten muita pisteitä ei tarvita.
**Kuvaajan lukeminen:** Akselin pystyviivat ovat $0{,}1\,\text{s}$:n välein ja numerot $0{,}2\,\text{s}$:n välein. Vasemmanpuoleisin piste on viivalla $12{,}2\,\text{s}$, joten $t_\text{min} = 12{,}2\,\text{s}$. Oikeanpuoleisin piste on viivalla, joka on yhden välin verran numeron $12{,}8$ oikealla puolella, joten $t_\text{max} = 12{,}9\,\text{s}$. Muut pisteet ovat kohdissa $12{,}4\,\text{s}$, $12{,}6\,\text{s}$ ja $12{,}7\,\text{s}$.
**Kaava:** $$\begin{aligned} \Delta t &= \tfrac{1}{2}\left(t_\text{max} - t_\text{min}\right) \\ &= \dfrac{t_\text{max} - t_\text{min}}{2} \end{aligned}$$
**Muunnokset:** Kaikki ajat ovat sekunteina, joten muunnoksia ei tarvita.
**Sijoitus:** $\Delta t = \dfrac{12{,}9\,\text{s} - 12{,}2\,\text{s}}{2} = \dfrac{0{,}7\,\text{s}}{2} = 0{,}35\,\text{s}$
**Vastaus:** $0{,}35\,\text{s}$ on vaihteluvälin tarkka puolikas. Epävarmuus ilmoitetaan yhdellä merkitsevällä numerolla, joten raportissa se on $0{,}4\,\text{s}$. Kumpikin vastaus hyväksytään.
**Järkevyys:** Kuvassa pisteiden ääripäiden väli on seitsemän ruutua eli $0{,}7\,\text{s}$, ja sen puolikas on pienempi kuin vaihteluväli, kuten pitää. Vaihteluvälin keskikohta on $12{,}55\,\text{s}$, ja $12{,}55\,\text{s} \pm 0{,}35\,\text{s}$ antaa juuri välin $12{,}2\,\text{s}$–$12{,}9\,\text{s}$, jolle kaikki pisteet osuvat.

## fy1-3-L1-04
**Annettu:** vaa'an lukema tyhjänä (nollalukema) $m_0 = 0{,}9\,\text{g}$, lukema kappaleen kanssa $m_\text{lukema} = 36{,}4\,\text{g}$
**Kysytty:** kappaleen massa $m$ yksikössä $\text{g}$
**Periaate:** Vaaka lisää jokaiseen lukemaan saman määrän $0{,}9\,\text{g}$, koska se näyttää sen jo tyhjänä. Tämä on systemaattinen virhe, ja se korjataan vähentämällä nollalukema lukemasta.
**Kaava:** $$\begin{aligned} m_\text{lukema} &= m + m_0 \\ m &= m_\text{lukema} - m_0 \end{aligned}$$
**Muunnokset:** Molemmat lukemat ovat grammoina, joten muunnoksia ei tarvita.
**Sijoitus:** $m = 36{,}4\,\text{g} - 0{,}9\,\text{g} = 35{,}5\,\text{g}$
**Vastaus:** $35{,}5\,\text{g}$, kolme merkitsevää numeroa; molemmat lukemat tunnetaan yhden desimaalin tarkkuudella.
**Järkevyys:** Vaaka näyttää liikaa, joten oikean massan täytyy olla pienempi kuin lukema, ja $35{,}5\,\text{g} < 36{,}4\,\text{g}$. Tarkistus: $35{,}5\,\text{g} + 0{,}9\,\text{g} = 36{,}4\,\text{g}$.

## fy1-3-L1-05
**Annettu:** pienin asteikkoväli $d = 1{,}0\,\text{mm}$
**Kysytty:** lukeman epävarmuus $\Delta x$ yksikössä $\text{mm}$
**Periaate:** Lukema luetaan asteikolta lähimmän asteikkoviivan mukaan. Yksinkertaisessa tilanteessa lukeman epävarmuudeksi arvioidaan puoli asteikkoväliä; kokonaisepävarmuus voi olla suurempi, jos esimerkiksi kappaleen reuna on epäselvä tai asteikkoa katsotaan vinosti.
**Kaava:** $$\begin{aligned} \Delta x &= \tfrac{1}{2} d \\ &= \dfrac{d}{2} \end{aligned}$$
**Muunnokset:** Asteikkoväli on jo millimetreinä, joten muunnoksia ei tarvita.
**Sijoitus:** $\Delta x = \dfrac{1{,}0\,\text{mm}}{2} = 0{,}5\,\text{mm}$
**Vastaus:** $0{,}5\,\text{mm}$; virhearvio on karkea arvio, joten se ilmoitetaan yhdellä merkitsevällä numerolla.
**Järkevyys:** Jos viivaimelta luetaan $23{,}0\,\text{mm}$, lukeman perusteella pituus on arviolta välillä $22{,}5\,\text{mm}$–$23{,}5\,\text{mm}$, ja tämä väli on yhden asteikkovälin eli $1{,}0\,\text{mm}$ levyinen. Lukeman epävarmuus on siis pienempi kuin asteikkoväli, mutta mittauksen kokonaisepävarmuus voi olla tätä suurempi.

## fy1-3-L2-01
**Annettu:** $t = 1{,}84\,\text{s}$, $1{,}91\,\text{s}$, $1{,}78\,\text{s}$, $1{,}88\,\text{s}$, $1{,}96\,\text{s}$ ja $1{,}82\,\text{s}$; $n = 6$, $t_\text{min} = 1{,}78\,\text{s}$, $t_\text{max} = 1{,}96\,\text{s}$
**Kysytty:** satunnaisvirheen arvion $\Delta t$ suhde keskiarvoon $\bar{t}$ prosentteina
**Periaate:** Satunnaisvirheen arvio on vaihteluvälin puolikas, ja tuloksen tarkkuutta kuvaa parhaiten sen suhde tulokseen, suhteellinen epävarmuus. Tulokseksi otetaan keskiarvo, koska se pienentää satunnaisvirheen vaikutusta.
**Kaava:** $$\begin{aligned} \bar{t} &= \dfrac{t_1 + \dots + t_6}{6} \\ \Delta t &= \dfrac{t_\text{max} - t_\text{min}}{2} \\ \varepsilon &= \dfrac{\Delta t}{\bar{t}} \cdot 100\,\% \end{aligned}$$
**Muunnokset:** Ajat ovat sekunteina ja suhde on yksikötön. Se kerrotaan sadalla prosenteiksi.
**Sijoitus:** $\bar{t} = \dfrac{11{,}19\,\text{s}}{6} = 1{,}865\,\text{s}$ ja $\Delta t = \dfrac{1{,}96\,\text{s} - 1{,}78\,\text{s}}{2} = 0{,}09\,\text{s}$, joten $\varepsilon = \dfrac{0{,}09\,\text{s}}{1{,}865\,\text{s}} \cdot 100\,\% = 4{,}83\,\%$
**Vastaus:** $5\,\%$, yksi merkitsevä numero kuten virhearviossa $0{,}09\,\text{s}$ (laskimen arvo $4{,}83\,\%$).
**Järkevyys:** Arvio karkeasti: $0{,}09\,\text{s}$ on noin $\tfrac{1}{20}$ ajasta $1{,}87\,\text{s}$, eli noin $5\,\%$. Käsin otetulle ajalle muutaman prosentin satunnaisvirhe on tavallinen.

## fy1-3-L2-02
**Annettu:** sauvan pituus $L_0 = 1{,}000\,\text{m}$ ja nauhan lukemat $L_1 = 1{,}012\,\text{m}$, $L_2 = 1{,}009\,\text{m}$, $L_3 = 1{,}011\,\text{m}$
**Kysytty:** nauhan keskimääräinen virhe $\Delta L_\text{sys}$ yksikössä $\text{mm}$
**Periaate:** Sauva on koko ajan yhtä pitkä, ja kulunut alkupää lisää jokaiseen lukemaan saman määrän: tämä on systemaattinen virhe. Lukemat vaihtelevat hieman satunnaisvirheen takia, joten virhe arvioidaan lukemien keskiarvon ja oikean arvon erotuksena.
**Kaava:** $$\begin{aligned} \bar{L} &= \dfrac{L_1 + L_2 + L_3}{3} \\ \Delta L_\text{sys} &= \bar{L} - L_0 \end{aligned}$$
**Muunnokset:** Tulos tulee metreinä. Koska $1\,\text{m} = 1000\,\text{mm}$, metrin paikalle kirjoitetaan $1000\,\text{mm}$.
**Sijoitus:** Summa on $$\begin{aligned} &1{,}012\,\text{m} + 1{,}009\,\text{m} \\ &+ 1{,}011\,\text{m} \\ &= 3{,}032\,\text{m} \end{aligned}$$, joten $\bar{L} = \dfrac{3{,}032\,\text{m}}{3} = 1{,}01067\,\text{m}$ ja $\Delta L_\text{sys} = 1{,}01067\,\text{m} - 1{,}000\,\text{m} = 0{,}01067\,\text{m}$ eli $\Delta L_\text{sys} = 0{,}01067 \cdot 1000\,\text{mm} = 10{,}67\,\text{mm}$
**Vastaus:** $10{,}7\,\text{mm}$ (laskimen arvo $10{,}67\,\text{mm}$). Lukemien vaihteluvälin puolikas on $1{,}5\,\text{mm}$; sen ensimmäinen numero on 1, joten se ilmoitetaan kahdella numerolla ja tulos millimetrin kymmenesosina: $10{,}7\,\text{mm} \pm 1{,}5\,\text{mm}$.
**Järkevyys:** Jokainen lukema on $9\,\text{mm}$–$12\,\text{mm}$ liian suuri, joten tulos $10{,}7\,\text{mm}$ on näiden välissä. Nauha näyttää noin $1\,\%$ liikaa, ja virheen etumerkki on positiivinen, koska lukemat ylittävät oikean arvon.

## fy1-3-L2-03
**Annettu:** $L_1 = 12{,}4\,\text{cm}$, $L_2 = 0{,}125\,\text{m}$, $L_3 = 123\,\text{mm}$
**Kysytty:** keskiarvo $\bar{L}$ yksikössä $\text{cm}$
**Periaate:** Keskiarvon voi laskea vain samassa yksikössä olevista luvuista, koska eri yksiköissä olevia lukuja ei voi laskea yhteen. Muunnetaan siksi kaikki tulokset ensin senttimetreiksi.
**Kaava:** $$\begin{aligned} \bar{L} &= \dfrac{\sum L_i}{n} \\ &= \dfrac{L_1 + L_2 + L_3}{3} \end{aligned}$$
**Muunnokset:** Metrin paikalle kirjoitetaan $100\,\text{cm}$ ja millimetrin paikalle $0{,}1\,\text{cm}$: $0{,}125 \cdot 100\,\text{cm} = 12{,}5\,\text{cm}$ ja $123 \cdot 0{,}1\,\text{cm} = 12{,}3\,\text{cm}$.
**Sijoitus:** Summa on $$\begin{aligned} &12{,}4\,\text{cm} + 12{,}5\,\text{cm} \\ &+ 12{,}3\,\text{cm} \\ &= 37{,}2\,\text{cm} \end{aligned}$$, joten $\bar{L} = \dfrac{37{,}2\,\text{cm}}{3} = 12{,}4\,\text{cm}$
**Vastaus:** $12{,}4\,\text{cm}$, kolme merkitsevää numeroa kuten mittaustuloksissa.
**Järkevyys:** Keskiarvo on pienimmän $12{,}3\,\text{cm}$ ja suurimman $12{,}5\,\text{cm}$ tuloksen välissä. Jos lukuja ei olisi muunnettu, summa $12{,}4 + 0{,}125 + 123$ antaisi järjettömän keskiarvon $45{,}2$, joten muunnos on välttämätön.

## fy1-3-L2-04
**Annettu:** mittari A: $5{,}2$, $5{,}6$, $5{,}4$, $5{,}3$ ja $5{,}5\,\text{cm}$; mittari B: $5{,}40$, $5{,}43$, $5{,}41$, $5{,}42$ ja $5{,}44\,\text{cm}$
**Kysytty:** suhde $k = \dfrac{\Delta x_\text{A}}{\Delta x_\text{B}}$, jossa $\Delta x$ on vaihteluvälin puolikas
**Periaate:** Vaihteluvälin puolikas kuvaa satunnaisvirheen suuruutta eli sitä, kuinka hyvin mittaus toistuu. Pienempi puolikas tarkoittaa parempaa toistettavuutta, joten suhde kertoo, kuinka paljon parempi toistettavuus toisella mittarilla on.
**Kaava:** $$\begin{aligned} \Delta x_\text{A} &= \dfrac{x_\text{max,A} - x_\text{min,A}}{2} \\ \Delta x_\text{B} &= \dfrac{x_\text{max,B} - x_\text{min,B}}{2} \\ k &= \dfrac{\Delta x_\text{A}}{\Delta x_\text{B}} \end{aligned}$$
**Muunnokset:** Kaikki pituudet ovat senttimetreinä. Suhteessa yksiköt supistuvat, joten muunnoksia ei tarvita.
**Sijoitus:** $\Delta x_\text{A} = \dfrac{5{,}6\,\text{cm} - 5{,}2\,\text{cm}}{2} = 0{,}2\,\text{cm}$ ja $\Delta x_\text{B} = \dfrac{5{,}44\,\text{cm} - 5{,}40\,\text{cm}}{2} = 0{,}02\,\text{cm}$, joten $k = \dfrac{0{,}2\,\text{cm}}{0{,}02\,\text{cm}} = 10$
**Vastaus:** $10$-kertainen; erotuksissa $0{,}4\,\text{cm}$ ja $0{,}04\,\text{cm}$ on yksi merkitsevä numero, joten suhde annetaan yhdellä merkitsevällä numerolla.
**Järkevyys:** Mittarin B tulokset mahtuvat $0{,}04\,\text{cm}$ levyiselle välille ja mittarin A tulokset $0{,}4\,\text{cm}$ levyiselle eli kymmenen kertaa niin leveälle välille. Hyvä toistettavuus ei silti kerro, onko mittarin B keskiarvo oikea.

## fy1-3-L3-01
**Annettu:** aloitusviive $\tau_1 = 0{,}18\,\text{s}$ (kello käynnistyy liian myöhään), lopetusviive $\tau_2 = 0{,}12\,\text{s}$ (kello pysähtyy liian myöhään), lukema $t_\text{lukema} = 3{,}44\,\text{s}$

**Kysytty:** systemaattisen virheen $\Delta t_\text{sys}$ (lukema − oikea aika) suhteellinen osuus oikeasta ajasta $\varepsilon_\text{sys}$ prosentteina, etumerkkeineen

**Periaate:** Viiveet ovat joka mittauksessa samat, joten ne ovat systemaattisia. Myöhään käynnistyvä kello jää jälkeen ja lukema on liian lyhyt, ja myöhään pysäytettävä kello näyttää liikaa. Viiveet vaikuttavat siis vastakkaisiin suuntiin. Oikea aika saadaan lukemasta vähentämällä virhe, ja suhteellinen osuus lasketaan jakamalla virhe oikealla ajalla.

**Kaava:** $$\begin{aligned} t_\text{lukema} &= t_\text{oikea} - \tau_1 + \tau_2 \\ \Delta t_\text{sys} &= t_\text{lukema} - t_\text{oikea} = \tau_2 - \tau_1 \\ t_\text{oikea} &= t_\text{lukema} - \Delta t_\text{sys} \\ \varepsilon_\text{sys} &= \dfrac{\Delta t_\text{sys}}{t_\text{oikea}} \cdot 100\,\% \end{aligned}$$

**Muunnokset:** Kaikki ajat ovat sekunteina, joten muunnoksia ei tarvita.

**Sijoitus:** $\Delta t_\text{sys} = 0{,}12\,\text{s} - 0{,}18\,\text{s} = -0{,}06\,\text{s}$, joten $t_\text{oikea} = 3{,}44\,\text{s} - (-0{,}06\,\text{s}) = 3{,}50\,\text{s}$ ja $\varepsilon_\text{sys} = \dfrac{-0{,}06\,\text{s}}{3{,}50\,\text{s}} \cdot 100\,\% = -1{,}714\,\%$

**Vastaus:** $-2\,\%$, koska viiveiden erotuksessa $-0{,}06\,\text{s}$ on vain yksi merkitsevä numero, eikä suhteellinen osuus voi olla sitä tarkempi. Kaksi numeroa, $-1{,}7\,\%$, kelpaa myös. Miinus kertoo, että lukema on liian lyhyt.

**Järkevyys:** Aloitusviive on suurempi kuin lopetusviive, joten lukema jää lyhyeksi ja etumerkki on negatiivinen. Viiveet kumoavat toisensa suurelta osin: virhe on vain kolmasosa aloitusviiveestä. Tarkistus: oikea aika $3{,}50\,\text{s}$ antaa viiveiden jälkeen lukeman $3{,}44\,\text{s}$, ja $0{,}06\,\text{s} : 3{,}5\,\text{s} \approx 0{,}017$.

## fy1-3-L3-02
**Annettu:** arkkien lukumäärä $n = 250$, pienin asteikkoväli $d = 1{,}0\,\text{mm}$
**Kysytty:** yhden arkin paksuuden virhearvio $\Delta h_1$ yksikössä $\mu\text{m}$
**Periaate:** Pinon paksuus on $n$ yhtä paksun arkin summa, $h = n h_1$. Pinon paksuuden lukemassa on epävarmuus, ja koska arkkien lukumäärä on tarkka, yhden arkin paksuuden epävarmuus on pinon epävarmuus jaettuna luvulla $n$.
**Kaava:** $$\begin{aligned} \Delta h &= \dfrac{d}{2} \\ \Delta h_1 &= \dfrac{\Delta h}{n} \\ &= \dfrac{d}{2n} \end{aligned}$$
**Muunnokset:** Tulos tulee millimetreinä. Koska $1\,\text{mm} = 1000\,\mu\text{m}$, millimetrin paikalle kirjoitetaan $1000\,\mu\text{m}$.
**Sijoitus:** $\Delta h_1 = \dfrac{1{,}0\,\text{mm}}{2 \cdot 250} = \dfrac{0{,}5\,\text{mm}}{250} = 0{,}0020\,\text{mm}$ eli $\Delta h_1 = 0{,}0020 \cdot 1000\,\mu\text{m} = 2{,}0\,\mu\text{m}$
**Vastaus:** $2\,\mu\text{m}$, yksi merkitsevä numero, koska virhearvio pyöristetään yhteen merkitsevään numeroon; arkkien lukumäärä on tarkka luku.
**Järkevyys:** Tavallisen kopiopaperin paksuus on noin $0{,}1\,\text{mm} = 100\,\mu\text{m}$, joten suhteellinen epävarmuus on noin $2\,\%$. Yhden arkin mittaaminen suoraan viivaimella antaisi epävarmuudeksi $0{,}5\,\text{mm}$ eli suhteellisesti noin $500\,\%$, joten pinoa mitattaessa suhteellinen epävarmuus on vain 1/250 tästä.

## fy1-3-L3-03
**Annettu:** oikea arvo $x_\text{oikea} = 8{,}00\,\text{cm}$; lukemat $8{,}04\,\text{cm}$, $8{,}07\,\text{cm}$, $80{,}5\,\text{mm}$, $0{,}0809\,\text{m}$ ja $8{,}05\,\text{cm}$; $n = 5$

**Kysytty:** a) systemaattisen virheen arvio $\Delta x_\text{sys}$ yksikössä $\text{cm}$; b) satunnaisvirheen arvio $\Delta x$ ja vertailu systemaattiseen virheeseen

**Periaate:** Lukemat ovat tiiviisti toistensa lähellä mutta kaikki oikean arvon yläpuolella. Keskiarvo pienentää satunnaisvirhettä, joten sen ero oikeaan arvoon kuvaa jäljelle jäänyttä systemaattista virhettä. Satunnaisvirhettä arvioidaan vaihteluvälin puolikkaalla, ja virhe on selvä vasta, jos se ylittää tämän hajonnan.

**Kaava:** $$\begin{aligned} \bar{x} &= \dfrac{x_1 + \dots + x_5}{5} \\ \Delta x_\text{sys} &= \bar{x} - x_\text{oikea} \\ \Delta x &= \dfrac{x_\text{max} - x_\text{min}}{2} \end{aligned}$$

**Muunnokset:** Lukemat muutetaan senttimetreiksi: $80{,}5\,\text{mm} = 8{,}05\,\text{cm}$ ja $0{,}0809\,\text{m} = 8{,}09\,\text{cm}$.

**Sijoitus:** Summa on $$\begin{aligned} &8{,}04\,\text{cm} + 8{,}07\,\text{cm} + 8{,}05\,\text{cm} \\ &+ 8{,}09\,\text{cm} + 8{,}05\,\text{cm} \\ &= 40{,}30\,\text{cm} \end{aligned}$$, joten $\bar{x} = \dfrac{40{,}30\,\text{cm}}{5} = 8{,}06\,\text{cm}$ ja $\Delta x_\text{sys} = 8{,}06\,\text{cm} - 8{,}00\,\text{cm} = 0{,}06\,\text{cm}$. Kohdassa b) $\Delta x = \dfrac{8{,}09\,\text{cm} - 8{,}04\,\text{cm}}{2} = 0{,}025\,\text{cm}$.

**Vastaus:** a) $0{,}06\,\text{cm}$, yksi merkitsevä numero; erotus on kahden desimaalin tarkkuudella. b) $\Delta x = 0{,}025\,\text{cm} \approx 0{,}03\,\text{cm}$, joten systemaattinen virhe on noin kaksi kertaa hajonnan suuruinen eli selvästi hajontaa suurempi.

**Järkevyys:** Kaikki lukemat ovat oikean arvon yläpuolella ja siirtymä on suurempi kuin hajonta, joten kyse ei ole sattumasta vaan systemaattisesta virheestä, esimerkiksi työntömitan väärästä nollakohdasta. Sen suuruus $0{,}6\,\text{mm}$ on työntömitalle uskottava. Jos kaikista lukemista vähennetään $0{,}06\,\text{cm}$, ne ovat $7{,}98\,\text{cm}$–$8{,}03\,\text{cm}$ eli lähellä oikeaa arvoa.

## fy1-3-L1-06
**Kysytty:** mikä tilanteista on systemaattinen virhe.
**Periaate:** Systemaattinen virhe on joka mittauksessa suunnaltaan ja suuruudeltaan lähes sama, esimerkiksi mittarin väärä nollakohta. Satunnaisvirhe vaihtelee sattumanvaraisesti kumpaan suuntaan tahansa, ja karkea virhe on yksittäinen erehdys, joka näkyy muista poikkeavana tuloksena.
**Mallivastaus:** Systemaattinen virhe on lämpömittarin väärä nollakohta: jäävedessä mittari näyttää joka kerralla noin $1{,}5\,{}^\circ\text{C}$ liikaa, joten kaikki lukemat siirtyvät samaan suuntaan. Toistaminen ja keskiarvo eivät poista sitä, mutta vertailu tunnettuun arvoon (jäävesi on $0\,{}^\circ\text{C}$) paljastaa sen, ja lukemat korjataan vähentämällä virhe.

Kellon vaihteleva pysäytyshetki ja vaihteleva katselusuunta ovat satunnaisvirheitä, joita keskiarvo pienentää. Väärin kirjattu luku $34{,}2\,\text{s}$ on karkea virhe, joka tarkistetaan ja korjataan.

## fy1-3-L1-07
**Annettu:** $x_1 = 5{,}41\,\text{cm}$, $x_2 = 5{,}47\,\text{cm}$, $x_3 = 5{,}39\,\text{cm}$, $x_4 = 5{,}44\,\text{cm}$, $x_5 = 5{,}43\,\text{cm}$; $n = 5$
**Kysytty:** keskiarvo $\bar{x}$ yksikössä $\text{cm}$, pyöristettynä virhearvion $\Delta x$ tarkkuuteen
**Periaate:** Tulos ilmoitetaan muodossa $\bar{x} \pm \Delta x$. Virhearvio pyöristetään yhteen merkitsevään numeroon (kahteen, jos ensimmäinen numero on 1), ja keskiarvo pyöristetään samaan desimaaliin, koska numerot virhearvion desimaalin jälkeen ovat jo epävarmoja.
**Kaava:** $$\begin{aligned} \bar{x} &= \dfrac{x_1 + x_2 + x_3 + x_4 + x_5}{5} \\ \Delta x &= \dfrac{x_\text{max} - x_\text{min}}{2} \end{aligned}$$
**Muunnokset:** Kaikki pituudet ovat senttimetreinä, joten muunnoksia ei tarvita.
**Sijoitus:** Tulosten summa on $$\begin{aligned} &5{,}41\,\text{cm} + 5{,}47\,\text{cm} + 5{,}39\,\text{cm} \\ &+ 5{,}44\,\text{cm} + 5{,}43\,\text{cm} \\ &= 27{,}14\,\text{cm} \end{aligned}$$, joten $\bar{x} = \dfrac{27{,}14\,\text{cm}}{5} = 5{,}428\,\text{cm}$ ja $\Delta x = \dfrac{5{,}47\,\text{cm} - 5{,}39\,\text{cm}}{2} = 0{,}04\,\text{cm}$
**Vastaus:** $5{,}43\,\text{cm}$, sillä virhearvio $0{,}04\,\text{cm}$ ilmoitetaan yhdellä merkitsevällä numerolla eli sadasosina (ensimmäinen numero ei ole 1). Tulos on $5{,}43\,\text{cm} \pm 0{,}04\,\text{cm}$.
**Järkevyys:** Väli $5{,}43\,\text{cm} \pm 0{,}04\,\text{cm}$ eli $5{,}39\,\text{cm}$–$5{,}47\,\text{cm}$ kattaa kaikki viisi tulosta. Tulos $5{,}428\,\text{cm}$ olisi liian tarkka, koska se antaisi ymmärtää, että leveys tunnetaan senttimetrin tuhannesosan tarkkuudella, vaikka virhearvio on senttimetrin sadasosien suuruinen.

## fy1-3-L1-08
**Annettu:** viivaimen pienin asteikkoväli $d_\text{v} = 1{,}0\,\text{mm}$, työntömitan näytön pienin askel $d_\text{t} = 0{,}01\,\text{mm}$
**Kysytty:** kuinka moninkertainen viivaimen lukeman epävarmuus $\Delta x_\text{v}$ on työntömitan lukeman epävarmuuteen $\Delta x_\text{t}$ verrattuna
**Periaate:** Kummankin lukeman epävarmuudeksi arvioidaan puoli pienintä lukemaväliä: asteikolta luettaessa lukema sijoitetaan viivojen väliin, ja digitaalinen näyttö pyöristää lukeman lähimpään askeleeseen. Pienempi lukemaväli tarkoittaa pienempää lukemisepävarmuutta, joten työntömitta on tarkempi väline. Se on arvio lukemisesta; mittauksen kokonaisepävarmuuteen voivat vaikuttaa myös mittari ja menetelmä.
**Kaava:** $$\begin{aligned} \Delta x_\text{v} &= \dfrac{d_\text{v}}{2} \\ \Delta x_\text{t} &= \dfrac{d_\text{t}}{2} \\ \Delta x_\text{v} : \Delta x_\text{t} &= \dfrac{\Delta x_\text{v}}{\Delta x_\text{t}} \end{aligned}$$
**Muunnokset:** Molemmat välit ovat millimetreinä, joten muunnoksia ei tarvita.
**Sijoitus:** $\Delta x_\text{v} = \dfrac{1{,}0\,\text{mm}}{2} = 0{,}5\,\text{mm}$ ja $\Delta x_\text{t} = \dfrac{0{,}01\,\text{mm}}{2} = 0{,}005\,\text{mm}$, joten $0{,}5\,\text{mm} : 0{,}005\,\text{mm} = 100$
**Vastaus:** $100$-kertainen. Suhde on tarkka, koska molemmat epävarmuudet on arvioitu samalla säännöllä (puolet lukemavälistä). Työntömitan lukemisepävarmuus on sadasosa viivaimen epävarmuudesta.
**Järkevyys:** Suhde on sama kuin lukemavälien suhde $1{,}0\,\text{mm} : 0{,}01\,\text{mm} = 100$, koska puolittaminen supistuu pois. Viivaimella paksuus luetaan puolen millimetrin tarkkuudella ja työntömitalla puolen sadasosamillimetrin tarkkuudella, mikä vastaa arkikokemusta siitä, että työntömitta on tarkempi.
## fy1-3-L2-05
**Annettu:** taulukon kahdeksan aikaa $t_{10}$ (10 kierrosta): $18{,}12\,\text{s}$, $18{,}31\,\text{s}$, $18{,}05\,\text{s}$, $18{,}27\,\text{s}$, $18{,}19\,\text{s}$, $18{,}35\,\text{s}$, $18{,}10\,\text{s}$ ja $18{,}22\,\text{s}$; $n = 8$
**Kysytty:** yhden kierroksen ajan keskiarvo $\bar{T}$ ja sen virhearvio $\Delta T$ yksikössä $\text{s}$
**Periaate:** Käsin otetussa ajassa on satunnaisvirhe, joten tulokseksi otetaan keskiarvo ja virhearvioksi vaihteluvälin puolikas. Kymmenen kierroksen ajasta saadaan yhden kierroksen aika jakamalla sekä keskiarvo että virhearvio tarkalla luvulla $10$.
**Kaava:** $$\begin{aligned} \bar{t}_{10} &= \dfrac{t_1 + \dots + t_8}{8} \\ \Delta t_{10} &= \dfrac{t_\text{max} - t_\text{min}}{2} \\ \bar{T} &= \dfrac{\bar{t}_{10}}{10} \\ \Delta T &= \dfrac{\Delta t_{10}}{10} \end{aligned}$$
**Muunnokset:** Ei tarvita: kaikki ajat ovat sekunteina.
**Sijoitus:** Summa on $145{,}61\,\text{s}$, joten $\bar{t}_{10} = \dfrac{145{,}61\,\text{s}}{8} = 18{,}20125\,\text{s}$ ja $\Delta t_{10} = \dfrac{18{,}35\,\text{s} - 18{,}05\,\text{s}}{2} = 0{,}15\,\text{s}$. Siis $\bar{T} = \dfrac{18{,}20125\,\text{s}}{10} = 1{,}820125\,\text{s}$ ja $\Delta T = \dfrac{0{,}15\,\text{s}}{10} = 0{,}015\,\text{s}$.
**Vastaus:** Virhearvio $0{,}015\,\text{s}$ ilmoitetaan kahdella merkitsevällä numerolla, koska ensimmäinen numero on 1, joten tulos pyöristetään tuhannesosiin: $T = 1{,}820\,\text{s} \pm 0{,}015\,\text{s}$.
**Järkevyys:** Tavallinen levysoittimen nopeus on $33{,}33$ kierrosta minuutissa, jolloin yksi kierros kestää $60\,\text{s} : 33{,}33 = 1{,}800\,\text{s}$. Mitattu $1{,}820\,\text{s} \pm 0{,}015\,\text{s}$ on suuruusluokaltaan oikea, mutta $1{,}800\,\text{s}$ jää juuri sen välin ulkopuolelle; levysoitin voi siis pyöriä hieman hitaasti tai ajanotossa voi olla pieni systemaattinen virhe.

Kymmenen kierroksen mittaus pienentää reaktioajan suhteellista osuutta: virhearvio $0{,}15\,\text{s}$ on vain noin $0{,}8\,\%$ ajasta $18{,}2\,\text{s}$.

## fy1-3-L2-06
**Annettu:** tunnettu tilavuus $V_\text{oikea} = 50{,}0\,\text{ml}$; ryhmän A tulokset $50{,}9\,\text{ml}$, $51{,}1\,\text{ml}$, $50{,}8\,\text{ml}$, $51{,}0\,\text{ml}$, $50{,}9\,\text{ml}$ ja ryhmän B tulokset $49{,}4\,\text{ml}$, $50{,}5\,\text{ml}$, $49{,}8\,\text{ml}$, $50{,}3\,\text{ml}$, $50{,}1\,\text{ml}$
**Kysytty:** sarjan A keskiarvon poikkeama $\bar{V}_\text{A} - V_\text{oikea}$ etumerkkeineen yksikössä $\text{ml}$; kummassa sarjassa toistettavuus on parempi ja kumman keskiarvo on lähempänä oikeaa arvoa
**Periaate:** Toistettavuus kertoo satunnaisvirheestä, ja sitä kuvaa vaihteluvälin puolikas $\Delta V$. Keskiarvon ero tunnettuun arvoon kertoo systemaattisesta virheestä, jota toistaminen ei pienennä.
**Kaava:** $$\begin{aligned} \bar{V} &= \dfrac{V_1 + \dots + V_5}{5} \\ \Delta V &= \dfrac{V_\text{max} - V_\text{min}}{2} \\ \text{poikkeama} &= \bar{V}_\text{A} - V_\text{oikea} \end{aligned}$$
**Muunnokset:** Ei tarvita: kaikki tilavuudet ovat millilitroina.
**Sijoitus:** $\bar{V}_\text{A} = \dfrac{254{,}7\,\text{ml}}{5} = 50{,}94\,\text{ml}$, joten poikkeama on $50{,}94\,\text{ml} - 50{,}0\,\text{ml} = 0{,}94\,\text{ml}$. Lisäksi $\Delta V_\text{A} = \dfrac{51{,}1\,\text{ml} - 50{,}8\,\text{ml}}{2} = 0{,}15\,\text{ml}$ ja $\Delta V_\text{B} = \dfrac{50{,}5\,\text{ml} - 49{,}4\,\text{ml}}{2} = 0{,}55\,\text{ml} \approx 0{,}6\,\text{ml}$; $\bar{V}_\text{B} = 50{,}02\,\text{ml}$.
**Vastaus:** $+0{,}94\,\text{ml}$. Lukemat ovat kolmen merkitsevän numeron lukuja, ja koska virhearvio $\Delta V_\text{A} = 0{,}15\,\text{ml}$ on sadasosien tarkkuudella, myös poikkeama ilmoitetaan sadasosina. Sarjan A toistettavuus on parempi ($0{,}15\,\text{ml} < 0{,}55\,\text{ml}$), mutta sen tulokset ovat kaikki yli $50\,\text{ml}$, eli siinä on systemaattinen virhe. Sarjan B keskiarvo on lähempänä oikeaa arvoa, vaikka hajonta on suurempi.
**Järkevyys:** Kaikki A:n tulokset ovat samalla puolella oikeaa arvoa, ja poikkeama $0{,}94\,\text{ml}$ on moninkertainen hajontaan $\Delta V_\text{A} = 0{,}15\,\text{ml}$ verrattuna, joten poikkeama ei todennäköisesti ole satunnaista. Hyvä toistettavuus ei siis takaa oikeaa tulosta.

## fy1-3-L2-07
**Annettu:** heilahdusaika $T \approx 1{,}5\,\text{s}$; reaktioajan epävarmuus koko mitatulle ajalle $\Delta t = 0{,}2\,\text{s}$ (arvio); vaadittu suhteellinen epävarmuus enintään $1\,\%$
**Kysytty:** heilahdusten vähimmäismäärä $N$
**Periaate:** Reaktioaika vaikuttaa kerran alussa ja kerran lopussa, oli mitattava aika lyhyt tai pitkä. Kun mitataan $N$ heilahdusta ja aika jaetaan luvulla $N$, myös epävarmuus jaetaan luvulla $N$.
**Kaava:** $$\begin{aligned} \Delta T &= \dfrac{\Delta t}{N} \\ \dfrac{\Delta T}{T} &\le 0{,}01 \\ \dfrac{\Delta t}{N \cdot T} &\le 0{,}01 \\ N &\ge \dfrac{\Delta t}{0{,}01 \cdot T} \end{aligned}$$
**Muunnokset:** Ei tarvita: kaikki ajat ovat sekunteina, ja $1\,\% = 0{,}01$.
**Sijoitus:** $N \ge \dfrac{0{,}2\,\text{s}}{0{,}01 \cdot 1{,}5\,\text{s}} = 13{,}33\ldots$
**Vastaus:** Heilahduksia täytyy mitata vähintään $14$, koska $N$ on kokonaisluku ja $13$ ei riitä ($0{,}2\,\text{s} : (13 \cdot 1{,}5\,\text{s}) \approx 1{,}03\,\%$).
**Järkevyys:** Tarkistus: $N = 14$ antaa $\Delta T = 0{,}2\,\text{s} : 14 \approx 0{,}0143\,\text{s}$ ja $0{,}0143\,\text{s} : 1{,}5\,\text{s} \approx 0{,}95\,\%$, joten vaatimus täyttyy. Yhden heilahduksen mittaus antaisi epävarmuudeksi $0{,}2\,\text{s} : 1{,}5\,\text{s} \approx 13\,\%$.
**Mallivastaus:** Reaktioajan aiheuttama virhe ei kasva mitattavan ajan mukana, vaan se on suunnilleen yhtä suuri lyhyessä ja pitkässä mittauksessa. Pitkä mittaus jaetaan monelle heilahdukselle, jolloin yhteen heilahdukseen tuleva osuus pienenee. Toistaminen pienentää myös satunnaisvirhettä keskiarvon avulla.

## fy1-3-L3-04
**Annettu:** taulukon kahdeksan aikaa; kuudes tulos $2{,}97\,\text{s}$ poikkeaa muista, ja laboratoriopäiväkirjassa on sen kohdalla merkintä, että kello pysäytettiin myöhään
**Kysytty:** saako tuloksen jättää pois, keskiarvo $\bar{t}$ yksikössä $\text{s}$, ja mitä tehtäisiin, jos syytä ei olisi kirjattu
**Periaate:** Selvästi poikkeava tulos tarkistetaan, mutta sitä ei poisteta pelkästään siksi, että se poikkeaa. Se saa jäädä pois vain, jos karkean virheen syy löytyy ja poisjättö perustellaan ja kirjataan. Tässä päiväkirjan merkintä kertoo syyn: kello pysäytettiin myöhässä. Jos syytä ei löydy, tulos pysyy aineistossa ja poikkeama kuvataan epävarmuudessa.
**Kaava:** $$\begin{aligned} \bar{t} &= \dfrac{\sum t_i}{n} \\ &= \dfrac{t_1 + \dots + t_n}{n} \\ n &= 7 \end{aligned}$$
**Muunnokset:** Ei tarvita: kaikki ajat ovat sekunteina.
**Sijoitus:** Tulosten summa on $$\begin{aligned} &2{,}41\,\text{s} + 2{,}38\,\text{s} + 2{,}44\,\text{s} + 2{,}40\,\text{s} \\ &+ 2{,}43\,\text{s} + 2{,}39\,\text{s} + 2{,}42\,\text{s} \\ &= 16{,}87\,\text{s} \end{aligned}$$, joten $\bar{t} = \dfrac{16{,}87\,\text{s}}{7} = 2{,}41\,\text{s}$
**Vastaus:** Tuloksen saa jättää pois, koska päiväkirjan merkintä antaa syyn ja poisjättö kirjataan; keskiarvo on $2{,}41\,\text{s}$, kolme merkitsevää numeroa kuten mittauksissa. Vaihteluvälin puolikas on $(2{,}44\,\text{s} - 2{,}38\,\text{s}) : 2 = 0{,}03\,\text{s}$. Jos syytä ei olisi löytynyt, tulos pysyisi aineistossa: keskiarvo olisi $19{,}84\,\text{s} : 8 = 2{,}48\,\text{s}$ ja vaihteluvälin puolikas $(2{,}97\,\text{s} - 2{,}38\,\text{s}) : 2 \approx 0{,}3\,\text{s}$, kymmenkertainen.

Tulos olisi $t = 2{,}5\,\text{s} \pm 0{,}3\,\text{s}$, poikkeama mainittaisiin ja mittaus kannattaisi toistaa.
**Järkevyys:** Poikkeavan tuloksen kanssa keskiarvo siirtyy $0{,}07\,\text{s}$ eli yli kaksi kertaa vaihteluvälin puolikkaan $0{,}03\,\text{s}$ verran. Poisjättö perustuu kirjattuun syyhyn eikä poikkeaman suuruuteen $2{,}97\,\text{s} - 2{,}41\,\text{s} = 0{,}56\,\text{s}$: päiväkirjan merkinnän perusteella tulos on karkea virhe.

## fy1-3-L3-05
**Annettu:** $\rho_\text{A} = 2{,}74\,\text{g/cm}^3$, $\Delta\rho_\text{A} = 0{,}05\,\text{g/cm}^3$; $\rho_\text{B} = 2{,}60\,\text{g/cm}^3$, $\Delta\rho_\text{B} = 0{,}05\,\text{g/cm}^3$; opiskelijan päätelmä: ero on noin $5\,\%$, joten tulokset ovat sopusoinnussa
**Kysytty:** opiskelijan päättelyn virhe, ovatko tulokset sopusoinnussa, ja epävarmuusvälien väliin jäävä rako $E$ yksikössä $\text{g/cm}^3$
**Periaate:** Kahden tuloksen sopusointua arvioidaan tässä yksinkertaistetusti ilmoitettujen epävarmuusarvioiden väleillä, ei sillä, kuinka monta prosenttia tulokset eroavat. Jos välit $\rho \pm \Delta\rho$ menevät päällekkäin, eroa ei voida osoittaa; jos eivät, ero on suurempi kuin ilmoitetut epävarmuudet selittävät. Epävarmuudet ovat arvioita, eivät varmoja rajoja.
**Kaava:** rako on tulosten eron ja epävarmuuksien summan erotus: $E = |\rho_\text{A} - \rho_\text{B}| - (\Delta\rho_\text{A} + \Delta\rho_\text{B})$
**Muunnokset:** Ei tarvita: kaikki arvot ovat yksikössä $\text{g/cm}^3$.
**Sijoitus:** $$\begin{aligned} E &= |2{,}74\,\text{g/cm}^3 - 2{,}60\,\text{g/cm}^3| \\ &- (0{,}05\,\text{g/cm}^3 + 0{,}05\,\text{g/cm}^3) \\ &= 0{,}14\,\text{g/cm}^3 - 0{,}10\,\text{g/cm}^3 \\ &= 0{,}04\,\text{g/cm}^3 \end{aligned}$$
**Vastaus:** $0{,}04\,\text{g/cm}^3$, kaksi desimaalia kuten tuloksissa. Opiskelijan virhe on arvioida sopusointua prosenttierolla: välit $2{,}69$–$2{,}79\,\text{g/cm}^3$ ja $2{,}55$–$2{,}65\,\text{g/cm}^3$ eivät mene päällekkäin, vaan niiden väliin jää $0{,}04\,\text{g/cm}^3$. Koska annetut epävarmuusvälit eivät mene päällekkäin, mittaustulokset eivät ole sopusoinnussa näiden ilmoitettujen epävarmuusarvioiden perusteella.

Epävarmuusarviot eivät kuitenkaan ole varmoja rajoja, eikä pelkkä välien erillisyys ratkaise eron tilastollista merkitsevyyttä. Eron syytä kannattaa etsiä esimerkiksi systemaattisesta virheestä. Ero ei silti todista kummankaan tuloksen vääräksi.
**Järkevyys:** Epävarmuudet ovat noin $2\,\%$ tuloksista, joten $5\,\%$:n ero on yli kaksinkertainen niihin verrattuna. Jos B olisi $2{,}66\,\text{g/cm}^3$, välit osuisivat päällekkäin, vaikka tulokset eroaisivat vielä $0{,}08\,\text{g/cm}^3$.

## fy1-3-L2-08
**Annettu:** kevyt kuula: $14{,}3\,\text{s}$, $14{,}1\,\text{s}$, $14{,}4\,\text{s}$, $14{,}2\,\text{s}$, $14{,}5\,\text{s}$; raskas kuula: $14{,}4\,\text{s}$, $14{,}2\,\text{s}$, $14{,}5\,\text{s}$, $14{,}3\,\text{s}$, $14{,}4\,\text{s}$; käsin otetun ajan epävarmuus $\Delta t = 0{,}2\,\text{s}$ jokaiselle tulokselle
**Kysytty:** mitä päätelmää aineisto tukee, kun keskiarvojen eroa verrataan epävarmuuteen $\Delta t$
**Periaate:** Kahden keskiarvon eroa verrataan epävarmuuteen. Jos ero on pienempi kuin epävarmuus, eroa ei voida osoittaa mittauksella; se ei kuitenkaan todista, että suureet ovat yhtä suuret. Tulosta ei myöskään saa ilmoittaa tarkemmin kuin epävarmuus sallii.
**Mallivastaus:** Laskimen antamat keskiarvot ovat $\bar{t}_\text{kevyt} = \dfrac{71{,}5\,\text{s}}{5} = 14{,}30\,\text{s}$ ja $\bar{t}_\text{raskas} = \dfrac{71{,}8\,\text{s}}{5} = 14{,}36\,\text{s}$, joten ero on $14{,}36\,\text{s} - 14{,}30\,\text{s} = 0{,}06\,\text{s}$. Tämä on kolmasosa epävarmuudesta $0{,}2\,\text{s}$. Sarjojen sisäistä vaihtelua kuvaa vaihteluväli eli suurimman ja pienimmän tuloksen erotus: kevyellä kuulalla $14{,}5\,\text{s} - 14{,}1\,\text{s} = 0{,}4\,\text{s}$ ja raskaalla $14{,}5\,\text{s} - 14{,}2\,\text{s} = 0{,}3\,\text{s}$. Kummankin sarjan vaihteluväli on vähintään viisinkertainen keskiarvojen eroon verrattuna ja sarjat menevät suurelta osin päällekkäin, joten ero voi olla pelkkää satunnaisvaihtelua. Oikea päätelmä on, että aineisto ei osoita kuulan massan vaikuttavan heilahdusaikaan.

Väite ”raskas heilahtaa hitaammin” ylittää aineiston, koska se pitää epävarmuuden sisällä olevaa eroa todellisena. Väite ”massa ei vaikuta” menee liian pitkälle, koska mittauksella ei voi erottaa pientä todellista eroa.

Kymmenen heilahduksen aika $14{,}300\,\text{s}$ on ylitarkka, koska epävarmuus $0{,}2\,\text{s}$ sallii vain kymmenesosasekunnin tarkkuuden, esimerkiksi kymmenen heilahduksen aika $14{,}3\,\text{s} \pm 0{,}2\,\text{s}$ (yhden heilahduksen aika on noin $1{,}43\,\text{s} \pm 0{,}02\,\text{s}$). Eron havaitsemiseksi tarvittaisiin tarkempi ajanotto, esimerkiksi valokenno, tai pitempi mitattu aika.

## fy1-3-L1-09
**Annettu:** mittaukset $1{,}004$; $1{,}012$; $1{,}008$; $1{,}014$; $1{,}012$ (yksikössä $\text{g/cm}^3$); taulukosta (MAFY-taulukko, veden tiheys eri lämpötiloissa) $\rho_\text{taulukko} = 0{,}998206\,\text{g/cm}^3$ lämpötilassa $20\,{}^\circ\text{C}$
**Kysytty:** keskiarvon $\bar{x}$ prosentuaalinen poikkeama taulukon arvosta
**Periaate:** Mittaustulos on keskiarvo $\bar{x}$, ja sitä verrataan tunnettuun taulukon arvoon. Poikkeama suhteutetaan taulukon arvoon ja ilmoitetaan prosentteina.
**Kaava:** $$\begin{aligned} \bar{x} &= \dfrac{x_1 + x_2 + x_3 + x_4 + x_5}{5} \\ \text{poikkeama} &= \dfrac{\bar{x} - \rho_\text{taulukko}}{\rho_\text{taulukko}}\cdot100\,\% \end{aligned}$$
**Muunnokset:** Kaikki tiheydet ovat yksikössä $\text{g/cm}^3$, joten muunnoksia ei tarvita; poikkeama on yksikötön suhde, joka kerrotaan sadalla prosenteiksi.
**Sijoitus:** $$\begin{aligned} \bar{x} &= \dfrac{\begin{matrix} 1{,}004 + 1{,}012 + 1{,}008 \\ {} + 1{,}014 + 1{,}012 \end{matrix}}{5}\,\dfrac{\text{g}}{\text{cm}^3} \\ &= 1{,}010\,\dfrac{\text{g}}{\text{cm}^3} \end{aligned}$$ ja $$\begin{aligned} &\text{poikkeama} \\ &= \dfrac{1{,}010 - 0{,}998206}{0{,}998206} \\ &\cdot100\,\% \\ &= 1{,}18\,\% \end{aligned}$$
**Vastaus:** $1{,}2\,\%$ (tarkemmin $1{,}18\,\%$), kaksi merkitsevää numeroa, koska erotuksella $$\begin{aligned} &1{,}010\,\text{g/cm}^3 \\ &- 0{,}998\,\text{g/cm}^3 \\ &= 0{,}012\,\text{g/cm}^3 \end{aligned}$$ on kaksi merkitsevää numeroa. Taulukon arvo on MAFY-taulukosta (veden tiheys eri lämpötiloissa).

Lisäksi: virhearvio on $$\begin{aligned} \Delta x &= \tfrac{1{,}014 - 1{,}004}{2}\,\text{g/cm}^3 \\ &= 0{,}005\,\text{g/cm}^3 \end{aligned}$$, joten väli $\bar{x} \pm \Delta x$ on $1{,}005\ldots1{,}015\,\text{g/cm}^3$ eikä sisällä taulukon arvoa: mittauksissa on todennäköisesti systemaattinen virhe.
**Järkevyys:** Kaikki mittaukset ovat taulukon arvoa suurempia, ja poikkeama on yli prosentin, mutta veden tiheys on likimain $1\,\text{g/cm}^3$, joten keskiarvo on oikeaa suuruusluokkaa ja poikkeama pieni.

## fy1-3-L3-06
**Annettu:** CERNin tiedote 23. syyskuuta 2011 ja sen päivitykset: lähteen ja ilmaisimen välinen matka noin $730\,\text{km}$, mitattu $20\,\text{cm}$:n epävarmuudella; neutriinojen kulkuaika mitattu alle $10\,\text{ns}$:n tarkkuudella; yli $15\,000$ havaittua neutriinoa. Valon nopeus tyhjiössä $c = 2{,}998\cdot10^{8}\,\text{m/s}$ ja poikkeama $\Delta t = 60\,\text{ns}$.

**Kysytty:** a) mittaus ja sen tarkkuus, tuloksen yllättävyys; b) valon kulkuaika $t$, suhteellinen poikkeama $\dfrac{\Delta t}{t}$ prosentteina ja valon kulkema matka $\Delta s$ ajassa $\Delta t$; c) mitä myöhemmin havaittiin ja virheen laji; d) miksi yksi poikkeava tulos ei kumoa teoriaa

**Periaate:** Nopeus saadaan mittaamalla matka ja kulkuaika. Jos neutriinot saapuvat aikaisemmin kuin valo ehtisi, niiden nopeus olisi suurempi kuin $c$. Poikkeaman merkitys arvioidaan suhteuttamalla se koko kulkuaikaan ja mittausten epävarmuuksiin.

**Mallivastaus a):** Tutkijat mittasivat neutriinojen kulkuajan CERNistä Gran Sasson laboratorioon. Matka mitattiin $20\,\text{cm}$:n epävarmuudella ja aika alle $10\,\text{ns}$:n tarkkuudella GPS-järjestelmien ja atomikellojen avulla. Neutriinot näyttivät saapuvan noin $60\,\text{ns}$ aikaisemmin kuin valo olisi ehtinyt.

Tulos oli yllättävä, koska Einsteinin suhteellisuusteorian mukaan mikään ei kulje valoa nopeammin, eikä lukuisissa aiemmissa kokeissa ollut löytynyt poikkeamia teoriasta.

**Kaava:** $$\begin{aligned} s &= ct \\ t &= \dfrac{s}{c} \\ \Delta s &= c\,\Delta t \\ \text{suhteellinen poikkeama} &= \dfrac{\Delta t}{t} \end{aligned}$$

**Muunnokset:** $s = 730\,\text{km} = 7{,}30\cdot10^{5}\,\text{m}$ ja $\Delta t = 60\,\text{ns} = 60\cdot10^{-9}\,\text{s} = 6{,}0\cdot10^{-8}\,\text{s}$

**Sijoitus:** Valon kulkuaika:

$$\begin{aligned}
t &= \dfrac{s}{c} \\
&= \dfrac{7{,}30\cdot10^{5}\,\text{m}}{2{,}998\cdot10^{8}\,\text{m/s}} \\
&\approx 2{,}435\cdot10^{-3}\,\text{s}
\end{aligned}$$

Suhteellinen poikkeama:

$$\begin{aligned}
\dfrac{\Delta t}{t} &= \dfrac{6{,}0\cdot10^{-8}\,\text{s}}{2{,}435\cdot10^{-3}\,\text{s}} \\
&\approx 2{,}46\cdot10^{-5} \\
&= 0{,}00246\,\%
\end{aligned}$$

Valon kulkema matka poikkeaman aikana:

$$\begin{aligned}
\Delta s &= c\,\Delta t \\
&= 2{,}998\cdot10^{8}\,\text{m/s} \cdot 6{,}0\cdot10^{-8}\,\text{s} \\
&\approx 18\,\text{m}
\end{aligned}$$

**Mallivastaus b):** Valolta kuluu matkaan noin $2{,}4\,\text{ms}$, ja poikkeama on siitä vain noin $0{,}0025\,\%$ eli noin $25$ miljoonasosaa. CERNin tiedote pyöristää saman tuloksen muotoon ”$20$ miljoonasosaa”. Poikkeama vastaa $18\,\text{m}$:n matkaa, mikä on lähes sata kertaa matkan epävarmuus $20\,\text{cm}$.

Matkan mittaus ei siis voinut selittää tulosta, joten virhettä kannatti etsiä ajan mittauksesta.

**Mallivastaus c):** Tutkijat löysivät mittausjärjestelmästä kaksi mahdollista virhelähdettä: GPS-synkronoinnin oskillaattorin ja valokuituliittimen, joka tuo GPS-signaalin kokeen pääkelloon. Myöhemmin alkuperäinen tulos selittyi viallisella osalla kokeen valokuituun perustuvassa ajoitusjärjestelmässä.

Riippumattomassa ICARUS-kokeessa mitattu neutriinojen kulkuaika sopi valon nopeuteen, ja seuraavaksi neljä Gran Sasson koetta (Borexino, ICARUS, LVD ja OPERA) mittasi kaikki kulkuajan, joka sopii valon nopeuteen.

Virhe oli systemaattinen. Viallinen ajoitusjärjestelmä siirsi jokaisen mittauksen samaan suuntaan, joten tulos pysyi samana, vaikka havaittuja neutriinoja oli yli $15\,000$. Satunnaisvirhe pienenee, kun mittauksia on paljon, mutta systemaattinen virhe ei pienene toistamalla mittausta samalla laitteistolla. Siksi tarvittiin riippumattomia mittauksia eri laitteistoilla.

**Mallivastaus d):** Suhteellisuusteoriaa on testattu lukuisissa kokeissa, eikä poikkeamia ole löytynyt. Kun yksi mittaus on ristiriidassa niiden kaikkien kanssa, todennäköisempää on, että mittauksessa on huomaamaton systemaattinen virhe, kuin että kaikki aiemmat tulokset olisivat vääriä. Arkinen esimerkki: jos lämpömittari näyttää kiehuvan veden lämpötilaksi normaalipaineessa $80\,{}^\circ\text{C}$, epäilemme ensin mittaria emmekä veden kiehumispistettä.

Poikkeava tulos voi kuitenkin olla merkki uudesta fysiikasta, joten sitä ei hylätä vaan se tarkistetaan. Teoria muuttuisi vasta, jos riippumattomat kokeet toistaisivat tuloksen. OPERA toimi oikein, kun se julkaisi tuloksen muiden arvioitavaksi.

**Vastaus:** Suhteellinen poikkeama on $\dfrac{\Delta t}{t} \approx 0{,}0025\,\%$ eli $2{,}5\cdot10^{-5}$ (laskettu arvo $0{,}00246\,\%$), kaksi merkitsevää numeroa, koska poikkeama $60\,\text{ns}$ on annettu kahden numeron tarkkuudella.

**Järkevyys:** Valo kulkee kilometrin noin $3{,}3\,\mu\text{s}$:ssa, joten $730\,\text{km}$:iin kuluu noin $730 \cdot 3{,}3\,\mu\text{s} \approx 2{,}4\,\text{ms}$. Kulkuaika on noin $40\,000$ kertaa niin pitkä kuin poikkeama $60\,\text{ns}$, mikä vastaa suhdetta $2{,}5\cdot10^{-5}$. Siksi ajoituksen tarkkuus piti varmistaa, ennen kuin tulokseen voitiin luottaa.

## fy1-3-L1-10
**Kysytty:** ammeessa olevan veden massan $m$ suuruusluokka.
**Periaate:** Yksi litra vettä painaa noin $1\,\text{kg}$ (tehtävänanto), joten veden massa kilogrammoina on litrojen määrä kertaa $1\,\text{kg/l}$. Suuruusluokan arvioon riittää, että tilavuus on oikeaa kymmenpotenssia.
**Mallivastaus:** Arvio tehdään kaavalla $m = V\cdot1\,\text{kg/l}$.
**Oletukset.** Täyteen ammeeseen mahtuu $V \approx 150\,\textsf{l}$ (arkikokemus: vesiämpäri on noin $10\,\textsf{l}$ ja amme vie noin $15$ ämpärillistä; järkevä väli $100\ldots250\,\textsf{l}$). Tarkistus: MAFY-taulukon mukaan veden tiheys on $998{,}2\,\text{kg/m}^3$ ($20\,{}^\circ\text{C}$), joten litran massa on $0{,}998\,\text{kg}$.
**Muunnos.** Tilavuus pysyy litroina, koska massa on annettu litraa kohti: muunnosta ei tarvita.
**Kaava symbolein.** $m = V\cdot1\,\text{kg/l}$.
**Arvio päässä.** $V \approx 150\,\textsf{l}$ antaa $m \approx 150\,\text{kg}$. Se on noin $10^{2}\,\text{kg}$.
**Tarkempi lasku.** $m = 150\,\textsf{l}\cdot1\,\text{kg/l} = 150\,\text{kg}$, eli $1{,}5\cdot10^{2}\,\text{kg}$. Kerroin $1{,}5$ on alle $3$, joten suuruusluokka on $10^{2}\,\text{kg}$.
**Vastaus:** $10^{2}\,\text{kg}$.
**Järkevyys:** Eri oletuksilla ($V = 100\ldots250\,\textsf{l}$) massa on $100\ldots250\,\text{kg}$ eli aina sama suuruusluokka. Tulos on järkevä: litra vettä painaa noin kilon ja amme vie sata litraa tai enemmän, joten massa on noin sata kiloa, parin aikuisen massa.
