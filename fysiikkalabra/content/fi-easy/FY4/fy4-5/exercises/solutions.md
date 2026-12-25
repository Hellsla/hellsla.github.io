## fy4-5-L1-01
**Annettu:** $m = 1{,}5\,\text{kg}$, lamppu on paikallaan; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** johdon jännitysvoima $T$ yksikössä $\text{N}$. Jännitysvoima on voima, jolla johto vetää lamppua.
**Periaate:** Lamppu on levossa. Silloin Newtonin toisen lain mukaan siihen vaikuttavien voimien summa on nolla.
**Voimakuvio:** Lamppu on piirretty suorakulmiona, ja $y$-akseli osoittaa ylös. Lamppuun vaikuttavat Maa ja johto. Paino $\overline{G}$ osoittaa alas. Johdon jännitysvoima $\overline{T}$ osoittaa johtoa pitkin ylös. Nuolet ovat yhtä pitkät.
```voimakuvio
G 14,715
T 14,715 ylös
a 0
```
**Kaava:** Newtonin toinen laki: $\Sigma F_y = ma_y$. Lamppu on levossa, joten $a_y = 0$. Silloin $T - mg = 0$, joten $T = mg$
**Muunnokset:** Massa on kilogrammoina. Muunnoksia ei tarvita.
**Sijoitus:** $T = 1{,}5\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 = 14{,}715\,\text{N}$
**Vastaus:** $14{,}7\,\text{N} \approx 15\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, koska massa $1{,}5\,\text{kg}$ on annettu kahdella numerolla.
**Järkevyys:** Kilogramman paino on noin $10\,\text{N}$. Puolentoista kilon lampun paino on siis noin $15\,\text{N}$. Johto kannattelee koko painon, koska muita ylöspäin vaikuttavia voimia ei ole.

## fy4-5-L1-02
**Annettu:** kuviosta luetut voimat: $F_1 = 40\,\text{N}$ oikealle, $F_2 = 25\,\text{N}$ vasemmalle, $F_3 = 30\,\text{N}$ ylös ja $F_4 = 30\,\text{N}$ alas
**Kysytty:** kokonaisvoiman suuruus $\Sigma F$ yksikössä $\text{N}$. Kokonaisvoima on kaikkien voimien yhteisvaikutus.
**Periaate:** Kokonaisvoima on voimien vektorisumma. Lasketaan komponenttien summat erikseen kummankin akselin suunnassa. Akseli $x$ osoittaa oikealle ja $y$ ylös.
**Kuvaajan lukeminen:** Nuolten pituudet luetaan ruuduista. Nuoli $F_1$ on neljä ruutua pitkä. Nuoli $F_2$ on kaksi ja puoli ruutua pitkä. Nuolet $F_3$ ja $F_4$ ovat kolme ruutua pitkiä. Yksi ruutu on $10\,\text{N}$.
**Kaava:** Kokonaisvoima on kaikkien voimien vektorisumma: $\Sigma\overline{F} = \overline{F}_1 + \overline{F}_2 + \overline{F}_3 + \overline{F}_4$. Lasketaan akseleittain: $\Sigma F_x = F_1 - F_2$ ja $\Sigma F_y = F_3 - F_4$. Kun $\Sigma F_y = 0$, kokonaisvoiman suuruus on $\Sigma F = |\Sigma F_x|$
**Muunnokset:** Ruudut muunnetaan newtoneiksi: $4\cdot 10\,\text{N} = 40\,\text{N}$ ja $2{,}5\cdot 10\,\text{N} = 25\,\text{N}$.
**Sijoitus:** $\Sigma F_y = 30\,\text{N} - 30\,\text{N} = 0$ ja $\Sigma F = 40\,\text{N} - 25\,\text{N} = 15\,\text{N}$
**Vastaus:** $15\,\text{N}$ oikealle. Vastauksessa on kaksi merkitsevää numeroa. Ruudukosta voi lukea vain puolen ruudun tarkkuudella, eli $5\,\text{N}$:n tarkkuudella.
**Järkevyys:** Pystysuorat voimat ovat yhtä pitkät, joten ne kumoavat toisensa. Vaakasuunnassa oikealle osoittava nuoli on puolitoista ruutua pidempi. Tämä ero vastaa $15\,\text{N}$:n voimaa, joten kokonaisvoima osoittaa oikealle. Kokonaisvoima ei ole voimien suuruuksien summa $125\,\text{N}$.

## fy4-5-L1-03
**Annettu:** $m = 0{,}50\,\text{kg}$, käden voima $F = 20\,\text{N}$ vaakasuoraan seinää kohti, kirja on paikallaan; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** seinän kitkavoima $F_\mu$ yksikössä $\text{N}$. Kitkavoima on voima, joka estää kirjaa liukumasta.
**Periaate:** Kirja on levossa. Silloin voimien summa on nolla sekä vaaka- että pystysuunnassa. Seinä on pystysuora. Siksi sen tukivoima on vaakasuora ja sen kitkavoima on pystysuora.
**Voimakuvio:** Kirja on piirretty suorakulmiona. Akseli $x$ osoittaa seinää kohti ja $y$ ylös. Käden voima $\overline{F}$ osoittaa seinää kohti. Seinän tukivoima $\overline{N}$ osoittaa seinästä poispäin. Molemmat ovat vaakasuoria. Paino $\overline{G}$ osoittaa alas. Seinän kitkavoima $\overline{F}_\mu$ osoittaa ylös, koska kirja yrittää liukua alas.
```voimakuvio
pinta 0
F 20 0 työntö
N 20 @oikea
G 4,905
F_mu 4,905 ylös @oikea
a 0
akselit 0
```
**Kaava:** Newtonin toinen laki: $\Sigma F_y = ma_y$. Kirja on levossa, joten $a_y = 0$. Silloin $F_\mu - mg = 0$, joten $F_\mu = mg$
**Muunnokset:** Massa on kilogrammoina. Muunnoksia ei tarvita.
**Sijoitus:** $F_\mu = 0{,}50\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 = 4{,}905\,\text{N}$
**Vastaus:** $4{,}9\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, koska massa $0{,}50\,\text{kg}$ on annettu kahdella numerolla.
**Järkevyys:** Kitka kannattelee kirjan koko painon, koska vain se vaikuttaa ylöspäin. Käden voima $20\,\text{N}$ ei näy suoraan vastauksessa. Se määrää tukivoiman $N = 20\,\text{N}$. Kitka on juuri niin suuri, kuin paikallaan pysyminen vaatii. Tukivoima ei tässä osoita ylös vaan vaakasuoraan.

## fy4-5-L1-04
**Annettu:** $m = 65\,\text{kg}$, hissi liikkuu tasaisella nopeudella; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** lattian tukivoima $N$ yksikössä $\text{N}$. Tukivoima on voima, jolla lattia työntää ihmistä ylöspäin.
**Periaate:** Tasaisessa liikkeessä kiihtyvyys on nolla. Silloin Newtonin toisen lain mukaan voimien summa on nolla, vaikka ihminen liikkuu.
**Voimakuvio:** Ihminen on piirretty suorakulmiona, ja $y$-akseli osoittaa ylös. Paino $\overline{G}$ osoittaa alas. Lattian tukivoima $\overline{N}$ osoittaa ylös. Nuolet ovat yhtä pitkät. Nopeutta ei piirretä voimaksi.
```voimakuvio
pinta 0
G 637,65
N 637,65
a 0
```
**Kaava:** Newtonin toinen laki: $\Sigma F_y = ma_y$. Henkilö liikkuu tasaisella nopeudella, joten $a_y = 0$. Silloin $N - mg = 0$, joten $N = mg$
**Muunnokset:** Massa on kilogrammoina. Muunnoksia ei tarvita.
**Sijoitus:** $N = 65\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 = 637{,}65\,\text{N}$
**Vastaus:** $640\,\text{N}$ eli $6{,}4\cdot 10^{2}\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, koska massa $65\,\text{kg}$ on annettu kahdella numerolla.
**Järkevyys:** Tukivoima on sama kuin ihmisen paino, aivan kuin hissi seisoisi. Liike tasaisella nopeudella ei vaadi kokonaisvoimaa. Vaa'alla seisova ihminen näkisi tavallisen painonsa.

