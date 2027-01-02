## fy7-8-L1-01
**Annettu:** ensiökäämin kierrosten lukumäärä $N_1 = 1200$, toisiokäämin $N_2 = 60$, ensiöjännite $U_1 = 230\,\text{V}$, ideaalinen muuntaja
**Kysytty:** toisiojännite $U_2$ voltteina
**Periaate:** Muuntajan rautasydämessä sama muuttuva magneettivuo kulkee kummankin käämin jokaisen kierroksen läpi. Siksi jokaiseen kierrokseen indusoituu yhtä suuri jännite. Ideaalisen muuntajan jännitteet suhtautuvat kuten kierrosten lukumäärät.
**Kaava:** $\dfrac{U_1}{U_2} = \dfrac{N_1}{N_2}$, josta $U_2 = \dfrac{U_1 N_2}{N_1}$
**Muunnokset:** Niitä ei tarvita. Kierrosten lukumäärien suhde on yksikötön, ja jännite saadaan voltteina.
**Sijoitus:** $U_2 = \dfrac{230\,\text{V} \cdot 60}{1200} = 11{,}5\,\text{V}$
**Vastaus:** $11{,}5\,\text{V}$, kolme merkitsevää numeroa kuten jännitteessä $230\,\text{V}$; kierrosten lukumäärät ovat tarkkoja lukuja.
**Järkevyys:** Toisiokäämissä on $20$ kertaa vähemmän kierroksia, joten jännitteen on oltava $20$ kertaa pienempi: $230\,\text{V} : 20 = 11{,}5\,\text{V}$. Näin pieni jännite sopii ovikelloon. Se ei ole ihmiselle vaarallinen.

## fy7-8-L1-02
**Annettu:** ensiöjännite $U_1 = 230\,\text{V}$, toisiojännite $U_2 = 8{,}00\,\text{V}$, toisiokäämin kierrosten lukumäärä $N_2 = 40$, ideaalinen muuntaja
**Kysytty:** ensiökäämin kierrosten lukumäärä $N_1$
**Periaate:** Ideaalisessa muuntajassa sama muuttuva magneettivuo kulkee molempien käämien läpi. Siksi jokaiseen kierrokseen indusoituu sama jännite. Käämien jännitteet suhtautuvat kuten kierrosten lukumäärät.
**Kaava:** $\dfrac{U_1}{U_2} = \dfrac{N_1}{N_2}$, josta $N_1 = \dfrac{N_2 U_1}{U_2}$
**Muunnokset:** Niitä ei tarvita. Jännitteiden suhteessa voltit supistuvat.
**Sijoitus:** $N_1 = \dfrac{40 \cdot 230\,\text{V}}{8{,}00\,\text{V}} = 1150$
**Vastaus:** $1150$ kierrosta. Vastauksessa on kolme merkitsevää numeroa, kuten jännitteissä $230\,\text{V}$ ja $8{,}00\,\text{V}$.
**Järkevyys:** Jännite laskee noin $29$-kertaisesti ($230\,\text{V} : 8{,}00\,\text{V} \approx 29$), joten ensiökäämissä on oltava noin $29$ kertaa enemmän kierroksia kuin toisiokäämissä: $29 \cdot 40 = 1160$, mikä on lähellä tulosta $1150$.

## fy7-8-L1-03
**Annettu:** ensiöjännite $U_1 = 20\,\text{kV}$, toisiojännite $U_2 = 400\,\text{V}$, toisiovirta $I_2 = 250\,\text{A}$, ideaalinen muuntaja
**Kysytty:** ensiövirta $I_1$ ampeereina
**Periaate:** Ideaalinen muuntaja ei kuluta energiaa, joten teho säilyy, $U_1 I_1 = U_2 I_2$. Siksi virrat suhtautuvat kääntäen kuten jännitteet.
**Kaava:** $$\begin{aligned} P_1 &= P_2 \\ U_1 I_1 &= U_2 I_2 \\ I_1 &= \frac{U_2 I_2}{U_1} \end{aligned}$$
**Muunnokset:** $U_1 = 20\,\text{kV} = 20 \cdot 1000\,\text{V} = 20\,000\,\text{V}$, jotta jännitteet ovat samassa yksikössä.
**Sijoitus:** $I_1 = \dfrac{250\,\text{A} \cdot 400\,\text{V}}{20\,000\,\text{V}} = 5{,}0\,\text{A}$
**Vastaus:** $5{,}0\,\text{A}$, kaksi merkitsevää numeroa kuten jännitteessä $20\,\text{kV}$.
**Järkevyys:** Teho säilyy: $20\,000\,\text{V} \cdot 5{,}0\,\text{A} = 100\,\text{kW}$ ja $400\,\text{V} \cdot 250\,\text{A} = 100\,\text{kW}$. Jännitettä laskevan muuntajan ensiövirta on pienempi kuin toisiovirta, kuten pitää. Todellinen muuntamon muuntaja on kolmivaiheinen, ja $20\,\text{kV}$ ja $400\,\text{V}$ ovat pääjännitteitä. Virtojen suhde on silti sama $400\,\text{V} : 20\,000\,\text{V}$, koska teho säilyy kummallakin puolella.

## fy7-8-L1-04
**Annettu:** johtimien yhteinen resistanssi $R = 2{,}5\,\Omega$, virta $I = 120\,\text{A}$
**Kysytty:** johdossa sisäenergiaksi muuttuva teho $P_\text{h}$ kilowatteina
**Periaate:** Virta muuttaa johdon resistanssissa sähköenergiaa sisäenergiaksi. Kun johdon virta ja resistanssi tunnetaan, häviöteho saadaan suoraan lausekkeesta $P_\text{h} = R I^2$.
**Kaava:** $P_\text{h} = R I^2$
**Muunnokset:** Lopuksi $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** $P_\text{h} = 2{,}5\,\Omega \cdot (120\,\text{A})^2 = 2{,}5\,\Omega \cdot 14\,400\,\text{A}^2 = 36\,000\,\text{W} = 36\,\text{kW}$
**Vastaus:** $36\,\text{kW}$, kaksi merkitsevää numeroa kuten resistanssissa $2{,}5\,\Omega$.
**Järkevyys:** Yksiköt: $\Omega \cdot \text{A}^2 = \tfrac{\text{V}}{\text{A}} \cdot \text{A}^2 = \text{V} \cdot \text{A} = \text{W}$. Häviö vastaa noin viiden sähkökiukaan tehoa; näin suuri häviö on jakelujohdossa mahdollinen, kun virta on yli sata ampeeria.

## fy7-8-L1-05
**Annettu:** kolmivaihejohdon pääjännite $U = 400\,\text{kV}$, vaihejohtimen virta $I = 800\,\text{A}$, tehokerroin $\cos\varphi = 1$
**Kysytty:** siirrettävä teho $P$ megawatteina
**Periaate:** Johto on kolmivaiheinen. Jännite $400\,\text{kV}$ on vaihejohtimien välinen pääjännite. Kun kolmivaiheverkko on tasaisesti kuormitettu, sen pätöteho on $P = \sqrt{3}\,U I \cos\varphi$. Kaksijohtimisen mallin kaava $P = UI$ antaisi liian pienen tuloksen. Jokainen kolmesta vaihejohtimesta siirtää tehoa vaihejännitteellä $U : \sqrt{3}$, koska vaiheiden jännitteet ovat eri vaiheissa. Siksi kokonaisteho on $3 \cdot (U : \sqrt{3}) \cdot I = \sqrt{3}\,U I$.
**Kaava:** $P = \sqrt{3}\,U I \cos\varphi$. Kun $\cos\varphi = 1$, $P = \sqrt{3}\,U I$.
**Muunnokset:** $U = 400\,\text{kV} = 400 \cdot 1000\,\text{V} = 400\,000\,\text{V}$. Lopuksi $1\,\text{MW} = 1\,000\,000\,\text{W}$.
**Sijoitus:** $P = \sqrt{3} \cdot 400\,000\,\text{V} \cdot 800\,\text{A} \approx 554\,260\,000\,\text{W} = 554{,}26\,\text{MW}$
**Vastaus:** $554\,\text{MW}$, kolme merkitsevää numeroa kuten lähtöarvoissa.
**Järkevyys:** Tulos on $\sqrt{3} \approx 1{,}73$ kertaa kaksijohtimisen mallin tulos $400\,\text{kV} \cdot 800\,\text{A} = 320\,\text{MW}$. Satojen megawattien teho on suuren voimalaitoksen tehon suuruusluokkaa. Kantaverkon $400\,\text{kV}$:n johto siirtää juuri tällaisia tehoja.

