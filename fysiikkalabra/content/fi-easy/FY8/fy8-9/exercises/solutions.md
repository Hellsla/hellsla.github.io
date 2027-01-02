## fy8-9-L1-01
**Annettu:** alkuaktiivisuus $A_0 = 740\,\text{MBq}$, puoliintumisaika $T_{1/2} = 6{,}01\,\text{h}$, aika $t = 18{,}0\,\text{h}$

**Kysytty:** valmisteen aktiivisuus $A$ hetkellä $t$ megabecquereleinä

**Periaate:** Aktiivisuus on verrannollinen hajoamattomien ytimien määrään, $A = \lambda N$. Siksi se pienenee hajoamislain mukaan: jokainen puoliintumisaika puolittaa sen. Valmisteessa on valtavasti ytimiä, joten laki pätee tarkasti.

**Kaava:** $A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$

**Muunnokset:** Ei tarvita. Aika ja puoliintumisaika ovat molemmat tunteina, joten niiden suhde on pelkkä luku. Aktiivisuus saadaan samassa yksikössä kuin $A_0$.

**Sijoitus:** $A = 740\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{18{,}0\,\text{h} / 6{,}01\,\text{h}} = 740\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{2{,}9950} = 740\,\text{MBq} \cdot 0{,}12543 = 92{,}82\,\text{MBq}$

**Vastaus:** $92{,}8\,\text{MBq}$. Vastauksessa on kolme merkitsevää numeroa, koska puoliintumisajassa $6{,}01\,\text{h}$ ja ajassa $18{,}0\,\text{h}$ on kolme.

**Järkevyys:** Aikaa kului lähes tasan kolme puoliintumisaikaa. Siksi aktiivisuuden pitäisi olla noin kahdeksasosa alkuarvosta: $740\,\text{MBq} : 8 = 92{,}5\,\text{MBq}$. Tulos on hieman suurempi, koska kolmeen puoliintumisaikaan puuttuu vielä vähän.

## fy8-9-L1-02
**Annettu:** puoliintumisaika $T_{1/2} = 3{,}82\,\text{d}$, aika $t = 10{,}0\,\text{d}$, astiaan ei synny uutta radonia

**Kysytty:** hajoamattomien radonytimien osuus $\tfrac{N}{N_0}$ prosentteina

**Periaate:** Radonytimet hajoavat toisistaan riippumatta, ja ilmanäytteessä niitä on hyvin paljon. Siksi niiden määrä noudattaa hajoamislakia. Uutta radonia ei synny, joten määrä vain pienenee.

**Kaava:** $N = N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$, josta $\dfrac{N}{N_0} = \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$

**Muunnokset:** Ei tarvita. Aika ja puoliintumisaika ovat molemmat vuorokausina. Lopuksi osuus muutetaan prosenteiksi: $1 = 100\,\%$.

**Sijoitus:** $\dfrac{N}{N_0} = \left(\tfrac{1}{2}\right)^{10{,}0\,\text{d} / 3{,}82\,\text{d}} = \left(\tfrac{1}{2}\right)^{2{,}6178} = 0{,}16292 = 16{,}292\,\%$

**Vastaus:** $16{,}3\,\%$. Vastauksessa on kolme merkitsevää numeroa, koska puoliintumisajassa $3{,}82\,\text{d}$ ja ajassa $10{,}0\,\text{d}$ on kolme.

**Järkevyys:** Aikaa kului vähän yli kaksi ja puoli puoliintumisaikaa. Kahden jälkeen jäljellä olisi $25\,\%$ ja kolmen jälkeen $12{,}5\,\%$. Tulos on näiden välissä.

## fy8-9-L1-03
**Annettu:** cesium-137:n puoliintumisaika $T_{1/2} = 30{,}1\,\text{a}$

**Kysytty:** hajoamisvakio $\lambda$ yksikössä $\tfrac{1}{\text{a}}$

**Periaate:** Puoliintumisajan kohdalla hajoamattomia ytimiä on puolet. Hajoamislaissa $N = N_0 e^{-\lambda t}$ tämä tarkoittaa, että $e^{-\lambda T_{1/2}} = \tfrac{1}{2}$. Tästä saadaan hajoamisvakion ja puoliintumisajan yhteys.

**Kaava:** $$\begin{aligned} N &= N_0 e^{-\lambda t} \\ \tfrac{N_0}{2} &= N_0 e^{-\lambda T_{1/2}} \\ \lambda T_{1/2} &= \ln 2 \\ \lambda &= \dfrac{\ln 2}{T_{1/2}} \end{aligned}$$

**Muunnokset:** Ei tarvita. Kun puoliintumisaika on vuosina, hajoamisvakio saadaan suoraan yksikössä $\tfrac{1}{\text{a}}$.

**Sijoitus:** $\lambda = \dfrac{0{,}69315}{30{,}1\,\text{a}} = 0{,}023028\,\tfrac{1}{\text{a}}$

**Vastaus:** $0{,}0230\,\tfrac{1}{\text{a}}$. Vastauksessa on kolme merkitsevää numeroa, koska puoliintumisajassa $30{,}1\,\text{a}$ on kolme.

**Järkevyys:** Hajoamisvakio kertoo, että vuodessa hajoaa noin $2{,}3\,\%$ ytimistä. Silloin puolet hajoaa suunnilleen ajassa $0{,}69 : 0{,}023\,\tfrac{1}{\text{a}} \approx 30\,\text{a}$. Se täsmää puoliintumisaikaan.

## fy8-9-L1-04
**Annettu:** hajoamattomien ytimien määrä $N = 3{,}20 \cdot 10^{12}$, hajoamisvakio $\lambda = 4{,}17 \cdot 10^{-9}\,\tfrac{1}{\text{s}}$

**Kysytty:** lähteen aktiivisuus $A$ kilobecquereleinä

**Periaate:** Hajoamisvakio $\lambda$ on ytimen hajoamistodennäköisyys aikayksikköä kohti. Siksi $N$ ytimen joukossa tapahtuu keskimäärin $\lambda N$ hajoamista sekunnissa, kun $\lambda$ on yksikössä $\tfrac{1}{\text{s}}$. Tämä on aktiivisuus.

**Kaava:** $A = \lambda N$

**Muunnokset:** $1\,\text{Bq} = 1\,\tfrac{1}{\text{s}}$ ja $1\,\text{kBq} = 1000\,\text{Bq}$.

**Sijoitus:** $A = 4{,}17 \cdot 10^{-9}\,\tfrac{1}{\text{s}} \cdot 3{,}20 \cdot 10^{12} = 13\,344\,\tfrac{1}{\text{s}} = 13\,344\,\text{Bq} = 13{,}344\,\text{kBq}$

**Vastaus:** $13{,}3\,\text{kBq}$. Vastauksessa on kolme merkitsevää numeroa, koska ytimien määrässä ja hajoamisvakiossa on kolme.

**Järkevyys:** Arvio $4 \cdot 10^{-9} \cdot 3 \cdot 10^{12} = 1{,}2 \cdot 10^{4}$ on noin $12\,\text{kBq}$. Ytimiä on paljon, mutta koboltti-60 hajoaa hitaasti. Siksi vain pieni osa ytimistä hajoaa sekunnissa.

## fy8-9-L1-05
**Annettu:** alkuaktiivisuus $A_0 = 800\,\text{kBq}$, aktiivisuus $A = 200\,\text{kBq}$ ajan $t = 48{,}0\,\text{h}$ kuluttua

**Kysytty:** puoliintumisaika $T_{1/2}$ tunteina

**Periaate:** Aktiivisuus puolittuu jokaisen puoliintumisajan aikana, koska se on verrannollinen hajoamattomien ytimien määrään. Lasketaan, montako puoliintumisaikaa on kulunut ajassa $t$. Ketju $$

800\,\text{kBq} \to 400\,\text{kBq} \to 200\,\text{kBq}

$$ on kaksi puolittumista.

**Kaava:** $\dfrac{A}{A_0} = \left(\tfrac{1}{2}\right)^{t/T_{1/2}} = \tfrac{1}{4} = \left(\tfrac{1}{2}\right)^{2}$, joten $\tfrac{t}{T_{1/2}} = 2$ ja $T_{1/2} = \dfrac{t}{2}$

**Muunnokset:** Ei tarvita. Aika on tunteina, ja vastaus kysytään tunteina.