## fy4-5-L1-05
**Annettu:** $T = 250\,\text{N}$, kulma vaakatasoon $\alpha = 40^\circ$
**Kysytty:** jännitysvoiman vaakakomponentti $T_x$ yksikössä $\text{N}$. Vaakakomponentti on se osa voimasta, joka osoittaa vaakasuoraan.
**Periaate:** Voima ja sen komponentit muodostavat suorakulmaisen kolmion. Voima on kolmion pisin sivu eli hypotenuusa. Vaakakomponentti on kulman $\alpha$ viereinen kateetti.
**Voimakuvio:** Köyden voima $\overline{T}$ on yksi yhtenäinen nuoli. Se lähtee kiinnityskohdasta vinosti ylös $40^\circ$:n kulmassa. Komponentit $T_x$ ja $T_y$ piirretään katkoviivoin samasta kohdasta.
```voimakuvio
T 250 40
akselit 0
komponentit T
```
**Kaava:** Voima ja sen komponentit muodostavat suorakulmaisen kolmion. Siinä $\cos\alpha = \dfrac{T_x}{T}$, joten $T_x = T\cos\alpha$
**Muunnokset:** Voima on newtoneina ja kulma asteina. Muunnoksia ei tarvita. Laskimen asteikko on DEG.
**Sijoitus:** $T_x = 250\,\text{N}\cdot\cos 40^\circ = 191{,}5\,\text{N}$
**Vastaus:** $190\,\text{N}$ eli $1{,}9\cdot 10^{2}\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa. Kulma $40^\circ$ on annettu kahdella numerolla, eikä voima $250\,\text{N}$ ole sitä tarkempi.
**Järkevyys:** Komponentti on pienempi kuin voima $250\,\text{N}$, kuten pitää. Kulma on alle $45^\circ$. Siksi vaakakomponentti on suurempi kuin pystykomponentti $250\,\text{N}\cdot\sin 40^\circ \approx 161\,\text{N}$.

## fy4-5-L2-01
**Annettu:** $m = 15\,\text{kg}$, $T = 60\,\text{N}$, $\alpha = 30^\circ$, pulkka liikkuu tasaisella nopeudella
**Kysytty:** lumen kitkavoima $F_\mu$ yksikössä $\text{N}$
**Periaate:** Tasaisessa liikkeessä kiihtyvyys on nolla. Silloin voimien summa on nolla myös liikkeen suunnassa. Kitka on yhtä suuri kuin narun voiman vaakakomponentti.
**Voimakuvio:** Pulkka on piirretty suorakulmiona. Akseli $x$ osoittaa liikkeen suuntaan ja $y$ ylös. Paino $\overline{G}$ osoittaa alas. Lumen tukivoima $\overline{N}$ osoittaa ylös, ja se on painoa lyhyempi. Narun jännitysvoima $\overline{T}$ osoittaa vinosti ylös eteenpäin. Lumen kitkavoima $\overline{F}_\mu$ osoittaa taaksepäin. Komponentti $T_x$ on piirretty katkoviivalla.
```voimakuvio
pinta 0
G 147,15
N 117,15
T 60 30
F_mu 51,96 vasen
a 0
akselit 0
komponentit T
```
**Kaava:** Newtonin toinen laki: $\Sigma F_x = ma_x$. Liike on tasaista, joten $a_x = 0$. Silloin $T\cos\alpha - F_\mu = 0$, joten $F_\mu = T\cos\alpha$
**Muunnokset:** Voima on newtoneina. Muunnoksia ei tarvita. Massaa ei tarvita, koska kitka saadaan vaakasuunnan yhtälöstä.
**Sijoitus:** $F_\mu = 60\,\text{N}\cdot\cos 30^\circ = 51{,}96\,\text{N}$
**Vastaus:** $52\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, koska voima $60\,\text{N}$ on annettu kahdella numerolla.
**Järkevyys:** Kitka on vähän pienempi kuin narun voima $60\,\text{N}$. Syy on, että vain osa narun voimasta vetää eteenpäin. Pystysuunnasta tukivoima on $N = mg - T\sin\alpha \approx 147\,\text{N} - 30\,\text{N} = 117\,\text{N}$. Se on painoa pienempi.

## fy4-5-L2-02
**Annettu:** $m = 60\,\text{kg}$, kiihtyvyys ylöspäin $a = 1{,}2\,\text{m/s}^2$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** lattian tukivoima $N$ yksikössä $\text{N}$
**Periaate:** Ihminen kiihtyy ylöspäin hissin mukana. Siksi kokonaisvoima osoittaa ylös. Newtonin toisen lain mukaan se on $ma$.
**Voimakuvio:** Ihminen on piirretty suorakulmiona, ja $y$-akseli osoittaa ylös. Paino $\overline{G}$ osoittaa alas ja tukivoima $\overline{N}$ ylös. Tukivoima on pidempi. Kiihtyvyys piirretään erikseen, ei voimaksi.
```voimakuvio
pinta 0
G 588,6
N 660,6
a ylös
```
**Kaava:** Newtonin toinen laki: $\Sigma F_y = ma_y$. Kun $y$ osoittaa ylös ja kiihtyvyys $a$ ylöspäin, saadaan $N - mg = ma$, joten $N = m(g + a)$
**Muunnokset:** Massa on kilogrammoina ja kiihtyvyydet yksikössä $\text{m/s}^2$. Muunnoksia ei tarvita.
**Sijoitus:** $N = 60\,\text{kg}\cdot(9{,}81\,\text{m/s}^2 + 1{,}2\,\text{m/s}^2) = 60\,\text{kg}\cdot 11{,}01\,\text{m/s}^2 = 660{,}6\,\text{N}$
**Vastaus:** $660\,\text{N}$ eli $6{,}6\cdot 10^{2}\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, koska massa $60\,\text{kg}$ ja kiihtyvyys $1{,}2\,\text{m/s}^2$ on annettu kahdella numerolla.
**Järkevyys:** Paino on noin $590\,\text{N}$. Tukivoima on noin $70\,\text{N}$ suurempi. Erotus on $ma = 60\,\text{kg}\cdot 1{,}2\,\text{m/s}^2 = 72\,\text{N}$. Kun hissi lähtee ylös, tunnet itsesi painavammaksi. Lattia painaa jalkoja tavallista enemmän.

