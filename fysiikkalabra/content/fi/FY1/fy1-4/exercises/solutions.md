## fy1-4-L1-01
**Annettu:** suoran kaksi pistettä $(t_1;\ s_1) = (1{,}0\,\text{s};\ 2{,}3\,\text{m})$ ja $(t_2;\ s_2) = (7{,}0\,\text{s};\ 10{,}1\,\text{m})$
**Kysytty:** suoran kulmakerroin $k$ yksikössä $\text{m/s}$
**Periaate:** Suoralla $s$ kasvaa joka kohdassa yhtä paljon aikayksikköä kohti, joten kulmakerroin on sama riippumatta siitä, minkä kahden suoran pisteen väliltä se lasketaan. Pisteet ovat suoralla ja kaukana toisistaan, joten lukemavirhe vaikuttaa tulokseen vähän.
**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_2 - s_1}{t_2 - t_1} \end{aligned}$$
**Muunnokset:** Ei tarvita: matkat ovat metreinä ja ajat sekunteina, joten tulos tulee suoraan yksikössä $\text{m/s}$.
**Sijoitus:** $k = \dfrac{10{,}1\,\text{m} - 2{,}3\,\text{m}}{7{,}0\,\text{s} - 1{,}0\,\text{s}} = \dfrac{7{,}8\,\text{m}}{6{,}0\,\text{s}} = 1{,}3\,\text{m/s}$
**Vastaus:** $1{,}3\,\text{m/s}$, kaksi merkitsevää numeroa, koska erotukset $7{,}8\,\text{m}$ ja $6{,}0\,\text{s}$ ovat kahden numeron tarkkuudella.
**Järkevyys:** Kulmakerroin on positiivinen, koska matka kasvaa ajan mukana. Pisteiden välillä kärry kulkee noin $8\,\text{m}$ noin 6 sekunnissa, eli noin 1,3 metriä sekunnissa, mikä on rauhallisen kävelyn vauhtia.

## fy1-4-L1-02
**Annettu:** suora $h = 0{,}50\,\tfrac{\text{cm}}{\text{min}} \cdot t + 12\,\text{cm}$, eli $k = 0{,}50\,\tfrac{\text{cm}}{\text{min}}$ ja $b = 12\,\text{cm}$; aika $t = 30\,\text{min}$
**Kysytty:** veden korkeus $h$ hetkellä $t = 30\,\text{min}$ senttimetreinä
**Periaate:** Mittauksiin sovitettu suora on altaan täyttymisen lineaarinen malli: kulmakerroin kertoo nousun minuutissa ja vakiotermi korkeuden alussa. Kun aika sijoitetaan suoran yhtälöön, saadaan korkeus.
**Kaava:** $$\begin{aligned} h &= k t + b \end{aligned}$$
**Muunnokset:** Ei tarvita: aika on minuutteina kuten kulmakertoimen yksikössä, ja korkeus tulee senttimetreinä.
**Sijoitus:** $h = 0{,}50\,\tfrac{\text{cm}}{\text{min}} \cdot 30\,\text{min} + 12\,\text{cm} = 15\,\text{cm} + 12\,\text{cm} = 27\,\text{cm}$
**Vastaus:** $27\,\text{cm}$, kaksi merkitsevää numeroa kuten kulmakertoimessa $0{,}50$ ja vakiotermissä $12\,\text{cm}$.
**Järkevyys:** Pinta nousee 30 minuutissa noin $0{,}5\,\tfrac{\text{cm}}{\text{min}} \cdot 30\,\text{min} = 15\,\text{cm}$ alkukorkeudesta $12\,\text{cm}$, joten korkeus on noin $27\,\text{cm}$ eli suurempi kuin alussa, kuten täytettäessä pitääkin.

## fy1-4-L1-03
**Annettu:** suora $h = 0{,}60\,\tfrac{\text{cm}}{\text{vrk}} \cdot t + 4{,}0\,\text{cm}$, eli $k = 0{,}60\,\tfrac{\text{cm}}{\text{vrk}}$ ja $b = 4{,}0\,\text{cm}$; pituus $h = 10\,\text{cm}$
**Kysytty:** aika $t$ vuorokausina
**Periaate:** Suora kertoo pituuden ajan funktiona. Nyt pituus tunnetaan ja aika kysytään, joten suoran yhtälö ratkaistaan ajalle.
**Kaava:** $$\begin{aligned} h &= k t + b \\ k t &= h - b \\ t &= \dfrac{h - b}{k} \end{aligned}$$
**Muunnokset:** Ei tarvita: pituudet ovat senttimetreinä ja kulmakerroin kertoo senttimetrit vuorokaudessa.
**Sijoitus:** $t = \dfrac{10\,\text{cm} - 4{,}0\,\text{cm}}{0{,}60\,\tfrac{\text{cm}}{\text{vrk}}} = \dfrac{6{,}0\,\text{cm}}{0{,}60\,\tfrac{\text{cm}}{\text{vrk}}} = 10\,\text{vrk}$
**Vastaus:** $10\,\text{vrk}$, kaksi merkitsevää numeroa, koska $6{,}0\,\text{cm}$ ja $0{,}60\,\tfrac{\text{cm}}{\text{vrk}}$ ovat kahden numeron tarkkuudella.
**Järkevyys:** Nurmikko kasvaa alun $4{,}0\,\text{cm}$:stä kuuden senttimetrin verran, ja se kestää noin $6 : 0{,}6 = 10$ vuorokautta. Tarkistus: $0{,}60\,\tfrac{\text{cm}}{\text{vrk}} \cdot 10\,\text{vrk} + 4{,}0\,\text{cm} = 10\,\text{cm}$.

## fy1-4-L1-04
**Annettu:** suoran pisteet $(t_1;\ y_1) = (0{,}0\,\text{h};\ 20{,}0\,\text{cm})$ ja $(t_2;\ y_2) = (4{,}0\,\text{h};\ 14{,}0\,\text{cm})$, missä $y$ on kynttilän pituus
**Kysytty:** suoran kulmakerroin $k$ yksikössä $\text{cm/h}$
**Periaate:** Kynttilä lyhenee tasaisesti, joten pituus on ajan lineaarinen funktio. Kulmakerroin on pituuden muutos jaettuna ajan muutoksella, ja se on negatiivinen, kun suure pienenee.
**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta y}{\Delta t} \\ &= \dfrac{y_2 - y_1}{t_2 - t_1} \end{aligned}$$
**Muunnokset:** Ei tarvita: pituudet ovat senttimetreinä ja ajat tunteina.
**Sijoitus:** $k = \dfrac{14{,}0\,\text{cm} - 20{,}0\,\text{cm}}{4{,}0\,\text{h} - 0{,}0\,\text{h}} = \dfrac{-6{,}0\,\text{cm}}{4{,}0\,\text{h}} = -1{,}5\,\tfrac{\text{cm}}{\text{h}}$
**Vastaus:** $-1{,}5\,\text{cm/h}$, kaksi merkitsevää numeroa kuten erotuksissa $-6{,}0\,\text{cm}$ ja $4{,}0\,\text{h}$.
**Järkevyys:** Miinusmerkki kuuluu tulokseen, koska kynttilän pituus pienenee. Kynttilä, jonka pituus on $20\,\text{cm}$, palaisi loppuun noin $20 : 1{,}5 \approx 13$ tunnissa, mikä sopii tavalliselle kynttilälle.