**Sijoitus:** $T_{1/2} = \dfrac{48{,}0\,\text{h}}{2} = 24{,}0\,\text{h}$

**Vastaus:** $24{,}0\,\text{h}$. Vastauksessa on kolme merkitsevää numeroa, koska ajassa $48{,}0\,\text{h}$ on kolme.

**Järkevyys:** Tarkistus hajoamislailla: $800\,\text{kBq} \cdot \left(\tfrac{1}{2}\right)^{48{,}0\,\text{h} / 24{,}0\,\text{h}} = 800\,\text{kBq} \cdot \tfrac{1}{4} = 200\,\text{kBq}$. Tulos on sama kuin tehtävässä.

## fy8-9-L1-06
**Kysytty:** mikä väite näytteen hajoamattomista ytimistä on oikein, kun $8{,}0\,\text{h}$ on kaksi puoliintumisaikaa ($T_{1/2} = 4{,}0\,\text{h}$).

**Periaate:** Joka puoliintumisajassa hajoaa puolet silloin jäljellä olevista ytimistä. Ei puolet alkuperäisistä. Hajoaminen ei pysähdy eikä nopeudu, koska ytimellä ei ole muistia. Sen todennäköisyys hajota pysyy samana.

**Mallivastaus:** Oikea väite on se, jonka mukaan jäljellä on neljäsosa ytimistä, koska kumpikin puoliintumisaika poistaa puolet silloin jäljellä olevista. Ensimmäisen $4{,}0\,\text{h}$:n jälkeen alkuperäisistä ytimistä on jäljellä $\tfrac{1}{2}$. Toisen jälkeen jäljellä on $\tfrac{1}{2} \cdot \tfrac{1}{2} = \tfrac{1}{4}$.

Väite, että kaikki ovat hajonneet, on virhe. Toinen puoliintumisaika poistaa vain puolet jäljelle jääneistä. Väite hajoamisen pysähtymisestä on väärin, koska jäljellä olevat ytimet hajoavat edelleen samalla todennäköisyydellä. Väite iän vaikutuksesta on väärin, koska ytimen todennäköisyys hajota ei riipu sen iästä.

## fy8-9-L1-07
**Annettu:** puoliintumisaika $T_{1/2} = 28{,}8\,\text{a}$, aika $t = 144\,\text{a}$

**Kysytty:** hajoamatta olevien ytimien osuus $\tfrac{N}{N_0}$ prosentteina

**Periaate:** Jokainen puoliintumisaika puolittaa hajoamattomien ytimien määrän. Siksi osuus on $\left(\tfrac{1}{2}\right)^{t/T_{1/2}}$.

**Kaava:** $\dfrac{N}{N_0} = \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$

**Muunnokset:** Ei tarvita. Aika ja puoliintumisaika ovat molemmat vuosina, joten niiden suhde on pelkkä luku. Lopuksi osuus muutetaan prosenteiksi kertomalla luvulla $100$.

**Sijoitus:** $\dfrac{N}{N_0} = \left(\tfrac{1}{2}\right)^{144\,\text{a} : 28{,}8\,\text{a}} = \left(\tfrac{1}{2}\right)^{5{,}00} = \tfrac{1}{32} = 0{,}03125 = 3{,}125\,\%$

**Vastaus:** $3{,}13\,\%$. Vastauksessa on kolme merkitsevää numeroa kuten annetuissa arvoissa.

**Järkevyys:** Viiden puoliintumisajan jälkeen osuus on puolitettu viisi kertaa: $$

\begin{aligned}

&100\,\% \!\to\! 50\,\% \!\to\! 25\,\% \!\to\! 12{,}5\,\% \\

&\!\to\! 6{,}25\,\% \!\to\! 3{,}125\,\%

\end{aligned}

$$. Näyte ei ole tyhjä, mutta siitä on jäljellä enää pieni osa.

## fy8-9-L1-08
**Annettu:** puoliintumisaika $T_{1/2} = 5{,}27\,\text{a}$, aktiivisuus $A = 0{,}100\,A_0$

**Kysytty:** aika $t$ vuosina

**Periaate:** Aktiivisuus noudattaa hajoamislakia, $A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$. Kysytty aika on eksponentissa. Siksi se ratkaistaan logaritmilla.

**Kaava:** $$\begin{aligned} \dfrac{A}{A_0} &= \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \\ \ln\dfrac{A_0}{A} &= \dfrac{t}{T_{1/2}} \ln 2 \\ t &= T_{1/2} \cdot \dfrac{\ln (A_0 / A)}{\ln 2} \end{aligned}$$

**Muunnokset:** Ei tarvita. Suhde $\tfrac{A_0}{A} = \tfrac{1}{0{,}100} = 10{,}0$ on pelkkä luku. Aika saadaan samassa yksikössä kuin puoliintumisaika eli vuosina.

**Sijoitus:** $t = 5{,}27\,\text{a} \cdot \dfrac{\ln 10{,}0}{0{,}69315} = 5{,}27\,\text{a} \cdot \dfrac{2{,}3026}{0{,}69315} = 5{,}27\,\text{a} \cdot 3{,}3219 = 17{,}51\,\text{a}$

**Vastaus:** $17{,}5\,\text{a}$. Vastauksessa on kolme merkitsevää numeroa kuten puoliintumisajassa $5{,}27\,\text{a}$.

**Järkevyys:** Kolmen puoliintumisajan jälkeen aktiivisuus on $\tfrac{1}{8} = 12{,}5\,\%$. Neljän jälkeen se on $\tfrac{1}{16} = 6{,}25\,\%$. Aika, jolloin aktiivisuus on $10\,\%$, on näiden välissä: $3{,}32$ puoliintumisaikaa eli $3{,}32 \cdot 5{,}27\,\text{a} \approx 17{,}5\,\text{a}$.

## fy8-9-L1-09
**Kysytty:** mikä neljästä $(t, A)$-kuvaajasta esittää näytteen aktiivisuutta, kun $A_0 = 800\,\text{kBq}$ ja $T_{1/2} = 2{,}0\,\text{h}$.
**Periaate:** Aktiivisuus on verrannollinen hajoamattomien ytimien määrään. Siksi se noudattaa hajoamislakia $A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$. Jokaisessa puoliintumisajassa aktiivisuus puolittuu, koska jäljellä olevista ytimistä hajoaa aina sama osuus. Siksi käyrä loivenee koko ajan eikä saavuta nollaa.
**Mallivastaus:** Oikea on kuvaaja C. Lasketaan aktiivisuus kahden puoliintumisajan eli hetken $t = 4{,}0\,\text{h}$ kohdalla.

$A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$

$A = 800\,\text{kBq} \cdot \left(\tfrac{1}{2}\right)^{2}$

$A = 200\,\text{kBq}$

Samoin hetkellä $2{,}0\,\text{h}$ aktiivisuus on $400\,\text{kBq}$, hetkellä $6{,}0\,\text{h}$ se on $100\,\text{kBq}$ ja hetkellä $8{,}0\,\text{h}$ se on $50\,\text{kBq}$. Kuvaajan C käyrä kulkee näiden pisteiden kautta ja loivenee koko ajan.

Kuvaajassa A aktiivisuus pienenee tasaisesti ja on nolla hetkellä $4{,}0\,\text{h}$. Siinä on oletettu, että loput ytimet hajoavat toisessa puoliintumisajassa. Kuvaajassa B käyrä kulkee pisteen $(2{,}0\,\text{h};\ 400\,\text{kBq})$ kautta, mutta jyrkkenee ja osuu nollaan. Siinä vanhat ytimet hajoaisivat todennäköisemmin, vaikka ytimellä ei ole muistia. Kuvaajan D käyrä on $A = A_0 e^{-t/T_{1/2}}$, jossa hajoamisvakioksi on otettu $\tfrac{1}{T_{1/2}}$.

Hetkellä $2{,}0\,\text{h}$ se antaa $800\,\text{kBq} \cdot e^{-1} \approx 294\,\text{kBq}$ eikä puolta alkuarvosta. Hajoamisvakio on $\lambda = \tfrac{\ln 2}{T_{1/2}}$.

**Kuvaajan lukeminen:** Jokaisesta kuvaajasta luettiin aktiivisuus hetkinä $2{,}0\,\text{h}$, $4{,}0\,\text{h}$ ja $6{,}0\,\text{h}$. Arvoja verrattiin hajoamislain arvoihin. Lisäksi katsottiin, loiveneeko käyrä ja jääkö se nollan yläpuolelle.