## fy4-5-L2-03
**Annettu:** $m = 40\,\text{kg}$, $F = 120\,\text{N}$ kulmassa $\alpha = 30^\circ$ vaakatason alapuolelle, $F_\mu = 80\,\text{N}$
**Kysytty:** laatikon kiihtyvyys $a$ yksikössä $\text{m/s}^2$
**Periaate:** Laatikko kiihtyy vaakasuunnassa. Newtonin toisen lain mukaan vaakasuuntaisten voimakomponenttien summa on $ma$. Pystysuuntaista yhtälöä ei tarvita, koska kitka on annettu.
**Voimakuvio:** Laatikko on piirretty suorakulmiona. Akseli $x$ osoittaa liikkeen suuntaan ja $y$ ylös. Paino $\overline{G}$ osoittaa alas. Lattian tukivoima $\overline{N}$ osoittaa ylös, ja se on painoa pidempi. Kahvan voima $\overline{F}$ osoittaa vinosti alas eteenpäin. Kitkavoima $\overline{F}_\mu$ osoittaa taaksepäin. Komponentit $F_x$ ja $F_y$ on piirretty katkoviivalla.
```voimakuvio
pinta 0
G 392,4
N 452,4
F 120 -30 työntö @ylä
F_mu 80 vasen
a oikea
akselit 0
komponentit F
```
**Kaava:** Newtonin toinen laki: $\Sigma F_x = ma$. Silloin $F\cos\alpha - F_\mu = ma$, joten $a = \dfrac{F\cos\alpha - F_\mu}{m}$
**Muunnokset:** Voimat ovat newtoneina ja massa kilogrammoina. Tulos tulee suoraan yksikössä $\text{m/s}^2$.
**Sijoitus:** $a = \dfrac{120\,\text{N}\cdot\cos 30^\circ - 80\,\text{N}}{40\,\text{kg}} = \dfrac{103{,}9\,\text{N} - 80\,\text{N}}{40\,\text{kg}} = 0{,}598\,\text{m/s}^2$
**Vastaus:** $0{,}60\,\text{m/s}^2$. Vastauksessa on kaksi merkitsevää numeroa, kuten lähtötiedoissa.
**Järkevyys:** Vaakakomponentti $104\,\text{N}$ on vain vähän suurempi kuin kitka $80\,\text{N}$. Kokonaisvoima $24\,\text{N}$ on siis pieni, ja $40\,\text{kg}$:n laatikko kiihtyy hitaasti. Jos koko voima $120\,\text{N}$ vaikuttaisi eteenpäin, kiihtyvyys olisi $1{,}0\,\text{m/s}^2$.

## fy4-5-L2-04
**Annettu:** $m = 50\,\text{kg}$, $F_1 = 30\,\text{N}$ ja $F_2 = 40\,\text{N}$ vaakasuoraan, kohtisuorassa toisiaan vastaan; kitkaa ei ole
**Kysytty:** kelkan kiihtyvyyden suuruus $a$ yksikössä $\text{m/s}^2$
**Periaate:** Kokonaisvoima on voimien vektorisumma. Newtonin toisen lain mukaan se määrää kiihtyvyyden. Pystysuunnassa paino ja jään tukivoima kumoavat toisensa.
**Voimakuvio:** Kelkka on piirretty suorakulmiona ylhäältä katsottuna. Akseli $x$ osoittaa voiman $\overline{F}_1$ suuntaan ja $y$ voiman $\overline{F}_2$ suuntaan. Sivulta katsottuna paino $\overline{G}$ osoittaa alas ja tukivoima $\overline{N}$ ylös. Ne ovat yhtä pitkät.
```voimakuvio
F_1 30 0
F_2 40 90
a 53,13
akselit 0
```
**Kaava:** Newtonin toinen laki: $\Sigma F = ma$, joten $a = \dfrac{\Sigma F}{m}$. Voimat ovat kohtisuorassa, joten $\Sigma F_x = F_1$ ja $\Sigma F_y = F_2$ ja $\Sigma F = \sqrt{F_1^2 + F_2^2}$. Siis $a = \dfrac{\sqrt{F_1^2 + F_2^2}}{m}$
**Muunnokset:** Voimat ovat newtoneina ja massa kilogrammoina. Muunnoksia ei tarvita.
**Sijoitus:** $a = \dfrac{\sqrt{(30\,\text{N})^2 + (40\,\text{N})^2}}{50\,\text{kg}} = \dfrac{50\,\text{N}}{50\,\text{kg}} = 1{,}0\,\text{m/s}^2$
**Vastaus:** $1{,}0\,\text{m/s}^2$. Vastauksessa on kaksi merkitsevää numeroa, koska voimat $30\,\text{N}$ ja $40\,\text{N}$ on annettu kahdella numerolla.
**Järkevyys:** Kokonaisvoima $50\,\text{N}$ on suurempi kuin kumpikaan voima. Se on pienempi kuin niiden summa $70\,\text{N}$, koska voimat osoittavat eri suuntiin. Kiihtyvyys osoittaa voimien väliin, lähemmäs suurempaa voimaa.

## fy4-5-L3-01
**Annettu:** $m = 70\,\text{kg}$, hissi liikkuu ylöspäin ja hidastaa, kiihtyvyyden suuruus $1{,}5\,\text{m/s}^2$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** lattian tukivoima $N$ yksikössä $\text{N}$
**Periaate:** Ylöspäin liikkuva hissi hidastuu. Silloin sen kiihtyvyys osoittaa alas, vaikka nopeus osoittaa ylös. Newtonin toisen lain mukaan kokonaisvoima osoittaa kiihtyvyyden suuntaan eli alas.
**Voimakuvio:** Ihminen on piirretty suorakulmiona, ja $y$-akseli osoittaa ylös. Paino $\overline{G}$ osoittaa alas ja tukivoima $\overline{N}$ ylös. Tukivoima on lyhyempi. Nopeus $\overline{v}$ ylös (sininen) ja kiihtyvyys $\overline{a}$ alas (oranssi) piirretään kuvion viereen ohuina nuolina. Ne eivät ole voimia. Kiihtyvyyden komponentti on $a_y = -1{,}5\,\text{m/s}^2$.
```voimakuvio
pinta 0
G 686,7
N 581,7
v ylös
a alas
```
**Kaava:** Newtonin toinen laki: $\Sigma F_y = ma_y$. Silloin $N - mg = m a_y$, joten $N = m(g + a_y)$
**Muunnokset:** Massa on kilogrammoina ja kiihtyvyydet yksikössä $\text{m/s}^2$. Muunnoksia ei tarvita.
**Sijoitus:** $N = 70\,\text{kg}\cdot(9{,}81\,\text{m/s}^2 - 1{,}5\,\text{m/s}^2) = 70\,\text{kg}\cdot 8{,}31\,\text{m/s}^2 = 581{,}7\,\text{N}$
**Vastaus:** $580\,\text{N}$ eli $5{,}8\cdot 10^{2}\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, koska massa $70\,\text{kg}$ ja kiihtyvyys $1{,}5\,\text{m/s}^2$ on annettu kahdella numerolla.
**Järkevyys:** Paino on noin $690\,\text{N}$. Tukivoima on sitä pienempi, koska kokonaisvoima osoittaa alas. Kun hissi pysähtyy ylhäällä, tunnet itsesi hetken kevyemmäksi. Jos saisit tukivoimaksi painoa suuremman, olisit valinnut kiihtyvyyden suunnan nopeuden mukaan. Se on yleinen virhe.

## fy4-5-L3-02
**Annettu:** $m = 19\,\text{kg}$, alkunopeus $v_0 = 2{,}0\,\text{m/s}$, loppunopeus $v = 0$, aika $\Delta t = 20\,\text{s}$; hidastuminen tasaista
**Kysytty:** kitkavoima $F_\mu$ yksikössä $\text{N}$
**Periaate:** Kiven vauhti muuttuu tasaisesti. Siksi kiihtyvyys on $a = \dfrac{\Delta v}{\Delta t}$ (luku *Kiihtyvyys ja tasaisesti kiihtyvä liike*). Newtonin toisen lain mukaan liikkeen suuntainen kokonaisvoima on $ma$. Ainoa vaakasuora voima on kitka.
**Voimakuvio:** Kivi on piirretty suorakulmiona. Akseli $x$ osoittaa liikkeen suuntaan ja $y$ ylös. Paino $\overline{G}$ osoittaa alas ja jään tukivoima $\overline{N}$ ylös. Kitkavoima $\overline{F}_\mu$ osoittaa taaksepäin. Eteenpäin vievää voimaa ei ole, koska heittäjä ei enää koske kiveen.
```voimakuvio
pinta 0
G 186,39
N 186,39
F_mu 1,9 vasen
v oikea
a vasen
```
**Kaava:** Newtonin toinen laki: $\Sigma F_x = ma_x$. Kiihtyvyys on $a_x = \dfrac{v - v_0}{\Delta t}$. Ainoa vaakavoima on kitka, joten $-F_\mu = m a_x = \dfrac{m(v - v_0)}{\Delta t}$. Siis $F_\mu = \dfrac{m(v_0 - v)}{\Delta t}$
**Muunnokset:** Massa on kilogrammoina, nopeudet yksikössä $\text{m/s}$ ja aika sekunteina. Muunnoksia ei tarvita.
**Sijoitus:** $F_\mu = \dfrac{19\,\text{kg}\cdot(2{,}0\,\text{m/s} - 0)}{20\,\text{s}} = 19\,\text{kg}\cdot 0{,}10\,\text{m/s}^2 = 1{,}9\,\text{N}$
**Vastaus:** $1{,}9\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, kuten massassa, nopeudessa ja ajassa.
**Järkevyys:** Kiven paino on noin $190\,\text{N}$. Kitka on vain noin prosentti siitä, mikä sopii sileälle jäälle. Kiihtyvyyden komponentti on negatiivinen, koska kivi hidastuu. Kitka osoittaa taaksepäin kuten kuviossa.

