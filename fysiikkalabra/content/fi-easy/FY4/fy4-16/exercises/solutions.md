## fy4-16-L1-01
**Annettu:** $m = 70{,}0\,\text{kg}$, hissin kiihtyvyys $a = 0{,}80\,\text{m/s}^2$ ylöspäin; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** lattian tukivoima $N$ yksikössä $\text{N}$
**Periaate:** Ihminen seisoo hississä paikallaan, joten hän kiihtyy hissin mukana. Newtonin toisen lain mukaan kiihtyvyyden määrää kokonaisvoima. Ylöspäin kiihtyvässä hississä tukivoiman on siis oltava painoa suurempi.
**Voimakuvio:** Piirrä ihminen suorakulmiona. Positiivinen suunta on ylös. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Lattian tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa ylös. Tukivoima on painoa pidempi. Kiihtyvyys ylös merkitään erikseen, ja se ei ole voima.
```voimakuvio
pinta 0
G 686,7
N 742,7 työntö
a ylös
```
**Kaava:** Newtonin toinen laki $\Sigma F = ma$. Positiivinen suunta ylös: $\Sigma F = N - G$ ja $G = mg$, joten $N - mg = ma$ ja $N = m(g + a)$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Muunnoksia ei tarvita.
**Sijoitus:** $N = 70{,}0\,\text{kg}\cdot(9{,}81 + 0{,}80)\,\text{m/s}^2 = 70{,}0\,\text{kg}\cdot 10{,}61\,\text{m/s}^2 = 742{,}7\,\text{N}$
**Vastaus:** $743\,\text{N}$ ylöspäin. Vastauksessa on kolme merkitsevää numeroa, kuten lähtöarvoissa (massassa $70{,}0\,\text{kg}$).
**Järkevyys:** Paino on $$\begin{aligned} &70{,}0\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \\ &\approx 687\,\text{N} \end{aligned}$$. Tukivoima on siitä $ma = 56\,\text{N}$ suurempi, noin $8\,\%$. Kiihtyvyys on noin $8\,\%$ putoamiskiihtyvyydestä. Osuudet täsmäävät.

## fy4-16-L1-02
**Annettu:** $m = 90{,}0\,\text{kg}$, ilmanvastus $F_\text{v} = 2{,}10\,\text{kN}$, hyppääjä liikkuu alas; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** kokonaisvoima $\Sigma F$ yksikössä $\text{kN}$ ja sen suunta
**Periaate:** Hyppääjään vaikuttavat Maa (paino) ja ilma (ilmanvastus). Kokonaisvoima on voimien vektorisumma. Hyppääjä liikkuu alas, joten ilmanvastus osoittaa ylös eli painoa vastaan.
**Voimakuvio:** Piirrä hyppääjä varjoineen suorakulmiona. Positiivinen suunta on ylös. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Ilmanvastus $\overline{F}_\text{v}$ alkaa yläpinnasta ja osoittaa ylös. Ilmanvastus on yli kaksi kertaa painon pituinen.
```voimakuvio
G 882,9
F_v 2100 ylös
a ylös
```
**Kaava:** $\Sigma F = F_\text{v} - G$, ja $G = mg$, joten $\Sigma F = F_\text{v} - mg$
**Muunnokset:** $2{,}10\,\text{kN} = 2{,}10\cdot 1000\,\text{N} = 2100\,\text{N}$. Lopuksi tulos muutetaan takaisin kilonewtoneiksi.
**Sijoitus:** $\Sigma F = 2100\,\text{N} - 90{,}0\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 = 2100\,\text{N} - 882{,}9\,\text{N} = 1217{,}1\,\text{N} \approx 1{,}22\,\text{kN}$
**Vastaus:** $1{,}22\,\text{kN}$ ylöspäin. Vastauksessa on kolme merkitsevää numeroa, kuten lähtöarvoissa (massassa $90{,}0\,\text{kg}$ ja ilmanvastuksessa $2{,}10\,\text{kN}$).
**Järkevyys:** Ilmanvastus on noin $2{,}4$ kertaa paino $883\,\text{N}$. Ylöspäin jää siis noin $1{,}4$ painon verran eli noin $1{,}2\,\text{kN}$. Kokonaisvoima osoittaa ylös, vaikka hyppääjä liikkuu alas. Siksi hän hidastuu.

## fy4-16-L1-03
**Annettu:** korkeusero $h = 3{,}20\,\text{m}$, alkunopeus $v_1 = 0$, kitka ja ilmanvastus jätetään huomiotta; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** nopeus $v_2$ kourun lopussa yksikössä $\text{m/s}$
**Voimakuvio:** Piirrä lapsi suorakulmiona, joka on kallistettu kourun pinnan suuntaan. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa suoraan alas. Kourun tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa kohtisuoraan pinnasta ulos. Kitkaa ei ole, eikä liikesuuntaan osoittavaa voimaa. Nopeus merkitään erikseen, eikä se ole voima.
```voimakuvio
pinta -30
G 300
N 259,8
a alas
v alas
```
**Periaate:** Lapseen vaikuttavat paino ja kourun tukivoima. Tukivoima on kohtisuorassa liikettä vastaan, joten se ei tee työtä. Kitka jätetään huomiotta, joten mekaaninen energia säilyy. Kourun muodolla ei ole merkitystä, vain korkeuserolla.
**Kaava:** Mekaanisen energian säilyminen $E_\text{alku} = E_\text{loppu}$. Nollataso kourun loppuun: alussa $E_\text{alku} = E_\text{p} = mgh$ ja lopussa $E_\text{loppu} = E_\text{k} = \tfrac12 mv_2^2$, joten $mgh = \tfrac12 mv_2^2$, $v_2^2 = 2gh$ ja $v_2 = \sqrt{2gh}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Muunnoksia ei tarvita. Massaa ei tarvita, koska se supistuu pois.
**Sijoitus:** $v_2 = \sqrt{2\cdot 9{,}81\,\text{m/s}^2\cdot 3{,}20\,\text{m}} = \sqrt{62{,}78\,\text{m}^2/\text{s}^2} = 7{,}924\,\text{m/s}$
**Vastaus:** $7{,}92\,\text{m/s}$. Vastauksessa on kolme merkitsevää numeroa, kuten lähtöarvoissa (korkeudessa $3{,}20\,\text{m}$).
**Järkevyys:** $7{,}9\,\text{m/s}$ on noin $29\,\text{km/h}$. Se sopii jäiseen kouruun. Oikeasti kitka ja ilmanvastus pienentävät nopeutta hieman. Tulos on siis yläraja.

## fy4-16-L1-04
**Annettu:** alkunopeus $v_1 = 6{,}0\,\text{m/s}$, loppunopeus $v_2 = 0$, $\mu = 0{,}080$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** liukumismatka $s$ yksikössä $\text{m}$
**Periaate:** Kysytään matkaa, jolla liike-energia kuluu loppuun, joten käytetään energiaperiaatetta. Korkeus ei muutu, ja kitka on ainoa voima, joka tekee työtä. Kitkan negatiivinen työ muuttaa liike-energian sisäenergiaksi. Kitkavoima saadaan voimakuviosta.
**Voimakuvio:** Piirrä pulkka suorakulmiona. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Lumen tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa ylös, ja se on painon pituinen. Liukukitka $\overline{F}_\mu$ alkaa alapinnan takakulmasta ja osoittaa taaksepäin. Eteenpäin osoittavaa voimaa ei ole. Pystysuunnassa $N - mg = 0$, joten $F_\mu = \mu mg$.
```voimakuvio
pinta 0
G 100
N 100
F_mu 8 vasen
a vasen
```
**Kaava:** Energiaperiaate: $E_\text{k,loppu} = E_\text{k,alku} + W$, kun $E_\text{k} = \tfrac12 mv^2$. Kitkan työ on $W = -F_\mu s$ ja $F_\mu = \mu N = \mu mg$, joten $0 = \tfrac12 mv_1^2 - \mu mg s$ ja $s = \dfrac{v_1^2}{2\mu g}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Muunnoksia ei tarvita. Massa supistuu pois.
**Sijoitus:** $s = \dfrac{(6{,}0\,\text{m/s})^2}{2\cdot 0{,}080\cdot 9{,}81\,\text{m/s}^2} = \dfrac{36\,\text{m}^2/\text{s}^2}{1{,}5696\,\text{m/s}^2} = 22{,}94\,\text{m}$
**Vastaus:** $23\,\text{m}$. Vastauksessa on kaksi merkitsevää numeroa, kuten lähtöarvoissa (nopeudessa $6{,}0\,\text{m/s}$ ja kitkakertoimessa $0{,}080$).
**Järkevyys:** Hidastuvuus on $\mu g \approx 0{,}8\,\text{m/s}^2$. Pysähtyminen kestää noin $6\,\text{m/s} : 0{,}8\,\text{m/s}^2 \approx 7{,}5\,\text{s}$. Keskinopeus on $3\,\text{m/s}$, joten matka on noin $23\,\text{m}$. Pulkkamäen tasaisella tämä on tavallinen liukumismatka.