## fy8-9-L2-01
**Annettu:** jodi-131:n puoliintumisaika $T_{1/2} = 8{,}02\,\text{d}$

**Kysytty:** hajoamisvakio $\lambda$ yksikössä $10^{-6}\,\tfrac{1}{\text{s}}$

**Periaate:** Puoliintumisajan kohdalla $e^{-\lambda T_{1/2}} = \tfrac{1}{2}$, koska puolet ytimistä on hajonnut. Hajoamisvakio halutaan yksikössä $\tfrac{1}{\text{s}}$. Siksi puoliintumisaika muutetaan ensin sekunneiksi.

**Kaava:** $$\begin{aligned} N &= N_0 e^{-\lambda t} \\ \tfrac{N_0}{2} &= N_0 e^{-\lambda T_{1/2}} \\ \lambda T_{1/2} &= \ln 2 \\ \lambda &= \dfrac{\ln 2}{T_{1/2}} \end{aligned}$$

**Muunnokset:** $1\,\text{d} = 24 \cdot 3600\,\text{s} = 86\,400\,\text{s}$, joten $T_{1/2} = 8{,}02 \cdot 86\,400\,\text{s} = 692\,928\,\text{s}$.

**Sijoitus:** $\lambda = \dfrac{0{,}69315}{692\,928\,\text{s}} = 1{,}00032 \cdot 10^{-6}\,\tfrac{1}{\text{s}}$

**Vastaus:** $1{,}00 \cdot 10^{-6}\,\tfrac{1}{\text{s}}$. Vastauksessa on kolme merkitsevää numeroa, koska puoliintumisajassa $8{,}02\,\text{d}$ on kolme.

**Järkevyys:** Sekunnissa hajoaa noin miljoonasosa ytimistä. Vuorokaudessa hajoaa siis noin $8\,\%$ jäljellä olevista, koska $1 - e^{-86\,400 \cdot 10^{-6}} \approx 0{,}083$. Koska $0{,}917^{8} \approx 0{,}50$, kahdeksan vuorokauden jälkeen jäljellä on noin puolet. Se sopii puoliintumisaikaan $8{,}02\,\text{d}$.

## fy8-9-L2-02
**Annettu:** aktiivisuus $A = 37\,\text{kBq}$, amerikium-241:n puoliintumisaika $T_{1/2} = 433\,\text{a}$, $1\,\text{a} = 365{,}25\,\text{d}$

**Kysytty:** ytimien määrä $N$ yksikössä $10^{14}$

**Periaate:** Aktiivisuus on hajoamisvakion ja ytimien määrän tulo, $A = \lambda N$. Hajoamisvakio saadaan puoliintumisajasta. Aktiivisuus on hajoamisia sekunnissa, joten hajoamisvakion on oltava yksikössä $\tfrac{1}{\text{s}}$.

**Kaava:** $$\begin{aligned} A &= \lambda N \\ \lambda &= \dfrac{\ln 2}{T_{1/2}} \\ N &= \dfrac{A}{\lambda} \\ &= \dfrac{A\,T_{1/2}}{\ln 2} \end{aligned}$$

**Muunnokset:** $A = 37\,\text{kBq} = 37 \cdot 10^{3}\,\tfrac{1}{\text{s}}$ ja $T_{1/2} = 433 \cdot 365{,}25 \cdot 86\,400\,\text{s} = 1{,}36644 \cdot 10^{10}\,\text{s}$.

**Sijoitus:** $N = \dfrac{37 \cdot 10^{3}\,\tfrac{1}{\text{s}} \cdot 1{,}36644 \cdot 10^{10}\,\text{s}}{0{,}69315} = 7{,}294 \cdot 10^{14}$

**Vastaus:** $7{,}3 \cdot 10^{14}$ ydintä. Vastauksessa on kaksi merkitsevää numeroa, koska aktiivisuudessa $37\,\text{kBq}$ on kaksi.

**Järkevyys:** Hajoamisvakio on $\lambda = 5{,}07 \cdot 10^{-11}\,\tfrac{1}{\text{s}}$. Tulo $5{,}07 \cdot 10^{-11}\,\tfrac{1}{\text{s}} \cdot 7{,}29 \cdot 10^{14} \approx 3{,}7 \cdot 10^{4}\,\tfrac{1}{\text{s}}$ on annettu aktiivisuus. Ytimiä on paljon, koska pitkäikäinen amerikium hajoaa hitaasti. Massana tämä on vain noin $0{,}3\,\mu\text{g}$.

## fy8-9-L2-03
**Annettu:** alkuaktiivisuus $A_0 = 2{,}00\,\text{GBq}$, matkan kesto $t = 2\,\text{h}\ 30\,\text{min}$, fluori-18:n puoliintumisaika $T_{1/2} = 110\,\text{min}$

**Kysytty:** aktiivisuus $A$ perillä megabecquereleinä

**Periaate:** Aktiivisuus noudattaa hajoamislakia, koska se on verrannollinen hajoamattomien ytimien määrään. Aika ja puoliintumisaika on ilmaistava samassa yksikössä, jotta eksponentti on pelkkä luku.

**Kaava:** $A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$

**Muunnokset:** $t = 2\,\text{h}\ 30\,\text{min} = 2 \cdot 60\,\text{min} + 30\,\text{min} = 150\,\text{min}$ ja $A_0 = 2{,}00\,\text{GBq} = 2000\,\text{MBq}$.

**Sijoitus:** $A = 2000\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{150\,\text{min} / 110\,\text{min}} = 2000\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{1{,}3636} = 2000\,\text{MBq} \cdot 0{,}38860 = 777{,}20\,\text{MBq}$

**Vastaus:** $777\,\text{MBq}$. Vastauksessa on kolme merkitsevää numeroa, koska alkuaktiivisuudessa $2{,}00\,\text{GBq}$ ja puoliintumisajassa $110\,\text{min}$ on kolme.

**Järkevyys:** Matka kesti vähän yli yhden puoliintumisajan. Siksi aktiivisuuden pitäisi olla hieman alle puolet alkuarvosta eli alle $1000\,\text{MBq}$. Kahden puoliintumisajan jälkeen se olisi $500\,\text{MBq}$. Tulos on näiden välissä.

## fy8-9-L2-04
**Annettu:** alkumassa $m_0 = 5{,}00\,\text{mg}$, puoliintumisaika $T_{1/2} = 5{,}27\,\text{a}$, aika $t = 15{,}0\,\text{a}$

**Kysytty:** jäljellä olevan koboltti-60:n massa $m$ milligrammoina

**Periaate:** Jokaisella koboltti-60-ytimellä on sama massa. Siksi hajoamattoman koboltin massa on verrannollinen hajoamattomien ytimien määrään ja noudattaa samaa hajoamislakia kuin $N$.

**Kaava:** $$\begin{aligned} N &= N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \\ m &= N\,m_\text{ydin} \\ m_0 &= N_0\,m_\text{ydin} \\ m &= m_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \end{aligned}$$

**Muunnokset:** Ei tarvita. Aika ja puoliintumisaika ovat vuosina, ja massa saadaan milligrammoina.

**Sijoitus:** $m = 5{,}00\,\text{mg} \cdot \left(\tfrac{1}{2}\right)^{15{,}0\,\text{a} / 5{,}27\,\text{a}} = 5{,}00\,\text{mg} \cdot \left(\tfrac{1}{2}\right)^{2{,}8463} = 5{,}00\,\text{mg} \cdot 0{,}13905 = 0{,}69526\,\text{mg}$

**Vastaus:** $0{,}695\,\text{mg}$. Vastauksessa on kolme merkitsevää numeroa, koska alkumassassa $5{,}00\,\text{mg}$ ja puoliintumisajassa $5{,}27\,\text{a}$ on kolme.

**Järkevyys:** Aikaa kului vajaat kolme puoliintumisaikaa. Siksi massan pitäisi olla hieman yli kahdeksasosa alkuperäisestä: $5{,}00\,\text{mg} : 8 = 0{,}625\,\text{mg}$. Hajonneiden ytimien tilalle tulee nikkeli-60:tä, joten lähteen kokonaismassa ei juuri muutu.