## fy4-5-L3-03
**Annettu:** $m = 4{,}0\,\text{g}$, noste $F_\text{noste} = 0{,}10\,\text{N}$, pallo on paikallaan katossa; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** katon tukivoima $N$ yksikössä $\text{N}$. Noste on voima, jolla ilma työntää palloa ylöspäin.
**Periaate:** Pallo on levossa. Newtonin toisen lain mukaan voimien summa on silloin nolla. Katto koskettaa palloa yläpuolelta. Sen tukivoima on kohtisuorassa kattoa vastaan ja työntää palloa pois katosta eli alas.
**Voimakuvio:** Pallo on piirretty suorakulmiona, ja $y$-akseli osoittaa ylös. Noste $\overline{F}_\text{noste}$ osoittaa ylös. Paino $\overline{G}$ osoittaa alas. Katon tukivoima $\overline{N}$ osoittaa myös alas. Nosteen nuoli on yhtä pitkä kuin painon ja tukivoiman nuolet yhteensä. Ilmanvastusta ei ole, koska pallo ei liiku.
```voimakuvio
pinta 0
F_noste 0,10 ylös
G 0,03924
N 0,06076 @ylä
a 0
```
**Kaava:** Newtonin toinen laki: $\Sigma F_y = ma_y$. Pallo on levossa, joten $a_y = 0$. Silloin $F_\text{noste} - mg - N = 0$, joten $N = F_\text{noste} - mg$
**Muunnokset:** $m = 4{,}0\,\text{g} = 4{,}0 \cdot 0{,}001\,\text{kg} = 0{,}0040\,\text{kg}$
**Sijoitus:** $N = 0{,}10\,\text{N} - 0{,}0040\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 = 0{,}10\,\text{N} - 0{,}03924\,\text{N} = 0{,}06076\,\text{N}$
**Vastaus:** $0{,}061\,\text{N} \approx 0{,}06\,\text{N}$. Tukivoima on kahden voiman erotus. Erotuksessa ratkaisee desimaalien määrä. Noste $0{,}10\,\text{N}$ tunnetaan sadasosanewtonin tarkkuudella.
**Järkevyys:** Noste on suurempi kuin paino $0{,}039\,\text{N}$. Ilman kattoa pallo nousisi. Katto pysäyttää pallon työntämällä alaspäin juuri ylimäärän verran: $$\begin{aligned} &0{,}039\,\text{N} + 0{,}061\,\text{N} \\ &= 0{,}10\,\text{N} \end{aligned}$$. Tukivoima osoittaa tässä alas, ei ylös.

## fy4-5-L1-06
**Kysytty:** mitkä voimat piirretään voimakuvioon, kun laatikko liukuu vaakasuoralla lattialla ja kitka hidastaa sitä.
**Periaate:** Voimakuvioon piirretään vain ne voimat, jotka vaikuttavat valittuun kappaleeseen. Jokaisella voimalla on aiheuttaja: Maa, pinta, naru tai työntäjä. Nopeus ja kiihtyvyys eivät ole voimia. Newtonin toisen lain mukaan kappale voi liikkua, vaikka liikkeen suuntaista voimaa ei ole.
**Mallivastaus:** Laatikkoon vaikuttaa kolme voimaa. Maa vetää laatikkoa alas (paino). Lattia tukee laatikkoa ylös (tukivoima). Lattia vastustaa liukumista vasemmalle (kitka). Paino ja tukivoima ovat yhtä pitkät, koska laatikko ei liiku pystysuunnassa. Kitka on ainoa vaakasuora voima, joten se hidastaa laatikkoa.

Oikealle osoittavaa liikevoimaa ei ole, koska mikään kappale ei aiheuta sitä. Nopeutta ei piirretä voimaksi. Tarvittaessa se piirretään erikseen voimakuvion viereen. Tukivoimaa ei saa jättää pois, vaikka se kumoaa painon.

## fy4-5-L1-07
**Annettu:** työntövoimat $F_1 = 120\,\text{N}$ ja $F_2 = 85\,\text{N}$ samaan suuntaan, kitkavoima $F_\mu = 150\,\text{N}$ vastakkaiseen suuntaan; paino ja tukivoima kumoavat toisensa
**Kysytty:** kokonaisvoiman suuruus $\Sigma F$ yksikössä $\text{N}$. Kokonaisvoima on kaikkien voimien yhteisvaikutus.
**Periaate:** Kokonaisvoima on voimien vektorisumma. Kaikki voimat ovat samalla suoralla. Siksi summa lasketaan vaakasuunnan komponenteista. Akseli $x$ osoittaa työntämisen suuntaan. Pystysuunnassa kokonaisvoima on nolla.
**Voimakuvio:** Kaappi on piirretty suorakulmiona. Akseli $x$ osoittaa työntämisen suuntaan ja $y$ ylös. Kaksi työntövoimaa $\overline{F}_1$ ja $\overline{F}_2$ osoittavat eteenpäin. Kitkavoima $\overline{F}_\mu$ osoittaa taaksepäin. Paino $\overline{G}$ osoittaa alas ja tukivoima $\overline{N}$ ylös, ja ne ovat yhtä pitkät. Kitkavoima on pidempi kuin kumpikaan työntövoima, mutta lyhyempi kuin niiden summa.
```voimakuvio
pinta 0
G 600
N 600
F_1 120 0 työntö
F_2 85 0 työntö
F_mu 150 vasen
a oikea
akselit 0
```
**Kaava:** Kokonaisvoima on voimien vektorisumma: $\Sigma\overline{F} = \overline{F}_1 + \overline{F}_2 + \overline{F}_\mu$. Kun $x$ osoittaa työntämisen suuntaan, $\Sigma F_x = F_1 + F_2 - F_\mu$
**Muunnokset:** Kaikki voimat ovat newtoneina. Muunnoksia ei tarvita.
**Sijoitus:** $\Sigma F_x = 120\,\text{N} + 85\,\text{N} - 150\,\text{N} = 55\,\text{N}$
**Vastaus:** $55\,\text{N}$ työntämisen suuntaan. Vastauksessa on kaksi merkitsevää numeroa, koska annetuissa voimissa on kaksi numeroa.
**Järkevyys:** Työntövoimat ovat yhteensä $205\,\text{N}$. Se on enemmän kuin kitka $150\,\text{N}$. Siksi kokonaisvoima osoittaa työntämisen suuntaan ja kaappi kiihtyy. Jos työntövoimat olisivat yhteensä alle $150\,\text{N}$, kaappi hidastuisi tai pysyisi paikallaan. Kokonaisvoima ei ole voimien suuruuksien summa $355\,\text{N}$.

