## fy3-15-L1-01
**Annettu:** turbiinin hyötysuhde $\eta_1 = 92{,}0\,\% = 0{,}920$, generaattorin hyötysuhde $\eta_2 = 98{,}0\,\% = 0{,}980$
**Kysytty:** koko laitoksen hyötysuhde $\eta$ prosentteina
**Periaate:** Laitos on ketju. Turbiinin ulostuloteho on generaattorin sisäänmenoteho. Kumpikin vaihe päästää läpi vain osan siihen tulevasta energiasta. Ketjun hyötysuhde on siis osahyötysuhteiden tulo.
**Kaava:** $$\begin{aligned} P_1 &= \eta_1 P_\text{o} \\
P_2 &= \eta_2 P_1 \\
\eta &= \dfrac{P_2}{P_\text{o}} \\
&= \dfrac{\eta_2 \eta_1 P_\text{o}}{P_\text{o}} \\
&= \eta_1 \eta_2
\end{aligned}
$$
**Muunnokset:** Hyötysuhteet ovat luvun osia: $92{,}0\,\% = 0{,}920$ ja $98{,}0\,\% = 0{,}980$. Lopuksi tulos kerrotaan sadalla, jotta saadaan prosentit.
**Sijoitus:** $\eta = 0{,}920 \cdot 0{,}980 = 0{,}9016 = 90{,}16\,\%$
**Vastaus:** $90{,}2\,\%$, kolme merkitsevää numeroa kuten annetuissa hyötysuhteissa $92{,}0\,\%$ ja $98{,}0\,\%$.
**Järkevyys:** Tulo on pienempi kuin kumpikaan osahyötysuhde. Niin pitääkin olla, kun tekijät ovat alle 1. Arvio: $0{,}92 \cdot 0{,}98 \approx 0{,}92 - 0{,}02 \cdot 0{,}92 \approx 0{,}90$. Vesivoimalaitos ei ole lämpövoimakone, joten sen hyötysuhde voi olla yli $90\,\%$.

## fy3-15-L1-02
**Annettu:** ilmavirran liike-energian teho $P_\text{tuuli} = 2{,}50\,\text{MW}$ ja sähköteho $P_\text{sähkö} = 1{,}05\,\text{MW}$
**Kysytty:** voimalan hyötysuhde $\eta$ prosentteina
**Periaate:** Hyötysuhde kertoo, kuinka suuri osa laitokseen tulevasta tehosta saadaan hyödyksi. Tässä tulotehona on roottorin läpi virtaavan ilman liike-energian teho. Hyötytehona on sähköverkkoon menevä teho. Loput energiasta jää ilman liikkeeseen tai muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.
**Kaava:** $\eta = \dfrac{P_\text{sähkö}}{P_\text{tuuli}}$
**Muunnokset:** Molemmat tehot ovat megawatteina, joten yksiköt supistuvat. Tulos kerrotaan sadalla, jotta saadaan prosentit.
**Sijoitus:** $\eta = \dfrac{1{,}05\,\text{MW}}{2{,}50\,\text{MW}} = 0{,}420 = 42{,}0\,\%$
**Vastaus:** $42{,}0\,\%$, kolme merkitsevää numeroa kuten tehoissa $2{,}50\,\text{MW}$ ja $1{,}05\,\text{MW}$.
**Järkevyys:** Arvio: $1 / 2{,}5 = 0{,}4$. Se vastaa tulosta. Nykyaikaisen tuulivoimalan hyötysuhde on parhaimmillaan noin 40–$45\,\%$. Tuulesta ei voi ottaa kaikkea energiaa, koska ilman on liikuttava vielä roottorin jälkeenkin. Osa roottorin ottamasta energiasta muuttuu kitkassa ja sähköisissä häviöissä sisäenergiaksi. Se siirtyy lämpönä ympäristöön.

## fy3-15-L1-03
**Annettu:** pinta-ala $A = 20{,}0\,\text{m}^2$, säteilyn teho pinta-alaa kohti $I = 1{,}00\,\tfrac{\text{kW}}{\text{m}^2}$, hyötysuhde $\eta = 0{,}210$
**Kysytty:** paneelin sähköteho $P$ kilowatteina
**Periaate:** Paneeliin osuvan säteilyn teho on intensiteetti kertaa pinta-ala. Hyötysuhde kertoo, kuinka suuri osa siitä muuttuu sähköksi. Loput heijastuu pois tai muuttuu paneelin sisäenergiaksi, joka siirtyy lämpönä ympäristöön. Sähköteho on siis $\eta$-osa ottotehosta $P_\text{o} = IA$ eli paneeliin tulevan säteilyn tehosta.
**Kaava:** $$\begin{aligned} P_\text{o} &= I A \\
\eta &= \dfrac{P}{P_\text{o}} \\
P &= \eta P_\text{o} \\
&= \eta I A
\end{aligned}
$$
**Muunnokset:** Yksiköt kulkevat mukana: $\tfrac{\text{kW}}{\text{m}^2} \cdot \text{m}^2 = \text{kW}$. Tulos tulee suoraan kilowatteina, joten muunnoksia ei tarvita.
**Sijoitus:** $P = 0{,}210 \cdot 1{,}00\,\tfrac{\text{kW}}{\text{m}^2} \cdot 20{,}0\,\text{m}^2 = 0{,}210 \cdot 20{,}0\,\text{kW} = 4{,}20\,\text{kW}$
**Vastaus:** $4{,}20\,\text{kW}$, kolme merkitsevää numeroa. Pinta-ala $20{,}0\,\text{m}^2$, intensiteetti $1{,}00\,\tfrac{\text{kW}}{\text{m}^2}$ ja hyötysuhde $0{,}210$ ovat kaikki kolmella numerolla.
**Järkevyys:** Paneeliin osuu säteilyä $20{,}0\,\text{kW}$. Siitä noin viidennes ($0{,}210 \approx 0{,}2$) on $\approx 4\,\text{kW}$. Loput $$\begin{aligned} &20{,}0\,\text{kW} - 4{,}20\,\text{kW} \\ &= 15{,}8\,\text{kW} \end{aligned}$$ lämmittää paneelia tai heijastuu pois. Pientalon katolla $4\,\text{kW}$ on tavallinen huipputeho kirkkaalla säällä.

## fy3-15-L1-04
**Annettu:** kuvan pylväistä luettuna $P_\text{o} = 400\,\text{MW}$, $P_1 = 350\,\text{MW}$, $P_2 = 150\,\text{MW}$ ja $P_3 = 140\,\text{MW}$
**Kysytty:** vaihe, jossa teho pienenee eniten, ja siinä ympäristöön lämpönä siirtyvä teho
**Periaate:** Voimalaitos toimii tasaisesti ja energia säilyy. Kun teho pienenee jossakin vaiheessa, ero siirtyy lämpönä ympäristöön. Vaiheesta ulos tuleva teho on pienempi kuin sisään tuleva teho. Ero on siinä vaiheessa syntyvä hukkalämpö.
**Kuvaajan lukeminen:** Pylväiden $P_\text{o}$, $P_1$ ja $P_2$ päät ovat ruudukon viivoilla. Ne kertovat tehot $400$, $350$ ja $150\,\text{MW}$. Sähköteho $P_3$ on vähän viivan $150\,\text{MW}$ alapuolella, noin $140\,\text{MW}$. Sitä ei tarvita vastaukseen. Tehon pieneneminen vaiheittain on $P_\text{o} - P_1 = 50\,\text{MW}$ kattilassa, $P_1 - P_2 = 200\,\text{MW}$ höyrykierrossa ja $P_2 - P_3 = 10\,\text{MW}$ generaattorissa ja muuntajassa. Suurin pudotus on pylväiden $P_1$ ja $P_2$ välissä eli höyrykierrossa.
**Kaava:** $$\begin{aligned} P_\text{o} &= P_\text{a} + P_\text{h} \\
P_\text{h} &= P_\text{o} - P_\text{a} \\
&= P_1 - P_2
\end{aligned}
$$ Tässä $P_\text{o}$ on vaiheeseen tuleva ottoteho ja $P_\text{a}$ vaiheesta lähtevä antoteho. Höyrykierrossa $P_\text{o} = P_1$ ja $P_\text{a} = P_2$.
**Muunnokset:** Ei tarvita. Kaikki tehot ovat megawatteina.
**Sijoitus:** $P_\text{h} = 350\,\text{MW} - 150\,\text{MW} = 200\,\text{MW}$
**Vastaus:** Eniten teho pienenee höyrykierrossa. Siinä lämpönä ympäristöön siirtyy $200\,\text{MW}$. Pylväiden $P_1$ ja $P_2$ päät ovat tarkasti ruudukon viivoilla. Lukemat ovat siis $350\,\text{MW}$ ja $150\,\text{MW}$. Tulos $200\,\text{MW}$ on luettu kuvaajasta. Sen tarkkuus on noin kaksi merkitsevää numeroa.
**Järkevyys:** Vaiheiden häviöt ovat yhteensä $$\begin{aligned} &50 + 200 + 10 \\ &= 260\,\text{MW} \\ &= P_\text{o} - P_3 \\ &= 400\,\text{MW} - 140\,\text{MW} \end{aligned}$$. Tase siis täsmää. Höyrykierron hyötysuhde on $150 / 350 \approx 0{,}43$. Se sopii höyrykierrolle. Höyrykierron häviö on yli $75\,\%$ koko laitoksen hukkalämmöstä.