## fy4-16-L1-05
**Annettu:** $\mu = 0{,}15$, nopeus on vakio, ilmanvastus jätetään huomiotta
**Kysytty:** rinteen kaltevuuskulma $\alpha$ asteina
**Periaate:** Nopeus on vakio, joten Newtonin toisen lain mukaan kokonaisvoima on nolla. Se on nolla sekä rinteen suunnassa että rinnettä vastaan kohtisuorassa suunnassa. Painon rinteen suuntainen komponentti ja liukukitka kumoavat toisensa.
**Voimakuvio:** Piirrä pulkka suorakulmiona rinteen suuntaisesti. Akseli $x$ osoittaa rinnettä alas ja akseli $y$ kohtisuoraan rinteestä ulos. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa suoraan alas. Tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa kohtisuoraan rinteestä ulos. Liukukitka $\overline{F}_\mu$ alkaa alapinnan ylemmästä kulmasta ja osoittaa rinnettä ylös. Piirrä painon komponentit katkoviivoin.
```voimakuvio
pinta -8,53
G 100
N 98,89
F_mu 14,83 ylös
a 0
akselit -8,53
komponentit G
```
**Kaava:** Vakionopeus, joten $\Sigma F = 0$ molemmissa suunnissa, ja $F_\mu = \mu N$. $y$: $N - mg\cos\alpha = 0$; $x$: $mg\sin\alpha - F_\mu = 0$, joten $mg\sin\alpha = \mu N = \mu mg\cos\alpha$, $\tan\alpha = \mu$ ja $\alpha = \tan^{-1}\mu$
**Muunnokset:** Kitkakerroin on yksikötön. Kulma saadaan asteina, kun laskin on asteasetuksella. Muunnoksia ei siis tarvita.
**Sijoitus:** $\alpha = \tan^{-1} 0{,}15 = 8{,}531^\circ$
**Vastaus:** $8{,}5^\circ$. Vastauksessa on kaksi merkitsevää numeroa, kuten lähtöarvoissa (kitkakertoimessa $0{,}15$).
**Järkevyys:** Pienillä kulmilla $\tan\alpha \approx \alpha$ radiaaneina, ja $0{,}15\,\text{rad} \approx 8{,}6^\circ$. Kulma on loiva, ja se sopii. Jyrkemmässä rinteessä pulkka kiihtyisi. Loivemmassa rinteessä se hidastuisi. Massa supistui pois.

## fy4-16-L2-01
**Annettu:** $m = 60{,}0\,\text{kg}$, vaa'an lukema $\tfrac{N}{g} = 66{,}5\,\text{kg}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** hissin kiihtyvyys $a$ yksikössä $\text{m/s}^2$ ja sen suunta
**Periaate:** Vaaka mittaa tukivoimaa. Lukema on suurempi kuin massa, joten tukivoima on painoa suurempi. Silloin kokonaisvoima osoittaa ylös. Newtonin toisen lain mukaan myös kiihtyvyys osoittaa ylös.
**Voimakuvio:** Piirrä opiskelija suorakulmiona. Positiivinen suunta on ylös. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa ylös. Tukivoima on painoa pidempi.
```voimakuvio
pinta 0
G 588,6
N 652,4 työntö
a ylös
```
**Kaava:** Newtonin toinen laki $\Sigma F = ma$. Positiivinen suunta ylös: $N - mg = ma$, joten $a = \dfrac{N - mg}{m}$. Kun lukema on $L = \tfrac{N}{g}$, $N = Lg$ ja $a = g\left(\dfrac{L}{m} - 1\right)$
**Muunnokset:** Lukema muutetaan tukivoimaksi kertomalla se luvulla $g$: $N = 66{,}5\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 = 652{,}4\,\text{N}$.
**Sijoitus:** $a = 9{,}81\,\text{m/s}^2\cdot\left(\dfrac{66{,}5\,\text{kg}}{60{,}0\,\text{kg}} - 1\right) = 9{,}81\,\text{m/s}^2\cdot 0{,}10833 = 1{,}063\,\text{m/s}^2$
**Vastaus:** $1{,}1\,\text{m/s}^2$ ylöspäin. Vastauksessa on kaksi merkitsevää numeroa, koska erotus $66{,}5\,\text{kg} - 60{,}0\,\text{kg} = 6{,}5\,\text{kg}$ tunnetaan kahdella numerolla.
**Järkevyys:** Lukema on noin $11\,\%$ suurempi kuin massa. Siksi kiihtyvyys on noin $11\,\%$ putoamiskiihtyvyydestä eli noin $1\,\text{m/s}^2$. Hissi joko lähtee ylös tai hidastaa alaspäin mennessään. Kummassakin kiihtyvyys osoittaa ylös.

## fy4-16-L2-02
**Annettu:** $L = 18{,}0\,\text{m}$, $\alpha = 12{,}0^\circ$, $v_1 = 0$, $v_2 = 5{,}10\,\text{m/s}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** liukukitkakerroin $\mu$ (yksikötön)
**Periaate:** Nopeus tunnetaan rinteen alussa ja lopussa, joten käytetään energiaperiaatetta. Paino tekee työtä potentiaalienergian kautta. Tukivoima ei tee työtä. Liukukitka tekee negatiivisen työn koko rinteen matkalla. Kitkavoima saadaan voimakuviosta.
**Voimakuvio:** Piirrä pulkka suorakulmiona rinteen suuntaisesti. Akseli $x$ osoittaa rinnettä alas ja akseli $y$ kohtisuoraan rinteestä ulos. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa suoraan alas. Tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa kohtisuoraan rinteestä ulos. Liukukitka $\overline{F}_\mu$ alkaa alapinnan ylemmästä kulmasta ja osoittaa rinnettä ylös. $y$-suunnassa $N = mg\cos\alpha$, joten $F_\mu = \mu mg\cos\alpha$.
```voimakuvio
pinta -12
G 100
N 97,81
F_mu 13,43 ylös
a alas
akselit -12
komponentit G
```
**Kaava:** Energiaperiaate, nollataso juurelle: $E_\text{alku} = E_\text{p} = mgh$, kun $h = L\sin\alpha$, ja $E_\text{loppu} = E_\text{k} = \tfrac12 mv_2^2$. Kitkan työ on $W_\mu = -F_\mu L$, ja $F_\mu = \mu N = \mu mg\cos\alpha$. Siis $E_\text{alku} + W_\mu = E_\text{loppu}$, eli $$\begin{aligned} &mgL\sin\alpha \\ &- \mu mg\cos\alpha\cdot L \\ &= \tfrac12 mv_2^2 \end{aligned}$$, joten $\mu = \dfrac{gL\sin\alpha - \tfrac12 v_2^2}{gL\cos\alpha}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Muunnoksia ei tarvita. Massa supistuu pois.
**Sijoitus:** Osoittaja on $$\begin{aligned} &9{,}81\cdot 18{,}0\cdot\sin 12{,}0^\circ\,\tfrac{\text{m}^2}{\text{s}^2} \\ &- \tfrac12\cdot 5{,}10^2\,\tfrac{\text{m}^2}{\text{s}^2} \\ &= 36{,}71\,\tfrac{\text{m}^2}{\text{s}^2} - 13{,}01\,\tfrac{\text{m}^2}{\text{s}^2} \\ &= 23{,}71\,\tfrac{\text{m}^2}{\text{s}^2} \end{aligned}$$ ja nimittäjä $9{,}81\cdot 18{,}0\cdot\cos 12{,}0^\circ\,\tfrac{\text{m}^2}{\text{s}^2} = 172{,}72\,\tfrac{\text{m}^2}{\text{s}^2}$, joten $\mu = \dfrac{23{,}71}{172{,}72} = 0{,}1373$
**Vastaus:** $0{,}137$. Vastauksessa on kolme merkitsevää numeroa, kuten lähtöarvoissa (rinteen pituudessa $18{,}0\,\text{m}$, kulmassa $12{,}0^\circ$ ja nopeudessa $5{,}10\,\text{m/s}$).
**Järkevyys:** Ilman kitkaa nopeus olisi pudotuskorkeudesta $h = 18{,}0\,\text{m}\cdot\sin 12{,}0^\circ \approx 3{,}74\,\text{m}$ laskettu $$\begin{aligned} &\sqrt{2\cdot 9{,}81\cdot 3{,}74}\,\text{m/s} \\ &\approx 8{,}6\,\text{m/s} \end{aligned}$$. Kitka vie siis noin kaksi kolmasosaa energiasta. Kerroin on pienempi kuin $\tan 12{,}0^\circ \approx 0{,}21$. Niin pitää olla, koska pulkka kiihtyy.