## fy4-5-L1-08
**Kysytty:** miten lattian tukivoima $N$ suhtautuu laatikon painoon $G$, kun laatikkoa vedetään narulla vinosti ylöspäin eikä se liiku.
**Periaate:** Laatikko on levossa. Newtonin toisen lain mukaan voimien summa on nolla myös pystysuunnassa. Pystysuunnassa on kolme voimaa. Paino osoittaa alas. Tukivoima ja narun jännitysvoiman pystykomponentti osoittavat ylös.
**Mallivastaus:** Pystysuunnan yhtälö on $N + T\sin\alpha - G = 0$, joten $N = G - T\sin\alpha$. Narun pystykomponentti kannattelee osan painosta. Lattian tarvitsee tukea vain loppuosa. Siksi tukivoima on painoa pienempi. Tukivoima ei siis ole aina yhtä suuri kuin paino.

Se on juuri niin suuri kuin pystysuunnan tasapaino vaatii. Jos naru vetäisi vaakasuoraan, tukivoima olisi painon suuruinen. Jos naru vetäisi laatikkoa vinosti alaspäin, tukivoima olisi painoa suurempi. Tukivoima olisi nolla vasta, kun narun pystykomponentti olisi yhtä suuri kuin koko paino. Silloin laatikko olisi irtoamaisillaan lattiasta.

## fy4-5-L2-05
**Annettu:** rengas on paikallaan; mittaukset $(F_\text{A}, F_\text{C}, F_\text{B})$: $(3{,}0;\ 2{,}5;\ 3{,}9)\,\text{N}$, $(4{,}5;\ 3{,}8;\ 5{,}9)\,\text{N}$ ja $(6{,}0;\ 5{,}1;\ 7{,}9)\,\text{N}$
**Kysytty:** kulman $\alpha$ keskiarvo $\alpha_\text{ka}$ yksikössä $^\circ$
**Periaate:** Rengas on levossa. Newtonin toisen lain mukaan siihen vaikuttavien voimien summa on nolla sekä vaaka- että pystysuunnassa. Köysi B on vino. Siksi sen voima jaetaan komponentteihin.
**Voimakuvio:** Rengas on piirretty suorakulmiona. Akseli $x$ osoittaa oikealle ja $y$ ylös. Köyden A jännitysvoima $\overline{F}_\text{A}$ osoittaa vasemmalle. Köyden C jännitysvoima $\overline{F}_\text{C}$ osoittaa alas. Köyden B voima $\overline{F}_\text{B}$ lähtee vinosti ylös oikealle kulmassa $\alpha$. Sen komponentit $F_\text{B}\cos\alpha$ ja $F_\text{B}\sin\alpha$ piirretään katkoviivoin.

Komponentit ovat yhtä pitkät kuin $F_\text{A}$ ja $F_\text{C}$. Renkaan painoa ei piirretä, koska tehtävässä sitä ei oteta huomioon.
```voimakuvio
F_A 3,0 vasen
F_C 2,5 alas
F_B 3,9 39,8
a 0
akselit 0
komponentit F_B
```
**Kuvaajan lukeminen:** Taulukosta luetaan kunkin mittauksen voimat $F_\text{A}$ ja $F_\text{C}$. Vertailua varten luetaan myös anturin B lukema.
**Kaava:** Newtonin toinen laki: $\Sigma F = ma$. Levossa $a = 0$, joten $x$: $F_\text{B}\cos\alpha - F_\text{A} = 0$ ja $y$: $F_\text{B}\sin\alpha - F_\text{C} = 0$. Siis $F_\text{B}\cos\alpha = F_\text{A}$ ja $F_\text{B}\sin\alpha = F_\text{C}$. Jaetaan yhtälöt keskenään: $\tan\alpha = \dfrac{F_\text{C}}{F_\text{A}}$, joten $\alpha = \arctan\dfrac{F_\text{C}}{F_\text{A}}$
**Muunnokset:** Voimat ovat newtoneina ja kulma lasketaan asteina. Muunnoksia ei tarvita. Laskimen asteikko on DEG.
**Sijoitus:** Kulmat ovat
```latex
\begin{aligned}
\alpha_1 &= \arctan\dfrac{2{,}5}{3{,}0} = 39{,}8\,{}^\circ \\
\alpha_2 &= \arctan\dfrac{3{,}8}{4{,}5} = 40{,}2\,{}^\circ \\
\alpha_3 &= \arctan\dfrac{5{,}1}{6{,}0} = 40{,}4\,{}^\circ
\end{aligned}
```
Summa on $120{,}4\,{}^\circ$, joten keskiarvo on $\alpha_\text{ka} = 120{,}4\,{}^\circ : 3 = 40{,}1\,{}^\circ$. Tarkistus ensimmäisellä mittauksella: $F_\text{B} = \sqrt{(3{,}0\,\text{N})^2 + (2{,}5\,\text{N})^2} = 3{,}9\,\text{N}$.
**Vastaus:** a) Voimakuvio ja yhtälöt ovat yllä. b) $\alpha_\text{ka} = 40{,}1\,{}^\circ \approx 40\,{}^\circ$. Vastauksessa on kaksi merkitsevää numeroa, koska voimien lukemissa on kaksi numeroa. c) Laskettu $F_\text{B} = 3{,}9\,\text{N}$ on sama kuin anturin lukema.
**Järkevyys:** Kolme kulmaa eroaa toisistaan enintään $0{,}6\,{}^\circ$. Ne kuvaavat siis samaa kulmaa. Pieni vaihtelu on mittauksen satunnaista vaihtelua. Voimat kasvavat samassa suhteessa, ja suhde $F_\text{C} : F_\text{A}$ pysyy noin $0{,}84$:ssä. Kulma on alle $45\,{}^\circ$, joten $F_\text{A} > F_\text{C}$ kuten taulukossa. Voima $F_\text{B}$ on suurempi kuin kumpikaan komponentti, mutta pienempi kuin niiden summa $5{,}5\,\text{N}$.

## fy4-5-L2-06
**Annettu:** $m = 12\,\text{kg}$, kitkavoima $F_\mu = 30\,\text{N}$ vasemmalle, laatikko liukuu oikealle ja hidastuu; ilmanvastusta ei ole
**Kysytty:** a) opiskelijan virhe; b) kiihtyvyyden suuruus $a$ yksikössä $\text{m/s}^2$
**Periaate:** Voimakuvioon kuuluvat vain ne voimat, jotka vaikuttavat kappaleeseen ja joilla on aiheuttaja. Opiskelija piirsi laatikkoon ”potkun voiman”. Potkun jälkeen mikään kappale ei kuitenkaan työnnä laatikkoa oikealle. Lisäksi opiskelija päätteli kiihtyvyyden suunnan liikkeen suunnasta, vaikka laatikko hidastuu. Potkun voima vaikuttaa laatikkoon vain niin kauan kuin jalka koskee siihen. Kun laatikko on irronnut jalasta, sen vaakasuoraan liikkeeseen vaikuttaa vain kitka.
**Voimakuvio:** Laatikko on piirretty suorakulmiona. Akseli $x$ osoittaa oikealle ja $y$ ylös. Paino $\overline{G}$ osoittaa alas ja lattian tukivoima $\overline{N}$ ylös, ja ne ovat yhtä pitkät. Kitkavoima $\overline{F}_\mu$ osoittaa vasemmalle. Oikealle ei piirretä voimaa. Nopeus oikealle ja kiihtyvyys vasemmalle piirretään erikseen kuvion viereen.
```voimakuvio
pinta 0
G 117,72
N 117,72
F_mu 30 vasen
v oikea
a vasen
```
**Kaava:** Newtonin toinen laki: $\Sigma F_x = ma_x$. Ainoa vaakavoima on kitka, joten $-F_\mu = m a_x$. Siis $a_x = -\dfrac{F_\mu}{m}$, ja kiihtyvyyden suuruus on $a = \dfrac{F_\mu}{m}$
**Muunnokset:** Voima on newtoneina ja massa kilogrammoina. Tulos tulee suoraan yksikössä $\text{m/s}^2$.
**Sijoitus:** $a = \dfrac{30\,\text{N}}{12\,\text{kg}} = 2{,}5\,\text{m/s}^2$
**Vastaus:** a) Voimakuvioon on otettu ylimääräinen voima, jolla ei ole aiheuttajaa. b) $a = 2{,}5\,\text{m/s}^2$ vasemmalle eli liikettä vastaan. Vastauksessa on kaksi merkitsevää numeroa, koska annetuissa arvoissa on kaksi numeroa. Laatikko hidastuu.
**Järkevyys:** Kokonaisvoima $30\,\text{N}$ osoittaa vasemmalle. Siksi kiihtyvyys osoittaa vasemmalle ja laatikko hidastuu, kuten tehtävässä sanotaan. Opiskelijan tulos, jonka mukaan laatikko kiihtyy, on ristiriidassa tämän kanssa. Kitka on vain noin neljännes laatikon painosta $118\,\text{N}$.