## fy8-9-L2-05
**Annettu:** pulssimäärät $10\,\text{s}$:n jaksoissa taulukossa, tausta $8$ pulssia $10\,\text{s}$:n jaksossa

**Kysytty:** puoliintumisaika $T_{1/2}$ sekunteina

**Periaate:** Mittari laskee sekä näytteen että taustan pulsseja. Vain näytteen osuus pienenee hajoamislain mukaan, joten tausta vähennetään ensin. Mittauspisteet vaihtelevat satunnaisesti. Siksi puoliintumisaika luetaan kahden pisteen avulla, jotka ovat kaukana toisistaan.

**Kaava:** $$\begin{aligned} \dfrac{R}{R_0} &= \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \\ \ln\dfrac{R_0}{R} &= \dfrac{t}{T_{1/2}} \ln 2 \\ T_{1/2} &= \dfrac{t \ln 2}{\ln (R_0 / R)} \end{aligned}$$, missä $R_0$ ja $R$ ovat nettopulssimäärät

**Muunnokset:** a) Nettopulssimäärät ovat $291 - 8 = 283$, $250 - 8 = 242$, $204 - 8 = 196$, $178 - 8 = 170$, $143 - 8 = 135$, $126 - 8 = 118$, $103 - 8 = 95$, $90 - 8 = 82$, $72 - 8 = 64$, $66 - 8 = 58$ ja $51 - 8 = 43$ ($t = 0, 40, \ldots, 400\,\text{s}$). Aika on sekunteina kuten vastauksessakin, joten muita muunnoksia ei tarvita.

**Sijoitus:** b) Alussa $R_0 = 283$ ja kohdassa $t = 320\,\text{s}$ on $R = 64$. Suhde on $\tfrac{283}{64} = 4{,}42$. Se on hieman yli kaksi puoliintumisaikaa ($2^2 = 4$), ja $64$ on noin $23\,\%$ luvusta $283$. Siis $T_{1/2} = \dfrac{320\,\text{s} \cdot 0{,}69315}{\ln 4{,}42} = \dfrac{221{,}8\,\text{s}}{1{,}4865} = 149{,}2\,\text{s}$

**Vastaus:** $149\,\text{s}$ eli noin $150\,\text{s}$. Kahden pisteen arvion tarkkuus on noin $\pm 9\,\%$. Mitatun pulssimäärän $72$ vaihtelu on noin $\sqrt{72} \approx 8{,}5$ eli suhteessa nettomäärään $\tfrac{8{,}5}{64} \approx 13\,\%$. Puoliintumisaikaan se vaikuttaa jaettuna luvulla $\ln 4{,}42 \approx 1{,}5$.

**Järkevyys:** Alkuarvon puolikas on $\tfrac{283}{2} = 141{,}5$. Taulukossa nettopulssimäärä on $170$ hetkellä $120\,\text{s}$ ja $135$ hetkellä $160\,\text{s}$. Puolittuminen tapahtuu siis noin $150\,\text{s}$:n kohdalla. Se sopii tulokseen. Pisteet eivät ole tarkalleen käyrällä, koska pulssimäärät vaihtelevat satunnaisesti.

## fy8-9-L2-06
**Annettu:** taulukon pulssimäärät $10\,\text{s}$:n jaksoissa, tausta $20$ pulssia $10\,\text{s}$:n jaksossa, opiskelijan tulos $70\,\text{s}$

**Kysytty:** a) puoliintumisaika $T_{1/2}$ sekunteina, b) miksi opiskelijan tulos on liian suuri

**Periaate:** Vain näytteen aiheuttama nettopulssimäärä pienenee hajoamislain mukaan. Tausta pysyy samana koko mittauksen ajan. Siksi se pitää vähentää, ennen kuin etsii puolittumista.

**Kaava:** $$\begin{aligned} R &= R_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \\ R(2T_{1/2}) &= R_0 \left(\tfrac{1}{2}\right)^{2} \\ &= \dfrac{R_0}{4} \end{aligned}$$, missä $R_0$ ja $R$ ovat nettopulssimäärät

**Muunnokset:** Nettopulssimäärät ovat $200 - 20 = 180$, $148 - 20 = 128$, $108 - 20 = 88$, $84 - 20 = 64$, $65 - 20 = 45$, $50 - 20 = 30$ ja $43 - 20 = 23$ ($t = 0, 30, \ldots, 180\,\text{s}$). Muita muunnoksia ei tarvita: aika on sekunteina kuten vastauksessakin.

**Sijoitus:** a) Alussa $R_0 = 180$, ja sen neljäsosa on $\tfrac{180}{4} = 45$. Se saavutetaan hetkellä $t = 120\,\text{s}$, joten $2\,T_{1/2} = 120\,\text{s}$ ja $T_{1/2} = \dfrac{120\,\text{s}}{2} = 60\,\text{s}$.

**Vastaus:** $60\,\text{s}$, kaksi merkitsevää numeroa. Tarkistus: nettomäärä on puolittunut hetkeen $60\,\text{s}$ mennessä, koska silloin se on $88$ ja alkuarvon puolikas on $90$.

**Järkevyys:** a) Tulos $60\,\text{s}$ sopii taulukkoon: nettomäärä $88$ on lähellä alkuarvon puolikasta $90$.

**Selitys kohtaan b):** Opiskelija puolitti mitatun kokonaispulssimäärän $200$. Siitä $20$ pulssia on taustaa, ja tausta ei hajoa. Siksi kokonaismäärä ei puolitu samassa ajassa kuin nettomäärä: kun nettomäärä on $90$, kokonaismäärä on vielä $110$. Mitattu määrä saavuttaa arvon $100$ vasta myöhemmin, noin $70\,\text{s}$:n kohdalla. Siksi tulos on liian suuri.

Tausta hidastaa kokonaispulssimäärän pienenemistä ja siirtää kokonaismäärän puolittumisen myöhemmäksi.

## fy8-9-L2-07
**Annettu:** taustan pulssimäärien summa $80$ kymmenessä $10\,\text{s}$:n jaksossa, näytteen kanssa $340$ pulssia yhdessä $10\,\text{s}$:n jaksossa, jaksoja $n = 10$

**Kysytty:** nettopulssitaajuus $R$ pulsseina sekunnissa (ja a) taustan keskiarvo, c) suhteellinen vaihtelu)

**Periaate:** Mittari laskee sekä taustan että näytteen pulssit. Näytteen oma osuus saadaan, kun kokonaismäärästä vähennetään taustan keskiarvo. Pulssimäärä on satunnainen, ja sen vaihtelu on suunnilleen $\sqrt{N}$.

**Kaava:** Taustan keskiarvo $N_\text{tausta} = \dfrac{\text{summa}}{n}$, nettopulssimäärä $N_\text{netto} = N - N_\text{tausta}$ ja pulssitaajuus $R = \dfrac{N_\text{netto}}{\Delta t}$

**Muunnokset:** Jakson pituus on $\Delta t = 10\,\text{s}$. Pulssimäärä jaetaan kymmenellä, jotta saadaan pulsseja sekunnissa.

**Sijoitus:** a) Taustan pulssimäärien summa on $80$, joten keskiarvo on $N_\text{tausta} = \dfrac{80}{10} = 8{,}0$ pulssia $10\,\text{s}$:ssa. b) $N_\text{netto} = 340 - 8{,}0 = 332$ ja $R = \dfrac{332}{10\,\text{s}} = 33{,}2\,\tfrac{1}{\text{s}}$. c) Vaihtelu on $\sqrt{340} = 18{,}4$, joten suhteellinen vaihtelu on $\dfrac{18{,}4}{340} = 0{,}0542 = 5{,}4\,\%$. Pulssitaajuudessa sama vaihtelu on $18{,}4 : 10\,\text{s} \approx 1{,}8\,\tfrac{1}{\text{s}}$.

**Vastaus:** $33{,}2\,\tfrac{1}{\text{s}}$. Vastauksessa on kolme merkitsevää numeroa kuten nettopulssimäärässä $332$.

**Järkevyys:** Taustan vaihtelu $5$–$11$ pulssia tarkoittaa enintään noin $\pm 3$ pulssin poikkeamaa keskiarvosta $8{,}0$. Se on alle prosentti pulssimäärästä $340$. Näytteen oman pulssimäärän vaihtelu on noin $18$ pulssia. Näytteen mittauksen satunnaisuus hallitsee epävarmuutta, eikä taustan vaihtelu muuta nettotulosta merkittävästi.