## fy1-4-L1-05
**Annettu:** pinossa $N = 250$ arkkia ja massa $m = 1{,}2\,\text{kg}$; massa esitetään origon kautta kulkevalla suoralla
**Kysytty:** yhden arkin massa, eli kulmakerroin $k$ grammoina arkkia kohti
**Periaate:** Massa on suoraan verrannollinen arkkien lukumäärään, joten suora kulkee origon kautta ja sen yhtälö on $m = kN$. Kulmakerroin kertoo yhden arkin massan.
**Kaava:** $$\begin{aligned} m &= kN \\ k &= \dfrac{m}{N} \end{aligned}$$
**Muunnokset:** $1{,}2\,\text{kg} = 1200\,\text{g}$, koska $1\,\text{kg} = 1000\,\text{g}$.
**Sijoitus:** $k = \dfrac{1200\,\text{g}}{250} = 4{,}8\,\text{g}$
**Vastaus:** $4{,}8\,\text{g}$, kaksi merkitsevää numeroa kuten massassa $1{,}2\,\text{kg}$ (arkkien määrä on tarkka lukumäärä).
**Järkevyys:** Tavallisen A4-arkin massa on noin $5\,\text{g}$, joten tulos on järkevä. Tarkistus: $250 \cdot 4{,}8\,\text{g} = 1200\,\text{g} = 1{,}2\,\text{kg}$.

## fy1-4-L2-01
**Annettu:** suoran pisteet $(t_1;\ s_1) = (2{,}0\,\text{min};\ 0{,}30\,\text{km})$ ja $(t_2;\ s_2) = (10{,}0\,\text{min};\ 1{,}50\,\text{km})$
**Kysytty:** kulmakerroin $k$ yksikössä $\text{m/s}$
**Periaate:** Matka-aikakuvaajan suoran kulmakerroin on matkan muutos jaettuna ajan muutoksella. Se on sama riippumatta siitä, mistä kahdesta suoran pisteestä se lasketaan, ja yksiköt on muunnettava SI-yksiköiksi ennen tuloksen ilmoittamista.
**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_2 - s_1}{t_2 - t_1} \end{aligned}$$
**Muunnokset:** $\Delta s = 1{,}50\,\text{km} - 0{,}30\,\text{km} = 1{,}20\,\text{km} = 1200\,\text{m}$ ja $$\begin{aligned} \Delta t &= 10{,}0\,\text{min} - 2{,}0\,\text{min} \\ &= 8{,}0\,\text{min} \\ &= 480\,\text{s} \end{aligned}$$.
**Sijoitus:** $k = \dfrac{1200\,\text{m}}{480\,\text{s}} = 2{,}5\,\text{m/s}$
**Vastaus:** $2{,}5\,\text{m/s}$, kaksi merkitsevää numeroa, koska aikaväli $8{,}0\,\text{min}$ on annettu kahden numeron tarkkuudella.
**Järkevyys:** Tulos on noin $2{,}5\,\text{m/s} = 2{,}5 \cdot 3{,}6\,\text{km/h} = 9\,\text{km/h}$. Tarkistus kilometreillä ja minuuteilla: $1{,}20\,\text{km} : 8{,}0\,\text{min} = 0{,}15\,\text{km/min} = 9\,\text{km/h}$, mikä on rauhallisen pyöräilyn vauhti.

## fy1-4-L2-02
**Annettu:** mittauspisteet $(t;\ s)$: $(1{,}0\,\text{s};\ 1{,}3\,\text{m})$, $(2{,}0\,\text{s};\ 2{,}0\,\text{m})$, $(3{,}0\,\text{s};\ 3{,}1\,\text{m})$, $(4{,}0\,\text{s};\ 3{,}6\,\text{m})$, $(5{,}0\,\text{s};\ 4{,}6\,\text{m})$ ja $(6{,}0\,\text{s};\ 5{,}2\,\text{m})$; kysytty hetki $t = 8{,}0\,\text{s}$
**Kysytty:** kärryn kulkema matka $s$ hetkellä $8{,}0\,\text{s}$ metreinä
**Periaate:** Kärry liikkuu tasaisesti, joten matka kasvaa ajan mukana lineaarisesti ja pisteisiin sovitetaan suora $s = kt + b$. Pisteet poikkeavat suorasta satunnaisesti, joten suora piirretään pisteiden joukon keskeltä niin, että sen molemmille puolille jää suunnilleen yhtä monta pistettä. Suoran ei tarvitse osua mittauspisteisiin. Ennusteessa oletetaan, että liike jatkuu samanlaisena myös mittausalueen jälkeen.
**Kuvaajan lukeminen:** Piirretty suora kulkee pisteiden keskeltä: pisteitä jää sen molemmille puolille, ja suora kulkee pisteiden lähellä muttei välttämättä minkään kautta. Luetaan suoralta kaksi kaukana toisistaan olevaa pistettä, $(1{,}0\,\text{s};\ 1{,}3\,\text{m})$ ja $(6{,}0\,\text{s};\ 5{,}3\,\text{m})$, ja jatketaan suoraa hetkeen $8{,}0\,\text{s}$.
**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_2 - s_1}{t_2 - t_1} \\ s - s_1 &= k\,(t - t_1) \\ s &= s_1 + k\,(t - t_1) \end{aligned}$$
**Muunnokset:** Ei tarvita: ajat ovat sekunteina ja matkat metreinä.
**Sijoitus:** $k = \dfrac{5{,}3\,\text{m} - 1{,}3\,\text{m}}{6{,}0\,\text{s} - 1{,}0\,\text{s}} = 0{,}80\,\tfrac{\text{m}}{\text{s}}$, joten $s = 1{,}3\,\text{m} + 0{,}80\,\tfrac{\text{m}}{\text{s}} \cdot (8{,}0\,\text{s} - 1{,}0\,\text{s}) = 6{,}9\,\text{m}$
**Vastaus:** $s \approx 6{,}9\,\text{m}$, kaksi merkitsevää numeroa, koska suoralta luetut arvot ovat kahden numeron tarkkuudella. Silmämääräinen sovitus vaihtelee, joten vastaus $6{,}5\ldots7{,}3\,\text{m}$ hyväksytään.
**Järkevyys:** Kärry kulkee noin $0{,}8\,\text{m}$ joka sekunti, joten hetkestä $6{,}0\,\text{s}$ ($5{,}3\,\text{m}$) se etenee kahdessa sekunnissa vielä noin $1{,}6\,\text{m}$: $5{,}3\,\text{m} + 1{,}6\,\text{m} \approx 6{,}9\,\text{m}$. Mittausalueen ulkopuolinen ennuste on epävarmempi kuin mittausalueen sisältä luettu arvo.

## fy1-4-L2-03
**Annettu:** suoran pisteet $(V_1;\ m_1) = (3{,}0\,\textsf{l};\ 3{,}9\,\text{kg})$ ja $(V_2;\ m_2) = (9{,}0\,\textsf{l};\ 9{,}9\,\text{kg})$, missä $m$ on kanisterin ja veden yhteismassa
**Kysytty:** tyhjän kanisterin massa eli vakiotermi $b$ kilogrammoina
**Periaate:** Yhteismassa on $m = kV + b$: vesi lisää massaa kulmakertoimen verran litraa kohti, ja kun $V = 0$, jäljelle jää vain tyhjän kanisterin massa. Se on suoran ja $m$-akselin leikkauskohta, vakiotermi $b$.
**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta m}{\Delta V} \\ &= \dfrac{m_2 - m_1}{V_2 - V_1} \\ m_1 &= kV_1 + b \\ b &= m_1 - kV_1 \end{aligned}$$
**Muunnokset:** Ei tarvita: massat ovat kilogrammoina ja tilavuudet litroina, joten $k$ tulee yksikössä $\text{kg/l}$.
**Sijoitus:** $k = \dfrac{9{,}9\,\text{kg} - 3{,}9\,\text{kg}}{9{,}0\,\textsf{l} - 3{,}0\,\textsf{l}} = 1{,}0\,\tfrac{\text{kg}}{\textsf{l}}$ ja $b = 3{,}9\,\text{kg} - 1{,}0\,\tfrac{\text{kg}}{\textsf{l}} \cdot 3{,}0\,\textsf{l} = 0{,}9\,\text{kg}$
**Vastaus:** $0{,}9\,\text{kg}$, yksi desimaali kuten annetuissa massoissa $3{,}9\,\text{kg}$ ja $9{,}9\,\text{kg}$.
**Järkevyys:** Kulmakerroin $1{,}0\,\text{kg/l}$ on veden tiheys, joten tulos on uskottava. Tyhjän muovikanisterin massa on noin $1\,\text{kg}$, joten $0{,}9\,\text{kg}$ on järkevä.