## fy4-16-L2-03
**Annettu:** $m = 80{,}0\,\text{kg}$, $v_1 = 52{,}0\,\text{m/s}$, $v_2 = 6{,}0\,\text{m/s}$, pudotus $h = 145\,\text{m}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** muiksi energiamuodoiksi muuttuva mekaaninen energia $|\Delta E_\text{mek}|$ yksikössä $\text{kJ}$
**Voimakuvio:** Piirrä hyppääjä varjoineen suorakulmiona. Positiivinen suunta on alas. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Ilmanvastus $\overline{F}_\text{v}$ alkaa yläpinnasta ja osoittaa ylös. Nopeus alas merkitään erikseen, eikä se ole voima. Ilmanvastus on liikettä vastaan, joten sen työ on negatiivinen.
```voimakuvio
G 784,8
F_v 1520,8 ylös
a ylös
v alas
```
**Periaate:** Energiaperiaatteen mukaan mekaanisen energian muutos on muiden voimien kuin painon tekemä työ. Tässä se on ilmanvastuksen negatiivinen työ. Sekä liike-energia että potentiaalienergia pienenevät, ja molempien muutos lasketaan mukaan.
**Kaava:** Mekaaninen energia $E_\text{mek} = E_\text{k} + E_\text{p}$, kun $E_\text{k} = \tfrac12 mv^2$ ja $E_\text{p} = mgh$. Nollataso lopputilanteen korkeudelle: $E_\text{alku} = \tfrac12 mv_1^2 + mgh$ ja $E_\text{loppu} = \tfrac12 mv_2^2$. Muutos $\Delta E_\text{mek} = E_\text{loppu} - E_\text{alku}$, joten $|\Delta E_\text{mek}| = \dfrac{m\left(v_1^2 - v_2^2\right)}{2} + mgh$
**Muunnokset:** Lasketaan jouleina. Lopuksi tulos muutetaan kilojouleiksi: $1\,\text{kJ} = 1000\,\text{J}$.
**Sijoitus:** $$\begin{aligned} &|\Delta E_\text{mek}| \\ &= \tfrac12\cdot 80{,}0\,\text{kg}\cdot\left(52{,}0^2 - 6{,}0^2\right)\,\text{m}^2/\text{s}^2 \\ &+ 80{,}0\,\text{kg}\cdot 9{,}81\,\text{m/s}^2\cdot 145\,\text{m} \\ &= 106\,720\,\text{J} + 113\,796\,\text{J} \\ &= 220\,516\,\text{J} \\ &\approx 221\,\text{kJ} \end{aligned}$$
**Vastaus:** $221\,\text{kJ}$. Vastauksessa on kolme merkitsevää numeroa, kuten lähtöarvoissa (massassa $80{,}0\,\text{kg}$ ja nopeudessa $52{,}0\,\text{m/s}$).
**Järkevyys:** Kumpikin osa on noin $110\,\text{kJ}$. Liike-energia pienenee lähes kokonaan ($\tfrac12\cdot 80\cdot 52^2\,\text{J} \approx 108\,\text{kJ}$). Potentiaalienergia pienenee $mgh \approx 800\,\text{N}\cdot 145\,\text{m} \approx 116\,\text{kJ}$. Energia ei katoa. Se muuttuu ilman liikkeeksi ja lopulta sisäenergiaksi.

## fy4-16-L2-04
**Annettu:** $m = 850\,\text{kg}$, nostokorkeus $h = 12{,}0\,\text{m}$, aika $t = 15{,}0\,\text{s}$, nopeus on vakio; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** köyden teho $P$ yksikössä $\text{kW}$
**Periaate:** Nopeus on vakio, joten Newtonin toisen lain mukaan köyden jännitysvoima on yhtä suuri kuin paino. Köysi vetää liikkeen suuntaan, joten se tekee positiivisen työn $W = Th$. Työ kasvattaa korin potentiaalienergiaa. Teho on työ jaettuna ajalla, kuten luvussa *Vesi- ja tuulivoima energian muuntajina*, $E = Pt$.
**Voimakuvio:** Piirrä hissikori kuormineen suorakulmiona. Positiivinen suunta on ylös. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Köyden jännitysvoima $\overline{T}$ alkaa yläpinnasta ja osoittaa ylös. Voimat ovat yhtä pitkiä. Nopeus ylös merkitään erikseen, eikä se ole voima.
```voimakuvio
G 8338,5
T 8338,5 90
a 0
v ylös
```
**Kaava:** Vakionopeus, joten $\Sigma F = 0$: $T - mg = 0$ ja $T = mg$. Työ $W = Fs$, tässä $W = Th = mgh$. Energia $E = Pt$ ja $E = W$, joten $P = \dfrac{W}{t} = \dfrac{mgh}{t}$
**Muunnokset:** Lasketaan watteina. Lopuksi tulos muutetaan kilowateiksi: $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** $P = \dfrac{850\,\text{kg}\cdot 9{,}81\,\text{m/s}^2\cdot 12{,}0\,\text{m}}{15{,}0\,\text{s}} = \dfrac{100\,062\,\text{J}}{15{,}0\,\text{s}} = 6670{,}8\,\text{W} \approx 6{,}67\,\text{kW}$
**Vastaus:** $6{,}67\,\text{kW}$. Vastauksessa on kolme merkitsevää numeroa, kuten lähtöarvoissa (korkeudessa $12{,}0\,\text{m}$ ja ajassa $15{,}0\,\text{s}$).
**Järkevyys:** Nopeus on $12{,}0\,\text{m} : 15{,}0\,\text{s} = 0{,}80\,\text{m/s}$, ja jännitysvoima on noin $8{,}3\,\text{kN}$. Tulo $8{,}3\,\text{kN}\cdot 0{,}80\,\text{m/s} \approx 6{,}7\,\text{kW}$ täsmää. Hissimoottorin teho on tavallisesti muutamia kilowatteja. Moottori tarvitsee häviöiden takia enemmän.

## fy4-16-L3-01
**Annettu:** korkeusero $h = 4{,}50\,\text{m}$, $\mu = 0{,}120$ koko matkalla, rinteen osat $25^\circ$ ja $10^\circ$, $v_1 = 0$ ja lopussa $v_2 = 0$
**Kysytty:** vaakasuora matka $x$ huipusta pysähtymiskohtaan yksikössä $\text{m}$
**Periaate:** Pulkka on alussa ja lopussa levossa. Energiaperiaatteen mukaan kitkan negatiivinen työ on silloin yhtä suuri kuin potentiaalienergian väheneminen. Suoralla pinnalla kitkan työ on $-\mu mg$ kertaa vaakasuora matka, koska rinteessä $N = mg\cos\alpha$ ja $L\cos\alpha$ on rinteen vaakasuora pituus. Rinteen osien kulmia ei siis tarvita.
**Voimakuvio:** Piirrä pulkka kummallakin rinteen osalla suorakulmiona rinteen suuntaisesti. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Tukivoima $\overline{N}$ osoittaa kohtisuoraan rinteestä ulos, ja $N = mg\cos\alpha$. Liukukitka $\overline{F}_\mu$ osoittaa rinnettä ylös. Tasaisella $N = mg$ ja kitka osoittaa taaksepäin. Tukivoima ei tee työtä missään kohdassa.
```voimakuvio
pinta -25
G 100
N 90,63
F_mu 10,88 ylös
a alas
---
pinta 0
G 100
N 100
F_mu 12 vasen
a vasen
```
**Kaava:** Energiaperiaate: alussa $E_\text{alku} = mgh$ ja lopussa levossa $E_\text{loppu} = 0$, ja kitkan työ on $W_\mu = -F_\mu s$, $F_\mu = \mu N$. Rinteessä $N = mg\cos\alpha$ ja vaakasuora osuus on $x = s\cos\alpha$, tasaisella $N = mg$ ja $x = s$, joten jokaisen osan kitkatyö on $-\mu mg x$. Osien vaakamatkat $x_\text{a}$, $x_\text{b}$ ja $x_\text{c}$: $E_\text{alku} + W_\mu = E_\text{loppu}$, eli $$\begin{aligned} &mgh \\ &- \mu mg(x_\text{a} + x_\text{b} + x_\text{c}) \\ &= 0 \end{aligned}$$, joten $x = x_\text{a} + x_\text{b} + x_\text{c} = \dfrac{h}{\mu}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, ja kitkakerroin on yksikötön. Muunnoksia ei tarvita.
**Sijoitus:** $x = \dfrac{4{,}50\,\text{m}}{0{,}120} = 37{,}5\,\text{m}$
**Vastaus:** $37{,}5\,\text{m}$. Vastauksessa on kolme merkitsevää numeroa, kuten lähtöarvoissa (korkeudessa $4{,}50\,\text{m}$ ja kitkakertoimessa $0{,}120$).
**Järkevyys:** Kummankin rinteen osan kaltevuus on suurempi kuin $\tan^{-1} 0{,}120 \approx 6{,}8^\circ$. Siksi pulkka liukuu koko rinteen eikä pysähdy kesken. Tulos ei riipu massasta eikä rinteen muodosta. Pienempi kitka antaisi pidemmän matkan, kuten pitää. Oikeasti tukivoima ja kitka kasvavat hetkeksi mutkissa. Pulkka pysähtyisi silloin hieman aikaisemmin.