## fy7-8-L2-01
**Annettu:** teho $P = 50\,\text{MW}$, siirtojännite $U = 110\,\text{kV}$, johtimien resistanssi $R = 4{,}0\,\Omega$
**Kysytty:** johdossa sisäenergiaksi muuttuva teho $P_\text{h}$ kilowatteina
**Periaate:** Tehtävässä käytetään yksinkertaistettua kaksijohtimista mallia. Johtoa lämmittää sen virta, ja häviöteho on $P_\text{h} = R I^2$. Virta saadaan tehosta ja siirtojännitteestä, koska $P = U I$. Siirtojännite ei ole jännite johdon resistanssin yli. Siksi häviötä ei lasketa lausekkeella $U^2 : R$.
**Kaava:** $$\begin{aligned} P &= U I \\ I &= \frac{P}{U} \\ P_\text{h} &= R I^2 \\ &= \frac{R P^2}{U^2} \end{aligned}$$
**Muunnokset:** $P = 50\,\text{MW} = 50 \cdot 10^{6}\,\text{W}$ ja $U = 110\,\text{kV} = 110 \cdot 10^{3}\,\text{V}$. Lopuksi $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** $I = \dfrac{50 \cdot 10^{6}\,\text{W}}{110 \cdot 10^{3}\,\text{V}} = 454{,}5\,\text{A}$ ja $P_\text{h} = 4{,}0\,\Omega \cdot (454{,}5\,\text{A})^2 = 826\,400\,\text{W} = 826{,}4\,\text{kW}$
**Vastaus:** $8{,}3 \cdot 10^{2}\,\text{kW}$ eli noin $830\,\text{kW}$, kaksi merkitsevää numeroa kuten teho $50\,\text{MW}$ ja resistanssi $4{,}0\,\Omega$.
**Järkevyys:** Häviö on $0{,}83\,\text{MW} : 50\,\text{MW} \approx 1{,}7\,\%$ siirrettävästä tehosta, samaa suuruusluokkaa kuin kantaverkon häviöt, noin $2\,\%$. Häviö on siis pieni mutta ei mitätön.

## fy7-8-L2-02
**Annettu:** latausjännite $U_2 = 5{,}0\,\text{V}$, latausvirta $I_2 = 2{,}0\,\text{A}$, verkkojännite $U_1 = 230\,\text{V}$, ideaalinen muuntaja
**Kysytty:** ensiövirta $I_1$ milliampeereina
**Periaate:** Ideaalinen muuntaja ei kuluta energiaa, joten ensiökäämiin tuleva teho on sama kuin puhelimelle lähtevä teho, $U_1 I_1 = U_2 I_2$.
**Kaava:** $U_1 I_1 = U_2 I_2$, josta $I_1 = \dfrac{U_2 I_2}{U_1}$
**Muunnokset:** Lopuksi $1\,\text{A} = 1000\,\text{mA}$.
**Sijoitus:** $I_1 = \dfrac{5{,}0\,\text{V} \cdot 2{,}0\,\text{A}}{230\,\text{V}} = \dfrac{10\,\text{W}}{230\,\text{V}} = 0{,}04348\,\text{A} = 43{,}48\,\text{mA}$
**Vastaus:** $43\,\text{mA}$, kaksi merkitsevää numeroa kuten jännitteessä $5{,}0\,\text{V}$ ja virrassa $2{,}0\,\text{A}$.
**Järkevyys:** Jännite laskee $46$-kertaisesti, joten ensiövirran on oltava $46$ kertaa pienempi kuin latausvirta: $2{,}0\,\text{A} : 46 \approx 0{,}043\,\text{A}$. Todellinen laturi ottaa hieman enemmän, koska osa energiasta muuttuu laturissa sisäenergiaksi.

## fy7-8-L2-03
**Annettu:** teho $P = 100\,\text{MW}$, siirtojännite $U = 220\,\text{kV}$, johtimien resistanssi $R = 4{,}8\,\Omega$
**Kysytty:** häviötehon osuus $P_\text{h} : P$ prosentteina
**Periaate:** Tehtävässä käytetään yksinkertaistettua kaksijohtimista mallia. Johtoa lämmittää virta, ja häviöteho on $P_\text{h} = R I^2$. Virta saadaan siirrettävästä tehosta ja siirtojännitteestä, $P = U I$. Lopuksi häviötehoa verrataan siirrettävään tehoon.
**Kaava:** $$\begin{aligned} P &= U I \\ I &= \frac{P}{U} \\ P_\text{h} &= R I^2 \\ &= \frac{R P^2}{U^2} \\ \frac{P_\text{h}}{P} &= \frac{R P}{U^2} \end{aligned}$$
**Muunnokset:** $P = 100\,\text{MW} = 100 \cdot 10^{6}\,\text{W}$ ja $U = 220\,\text{kV} = 220 \cdot 10^{3}\,\text{V}$.
**Sijoitus:** $I = \dfrac{100 \cdot 10^{6}\,\text{W}}{220 \cdot 10^{3}\,\text{V}} = 454{,}5\,\text{A}$, $P_\text{h} = 4{,}8\,\Omega \cdot (454{,}5\,\text{A})^2 = 0{,}9917 \cdot 10^{6}\,\text{W}$ ja $\dfrac{P_\text{h}}{P} = \dfrac{0{,}9917 \cdot 10^{6}\,\text{W}}{100 \cdot 10^{6}\,\text{W}} = 0{,}009917 = 0{,}9917\,\%$
**Vastaus:** $0{,}99\,\%$, kaksi merkitsevää numeroa kuten resistanssissa $4{,}8\,\Omega$.
**Järkevyys:** Häviö on noin $1\,\text{MW}$ sadan megawatin siirrossa, pienempi kuin kantaverkon keskimääräinen häviöosuus noin $2\,\%$. Jos sama teho siirrettäisiin $110\,\text{kV}$:lla, osuus olisi nelinkertainen, noin $4\,\%$.

## fy7-8-L2-04
**Annettu:** kuvaajan käyrä häviötehosta $P_\text{h}$ virran $I$ funktiona
**Kysytty:** langan resistanssi $R$ ohmeina
**Periaate:** Langassa sisäenergiaksi muuttuva teho on $P_\text{h} = R I^2$, joten häviöteho kasvaa virran neliön mukaan ja kuvaaja on origosta alkava paraabeli. Kun käyrältä luetaan yksi piste, resistanssi saadaan ratkaistua. Sovitettu käyrä tasoittaa yksittäisten mittausten satunnaisvirheet, joten arvo luetaan käyrältä eikä yksittäisestä pisteestä.
**Kuvaajan lukeminen:** Käyrä kulkee ruudukon pisteen ($5{,}0\,\text{A}$; $20\,\text{W}$) kautta: virralla $5{,}0\,\text{A}$ sovitetun käyrän häviöteho on $20\,\text{W}$. Mittauspiste $20{,}1\,\text{W}$ on lähellä käyrää.
**Kaava:** $P_\text{h} = R I^2$, josta $R = \dfrac{P_\text{h}}{I^2}$
**Muunnokset:** Niitä ei tarvita. Teho on watteina ja virta ampeereina, ja $\tfrac{\text{W}}{\text{A}^2} = \tfrac{\text{V}}{\text{A}} = \Omega$.
**Sijoitus:** $R = \dfrac{20\,\text{W}}{(5{,}0\,\text{A})^2} = \dfrac{20\,\text{W}}{25\,\text{A}^2} = 0{,}80\,\Omega$
**Vastaus:** $0{,}80\,\Omega$, kaksi merkitsevää numeroa kuten kuvaajalta luettu virta $5{,}0\,\text{A}$.
**Järkevyys:** Tarkistus toisella käyrän pisteellä: virralla $2{,}5\,\text{A}$ käyrä antaa $$
\begin{aligned}
&0{,}80\,\Omega \cdot (2{,}5\,\text{A})^2 \\
&= 5{,}0\,\text{W}
\end{aligned}
$$, mikä sopii mittauspisteiden $3{,}1\,\text{W}$ ($2{,}0\,\text{A}$) ja $7{,}4\,\text{W}$ ($3{,}0\,\text{A}$) väliin. Alle ohmin resistanssi on uskottava muutaman metrin vastuslangalle.