## fy1-4-L2-04
**Annettu:** alkumaksu $b = 4{,}0\,\text{€}$ ja kilometrihinta $k = 2{,}5\,\tfrac{\text{€}}{\text{km}}$; matkat $x_1 = 5{,}0\,\text{km}$ ja $x_2 = 10\,\text{km}$
**Kysytty:** hintojen suhde $r = \dfrac{y(x_2)}{y(x_1)}$
**Periaate:** Hinta on matkan lineaarinen funktio $y = kx + b$. Koska vakiotermi $b$ ei ole nolla, hinta ei ole suoraan verrannollinen matkaan: kaksinkertainen matka ei maksa kaksinkertaista hintaa.
**Kaava:** $$\begin{aligned} y &= kx + b \\ r &= \dfrac{y_2}{y_1} \\ &= \dfrac{kx_2 + b}{kx_1 + b} \end{aligned}$$
**Muunnokset:** Ei tarvita: matkat ovat kilometreinä ja hinnat euroina.
**Sijoitus:** $r = \dfrac{2{,}5\,\tfrac{\text{€}}{\text{km}} \cdot 10\,\text{km} + 4{,}0\,\text{€}}{2{,}5\,\tfrac{\text{€}}{\text{km}} \cdot 5{,}0\,\text{km} + 4{,}0\,\text{€}} = \dfrac{29{,}0\,\text{€}}{16{,}5\,\text{€}} = 1{,}76$
**Vastaus:** $1{,}8$ kertaa, kaksi merkitsevää numeroa kuten kilometrihinnassa $2{,}5\,\tfrac{\text{€}}{\text{km}}$.
**Järkevyys:** Suhde on pienempi kuin 2, koska alkumaksu $4{,}0\,\text{€}$ maksetaan lyhyestäkin matkasta. Jos hinta olisi suoraan verrannollinen matkaan ($b = 0$), suhde olisi tasan 2.

## fy1-4-L3-01
**Annettu:** suora $s = 0{,}85\,\tfrac{\text{m}}{\text{s}} \cdot t + 0{,}40\,\text{m}$, eli $k = 0{,}85\,\tfrac{\text{m}}{\text{s}}$ ja $b = 0{,}40\,\text{m}$; kärry on radan alussa, kun $s = 0$
**Kysytty:** sekuntikellon lukema $t$, kun $s = 0$
**Periaate:** Vakiotermi $b = 0{,}40\,\text{m}$ on paikka hetkellä $t = 0$ eli silloin, kun sekuntikello käynnistettiin: kärry oli jo $0{,}40\,\text{m}$ radan alusta. Radan alussa kärry oli siis ennen kellon käynnistämistä, ja suoran jatke taaksepäin antaa negatiivisen kellon lukeman.
**Kaava:** $$\begin{aligned} s &= kt + b \\ kt &= s - b \\ t &= \dfrac{s - b}{k} \end{aligned}$$
**Muunnokset:** Ei tarvita: paikka on metreinä ja kulmakerroin kertoo metrit sekunnissa.
**Sijoitus:** $t = \dfrac{0 - 0{,}40\,\text{m}}{0{,}85\,\tfrac{\text{m}}{\text{s}}} = -0{,}4706\,\text{s}$
**Vastaus:** $-0{,}47\,\text{s}$, kaksi merkitsevää numeroa kuten kulmakertoimessa $0{,}85\,\tfrac{\text{m}}{\text{s}}$ ja vakiotermissä $0{,}40\,\text{m}$. Miinusmerkki tarkoittaa, että kärry oli radan alussa $0{,}47\,\text{s}$ ennen kellon käynnistystä. Tuloksessa oletetaan, että kärry liikkui samalla nopeudella jo ennen kellon käynnistämistä, koska suoraa jatketaan mittausalueen ulkopuolelle ($t < 0$).
**Järkevyys:** Tarkistus: kärry ehti 0,47 sekunnissa vauhdilla $0{,}85\,\text{m/s}$ noin $0{,}85\,\tfrac{\text{m}}{\text{s}} \cdot 0{,}47\,\text{s} = 0{,}40\,\text{m}$, mikä on vakiotermin suuruinen. Tulos on sama kuin tilanteessa, jossa kello olisi käynnistetty $0{,}47\,\text{s}$ aiemmin ja vakiotermi olisi nolla.

## fy1-4-L3-02
**Annettu:** kahvin lämpötila $T$: $90\,{}^\circ\text{C}$ ($0\,\text{min}$), $72\,{}^\circ\text{C}$ ($10\,\text{min}$), $60\,{}^\circ\text{C}$ ($20\,\text{min}$) ja $51\,{}^\circ\text{C}$ ($30\,\text{min}$)
**Kysytty:** kulmakertoimien itseisarvojen suhde $\dfrac{|k_1|}{|k_3|}$ ensimmäisellä ja viimeisellä kymmenen minuutin välillä sekä perustelu, miksi yksi suora ei sovi
**Periaate:** Jos mittauspisteet noudattaisivat suoraa, kulmakerroin olisi sama jokaisella aikavälillä. Lasketaan kulmakerroin ensimmäiseltä ja viimeiseltä väliltä ja verrataan niitä.
**Kaava:** $$\begin{aligned} k_1 &= \dfrac{\Delta T_1}{\Delta t_1} \\ k_3 &= \dfrac{\Delta T_3}{\Delta t_3} \\ \text{suhde} &= \dfrac{|k_1|}{|k_3|} \end{aligned}$$
**Muunnokset:** Ei tarvita: lämpötilojen erotus on sama celsiusasteina ja kelvineinä, ja aika on minuutteina.
**Sijoitus:** $k_1 = \dfrac{72\,{}^\circ\text{C} - 90\,{}^\circ\text{C}}{10\,\text{min}} = -1{,}8\,\tfrac{{}^\circ\text{C}}{\text{min}}$ ja $k_3 = \dfrac{51\,{}^\circ\text{C} - 60\,{}^\circ\text{C}}{10\,\text{min}} = -0{,}90\,\tfrac{{}^\circ\text{C}}{\text{min}}$, joten $\dfrac{|k_1|}{|k_3|} = \dfrac{1{,}8}{0{,}90} = 2{,}0$
**Vastaus:** noin $2$ kertaa (laskimella $2{,}0$). Viimeisen välin lämpötilaero $51\,{}^\circ\text{C} - 60\,{}^\circ\text{C} = -9\,{}^\circ\text{C}$ on vain yhden merkitsevän numeron tarkkuudella. Yksi suora ei sovi, koska kulmakerroin ei ole vakio: kahvi jäähtyy ensin kaksi kertaa niin nopeasti kuin lopussa, ja väliltä 10–$20\,\text{min}$ saadaan vielä kolmas arvo $-1{,}2\,\tfrac{{}^\circ\text{C}}{\text{min}}$. Pisteet eivät asetu suoralle.
**Järkevyys:** Kulmakertoimet ovat negatiivisia, koska kahvi jäähtyy. Jäähtyminen hidastuu, koska kahvi lähestyy huoneen lämpötilaa ja lämpötilaero ympäristöön pienenee, mikä sopii kokemukseen kuuman juoman jäähtymisestä.