## fy4-16-L3-02
**Annettu:** $m = 75{,}0\,\text{kg}$; kuvaajasta tukivoima $N = 650\,\text{N}$ hetkestä $1{,}0\,\text{s}$ hetkeen $3{,}0\,\text{s}$; hissi lähtee levosta; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** hissin suurin nopeus $v$ yksikössä $\text{m/s}$
**Periaate:** Hissi kiihtyy alaspäin silloin, kun tukivoima on painoa pienempi. Nopeus on suurimmillaan tämän vaiheen lopussa. Newtonin toisen lain mukaan kiihtyvyys saadaan voimista. Kun voimat ovat vakiot, kiihtyvyys on vakio, ja luvun *Kiihtyvyys ja tasaisesti kiihtyvä liike* mukaan $v = v_0 + at$.
**Voimakuvio:** Piirrä ihminen suorakulmiona. Positiivinen suunta on alas. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa ylös. Tukivoima on painoa lyhyempi.
```voimakuvio
pinta 0
G 735,8
N 650 työntö
a alas
```
**Kuvaajan lukeminen:** Paino on $75{,}0\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 = 735{,}75\,\text{N}$. Levossa ja tasaisella nopeudella lukema on yhtä suuri. Hetkestä $1{,}0\,\text{s}$ hetkeen $3{,}0\,\text{s}$ käyrä on $650\,\text{N}$:n ruudukkoviivalla. Se on painoa pienempi, joten hissi kiihtyy alaspäin ajan $\Delta t = 2{,}0\,\text{s}$. Hetkestä $6{,}0\,\text{s}$ alkaen lukema on painoa suurempi, joten hissi hidastuu.
**Kaava:** Newtonin toinen laki $\Sigma F = ma$. Positiivinen suunta alas: $mg - N = ma$, joten $a = g - \dfrac{N}{m}$. Vakiokiihtyvyys levosta lähtien: $v = v_0 + at$ ja $v_0 = 0$, joten $v = a\Delta t = \left(g - \dfrac{N}{m}\right)\Delta t$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Muunnoksia ei tarvita.
**Sijoitus:** $v = \left(9{,}81\,\text{m/s}^2 - \dfrac{650\,\text{N}}{75{,}0\,\text{kg}}\right)\cdot 2{,}0\,\text{s} = 1{,}1433\,\text{m/s}^2\cdot 2{,}0\,\text{s} = 2{,}287\,\text{m/s}$
**Vastaus:** $2{,}3\,\text{m/s}$ alaspäin. Vastauksessa on kaksi merkitsevää numeroa, kuten lähtöarvoissa (kuvaajasta luetussa ajassa $2{,}0\,\text{s}$).
**Järkevyys:** Hidastusvaiheessa lukema on $800\,\text{N}$. Hidastuvuus on silloin $$\begin{aligned} &(800 - 735{,}75)\,\text{N} \\ &: 75{,}0\,\text{kg} \\ &\approx 0{,}86\,\text{m/s}^2 \end{aligned}$$. Nopeus $2{,}3\,\text{m/s}$ häviää noin $2{,}7\,\text{s}$:ssa. Se vastaa kuvaajan hidastusvaihetta noin hetkestä $6{,}0\,\text{s}$ hetkeen $8{,}7\,\text{s}$. Tavallisen hissin nopeus on $1$–$3\,\text{m/s}$.

## fy4-16-L3-03
**Annettu:** $m = 70{,}0\,\text{kg}$, $v_1 = 50{,}0\,\text{m/s}$, $v_2 = 6{,}0\,\text{m/s}$, pudotus $h = 60{,}0\,\text{m}$, ilmanvastus oletetaan vakioksi; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** ilmanvastuksen suuruus $F_\text{v}$ yksikössä $\text{kN}$
**Periaate:** Nopeudet tunnetaan matkan alussa ja lopussa, joten käytetään energiaperiaatetta. Ilmanvastus on ainoa muu voima kuin paino. Se osoittaa liikettä vastaan, joten sen työ on $W_\text{v} = -F_\text{v} h$. Energiaperiaatteesta saadaan työ ja työstä voima.
**Voimakuvio:** Piirrä hyppääjä varjoineen suorakulmiona. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Ilmanvastus $\overline{F}_\text{v}$ alkaa yläpinnasta ja osoittaa ylös. Ilmanvastus on paljon painoa pidempi, koska hyppääjä hidastuu. Nopeus alas merkitään erikseen, eikä se ole voima.
```voimakuvio
G 686,7
F_v 2124 ylös
a ylös
v alas
```
**Kaava:** Liike-energiat ovat $E_{\text{k}0} = \tfrac12 mv_1^2$ ja $E_\text{k} = \tfrac12 mv_2^2$, potentiaalienergia $E_\text{p} = mgh$ ja ilmanvastuksen työ $W_\text{v} = -F_\text{v} h$. Nollataso lopputilanteen korkeudelle: $E_\text{alku} + W_\text{v} = E_\text{loppu}$, eli $E_{\text{k}0} + mgh - F_\text{v} h = E_\text{k}$, joten $F_\text{v} = mg + \dfrac{E_{\text{k}0} - E_\text{k}}{h}$
**Muunnokset:** Lasketaan newtoneina. Lopuksi tulos muutetaan kilonewtoneiksi: $1\,\text{kN} = 1000\,\text{N}$.
**Sijoitus:** $E_{\text{k}0} = \tfrac12\cdot 70{,}0\,\text{kg}\cdot(50{,}0\,\text{m/s})^2 = 87\,500\,\text{J}$ ja $E_\text{k} = \tfrac12\cdot 70{,}0\,\text{kg}\cdot(6{,}0\,\text{m/s})^2 = 1260\,\text{J}$, joten $$\begin{aligned} &F_\text{v} = 70{,}0\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \\ &+ \dfrac{87\,500\,\text{J} - 1260\,\text{J}}{60{,}0\,\text{m}} \\ &= 686{,}7\,\text{N} + 1437{,}3\,\text{N} \\ &= 2124\,\text{N} \\ &\approx 2{,}12\,\text{kN} \end{aligned}$$
**Vastaus:** $2{,}12\,\text{kN}$ ylöspäin. Vastauksessa on kolme merkitsevää numeroa, kuten lähtöarvoissa (massassa $70{,}0\,\text{kg}$, nopeudessa $50{,}0\,\text{m/s}$ ja matkassa $60{,}0\,\text{m}$).
**Järkevyys:** Ilmanvastus on noin kolme kertaa paino $687\,\text{N}$. Kokonaisvoima osoittaa siis ylös, ja hyppääjä hidastuu, kuten pitää. Liikeyhtälöstä hidastuvuus on $$\begin{aligned}&(2124 - 687)\,\text{N} : 70{,}0\,\text{kg} \\ &\approx 20{,}5\,\text{m/s}^2\end{aligned}$$. Silloin $\tfrac12(v_1^2 - v_2^2) : a \approx 1232 : 20{,}5 \approx 60\,\text{m}$, kuten tehtävässä.