## fy7-8-L3-01
**Annettu:** generaattorin teho $P = 150\,\text{MW}$ ja jännite $20\,\text{kV}$, ideaalinen muuntaja nostaa jännitteen arvoon $U = 400\,\text{kV}$, johtimien resistanssi $R = 8{,}0\,\Omega$
**Kysytty:** häviötehon osuus $P_\text{h} : P$ prosentteina
**Periaate:** Tehtävässä käytetään yksinkertaistettua kaksijohtimista mallia. Ideaalinen muuntaja ei kuluta energiaa, joten johtoon lähtee koko teho $150\,\text{MW}$, mutta jännitteellä $400\,\text{kV}$. Johdon virta määräytyy siirtojännitteestä, ei generaattorin jännitteestä. Johtoa lämmittää tämä virta teholla $P_\text{h} = R I^2$.
**Kaava:** $$\begin{aligned} P &= U I \\ I &= \frac{P}{U} \\ P_\text{h} &= R I^2 \\ &= \frac{R P^2}{U^2} \\ \frac{P_\text{h}}{P} &= \frac{R P}{U^2} \end{aligned}$$
**Muunnokset:** $P = 150\,\text{MW} = 150 \cdot 10^{6}\,\text{W}$ ja $U = 400\,\text{kV} = 400 \cdot 10^{3}\,\text{V}$.
**Sijoitus:** $I = \dfrac{150 \cdot 10^{6}\,\text{W}}{400 \cdot 10^{3}\,\text{V}} = 375\,\text{A}$, $P_\text{h} = 8{,}0\,\Omega \cdot (375\,\text{A})^2 = 1{,}125 \cdot 10^{6}\,\text{W}$ ja $\dfrac{P_\text{h}}{P} = \dfrac{1{,}125 \cdot 10^{6}\,\text{W}}{150 \cdot 10^{6}\,\text{W}} = 0{,}0075 = 0{,}75\,\%$
**Vastaus:** $0{,}75\,\%$, kaksi merkitsevää numeroa kuten resistanssissa $8{,}0\,\Omega$.
**Järkevyys:** Ilman muuntajaa virta olisi $150\,\text{MW} : 20\,\text{kV} = 7500\,\text{A}$, ja häviö $$\begin{aligned} &8{,}0\,\Omega \cdot (7500\,\text{A})^2 \\ &= 450\,\text{MW} \end{aligned}$$ olisi suurempi kuin koko teho, joten siirto ei onnistuisi lainkaan. Muuntajan ansiosta häviö on alle prosentin.

## fy7-8-L3-02
**Annettu:** siirtojännite $U = 400\,\text{kV}$, siirrettävä teho $P = 400\,\text{MW}$, häviö enintään $1{,}0\,\%$ eli $P_\text{h} \le 0{,}010\,P$
**Kysytty:** johtimien suurin sallittu resistanssi $R$ ohmeina
**Periaate:** Tehtävässä käytetään yksinkertaistettua kaksijohtimista mallia. Häviöteho on $P_\text{h} = R I^2$, ja virta $I = P : U$. Yhdistämällä saadaan $P_\text{h} = R P^2 : U^2$. Kun häviö saa olla enintään tietty osuus tehosta, resistanssi saa olla enintään se arvo, jolla häviö on täsmälleen tämä osuus.
**Kaava:** $$\begin{aligned} P &= U I \\ I &= \frac{P}{U} \\ P_\text{h} &= R I^2 \\ &= \frac{R P^2}{U^2} \\ P_\text{h} &= 0{,}010\,P \\ \frac{R P^2}{U^2} &= 0{,}010\,P \\ R &= \frac{0{,}010\,U^2}{P} \end{aligned}$$
**Muunnokset:** $U = 400\,\text{kV} = 400 \cdot 10^{3}\,\text{V}$ ja $P = 400\,\text{MW} = 400 \cdot 10^{6}\,\text{W}$.
**Sijoitus:** $R = \dfrac{0{,}010 \cdot (400 \cdot 10^{3}\,\text{V})^2}{400 \cdot 10^{6}\,\text{W}} = \dfrac{1{,}6 \cdot 10^{9}\,\text{V}^2}{4{,}0 \cdot 10^{8}\,\text{W}} = 4{,}0\,\Omega$
**Vastaus:** enintään $4{,}0\,\Omega$, kaksi merkitsevää numeroa kuten osuudessa $1{,}0\,\%$.
**Järkevyys:** Tarkistus: virta on $$\begin{aligned} &400\,\text{MW} : 400\,\text{kV} \\ &= 1000\,\text{A} \end{aligned}$$, ja häviö $$\begin{aligned} &4{,}0\,\Omega \cdot (1000\,\text{A})^2 \\ &= 4{,}0\,\text{MW} \end{aligned}$$ eli $1{,}0\,\%$ tehosta. Yksiköt: $\tfrac{\text{V}^2}{\text{W}} = \tfrac{\text{V}^2}{\text{V} \cdot \text{A}} = \Omega$.

## fy7-8-L3-03
**Annettu:** alkuperäinen siirtojännite $U_1 = 220\,\text{kV}$, uusi siirtojännite $U_2 = 400\,\text{kV}$, resistanssi $R$ ja häviön osuus pysyvät samoina
**Kysytty:** kuinka moninkertainen teho $P_2 : P_1$ voidaan siirtää
**Periaate:** Tehtävässä käytetään yksinkertaistettua kaksijohtimista mallia. Häviöteho on $P_\text{h} = R I^2$ ja virta $I = P : U$, joten häviön osuus on $P_\text{h} : P = R P : U^2$. Kun $R$ ja osuus pysyvät samoina, teho $P$ on verrannollinen jännitteen neliöön $U^2$.
**Kaava:** $$\begin{aligned} P &= U I \\ I &= \frac{P}{U} \\ P_\text{h} &= R I^2 \\ \frac{P_\text{h}}{P} &= \frac{R P}{U^2} \\ \frac{R P_1}{U_1^2} &= \frac{R P_2}{U_2^2} \\ \frac{P_2}{P_1} &= \frac{U_2^2}{U_1^2} \end{aligned}$$
**Muunnokset:** Niitä ei tarvita. Jännitteiden suhteessa kilovoltit supistuvat.
**Sijoitus:** $\dfrac{P_2}{P_1} = \dfrac{(400\,\text{kV})^2}{(220\,\text{kV})^2} = (1{,}818)^2 = 3{,}306$
**Vastaus:** noin $3{,}3$-kertainen teho, kaksi merkitsevää numeroa kuten jännitteessä $220\,\text{kV}$.
**Järkevyys:** Jännite kasvaa vajaaseen kaksinkertaiseen, joten teho voi kasvaa vajaaseen nelinkertaiseen. Esimerkiksi tehot $100\,\text{MW}$ ja $330{,}6\,\text{MW}$ antavat virrat $455\,\text{A}$ ja $826\,\text{A}$, ja häviöiden osuus $R I : U$ on kummassakin sama. Sama suhde $(400 : 220)^2$ saadaan myös todellisessa kolmivaiheverkossa. Siinäkin häviön osuus on verrannollinen tehoon ja kääntäen verrannollinen jännitteen neliöön.