## fy1-4-L3-03
**Annettu:** suora $y = 2{,}0\,x$; $y$-arvon lukemavirhe on enintään $\Delta y_\text{luku} = 0{,}1$, joten kahden lukeman erotuksen $\Delta y$ virhe on pahimmassa tapauksessa $2\,\Delta y_\text{luku} = 2 \cdot 0{,}1 = 0{,}2$; lähekkäin $\Delta x_1 = 4{,}5 - 4{,}0 = 0{,}5$, kaukana $\Delta x_2 = 9{,}0 - 1{,}0 = 8{,}0$
**Kysytty:** kuinka monta kertaa niin suuri lähekkäisistä pisteistä lasketun kulmakertoimen suhteellinen epävarmuus on kuin kaukana toisistaan olevista pisteistä lasketun
**Periaate:** Kulmakerroin on $k = \Delta y : \Delta x$. Kun $x$-arvot tunnetaan tarkasti, kulmakertoimen suhteellinen epävarmuus on yhtä suuri kuin erotuksen $\Delta y$ suhteellinen epävarmuus. Suoralla $\Delta y = k\,\Delta x$, joten erotus kasvaa pisteiden välimatkan $\Delta x$ mukana, mutta lukemavirhe pysyy samana. Merkinnät $\Delta y$ ja $\Delta x$ ovat kahden pisteen erotuksia, kun taas $\Delta k$ ja $\Delta y_\text{luku}$ ovat epävarmuuksia.
**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta y}{\Delta x} \\ \Delta y &= k\,\Delta x \\ \dfrac{\Delta k}{k} &= \dfrac{2\,\Delta y_\text{luku}}{\Delta y} \\ &= \dfrac{2\,\Delta y_\text{luku}}{k\,\Delta x} \\ \dfrac{(\Delta k : k)_\text{lähellä}}{(\Delta k : k)_\text{kaukana}} &= \dfrac{\Delta x_2}{\Delta x_1} \end{aligned}$$
**Muunnokset:** Ei tarvita: suhde on yksikötön.
**Sijoitus:** Lähellä $\Delta y = 2{,}0 \cdot 0{,}5 = 1{,}0$ ja $\dfrac{\Delta k}{k} = \dfrac{0{,}2}{1{,}0} = 0{,}20$. Kaukana $\Delta y = 2{,}0 \cdot 8{,}0 = 16$ ja $\dfrac{\Delta k}{k} = \dfrac{0{,}2}{16} = 0{,}0125$. Suhde on $\dfrac{0{,}20}{0{,}0125} = \dfrac{8{,}0}{0{,}5} = 16$.
**Vastaus:** $16$ kertaa. Lukemavirhe supistuu pois suhteesta, joten luku määräytyy pelkästä $\Delta x$:n suhteesta $8{,}0 : 0{,}5 = 16$, joka on tarkka; kaksi merkitsevää numeroa riittää. Kaukana toisistaan olevat pisteet ovat parempi valinta, koska erotus $\Delta y$ on suuri verrattuna lukemavirheeseen.
**Järkevyys:** Lähekkäisten pisteiden epävarmuus $20\,\%$ on liian suuri, mutta kaukana toisistaan olevien pisteiden epävarmuus on vain noin $1{,}3\,\%$. Suhde 16 on sama kuin $\Delta x$:n suhde $8{,}0 : 0{,}5$, kuten kaavasta seuraa.

## fy1-4-L1-06
**Kysytty:** miten hajallaan oleviin mittauspisteisiin sovitetaan suora.
**Periaate:** Mittauspisteet eivät yleensä sijaitse täsmälleen samalla suoralla mittausepävarmuuden vuoksi. Jokainen piste kertoo suoran paikasta, mutta jokaisessa on satunnaisvirhettä, joten suora valitaan niin, että se on lähellä kaikkia pisteitä ja pisteitä jää suunnilleen yhtä monta sen ylä- ja alapuolelle. Sovitettu suora on malli, ei pisteiden yhdistelmä.
**Mallivastaus:** Suora kulkee pisteiden joukon keskeltä, ja pisteitä jää sen molemmille puolille. Sen ei tarvitse kulkea yhdenkään mittauspisteen kautta. Suoraa ei sidota kahteen päätepisteeseen eikä pisteitä yhdistetä murtoviivaksi, koska silloin hajonta tulkittaisiin ilmiön ominaisuudeksi. Pisteen saa jättää huomiotta vain, jos siinä on todettu karkea virhe ja syy kirjataan.

## fy1-4-L1-07
**Kysytty:** mitä saman metallin kappaleiden massa-tilavuuskuvaajan suoran kulmakerroin $7{,}9$ kertoo.
**Periaate:** Kulmakerroin on $k = \Delta y : \Delta x$, joten sen yksikkö on $y$:n yksikkö jaettuna $x$:n yksiköllä. Tässä $y$ on massa grammoina ja $x$ tilavuus kuutiosenttimetreinä, joten yksikkö on $\text{g/cm}^3$. Suora kulkee origon kautta, joten vakiotermi on $b = 0$ ja massa on suoraan verrannollinen tilavuuteen.
**Mallivastaus:** Kulmakerroin on $7{,}9\,\text{g/cm}^3$. Jokaista lisättyä kuutiosenttimetriä kohti massa kasvaa $7{,}9$ grammaa, eli kulmakerroin on tämän metallin tiheys. Kulmakerroin on tiheys vain, koska kaikki kappaleet ovat samaa ainetta; eri aineista tehtyihin kappaleisiin ei sovitettaisi yhtä suoraa.

Se ei ole massa tilavuudella nolla (se olisi vakiotermi), eikä se ole yksikötön luku eikä käänteinen $\text{cm}^3/\text{g}$.

## fy1-4-L1-08
**Annettu:** suoran piste $(m_1;\ l_1) = (3{,}0\,\text{kg};\ 7{,}0\,\text{cm})$ ja kulmakerroin $k = 1{,}5\,\tfrac{\text{cm}}{\text{kg}}$
**Kysytty:** jousen pituus ilman kuormaa eli vakiotermi $b$ senttimetreinä
**Periaate:** Jousen pituus on kuorman lineaarinen funktio $l = km + b$. Ilman kuormaa $m = 0$, joten jousen pituus on suoran ja pystyakselin leikkauskohta eli vakiotermi $b$. Se lasketaan yhdestä suoran pisteestä ja kulmakertoimesta.
**Kaava:** $$\begin{aligned} l &= km + b \\ l_1 &= km_1 + b \\ b &= l_1 - km_1 \end{aligned}$$
**Muunnokset:** Ei tarvita: pituudet ovat senttimetreinä ja massat kilogrammoina kuten kulmakertoimen yksikössä.
**Sijoitus:** $b = 7{,}0\,\text{cm} - 1{,}5\,\tfrac{\text{cm}}{\text{kg}} \cdot 3{,}0\,\text{kg} = 7{,}0\,\text{cm} - 4{,}5\,\text{cm} = 2{,}5\,\text{cm}$
**Vastaus:** $2{,}5\,\text{cm}$, kaksi merkitsevää numeroa kuten annetuissa arvoissa $7{,}0\,\text{cm}$ ja $1{,}5\,\tfrac{\text{cm}}{\text{kg}}$.
**Järkevyys:** Kuorma $3{,}0\,\text{kg}$ venyttää jousta noin $4{,}5\,\text{cm}$, joten kuormaton jousi on tämän verran lyhyempi kuin $7{,}0\,\text{cm}$. Tulos on positiivinen ja pienempi kuin kuormitettu pituus, kuten pitää.