## fy4-16-L1-06
**Kysytty:** miten vaa'an lukema on verrattuna lukemaan, kun ylöspäin liikkuva hissi hidastaa pysähtyäkseen.
**Periaate:** Vaaka mittaa tukivoimaa $N$. Newtonin toinen laki sanoo: tukivoima ja paino määräävät kiihtyvyyden. Liikkeen suunta ei sitä määrää. Ylöspäin liikkuva hissi, joka hidastaa, kiihtyy alaspäin. Siksi kokonaisvoima osoittaa alas.
**Mallivastaus:** Vaa'an lukema on pienempi kuin levossa. Kun positiivinen suunta on alas, $mg - N = ma$. Siksi $N = m(g - a)$ on pienempi kuin paino $mg$. Väite "lukema on suurempi, koska hissi liikkuu ylös" sekoittaa nopeuden ja kiihtyvyyden. Lukemaan vaikuttaa vain kiihtyvyys.

Väite "lukema on sama, koska massa ei muutu" unohtaa, että vaaka mittaa tukivoimaa eikä massaa. Lukema ei ole nolla, koska hissin hidastuvuus on paljon pienempi kuin $g$.

## fy4-16-L1-07
**Kysytty:** mikä väite laskuvarjohyppääjän mekaanisesta energiasta on oikea, kun hän laskeutuu tasaisella nopeudella.
**Periaate:** Mekaaninen energia on liike-energian ja potentiaalienergian summa. Energiaperiaatteen mukaan sen muutos on muiden voimien kuin painon tekemä työ. Tässä se on ilmanvastuksen työ. Ilmanvastus osoittaa liikettä vastaan, joten sen työ on negatiivinen.
**Mallivastaus:** Mekaaninen energia pienenee. Nopeus ei muutu, joten liike-energia pysyy samana. Korkeus kuitenkin pienenee, joten potentiaalienergia pienenee. Ilmanvastus tekee negatiivista työtä ja muuttaa mekaanisen energian sisäenergiaksi. Väite "energia säilyy, koska nopeus ei muutu" ottaa huomioon vain liike-energian.

Väite "energia säilyy, koska paino ja ilmanvastus kumoavat toisensa" sekoittaa kokonaisvoiman ja energian. Voimien summa on nolla, joten liike-energia ei muutu. Ilmanvastuksen työ ei kuitenkaan ole nolla.

Mekaaninen energia ei kasva, koska painon työ muuttaa vain potentiaalienergiaa ja ilmanvastus vie saman määrän pois.

## fy4-16-L1-08
**Annettu:** $m = 20{,}0\,\text{kg}$, $\alpha = 30{,}0\,{}^\circ$, $\mu = 0{,}200$, pulkka liukuu rinnettä alas; oppilaan tulos $39{,}2\,\text{N}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** oppilaan virhe ja oikea liukukitkavoima $F_\mu$ yksikössä $\text{N}$
**Periaate:** Liukukitka on $F_\mu = \mu N$. Tukivoima $N$ saadaan voimakuvion avulla rinteen suuntaa vastaan kohtisuorassa suunnassa. Pulkka ei kiihdy tähän suuntaan. Siksi tukivoima kumoaa vain painon rinnettä vastaan kohtisuoran komponentin. Oppilas oletti, että tukivoima kumoaa koko painon. Se pätee vain vaakasuoralla pinnalla.
**Voimakuvio:** Piirrä pulkka suorakulmiona rinteen suuntaisesti. Akseli $x$ osoittaa rinnettä alas ja akseli $y$ kohtisuoraan rinteestä ulos. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa suoraan alas. Tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa kohtisuoraan rinteestä ulos. Se on painoa lyhyempi. Liukukitka $\overline{F}_\mu$ alkaa alapinnan ylemmästä kulmasta ja osoittaa rinnettä ylös. Piirrä painon komponentit katkoviivoilla.
```voimakuvio
pinta -30
G 196,2
N 169,9
F_mu 33,98 ylös
a alas
akselit -30
komponentit G
```
**Kaava:** Liukukitka $F_\mu = \mu N$. Kohtisuoraan rinnettä ei kiihtyvyyttä, joten $\Sigma F_y = 0$: $N - mg\cos\alpha = 0$ ja $N = mg\cos\alpha$, joten $F_\mu = \mu N = \mu mg\cos\alpha$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Muunnoksia ei tarvita.
**Sijoitus:** $N = 20{,}0\,\text{kg}\cdot 9{,}81\,\text{m/s}^2\cdot\cos 30{,}0\,{}^\circ = 169{,}9\,\text{N}$, joten $F_\mu = 0{,}200\cdot 169{,}9\,\text{N} = 33{,}98\,\text{N}$
**Vastaus:** $34{,}0\,\text{N}$ rinnettä ylös. Oppilaan virhe oli kirjoittaa $N = mg$ rinteellä. Oikein on $N = mg\cos\alpha$. Vastauksessa on kolme merkitsevää numeroa, kuten massassa $20{,}0\,\text{kg}$ ja kulmassa $30{,}0\,{}^\circ$.
**Järkevyys:** Rinteellä tukivoima on pienempi kuin paino $196{,}2\,\text{N}$. Painon rinteen suuntainen osa ei paina pintaa vasten. Oppilaan tulos $39{,}2\,\text{N}$ on liian suuri tekijällä $1 : \cos 30{,}0\,{}^\circ \approx 1{,}15$. Tarkistus: $34{,}0\,\text{N}\cdot 1{,}155 \approx 39{,}2\,\text{N}$. Painon rinteen suuntainen komponentti on $mg\sin\alpha = 98{,}1\,\text{N}$. Pulkka kiihtyy siis alas, kuten pitää.

## fy4-16-L2-05
**Annettu:** $m = 62{,}0\,\text{kg}$; taulukosta $v = 0$ hetkellä $t = 0$ ja $v = 1{,}20\,\text{m/s}$ hetkellä $t = 3{,}0\,\text{s}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** hissin kiihtyvyys $a$ ja lattian tukivoima $N$ yksikössä $\text{N}$
**Periaate:** Kiihtyvyys on nopeuden muutos jaettuna ajalla. Se on $(t,v)$-kuvaajan kulmakerroin. Ihminen kiihtyy hissin mukana. Newtonin toisen lain mukaan tukivoiman ja painon erotus antaa kiihtyvyyden.
**Kuvaajan lukeminen:** Taulukossa nopeus kasvaa tasaisesti. Jokaisella $0{,}5\,\text{s}$:n välillä se kasvaa noin $0{,}2\,\text{m/s}$. Kiihtyvyys on siis lähes vakio, ja sen voi laskea ensimmäisen ja viimeisen rivin avulla. Pisteet ovat kaukana toisistaan, joten yhden mittauksen virhe vaikuttaa vähän.
**Voimakuvio:** Piirrä ihminen suorakulmiona. Positiivinen suunta on ylös. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Lattian tukivoima $\overline{N}$ alkaa alhaalta ja osoittaa ylös alapintaan asti. Se on painoa pidempi. Kiihtyvyys ylös merkitään erikseen, eikä se ole voima.
```voimakuvio
pinta 0
G 608,2
N 633 työntö
a ylös
```
**Kaava:** Kiihtyvyys $a = \dfrac{v_2 - v_1}{t_2 - t_1}$. Newtonin toinen laki $\Sigma F = ma$, positiivinen suunta ylös: $N - mg = ma$, joten $N = m(g + a)$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Muunnoksia ei tarvita.
**Sijoitus:** $a = \dfrac{1{,}20\,\text{m/s} - 0}{3{,}0\,\text{s} - 0} = 0{,}400\,\text{m/s}^2$ ja $N = 62{,}0\,\text{kg}\cdot(9{,}81 + 0{,}400)\,\text{m/s}^2 = 62{,}0\,\text{kg}\cdot 10{,}21\,\text{m/s}^2 = 633{,}0\,\text{N}$
**Vastaus:** $633\,\text{N}$ ylöspäin. Vastauksessa on kolme merkitsevää numeroa, kuten massassa $62{,}0\,\text{kg}$.
**Järkevyys:** Paino on $$\begin{aligned} &62{,}0\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \\ &\approx 608\,\text{N} \end{aligned}$$. Tukivoima on siitä $ma \approx 25\,\text{N}$ suurempi, eli noin $4\,\%$. Kiihtyvyys on noin $4\,\%$ putoamiskiihtyvyydestä, joten osuudet täsmäävät. Taulukon keskiosasta, pisteistä $t = 1{,}0\,\text{s}$ ja $t = 2{,}0\,\text{s}$, saadaan $a = 0{,}38\,\text{m/s}^2$. Kiihtyvyys on siis lähes sama koko ajan.