## fy8-9-L2-08
**Annettu:** puoliintumisaika $T_{1/2} = 30\,\text{a}$ (tarkka arvo), laskeuma vuonna $1986$ ja tarkastelu vuonna $2026$; taulukon pitoisuudet ja kohdan a) tiedot opiskelija lukee aineistosta ([STUK – Ympäristön säteilyvalvonta Suomessa: Vuosiraportti 2024](https://www.julkari.fi/items/86968f39-ac37-47d6-90b7-068406ac016d), luettu 16. marraskuuta 2026)

**Kysytty:** a) mistä cesium-$137$ on peräisin; b) jäljellä oleva osuus $\dfrac{N}{N_0}$ prosentteina; c) miksi pitoisuudet vaihtelevat; d) miksi yhden näytteen tulosta ei voi käyttää kaikkien sienten tai koko alueen tuloksena

**Periaate:** Cesium-$137$ ei katoa ympäristöstä muuten kuin radioaktiivisesti hajoamalla. Siksi jäljellä oleva määrä noudattaa hajoamislakia. Jokainen puoliintumisaika puolittaa määrän. Ajan ei tarvitse olla puoliintumisajan monikerta. Ytimiä on valtavasti, joten laki kuvaa niiden määrää hyvin.

**Kaava:** $N = N_0 \left(\dfrac{1}{2}\right)^{t/T_{1/2}}$, josta jäljellä oleva osuus on $\dfrac{N}{N_0} = \left(\dfrac{1}{2}\right)^{t/T_{1/2}}$

**Muunnokset:** Kulunut aika on $t = 2026 - 1986 = 40\,\text{a}$. Aika ja puoliintumisaika ovat samassa yksikössä. Muuta muunnosta ei tarvita.

**Sijoitus:** $\dfrac{N}{N_0} = \left(\dfrac{1}{2}\right)^{40\,\text{a} : 30\,\text{a}} = \left(\dfrac{1}{2}\right)^{1{,}333} = 0{,}3969 = 39{,}69\,\%$

**Kohta a):** Aineiston mukaan Suomen ympäristön ihmisen tekemät radioaktiiviset aineet ovat pääosin peräisin vuoden $1986$ Tšernobylin onnettomuudesta ja ilmakehässä tehdyistä ydinasekokeista $1950$- ja $1960$-luvuilla. Ennen vuotta $1986$ laskeuman cesium-$137$ oli peräisin ydinasekokeista. Sen jälkeen se oli pääosin peräisin Tšernobylistä. Aineisto kertoo myös, että marjoissa, järvikaloissa, sienissä ja riistassa on yhä Tšernobylin cesiumia. Määrät ovat pienentyneet tasaisesti.

**Kohta c):** Tämä on ratkaisun oma perustelu, ei aineiston väite. Aineistosta tiedetään vain, että Tampereen seutu kuuluu Tšernobylin suurimman laskeuman alueeseen. Laskeuma levisi epätasaisesti. Sen määrä riippui siitä, missä satoi keväällä $1986$, kun radioaktiivinen pilvi kulki ohi. Maaperän laatu vaikuttaa siihen, kuinka syvälle cesium on painunut ja kuinka hyvin kasvit ja sienet voivat ottaa sitä.

Sienilajeilla on rihmasto eri syvyydellä, joten ne saavat cesiumia eri määrän. Siksi sama laskeuma voi tuottaa sienten pitoisuuksiin kymmenien kertojen eroja.

**Kohta d):** Yhden näytteen tulos on vain yksi arvo koko tulosjoukosta. Taulukossa Tampereen $13$ näytteen pitoisuudet ovat $3{,}5$–$670\,\text{Bq/kg}$. Yksi näyte voi siis osua melkein mihin tahansa tälle välille. Suurin ja pienin arvo eroavat noin $190$-kertaisesti, koska $670 : 3{,}5 = 191$. Pitoisuus riippuu lajista ja paikasta. Näytteitä on usein vähän: Rovaniemeltä vain $2$. Pienessä näytejoukossa sattuma vaikuttaa paljon.

Mittauksella on myös oma epävarmuutensa. Lisäksi hajoaminen on satunnaista, joten tulos vaihtelee mittauksesta toiseen. Luotettava arvio vaatii monta näytettä samasta lajista ja paikasta.

**Vastaus:** $40\,\%$ on jäljellä (tarkemmin $39{,}7\,\%$). Vastauksessa on kaksi merkitsevää numeroa, koska todellinen puoliintumisaika on $30{,}1\,\text{a}$ ja $30\,\text{a}$ on pyöristys.

**Järkevyys:** Neljäkymmentä vuotta on vähän yli yksi puoliintumisaika ($30\,\text{a}$), mutta alle kaksi ($60\,\text{a}$). Jäljellä pitää siis olla alle $50\,\%$ ja yli $25\,\%$. Tulos $40\,\%$ on tällä välillä. Se sopii aineiston tietoon: cesium on yhä mitattavissa, mutta sen määrä on pienentynyt.

## fy8-9-L3-01
**Annettu:** näytteen aktiivisuus on $38{,}0\,\%$ elävän puun aktiivisuudesta grammaa hiiltä kohti, hiili-14:n puoliintumisaika $T_{1/2} = 5700\,\text{a}$

**Kysytty:** puun kuolemasta kulunut aika $t$ vuosina

**Periaate:** Elävässä puussa hiili-14:n osuus pysyy vakiona. Kuolinhetkellä aktiivisuus grammaa kohti oli siis sama kuin elävässä puussa. Sen jälkeen aktiivisuus on pienentynyt hajoamislain mukaan. Kun osuus $\tfrac{A}{A_0}$ tunnetaan, kulunut aika ratkaistaan eksponentista logaritmin avulla.

**Kaava:** $$\begin{aligned} \dfrac{A}{A_0} &= \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \\ \ln\dfrac{A_0}{A} &= \dfrac{t}{T_{1/2}} \ln 2 \\ t &= T_{1/2} \cdot \dfrac{\ln (A_0 / A)}{\ln 2} \end{aligned}$$

**Muunnokset:** Ei tarvita. Suhde $\tfrac{A_0}{A} = \tfrac{100\,\%}{38{,}0\,\%}$ on pelkkä luku, ja aika saadaan samassa yksikössä kuin puoliintumisaika eli vuosina.

**Sijoitus:** $t = 5700\,\text{a} \cdot \dfrac{\ln 2{,}6316}{0{,}69315} = 5700\,\text{a} \cdot \dfrac{0{,}96758}{0{,}69315} = 5700\,\text{a} \cdot 1{,}3959 = 7957\,\text{a}$

**Vastaus:** $7960\,\text{a}$ eli noin $7{,}96 \cdot 10^{3}\,\text{a}$. Vastauksessa on kolme merkitsevää numeroa, koska osuudessa $38{,}0\,\%$ on kolme.

**Järkevyys:** Yhden puoliintumisajan jälkeen aktiivisuutta olisi $50\,\%$ ja kahden jälkeen $25\,\%$. Osuus $38\,\%$ on näiden välissä, joten iän pitää olla $5700$–$11\,400$ vuotta. Tulos $1{,}40$ puoliintumisaikaa sopii tähän.

## fy8-9-L3-02
**Annettu:** pulssitaajuus alussa $820$ pulssia minuutissa ja $t = 10{,}0\,\text{min}$ myöhemmin $230$ pulssia minuutissa, taustasäteily $30$ pulssia minuutissa

**Kysytty:** puoliintumisaika $T_{1/2}$ minuutteina

**Periaate:** Mittari laskee sekä näytteen että ympäristön säteilyä. Vain näytteen osuus on verrannollinen sen aktiivisuuteen ja pienenee hajoamislain mukaan. Siksi tausta vähennetään ensin. Taustan oletetaan pysyvän samana koko mittauksen ajan.

**Kaava:** $$\begin{aligned} \dfrac{R_1}{R_0} &= \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \\ \ln\dfrac{R_0}{R_1} &= \dfrac{t}{T_{1/2}} \ln 2 \\ T_{1/2} &= \dfrac{t \ln 2}{\ln (R_0 / R_1)} \end{aligned}$$, missä $R_0$ ja $R_1$ ovat näytteen nettopulssitaajuudet