## fy7-8-L1-06
**Kysytty:** miksi muuntajan toisiokäämissä ei ole jännitettä, kun ensiökäämi on kytketty tasajännitteeseen.
**Periaate:** Toisiokäämiin syntyy jännite vain, jos käämin läpi kulkeva magneettivuo muuttuu (induktiolaki). Magneettivuo kertoo, kuinka paljon magneettikenttää kulkee käämin läpi. Tasavirta on vakio. Siksi sen rautasydämeen synnyttämä magneettivuo on vakio, vaikka virta kulkee ja magneettikenttä on olemassa.
**Mallivastaus:** Tasavirran synnyttämä magneettivuo ei muutu, joten toisiokäämiin ei indusoidu jännitettä. Virta kulkee ensiökäämissä ja rautasydän magnetoituu. Jännitteen synnyttää kuitenkin vain muuttuva vuo. Vaihtovirta muuttaa vuota koko ajan, ja siksi muuntaja toimii vaihtojännitteellä. Muuntaja voi sekä nostaa että laskea jännitettä. Se riippuu kierrosluvuista, ei virran lajista.

## fy7-8-L1-07
**Annettu:** häviöteho ensin $P_\text{h,1} = 840\,\text{kW}$, siirtojännite kaksinkertaistuu, $U_2 = 2U_1$, teho $P$ ja resistanssi $R$ pysyvät samoina
**Kysytty:** uusi häviöteho $P_\text{h,2}$ kilowatteina
**Periaate:** Johdon virta on $I = P : U$. Häviöteho on $P_\text{h} = R I^2 = R P^2 : U^2$. Kun $P$ ja $R$ pysyvät samoina, häviöteho on kääntäen verrannollinen jännitteen neliöön. Kaksinkertainen jännite puolittaa virran. Häviö riippuu virran neliöstä.
**Kaava:** $$\begin{aligned} P &= U I \\ I &= \frac{P}{U} \\ P_\text{h} &= R I^2 \\ &= \frac{R P^2}{U^2} \\ P_\text{h,1} &= \frac{R P^2}{U_1^2} \\ P_\text{h,2} &= \frac{R P^2}{U_2^2} \\ \frac{P_\text{h,2}}{P_\text{h,1}} &= \frac{U_1^2}{U_2^2} \\ P_\text{h,2} &= P_\text{h,1} \cdot \frac{U_1^2}{U_2^2} \end{aligned}$$
**Muunnokset:** Niitä ei tarvita. Häviöteho on kilowatteina, ja jännitteiden suhde on yksikötön.
**Sijoitus:** $P_\text{h,2} = 840\,\text{kW} \cdot \dfrac{U_1^2}{(2U_1)^2} = 840\,\text{kW} \cdot \dfrac{1}{4} = 210\,\text{kW}$
**Vastaus:** $210\,\text{kW}$, sama tarkkuus kuin häviöteholla $840\,\text{kW}$, koska kerroin $1 : 4$ on tarkka.
**Järkevyys:** Virta puolittuu, joten virran neliö on neljäsosa: $840\,\text{kW} : 4 = 210\,\text{kW}$. Häviö pienenee, mutta ei puoleen, koska se riippuu virran neliöstä.

## fy7-8-L1-08
**Annettu:** ensiöteho $P_1 = 80\,\text{W}$, toisioteho $P_2 = 72\,\text{W}$
**Kysytty:** hyötysuhde $\eta$ prosentteina
**Periaate:** Hyötysuhde kertoo, kuinka suuri osa verkosta otetusta tehosta tulee kuormalle. Oikeassa muuntajassa osa ensiötehosta muuttuu rautasydämessä ja käämeissä sisäenergiaksi. Siksi $\eta < 1$.
**Kaava:** $\eta = \dfrac{P_2}{P_1}$
**Muunnokset:** Niitä ei tarvita. Tehot ovat samassa yksikössä, joten suhde on yksikötön. Lopuksi $1 = 100\,\%$.
**Sijoitus:** $\eta = \dfrac{72\,\text{W}}{80\,\text{W}} = 0{,}90 = 90\,\%$
**Vastaus:** $90\,\%$, kaksi merkitsevää numeroa kuten tehoissa $80\,\text{W}$ ja $72\,\text{W}$.
**Järkevyys:** Häviöteho on $80\,\text{W} - 72\,\text{W} = 8\,\text{W}$, ja $8\,\text{W} : 80\,\text{W} = 10\,\%$. Siis $100\,\% - 10\,\% = 90\,\%$. Pienten muuntajien hyötysuhde on yleensä tällä alueella.

## fy7-8-L2-05
**Annettu:** ensiöjännite $U_1 = 6{,}00\,\text{V}$, taulukon mittauspisteet $N_2 \to U_2$: ${100 \to 1{,}22\,\text{V}}$, ${200 \to 2{,}53\,\text{V}}$, ${300 \to 3{,}70\,\text{V}}$, ${400 \to 4{,}93\,\text{V}}$, ${600 \to 7{,}41\,\text{V}}$ ja ${800 \to 9{,}88\,\text{V}}$, ideaalinen muuntaja
**Kysytty:** ensiökäämin kierrosten lukumäärä $N_1$
**Periaate:** Ideaalisessa muuntajassa $U_2 : U_1 = N_2 : N_1$, joten $U_2 = \dfrac{U_1}{N_1} \cdot N_2$. Kun $U_1$ on vakio, $U_2$ on suoraan verrannollinen kierroslukuun $N_2$. Kulmakerroin $k = U_1 : N_1$ sisältää tuntemattoman $N_1$:n. Mittauksissa on pientä hajontaa. Siksi kulmakerroin määritetään koko aineistosta eikä yhdestä pisteestä.
**Kuvaajan lukeminen:** Taulukon pisteet ovat origon kautta kulkevalla suoralla. Suhteet $U_2 : N_2$ ovat $0{,}01220$, $0{,}01265$, $0{,}01233$, $0{,}01233$, $0{,}01235$ ja $0{,}01235\,\tfrac{\text{V}}{\text{kierros}}$. Origon kautta sovitetun suoran kulmakerroin on $k = 0{,}012354\,\tfrac{\text{V}}{\text{kierros}}$.
**Kaava:** $k = \dfrac{U_1}{N_1}$, josta $N_1 = \dfrac{U_1}{k}$
**Muunnokset:** Niitä ei tarvita. Jännite on voltteina, ja $k$ on voltteina kierrosta kohti.
**Sijoitus:** $N_1 = \dfrac{6{,}00\,\text{V}}{0{,}012354\,\text{V/kierros}} = 485{,}7$
**Vastaus:** $486$ kierrosta, kolme merkitsevää numeroa kuten jännitteissä. Hajonnan takia vastaus $485$–$487$ on hyvä.
**Järkevyys:** Suurimmalla kierrosluvulla saadaan $N_1 = 6{,}00\,\text{V} \cdot 800 : 9{,}88\,\text{V} = 485{,}8$. Tulos on siis sama. Jännite $6{,}00\,\text{V}$ ja kierrosluku $N_2 = 486$ antaisivat $U_2 = 6{,}00\,\text{V}$. Taulukon pienempi $N_2$ antaa pienemmän jännitteen, kuten pitää.