## fy4-5-L2-07
**Annettu:** $F_1 = 6{,}0\,\text{N}$, $F_2 = 8{,}0\,\text{N}$, niiden suuntien välinen kulma $\varphi = 60\,{}^\circ$; taulukosta $F_3 = 12{,}3\,\text{N}$, kun $\varphi = 60\,{}^\circ$
**Kysytty:** voimien $\overline{F}_1$ ja $\overline{F}_2$ summan suuruus $\Sigma F$ yksikössä $\text{N}$, kun $\varphi = 60\,{}^\circ$
**Periaate:** a) Rengas on levossa. Newtonin toisen lain mukaan voimien $\overline{F}_1$, $\overline{F}_2$ ja $\overline{F}_3$ summa on nolla. Siksi anturin 3 voima on yhtä suuri kuin voimien $\overline{F}_1$ ja $\overline{F}_2$ summa, mutta vastakkaiseen suuntaan. Anturin lukema kertoo siis summan suuruuden. b) Vinojen voimien summa lasketaan komponenteittain.
**Voimakuvio:** Rengas on piirretty suorakulmiona. Akseli $x$ osoittaa voiman $\overline{F}_1$ suuntaan. Voima $\overline{F}_1$ lähtee suoraan $x$-akselin suuntaan. Voima $\overline{F}_2$ lähtee $60\,{}^\circ$:n kulmassa ylöspäin. Voima $\overline{F}_3$ lähtee vastakkaiseen suuntaan kuin voimien summa. Komponentit $F_{2x}$ ja $F_{2y}$ piirretään katkoviivoin.
```voimakuvio
F_1 6,0 0
F_2 8,0 60
F_3 12,2 214,7
a 0
akselit 0
komponentit F_2
```
**Kuvaajan lukeminen:** Taulukosta luetaan rivi $\varphi = 60\,{}^\circ$: $F_3 = 12{,}3\,\text{N}$.
**Kaava:** Kokonaisvoima on voimien vektorisumma: $\Sigma\overline{F} = \overline{F}_1 + \overline{F}_2$. Akseleittain $\Sigma F_x = F_1 + F_2\cos\varphi$ ja $\Sigma F_y = F_2\sin\varphi$. Suuruus on $\Sigma F = \sqrt{(\Sigma F_x)^2 + (\Sigma F_y)^2}$
**Muunnokset:** Voimat ovat newtoneina ja kulma asteina. Muunnoksia ei tarvita.
**Sijoitus:** Ensin komponentit:
```latex
\begin{aligned}
\Sigma F_x &= 6{,}0\,\text{N} + 8{,}0\,\text{N}\cdot\cos 60\,{}^\circ \\
&= 10{,}0\,\text{N} \\
\Sigma F_y &= 8{,}0\,\text{N}\cdot\sin 60\,{}^\circ \\
&= 6{,}93\,\text{N}
\end{aligned}
```
Sitten suuruus: $\Sigma F = \sqrt{(10{,}0\,\text{N})^2 + (6{,}93\,\text{N})^2} = 12{,}2\,\text{N}$
**Vastaus:** a) Rengas on levossa, joten voima $\overline{F}_3$ kumoaa voimien $\overline{F}_1$ ja $\overline{F}_2$ summan. b) $\Sigma F \approx 12\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, koska annetuissa voimissa on kaksi numeroa. c) Mitattu $12{,}3\,\text{N}$ eroaa lasketusta $12{,}2\,\text{N}$:sta noin $0{,}1\,\text{N}$ eli noin yhden prosentin. Ero on mittausepävarmuuden kokoinen. Se voi johtua kulman lukemisen epätarkkuudesta, anturien nollauksesta tai siitä, että rengas ei ole täysin paikallaan.
**Järkevyys:** Summa $12{,}2\,\text{N}$ on pienempi kuin voimien suuruuksien summa $14{,}0\,\text{N}$. Se on myös suurempi kuin suurempi voima $8{,}0\,\text{N}$. Näin pitääkin olla kulmalla $60\,{}^\circ$. Taulukossa lukema pienenee kulman kasvaessa ($13{,}4\,\text{N}$, $12{,}3\,\text{N}$, $10{,}1\,\text{N}$). Kulmalla $90\,{}^\circ$ summa on $\sqrt{6{,}0^2 + 8{,}0^2}\,\text{N} = 10\,\text{N}$ kuten mittauksessa.