**Muunnokset:** Yksikkömuunnoksia ei ole. Pulssitaajuuksien suhde on pelkkä luku, ja aika on minuutteina. Nettopulssitaajuudet: $R_0 = 820 - 30 = 790$ ja $R_1 = 230 - 30 = 200$ pulssia minuutissa.

**Sijoitus:** $T_{1/2} = \dfrac{10{,}0\,\text{min} \cdot 0{,}69315}{\ln (790 : 200)} = \dfrac{6{,}9315\,\text{min}}{\ln 3{,}95} = \dfrac{6{,}9315\,\text{min}}{1{,}3737} = 5{,}0458\,\text{min}$

**Vastaus:** $5{,}05\,\text{min}$. Vastauksessa on kolme merkitsevää numeroa, koska ajassa $10{,}0\,\text{min}$ on kolme.

**Järkevyys:** Nettopulssitaajuus pieneni arvosta $790$ arvoon $200$ eli lähes neljäsosaan. Siksi $10\,\text{min}$ on vähän alle kaksi puoliintumisaikaa ja puoliintumisaika on vähän yli $5\,\text{min}$. Ilman taustan vähentämistä suhde olisi $820 : 230 = 3{,}57$, ja puoliintumisaika olisi virheellisesti noin $5{,}5\,\text{min}$.

## fy8-9-L3-03
**Annettu:** aktiivisuudet aluksi yhtä suuret $A_\text{I,0} = A_\text{Cs,0} = A_0$, jodi-131:n puoliintumisaika $8{,}02\,\text{d}$, cesium-137:n $30{,}1\,\text{a}$, aika $t = 30{,}0\,\text{d}$, $1\,\text{a} = 365{,}25\,\text{d}$

**Kysytty:** jodi-131:n osuus kokonaisaktiivisuudesta prosentteina

**Periaate:** Kumpikin isotooppi hajoaa omalla puoliintumisajallaan toisesta riippumatta, ja kummankin aktiivisuus noudattaa hajoamislakia. Kokonaisaktiivisuus on niiden summa. Alkuaktiivisuudet ovat yhtä suuret, joten $A_0$ supistuu osuudesta pois.

**Kaava:** $$\begin{aligned} A_\text{I} &= A_0 \left(\tfrac{1}{2}\right)^{t/T_\text{I}} \\ A_\text{Cs} &= A_0 \left(\tfrac{1}{2}\right)^{t/T_\text{Cs}} \\ p &= \dfrac{A_\text{I}}{A_\text{I} + A_\text{Cs}} \\ &= \dfrac{\left(\tfrac{1}{2}\right)^{t/T_\text{I}}}{\left(\tfrac{1}{2}\right)^{t/T_\text{I}} + \left(\tfrac{1}{2}\right)^{t/T_\text{Cs}}} \end{aligned}$$, kun $A_0$ supistuu

**Muunnokset:** $T_\text{Cs} = 30{,}1\,\text{a} = 30{,}1 \cdot 365{,}25\,\text{d} = 10\,994\,\text{d}$, jotta kaikki ajat ovat vuorokausina.

**Sijoitus:** $\left(\tfrac{1}{2}\right)^{30{,}0\,\text{d} / 8{,}02\,\text{d}} = \left(\tfrac{1}{2}\right)^{3{,}7406} = 0{,}074809$ ja $\left(\tfrac{1}{2}\right)^{30{,}0\,\text{d} / 10\,994\,\text{d}} = \left(\tfrac{1}{2}\right)^{0{,}0027288} = 0{,}99811$, joten $p = \dfrac{0{,}074809}{0{,}074809 + 0{,}99811} = \dfrac{0{,}074809}{1{,}07292} = 0{,}069725 = 6{,}9725\,\%$

**Vastaus:** $6{,}97\,\%$. Vastauksessa on kolme merkitsevää numeroa, koska puoliintumisajoissa ja ajassa $30{,}0\,\text{d}$ on kolme.

**Järkevyys:** Kuukaudessa kuluu lähes neljä jodin puoliintumisaikaa. Siksi jodin aktiivisuus on pudonnut alle kymmenesosaan, mutta cesiumin aktiivisuus on lähes ennallaan. Jodin osuuden on siis oltava alle $10\,\%$ mutta yli nollan, kuten tulos on. Siksi onnettomuuden jälkeen jodi on suuri ongelma ensimmäiset viikot ja cesium vuosikymmeniä.

## fy8-9-L3-04
**Annettu:** lyhytikäisen nuklidin $T_{1/2} = 6{,}0\,\text{h}$, kokonaisaktiivisuus taulukossa, $A = A_1 + A_2$

**Kysytty:** a) pitkäikäisen nuklidin puoliintumisaika vuorokausina, b) sen alkuaktiivisuus ja lyhytikäisen osuus alussa, c) $6{,}0\,\text{h}$:n tarkistus

**Periaate:** Kumpikin nuklidi hajoaa oman hajoamislakinsa mukaan, ja kokonaisaktiivisuus on niiden summa. Lyhytikäisen aktiivisuus on viimeisissä mittauksissa pudonnut lähes nollaan: hetkeen $96\,\text{h}$ mennessä on kulunut $\tfrac{96}{6{,}0} = 16$ puoliintumisaikaa, ja $\left(\tfrac{1}{2}\right)^{16} \approx 1{,}5 \cdot 10^{-5}$. Siksi myöhäiset pisteet kuvaavat vain pitkäikäistä nuklidia.

**Kaava:** $$\begin{aligned} A_2(t_1) &= A_2(0) \left(\tfrac{1}{2}\right)^{t_1/T_2} \\ A_2(t_2) &= A_2(0) \left(\tfrac{1}{2}\right)^{t_2/T_2} \\ \dfrac{A_2(t_2)}{A_2(t_1)} &= \left(\tfrac{1}{2}\right)^{(t_2 - t_1)/T_2} \\ \ln \dfrac{A_2(t_1)}{A_2(t_2)} &= \dfrac{t_2 - t_1}{T_2} \ln 2 \\ T_2 &= \dfrac{(t_2 - t_1) \ln 2}{\ln \left(A_2(t_1) / A_2(t_2)\right)} \end{aligned}$$

**Muunnokset:** Pisteet $t_1 = 96\,\text{h}$ ja $t_2 = 168\,\text{h}$ ovat $\Delta t = 72\,\text{h}$ päässä toisistaan. Tulos muutetaan vuorokausiksi jakamalla luvulla $24\,\tfrac{\text{h}}{\text{d}}$.

**Sijoitus:** a) $A(96\,\text{h}) = 71{,}2\,\text{MBq}$ ja $A(168\,\text{h}) = 32{,}8\,\text{MBq}$, joten $T_2 = \dfrac{72\,\text{h} \cdot 0{,}69315}{\ln (71{,}2 : 32{,}8)} = \dfrac{49{,}907\,\text{h}}{0{,}7752} = 64{,}38\,\text{h} = \dfrac{64{,}38\,\text{h}}{24\,\text{h/d}} = 2{,}683\,\text{d}$. b) Aktiivisuus hetkellä $t = 0$ on $A_2(0) = 71{,}2\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{-96/64{,}38} = 71{,}2\,\text{MBq} \cdot 2^{1{,}491} = 71{,}2\,\text{MBq} \cdot 2{,}811 = 200\,\text{MBq}$. Kokonaisaktiivisuus alussa on $1000\,\text{MBq}$, joten lyhytikäisen aktiivisuus on $$

\begin{aligned}

&1000\,\text{MBq} - 200\,\text{MBq} \\

&= 800\,\text{MBq}

\end{aligned}

$$ eli $80\,\%$ kokonaisaktiivisuudesta. c) Hetkellä $12\,\text{h}$ pitkäikäisen aktiivisuus on $200\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{12/64{,}38} = 200\,\text{MBq} \cdot 0{,}879 = 175{,}8\,\text{MBq}$. Lyhytikäisen aktiivisuus on silloin $$

\begin{aligned}

&376\,\text{MBq} - 175{,}8\,\text{MBq} \\

&= 200{,}2\,\text{MBq}

\end{aligned}

$$. Alkuaktiivisuus $800\,\text{MBq}$ on puolittunut kaksi kertaa ($12\,\text{h} = 2 \cdot 6{,}0\,\text{h}$): $\tfrac{800\,\text{MBq}}{4} = 200\,\text{MBq}$. Se täsmää.