## fy3-15-L1-05
**Annettu:** polttoaineteho $P_\text{o} = 250\,\text{MW}$, sähköteho $P_\text{s} = 75{,}0\,\text{MW}$ ja kaukolämpöteho $P_\text{k} = 150\,\text{MW}$
**Kysytty:** kokonaishyötysuhde $\eta_\text{kok}$ prosentteina
**Periaate:** Yhteistuotantolaitoksessa sekä sähkö että kaukolämpö ovat hyötyä. Molemmat lasketaan siis hyötytehoon. Hukkaan menee vain loppu. Kokonaishyötysuhde on hyötytehon osuus polttoainetehosta.
**Kaava:** $\eta_\text{kok} = \dfrac{P_\text{s} + P_\text{k}}{P_\text{o}}$
**Muunnokset:** Kaikki tehot ovat megawatteina ja yksiköt supistuvat. Tulos kerrotaan sadalla, jotta saadaan prosentit.
**Sijoitus:** $\eta_\text{kok} = \dfrac{75{,}0\,\text{MW} + 150\,\text{MW}}{250\,\text{MW}} = \dfrac{225\,\text{MW}}{250\,\text{MW}} = 0{,}900 = 90{,}0\,\%$
**Vastaus:** $90{,}0\,\%$, kolme merkitsevää numeroa. Sähköteho on annettu $0{,}1\,\text{MW}$:n ja muut tehot megawatin tarkkuudella. Summa $75{,}0 + 150 = 225\,\text{MW}$ säilyttää saman tarkkuuden. Osamäärässä $225/250$ on siis kolme numeroa.
**Järkevyys:** Tulos on yhteistuotannon tavallisella välillä 85–$90\,\%$. Hukkalämmön teho on $$\begin{aligned} &250\,\text{MW} - 225\,\text{MW} \\ &= 25\,\text{MW} \end{aligned}$$, ja $225 + 25 = 250$. Tase siis täsmää. Sähkön osuus on vain $\dfrac{75{,}0\,\text{MW}}{250\,\text{MW}} = 30\,\%$. Sähköhyötysuhde on siis pienempi kuin lauhdevoimalaitoksessa.

## fy3-15-L1-06
**Kysytty:** miksi yhteistuotantolaitoksen kokonaishyötysuhde on suurempi kuin lauhdevoimalaitoksen, kun polttoaine on sama
**Periaate:** Hyötysuhde kertoo, kuinka suuri osa polttoaineen energiasta tulee hyötykäyttöön. Polttoaineesta vapautuva energia on molemmissa sama. Ero syntyy siitä, mitä lasketaan hyödyksi. Lauhdevoimalaitoksessa hyöty on vain sähkö. Yhteistuotannossa hyöty on sähkö ja kaukolämpö: $\eta_\text{kok} = \dfrac{P_\text{s} + P_\text{k}}{P_\text{o}}$.
**Mallivastaus:** Yhteistuotannossa lauhduttimen lämpö johdetaan kaukolämpöverkkoon eikä mereen. Siksi suurempi osa polttoaineen energiasta tulee hyötykäyttöön. Polttoaineesta ei vapaudu enemmän energiaa, koska lämpöarvo on sama. Turbiini ei myöskään muuta suurempaa osaa lämmöstä sähköksi. Sähköä saadaan yleensä vähemmän kuin lauhdevoimalaitoksessa. Kaukolämpöverkko ei tuota lisää energiaa. Sähkö ja lämpö yhteensä eivät ylitä polttoainetehoa. Hukkalämpöä syntyy edelleen, mutta vähemmän.

## fy3-15-L1-07
**Annettu:** reaktorin lämpöteho $P_\text{o} = 1500\,\text{MW}$ ja sähköteho $P_\text{s} = 510\,\text{MW}$
**Kysytty:** sähköntuotannon hyötysuhde $\eta$ prosentteina
**Periaate:** Hyötysuhde kertoo, kuinka suuri osa laitokseen tuodusta tehosta tulee hyödyksi. Hyöty on tässä vain sähkö. Loput reaktorin lämmöstä siirtyy hukkalämpönä ympäristöön.
**Kaava:** $\eta = \dfrac{P_\text{s}}{P_\text{o}}$
**Muunnokset:** Molemmat tehot ovat megawatteina, joten yksiköt supistuvat. Tulos kerrotaan sadalla, jolloin saat prosentit.
**Sijoitus:** $\eta = \dfrac{510\,\text{MW}}{1500\,\text{MW}} = 0{,}340 = 34{,}0\,\%$
**Vastaus:** $34{,}0\,\%$, kolme merkitsevää numeroa kuten sähkötehossa $510\,\text{MW}$.
**Järkevyys:** Arvio: $1500 : 3 = 500$. Teho $510\,\text{MW}$ on hieman enemmän, joten hyötysuhde on hieman yli kolmannes. Hukkalämpöä syntyy $$\begin{aligned} &1500\,\text{MW} - 510\,\text{MW} \\ &= 990\,\text{MW} \end{aligned}$$. Se on noin kaksi kolmasosaa. Lämpövoimalaitoksen sähköhyötysuhde on tavallisesti 30–$40\,\%$, ja tulos on sillä välillä.

## fy3-15-L1-08
**Annettu:** polttoaineteho $P_\text{o} = 500\,\text{MW}$ ja käyntiaika $t = 1\,\text{vrk} = 24\,\text{h}$
**Kysytty:** polttoaineen energia $E$ gigawattitunteina
**Periaate:** Teho on energia aikayksikköä kohti. Kun teho on vakio, energia on teho kerrottuna ajalla.
**Kaava:** $P = \dfrac{E}{t}$, joten $E = P_\text{o}\,t$
**Muunnokset:** $1\,\text{vrk} = 24\,\text{h}$. Muunna teho gigawateiksi: $500\,\text{MW} = 0{,}500\,\text{GW}$. Silloin tulos tulee suoraan gigawattitunteina.
**Sijoitus:** $E = 0{,}500\,\text{GW} \cdot 24\,\text{h} = 12{,}0\,\text{GWh}$
**Vastaus:** $12{,}0\,\text{GWh}$, kolme merkitsevää numeroa. Teho $500\,\text{MW}$ on annettu kolmella numerolla. Vuorokausi on täsmälleen $24\,\text{h}$.
**Järkevyys:** Arvio: $500\,\text{MW} \cdot 24\,\text{h} \approx 500 \cdot 24\,\text{MWh} = 12\,000\,\text{MWh}$. Se on $12\,\text{GWh}$. Yksi tunti antaisi $0{,}5\,\text{GWh}$, ja vuorokaudessa on 24 tuntia. Luku on siis oikeaa kokoluokkaa. Sama energia on $12{,}0 \cdot 3{,}6 \cdot 10^{12}\,\text{J} \approx 4{,}3 \cdot 10^{13}\,\text{J}$.