## fy1-4-L2-05
**Annettu:** taulukon mittauspisteet $(m;\ x)$: $(50{,}0\,\text{g};\ 4{,}1\,\text{mm})$, $(100{,}0\,\text{g};\ 8{,}3\,\text{mm})$, $(150{,}0\,\text{g};\ 11{,}8\,\text{mm})$, $(200{,}0\,\text{g};\ 16{,}5\,\text{mm})$, $(250{,}0\,\text{g};\ 20{,}2\,\text{mm})$ ja $(300{,}0\,\text{g};\ 23{,}9\,\text{mm})$
**Kysytty:** sovitetun suoran kulmakerroin $k$ yksikössä $\text{mm/g}$
**Periaate:** Jousen venymä kasvaa tasaisesti kuorman mukana, kun jousta ei venytetä liikaa, joten pisteisiin sopii lineaarinen malli $x = km + b$. Kulmakerroin kertoo venymän lisäyksen yhtä lisägrammaa kohti. Suora piirretään pisteiden joukon keskeltä, ja kulmakerroin lasketaan suoran pisteistä, ei mittauspisteistä.
**Kuvaajan lukeminen:** Pisteet asettuvat nousevalle suoralle, jonka molemmille puolille jää pisteitä. Sovitettu suora kulkee likimain pisteiden $(0\,\text{g};\ 0{,}2\,\text{mm})$ ja $(300\,\text{g};\ 24{,}1\,\text{mm})$ kautta. Ne luetaan suoralta ja valitaan kaukana toisistaan.
**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta x}{\Delta m} \\ &= \dfrac{x_2 - x_1}{m_2 - m_1} \end{aligned}$$
**Muunnokset:** Ei tarvita: venymä on millimetreinä ja massa grammoina kuten kysytyssä yksikössä.
**Sijoitus:** $k = \dfrac{24{,}1\,\text{mm} - 0{,}2\,\text{mm}}{300\,\text{g} - 0\,\text{g}} = \dfrac{23{,}9\,\text{mm}}{300\,\text{g}} = 0{,}0797\,\tfrac{\text{mm}}{\text{g}}$
**Vastaus:** $0{,}080\,\text{mm/g}$, kaksi merkitsevää numeroa, koska suora sovitetaan silmämääräisesti ja kulmakerroin saadaan siksi vain kahden numeron tarkkuudella. Silmämääräinen sovitus vaihtelee, joten noin $0{,}076\text{–}0{,}084\,\text{mm/g}$ on hyvä vastaus.
**Järkevyys:** Kuorma $100\,\text{g}$ venyttää jousta noin $0{,}080\,\tfrac{\text{mm}}{\text{g}} \cdot 100\,\text{g} = 8\,\text{mm}$, mikä vastaa taulukon toista riviä. Suora kulkee lähes origon kautta, kuten pitääkin, koska kuormaton jousi ei veny.

## fy1-4-L2-06
**Annettu:** taulukon mittauspisteet $(t;\ x)$: $(0{,}0\,\text{s};\ 0{,}82\,\text{m})$, $(1{,}0\,\text{s};\ 1{,}31\,\text{m})$, $(2{,}0\,\text{s};\ 1{,}68\,\text{m})$, $(3{,}0\,\text{s};\ 2{,}22\,\text{m})$, $(4{,}0\,\text{s};\ 2{,}57\,\text{m})$ ja $(5{,}0\,\text{s};\ 3{,}09\,\text{m})$
**Kysytty:** sovitetun suoran vakiotermi $b$ metreinä sekä selitys, miksi suora ei kulje origon kautta
**Periaate:** Kärry liikkuu tasaisesti, joten paikka on ajan lineaarinen funktio $x = vt + b$. Vakiotermi on paikka hetkellä $t = 0$ eli suoran ja paikka-akselin leikkauskohta. Se luetaan sovitetulta suoralta eikä mittauspisteestä, koska pisteissä on hajontaa.
**Kuvaajan lukeminen:** Pisteet asettuvat nousevalle suoralle, joka alkaa pystyakselilta selvästi nollan yläpuolelta. Sovitettu suora kulkee likimain pisteiden $(0{,}0\,\text{s};\ 0{,}83\,\text{m})$ ja $(5{,}0\,\text{s};\ 3{,}07\,\text{m})$ kautta, joten leikkauskohta on $0{,}83\,\text{m}$. Pisteiden $(0{,}0\,\text{s};\ 0{,}83\,\text{m})$ ja $(5{,}0\,\text{s};\ 3{,}07\,\text{m})$ avulla saadaan myös kulmakerroin, eli kärryn nopeus.
**Kaava:** $$\begin{aligned} v &= \dfrac{\Delta x}{\Delta t} \\ &= \dfrac{x_2 - x_1}{t_2 - t_1} \\ x_1 &= vt_1 + b \\ b &= x_1 - vt_1 \end{aligned}$$
**Muunnokset:** Ei tarvita: ajat ovat sekunteina ja paikat metreinä.
**Sijoitus:** $v = \dfrac{3{,}07\,\text{m} - 0{,}83\,\text{m}}{5{,}0\,\text{s} - 0{,}0\,\text{s}} = 0{,}448\,\tfrac{\text{m}}{\text{s}}$ ja $b = 0{,}83\,\text{m} - 0{,}448\,\tfrac{\text{m}}{\text{s}} \cdot 0{,}0\,\text{s} = 0{,}83\,\text{m}$
**Vastaus:** $0{,}83\,\text{m}$, kaksi desimaalia kuten paikoissa. Silmämääräinen sovitus vaihtelee, joten noin $0{,}75\text{–}0{,}91\,\text{m}$ on hyvä vastaus. Suora ei kulje origon kautta, koska kärry oli kellon käynnistyessä jo $0{,}83\,\text{m}$:n päässä radan merkistä, josta paikka mitataan. Vakiotermi on siis kärryn paikka kellon käynnistyshetkellä, eikä origon kautta kulkeva suora sopisi tähän mittaukseen.
**Järkevyys:** Nopeus $0{,}45\,\text{m/s}$ vie kärryn viidessä sekunnissa noin $2{,}2\,\text{m}$ eteenpäin: $0{,}83\,\text{m} + 2{,}2\,\text{m} \approx 3{,}0\,\text{m}$, mikä vastaa viimeistä mittausta. Vakiotermi on positiivinen, koska kärry oli jo merkin edellä.