## fy4-16-L2-06
**Annettu:** taulukosta paikat $x$ hetkillä $t = 0$, $1{,}0\,\text{s}$, $4{,}0\,\text{s}$ ja $5{,}0\,\text{s}$; vaakasuora pinta, ilmanvastus jätetään huomiotta; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** liukukitkakerroin $\mu$ (yksikötön)
**Periaate:** Aikavälin keskinopeus on siirtymä jaettuna ajalla. Tasaisesti hidastuvassa liikkeessä se on yhtä suuri kuin nopeus välin keskellä. Kahden välin keskinopeuksista saadaan siis hidastuvuus. Vaakasuoralla pinnalla kitka on ainoa vaakasuora voima. Newtonin toinen laki antaa silloin kitkakertoimen.
**Kuvaajan lukeminen:** Ensimmäisellä sekunnilla pulkka kulkee $3{,}62\,\text{m} - 0 = 3{,}62\,\text{m}$. Keskinopeus on siis $3{,}62\,\text{m/s}$, ja se on nopeus hetkellä $t = 0{,}5\,\text{s}$. Viimeisellä sekunnilla pulkka kulkee $10{,}03\,\text{m} - 9{,}57\,\text{m} = 0{,}46\,\text{m}$. Keskinopeus on $0{,}46\,\text{m/s}$ hetkellä $t = 4{,}5\,\text{s}$.
**Voimakuvio:** Piirrä pulkka suorakulmiona. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa ylös, ja se on yhtä pitkä kuin paino. Liukukitka $\overline{F}_\mu$ alkaa alapinnan takakulmasta ja osoittaa taaksepäin. Eteenpäin osoittavaa voimaa ei ole. Pystysuunnassa $N = mg$. Vaakasuunnassa $-\mu mg = ma$, kun positiivinen suunta on liikkeen suunta.
```voimakuvio
pinta 0
G 100
N 100
F_mu 8,05 vasen
a vasen
```
**Kaava:** Keskinopeus $v = \dfrac{\Delta x}{\Delta t}$ ja hidastuvuus $\left|a\right| = \dfrac{v_1 - v_2}{t_2 - t_1}$. Vaakasuunnassa Newtonin toinen laki $\Sigma F = ma$, $F_\mu = \mu N$ ja $N = mg$, joten $\mu mg = m\left|a\right|$ ja $\mu = \dfrac{\left|a\right|}{g}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä. Muunnoksia ei tarvita. Massa supistuu pois.
**Sijoitus:** $\left|a\right| = \dfrac{3{,}62\,\text{m/s} - 0{,}46\,\text{m/s}}{4{,}5\,\text{s} - 0{,}5\,\text{s}} = 0{,}790\,\text{m/s}^2$ ja $\mu = \dfrac{0{,}790\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}0805$
**Vastaus:** $0{,}081$. Vastauksessa on kaksi merkitsevää numeroa, kuten viimeisen sekunnin matkassa $0{,}46\,\text{m}$.
**Järkevyys:** Muiden välien keskinopeudet ovat $2{,}76\,\text{m/s}$, $2{,}05\,\text{m/s}$ ja $1{,}14\,\text{m/s}$. Ne pienenevät noin $0{,}8\,\text{m/s}$ sekunnissa. Hidastuvuus on siis lähes vakio, kuten kitkan aiheuttamassa liikkeessä pitääkin. Kerroin $0{,}08$ on pieni, kuten liukuvalle pulkalle lumella pitääkin. Se on myös pienempi kuin $1$.

## fy4-16-L2-07
**Annettu:** viisi kulmaa $17{,}5\,{}^\circ$, $18{,}0\,{}^\circ$, $18{,}5\,{}^\circ$, $17{,}0\,{}^\circ$ ja $18{,}0\,{}^\circ$; tönäisty laatikko liukuu tasaisella nopeudella
**Kysytty:** a) liukukitkakerroin $\mu$ kulmien keskiarvosta; b) kertoimen vaihteluväli ja vaihtelu keskiarvon ympärillä
**Periaate:** Laatikko tönäistään liikkeelle. Muuten mitattaisiin kulma, jossa levossa oleva laatikko lähtee liukumaan, ja se kulma riippuu lepokitkasta. Kun tönäisty laatikko liukuu tasaisella nopeudella, kokonaisvoima on nolla. Painon rinteen suuntainen komponentti kumoaa liukukitkan. Kitka on $\mu mg\cos\alpha$, joten $\tan\alpha = \mu$. Mittauksissa on satunnaista vaihtelua. Siksi kulmaksi otetaan keskiarvo. Vaihtelua kuvataan mittausten ääriarvojen välillä.
**Voimakuvio:** Piirrä laatikko suorakulmiona laudan suuntaisesti. Akseli $x$ osoittaa lautaa alas ja akseli $y$ kohtisuoraan laudasta ulos. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa suoraan alas. Tukivoima $\overline{N}$ alkaa alapinnasta ja osoittaa kohtisuoraan laudasta ulos. Liukukitka $\overline{F}_\mu$ osoittaa lautaa ylös. Voimat kumoavat toisensa rinteen suunnassa ja sitä vastaan kohtisuorassa suunnassa.
```voimakuvio
pinta -17,8
G 100
N 95,2
F_mu 30,6 ylös
a 0
akselit -17,8
komponentit G
```
**Kaava:** Tasainen nopeus, joten $\Sigma F = 0$, ja $F_\mu = \mu N$. $y$: $N = mg\cos\alpha$; $x$: $mg\sin\alpha - \mu N = 0$, joten $mg\sin\alpha = \mu mg\cos\alpha$ ja $\mu = \tan\alpha$. Keskiarvo $\alpha_{\text{ka}} = \dfrac{\text{summa}}{5}$
**Muunnokset:** Kulma on asteina, ja laskimen asteasetus on päällä. Kitkakerroin on yksikötön.
**Sijoitus:** a) Kulmien summa on $$\begin{aligned} &17{,}5\,{}^\circ + 18{,}0\,{}^\circ + 18{,}5\,{}^\circ \\ &+ 17{,}0\,{}^\circ + 18{,}0\,{}^\circ \\ &= 89{,}0\,{}^\circ \end{aligned}$$, joten $\alpha_{\text{ka}} = \dfrac{89{,}0\,{}^\circ}{5} = 17{,}8\,{}^\circ$ ja $\mu = \tan 17{,}8\,{}^\circ = 0{,}321$. b) Pienimmästä kulmasta $\tan 17{,}0\,{}^\circ = 0{,}306$ ja suurimmasta $\tan 18{,}5\,{}^\circ = 0{,}335$, joten vaihteluvälin puolikas on $\dfrac{0{,}335 - 0{,}306}{2} \approx 0{,}015$
**Vastaus:** a) $\mu = 0{,}321$. Tarkkuus on kolme merkitsevää numeroa, kuten keskiarvokulmassa $17{,}8\,{}^\circ$. b) Kerroin vaihtelee välillä $0{,}306 \ldots 0{,}335$, eli $\mu \approx 0{,}32 \pm 0{,}02$. Vaihtelu on noin $5\,\%$ kertoimesta. Se on yksinkertainen arvio mittausten hajonnasta.
**Järkevyys:** Kerroin $0{,}32$ on pienempi kuin $1$. Se on samaa suuruusluokkaa kuin arkisilla kuivilla pinnoilla. Kulmien vaihtelu on vain $\pm 0{,}75\,{}^\circ$, mutta se vaikuttaa kertoimeen noin $5\,\%$. Yksi mittaus ei siis riitä. Vaihteluväli kuvaa vain satunnaista vaihtelua. Se ei kuvaa laudan karheudesta tai kosteudesta johtuvaa järjestelmällistä virhettä.