## fy7-8-L2-06
**Annettu:** $U_1 = 230\,\text{V}$ ja taulukon rivit $(I_2;\ U_2;\ I_1)$: $(0{,}20\,\text{A};\ 12{,}4\,\text{V};\ 0{,}020\,\text{A})$, $(0{,}60\,\text{A};\ 12{,}2\,\text{V};\ 0{,}042\,\text{A})$, $(1{,}00\,\text{A};\ 12{,}0\,\text{V};\ 0{,}063\,\text{A})$, $(1{,}50\,\text{A};\ 11{,}8\,\text{V};\ 0{,}089\,\text{A})$ ja $(2{,}00\,\text{A};\ 11{,}5\,\text{V};\ 0{,}114\,\text{A})$
**Kysytty:** hyötysuhde $\eta$ prosentteina rivillä, jolla $I_2 = 2{,}00\,\text{A}$; lisäksi suurimman hyötysuhteen kuorma ja selitys
**Periaate:** Sähköteho on jännitteen ja virran tulo, $P = U I$. Hyötysuhde on toisiotehon osuus ensiötehosta, $\eta = P_2 : P_1$. Muuntajassa osa ensiötehosta muuttuu sisäenergiaksi. Siksi $\eta < 1$.
**Kaava:** $P_1 = U_1 I_1$ (oletus: virta ja jännite ovat samassa vaiheessa), $P_2 = U_2 I_2$ ja $\eta = \dfrac{P_2}{P_1}$
**Muunnokset:** Niitä ei tarvita. Jännitteet ovat voltteina ja virrat ampeereina, joten tehot tulevat watteina.
**Sijoitus:** Riveillä $\eta = 0{,}54$, $0{,}76$, $0{,}83$, $0{,}86$ ja $0{,}88$ (tehot $P_1 = 4{,}6$; $9{,}66$; $14{,}49$; $20{,}47$ ja $26{,}22\,\text{W}$, $P_2 = 2{,}48$; $7{,}32$; $12{,}0$; $17{,}7$ ja $23{,}0\,\text{W}$). Viimeisellä rivillä $P_1 = 230\,\text{V} \cdot 0{,}114\,\text{A} = 26{,}22\,\text{W}$, $P_2 = 11{,}5\,\text{V} \cdot 2{,}00\,\text{A} = 23{,}0\,\text{W}$ ja $\eta = \dfrac{23{,}0\,\text{W}}{26{,}22\,\text{W}} = 0{,}877 = 87{,}7\,\%$
**Vastaus:** $87{,}7\,\%$, kolme merkitsevää numeroa kuten arvoissa $0{,}114\,\text{A}$, $11{,}5\,\text{V}$ ja $2{,}00\,\text{A}$. Hyötysuhde on suurin suurimmalla kuormalla ja pienin pienimmällä kuormalla, vain noin $54\,\%$. Syy on, että häviöteho on lähes vakio, noin $2\text{–}3\,\text{W}$ (tehojen erotus $P_1 - P_2$ on $2{,}1$; $2{,}3$; $2{,}5$; $2{,}8$ ja $3{,}2\,\text{W}$).

Toisioteho taas kasvaa. Pienellä kuormalla lähes vakio häviö on suuri osa ensiötehosta. Suurella kuormalla se on pieni osa.
**Järkevyys:** Viimeisellä rivillä häviö on $$\begin{aligned} &26{,}22\,\text{W} - 23{,}0\,\text{W} \\ &= 3{,}2\,\text{W} \end{aligned}$$. Se on $3{,}22\,\text{W} : 26{,}22\,\text{W} = 12{,}3\,\%$ ensiötehosta, ja $100\,\% - 12{,}3\,\% = 87{,}7\,\%$. Toisiojännite laskee, kun kuorma kasvaa ($12{,}4\,\text{V} \to 11{,}5\,\text{V}$). Se kertoo käämien resistanssin aiheuttamasta häviöstä.

## fy7-8-L2-07
**Annettu:** ensiöjännite $U_1 = 230\,\text{V}$, toisiojännite $U_2 = 2300\,\text{V}$, ensiövirta $I_1 = 2{,}0\,\text{A}$, ideaalinen muuntaja
**Kysytty:** a) mikä oppilaan päättelyssä on virheellistä, b) toisiovirta $I_2$ ampeereina
**Periaate:** Ideaalinen muuntaja ei kuluta eikä tuota energiaa, joten teho säilyy, $U_1 I_1 = U_2 I_2$. Oppilas erehtyy väittäessään, ettei muuntaja muuta virtaa. Kun jännite kasvaa kymmenkertaiseksi, virran täytyy pienentyä kymmenesosaan. Silloin teho pysyy samana. Oppilaan tulos $4600\,\text{W}$ on kymmenkertainen ensiötehoon $460\,\text{W}$ verrattuna. Muuntaja olisi siis tuottanut energiaa tyhjästä.
**Kaava:** $U_1 I_1 = U_2 I_2$, josta $I_2 = \dfrac{U_1 I_1}{U_2}$
**Muunnokset:** Niitä ei tarvita. Jännitteet ovat voltteina ja virta ampeereina.
**Sijoitus:** $I_2 = \dfrac{230\,\text{V} \cdot 2{,}0\,\text{A}}{2300\,\text{V}} = \dfrac{460\,\text{W}}{2300\,\text{V}} = 0{,}20\,\text{A}$
**Vastaus:** $0{,}20\,\text{A}$, kaksi merkitsevää numeroa kuten ensiövirrassa $2{,}0\,\text{A}$.
**Järkevyys:** Toisiopuolen teho on $2300\,\text{V} \cdot 0{,}20\,\text{A} = 460\,\text{W}$. Se on sama kuin ensiöpuolen teho $230\,\text{V} \cdot 2{,}0\,\text{A} = 460\,\text{W}$. Jännite on kymmenkertainen ja virta kymmenesosa, kuten ideaalisessa muuntajassa pitää.

## fy7-8-L3-04
**Annettu:** vakio teho $P = 200\,\text{MW}$, matka $150\,\text{km}$, johtimien yhteinen resistanssi $0{,}040\,\Omega$ johdon kilometriä kohti, aika $t = 8760\,\text{h}$, jännitteet $U_\text{A} = 220\,\text{kV}$ ja $U_\text{B} = 400\,\text{kV}$, sähkön hinta $50\,\text{€/MWh}$
**Kysytty:** vaihtoehdon B vuosittainen säästö häviöenergian arvossa miljoonina euroina sekä perustelu
**Periaate:** Tehtävässä käytetään yksinkertaistettua kaksijohtimista mallia. Johdon virta määräytyy siirtojännitteestä, $I = P : U$. Johtimissa sisäenergiaksi muuttuva teho on $P_\text{h} = R I^2$. Sama teho kulkee korkeammalla jännitteellä pienemmällä virralla, joten häviö on pienempi. Teho on vakio, joten häviöenergia on häviöteho kerrottuna ajalla, $E = P_\text{h} t$. Säästö on energioiden erotus kerrottuna hinnalla.
**Kaava:** $$\begin{aligned} P &= U I \\ I &= \frac{P}{U} \\ P_\text{h} &= R I^2 \\ &= \frac{R P^2}{U^2} \\ E &= P_\text{h} t = \frac{R P^2 t}{U^2} \\ \text{säästö} &= (E_\text{A} - E_\text{B}) \cdot \text{hinta} \\ &= R P^2 t \left(\frac{1}{U_\text{A}^2} - \frac{1}{U_\text{B}^2}\right) \cdot \text{hinta} \end{aligned}$$
**Muunnokset:** $P = 200\,\text{MW} = 200 \cdot 10^{6}\,\text{W}$, $U_\text{A} = 220 \cdot 10^{3}\,\text{V}$ ja $U_\text{B} = 400 \cdot 10^{3}\,\text{V}$. Häviöteho muutetaan lopuksi megawateiksi, $1\,\text{MW} = 10^{6}\,\text{W}$.
**Sijoitus:** a) $R = 0{,}040\,\tfrac{\Omega}{\text{km}} \cdot 150\,\text{km} = 6{,}0\,\Omega$, $I_\text{A} = \dfrac{200 \cdot 10^{6}\,\text{W}}{220 \cdot 10^{3}\,\text{V}} = 909{,}1\,\text{A}$ ja $I_\text{B} = \dfrac{200 \cdot 10^{6}\,\text{W}}{400 \cdot 10^{3}\,\text{V}} = 500\,\text{A}$. b) $P_\text{h,A} = 6{,}0\,\Omega \cdot (909{,}1\,\text{A})^2 = 4{,}959\,\text{MW}$ ja $P_\text{h,B} = 6{,}0\,\Omega \cdot (500\,\text{A})^2 = 1{,}500\,\text{MW}$, joten $E_\text{A} = 4{,}959\,\text{MW} \cdot 8760\,\text{h} = 43\,440\,\text{MWh}$ ja $E_\text{B} = 1{,}500\,\text{MW} \cdot 8760\,\text{h} = 13\,140\,\text{MWh}$. c) Säästö $$\begin{aligned} &= (43\,440\,\text{MWh} - 13\,140\,\text{MWh}) \\ &\cdot 50\,\tfrac{\text{€}}{\text{MWh}} \\ &= 30\,300\,\text{MWh} \cdot 50\,\tfrac{\text{€}}{\text{MWh}} \\ &= 1{,}515 \cdot 10^{6}\,\text{€} \end{aligned}$$
**Vastaus:** noin $1{,}5\,\text{milj. €}$ vuodessa, kaksi merkitsevää numeroa kuten resistanssissa $0{,}040\,\Omega$ kilometriä kohti. Perustelu: siirrettävä teho on sama, mutta korkeammalla jännitteellä virta on pienempi ($500\,\text{A}$ eikä $909\,\text{A}$). Häviöteho riippuu virran neliöstä. Siksi se pienenee noin kolmasosaan, vaikka resistanssi on sama. Kantaverkon korkea jännite on siksi taloudellinen.
**Järkevyys:** Jännitteiden suhde on $400 : 220 = 1{,}82$. Häviöiden suhde on sen neliö $3{,}3$. Näin on: $$\begin{aligned} &4{,}959\,\text{MW} : 1{,}500\,\text{MW} \\ &= 3{,}3 \end{aligned}$$. Häviö on vaihtoehdossa B $$\begin{aligned} &1{,}5\,\text{MW} : 200\,\text{MW} \\ &= 0{,}75\,\% \end{aligned}$$ ja vaihtoehdossa A $2{,}5\,\%$. Ne ovat kantaverkon suuruusluokkaa.