## fy3-15-L2-01
**Annettu:** polttoaineteho $P_\text{o} = 300\,\text{MW}$, kattilan hyötysuhde $\eta_1 = 0{,}880$, höyrykierron $\eta_2 = 0{,}420$ ja generaattorin $\eta_3 = 0{,}980$
**Kysytty:** laitoksen sähköteho $P_3$ megawatteina
**Periaate:** Vaiheet ovat peräkkäin. Jokaisen vaiheen ulostuloteho on seuraavan vaiheen sisäänmenoteho. Kukin vaihe säilyttää vain $\eta$-osan tehostaan. Sähköteho on siis polttoaineteho kerrottuna kaikilla kolmella hyötysuhteella.
**Kaava:** $$\begin{aligned} P_1 &= \eta_1 P_\text{o} \\
P_2 &= \eta_2 P_1 \\
P_3 &= \eta_3 P_2 \\
&= \eta_3 \eta_2 \eta_1 P_\text{o} \\
&= \eta_1 \eta_2 \eta_3 P_\text{o}
\end{aligned}
$$
**Muunnokset:** Hyötysuhteet ovat dimensiottomia ja teho on jo megawatteina, joten muunnoksia ei tarvita.
**Sijoitus:** $P_3 = 0{,}880 \cdot 0{,}420 \cdot 0{,}980 \cdot 300\,\text{MW} = 0{,}362208 \cdot 300\,\text{MW} = 108{,}6624\,\text{MW}$
**Vastaus:** $109\,\text{MW}$, kolme merkitsevää numeroa. Hyötysuhteet $0{,}880$, $0{,}420$ ja $0{,}980$ ovat kolmella numerolla. Polttoaineteho $300\,\text{MW}$ on annettu megawatin tarkkuudella.
**Järkevyys:** Arvio: $$\begin{aligned} &0{,}9 \cdot 0{,}4 \cdot 1{,}0 \cdot 300\,\text{MW} \\ &\approx 110\,\text{MW} \end{aligned}$$. Koko ketjun hyötysuhde on $0{,}362$ eli $36\,\%$. Se on vähemmän kuin heikoin vaihe ($0{,}420$) antaisi yksin. Kattilan ja höyrykierron häviöt vievät yhdessä $1 - 0{,}880 \cdot 0{,}420 = 0{,}630$. Se on lähes kaksi kolmasosaa (noin $63\,\%$) polttoaineen energiasta.

## fy3-15-L2-02
**Annettu:** koko ketjun hyötysuhde $\eta = 0{,}380$, kattilan $\eta_1 = 0{,}900$ ja generaattorin $\eta_3 = 0{,}980$
**Kysytty:** höyrykierron hyötysuhde $\eta_2$ prosentteina
**Periaate:** Ketju on kolmen peräkkäisen vaiheen tulo. Koko ketjun hyötysuhde on siis vaiheiden hyötysuhteiden tulo. Kaksi vaihetta ja kokonaisuus tunnetaan. Puuttuva vaihe saadaan jakamalla.
**Kaava:** $$\begin{aligned} \eta &= \eta_1 \eta_2 \eta_3 \\
\eta_2 &= \dfrac{\eta}{\eta_1 \eta_3}
\end{aligned}
$$
**Muunnokset:** Hyötysuhteet ovat dimensiottomia lukuja, joten yksikkömuunnoksia ei tarvita. Lopuksi tulos kerrotaan sadalla, jotta saadaan prosentit.
**Sijoitus:** $\eta_2 = \dfrac{0{,}380}{0{,}900 \cdot 0{,}980} = \dfrac{0{,}380}{0{,}882} = 0{,}43084 = 43{,}08\,\%$
**Vastaus:** $43{,}1\,\%$, kolme merkitsevää numeroa. Kaikki kolme hyötysuhdetta, $0{,}380$, $0{,}900$ ja $0{,}980$, ovat kolmella numerolla.
**Järkevyys:** Tarkistus: $$\begin{aligned} &0{,}900 \cdot 0{,}4308 \cdot 0{,}980 \\ &= 0{,}380 \end{aligned}$$. Höyrykierron hyötysuhde on suurempi kuin koko ketjun $0{,}380$. Niin pitääkin olla, koska muut vaiheet vain pienentävät sitä. Se on hieman suurempi kuin koko lauhdevoimalaitoksen tavallinen hyötysuhde (noin $40\,\%$, tyypillisesti $38$–$42\,\%$). Kattilan ja generaattorin häviöt eivät sisälly höyrykierron hyötysuhteeseen. Höyrykierto on ketjun heikoin lenkki.

## fy3-15-L2-03
**Annettu:** sähköteho $P_\text{s} = 150\,\text{MW}$, hyötysuhde $\eta = 0{,}360$, lämpöarvo $H = 9{,}00\,\tfrac{\text{MJ}}{\text{kg}}$, aika $t = 1\,\text{h}$
**Kysytty:** poltetun hakkeen massa tunnissa $m$ tonneina
**Periaate:** Energia säilyy. Polttoaineen kemiallinen energia on joko sähköä tai hukkalämpöä. Hyötysuhde yhdistää sähkötehon polttoainetehoon. Polttoaineteho on lämpöarvo kertaa massavirta, koska lämpöarvo kertoo energian massayksikköä kohti.
**Kaava:** $$\begin{aligned} P_\text{s} &= \eta P_\text{o} \\
P_\text{o} &= \dfrac{H m}{t} \\
P_\text{s} &= \dfrac{\eta H m}{t} \\
m &= \dfrac{P_\text{s}\, t}{\eta H}
\end{aligned}
$$
**Muunnokset:** $150\,\text{MW} = 150 \cdot 10^6\,\text{W}$, $9{,}00\,\tfrac{\text{MJ}}{\text{kg}} = 9{,}00 \cdot 10^6\,\tfrac{\text{J}}{\text{kg}}$ ja $1\,\text{h} = 3600\,\text{s}$. Lopuksi $1\,\text{t} = 1000\,\text{kg}$.
**Sijoitus:** $m = \dfrac{150 \cdot 10^6\,\text{W} \cdot 3600\,\text{s}}{0{,}360 \cdot 9{,}00 \cdot 10^6\,\tfrac{\text{J}}{\text{kg}}} = 1{,}66667 \cdot 10^5\,\text{kg} = 166{,}67\,\text{t}$
**Vastaus:** $167\,\text{t}$, kolme merkitsevää numeroa. Hyötysuhde $0{,}360$ ja lämpöarvo $9{,}00\,\tfrac{\text{MJ}}{\text{kg}}$ ovat kolmella numerolla. Sähköteho $150\,\text{MW}$ on annettu megawatin tarkkuudella. Tunti on tarkka ($3600\,\text{s}$) eikä rajoita.
**Järkevyys:** Polttoaineteho on $\dfrac{150\,\text{MW}}{0{,}360} = 417\,\text{MW}$. Massavirta on $\dfrac{417 \cdot 10^6\,\text{W}}{9{,}00 \cdot 10^6\,\tfrac{\text{J}}{\text{kg}}} = 46\,\tfrac{\text{kg}}{\text{s}}$. Vuorokaudessa se on $46 \cdot 86\,400\,\text{kg} \approx 4000\,\text{t}$. Se vaatii jatkuvaa rekka- tai junakuljetusta ja sopii isoon biovoimalaitokseen.

## fy3-15-L2-04
**Annettu:** lauhduttimeen siirtyvä lämpöteho $P_\text{L} = 270\,\text{MW}$, veden lämpötilan nousu $\Delta T = 9{,}00\,\text{K}$ ja annettu ominaislämpökapasiteetti $c = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$
**Kysytty:** lauhduttimen läpi virtaava vesivirta $q_m = m/t$ tonneina sekunnissa
**Periaate:** Lauhduttimen luovuttama lämpö siirtyy kokonaan jäähdytysveteen, kun muita häviöitä ei ole. Vesi vain lämpenee eikä höyrysty. Lämpömäärälle pätee siis $Q = c m \Delta T$. Kun jaat sen ajalla, saat tehon.
**Kaava:** $$\begin{aligned} Q &= c m \Delta T \\
P_\text{L} &= \dfrac{Q}{t} \\
&= c\,\dfrac{m}{t}\,\Delta T \\
&= c\, q_m \Delta T \\
q_m &= \dfrac{P_\text{L}}{c\, \Delta T}
\end{aligned}
$$
**Muunnokset:** $270\,\text{MW} = 270 \cdot 10^6\,\text{W}$ ja $1\,\text{W} = 1\,\tfrac{\text{J}}{\text{s}}$. Lämpötilan muutos $9{,}00\,\text{K}$ on sama kelvineinä ja celsiusasteina. Lopuksi $1\,\text{t} = 1000\,\text{kg}$.
**Sijoitus:** $q_m = \dfrac{270 \cdot 10^6\,\text{W}}{4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 9{,}00\,\text{K}} = 7159{,}9\,\tfrac{\text{kg}}{\text{s}} = 7{,}1599\,\tfrac{\text{t}}{\text{s}}$
**Vastaus:** $7{,}16\,\tfrac{\text{t}}{\text{s}}$, kolme merkitsevää numeroa. Lämpötilan muutos $9{,}00\,\text{K}$ ja ominaislämpökapasiteetti $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$ ovat kolmella numerolla. Teho $270\,\text{MW}$ on annettu megawatin tarkkuudella.
**Järkevyys:** Tarkistus: $$\begin{aligned} &4190 \cdot 7160 \cdot 9{,}00\,\text{W} \\ &= 2{,}70 \cdot 10^8\,\text{W} \end{aligned}$$. Vesivirta vastaa noin $7\,\tfrac{\text{m}^3}{\text{s}}$. Se on pienen joen virtaama. Lauhdevoimalaitokset tarvitsevat suuren määrän jäähdytysvettä. Siksi ne rakennetaan merenrannalle tai joen varteen.