## fy4-5-L3-04
**Annettu:** $m = 25\,\text{kg}$, $T = 120\,\text{N}$, $\alpha = 30\,{}^\circ$, laatikko lähtee levosta; taulukosta $v = 0$ hetkellä $t = 0$ ja $v = 4{,}01\,\text{m/s}$ hetkellä $t = 5{,}0\,\text{s}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** kitkavoima $F_\mu$ yksikössä $\text{N}$ ja tukivoima $N$
**Periaate:** Laatikko kiihtyy vaakasuunnassa. Pystysuunnassa se ei liiku. Kiihtyvyys saadaan nopeuden muutoksesta (luku *Kiihtyvyys ja tasaisesti kiihtyvä liike*). Newtonin toinen laki kirjoitetaan komponenteittain. Vaakasuunnassa kokonaisvoima on $ma$. Pystysuunnassa se on nolla.
**Voimakuvio:** Laatikko on piirretty suorakulmiona. Akseli $x$ osoittaa liikkeen suuntaan ja $y$ ylös. Paino $\overline{G}$ osoittaa alas. Lattian tukivoima $\overline{N}$ osoittaa ylös, ja se on painoa lyhyempi. Köyden jännitysvoima $\overline{T}$ osoittaa vinosti ylös eteenpäin. Kitkavoima $\overline{F}_\mu$ osoittaa taaksepäin. Komponentit $T_x$ ja $T_y$ piirretään katkoviivoin. Kiihtyvyys eteenpäin piirretään erikseen. Sitä ei piirretä voimaksi.
```voimakuvio
pinta 0
G 245,25
N 185,25
T 120 30
F_mu 83,87 vasen
a oikea
akselit 0
komponentit T
```
**Kuvaajan lukeminen:** Nopeus kasvaa suunnilleen yhtä paljon joka sekunti. Peräkkäisten sekuntien muutokset ovat $0{,}78$, $0{,}85$, $0{,}75$, $0{,}84$ ja $0{,}79\,\text{m/s}$. Kiihtyvyys on siis likimain vakio. Se saadaan koko aikavälin muutoksesta $\Delta v = 4{,}01\,\text{m/s} - 0 = 4{,}01\,\text{m/s}$ ja $\Delta t = 5{,}0\,\text{s}$.
**Kaava:** Newtonin toinen laki: $\Sigma F = ma$ akseleittain. $x$: $T\cos\alpha - F_\mu = ma$ ja $y$: $N + T\sin\alpha - mg = 0$, koska pystysuunnassa ei ole kiihtyvyyttä. Kiihtyvyys on $a = \dfrac{\Delta v}{\Delta t}$. Siis $F_\mu = T\cos\alpha - ma$ ja $N = mg - T\sin\alpha$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Lisäksi $\text{N} / \text{kg} = \text{m/s}^2$.
**Sijoitus:** Kiihtyvyys on $a = \dfrac{4{,}01\,\text{m/s}}{5{,}0\,\text{s}} = 0{,}802\,\text{m/s}^2$. Kitkavoima:
```latex
\begin{aligned}
F_\mu &= 120\,\text{N}\cdot\cos 30\,{}^\circ \\
&\quad - 25\,\text{kg}\cdot 0{,}802\,\text{m/s}^2 \\
&= 103{,}9\,\text{N} - 20{,}05\,\text{N} \\
&= 83{,}9\,\text{N}
\end{aligned}
```
Tukivoima:
```latex
\begin{aligned}
N &= 25\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \\
&\quad - 120\,\text{N}\cdot\sin 30\,{}^\circ \\
&= 245{,}25\,\text{N} - 60\,\text{N} \\
&= 185\,\text{N}
\end{aligned}
```
**Vastaus:** a) Voimakuvio ja yhtälöt ovat yllä. b) $a \approx 0{,}80\,\text{m/s}^2$. c) $F_\mu \approx 84\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, koska massassa ja kulmassa on kaksi numeroa. d) $N \approx 185\,\text{N} \approx 1{,}9\cdot 10^2\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa kuten massassa ja kulmassa. Tukivoima on pienempi kuin paino $245\,\text{N}$. Syy on, että köyden pystykomponentti $T\sin\alpha = 60\,\text{N}$ kannattelee osan painosta. Lattian tarvitsee tukea vain loppuosa: $N + T\sin\alpha = mg$.
**Järkevyys:** Köyden vaakakomponentti $104\,\text{N}$ on suurempi kuin kitka $84\,\text{N}$. Siksi kokonaisvoima $20\,\text{N}$ osoittaa eteenpäin ja laatikko kiihtyy, kuten taulukko näyttää. Kokonaisvoima $ma = 20\,\text{N}$ on noin viidennes vaakakomponentista. Tarkistus pystysuunnassa: $185\,\text{N} + 60\,\text{N} = 245\,\text{N} = mg$.

## fy4-5-L3-05
**Annettu:** $m = 80\,\text{kg}$, kuorma lähtee levosta ja pysähtyy; vaiheet $0$–$2{,}0\,\text{s}$, $2{,}0$–$6{,}0\,\text{s}$ ja $6{,}0$–$8{,}0\,\text{s}$; köyden voima taulukosta; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** nostokorkeus $h$ yksikössä $\text{m}$ sekä kiihtyvyys kussakin vaiheessa
**Periaate:** Kuormaan vaikuttavat paino ja köyden jännitysvoima. Newtonin toisen lain mukaan kiihtyvyys saadaan voimien erotuksesta. Kiihtyvyyden suunta on kokonaisvoiman suunta. Se on ylös, kun köyden voima on painoa suurempi, ja alas, kun köyden voima on painoa pienempi. Kun kiihtyvyys tunnetaan, korkeus saadaan liikkeen vaiheiden matkoista (luku *Kiihtyvyys ja tasaisesti kiihtyvä liike*).
**Voimakuvio:** Ensimmäisessä vaiheessa kuorma on piirretty suorakulmiona, ja akseli $y$ osoittaa ylös. Paino $\overline{G}$ osoittaa alas. Köyden jännitysvoima $\overline{T}$ osoittaa ylös, ja se on painoa pidempi. Nopeus ylös ja kiihtyvyys ylös piirretään erikseen kuvion viereen. Niitä ei piirretä voimiksi. Toisessa vaiheessa nuolet ovat yhtä pitkät. Kolmannessa vaiheessa jännitysvoima on painoa lyhyempi.
```voimakuvio
pinta 0
G 784,8
T 880,7 ylös
v ylös
a ylös
```
**Kuvaajan lukeminen:** Taulukon lukemat jaetaan vaiheisiin hetkien $2{,}0\,\text{s}$ ja $6{,}0\,\text{s}$ mukaan. Vaiheen 1 lukemien summa on $$\begin{aligned} &881\,\text{N} + 878\,\text{N} + 883\,\text{N} \\ &= 2642\,\text{N} \end{aligned}$$, joten keskiarvo on $880{,}7\,\text{N}$. Vaiheessa 2 summa on $2354\,\text{N}$ ja keskiarvo $784{,}7\,\text{N}$. Vaiheessa 3 summa on $2069\,\text{N}$ ja keskiarvo $689{,}7\,\text{N}$.
**Kaava:** Newtonin toinen laki: $\Sigma F_y = ma_y$. Silloin $T - mg = m a_y$, joten $a_y = \dfrac{T - mg}{m}$. Suurin nopeus on $v_\text{max} = a_1 \Delta t_1$. Matkat ovat $h_1 = \tfrac12 a_1 \Delta t_1^2$, $h_2 = v_\text{max}\,\Delta t_2$ ja $h_3 = \tfrac12 v_\text{max}\,\Delta t_3$, koska kolmannessa vaiheessa nopeus pienenee tasaisesti nollaan. Korkeus on $h = h_1 + h_2 + h_3$
**Muunnokset:** Voimat ovat newtoneina, massa kilogrammoina ja ajat sekunteina. Muunnoksia ei tarvita. Paino on $mg = 80\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 = 784{,}8\,\text{N}$.
**Sijoitus:** Kiihtyvyydet:
```latex
\begin{aligned}
a_1 &= \frac{880{,}7 - 784{,}8}{80}\,\frac{\text{m}}{\text{s}^2} \\
&= 1{,}20\,\text{m/s}^2 \\
a_2 &= \frac{784{,}7 - 784{,}8}{80}\,\frac{\text{m}}{\text{s}^2} \\
&\approx 0 \\
a_3 &= \frac{689{,}7 - 784{,}8}{80}\,\frac{\text{m}}{\text{s}^2} \\
&= -1{,}19\,\text{m/s}^2
\end{aligned}
```
Suurin nopeus on $v_\text{max} = 1{,}198\,\text{m/s}^2\cdot 2{,}0\,\text{s} = 2{,}397\,\text{m/s}$. Matkat:
```latex
\begin{aligned}
h_1 &= \tfrac12\cdot 1{,}198\,\tfrac{\text{m}}{\text{s}^2}\cdot (2{,}0\,\text{s})^2 \\
&= 2{,}40\,\text{m} \\
h_2 &= 2{,}397\,\tfrac{\text{m}}{\text{s}}\cdot 4{,}0\,\text{s} \\
&= 9{,}59\,\text{m} \\
h_3 &= \tfrac12\cdot 2{,}397\,\tfrac{\text{m}}{\text{s}}\cdot 2{,}0\,\text{s} \\
&= 2{,}40\,\text{m}
\end{aligned}
```
Korkeus on $h = 2{,}40\,\text{m} + 9{,}59\,\text{m} + 2{,}40\,\text{m} = 14{,}38\,\text{m}$.
**Vastaus:** a) Voimakuvio ja yhtälö ovat yllä. b) $a_1 \approx 1{,}2\,\text{m/s}^2$ ylös, $a_2 \approx 0$ ja $a_3 \approx -1{,}2\,\text{m/s}^2$ eli kiihtyvyys alas. c) Kolmannessa vaiheessa kokonaisvoima osoittaa alas. Siksi köyden voima on painoa pienempi, vaikka nopeus osoittaa ylös. Kuorma hidastuu. Kiihtyvyyden suunta on kokonaisvoiman suunta. Se ei ole liikkeen suunta. d) $h \approx 14{,}4\,\text{m}$. Kahdella merkitsevällä numerolla se on $14\,\text{m}$ kuten massa $80\,\text{kg}$. Vastauslaatikkoon käy tarkempi arvo $14{,}4\,\text{m}$.
**Järkevyys:** Tasaisessa vaiheessa köyden voima $785\,\text{N}$ on sama kuin paino $785\,\text{N}$, kuten pitää. Nopeuden muutokset kumoavat toisensa. Vaiheessa 3 nopeus pienenee $$\begin{aligned} &1{,}19\,\text{m/s}^2\cdot 2{,}0\,\text{s} \\ &= 2{,}38\,\text{m/s} \end{aligned}$$. Se on lähes koko nopeus $2{,}40\,\text{m/s}$, joten nosto päättyy levossa kuten tehtävässä. Korkeus on myös suurimman nopeuden ja ajan tulo. Kiihdytys- ja hidastusvaihe kattavat yhdessä saman matkan kuin tasainen nopeus ajassa $2{,}0\,\text{s}$. Siksi $h = v_\text{max}\cdot 6{,}0\,\text{s} = 2{,}397\,\text{m/s}\cdot 6{,}0\,\text{s} = 14{,}4\,\text{m}$.