## fy4-16-L3-04
**Annettu:** rinne $\alpha = 14{,}0\,{}^\circ$, $\mu_1 = 0{,}060$; tasainen osa $\mu_2 = 0{,}150$; aita $25{,}0\,\text{m}$ rinteen juuresta. Pulkan on pysähdyttävä vähintään $5{,}0\,\text{m}$ ennen aitaa, joten tasaisen osan pituus on $d = 25{,}0\,\text{m} - 5{,}0\,\text{m} = 20{,}0\,\text{m}$; $v_1 = 0$ ja lopussa $v_2 = 0$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** b) rinteen suurin pituus $L$ yksikössä $\text{m}$; c) nopeus $v$ rinteen juurella
**Periaate:** Pulkka on alussa ja lopussa levossa. Siksi käytetään energiaperiaatetta koko matkalle. Potentiaalienergian väheneminen kuluu kitkan negatiiviseen työhön, ensin rinteessä ja sitten tasaisella. Tukivoima ei tee työtä. Rinteessä kitkavoima saadaan voimakuviosta, ja sen työ on $-\mu_1 mg\cos\alpha\cdot L$. Pidempi rinne antaisi enemmän vauhtia. Siksi suurimmalla sallitulla pituudella pulkka pysähtyy juuri $5{,}0\,\text{m}$ ennen aitaa.
**Voimakuvio:** Piirrä rinteessä pulkka suorakulmiona rinteen suuntaisesti. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa suoraan alas. Tukivoima $\overline{N}$ osoittaa kohtisuoraan rinteestä ulos, ja $N = mg\cos\alpha$. Liukukitka $\overline{F}_\mu$ osoittaa rinnettä ylös. Tasaisella paino osoittaa alas ja tukivoima ylös, ja ne ovat yhtä pitkiä. Kitka osoittaa taaksepäin. Kitka on tasaisella suurempi, koska $\mu_2 > \mu_1$. Nopeutta ei piirretä voimaksi.
<svg data-fig="fy4-16/kitka-tosi"></svg>
**Kaava:** Energiaperiaate koko matkalle, nollataso tasaiselle: alussa $E_\text{alku} = mgh$, kun $h = L\sin\alpha$, ja lopussa levossa $E_\text{loppu} = 0$. Kitkan työ on $W_\mu = -F_\mu s$ ja $F_\mu = \mu N$: rinteessä $N = mg\cos\alpha$, tasaisella $N = mg$. Siis $E_\text{alku} + W_{\mu 1} + W_{\mu 2} = E_\text{loppu}$, eli $$\begin{aligned} &mgL\sin\alpha \\ &- \mu_1 mg\cos\alpha\cdot L \\ &- \mu_2 mgd \\ &= 0 \end{aligned}$$, joten $L = \dfrac{\mu_2 d}{\sin\alpha - \mu_1\cos\alpha}$. Rinteen juurella $E_\text{alku} + W_{\mu 1} = E_\text{k}$, eli $$\begin{aligned} &mgL\sin\alpha \\ &- \mu_1 mg\cos\alpha\cdot L \\ &= \tfrac12 mv^2 \end{aligned}$$, joten $v = \sqrt{2gL\left(\sin\alpha - \mu_1\cos\alpha\right)}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, ja kitkakertoimet ovat yksikköttömiä. Massa supistuu pois molemmista yhtälöistä.
**Sijoitus:** Sulkulauseke on $\sin 14{,}0\,{}^\circ - 0{,}060\cdot\cos 14{,}0\,{}^\circ = 0{,}2419 - 0{,}0582 = 0{,}1837$, joten $L = \dfrac{0{,}150\cdot 20{,}0\,\text{m}}{0{,}1837} = 16{,}33\,\text{m}$. Juurella $v = \sqrt{2\cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2}\cdot 16{,}33\,\text{m}\cdot 0{,}1837} = 7{,}67\,\text{m/s}$
**Vastaus:** b) $16\,\text{m}$. Vastauksessa on kaksi merkitsevää numeroa, kuten kitkakertoimessa $0{,}060$. c) $7{,}7\,\text{m/s}$. Massa supistuu pois, koska sekä paino että kitka ovat verrannollisia massaan. Raskaampi lapsi saa suuremman liike-energian, mutta myös suuremman kitkavoiman. Nopeus on sama.
**Järkevyys:** Rinteen korkeus on $h = 16{,}33\,\text{m}\cdot\sin 14{,}0\,{}^\circ = 3{,}95\,\text{m}$ ja vaakamatka $$\begin{aligned} &16{,}33\,\text{m}\cdot\cos 14{,}0\,{}^\circ \\ &= 15{,}85\,\text{m} \end{aligned}$$. Kitka kuluttaa rinteessä korkeutta $0{,}060\cdot 15{,}85\,\text{m} = 0{,}95\,\text{m}$ ja tasaisella $0{,}150\cdot 20{,}0\,\text{m} = 3{,}00\,\text{m}$. Yhteensä se on $3{,}95\,\text{m}$, kuten pitää. Tasaisella pysähtymismatka on $\dfrac{v^2}{2\mu_2 g} = \dfrac{(7{,}67\,\text{m/s})^2}{2\cdot 0{,}150\cdot 9{,}81\,\text{m/s}^2} = 20{,}0\,\text{m}$. Pulkka liukuu rinteessä, koska $\tan 14{,}0\,{}^\circ = 0{,}249 > \mu_1$. Laskettu suurin pituus $16{,}3\,\text{m}$ pätee vain tehtävän oletuksilla.

Lumen oikea kitkakerroin vaihtelee. Siihen vaikuttavat esimerkiksi lämpötila, jää, lumen laatu ja pulkan pohja. Jo vähän pienempi kitkakerroin pidentäisi liukumatkaa. Siksi mallia ei voi käyttää suoraan oikean pulkkamäen turvallisuussuunnitteluun.

## fy4-16-L3-05
**Annettu:** $m = 78{,}0\,\text{kg}$; taulukosta nopeudet alaspäin hetkillä $0$ – $3{,}0\,\text{s}$ ja $4{,}0\,\text{s}$; $g = 9{,}81\,\text{m/s}^2$; positiivinen suunta alas
**Kysytty:** a) putoama matka $h$ välillä $0$–$3{,}0\,\text{s}$; b) ilmanvastus $F_\text{v}$ keskimäärin tällä matkalla yksikössä $\text{kN}$; c) onko ilmanvastus välillä $3{,}0$–$4{,}0\,\text{s}$ painoa suurempi, pienempi vai yhtä suuri
**Periaate:** Matka saadaan taulukosta. Jokaisella aikavälillä kuljettu matka on keskinopeus kertaa aikaväli. Kun alku- ja loppunopeus sekä matka tunnetaan, käytetään energiaperiaatetta. Ilmanvastus on ainoa muu voima kuin paino ja osoittaa liikettä vastaan, joten sen työ on $-F_\text{v} h$. Kohdassa c) käytetään Newtonin toista lakia: kiihtyvyyden suunta kertoo, kumpi voima on suurempi.
**Voimakuvio:** Piirrä hyppääjä varjoineen suorakulmiona. Positiivinen suunta on alas. Paino $\overline{G}$ alkaa keskipisteestä ja osoittaa alas. Ilmanvastus $\overline{F}_\text{v}$ alkaa yläpinnasta ja osoittaa ylös. Se on selvästi painoa pidempi, koska hyppääjä hidastuu. Nopeus alas merkitään erikseen, eikä se ole voima.
```voimakuvio
G 765,2
F_v 2205 ylös
a ylös
v alas
```
**Kuvaajan lukeminen:** Keskinopeudet ovat välin päätepisteiden nopeuksien keskiarvoja. Jokainen väli on $0{,}5\,\text{s}$. Suurin nopeus on alussa, $46{,}0\,\text{m/s}$. Nopeus pienenee ensin jyrkästi: ensimmäisellä välillä se pienenee $16{,}2\,\text{m/s}$, viimeisellä puolen sekunnin välillä enää $1{,}1\,\text{m/s}$. Hyppääjä liikkuu koko ajan alas, joten matkaa kertyy koko ajan.
**Kaava:** Matka on keskinopeus kertaa aika, $s = v\Delta t$, ja tasaisesti muuttuvassa liikkeessä välin keskinopeus on päätenopeuksien keskiarvo, joten $h = \sum \dfrac{v_i + v_{i+1}}{2}\,\Delta t$. Energiaperiaate, nollataso lopputilanteen korkeudelle: $E_\text{k} = \tfrac12 mv^2$, $E_\text{p} = mgh$ ja ilmanvastuksen työ $W_\text{v} = -F_\text{v} h$, $E_\text{alku} + W_\text{v} = E_\text{loppu}$, eli $E_{\text{k}0} + mgh - F_\text{v} h = E_\text{k}$, joten $F_\text{v} = mg + \dfrac{E_{\text{k}0} - E_\text{k}}{h}$. Kohdassa c) Newtonin toinen laki $\Sigma F = ma$, positiivinen suunta alas: $mg - F_\text{v} = ma$, joten $F_\text{v} = m(g - a)$
**Muunnokset:** Lasketaan newtoneina ja muutetaan lopuksi kilonewtoneiksi: $1\,\text{kN} = 1000\,\text{N}$.
**Sijoitus:** a) Välien matkat ovat $18{,}95\,\text{m}$, $12{,}475\,\text{m}$, $8{,}625\,\text{m}$, $6{,}35\,\text{m}$, $5{,}00\,\text{m}$ ja $4{,}225\,\text{m}$. Summa on $h = 55{,}625\,\text{m}$. b) Liike-energiat ovat $E_{\text{k}0} = \tfrac12\cdot 78{,}0\,\text{kg}\cdot(46{,}0\,\text{m/s})^2 = 82\,524\,\text{J}$ ja $E_\text{k} = \tfrac12\cdot 78{,}0\,\text{kg}\cdot(7{,}9\,\text{m/s})^2 = 2434\,\text{J}$, joten $$\begin{aligned} &F_\text{v} = 78{,}0\,\text{kg}\cdot 9{,}81\,\text{m/s}^2 \\ &+ \dfrac{82\,524\,\text{J} - 2434\,\text{J}}{55{,}625\,\text{m}} \\ &= 765{,}2\,\text{N} + 1439{,}8\,\text{N} \\ &= 2205\,\text{N} \end{aligned}$$. c) Välillä $3{,}0$–$4{,}0\,\text{s}$ nopeus pienenee $7{,}9\,\text{m/s}$:sta $6{,}8\,\text{m/s}$:iin, joten $a = \dfrac{6{,}8 - 7{,}9}{1{,}0}\,\text{m/s}^2 = -1{,}1\,\text{m/s}^2$. Kiihtyvyys osoittaa siis ylös, ja $F_\text{v} = 78{,}0\,\text{kg}\cdot(9{,}81 + 1{,}1)\,\text{m/s}^2 = 851\,\text{N}$
**Vastaus:** b) $2{,}21\,\text{kN}$ ylöspäin. Vastauksessa on kolme merkitsevää numeroa, kuten massassa $78{,}0\,\text{kg}$ ja nopeuksissa. a) $h = 55{,}6\,\text{m}$. c) Ilmanvastus on painoa suurempi, koska nopeus pienenee ja kiihtyvyys osoittaa ylös.
**Järkevyys:** Keskimääräinen ilmanvastus on noin $2{,}9$ kertaa paino $765\,\text{N}$. Kokonaisvoima osoittaa siis ylös ja hyppääjä hidastuu.