## fy3-15-L2-05
**Annettu:** taulukosta vuonna 2023 polttoaineen energia $E_\text{o} = 2450\,\text{GWh}$, sähkö $E_\text{s} = 735\,\text{GWh}$ ja kaukolämpö $E_\text{k} = 1470\,\text{GWh}$. Vuosien 2021 ja 2022 arvot ovat taulukossa.
**Kysytty:** vuoden 2023 kokonaishyötysuhde $\eta_\text{kok}$ prosentteina
**Periaate:** Yhteistuotantolaitoksessa sekä sähkö että kaukolämpö ovat hyötyä. Kokonaishyötysuhteessa lasketaan siis molemmat. Suhde on sama energioilla kuin tehoilla, koska laitos toimii saman ajan.
**Kaava:** $\eta_\text{s} = \dfrac{E_\text{s}}{E_\text{o}}$ ja $\eta_\text{kok} = \dfrac{E_\text{s} + E_\text{k}}{E_\text{o}}$
**Muunnokset:** Kaikki energiat ovat gigawattitunteina, joten yksiköt supistuvat. Muunnoksia ei tarvita. Tulokset kerrotaan sadalla, jolloin saat prosentit.
**Sijoitus:** Vuonna 2023 sähkön ja kaukolämmön summa on $$\begin{aligned} &735\,\text{GWh} + 1470\,\text{GWh} \\ &= 2205\,\text{GWh} \end{aligned}$$, joten $\eta_\text{kok} = \dfrac{2205\,\text{GWh}}{2450\,\text{GWh}} = 0{,}900 = 90{,}0\,\%$. Sähköhyötysuhteet ovat $\eta_\text{s} = \tfrac{840}{2400} = 35{,}0\,\%$ (2021), $\tfrac{800}{2550} = 31{,}4\,\%$ (2022) ja $\tfrac{735}{2450} = 30{,}0\,\%$ (2023). Kokonaishyötysuhteet ovat $\tfrac{2030}{2400} = 84{,}6\,\%$ (2021) ja $\tfrac{2210}{2550} = 86{,}7\,\%$ (2022).
**Vastaus:** $90{,}0\,\%$, kolme merkitsevää numeroa kuten taulukon energioissa.
**Järkevyys:** Kokonaishyötysuhde on enintään $100\,\%$ ja suurempi kuin sähköhyötysuhde, kuten pitääkin. Hukkalämpöä jää vuonna 2023 $$\begin{aligned} &2450\,\text{GWh} - 2205\,\text{GWh} \\ &= 245\,\text{GWh} \end{aligned}$$. Se on noin kymmenesosa. Kylmänä vuonna kaukolämpöä tarvitaan enemmän.

Silloin suurempi osa lauhduttimen lämmöstä tulee hyötykäyttöön ja sähköä saadaan vähemmän. Sähköhyötysuhde pieneni arvosta $35{,}0\,\%$ arvoon $30{,}0\,\%$, mutta kokonaishyötysuhde kasvoi arvosta $84{,}6\,\%$ arvoon $90{,}0\,\%$. Sähkö ja lämpö eivät silti ole yhtä arvokkaita, vaikka ne lasketaan yhteen.

## fy3-15-L2-06
**Annettu:** taulukosta ydinvoimala $P_\text{o} = 2400\,\text{MW}$ ja $P_\text{s} = 840\,\text{MW}$, kivihiilivoimala $1200\,\text{MW}$ ja $432\,\text{MW}$, biovoimala $350\,\text{MW}$ ja $112\,\text{MW}$
**Kysytty:** suurin hukkalämmön teho $P_\text{h}$ megawatteina
**Periaate:** Lauhdevoimalaitoksessa vain sähkö on hyötyä. Energia säilyy, joten polttoaine- tai reaktoriteho on sähköä tai hukkalämpöä: $P_\text{o} = P_\text{s} + P_\text{h}$. Hyötysuhde on suhdeluku. Hukkalämmön teho riippuu myös laitoksen koosta.
**Kaava:** $$\begin{aligned} \eta &= \dfrac{P_\text{s}}{P_\text{o}} \\
P_\text{o} &= P_\text{s} + P_\text{h} \\
P_\text{h} &= P_\text{o} - P_\text{s}
\end{aligned}
$$
**Muunnokset:** Kaikki tehot ovat megawatteina, joten muunnoksia ei tarvita.
**Sijoitus:** Ydinvoimala: $\eta = \tfrac{840\,\text{MW}}{2400\,\text{MW}} = 0{,}350$ ja $P_\text{h} = 2400\,\text{MW} - 840\,\text{MW} = 1560\,\text{MW}$. Kivihiilivoimala: $\eta = \tfrac{432}{1200} = 0{,}360$ ja $P_\text{h} = 1200\,\text{MW} - 432\,\text{MW} = 768\,\text{MW}$. Biovoimala: $\eta = \tfrac{112}{350} = 0{,}320$ ja $P_\text{h} = 350\,\text{MW} - 112\,\text{MW} = 238\,\text{MW}$.
**Vastaus:** $1560\,\text{MW}$ (ydinvoimala), kolme merkitsevää numeroa kuten sähkötehoissa.
**Järkevyys:** Jokaisella laitoksella $P_\text{s} + P_\text{h}$ on yhtä suuri kuin $P_\text{o}$. Esimerkiksi $840 + 1560 = 2400$. Heikoin hyötysuhde on biovoimalalla ($32{,}0\,\%$). Sillä on kuitenkin pienin hukkalämmön teho ($238\,\text{MW}$), koska laitos on pieni.

Suurin hukkalämmön teho on ydinvoimalalla, vaikka sen hyötysuhde ($35{,}0\,\%$) on lähes yhtä suuri kuin kivihiilivoimalan ($36{,}0\,\%$). Hyötysuhde ja hukkalämmön teho eivät siis ole samassa järjestyksessä.

## fy3-15-L2-07
**Annettu:** $\eta_1 = 0{,}920$ (kattila), $\eta_2 = 0{,}410$ (höyrykierto) ja $\eta_3 = 0{,}970$ (generaattori). Opiskelijan tulos on $230\,\%$.
**Kysytty:** laitoksen oikea hyötysuhde $\eta$ prosentteina ja virheen selitys
**Periaate:** Vaiheet ovat peräkkäin. Kukin vaihe päästää läpi vain oman hyötysuhteensa verran siihen tulevasta tehosta. Kun $P_1 = \eta_1 P_\text{o}$, $P_2 = \eta_2 P_1$ ja $P_3 = \eta_3 P_2$, ketjun hyötysuhde on $\eta = \dfrac{P_3}{P_\text{o}} = \eta_1\,\eta_2\,\eta_3$. Hyötysuhteet siis kerrotaan.
**Kaava:** $$\begin{aligned} P_1 &= \eta_1 P_\text{o} \\
P_2 &= \eta_2 P_1 \\
P_3 &= \eta_3 P_2 \\
\eta &= \dfrac{P_3}{P_\text{o}} \\
&= \dfrac{\eta_3 \eta_2 \eta_1 P_\text{o}}{P_\text{o}} \\
&= \eta_1\,\eta_2\,\eta_3
\end{aligned}
$$
**Muunnokset:** Hyötysuhteet ovat dimensiottomia lukuja, joten muunnoksia ei tarvita. Lopuksi tulos kerrotaan sadalla, jolloin saat prosentit.
**Sijoitus:** $\eta = 0{,}920 \cdot 0{,}410 \cdot 0{,}970 = 0{,}3659 = 36{,}6\,\%$
**Vastaus:** $36{,}6\,\%$, kolme merkitsevää numeroa kuten annetuissa hyötysuhteissa.
**Järkevyys:** Opiskelijan virhe: hyötysuhteiden summa $230\,\%$ olisi yli $100\,\%$. Se on mahdotonta, koska laitos ei voi tuottaa enemmän sähköä kuin polttoaineessa on energiaa. Jokainen vaihe pienentää jäljellä olevaa tehoa. Siksi hyötysuhteet kerrotaan eikä lasketa yhteen. Tulo $0{,}366$ on pienempi kuin heikoin vaihe $0{,}410$, kuten pitääkin, kun kaikki tekijät ovat alle 1. Arvio: $0{,}9 \cdot 0{,}4 \cdot 1{,}0 = 0{,}36$. Hukkalämpöä on $100\,\% - 36{,}6\,\% = 63{,}4\,\%$ polttoainetehosta.