## fy7-8-L3-05
**Annettu:** taulukon tehot $(P_\text{ulos};\ P_\text{sisään})$: $(0{,}0\,\text{kW};\ 0{,}6\,\text{kW})$, $(10{,}0\,\text{kW};\ 10{,}6\,\text{kW})$, $(20{,}0\,\text{kW};\ 20{,}7\,\text{kW})$, $(40{,}0\,\text{kW};\ 40{,}9\,\text{kW})$, $(60{,}0\,\text{kW};\ 61{,}3\,\text{kW})$ ja $(80{,}0\,\text{kW};\ 81{,}9\,\text{kW})$, malli $P_\text{h} = P_0 + a P_\text{ulos}^2$
**Kysytty:** ulostehon $P_\text{ulos}$ arvo kilowatteina, jolla hyötysuhde on suurin
**Periaate:** Häviöteho on sisääntulotehon ja ulostehon erotus. Ilman kuormaa muuntaja ottaa silti tehon $P_0$ (rautasydän lämpenee). Kuormitettuna käämeissä muuttuu sisäenergiaksi lisäksi $R I^2$. Jännite on vakio, joten toisiovirta $I = P_\text{ulos} : U$ on verrannollinen ulostehoon ja $R I^2 = \dfrac{R}{U^2} P_\text{ulos}^2 = a P_\text{ulos}^2$.

Hyötysuhde on suurin, kun häviön osuus ulostehosta on pienin. Tehtävän ehto (vakiohäviö ja kuormasta riippuva häviö ovat yhtä suuret) saadaan tästä etsimällä funktion huippu derivoimalla. Sitä ei johdeta tässä.
**Kaava:** $P_\text{h} = P_\text{sisään} - P_\text{ulos}$, $\eta = \dfrac{P_\text{ulos}}{P_\text{sisään}}$, $P_0 = P_\text{h}(0)$, $a = \dfrac{P_\text{h} - P_0}{P_\text{ulos}^2}$ ja ehdosta $P_0 = a P_\text{ulos}^2$ saadaan $P_\text{ulos} = \sqrt{\dfrac{P_0}{a}}$
**Muunnokset:** Niitä ei tarvita. Kaikki tehot ovat kilowatteina, ja $a$:n yksikkö on $\text{kW}^{-1}$.
**Sijoitus:** a) Häviötehot ovat $0{,}6$; $0{,}6$; $0{,}7$; $0{,}9$; $1{,}3$ ja $1{,}9\,\text{kW}$. Hyötysuhteet riveillä $10\text{–}80\,\text{kW}$ ovat $94{,}3$; $96{,}6$; $97{,}8$; $97{,}9$ ja $97{,}7\,\%$. b) Tyhjäkäynnillä $P_0 = 0{,}6\,\text{kW}$. Suurimmalla kuormalla on pienin suhteellinen lukuvirhe, joten $a = \dfrac{1{,}9\,\text{kW} - 0{,}6\,\text{kW}}{(80{,}0\,\text{kW})^2} = 2{,}031 \cdot 10^{-4}\,\text{kW}^{-1}$. c) $P_\text{ulos} = \sqrt{\dfrac{0{,}6\,\text{kW}}{2{,}031 \cdot 10^{-4}\,\text{kW}^{-1}}} = \sqrt{2954\,\text{kW}^2} = 54{,}35\,\text{kW}$
**Vastaus:** noin $54\,\text{kW}$, kaksi merkitsevää numeroa, koska häviöiden erotus $1{,}9\,\text{kW} - 0{,}6\,\text{kW} = 1{,}3\,\text{kW}$ on tunnettu kahden merkitsevän numeron tarkkuudella. Riveiltä $20$–$60\,\text{kW}$ määritetty $a$ antaisi arvoja $49$–$57\,\text{kW}$, joten tulos on epätarkka.
**Järkevyys:** Taulukossa hyötysuhde on suurin rivillä $60\,\text{kW}$ ($97{,}9\,\%$), lähellä tulosta $54\,\text{kW}$. Tuloksella mallin mukainen häviö on $$\begin{aligned} &0{,}6\,\text{kW} \\ &+ 2{,}031 \cdot 10^{-4}\,\text{kW}^{-1} \\ &\cdot (54{,}35\,\text{kW})^2 \\ &= 1{,}2\,\text{kW} \end{aligned}$$, ja hyötysuhde on $\dfrac{54{,}35}{54{,}35 + 1{,}2} = 97{,}8\,\%$. Häviön kaksi osaa ovat tässä kumpikin $0{,}6\,\text{kW}$.

## fy7-8-L2-08
**Kysytty:** tuulivoimalan kaapelissa sisäenergiaksi muuttuvan häviötehon $P_\text{h}$ suuruusluokka.
**Periaate:** Tehtävässä käytetään yksinkertaistettua kaksijohtimista mallia. Ideaalinen muuntaja ei muuta tehoa. Siksi kaapeli siirtää tehon $3{,}0\,\text{MW}$ jännitteellä $20\,\text{kV}$. Kaapelin virta saadaan siirrettävästä tehosta ja siirtojännitteestä, $I = P : U$. Häviöteho on $P_\text{h} = RI^2$. Siirtojännite ei ole kaapelin resistanssin yli oleva jännite, joten lauseketta $U^2 : R$ ei voi käyttää.
**Mallivastaus:** Kaapelin virta:

$I = \dfrac{3{,}0 \cdot 10^{6}\,\text{W}}{20 \cdot 10^{3}\,\text{V}}$

$I = 150\,\text{A}$

Häviöteho:

$P_\text{h} = 0{,}50\,\Omega \cdot (150\,\text{A})^2$

$P_\text{h} = 11\,250\,\text{W} \approx 11\,\text{kW}$