**Vastaus:** noin $2{,}7\,\text{d}$.

**Järkevyys:** Tulos $2{,}68\,\text{d} = 64{,}4\,\text{h}$ on paljon pidempi kuin $6{,}0\,\text{h}$, kuten tehtävä vaatii. Toisella pisteparilla tulos pysyy lähes samana: $A(120\,\text{h}) = 55{,}9\,\text{MBq}$ ja $A(168\,\text{h}) = 32{,}8\,\text{MBq}$ antavat $T_2 = \tfrac{48\,\text{h} \cdot 0{,}69315}{\ln 1{,}704} = 62{,}4\,\text{h} \approx 2{,}6\,\text{d}$. Se on lähellä tulosta, kun otetaan huomioon mittauspisteiden satunnainen vaihtelu.

## fy8-9-L3-05
**Annettu:** kehon jodi-131-aktiivisuus taulukossa ($400\,\text{MBq} \to 65{,}5\,\text{MBq}$ kahdeksassa vuorokaudessa), fysikaalinen puoliintumisaika $T_\text{fys} = 8{,}02\,\text{d}$, $\lambda_\text{eff} = \lambda_\text{fys} + \lambda_\text{bio}$

**Kysytty:** a) efektiivinen puoliintumisaika $T_\text{eff}$, b) biologinen puoliintumisaika $T_\text{bio}$ vuorokausina, c) jäljellä oleva osuus pelkällä fysikaalisella hajoamisella ja se, kumpi prosessi pienentää aktiivisuutta nopeammin

**Periaate:** Mitattu aktiivisuus pienenee hajoamislain mukaan efektiivisellä puoliintumisajalla, koska sekä hajoaminen että poistuminen vähentävät kehon jodia. Jäljelle jäävät osuudet $e^{-\lambda_\text{fys} t}$ ja $e^{-\lambda_\text{bio} t}$ kerrotaan keskenään. Siksi hajoamisvakiot lasketaan yhteen, ja kaava $\lambda = \tfrac{\ln 2}{T_{1/2}}$ antaa puoliintumisajat. Biologinen vakio saadaan, kun kokonaisvakiosta vähennetään fysikaalinen vakio.

**Kaava:** $$\begin{aligned} A &= A_0 \left(\tfrac{1}{2}\right)^{t/T_\text{eff}} \\ \ln \dfrac{A_0}{A} &= \dfrac{t}{T_\text{eff}} \ln 2 \\ T_\text{eff} &= \dfrac{t \ln 2}{\ln (A_0 / A)} \\ \lambda_\text{eff} &= \lambda_\text{fys} + \lambda_\text{bio} \\ \dfrac{\ln 2}{T_\text{eff}} &= \dfrac{\ln 2}{T_\text{fys}} + \dfrac{\ln 2}{T_\text{bio}} \\ \dfrac{1}{T_\text{bio}} &= \dfrac{1}{T_\text{eff}} - \dfrac{1}{T_\text{fys}} \end{aligned}$$

**Muunnokset:** Kaikki ajat ovat vuorokausina, joten yksikkömuunnoksia ei tarvita. Kun yhtälö $\lambda = \tfrac{\ln 2}{T_{1/2}}$ jaetaan luvulla $\ln 2$, saadaan $\tfrac{1}{T_\text{bio}} = \tfrac{1}{T_\text{eff}} - \tfrac{1}{T_\text{fys}}$.

**Sijoitus:** a) $T_\text{eff} = \dfrac{8{,}0\,\text{d} \cdot 0{,}69315}{\ln (400 : 65{,}5)} = \dfrac{5{,}545\,\text{d}}{1{,}8092} = 3{,}065\,\text{d}$. b) $\dfrac{1}{T_\text{bio}} = \dfrac{1}{3{,}065\,\text{d}} - \dfrac{1}{8{,}02\,\text{d}} = 0{,}3263\,\tfrac{1}{\text{d}} - 0{,}1247\,\tfrac{1}{\text{d}} = 0{,}2016\,\tfrac{1}{\text{d}}$, joten $T_\text{bio} = \dfrac{1}{0{,}2016\,\tfrac{1}{\text{d}}} = 4{,}96\,\text{d}$. c) Pelkällä hajoamisella jäljellä olisi $100\,\% \cdot \left(\tfrac{1}{2}\right)^{8{,}0/8{,}02} = 100\,\% \cdot 0{,}5008 = 50{,}1\,\%$. Mitattu osuus on $\tfrac{65{,}5}{400} = 16{,}4\,\%$. Kumpikin prosessi vaikuttaa kaikkiin ytimiin. Nopeampi prosessi on se, jonka hajoamisvakio on suurempi: $\lambda_\text{bio} = \tfrac{0{,}69315}{4{,}96\,\text{d}} = 0{,}140\,\tfrac{1}{\text{d}}$ ja $\lambda_\text{fys} = \tfrac{0{,}69315}{8{,}02\,\text{d}} = 0{,}0864\,\tfrac{1}{\text{d}}$.

**Vastaus:** $T_\text{bio} = 4{,}96\,\text{d}$. Vastauksessa on kolme merkitsevää numeroa kuten taulukon arvoissa.

**Järkevyys:** Biologinen puoliintumisaika on lyhyempi kuin fysikaalinen. Siksi poistuminen on nopeampi prosessi, ja efektiivinen aika on lyhyempi kuin kumpikaan: $3{,}07\,\text{d} < 4{,}96\,\text{d} < 8{,}02\,\text{d}$. Tarkistus: $\lambda_\text{eff} = \tfrac{0{,}69315}{3{,}065\,\text{d}} = 0{,}2262\,\tfrac{1}{\text{d}}$ ja $$

\begin{aligned}

\lambda_\text{fys} + \lambda_\text{bio} &= 0{,}0864\,\tfrac{1}{\text{d}} + 0{,}1398\,\tfrac{1}{\text{d}} \\

&= 0{,}2262\,\tfrac{1}{\text{d}}

\end{aligned}

$$. Kohdan c) perusteella biologinen poistuminen pienentää kehon jodi-131-aktiivisuutta nopeammin kuin fysikaalinen hajoaminen, koska $\lambda_\text{bio} > \lambda_\text{fys}$. Yhdessä ne jättävät jäljelle vain $16{,}4\,\%$ eikä pelkän hajoamisen $50{,}1\,\%$.

## fy8-9-L2-09
**Annettu:** taustasäteily $5$ pulssia $10\,\text{s}$:n jaksossa; kuvasta luettuna $y_0 = 380$ pulssia hetkellä $t_0 = 0$ ja $y_1 = 58$ pulssia hetkellä $t_1 = 200\,\text{s}$.

**Kysytty:** puoliintumisaika $T_{1/2}$ sekunteina.

**Periaate:** Vain näytteen pulssit pienenevät hajoamislain mukaan, joten tausta $B$ vähennetään ensin. Nettopulssimäärä noudattaa samaa lakia kuin aktiivisuus: $y_\text{netto} = (y_0 - B) \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$.

**Kuvaajan lukeminen:** Kuvan pisteistä luettiin pulssimäärät kohdista $t = 0$ ja $t = 200\,\text{s}$: noin $380$ ja $58$. Pisteet eivät ole tarkasti käyrällä satunnaisen vaihtelun vuoksi, joten luvut ovat vain likiarvoja, ja vastaus hyväksytään $2\,\%$:n tarkkuudella. Se erottaa tuloksen vielä taustaa vähentämättä saatavasta $73{,}7\,\text{s}$:sta.

**Kaava:** $$\begin{aligned} y_1 - B &= (y_0 - B) \left(\tfrac{1}{2}\right)^{t_1/T_{1/2}} \\ \ln \dfrac{y_0 - B}{y_1 - B} &= \dfrac{t_1}{T_{1/2}} \ln 2 \\ T_{1/2} &= \dfrac{t_1 \ln 2}{\ln\left(\dfrac{y_0 - B}{y_1 - B}\right)} \end{aligned}$$

**Muunnokset:** Aika on jo sekunteina, joten muunnoksia ei tarvita.