## fy3-15-L2-08
**Annettu:** polttoaineteho $P_\text{o} = 1200\,\text{MW}$, vesivirta $12\,\tfrac{\text{m}^3}{\text{s}}$, veden lämpötila $8\,{}^\circ\text{C} \to 18\,{}^\circ\text{C}$, $\rho = 1000\,\tfrac{\text{kg}}{\text{m}^3}$ ja $c = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$
**Kysytty:** lauhduttimesta veteen siirtyvän lämpötehon $P_\text{L}$ suuruusluokka
**Periaate:** Veteen siirtyvä lämpöteho on $P_\text{L} = c\,q_m\,\Delta T$. Tässä $q_m$ on massavirta ($\text{kg/s}$) eli kuinka monta kilogrammaa vettä virtaa sekunnissa. Suure $\Delta T$ on veden lämpötilan nousu lauhduttimessa. Suuruusluokka riittää, joten arvoja saa pyöristää. Tiheys on silti käytettävä, ja $\Delta T$ on lämpötilojen erotus kelvineinä.
**Mallivastaus:** Massavirta:

$q_m = \rho\,\dfrac{V}{t}$

$$\begin{aligned} q_m &= 1000\,\tfrac{\text{kg}}{\text{m}^3} \cdot 12\,\tfrac{\text{m}^3}{\text{s}} \\ &= 12\,000\,\tfrac{\text{kg}}{\text{s}} \end{aligned}$$

Lämpötilan nousu:

$\Delta T = 18\,{}^\circ\text{C} - 8\,{}^\circ\text{C} = 10\,\text{K}$

Lämpöteho:

$P_\text{L} = c\,q_m\,\Delta T$

$$P_\text{L} = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 12\,000\,\tfrac{\text{kg}}{\text{s}} \cdot 10\,\text{K}$$

$P_\text{L} \approx 5{,}0 \cdot 10^8\,\text{W} = 500\,\text{MW}$

Lähin vaihtoehto on $500\,\text{MW}$. Järkevyys: tulos on noin $42\,\%$ polttoainetehosta $1200\,\text{MW}$. Se sopii siihen, että suuri osa polttoaineen energiasta siirtyy lauhduttimen kautta. Muut vaihtoehdot syntyvät virheistä. Vaihtoehto $0{,}5\,\text{MW}$ syntyy, kun tiheyttä ei käytetä. Vaihtoehto $50\,\text{MW}$ syntyy, kun kuutiometri luetaan sadaksi kilogrammaksi. Vaihtoehto $15\,000\,\text{MW}$ syntyy, kun nousuna käytetään loppulämpötilaa kelvineinä.

## fy3-15-L3-01
**Annettu:** $P_\text{o} = 600\,\text{MW}$. Pelkkä sähkö: $P_\text{s,0} = 240\,\text{MW}$. Täysi yhteistuotanto: $P_\text{s,täysi} = 180\,\text{MW}$ ja $P_\text{k,täysi} = 348\,\text{MW}$. Nyt kaukolämpöteho on $P_\text{k} = 200\,\text{MW}$.
**Kysytty:** sähköteho $P_\text{s}$ megawatteina ja kokonaishyötysuhde $\eta_\text{kok}$
**Periaate:** Tehtävän mukaan sähköteho pienenee lineaarisesti, kun kaukolämpöteho kasvaa. Kaksi ääritilaa määrittävät siis suoran. Kaukolämpöä otetaan välitilassa, joten sähköteho saadaan siltä suoralta. Kokonaishyötysuhde on sähkön ja kaukolämmön yhteisteho jaettuna polttoaineteholla.
**Kaava:** $$\begin{aligned} k &= \dfrac{P_\text{s,0} - P_\text{s,täysi}}{P_\text{k,täysi}} \\
P_\text{s} &= P_\text{s,0} - k P_\text{k} \\
\eta_\text{kok} &= \dfrac{P_\text{s} + P_\text{k}}{P_\text{o}}
\end{aligned}
$$
**Muunnokset:** Kaikki tehot ovat megawatteina ja $k$ on dimensioton luku, joten muunnoksia ei tarvita.
**Sijoitus:** $k = \dfrac{240\,\text{MW} - 180\,\text{MW}}{348\,\text{MW}} = 0{,}17241$ ja $P_\text{s} = 240\,\text{MW} - 0{,}17241 \cdot 200\,\text{MW} = 205{,}517\,\text{MW}$. Sitten $\eta_\text{kok} = \dfrac{205{,}517\,\text{MW} + 200\,\text{MW}}{600\,\text{MW}} = 0{,}67586 = 67{,}6\,\%$.
**Vastaus:** $P_\text{s} = 206\,\text{MW}$ ja $\eta_\text{kok} = 67{,}6\,\%$. Vastauksessa on kolme merkitsevää numeroa eli megawatin tarkkuus. Kaikki tehot on annettu megawatin tarkkuudella. Erotus $240 - 180 = 60\,\text{MW}$ on sillä tarkkuudella. Vähennettävä $0{,}172 \cdot 200 \approx 34\,\text{MW}$ on ykkösten tarkkuudella.
**Järkevyys:** Tulokset ovat ääritilojen välissä: sähköteho välillä $180$–$240\,\text{MW}$ ja hyötysuhde välillä $40\,\%$ ja $88\,\%$. Rajatapaus: kun $P_\text{k} = 348\,\text{MW}$, kaava antaa $240 - 60 = 180\,\text{MW}$. Jokaista kaukolämpömegawattia kohti sähköä menetetään $\tfrac{60}{348} = 0{,}17\,\text{MW}$. Yhteenlaskettu hyötysuhde ei kerro kannattavuutta. Sähkö kelpaa kaikkeen, mutta kaukolämpöä käytetään pääasiassa lämmitykseen. Kannattavuus riippuu tarpeesta ja hinnoista.

## fy3-15-L3-02
**Annettu:** sähköenergia $E = 36{,}0\,\text{GWh}$, hyötysuhde $\eta = 0{,}380$ ja hiilen lämpöarvo $H = 25{,}0\,\tfrac{\text{MJ}}{\text{kg}}$. Annettu $1\,\text{GWh} = 3{,}60 \cdot 10^{12}\,\text{J}$
**Kysytty:** vuodessa poltettavan hiilen massa $m$ kilotonneina
**Periaate:** Energia säilyy. Hiilen kemiallinen energia $Q_1$ muuttuu sähköksi hyötysuhteella $\eta$. Loput siirtyy hukkalämpönä ympäristöön. Hyötysuhteen nimittäjä on ostettu polttoaine. Polttoaineen energia on lämpöarvo kertaa massa.
**Kaava:** $$\begin{aligned} E &= \eta Q_1 \\
Q_1 &= H m \\
E &= \eta H m \\
m &= \dfrac{E}{\eta H}
\end{aligned}
$$
**Muunnokset:** $E = 36{,}0 \cdot 3{,}60 \cdot 10^{12}\,\text{J} = 1{,}296 \cdot 10^{14}\,\text{J}$ ja $H = 25{,}0 \cdot 10^6\,\tfrac{\text{J}}{\text{kg}}$. Lopuksi $1\,\text{kt} = 10^6\,\text{kg}$.
**Sijoitus:** $m = \dfrac{1{,}296 \cdot 10^{14}\,\text{J}}{0{,}380 \cdot 25{,}0 \cdot 10^6\,\tfrac{\text{J}}{\text{kg}}} = 1{,}3642 \cdot 10^7\,\text{kg} = 13{,}642\,\text{kt}$
**Vastaus:** $13{,}6\,\text{kt}$, kolme merkitsevää numeroa. Sähköenergia $36{,}0\,\text{GWh}$, hyötysuhde $0{,}380$, lämpöarvo $25{,}0\,\tfrac{\text{MJ}}{\text{kg}}$ ja muuntokerroin $3{,}60 \cdot 10^{12}\,\text{J}/\text{GWh}$ ovat kaikki kolmella numerolla.
**Järkevyys:** Arvio: $\tfrac{1{,}3 \cdot 10^{14}\,\text{J}}{0{,}4 \cdot 2{,}5 \cdot 10^7\,\tfrac{\text{J}}{\text{kg}}} \approx 1{,}3 \cdot 10^7\,\text{kg}$. Määrä vastaa noin 270 junavaunullista hiiltä, kun vaunuun mahtuu $50\,\text{t}$. Hyötysuhteita ei voi verrata suoraan. Hiilivoimalassa nimittäjä on ostettu polttoaine, joka kuluu.