Häviöteho on noin $11\,\text{kW}$, eli suuruusluokka on $10\,\text{kW}$. Se on vain noin $0{,}4\,\%$ siirrettävästä tehosta. Väärät vaihtoehdot syntyvät tyypillisistä virheistä. Tulo $RI = 75\,\text{V}$ on kaapelin jännitehäviö, ei teho. Se antaisi luvun $0{,}1\,\text{kW}$ suuruusluokan. Jos muuntajan unohtaa ja laskee virran jännitteellä $690\,\text{V}$, virraksi tulee noin $4\,350\,\text{A}$ ja häviötehoksi noin $9{,}5\,\text{MW}$.

Se on enemmän kuin voimala tuottaa. Lauseke $U^2 : R$ siirtojännitteellä antaa $800\,\text{MW}$, eli suuruusluokka on $1000\,\text{MW}$. Se on vielä mahdottomampi. Järkevyys: muuntaja pienentää virran noin $29$-osaan ja häviöt noin $840$-osaan siitä, mitä ne olisivat jännitteellä $690\,\text{V}$.

## fy7-8-L2-09
**Annettu:** siirrettävä teho $P = 200\,\text{MW}$ ja kuvaajan käyrä. Käyrä näyttää, kuinka suuri osa tehosta $P_\text{h} : P$ muuttuu sisäenergiaksi, kun siirtojännite $U$ muuttuu.
**Kysytty:** johtimien yhteenlaskettu resistanssi $R$ ohmeina
**Periaate:** Tehtävässä käytetään yksinkertaistettua kaksijohtimista mallia. Virta lämmittää johtoa, ja häviöteho on $P_\text{h} = R I^2$. Virran saa tehosta ja jännitteestä, $P = U I$. Luet käyrältä yhden pisteen. Osuudesta saat häviötehon, ja häviötehosta saat resistanssin.
**Kuvaajan lukeminen:** Käyrä kulkee ruudukon pisteen ($200\,\text{kV}$; $2{,}0\,\%$) kautta. Jännitteellä $200\,\text{kV}$ sisäenergiaksi muuttuu $2{,}0\,\%$ siirrettävästä tehosta.
**Kaava:** $$\begin{aligned} P &= U I \\ I &= \frac{P}{U} \\ P_\text{h} &= R I^2 \\ P_\text{h} &= 0{,}020\,P \\ R &= \frac{P_\text{h}}{I^2} \\ &= \frac{0{,}020\,P}{(P/U)^2} = \frac{0{,}020\,U^2}{P} \end{aligned}$$
**Muunnokset:** $200\,\text{MW} = 200 \cdot 10^{6}\,\text{W}$, $200\,\text{kV} = 200 \cdot 10^{3}\,\text{V}$ ja $2{,}0\,\% = 0{,}020$.
**Sijoitus:** $P_\text{h} = 0{,}020 \cdot 200 \cdot 10^{6}\,\text{W} = 4{,}0 \cdot 10^{6}\,\text{W}$

$I = \dfrac{200 \cdot 10^{6}\,\text{W}}{200 \cdot 10^{3}\,\text{V}} = 1000\,\text{A}$

$R = \dfrac{4{,}0 \cdot 10^{6}\,\text{W}}{(1000\,\text{A})^2} = 4{,}0\,\Omega$
**Vastaus:** $4{,}0\,\Omega$. Vastauksessa on kaksi merkitsevää numeroa, koska luettu osuus $2{,}0\,\%$ on annettu kahdella.
**Järkevyys:** Tarkista toisella pisteellä. Jos jännite puolittuu arvoon $100\,\text{kV}$, virta kaksinkertaistuu ja häviöteho nelinkertaistuu. Silloin osuus on $4 \cdot 2{,}0\,\% = 8{,}0\,\%$. Käyrä antaa juuri tämän arvon kohdassa $100\,\text{kV}$. Muutaman ohmin resistanssi sopii noin sadan kilometrin voimajohdolle.

## fy7-8-L2-10
**Annettu:** aineistosta ([Fingrid – Suomen sähköjärjestelmä](https://www.fingrid.fi/kantaverkko/kehittaminen/suomen-sahkojarjestelma/), luettu 16. marraskuuta 2026) kantaverkon voimajohtojen jännitetasot ja pituudet sekä jakeluverkkojen jännitetasot; tehtävästä pätöteho $P = 200\,\text{MW}$, tehokerroin $\cos\varphi = 1$, pääjännitteet $U_{110} = 110\,\text{kV}$ ja $U_{400} = 400\,\text{kV}$ sekä yhden vaihejohtimen resistanssi $R = 4{,}0\,\Omega$
**Kysytty:** a) kantaverkon jännitetasot ja johtojen pituudet, jakeluverkkojen jännitetasot sekä suurimman ja pienimmän jännitteen suhde; b) vaihejohtimen virta $I$ kummallakin pääjännitteellä; c) häviöteho $P_\text{h}$ megawatteina kummallakin pääjännitteellä; d) tulosten vertailu, selitys ja kahden yksinkertaistuksen arviointi
**Periaate:** Kolmivaihejohdossa on kolme vaihejohdinta. Kun johto on tasaisesti kuormitettu, sen pätöteho on $P = \sqrt{3}\,UI\cos\varphi$. Tässä $U$ on pääjännite eli vaihejohtimien välinen jännite ja $I$ on yhden vaihejohtimen virta. Teho ja tehokerroin ovat kummallakin jännitteellä samat. Siksi virran suuruus riippuu vain jännitteestä.

Jokaisessa kolmesta vaihejohtimesta virta $I$ kulkee resistanssin $R$ läpi. Silloin johtimessa muuttuu sisäenergiaksi teho $RI^2$. Kolmessa johtimessa häviöteho on yhteensä $P_\text{h} = 3RI^2$. Siirtojännite ei ole johtimen resistanssin yli oleva jännite. Siksi lauseketta $U^2 : R$ ei voi käyttää.
**Kaava:** $$\begin{aligned} P &= \sqrt{3}\,U I \cos\varphi \\ I &= \frac{P}{\sqrt{3}\,U\cos\varphi} \\ P_\text{h} &= 3 R I^2 \\ &= 3R \cdot \frac{P^2}{3U^2\cos^2\varphi} \\ &= \frac{R P^2}{U^2\cos^2\varphi} \end{aligned}$$

Kun $\cos\varphi = 1$, $I = \dfrac{P}{\sqrt{3}\,U}$ ja $P_\text{h} = \dfrac{RP^2}{U^2}$
**Muunnokset:** $P = 200\,\text{MW} = 200 \cdot 10^{6}\,\text{W}$, $U_{110} = 110\,\text{kV} = 110 \cdot 10^{3}\,\text{V}$ ja $U_{400} = 400\,\text{kV} = 400 \cdot 10^{3}\,\text{V}$. Häviöteho muutetaan lopuksi megawateiksi, $1\,\text{MW} = 10^{6}\,\text{W}$.
**Sijoitus:** b) Virrat:

$I_{110} = \dfrac{200 \cdot 10^{6}\,\text{W}}{\sqrt{3} \cdot 110 \cdot 10^{3}\,\text{V}} = 1049{,}7\,\text{A}$

$I_{400} = \dfrac{200 \cdot 10^{6}\,\text{W}}{\sqrt{3} \cdot 400 \cdot 10^{3}\,\text{V}} = 288{,}7\,\text{A}$

c) Häviötehot:

$$\begin{aligned} P_{\text{h},110} &= \dfrac{4{,}0\,\Omega \cdot (200 \cdot 10^{6}\,\text{W})^2}{(110 \cdot 10^{3}\,\text{V})^2} \\ &= 1{,}322 \cdot 10^{7}\,\text{W} \\ &= 13{,}22\,\text{MW} \end{aligned}$$