## fy1-4-L2-07
**Annettu:** taulukon tilavuudet $V = 10{,}0\text{–}50{,}0\,\text{cm}^3$ sekä massat $m_\text{A}$: $27{,}4$, $53{,}8$, $82{,}1$, $108{,}9$ ja $135{,}2\,\text{g}$ ja $m_\text{B}$: $78{,}6$, $156{,}8$, $237{,}1$, $313{,}5$ ja $392{,}0\,\text{g}$
**Kysytty:** suhde $\dfrac{k_\text{B}}{k_\text{A}}$, kulmakertoimen merkitys tässä kuvaajassa ja se, kumpi aine on tiheämpi
**Periaate:** Kumpikin metalli on tasalaatuista, joten massa on tilavuuden lineaarinen funktio $m = kV$. Kulmakerroin $k = \Delta m : \Delta V$ on massa tilavuusyksikköä kohti eli tässä kuvaajassa aineen tiheys. Kummallekin aineelle sovitetaan oma suora samaan koordinaatistoon, ja jyrkempi suora kuuluu tiheämmälle aineelle.
**Kuvaajan lukeminen:** Molemmat pistejoukot nousevat suorina origon läheltä, mutta B:n pisteet ovat kaikilla tilavuuksilla paljon korkeammalla kuin A:n. Sovitetut suorat kulkevat likimain pisteiden $(0\,\text{cm}^3;\ 0{,}3\,\text{g})$ ja $(50\,\text{cm}^3;\ 135{,}6\,\text{g})$ (A) sekä $(0\,\text{cm}^3;\ 0{,}5\,\text{g})$ ja $(50\,\text{cm}^3;\ 392{,}3\,\text{g})$ (B) kautta.
**Kaava:** $$\begin{aligned} k_\text{A} &= \dfrac{\Delta m_\text{A}}{\Delta V} \\ k_\text{B} &= \dfrac{\Delta m_\text{B}}{\Delta V} \\ \text{suhde} &= \dfrac{k_\text{B}}{k_\text{A}} \end{aligned}$$
**Muunnokset:** Ei tarvita: suhde on yksikötön, ja kummankin suoran kulmakerroin saadaan yksikössä $\text{g/cm}^3$.
**Sijoitus:** $k_\text{A} = \dfrac{135{,}6\,\text{g} - 0{,}3\,\text{g}}{50\,\text{cm}^3} = 2{,}71\,\tfrac{\text{g}}{\text{cm}^3}$ ja $k_\text{B} = \dfrac{392{,}3\,\text{g} - 0{,}5\,\text{g}}{50\,\text{cm}^3} = 7{,}84\,\tfrac{\text{g}}{\text{cm}^3}$, joten $\dfrac{k_\text{B}}{k_\text{A}} = \dfrac{7{,}84}{2{,}71} = 2{,}89$
**Vastaus:** $2{,}9$ kertaa, kaksi merkitsevää numeroa, koska suorat sovitetaan silmämääräisesti ja kulmakertoimet $2{,}7\,\text{g/cm}^3$ ja $7{,}8\,\text{g/cm}^3$ ovat luotettavia vain kahden numeron tarkkuudella, vaikka massat on annettu kolmella numerolla. Kulmakerroin tarkoittaa tässä aineen tiheyttä (massa yhtä kuutiosenttimetriä kohti), ja B on tiheämpi, koska sen kulmakerroin on suurempi.
**Järkevyys:** Kulmakertoimet $2{,}7\,\text{g/cm}^3$ ja $7{,}8\,\text{g/cm}^3$ ovat lähellä alumiinin ja raudan tiheyksiä, joten aineet voisivat olla alumiini ja rauta. Samalla $50\,\text{cm}^3$:n tilavuudella B:n massa on karkeasti kolminkertainen A:n massaan verrattuna, mikä vastaa suhdetta.

## fy1-4-L3-04
**Annettu:** taulukon mittauspisteet $(m;\ x)$ välillä $100\text{–}700\,\text{g}$; venymät $8{,}1$, $16{,}3$, $24{,}2$, $32{,}5$, $40{,}1$, $51{,}8$ ja $68{,}9\,\text{mm}$
**Kysytty:** kuormien väli, jolla lineaarinen malli pätee, sen suoran kulmakerroin $k$ yksikössä $\text{mm/g}$ ja perustelu, miksi malli ei päde koko alueella
**Periaate:** Lineaarinen malli sopii sille kuormien alueelle, jolla pisteet asettuvat suoralle. Sovitetaan suora pisteisiin, jotka ovat suoralla, ja tarkistetaan, mihin kohtaan muut pisteet eivät enää sovi. Kun kuorma on $100\text{–}500\,\text{g}$, venymä kasvaa tasaisesti, mutta suuremmilla kuormilla jousi venyy enemmän kuin suora ennustaa.
**Kuvaajan lukeminen:** Viisi ensimmäistä pistettä asettuvat suoralle, jonka molemmille puolille jää pisteitä. Sovitettu suora kulkee likimain pisteiden $(0\,\text{g};\ 0{,}2\,\text{mm})$ ja $(500\,\text{g};\ 40{,}3\,\text{mm})$ kautta. Pisteet $600\,\text{g}$ ja $700\,\text{g}$ ovat suoran yläpuolella, ja ero kasvaa: suora antaisi $48{,}3\,\text{mm}$ ja $56{,}3\,\text{mm}$, mutta mitattu on $51{,}8\,\text{mm}$ ja $68{,}9\,\text{mm}$.

Poikkeama on $3{,}5\,\text{mm}$ ja $12{,}6\,\text{mm}$, kun alueen sisällä poikkeama on enintään $0{,}3\,\text{mm}$.
**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta x}{\Delta m} \\ &= \dfrac{x_2 - x_1}{m_2 - m_1} \end{aligned}$$
**Muunnokset:** Ei tarvita: venymä on millimetreinä ja massa grammoina.
**Sijoitus:** $k = \dfrac{40{,}3\,\text{mm} - 0{,}2\,\text{mm}}{500\,\text{g} - 0\,\text{g}} = \dfrac{40{,}1\,\text{mm}}{500\,\text{g}} = 0{,}0802\,\tfrac{\text{mm}}{\text{g}}$
**Vastaus:** $0{,}080\,\text{mm/g}$, kaksi merkitsevää numeroa, koska suora sovitetaan silmämääräisesti. Mittausten mukaan lineaarinen malli pätee välillä $100\text{–}500\,\text{g}$, ja ekstrapoloiden sen voi olettaa pätevän myös pienemmille kuormille aina kuormattomaan jouseen asti, koska suora kulkee likimain origon kautta ja kuormaton jousi ei veny.

Kuormilla $600\,\text{g}$ ja $700\,\text{g}$ pisteet poikkeavat suorasta selvästi enemmän kuin mittaushajonta selittää: jousen lineaarinen alue ylittyy, eikä venymä ole enää suoraan verrannollinen kuormaan. Jos kuormaa lisätään vielä, jousi voi venyä pysyvästi. Suoraa ei saa jatkaa tälle kuormien alueelle.
**Järkevyys:** Alkuosan kulmakerroin $0{,}080\,\text{mm/g}$ sopii pienellä kuormalla mitattuun venymään (noin $8\,\text{mm}$ kuormalla $100\,\text{g}$). Jos suora sovitettaisiin kaikkiin seitsemään pisteeseen, kulmakerroin kasvaisi ja suora kuvaisi väliä $100\text{–}500\,\text{g}$ huonommin.

## fy1-4-L3-05
**Annettu:** taulukon mittauspisteet $(t;\ s)$: $(1{,}0\,\text{s};\ 0{,}75\,\text{m})$, $(2{,}0\,\text{s};\ 1{,}40\,\text{m})$, $(3{,}0\,\text{s};\ 1{,}80\,\text{m})$, $(4{,}0\,\text{s};\ 2{,}30\,\text{m})$, $(5{,}0\,\text{s};\ 2{,}60\,\text{m})$ ja $(6{,}0\,\text{s};\ 3{,}50\,\text{m})$; jyrkempi suora kulkee pisteiden $(1{,}0\,\text{s};\ 0{,}55\,\text{m})$ ja $(6{,}0\,\text{s};\ 3{,}45\,\text{m})$ kautta, loivempi pisteiden $(1{,}0\,\text{s};\ 0{,}95\,\text{m})$ ja $(6{,}0\,\text{s};\ 3{,}05\,\text{m})$ kautta
**Kysytty:** kulmakertoimen epävarmuus prosentteina kulmakertoimesta sekä vertailu omasta sovitetusta suorasta luettuun kulmakertoimeen
**Periaate:** Jyrkempi ja loivempi suora kulkevat pisteiden kaistan läpi niin, että mittauspisteitä jää kummallekin puolelle. Jyrkempi suora vedetään sarjan alussa kaistan alareunasta sarjan lopussa kaistan yläreunaan, loivempi sarjan alussa yläreunasta sarjan lopussa alareunaan. Niiden ei tarvitse kulkea mittauspisteiden kautta. Ne rajaavat kulmakertoimelle arvioidun vaihteluvälin. Kulmakertoimen arvo on välin keskikohta ja epävarmuus puolet välin leveydestä, koska väli ulottuu epävarmuuden verran molemmille puolille keskikohdasta. Arvio on yksinkertainen eikä takaa, että todellinen arvo on välillä.
**Kuvaajan lukeminen:** Piirretyt pisteet asettuvat likimain nousevalle suoralle. Jyrkempi suora nousee hetkien $1{,}0\,\text{s}$ ja $6{,}0\,\text{s}$ välillä $3{,}45\,\text{m} - 0{,}55\,\text{m} = 2{,}90\,\text{m}$ ja loivempi samalla välillä $3{,}05\,\text{m} - 0{,}95\,\text{m} = 2{,}10\,\text{m}$. Pisteiden joukon keskeltä silmämääräisesti piirretystä suorasta luettu kulmakerroin on noin $0{,}5\,\tfrac{\text{m}}{\text{s}}$.