Polttoaineen energiasta noin $38\,\%$ muuttuu sähköksi ja loput siirtyy hukkalämpönä ympäristöön. Palamisessa syntyy myös päästöjä. Tuulen energia ei ole varasto, jota kuluu. Tuulipuiston hyötysuhde kertoo vain, kuinka suuri osa roottorin läpi virtaavan ilman liike-energiasta saadaan sähköksi.

## fy3-15-L3-03
**Annettu:** lämmitystarve $Q_1 = 100\,\text{kWh}$, lämpökerroin $\varepsilon = 3{,}00$, voimalan hyötysuhde $\eta_\text{voimala} = 0{,}400$ ja siirron osuus $\eta_\text{siirto} = 0{,}950$
**Kysytty:** voimalaitoksen polttoaineen energia $E_\text{polttoaine}$ kilowattitunteina
**Periaate:** Lämpöpumppu siirtää lämpöä ulkoa sisälle ja käyttää siihen sähköä. Lämpökerroin kertoo lämmön ja sähkön suhteen. Sähkö on tuotettu polttoaineesta ketjussa, jonka jokainen vaihe päästää läpi vain osan energiasta. Polttoaine saadaan siis jakamalla sähkö ketjun hyötysuhteella.
**Kaava:** $$\begin{aligned} \varepsilon &= \dfrac{Q_1}{W} \\
W &= \dfrac{Q_1}{\varepsilon} \\
E_\text{polttoaine} &= \dfrac{W}{\eta_\text{siirto}\, \eta_\text{voimala}} \\
&= \dfrac{Q_1}{\eta_\text{siirto}\, \eta_\text{voimala}\, \varepsilon}
\end{aligned}
$$ Lämpöpumpussa $Q_1$ on lämpö, joka siirtyy sisälle. $W$ on sähköenergia, jota pumppu käyttää.
**Muunnokset:** Kaikki energiat ovat kilowattitunteina ja kertoimet dimensiottomia, joten muunnoksia ei tarvita.
**Sijoitus:** $E_\text{polttoaine} = \dfrac{100\,\text{kWh}}{0{,}950 \cdot 0{,}400 \cdot 3{,}00} = \dfrac{100\,\text{kWh}}{1{,}14} = 87{,}719\,\text{kWh}$
**Vastaus:** $87{,}7\,\text{kWh}$, kolme merkitsevää numeroa. Kertoimet $0{,}950$, $0{,}400$ ja $3{,}00$ ovat kolmella numerolla. Lämmitystarve $100\,\text{kWh}$ on annettu kilowattitunnin tarkkuudella.
**Järkevyys:** Suora sähkölämmitys vaatisi $\dfrac{100\,\text{kWh}}{0{,}380} = 263\,\text{kWh}$ polttoainetta ja öljykattila $\dfrac{100\,\text{kWh}}{0{,}900} = 111\,\text{kWh}$. Lämpöpumppu säästää polttoainetta eniten. Sisälle tulee käytetyn sähkön lisäksi ulkoilmasta siirretty lämpö. Sähköä tarvitaan siis vain kolmasosa lämmöstä. Suora sähkölämmitys on huonoin. Sähkön tuotannossa on jo hukkaantunut yli $60\,\%$ polttoaineen energiasta.

## fy3-15-L3-04
**Annettu:** sähkön tarve $P_\text{s} = 100\,\text{MW}$ ja kaukolämmön tarve $P_\text{k} = 200\,\text{MW}$. A: lauhdevoimalaitoksen hyötysuhde $\eta_\text{s,A} = 0{,}400$ ja lämpökattilan $\eta_\text{kat} = 0{,}900$. B: yhteistuotantolaitoksen sähköhyötysuhde $\eta_\text{s,B} = 0{,}320$ ja kaukolämpöteho $0{,}560\,P_{\text{o},\text{CHP}}$. Puuttuva lämpö tuotetaan samanlaisella lämpökattilalla ($\eta_\text{kat} = 0{,}900$).
**Kysytty:** polttoainetehojen erotus $P_{\text{o},\text{A}} - P_{\text{o},\text{B}}$ megawatteina
**Periaate:** Polttoaineteho saadaan jakamalla hyötyteho hyötysuhteella. Vaihtoehdossa A sähkö ja lämpö tuotetaan erikseen, joten polttoainetehot lasketaan yhteen. Vaihtoehdossa B laitos mitoitetaan sähkötarpeen mukaan. Laitoksen tuottama kaukolämpö vähennetään lämmöntarpeesta. Jäljelle jäävä lämpö tuotetaan kattilassa.
**Kaava:** $$\begin{aligned} P_\text{o} &= \dfrac{P_\text{hyöty}}{\eta} \\
P_{\text{o},\text{A}} &= \dfrac{P_\text{s}}{\eta_\text{s,A}} + \dfrac{P_\text{k}}{\eta_\text{kat}} \\
P_{\text{o},\text{CHP}} &= \dfrac{P_\text{s}}{\eta_\text{s,B}} \\
P_\text{k,CHP} &= 0{,}560\,P_{\text{o},\text{CHP}} \\
P_{\text{o},\text{B}} &= P_{\text{o},\text{CHP}} + \dfrac{P_\text{k} - P_\text{k,CHP}}{\eta_\text{kat}} \\
\Delta P_\text{o} &= P_{\text{o},\text{A}} - P_{\text{o},\text{B}}
\end{aligned}
$$
**Muunnokset:** Kaikki tehot ovat megawatteina ja hyötysuhteet dimensiottomia lukuja, joten muunnoksia ei tarvita.
**Sijoitus:** A: $P_{\text{o},\text{A}} = \dfrac{100\,\text{MW}}{0{,}400} + \dfrac{200\,\text{MW}}{0{,}900} = 250\,\text{MW} + 222{,}22\,\text{MW} = 472{,}22\,\text{MW}$. B: $P_{\text{o},\text{CHP}} = \dfrac{100\,\text{MW}}{0{,}320} = 312{,}5\,\text{MW}$ ja $P_\text{k,CHP} = 0{,}560 \cdot 312{,}5\,\text{MW} = 175{,}0\,\text{MW}$. Kattilan on tuotettava $$\begin{aligned} &200\,\text{MW} - 175{,}0\,\text{MW} \\ &= 25{,}0\,\text{MW} \end{aligned}$$. Kattilan polttoaineteho on siis $\dfrac{25{,}0\,\text{MW}}{0{,}900} = 27{,}78\,\text{MW}$ ja $$\begin{aligned} P_{\text{o},\text{B}} &= 312{,}5\,\text{MW} + 27{,}78\,\text{MW} \\ &= 340{,}28\,\text{MW} \end{aligned}$$. Erotus on $$\begin{aligned} &472{,}22\,\text{MW} - 340{,}28\,\text{MW} \\ &= 131{,}94\,\text{MW} \end{aligned}$$.
**Vastaus:** $132\,\text{MW}$, kolme merkitsevää numeroa kuten annetuissa hyötysuhteissa. Vaihtoehto B tarvitsee noin $28\,\%$ vähemmän polttoainetta.
**Järkevyys:** Yhteistuotannon kokonaishyötysuhde on $0{,}320 + 0{,}560 = 0{,}880$. Luku $$\begin{aligned} &0{,}880 \cdot 312{,}5\,\text{MW} \\ &= 275\,\text{MW} \end{aligned}$$ on sähkön ja lämmön summa $100\,\text{MW} + 175\,\text{MW}$. Vaihtoehdon A kokonaishyötysuhde on vain $\dfrac{300\,\text{MW}}{472{,}22\,\text{MW}} = 0{,}635$. Säästö syntyy siitä, että yhteistuotannossa lauhduttimen lämpö lämmittää kaupunkia. Lauhdevoimalaitoksessa tämä lämpö menisi mereen.