**Sijoitus:** Nettopulssit ovat $y_0 - B = 380 - 5 = 375$ ja $y_1 - B = 58 - 5 = 53$. Siis $T_{1/2} = \dfrac{200\,\text{s} \cdot 0{,}69315}{\ln \dfrac{375}{53}} = \dfrac{138{,}63\,\text{s}}{1{,}9567} = 70{,}85\,\text{s}$

**Vastaus:** noin $71\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten pulssimäärässä $58$. Myös $70{,}9$ käy. Pulssimäärä $58$ vaihtelee satunnaisesti noin $\sqrt{58} \approx 8$ pulssia. Siksi puoliintumisajan epävarmuus on noin $\pm 5\,\text{s}$.

**Järkevyys:** Netto putosi $375 \to 53$, eli noin kolme puolitusta ($375 : 8 \approx 47$), joten $T_{1/2} \approx 200\,\text{s} : 2{,}8 \approx 71\,\text{s}$. Ilman taustan vähennystä saataisiin $\tfrac{200\,\text{s} \cdot 0{,}69315}{\ln \dfrac{380}{58}} = 73{,}7\,\text{s}$, liian pitkä aika, koska tausta ei hajoa.

## fy8-9-L2-10
**Annettu:** kuvaajasta luettuna alkuaktiivisuus $A_0 = 720\,\text{kBq}$ hetkellä $t = 0$.

**Kysytty:** hajoamisvakio $\lambda$ yksikössä $\tfrac{1}{\text{h}}$.

**Periaate:** Puoliintumisajan kuluttua aktiivisuus on puolet alkuarvosta, ja hajoamisvakio ja puoliintumisaika liittyvät yhtälöllä $\lambda T_{1/2} = \ln 2$, koska $e^{-\lambda T_{1/2}} = \tfrac{1}{2}$.

**Kuvaajan lukeminen:** Puolikas alkuarvosta on $\tfrac{720\,\text{kBq}}{2} = 360\,\text{kBq}$. Käyrä on tällä korkeudella kohdassa $t = 5{,}0\,\text{h}$, joten $T_{1/2} = 5{,}0\,\text{h}$.

**Kaava:** $\lambda = \dfrac{\ln 2}{T_{1/2}}$

**Muunnokset:** Aika on tunteina ja vastaus halutaan yksikössä $\tfrac{1}{\text{h}}$, joten muunnoksia ei tarvita.

**Sijoitus:** $\lambda = \dfrac{0{,}69315}{5{,}0\,\text{h}} = 0{,}1386\,\tfrac{1}{\text{h}}$

**Vastaus:** $0{,}14\,\tfrac{1}{\text{h}}$, kaksi merkitsevää numeroa kuten luetussa puoliintumisajassa $5{,}0\,\text{h}$.

**Järkevyys:** Tunnissa jäljelle jää $\left(\tfrac{1}{2}\right)^{1/5{,}0} \approx 0{,}871$ ytimistä (noin $13\,\%$ hajoaa), joten viidessä tunnissa jäljelle jää $0{,}871^{5} \approx 0{,}50$ eli puolet. Se täsmää luetun puoliintumisajan kanssa.


## fy8-9-L2-11
**Kysytty:** K-40:n aktiivisuuden $A$ suuruusluokka kehossa becquereleinä.
**Periaate:** Aktiivisuus on hajoamisten lukumäärä sekunnissa, $A = \lambda N$, jossa $N$ on radioaktiivisten ytimien lukumäärä ja $\lambda = \ln 2/T_{1/2}$ on hajoamisvakio. Ytimien lukumäärä saadaan massasta ja moolimassasta.
**Mallivastaus:** Arvio tehdään ensin päässä ja tarkistetaan sitten tarkemmalla laskulla.

**Oletukset.** Kaliumin massa $m = 140\,\text{g}$ (annettu; järkevä väli $100\ldots180\,\text{g}$). K-40:n osuus $0{,}0117\,\% = 1{,}17\cdot10^{-4}$ ja puoliintumisaika $T_{1/2} = 1{,}25\cdot10^{9}\,\text{a}$ (annettu). Moolimassa $M = 39{,}1\,\text{g/mol}$ (annettu), Avogadron vakio $N_\text{A} = 6{,}022\cdot10^{23}\,\text{mol}^{-1}$ (MAFY). Yksikkömuunnos $1\,\text{a} = 3{,}156\cdot10^{7}\,\text{s}$, joten $T_{1/2} = 3{,}95\cdot10^{16}\,\text{s}$.

**Kaava symbolein.** $N = 1{,}17\cdot10^{-4} \cdot \dfrac{m}{M}\,N_\text{A}$, $\lambda = \dfrac{\ln 2}{T_{1/2}}$ ja $A = \lambda N$.

**Arvio päässä.** $$\begin{aligned}
N &\approx 3{,}6 \cdot 6\cdot10^{23} \cdot 10^{-4} \\
&\approx 2\cdot10^{20} \\
\lambda &\approx \dfrac{0{,}7}{4\cdot10^{16}\,\text{s}} \\
&\approx 2\cdot10^{-17}\,\text{s}^{-1} \\
A &\approx 2\cdot10^{20} \cdot 2\cdot10^{-17}\,\text{s}^{-1} \\
&= 4\cdot10^{3}\,\text{Bq}
\end{aligned}$$

Siis noin $10^{4}\,\text{Bq}$.

**Tarkempi lasku.** $$\begin{aligned}
N &= 1{,}17\cdot10^{-4} \cdot \dfrac{m}{M}\,N_\text{A} \\
&= 1{,}17\cdot10^{-4} \\
&\cdot \dfrac{140\,\text{g}}{39{,}1\,\text{g/mol}} \\
&\cdot 6{,}022\cdot10^{23}\,\text{mol}^{-1} \\
&= 2{,}52\cdot10^{20} \\
\lambda &= \dfrac{\ln 2}{T_{1/2}} \\
&= \dfrac{0{,}693}{3{,}95\cdot10^{16}\,\text{s}} \\
&= 1{,}76\cdot10^{-17}\,\text{s}^{-1} \\
A &= \lambda N \\
&= 1{,}76\cdot10^{-17}\,\text{s}^{-1} \\
&\cdot 2{,}52\cdot10^{20} \\
&= 4{,}4\cdot10^{3}\,\text{Bq}
\end{aligned}$$

Suuruusluokan raja on noin $3$ ($\sqrt{10} \approx 3{,}2$; luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). Kerroin 4,4 on sitä suurempi. Siksi suuruusluokka on $10^{4}\,\text{Bq}$.

**Vastaus:** $10^{4}\,\text{Bq}$. Perustelu: $A = \lambda N$ ja $\lambda = \ln 2/T_{1/2}$.

**Järkevyys:** Kaliumin massalla $100\ldots180\,\text{g}$ aktiivisuus on $3{,}2\cdot10^{3}\ldots5{,}7\cdot10^{3}\,\text{Bq}$, aina sama suuruusluokka $10^{4}\,\text{Bq}$. Tulos on samaa luokkaa kuin kirjallisuudessa ihmisen kehon K-40-aktiivisuudeksi annettu noin $4\,\text{kBq}$. Vaikka puoliintumisaika on pitkä, ytimiä on niin paljon, että kehossa tapahtuu noin neljätuhatta hajoamista sekunnissa.

## fy8-9-L1-10
**Kysytty:** miksi puoliintumisaika on vakio

**Periaate:** Hajoamisen todennäköisyys on sama kaikille saman isotoopin ytimille, eikä se riipu ytimen iästä.

**Mallivastaus:** Jokaisella jäljellä olevalla ytimellä on joka hetki sama todennäköisyys hajota. Ytimiä on valtavasti, joten tietyssä ajassa hajoaa lähes aina sama osuus niistä, esimerkiksi puolet yhdessä puoliintumisajassa. Sama toistuu seuraavassa puoliintumisajassa pienemmällä joukolla.

## fy8-9-L2-12
**Kysytty:** miksi pienen näytteen osuus poikkeaa puolesta enemmän

**Periaate:** Yksittäisen ytimen hajoaminen on satunnaista. Suuressa joukossa satunnaiset vaihtelut tasoittuvat suhteellisesti.

**Mallivastaus:** Kummassakin näytteessä jokaisella ytimellä on sama todennäköisyys hajota. Kun ytimiä on vain $20$, jo muutaman ytimen ero muuttaa osuutta paljon. Miljoonan ytimen näytteessä poikkeama puolesta on suhteellisesti hyvin pieni.