Aikakeskiarvo liikeyhtälöstä on pienempi: keskikiihtyvyys on $\dfrac{46{,}0 - 7{,}9}{3{,}0}\,\text{m/s}^2 = 12{,}7\,\text{m/s}^2$, jolloin $$\begin{aligned} &F_\text{v} \\ &\approx 78{,}0\,\text{kg}\cdot(9{,}81 \\ &+ 12{,}7)\,\text{m/s}^2 \\ &\approx 1{,}76\,\text{kN} \end{aligned}$$. Ero on oikea. Ilmanvastus on suurimmillaan heti avautumisen jälkeen, kun nopeus on suuri. Silloin hyppääjä kulkee pitkän matkan lyhyessä ajassa, joten matkakeskiarvo painottuu alkuun.

Lopussa ilmanvastus lähestyy painoa $765\,\text{N}$ ($851\,\text{N}$ on jo lähellä sitä).

## fy4-16-L2-08
**Kysytty:** mikä päätelmä voidaan tehdä pelkän taulukon perusteella, kun lukeman epävarmuus on $\Delta x = 1{,}0\,\text{m}$.
**Periaate:** Kahden lukeman eron voi pitää todellisena vasta, kun epävarmuusvälit $x \pm \Delta x$ eivät mene päällekkäin, eli kun ero on suurempi kuin $2\Delta x$. Jos välit menevät päällekkäin, eroa ei voi osoittaa. Se ei kuitenkaan todista, että eroa ei ole. Mittausalueen ulkopuolelle jatkettu riippuvuus on arvio eikä mittaustulos.
**Mallivastaus:** Kun lähtökorkeus kaksinkertaistuu $2{,}00\,\text{m}$:stä $4{,}00\,\text{m}$:iin, matkat kasvavat

$40{,}2\,\text{m} - 19{,}6\,\text{m} = 20{,}6\,\text{m}$

$39{,}5\,\text{m} - 20{,}3\,\text{m} = 19{,}2\,\text{m}$

Molemmat erot ovat noin kaksikymmenkertaisia epävarmuuteen $1{,}0\,\text{m}$ nähden ja paljon suurempia kuin $2\Delta x = 2{,}0\,\text{m}$. Epävarmuusvälit ovat siis selvästi erillään, ja siksi lähtökorkeus vaikuttaa matkaan. Muut päätelmät eivät kestä. Samalta korkeudelta mitattujen matkojen erot ovat

$20{,}3\,\text{m} - 19{,}6\,\text{m} = 0{,}7\,\text{m}$

$40{,}2\,\text{m} - 39{,}5\,\text{m} = 0{,}7\,\text{m}$

Ne ovat pienempiä kuin $2\Delta x = 2{,}0\,\text{m}$, joten epävarmuusvälit menevät päällekkäin. Raskaampi pulkka kulki korkeudelta $2{,}00\,\text{m}$ pidemmälle mutta korkeudelta $4{,}00\,\text{m}$ lyhyemmälle. Aineisto ei siis osoita, että raskaampi pulkka kulkisi kauemmas. Se ei kuitenkaan todista, ettei massa vaikuta lainkaan, koska alle $2\,\text{m}$:n vaikutus hukkuisi epävarmuuteen. Tulos sopii malliin $x = \tfrac{h}{\mu}$, jossa massa supistuu pois.

Matka $80\,\text{m}$ korkeudelta $8{,}00\,\text{m}$ olisi mittausalueen ulkopuolelle jatkettu arvio. Se olettaa saman kitkakertoimen koko matkalle, joten se ei ole varma tulos. Tulos on järkevä: suhde $h : x \approx 0{,}10$ on joka rivillä lähes sama ja sopii lumen ja pulkan liukukitkakertoimeksi.

## fy4-16-L2-09
**Annettu:** $m = 60{,}0\,\text{kg}$; kuvaajasta tukivoima hidastusvaiheessa $N = 550\,\text{N}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** hissin kiihtyvyyden suuruus $a$ yksikössä $\text{m/s}^2$
**Periaate:** Ihmiseen vaikuttavat paino alas ja tukivoima ylös. Newtonin toisen lain mukaan niiden summa antaa kiihtyvyyden. Levyn lukema on yhtä suuri kuin paino vain silloin, kun hissi ei kiihdy. Siksi kiihtyvyys saadaan lukeman ja painon erotuksesta.
**Kuvaajan lukeminen:** Alussa ja tasaisessa liikkeessä lukema on noin $589\,\text{N}$. Se on ihmisen paino. Hetkestä $9{,}0\,\text{s}$ alkaen lukema on ruudukkoviivalla $550\,\text{N}$. Se on painoa pienempi ja pysyy siinä noin hetkeen $12{,}2\,\text{s}$. Silloin kiihtyvyys osoittaa alas: ylöspäin liikkuva hissi hidastaa.
**Voimakuvio:** Piirrä ihminen suorakulmioksi. Positiivinen suunta on ylös. Paino $\overline{G}$ osoittaa keskipisteestä alas. Levyn tukivoima $\overline{N}$ osoittaa alapinnasta ylös. Se on painoa lyhyempi. Kiihtyvyys osoittaa alas.
```voimakuvio
pinta 0
G 588,6
N 550 työntö
a alas
```
**Kaava:** Newtonin toinen laki $\Sigma F = ma$. Positiivinen suunta ylös: $N - mg = ma$, joten $a = \dfrac{N - mg}{m}$
**Muunnokset:** Kaikki suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $a = \dfrac{550\,\text{N} - 60{,}0\,\text{kg} \cdot 9{,}81\,\text{m/s}^2}{60{,}0\,\text{kg}} = \dfrac{550\,\text{N} - 588{,}6\,\text{N}}{60{,}0\,\text{kg}} = -0{,}643\,\text{m/s}^2$
**Vastaus:** kiihtyvyyden suuruus on $0{,}64\,\text{m/s}^2$ ja suunta on alas. Vastauksessa on kaksi merkitsevää numeroa, koska tulos on voimien erotus.
**Järkevyys:** Lukema on vain noin $7\,\%$ painoa pienempi. Siksi kiihtyvyys on pieni osa putoamiskiihtyvyydestä: $0{,}643 : 9{,}81 \approx 0{,}066$. Hissi hidastaa yleensä noin $0{,}5\ldots1\,\text{m/s}^2$, joten tulos sopii.