## fy3-15-L3-05
**Annettu:** $P_\text{o} = 2700\,\text{MW}$, $P_\text{s} = 900\,\text{MW}$, vesivirta $q_m = 38{,}0\,\text{t/s}$ ja $c = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$. Taulukosta lämpötilat sisään ja ulos: tammikuussa $1{,}2\,{}^\circ\text{C}$ ja $12{,}1\,{}^\circ\text{C}$, huhtikuussa $3{,}5\,{}^\circ\text{C}$ ja $14{,}2\,{}^\circ\text{C}$, heinäkuussa $17{,}8\,{}^\circ\text{C}$ ja $28{,}4\,{}^\circ\text{C}$ sekä syyskuussa $12{,}3\,{}^\circ\text{C}$ ja $23{,}2\,{}^\circ\text{C}$.
**Kysytty:** lauhduttimeen siirtyvä lämpöteho $P_\text{L}$ megawatteina
**Periaate:** Lauhduttimen lämpö lämmittää jäähdytysvettä. Lämpömäärä on $Q = cm\,\Delta T$, kun vesi pysyy nesteenä. Teho on lämpömäärä aikayksikköä kohti, joten $P_\text{L} = c\,q_m\,\Delta T$. Lämpötilan nousu vaihtelee kuukausittain hieman, joten käytetään keskiarvoa.
**Taulukon lukeminen:** Laske taulukosta nousu $\Delta T = T_\text{ulos} - T_\text{sisään}$ kunakin kuukautena: tammikuu $10{,}9\,\text{K}$, huhtikuu $10{,}7\,\text{K}$, heinäkuu $10{,}6\,\text{K}$ ja syyskuu $10{,}9\,\text{K}$. Lämpötilaero on sama celsius- ja kelvinasteikolla.
**Kaava:** $$\begin{aligned} \Delta T_\text{ka} &= \dfrac{\Sigma\,\Delta T}{4} \\
Q &= c m \Delta T_\text{ka} \\
P_\text{L} &= \dfrac{Q}{t} \\
&= c\,q_m\,\Delta T_\text{ka}
\end{aligned}
$$
**Muunnokset:** $q_m = 38{,}0\,\text{t/s} = 38\,000\,\text{kg/s}$. Tulos muunnetaan wateista megawateiksi, $1\,\text{MW} = 10^6\,\text{W}$.
**Sijoitus:** Nousujen summa on $$\begin{aligned} &10{,}9 + 10{,}7 + 10{,}6 + 10{,}9 \\ &= 43{,}1\,\text{K} \end{aligned}$$, joten $\Delta T_\text{ka} = 10{,}775\,\text{K}$. Silloin
$$\begin{aligned} P_\text{L} &= 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 38\,000\,\tfrac{\text{kg}}{\text{s}} \cdot 10{,}775\,\text{K} \\ &= 1{,}7156 \cdot 10^{9}\,\text{W} \\ &= 1716\,\text{MW} \end{aligned}$$
**Vastaus:** $1720\,\text{MW}$, kolme merkitsevää numeroa kuten vesivirrassa ja lämpötilan nousussa.
**Järkevyys:** Arvio: $$\begin{aligned} &4000 \cdot 4 \cdot 10^4 \cdot 11\,\text{W} \\ &\approx 1{,}8 \cdot 10^9\,\text{W} \end{aligned}$$. Hukkalämmön teho on $P_\text{h} = 2700\,\text{MW} - 900\,\text{MW} = 1800\,\text{MW}$. Lauhduttimen osuus siitä on $\tfrac{1716}{1800} = 95\,\%$. Loput, noin $84\,\text{MW}$, menee esimerkiksi generaattorin ja muuntajan häviöinä ilmaan. Meriveteen siirtyy vähemmän lämpöä kuin hukkalämpöä, kuten pitääkin.

Vesi on lauhduttimen jälkeen vain noin $11\,\text{K}$ ympäristöä lämpimämpää. Siksi sillä ei voi enää käytännössä tuottaa sähköä. Näin pienellä lämpötilaerolla suurin mahdollinen hyötysuhde olisi vain muutama prosentti. Energia ei kuitenkaan katoa, vaan se lämmittää merta. Heinäkuussa vesi lähtee lämpötilassa $28{,}4\,{}^\circ\text{C}$. Purkualueella meri on siis lämpimämpää kuin muualla, ja vesieliöiden olot voivat heiketä.

## fy3-15-L1-09
**Annettu:** vesivirta $q_m = 80\,\text{kg/s}$ ja lämpötilan nousu $\Delta T = 40\,\text{K}$. Taulukosta (MAFY-taulukko, ominaislämpökapasiteetit, nesteet, vesi) $c = 4{,}182\,\text{kJ/(kg}\cdot\text{K)}$.
**Kysytty:** kaukolämpöteho $P_\text{k}$ megawatteina
**Periaate:** Verkon veteen siirtyvä lämpö on $Q = cm\Delta T$. Vettä virtaa tasaisesti massa $m$ ajassa $t$. Silloin lämpöteho on $P = Q/t = c\,(m/t)\,\Delta T$. Siis $P_\text{k} = c\,q_m\,\Delta T$.
**Kaava:** $$\begin{aligned} Q &= c m \Delta T \\
P_\text{k} &= \dfrac{Q}{t} \\
&= c\,\dfrac{m}{t}\,\Delta T \\
&= c\,q_m\,\Delta T
\end{aligned}
$$
**Muunnokset:** $\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}} \cdot \dfrac{\text{kg}}{\text{s}} \cdot \text{K} = \dfrac{\text{kJ}}{\text{s}} = \text{kW}$ ja $1\,\text{MW} = 1000\,\text{kW}$
**Sijoitus:** $P_\text{k} = 4{,}182\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}} \cdot 80\,\dfrac{\text{kg}}{\text{s}} \cdot 40\,\text{K} = 13\,382\,\text{kW} = 13{,}4\,\text{MW}$
**Vastaus:** $P_\text{k} \approx 13\,\text{MW}$. Vastaus annetaan kahdella merkitsevällä numerolla, kuten tiedot $80\,\text{kg/s}$ ja $40\,\text{K}$. Arvo $c = 4{,}182\,\text{kJ/(kg}\cdot\text{K)}$ on MAFY-taulukosta (ominaislämpökapasiteetit, nesteet, vesi, $20\,{}^\circ\text{C}$). Kuumalle vedelle ero on pieni. Vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella.
**Järkevyys:** Karkea arvio: $4\,\text{kJ/(kg}\cdot\text{K)} \cdot 80\,\text{kg/s} \cdot 40\,\text{K} = 12\,800\,\text{kW} \approx 13\,\text{MW}$. Teho sopii kaupungin kaukolämpöverkon osalle. Se on pienempi kuin voimalaitoksen polttoaineteho, joka on kymmeniä tai satoja megawatteja.

## fy3-15-L2-09
**Annettu:** kuvan pylväistä luettuna höyrykierrolle sisään tuleva teho $P_1 = 350\,\text{MW}$ ja ulos tuleva teho $P_2 = 150\,\text{MW}$
**Kysytty:** höyrykierron hyötysuhde $\eta_2$ prosentteina
**Periaate:** Vaiheet ovat peräkkäin. Kunkin vaiheen ulostuloteho on sen hyötysuhteen ja sisään tulevan tehon tulo. Höyrykierron sisäänmenoteho on kattilan jälkeinen teho $P_1$. Sen ulostuloteho on $P_2$.
**Kuvaajan lukeminen:** Pylväiden $P_1$ ja $P_2$ päät ovat ruudukon viivoilla. Pylvään $P_1$ pää on kohdassa $350\,\text{MW}$. Pylvään $P_2$ pää on kohdassa $150\,\text{MW}$. Ruudukon väli on $50\,\text{MW}$. Polttoaineteho $P_\text{o}$ ja sähköteho $P_3$ eivät kuulu höyrykierron hyötysuhteeseen.
**Kaava:** $P_2 = \eta_2 P_1$. Siis $\eta_2 = \dfrac{P_2}{P_1}$.
**Muunnokset:** Molemmat tehot ovat yksikössä $\text{MW}$. Yksikkö supistuu pois. Hyötysuhde prosentteina saadaan kertomalla sadalla.
**Sijoitus:** $\eta_2 = \dfrac{150\,\text{MW}}{350\,\text{MW}} = 0{,}4286 = 42{,}86\,\%$
**Vastaus:** $\eta_2 \approx 43\,\%$. Vastaus annetaan kahdella merkitsevällä numerolla, koska tehot luetaan kuvaajasta. Kuvaajan ruudukon väli on $50\,\text{MW}$.
**Järkevyys:** Hyötysuhde on alle $100\,\%$ ja tyypillinen höyrykierrolle. Tehdään vielä riippumaton tarkistus. Kattilan hyötysuhde on $350/400 = 0{,}875$. Generaattorin ja muuntajan hyötysuhde on $140/150 = 0{,}933$. Koko ketjun hyötysuhde on $0{,}875 \cdot 0{,}4286 \cdot 0{,}933 = 0{,}350 = 140/400$. Se täsmää.