Kuvassa ovat mittauspisteet ja kolme suoraa, joihin voit verrata omaa piirrostasi.

<svg data-fig="fy1-4/three-lines"></svg>

**Kaava:** $$\begin{aligned} k_\text{max} &= \dfrac{\Delta s_\text{max}}{\Delta t} \\ k_\text{min} &= \dfrac{\Delta s_\text{min}}{\Delta t} \\ k &= \dfrac{k_\text{max} + k_\text{min}}{2} \\ \Delta k &= \dfrac{k_\text{max} - k_\text{min}}{2} \\ \varepsilon_k &= \dfrac{\Delta k}{k} \cdot 100\,\% \end{aligned}$$
**Muunnokset:** Ei tarvita: kulmakertoimet saadaan yksikössä $\text{m/s}$, ja prosenttiosuus on yksikötön suhde kerrottuna luvulla $100$.
**Sijoitus:** $k_\text{max} = \dfrac{2{,}90\,\text{m}}{5{,}0\,\text{s}} = 0{,}58\,\tfrac{\text{m}}{\text{s}}$ ja $k_\text{min} = \dfrac{2{,}10\,\text{m}}{5{,}0\,\text{s}} = 0{,}42\,\tfrac{\text{m}}{\text{s}}$. Keskiarvo $k = \dfrac{0{,}58 + 0{,}42}{2}\,\tfrac{\text{m}}{\text{s}} = 0{,}50\,\tfrac{\text{m}}{\text{s}}$ ja $\Delta k = \dfrac{0{,}58 - 0{,}42}{2}\,\tfrac{\text{m}}{\text{s}} = 0{,}080\,\tfrac{\text{m}}{\text{s}}$, joten $\dfrac{\Delta k}{k} \cdot 100\,\% = \dfrac{0{,}080}{0{,}50} \cdot 100\,\% = 16\,\%$
**Vastaus:** Epävarmuus on $16\,\%$ kulmakertoimesta, kaksi merkitsevää numeroa kuten pisteiden koordinaateissa (esimerkiksi $0{,}75\,\text{m}$). Kulmakerroin on siis noin $(0{,}50 \pm 0{,}08)\,\tfrac{\text{m}}{\text{s}}$. Omasta sovitetusta suorasta luettu kulmakerroin, noin $0{,}5\,\tfrac{\text{m}}{\text{s}}$, on tämän välin keskellä.

Arvio kertoo, kuinka paljon kulmakerroin voi pisteiden hajonnan vuoksi vaihdella, mutta se ei takaa, että todellinen nopeus on tällä välillä: väli on arvioitu rajaus eikä varma raja.
**Järkevyys:** Väli $(0{,}50 \pm 0{,}08)\,\tfrac{\text{m}}{\text{s}}$ on $0{,}42\text{–}0{,}58\,\tfrac{\text{m}}{\text{s}}$, eli täsmälleen loivemman ja jyrkemmän suoran kulmakertoimet. Kaikkiin kuuteen pisteeseen sovitetun parhaan suoran kulmakerroin, noin $0{,}51\,\tfrac{\text{m}}{\text{s}}$, on välin sisällä. Pisteiden hajonta on noin $\pm 0{,}2\,\text{m}$, mikä on noin $7\,\%$ koko noususta $2{,}75\,\text{m}$, ja koko kaistan leveys noin $0{,}4\,\text{m}$ on noin $15\,\%$ noususta. Näin piirrettyjen suorien kulmakertoimen epävarmuus on samaa luokkaa, joten noin $16\,\%$ on järkevä.

## fy1-4-L2-08
**Kysytty:** millä rivillä kulmakertoimen laskussa on virhe.
**Periaate:** Kulmakerroin on $k = \dfrac{\Delta y}{\Delta x}$, ja se lasketaan sovitetulta suoralta valituista kahdesta pisteestä. Sekä osoittajan että nimittäjän muutos on saman pisteparin loppuarvo miinus alkuarvo. Kulmakertoimen yksikkö on $y$:n yksikkö jaettuna $x$:n yksiköllä, tässä $\tfrac{\textsf{l}}{\text{min}}$.
**Mallivastaus:** Virhe on rivillä 3. Ajan muutos on $$\begin{aligned} \Delta t &= 10{,}0\,\text{min} - 2{,}0\,\text{min} \\ &= 8{,}0\,\text{min} \end{aligned}$$, ei $12{,}0\,\text{min}$. Luku $12{,}0$ syntyy, kun ajat lasketaan yhteen tai kun tilavuuden muutoksen luku kopioidaan nimittäjään.

Rivit 1 ja 2 ovat oikein: pisteet luetaan sovitetulta suoralta kaukana toisistaan, ja $\Delta V = 17{,}0\,\textsf{l} - 5{,}0\,\textsf{l} = 12{,}0\,\textsf{l}$. Rivin 4 kaava ja jakolasku ovat oikein, mutta se käyttää rivin 3 väärää lukua. Oikea kulmakerroin on $k = \dfrac{12{,}0\,\textsf{l}}{8{,}0\,\text{min}} = 1{,}5\,\tfrac{\textsf{l}}{\text{min}}$. Tarkistus: $1{,}5\,\tfrac{\textsf{l}}{\text{min}} \cdot 8{,}0\,\text{min} = 12{,}0\,\textsf{l}$, mikä vastaa tilavuuden muutosta, kun taas $1{,}0\,\tfrac{\textsf{l}}{\text{min}} \cdot 8{,}0\,\text{min} = 8{,}0\,\textsf{l}$ ei vastaa.