## fy4-5-L1-09
**Kysytty:** mikä neljästä voimakuviosta esittää oikein ne voimat, jotka vaikuttavat vaakasuoralla lattialla tasaisella nopeudella työnnettävään laatikkoon.
**Periaate:** Voimakuvioon piirretään vain valittuun kappaleeseen vaikuttavat voimat, ja jokaisella on aiheuttaja. Kun nopeus on vakio, kiihtyvyys on nolla. Silloin Newtonin toisen lain mukaan kokonaisvoima on nolla sekä vaaka- että pystysuunnassa.
**Mallivastaus:** Oikea on voimakuvio C. Laatikko on vuorovaikutuksessa kolmen kappaleen kanssa. Maa vetää sitä alaspäin (paino $\overline{G}$, keskipisteestä). Lattia tukee sitä ylöspäin (tukivoima $\overline{N}$, alapinnasta) ja vastustaa liukumista (kitkavoima $\overline{F}_\mu$ vasemmalle, alapinnan kulmasta). Työntäjä työntää sitä oikealle (voima $\overline{F}$). Liikeyhtälöt ovat, kun $x$ osoittaa oikealle ja $y$ ylös:

$x$: $F - F_\mu = 0$

$y$: $N - G = 0$

Siis $F = F_\mu$ ja $N = G$, joten vastakkaisten nuolten pitää olla yhtä pitkät, kuten kuviossa C. Kuviossa A työntövoima on kitkaa suurempi. Silloin kokonaisvoima osoittaisi oikealle ja laatikko kiihtyisi. Kuviossa B on ylimääräinen voima $\overline{F}_\text{k}$. Se on työntäjään vaikuttava vastavoima. Kuviossa D nopeus on piirretty voimaksi, vaikka sillä ei ole aiheuttajaa.

## fy4-5-L2-08
**Annettu:** $m = 2{,}5\,\text{kg}$, kappale on kitkattomalla vaakasuoralla jäällä, yksi ruutu on $2{,}0\,\text{N}$. Kuviosta luetut komponentit: $F_{1x} = 5$ ruutua, $F_{1y} = 6$ ruutua, $F_{2x} = -2$ ruutua ja $F_{2y} = -2$ ruutua
**Kysytty:** kappaleen kiihtyvyyden suuruus $a$ yksikössä $\text{m/s}^2$. Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu.
**Periaate:** Kokonaisvoima on kaikkien voimien vektorisumma. Newtonin toisen lain mukaan kokonaisvoima määrää kiihtyvyyden. Pystysuunnassa paino ja jään tukivoima kumoavat toisensa. Siksi vain kuvan vaakasuorat voimat ratkaisevat.
**Kuvaajan lukeminen:** Kumpikin nuoli alkaa kappaleen kulmasta ja päättyy ruudukon risteykseen. Komponentit luetaan ruutujen määristä. Nuoli $\overline{F}_1$ kulkee $5$ ruutua oikealle ja $6$ ruutua ylös. Nuoli $\overline{F}_2$ kulkee $2$ ruutua vasemmalle ja $2$ ruutua alas. Yksi ruutu on $2{,}0\,\text{N}$.
**Voimakuvio:** Kappale on suorakulmio ylhäältä katsottuna. Akseli $x$ osoittaa oikealle ja $y$ ylös. Voimat $\overline{F}_1$ ja $\overline{F}_2$ on piirretty samoihin suuntiin kuin tehtävän kuvassa. Niiden pituudet ovat samassa suhteessa.
```voimakuvio
F_1 15,62 50,19
F_2 5,657 225
a 53,13
akselit 0
```
**Kaava:** Kokonaisvoima on voimien vektorisumma: $\Sigma\overline{F} = \overline{F}_1 + \overline{F}_2$. Akseleittain $\Sigma F_x = F_{1x} + F_{2x}$ ja $\Sigma F_y = F_{1y} + F_{2y}$, joten $\Sigma F = \sqrt{(\Sigma F_x)^2 + (\Sigma F_y)^2}$. Newtonin toinen laki: $\Sigma F = ma$, joten $a = \dfrac{\Sigma F}{m} = \dfrac{\sqrt{(F_{1x} + F_{2x})^2 + (F_{1y} + F_{2y})^2}}{m}$
**Muunnokset:** Ruudut muunnetaan newtoneiksi: $5\cdot 2{,}0\,\text{N} = 10\,\text{N}$, $6\cdot 2{,}0\,\text{N} = 12\,\text{N}$ ja $2\cdot 2{,}0\,\text{N} = 4{,}0\,\text{N}$.
**Sijoitus:** $F_{1x} + F_{2x} = 10\,\text{N} - 4{,}0\,\text{N} = 6{,}0\,\text{N}$ ja $F_{1y} + F_{2y} = 12\,\text{N} - 4{,}0\,\text{N} = 8{,}0\,\text{N}$, joten $a = \dfrac{\sqrt{(6{,}0\,\text{N})^2 + (8{,}0\,\text{N})^2}}{2{,}5\,\text{kg}} = \dfrac{10\,\text{N}}{2{,}5\,\text{kg}} = 4{,}0\,\text{m/s}^2$
**Vastaus:** $4{,}0\,\text{m/s}^2$. Vastauksessa on kaksi merkitsevää numeroa, koska massa $2{,}5\,\text{kg}$ ja ruudun arvo $2{,}0\,\text{N}$ on annettu kahdella numerolla. Kiihtyvyys osoittaa kokonaisvoiman suuntaan, kulmaan $53^\circ$ $x$-akselista kohti $+y$-suuntaa.
**Järkevyys:** Kokonaisvoima $10\,\text{N}$ on pienempi kuin voimien suuruuksien summa $15{,}6\,\text{N} + 5{,}7\,\text{N} = 21{,}3\,\text{N}$, koska $\overline{F}_2$ vetää osittain vastaan. Arvio: $10\,\text{N} : 2{,}5\,\text{kg} = 4{,}0\,\text{m/s}^2$. Voimat $6{,}0\,\text{N}$ ja $8{,}0\,\text{N}$ muodostavat suorakulmaisen kolmion, jonka hypotenuusa on $10\,\text{N}$.