## fy3-15-L2-10
**Annettu:** sähköteho $P_\text{s} = 200\,\text{MW}$, hyötysuhde $\eta = 0{,}400$, lämpöarvo $H = 25\,\tfrac{\text{MJ}}{\text{kg}}$, aika $t = 1\,\text{vrk}$
**Kysytty:** vuorokaudessa poltetun hiilen massan $m$ suuruusluokka
**Periaate:** Hyötysuhde kertoo, kuinka suuri osa polttoaineen energiasta tulee sähkönä: $\eta = P_\text{s}/P_\text{o}$. Polttoaineesta vapautuva energia on $E = Hm$, ja se on polttoaineteho kertaa aika, $E = P_\text{o}t$. Suuruusluokka riittää. Jos kerroin kymmenpotenssin edessä on yli $3$, valitse seuraava suurempi kymmenpotenssi.
**Mallivastaus:** Polttoaineteho:

$P_\text{o} = \dfrac{P_\text{s}}{\eta}$

$$\begin{aligned} P_\text{o} &= \dfrac{200\,\text{MW}}{0{,}400} \\ &= 500\,\text{MW} \end{aligned}$$

Vuorokaudessa on $24 \cdot 3600\,\text{s} = 86\,400\,\text{s}$, joten energia on $E = P_\text{o}t$ ja hiilen massa $m = E/H$:

$m = \dfrac{P_\text{o}\,t}{H}$

$$\begin{aligned} m &= \dfrac{5{,}00 \cdot 10^{8}\,\text{W} \cdot 86\,400\,\text{s}}{2{,}5 \cdot 10^{7}\,\tfrac{\text{J}}{\text{kg}}} \\ &= 1{,}728 \cdot 10^{6}\,\text{kg} = 1728\,\text{t} \end{aligned}$$

Massa on noin $1{,}7 \cdot 10^{6}\,\text{kg} \approx 1700\,\text{t}$. Kerroin $1{,}7$ on alle $3$, joten suuruusluokka on $10^{3}\,\text{t}$. Muut vaihtoehdot syntyvät virheistä: $10^{2}\,\text{t}$, kun käytetään tuntia vuorokauden sijasta, $10^{4}\,\text{t}$, kun lämpöarvo luetaan kymmenesosaksi, ja $10^{6}\,\text{t}$, kun se luetaan tuhannesosaksi.
**Järkevyys:** Karkea arvio: hiiltä kuluu $\tfrac{5 \cdot 10^{8}}{2{,}5 \cdot 10^{7}}\,\tfrac{\text{kg}}{\text{s}}$ eli $20\,\tfrac{\text{kg}}{\text{s}}$. Vuorokaudessa on noin $10^{5}\,\text{s}$, joten kulutus on noin $2 \cdot 10^{6}\,\text{kg}$, mikä vastaa tulosta. Se on noin $35$ junavaunullista ($50\,\text{t}$ vaunussa), uskottava määrä suurelle voimalaitokselle.

## fy3-15-L1-10
**Annettu:** $P_\text{o} = 800\,\text{MW}$. Häviöt on luettu kaaviosta: kattila $80\,\text{MW}$, lauhdutin $400\,\text{MW}$ sekä generaattori ja muuntaja $8\,\text{MW}$.
**Kysytty:** suurin häviökohta ja sen osuus
**Periaate:** Energiavirtakaaviossa häviöhaaran leveys kertoo, kuinka paljon tehoa siinä kohdassa menetetään.
**Kaava:** $x = \dfrac{P_\text{häviö}}{P_\text{o}}$
**Muunnokset:** Molemmat tehot ovat megawatteina, joten muunnoksia ei tarvita.
**Sijoitus:** $x = \dfrac{400\,\text{MW}}{800\,\text{MW}} = 0{,}50$
**Vastaus:** Lauhduttimessa, $50\,\%$ polttoainetehosta.
**Järkevyys:** Sähköteho on $P_\text{s} = (800 - 80 - 400 - 8)\,\text{MW} = 312\,\text{MW}$, joten hyötysuhde on $39\,\%$. Se on tavallinen arvo lauhdevoimalalle.

## fy3-15-L2-11
**Annettu:** $P_\text{r} = 3000\,\text{MW}$, $P_\text{s} = 1030\,\text{MW}$, $P_\text{g} = 40\,\text{MW}$
**Kysytty:** lauhduttimen häviö, sen osuus ja arvio opiskelijan väitteestä
**Periaate:** Energia säilyy. Siksi reaktorin teho jakautuu sähkötehoon ja häviöihin.
**Kuvaajan lukeminen:** Lauhduttimen haara on kaavion levein häviöhaara.
**Kaava:** $P_\text{L} = P_\text{r} - P_\text{s} - P_\text{g}$ ja $x = \dfrac{P_\text{L}}{P_\text{r}}$
**Muunnokset:** Kaikki tehot ovat megawatteina.
**Sijoitus:** $P_\text{L} = (3000 - 1030 - 40)\,\text{MW} = 1930\,\text{MW}$, $x = \dfrac{1930\,\text{MW}}{3000\,\text{MW}} = 0{,}643$
**Vastaus:** $1930\,\text{MW}$. Se on $64\,\%$ reaktorin tehosta. Opiskelija on väärässä. Suurin häviö on lauhduttimessa. Siellä lämpöä siirtyy jäähdytysveteen.
**Järkevyys:** Sähköteho on noin kolmasosa reaktorin tehosta. Se on ydinvoimaloissa tavallista. Suurin osa lopusta siirtyy mereen.

## fy3-15-L2-12
**Annettu:** $m = 5000\,\text{t}$, $H = 9{,}0\,\text{MJ/kg}$. Lauhdevoimalaitos: sähkö $38\,\%$. Yhteistuotanto: sähkö $27\,\%$ ja lämpö $63\,\%$.
**Kysytty:** hyötyenergian ero gigawattitunteina ja selitys
**Periaate:** Polttoaineen energia on massa kertaa lämpöarvo. Hyödyksi saatu osa lasketaan hyötysuhteen avulla.
**Kaava:** $E = m H$ ja $\Delta E = (\eta_\text{y} - \eta_\text{lauh}) E$, missä $\eta_\text{y} = 0{,}27 + 0{,}63$ ja $\eta_\text{lauh} = 0{,}38$
**Muunnokset:** $5000\,\text{t} = 5{,}0 \cdot 10^{6}\,\text{kg}$, $1\,\text{GWh} = 3{,}6 \cdot 10^{12}\,\text{J}$
**Sijoitus:** $E = 5{,}0 \cdot 10^{6}\,\text{kg} \cdot 9{,}0 \cdot 10^{6}\,\tfrac{\text{J}}{\text{kg}} = 4{,}5 \cdot 10^{13}\,\text{J} = 12{,}5\,\text{GWh}$, $\Delta E = (0{,}90 - 0{,}38) \cdot 12{,}5\,\text{GWh} = 6{,}5\,\text{GWh}$
**Vastaus:** $6{,}5\,\text{GWh}$. Lauhdevoimalassa lauhduttimen lämpö siirtyy ympäristöön hukkaan. Yhteistuotannossa se käytetään kaukolämmitykseen. Sähköä saadaan selvästi vähemmän ($3{,}4\,\text{GWh}$ eikä $4{,}8\,\text{GWh}$). Kaukolämpöä saadaan kuitenkin $7{,}9\,\text{GWh}$.
**Järkevyys:** Hyötyenergia on $11{,}25\,\text{GWh}$ eli $90\,\%$ polttoaineesta. Lauhdevoimalassa se on $4{,}75\,\text{GWh}$. Ero on $52\,\%$ polttoaineen energiasta. Yhteistuotannon $90\,\%$ on tavallinen kokonaishyötysuhde.