## fy1-4-L1-09
**Annettu:** tilavuus $V = 45\,\text{cm}^3$; taulukosta (MAFY-taulukko, kiinteiden aineiden tiheyksiä, alumiini) $\rho = 2{,}70\cdot10^{3}\,\text{kg/m}^3$
**Kysytty:** kappaleen massa $m$ yksikössä $\text{g}$
**Periaate:** Massa–tilavuuskuvaajan suora kulkee origon kautta, joten $m = kV$, ja kulmakerroin $k$ on aineen tiheys $\rho$. Alumiinin tiheys luetaan taulukosta ja käytetään kulmakertoimena.
**Kaava:** $$\begin{aligned} m &= kV \\ &= \rho V \end{aligned}$$
**Muunnokset:** $$\begin{aligned} &2{,}70\cdot10^{3}\,\text{kg/m}^3 \\ &= 2{,}70\,\text{g/cm}^3 \end{aligned}$$, koska $1\,\text{kg} = 10^{3}\,\text{g}$ ja $1\,\text{m}^3 = 10^{6}\,\text{cm}^3$. Näin tilavuus voidaan käyttää kuutiosenttimetreinä ja massa tulee grammoina.
**Sijoitus:** $m = 2{,}70\,\dfrac{\text{g}}{\text{cm}^3} \cdot 45\,\text{cm}^3 = 121{,}5\,\text{g}$
**Vastaus:** $m \approx 1{,}2\cdot10^{2}\,\text{g}$ (laskettu arvo $121{,}5\,\text{g}$), kaksi merkitsevää numeroa kuten tilavuudessa $45\,\text{cm}^3$. Tiheys on MAFY-taulukosta (kiinteiden aineiden tiheyksiä); vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella.
**Järkevyys:** Alumiinin tiheys on noin kolminkertainen veden tiheyteen verrattuna, ja $45\,\text{cm}^3$:n veden massa olisi noin $45\,\text{g}$. Tulos $121{,}5\,\text{g}$ on noin $2{,}7$-kertainen siihen nähden.

## fy1-4-L2-09
**Annettu:** ilman lämpötila $T$ kahden tunnin välein yhden vuorokauden ajan. Oma aineistosi riippuu asemasta ja päivästä, joten tässä on ratkaisutapa tehtävän taulukon esimerkkiaineistolla. Kohdan b) aikavälin $6\text{–}12\,\text{h}$ mittauspisteet ovat $(6\,\text{h};\ 7{,}2\,{}^\circ\text{C})$, $(8\,\text{h};\ 10{,}4\,{}^\circ\text{C})$, $(10\,\text{h};\ 13{,}5\,{}^\circ\text{C})$ ja $(12\,\text{h};\ 16{,}3\,{}^\circ\text{C})$.

**Kysytty:** a) kuvaaja $T(t)$; b) keskimääräinen muutosnopeus $k = \dfrac{\Delta T}{\Delta t}$; c) lineaarinen malli ja sen vertailu mittauksiin; d) mallin pätevyysalue

**Periaate:** Keskimääräinen muutosnopeus on lämpötilan muutos jaettuna siihen kuluneella ajalla, eli aikavälin pisteisiin sovitetun suoran kulmakerroin. Lineaarinen malli kuvaa mittauksia vain sillä alueella, jolla pisteet ovat likimain suoralla.

**Mallivastaus a):** Akselien nimet ja yksiköt: $t\,(\text{h})$ ja $T\,({}^\circ\text{C})$. Pisteet merkitään erillisinä, eikä niitä yhdistetä viivalla eikä käyrällä, koska jokaisessa mittauksessa on epävarmuutta.

**Kuvaajan lukeminen:** Vaaka-akselille tulee aika $t$ tunteina ja pystyakselille lämpötila $T$ celsiusasteina. Pisteet nousevat aamuyöstä iltapäivään ja laskevat sen jälkeen, joten kuvaaja on kaari eikä suora. Lämpötila on alimmillaan klo $4$ ja korkeimmillaan klo $16$.

Klo $6$–$12$ pisteet ovat likimain suoralla: kahden tunnin muutokset ovat $3{,}2$; $3{,}1$ ja $2{,}8\,{}^\circ\text{C}$. Sovitetaan näihin neljään pisteeseen silmämääräisesti suora, jonka ei tarvitse osua mittauspisteisiin. Suoralta luetaan kaksi kaukana toisistaan olevaa pistettä, $(6\,\text{h};\ 7{,}3\,{}^\circ\text{C})$ ja $(12\,\text{h};\ 16{,}4\,{}^\circ\text{C})$.

**Kaava:** $$\begin{aligned} k &= \dfrac{\Delta T}{\Delta t} \\ &= \dfrac{T_2 - T_1}{t_2 - t_1} \\ T - T_1 &= k\,(t - t_1) \\ T(t) &= T_1 + k\,(t - t_1) \end{aligned}$$

**Muunnokset:** Ei tarvita: ajat ovat tunteina ja lämpötilat celsiusasteina. Lämpötilan muutos on yhtä suuri celsiusasteina ja kelvineinä, joten $1\,{}^\circ\text{C/h} = 1\,\text{K/h}$.

**Sijoitus:** Kohta b):

$$\begin{aligned}
k &= \dfrac{T_2 - T_1}{t_2 - t_1} \\
&= \dfrac{16{,}4\,{}^\circ\text{C} - 7{,}3\,{}^\circ\text{C}}{12\,\text{h} - 6\,\text{h}} \\
&\approx 1{,}52\,{}^\circ\text{C/h}
\end{aligned}$$

**Mallivastaus c):** Malli on $T(t) = T_1 + k(t - t_1)$, missä $T_1 = 7{,}3\,{}^\circ\text{C}$ on suoralta luettu lämpötila, $k = 1{,}52\,{}^\circ\text{C/h}$ ja $t_1 = 6\,\text{h}$. Se antaa klo $8$ lämpötilan $10{,}3\,{}^\circ\text{C}$ (mitattu $10{,}4\,{}^\circ\text{C}$) ja klo $10$ lämpötilan $13{,}4\,{}^\circ\text{C}$ (mitattu $13{,}5\,{}^\circ\text{C}$). Suora ei osu tarkasti mittauspisteisiin, ja aikavälillä ero on enintään $0{,}1\,{}^\circ\text{C}$, joten malli kuvaa mittauksia hyvin.

Aikavälin ulkopuolella malli epäonnistuu. Klo $16$ se antaa $22{,}5\,{}^\circ\text{C}$, vaikka mitattu lämpötila on $18{,}1\,{}^\circ\text{C}$, ja klo $0$ se antaisi $-1{,}8\,{}^\circ\text{C}$, vaikka mitattu on $8{,}1\,{}^\circ\text{C}$. Malli on hyvä vain sillä alueella, jonka mittauksista se tehtiin.

**Mallivastaus d):** Aamupäivän nousu johtuu siitä, että aurinko lämmittää maanpintaa ja ilmaa yhä tehokkaammin. Iltapäivällä lämmitys heikkenee ja yöllä ilma jäähtyy, joten lämpötila ei voi kasvaa tasaisesti koko vuorokautta. Seuraavan vuorokauden lämpötilaan vaikuttavat lisäksi pilvisyys, tuuli ja se, millainen ilmamassa alueelle saapuu.

Yhden aamupäivän suora ei sisällä näistä mitään, joten sillä ei voi ennustaa toista vuorokautta. Siihen tarvitaan sääennuste, joka perustuu ilmakehän fysiikan malleihin ja laajaan havaintoaineistoon.

**Vastaus:** Lämpötilan keskimääräinen muutosnopeus klo $6$–$12$ on $1{,}5\,{}^\circ\text{C/h}$ (suoralta luettujen pisteiden antama arvo $1{,}517\,{}^\circ\text{C/h}$), kaksi merkitsevää numeroa, koska lämpötilan muutos $9{,}1\,{}^\circ\text{C}$ on kahden numeron tarkkuudella ja aikaväli $6\,\text{h}$ on tarkka. Omalla aineistollasi muutosnopeus ja aikaväli ovat toiset, mutta ratkaisutapa on sama.

**Järkevyys:** Kuuden tunnin aikana lämpötila nousee $6\,\text{h} \cdot 1{,}52\,{}^\circ\text{C/h} \approx 9{,}1\,{}^\circ\text{C}$, mikä vastaa taulukon arvojen eroa. Kevätpäivänä noin $10\,{}^\circ\text{C}$:n vuorokausivaihtelu sisämaassa on tavallinen, joten nousunopeus noin $1$–$2\,{}^\circ\text{C}$ tunnissa on uskottava.