$$\begin{aligned} P_{\text{h},400} &= \dfrac{4{,}0\,\Omega \cdot (200 \cdot 10^{6}\,\text{W})^2}{(400 \cdot 10^{3}\,\text{V})^2} \\ &= 1{,}000 \cdot 10^{6}\,\text{W} \\ &= 1{,}000\,\text{MW} \end{aligned}$$
**Kohta a):** Aineiston mukaan Suomen kantaverkossa on (tilanne vuonna 2025) $5400\,\text{km}$ $400\,\text{kV}$:n voimajohtoja, $1000\,\text{km}$ $220\,\text{kV}$:n voimajohtoja ja $7600\,\text{km}$ $110\,\text{kV}$:n voimajohtoja. Kantaverkon voimajohtojen jännitetasot ovat siis $400\,\text{kV}$, $220\,\text{kV}$ ja $110\,\text{kV}$. Aineisto mainitsee myös $320\,\text{km}$ HVDC-kaapeleita. Ne ovat suurjännitteisiä tasasähköyhteyksiä. Tämä tehtävä ei käsittele niitä.

Aineiston mukaan jakeluverkot toimivat jännitetasoilla $0{,}4$–$110\,\text{kV}$. Ne liittyvät kantaverkkoon tyypillisesti $110\,\text{kV}$:n verkon kautta. Kantaverkon suurin jännite on $400\,\text{kV} : 0{,}4\,\text{kV} = 1000$-kertainen jakeluverkkojen pienimpään jännitteeseen verrattuna. Jos sivua on päivitetty, lukemasi pituudet voivat olla erilaiset. Aineisto ei kerro, miksi kantaverkon jännitteet ovat näin suuria. Syy saadaan fysiikasta kohdissa b)–d).
**Kohta d):** Vertailu: Kun pääjännite on $110\,\text{kV}$, virta on noin $1050\,\text{A}$. Kun pääjännite on $400\,\text{kV}$, virta on noin $289\,\text{A}$. Virtojen suhde on jännitteiden suhde käänteisenä, $400 : 110 \approx 3{,}64$. Pääjännitteellä $110\,\text{kV}$ häviöteho on noin $13\,\text{MW}$ eli $6{,}6\,\%$ siirrettävästä tehosta. Pääjännitteellä $400\,\text{kV}$ häviöteho on noin $1{,}0\,\text{MW}$ eli $0{,}50\,\%$. Häviötehojen suhde on $13{,}2$. Se on jännitteiden suhteen neliö.

Selitys: Siirrettävä teho on sama, $P = \sqrt{3}\,UI$. Kun jännite on suurempi, riittää samassa suhteessa pienempi virta. Häviö syntyy johtimien resistanssissa, koska virta kulkee sen läpi. Häviöteho $P_\text{h} = 3RI^2$ riippuu virran neliöstä. Siksi häviöteho on kääntäen verrannollinen jännitteen neliöön, $P_\text{h} = RP^2 : U^2$.

Kääntäen verrannollinen tarkoittaa tässä, että häviöteho pienenee, kun jännite kasvaa. Energia, joka muuttuu johtimissa sisäenergiaksi, siirtyy lämpönä ympäristöön. Se ei tule käyttäjälle asti. Tämä selittää, miksi sähkö siirretään pitkät matkat kohdan a) satojen kilovolttien jännitteillä. Muuntajat laskevat jännitteen vasta lähempänä käyttäjää.

Mallissa on yksinkertaistuksia eli asioita, jotka on oletettu helpommiksi kuin ne todella ovat. Vastaukseen riittää kaksi. Ensimmäinen: resistanssi oletettiin kummallakin jännitteellä samaksi. Todellisissa eri jännitetasojen johdoissa johtimet ja johtojen pituudet ovat erilaisia. Siksi resistanssikin on eri. Suhde $13{,}2$ pätee vain, jos resistanssi on sama. Häviöteho on verrannollinen resistanssiin.

Esimerkiksi kaksi kertaa pidempi johto kaksinkertaistaa häviötehon. Toinen: tehokertoimeksi oletettiin $1$. Jos tehokerroin on pienempi, sama pätöteho vaatii suuremman virran. Silloin häviöt kasvavat kummallakin jännitteellä kertoimella $1 : \cos^2\varphi$. Esimerkiksi arvolla $\cos\varphi = 0{,}90$ kerroin on noin $1{,}23$. Häviöiden suhde ei muutu.

Kolmas: teho oletettiin vakioksi ja kuormitus tasaiseksi. Todellinen siirrettävä teho vaihtelee. Häviöteho riippuu tehon neliöstä, joten se vaihtelee vielä enemmän. Neljäs: mallissa on vain johtimien resistanssin häviöt. Jännitteen nostamiseen ja laskemiseen tarvitaan muuntajia, ja niissä on omat häviönsä.

Suurempi jännite vaatii myös johdolta paremman eristyksen. Siksi jännitettä ei kasvateta rajatta. Pienille tehoille ja lyhyille matkoille riittää pienempi jännite, kuten aineiston jakeluverkoissa. Johtopäätös pysyy silti samana: suuri siirtojännite pienentää virtaa ja häviöitä, jotka johtuvat resistanssista. Yksinkertaistukset vaikuttavat vain lukuarvoihin.
**Vastaus:** $13\,\text{MW}$ on häviöteho pääjännitteellä $110\,\text{kV}$ (tarkemmin $13{,}2\,\text{MW}$). Pääjännitteellä $400\,\text{kV}$ häviöteho on $1{,}0\,\text{MW}$. Virrat ovat $1050\,\text{A}$ ja $289\,\text{A}$. Häviötehoissa on kaksi merkitsevää numeroa, koska resistanssi $4{,}0\,\Omega$ on annettu kahdella. Virrat on annettu kolmella numerolla, koska niitä käytetään kohdassa c).
**Järkevyys:** Tarkista toista reittiä. Samat häviötehot saadaan kohdan b) virroista tehtävän yhtälöllä $P_\text{h} = 3RI^2$:

$P_{\text{h},110} = 3 \cdot 4{,}0\,\Omega \cdot (1049{,}7\,\text{A})^2 = 13{,}22\,\text{MW}$

$P_{\text{h},400} = 3 \cdot 4{,}0\,\Omega \cdot (288{,}7\,\text{A})^2 = 1{,}000\,\text{MW}$

Jännitteiden suhde on $400 : 110 = 3{,}64$. Sen neliö $13{,}2$ on häviötehojen suhde, kuten verrannollisuus $P_\text{h} \sim 1 : U^2$ vaatii. Yhden johtimen jännitehäviö on pääjännitteellä $110\,\text{kV}$ vain $RI = 4{,}0\,\Omega \cdot 1049{,}7\,\text{A} \approx 4{,}2\,\text{kV}$. Se on pieni siirtojännitteeseen verrattuna. Siirtojännite ei siis ole resistanssin yli oleva jännite. Kumpikin häviöteho on selvästi pienempi kuin siirrettävä teho $200\,\text{MW}$.

## fy7-8-L1-09
**Kysytty:** mitä mittari näyttää, kun kytkin suljetaan, kun se on kiinni ja kun se avataan
**Periaate:** Toisiokäämiin indusoituu eli syntyy jännite vain, kun sen läpi kulkeva magneettivuo muuttuu. Jännitteen suunta riippuu muutoksen suunnasta.
**Mallivastaus:** Sulkemisen hetkellä vuo kasvaa, joten mittari heilahtaa. Kun virta on vakio, vuo on vakio ja jännite on nolla. Avaamisen hetkellä vuo pienenee, joten neula heilahtaa vastakkaiseen suuntaan.

## fy7-8-L2-11
**Kysytty:** muutos, jolla akun ja muuntajan avulla saadaan toistuvasti toisiojännite
**Periaate:** Toisiokäämiin indusoituu eli syntyy jännite vain, kun sen läpi kulkeva magneettivuo muuttuu.
**Mallivastaus:** Kun elektroninen kytkin katkoo ensiövirtaa, vuo vuoroin kasvaa ja pienenee. Silloin toisiokäämiin syntyy toistuvasti jännite. Muissa muutoksissa virta ja vuo pysyvät vakioina.
