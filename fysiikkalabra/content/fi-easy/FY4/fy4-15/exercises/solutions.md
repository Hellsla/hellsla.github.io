## fy4-15-L1-01
**Annettu:** putouskorkeus $h = 15{,}0\,\text{m}$, virtaama $Q = 120\,\text{m}^3\text{/s}$, hyötysuhde $\eta = 0{,}900$; veden tiheys $\rho = 1000\,\text{kg/m}^3$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** sähköteho $P$ yksikössä $\text{MW}$
**Periaate:** Turbiinien läpi putoava vesi menettää potentiaalienergiaa $mgh$. Sekunnissa putoaa massa $\rho Q$. Voimala muuttaa tästä tehosta sähköksi osuuden $\eta$. Siksi käytetään vesivoimalan tehon kaavaa.
**Kaava:** $E_\text{p} = mgh$, $m = \rho V = \rho Q t$, $P_\text{o} = \dfrac{E_\text{p}}{t} = \dfrac{\rho Q t g h}{t} = \rho Q g h$ ja $\eta = \dfrac{P}{P_\text{o}}$, joten $P = \eta P_\text{o} = \eta\rho Q g h$
**Muunnokset:** Suureet ovat SI-yksiköissä, joten teho saadaan watteina. Lopuksi $1\,\text{MW} = 10^{6}\,\text{W}$.
**Sijoitus:** $$\begin{aligned} &P \\ &= 0{,}900 \cdot 1000\,\tfrac{\text{kg}}{\text{m}^3} \\ &\cdot 120\,\tfrac{\text{m}^3}{\text{s}} \cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2} \\ &\cdot 15{,}0\,\text{m} \\ &= 15\,892\,200\,\text{W} \\ &\approx 15{,}9\,\text{MW} \end{aligned}$$
**Vastaus:** $15{,}9\,\text{MW}$. Vastauksessa on kolme merkitsevää numeroa, koska putouskorkeus $15{,}0\,\text{m}$, virtaama $120\,\text{m}^3\text{/s}$ ja hyötysuhde $0{,}900$ on annettu kolmella numerolla.
**Järkevyys:** Kuutiometri vettä antaa $15\,\text{m}$:n pudotuksessa noin $$\begin{aligned} &1000\,\text{kg} \cdot 10\,\text{m/s}^2 \cdot 15\,\text{m} \\ &= 150\,\text{kJ} \end{aligned}$$. Siis $120$ kuutiometriä sekunnissa antaa noin $18\,\text{MW}$, ja siitä $90\,\%$ on noin $16\,\text{MW}$. Teho on pienempi kuin Imatran $192\,\text{MW}$, koska sekä virtaama että putouskorkeus ovat pienempiä.

## fy4-15-L1-02
**Annettu:** veden massa $m = 1000\,\text{kg}$, korkeusero $h = 24{,}0\,\text{m}$; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** potentiaalienergian pieneneminen $E_\text{p}$ yksikössä $\text{kJ}$
**Periaate:** Painovoiman potentiaalienergia on verrannollinen korkeuteen valitusta nollatasosta. Valitaan nollatasoksi alaveden pinta. Silloin yläaltaan veden potentiaalienergia on $mgh$. Juuri sen verran energia pienenee, kun vesi putoaa alaveteen.
**Kaava:** $E_\text{p} = mgh$
**Muunnokset:** Suureet ovat SI-yksiköissä, joten energia saadaan jouleina. Lopuksi $1\,\text{kJ} = 1000\,\text{J}$.
**Sijoitus:** $E_\text{p} = 1000\,\text{kg} \cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2} \cdot 24{,}0\,\text{m} = 235\,440\,\text{J} \approx 235\,\text{kJ}$
**Vastaus:** $235\,\text{kJ}$. Vastauksessa on kolme merkitsevää numeroa, koska korkeusero $24{,}0\,\text{m}$ on annettu kolmella numerolla.
**Järkevyys:** Arvio $$\begin{aligned} &1000\,\text{kg} \cdot 10\,\text{m/s}^2 \cdot 24\,\text{m} \\ &= 240\,\text{kJ} \end{aligned}$$ on lähellä tulosta. Jos sekunnissa putoaa satoja kuutiometrejä, teho on satoja kertoja $235\,\text{kW}$. Se on kymmeniä megawatteja tai jopa yli sata megawattia, kuten suurissa vesivoimaloissa.

## fy4-15-L1-03
**Annettu:** turbiiniin virtaavan veden teho $P_\text{o} = 50{,}0\,\text{MW}$, sähköteho $P_\text{a} = 46{,}0\,\text{MW}$
**Kysytty:** hyötysuhde $\eta$ prosentteina
**Periaate:** Hyötysuhde on hyödyksi saadun tehon ja laitteeseen otetun tehon suhde. Tässä hyödyllinen teho on sähköteho. Otettu teho on teho, jonka vesi tuo voimalaan.
**Kaava:** $\eta = \dfrac{P_\text{a}}{P_\text{o}}$
**Muunnokset:** Kumpikin teho on megawatteina, joten yksikkö supistuu. Desimaaliluku muutetaan prosenteiksi kertomalla sadalla.
**Sijoitus:** $\eta = \dfrac{46{,}0\,\text{MW}}{50{,}0\,\text{MW}} = 0{,}920 = 92{,}0\,\%$
**Vastaus:** $92{,}0\,\%$. Vastauksessa on kolme merkitsevää numeroa, koska tehot $46{,}0\,\text{MW}$ ja $50{,}0\,\text{MW}$ on annettu kolmella numerolla.
**Järkevyys:** Hyötysuhde on alle $100\,\%$, kuten pitää. Suuren vesivoimalan hyötysuhde on tyypillisesti noin $90\,\%$. Häviöt ovat $4{,}0\,\text{MW}$ eli $8\,\%$ otetusta tehosta.

## fy4-15-L1-04
**Annettu:** roottorin pyyhkäisemä pinta-ala $A = 1500\,\text{m}^2$, tuulen nopeus $v = 8{,}0\,\text{m/s}$, ilman tiheys $\rho = 1{,}25\,\text{kg/m}^3$
**Kysytty:** tuulen teho $P_\text{tuuli}$ yksikössä $\text{kW}$
**Periaate:** Ajassa $t$ häiriötön tuuli kuljettaisi pyyhkäisypinta-alan läpi ilmalieriön. Sen massa on $m = \rho A v t$ ja sen liike-energia on $\tfrac{1}{2}mv^2$. Tuulen teho on tämä liike-energia jaettuna ajalla. Hyötysuhdetta ei tarvita, koska kysytään tuulen tehoa eikä sähkötehoa.
**Kaava:** $m = \rho A v t$, $E_\text{k} = \tfrac{1}{2}mv^2$ ja $P_{\text{tuuli}} = \dfrac{E_\text{k}}{t} = \dfrac{\tfrac{1}{2}\rho A v t\, v^2}{t}$, joten $P_{\text{tuuli}} = \tfrac{1}{2}\rho A v^3$
**Muunnokset:** Suureet ovat SI-yksiköissä, joten teho saadaan watteina. Lopuksi $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** $$\begin{aligned} &P_\text{tuuli} \\ &= \tfrac{1}{2} \cdot 1{,}25\,\tfrac{\text{kg}}{\text{m}^3} \cdot 1500\,\text{m}^2 \\ &\cdot \left(8{,}0\,\tfrac{\text{m}}{\text{s}}\right)^3 \\ &= 480\,000\,\text{W} \\ &= 480\,\text{kW} \end{aligned}$$
**Vastaus:** $480\,\text{kW}$ eli $4{,}8 \cdot 10^{2}\,\text{kW}$. Vastauksessa on kaksi merkitsevää numeroa, koska tuulen nopeus $8{,}0\,\text{m/s}$ on annettu kahdella numerolla.
**Järkevyys:** Häiriötön tuuli kuljettaa sekunnissa pyyhkäisypinta-alan läpi $$\begin{aligned} &1{,}25 \cdot 1500 \cdot 8\,\text{kg} \\ &= 15\,000\,\text{kg} \end{aligned}$$ ilmaa. Jokaisella kilogrammalla on liike-energiaa $\tfrac{1}{2}\cdot 8^2\,\text{J} = 32\,\text{J}$. Tulo on $480\,000\,\text{J}$ sekunnissa, eli sama tulos. Sähköksi saataisiin tästä alle puolet.

## fy4-15-L1-05
**Annettu:** sähköteho $P = 3{,}00\,\text{MW}$, aika $t = 6{,}00\,\text{h}$
**Kysytty:** sähköenergia $E$ yksikössä $\text{MWh}$
**Periaate:** Teho kertoo, kuinka paljon energiaa muuntuu aikayksikössä. Kun teho pysyy vakiona, energia on teho kertaa aika.
**Kaava:** $P = \dfrac{E}{t}$, joten $E = Pt$
**Muunnokset:** Teho on megawatteina ja aika tunteina. Silloin energia saadaan suoraan megawattitunteina, joten muunnoksia ei tarvita.
**Sijoitus:** $E = 3{,}00\,\text{MW} \cdot 6{,}00\,\text{h} = 18{,}0\,\text{MWh}$
**Vastaus:** $18{,}0\,\text{MWh}$. Vastauksessa on kolme merkitsevää numeroa, koska teho $3{,}00\,\text{MW}$ ja aika $6{,}00\,\text{h}$ on annettu kolmella numerolla.
**Järkevyys:** Jouleina energia on $3{,}00 \cdot 10^{6}\,\text{W} \cdot 6{,}00 \cdot 3600\,\text{s} \approx 6{,}5 \cdot 10^{10}\,\text{J}$. Sähkölämmitteinen omakotitalo kuluttaa vuodessa noin $20\,\text{MWh}$. Tämä vastaa siis lähes yhden talon vuoden kulutusta.

## fy4-15-L2-01
**Annettu:** sähköteho $P = 10{,}0\,\text{MW}$, putouskorkeus $h = 12{,}0\,\text{m}$, hyötysuhde $\eta = 0{,}880$; veden tiheys $\rho = 1000\,\text{kg/m}^3$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** virtaama $Q$ yksikössä $\text{m}^3\text{/s}$
**Periaate:** Vesi menettää pudotessaan potentiaalienergiaa. Voimala muuttaa siitä sähköksi osuuden $\eta$. Ratkaistaan vesivoimalan tehon kaavasta virtaama, joka antaa halutun tehon.
**Kaava:** $E_\text{p} = mgh$, $m = \rho V = \rho Q t$, $P_\text{o} = \dfrac{E_\text{p}}{t} = \dfrac{\rho Q t g h}{t} = \rho Q g h$ ja $\eta = \dfrac{P}{P_\text{o}}$, joten $P = \eta P_\text{o} = \eta\rho Q g h$, josta $Q = \dfrac{P}{\eta\rho g h}$
**Muunnokset:** $P = 10{,}0\,\text{MW} = 10{,}0 \cdot 10^{6}\,\text{W}$
**Sijoitus:** Suureet ovat SI-yksiköissä, ja $\tfrac{\text{W}}{\text{kg/m}^3 \cdot \text{m/s}^2 \cdot \text{m}} = \tfrac{\text{m}^3}{\text{s}}$, joten $Q = \dfrac{10{,}0 \cdot 10^{6}}{0{,}880 \cdot 1000 \cdot 9{,}81 \cdot 12{,}0}\,\tfrac{\text{m}^3}{\text{s}} = 96{,}53\,\tfrac{\text{m}^3}{\text{s}}$
**Vastaus:** $96{,}5\,\text{m}^3\text{/s}$. Vastauksessa on kolme merkitsevää numeroa, koska teho $10{,}0\,\text{MW}$, putouskorkeus $12{,}0\,\text{m}$ ja hyötysuhde $0{,}880$ on annettu kolmella numerolla.
**Järkevyys:** Kuutiometri vettä antaa $12\,\text{m}$:n pudotuksessa noin $120\,\text{kJ}$ ja sähköä noin $105\,\text{kJ}$. Tehoon $10\,\text{MW}$ tarvitaan siis noin $10\,000 : 105 \approx 95$ kuutiometriä sekunnissa.

## fy4-15-L2-02
**Annettu:** roottorin halkaisija $d = 82\,\text{m}$, tuulen nopeus $v = 8{,}0\,\text{m/s}$, sähköteho $P = 758\,\text{kW}$, ilman tiheys $\rho = 1{,}25\,\text{kg/m}^3$
**Kysytty:** sähköksi muuttuva osuus eli hyötysuhde $\eta$ prosentteina
**Periaate:** Häiriötön tuuli tuo roottorin pyyhkäisemän alueen läpi sekunnissa liike-energian $\tfrac{1}{2}\rho A v^3$. Se on voimalan vertailuteho. Voimala muuttaa siitä sähköksi osuuden $\eta$. Osuus saadaan siis tuulivoimalan tehon kaavasta.
**Kaava:** $m = \rho A v t$, $E_\text{k} = \tfrac{1}{2}mv^2$, $P_{\text{tuuli}} = \dfrac{E_\text{k}}{t} = \dfrac{\tfrac{1}{2}\rho A v t\, v^2}{t} = \tfrac{1}{2}\rho A v^3$ ja $\eta = \dfrac{P}{P_{\text{tuuli}}}$, joten $P = \eta P_{\text{tuuli}} = \tfrac{1}{2}\eta\rho A v^3$, $A = \pi r^2$, josta $\eta = \dfrac{2P}{\rho A v^3}$
**Muunnokset:** Säde on $r = 82\,\text{m} : 2 = 41\,\text{m}$ ja $P = 758\,\text{kW} = 758\,000\,\text{W}$.
**Sijoitus:** $A = \pi \cdot (41\,\text{m})^2 = 5281{,}0\,\text{m}^2$ ja $\eta = \dfrac{2 \cdot 758\,000\,\text{W}}{1{,}25\,\tfrac{\text{kg}}{\text{m}^3} \cdot 5281{,}0\,\text{m}^2 \cdot \left(8{,}0\,\tfrac{\text{m}}{\text{s}}\right)^3} = 0{,}4485$
**Vastaus:** noin $45\,\%$. Vastauksessa on kaksi merkitsevää numeroa, koska halkaisija $82\,\text{m}$ ja tuulen nopeus $8{,}0\,\text{m/s}$ on annettu kahdella numerolla.
**Järkevyys:** Osuus on alle teoreettisen ylärajan $59\,\%$. Todellisen tuulivoimalan osuus on alle puolet, kuten pitääkin. Tuulen teho on noin $1{,}7\,\text{MW}$, ja sähköteho $0{,}76\,\text{MW}$ on vähän alle puolet siitä.

## fy4-15-L2-03
**Annettu:** virtaama $Q = 850\,\textsf{l}\text{/s}$, putouskorkeus $h = 6{,}5\,\text{m}$, hyötysuhde $\eta = 0{,}75$; veden tiheys $\rho = 1000\,\text{kg/m}^3$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** sähköteho $P$ yksikössä $\text{kW}$
**Periaate:** Turbiinin läpi putoava vesi menettää potentiaalienergiaa. Sekunnissa putoaa massa $\rho Q$. Voimala muuttaa tästä tehosta sähköksi osuuden $\eta$. Siksi käytetään vesivoimalan tehon kaavaa.
**Kaava:** $E_\text{p} = mgh$, $m = \rho V = \rho Q t$, $P_\text{o} = \dfrac{E_\text{p}}{t} = \dfrac{\rho Q t g h}{t} = \rho Q g h$ ja $\eta = \dfrac{P}{P_\text{o}}$, joten $P = \eta P_\text{o} = \eta\rho Q g h$
**Muunnokset:** $850\,\textsf{l} = 850 \cdot 0{,}001\,\text{m}^3 = 0{,}850\,\text{m}^3$, joten $Q = 0{,}850\,\text{m}^3\text{/s}$. Lopuksi $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** $$\begin{aligned} &P \\ &= 0{,}75 \cdot 1000\,\tfrac{\text{kg}}{\text{m}^3} \\ &\cdot 0{,}850\,\tfrac{\text{m}^3}{\text{s}} \cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2} \\ &\cdot 6{,}5\,\text{m} \\ &= 40\,650\,\text{W} \\ &\approx 41\,\text{kW} \end{aligned}$$
**Vastaus:** $41\,\text{kW}$. Vastauksessa on kaksi merkitsevää numeroa, koska putouskorkeus $6{,}5\,\text{m}$ ja hyötysuhde $0{,}75$ on annettu kahdella numerolla.
**Järkevyys:** Sekunnissa putoaa $850\,\text{kg}$ vettä. Se antaa $6{,}5\,\text{m}$:n pudotuksessa noin $850 \cdot 10 \cdot 6{,}5\,\text{J} \approx 55\,\text{kJ}$. Siitä kolme neljäsosaa on noin $41\,\text{kJ}$ sekunnissa. Jos litroja ei muunnettaisi, tulos olisi tuhatkertainen, $41\,\text{MW}$. Se on purolle aivan liikaa.

## fy4-15-L2-04
**Annettu:** putouskorkeus $h = 9{,}50\,\text{m}$, virtaama $Q = 3{,}20\,\text{m}^3\text{/s}$, hyötysuhde $\eta = 0{,}800$, aika $t = 24{,}0\,\text{h}$; veden tiheys $\rho = 1000\,\text{kg/m}^3$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** sähköenergia $E$ yksikössä $\text{MWh}$
**Periaate:** Ensin lasketaan sähköteho vesivoimalan tehon kaavasta, koska putoavan veden potentiaalienergiasta muuttuu sähköksi osuus $\eta$. Kun virtaama pysyy samana, myös teho pysyy vakiona. Silloin energia on teho kertaa aika.
**Kaava:** $E_\text{p} = mgh$, $m = \rho V = \rho Q t$, $P_\text{o} = \dfrac{E_\text{p}}{t} = \dfrac{\rho Q t g h}{t} = \rho Q g h$ ja $\eta = \dfrac{P}{P_\text{o}}$, joten $P = \eta P_\text{o} = \eta\rho Q g h$, $E = Pt$, joten $E = \eta\rho Q g h t$
**Muunnokset:** Teho lasketaan watteina ja muunnetaan megawateiksi, $1\,\text{MW} = 10^{6}\,\text{W}$. Aika pidetään tunteina, jolloin energia saadaan megawattitunteina.
**Sijoitus:** $$\begin{aligned} &P \\ &= 0{,}800 \cdot 1000\,\tfrac{\text{kg}}{\text{m}^3} \\ &\cdot 3{,}20\,\tfrac{\text{m}^3}{\text{s}} \cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2} \\ &\cdot 9{,}50\,\text{m} \\ &= 238\,579\,\text{W} \end{aligned}$$ ja $E = 0{,}238\,579\,\text{MW} \cdot 24{,}0\,\text{h} = 5{,}7259\,\text{MWh}$
**Vastaus:** $5{,}73\,\text{MWh}$. Vastauksessa on kolme merkitsevää numeroa, koska lähtötiedot on annettu kolmella numerolla.
**Järkevyys:** Teho on noin $0{,}24\,\text{MW}$, ja vuorokaudessa on $24$ tuntia: $0{,}24 \cdot 24 \approx 5{,}8\,\text{MWh}$. Se vastaa noin kolmasosaa sähkölämmitteisen omakotitalon vuoden kulutuksesta. Se sopii pienvoimalalle.

## fy4-15-L3-01
**Annettu:** tuulen nopeus ennen $v_1 = 6{,}0\,\text{m/s}$ ja jälkeen $v_2 = 9{,}0\,\text{m/s}$; roottori ja hyötysuhde ovat samat, eikä voimala saavuta nimellistehoaan
**Kysytty:** kuinka monta kertaa suurempi sähköteho $P_2$ on kuin $P_1$, suhdeluku $x$
**Periaate:** Sähköteho on osuus $\eta$ häiriöttömän tuulen sekunnissa pyyhkäisypinta-alan läpi kuljettaman ilman liike-energiasta. Kun tuuli on nopeampi, ilmaa virtaa sekunnissa enemmän suhteessa $v$. Lisäksi jokaisella kilogrammalla on liike-energiaa enemmän suhteessa $v^2$. Teho on siis verrannollinen kuutioon $v^3$, kun $\eta$, $\rho$ ja $A$ pysyvät samoina.
**Kaava:** $m = \rho A v t$, $E_\text{k} = \tfrac{1}{2}mv^2$, $P_{\text{tuuli}} = \dfrac{E_\text{k}}{t} = \dfrac{\tfrac{1}{2}\rho A v t\, v^2}{t} = \tfrac{1}{2}\rho A v^3$ ja $\eta = \dfrac{P}{P_{\text{tuuli}}}$, joten $P = \eta P_{\text{tuuli}} = \tfrac{1}{2}\eta\rho A v^3$, joten $x = \dfrac{P_2}{P_1} = \dfrac{\tfrac{1}{2}\eta\rho A v_2^3}{\tfrac{1}{2}\eta\rho A v_1^3} = \left(\dfrac{v_2}{v_1}\right)^3$
**Muunnokset:** Kumpikin nopeus on samassa yksikössä, joten yksikkö supistuu eikä muunnoksia tarvita.
**Sijoitus:** $x = \left(\dfrac{9{,}0\,\text{m/s}}{6{,}0\,\text{m/s}}\right)^3 = 1{,}5^3 = 3{,}375$
**Vastaus:** noin $3{,}4$ kertaa suurempi. Vastauksessa on kaksi merkitsevää numeroa, koska tuulen nopeudet $6{,}0\,\text{m/s}$ ja $9{,}0\,\text{m/s}$ on annettu kahdella numerolla.
**Järkevyys:** Ilmaa virtaa $1{,}5$ kertaa enemmän, ja jokaisella kilogrammalla on $1{,}5^2 = 2{,}25$ kertaa enemmän liike-energiaa: $1{,}5 \cdot 2{,}25 \approx 3{,}4$. Kerroin on suurempi kuin nopeuksien suhde $1{,}5$, kuten kolmannesta potenssista seuraa.

## fy4-15-L3-02
**Annettu:** vanhan roottorin halkaisija $d_1 = 82\,\text{m}$, uuden $d_2 = 162\,\text{m}$; tuulen nopeus, ilman tiheys ja hyötysuhde ovat samat, eikä kumpikaan saavuta nimellistehoaan
**Kysytty:** kuinka monta kertaa suurempi uuden voimalan sähköteho $P_2$ on kuin vanhan $P_1$, suhdeluku $x$
**Periaate:** Samalla tuulen nopeudella häiriötön tuuli kuljettaa jokaisen roottorin pyyhkäisypinta-alan läpi sekunnissa ilmalieriön. Sen massa on verrannollinen roottorin pinta-alaan $A = \pi r^2$. Jokaisella ilmakilogrammalla on sama liike-energia. Teho on siis verrannollinen pinta-alaan ja siten halkaisijan neliöön.
**Kaava:** $m = \rho A v t$, $E_\text{k} = \tfrac{1}{2}mv^2$, $P_{\text{tuuli}} = \dfrac{E_\text{k}}{t} = \dfrac{\tfrac{1}{2}\rho A v t\, v^2}{t} = \tfrac{1}{2}\rho A v^3$ ja $\eta = \dfrac{P}{P_{\text{tuuli}}}$, joten $P = \eta P_{\text{tuuli}} = \tfrac{1}{2}\eta\rho A v^3$, $A = \pi\left(\tfrac{d}{2}\right)^2$, joten $x = \dfrac{P_2}{P_1} = \dfrac{A_2}{A_1} = \left(\dfrac{d_2}{d_1}\right)^2$
**Muunnokset:** Halkaisijat ovat samassa yksikössä, joten yksikkö supistuu eikä muunnoksia tarvita.
**Sijoitus:** $x = \left(\dfrac{162\,\text{m}}{82\,\text{m}}\right)^2 = 1{,}9756^2 = 3{,}903$
**Vastaus:** noin $3{,}9$ kertaa suurempi. Vastauksessa on kaksi merkitsevää numeroa, koska halkaisija $82\,\text{m}$ on annettu kahdella numerolla.
**Järkevyys:** Halkaisija on noin kaksinkertainen. Pinta-ala on siis noin $2^2 = 4$ -kertainen, ja tulos on vähän alle neljän. Siksi uusissa voimaloissa on yhä pidemmät lavat: pinta-ala kasvaa halkaisijan neliössä.

## fy4-15-L3-03
**Annettu:** tuulen nopeus $v = 10{,}0\,\text{m/s}$, massa $m = 1\,\text{kg}$ sekä ilmalle että vedelle; $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** putouskorkeus $h$ yksikössä $\text{m}$
**Periaate:** Kilogramman ilmaa liike-energia on $\tfrac{1}{2}mv^2$. Kilogramman vettä potentiaalienergia pienenee pudotuksessa $mgh$. Asetetaan nämä yhtä suuriksi. Massa supistuu, joten tulos ei riipu siitä, kuinka monta kilogrammaa verrataan.
**Kaava:** $mgh = \tfrac{1}{2}mv^2$, joten $h = \dfrac{v^2}{2 \cdot g}$
**Muunnokset:** Suureet ovat SI-yksiköissä, joten muunnoksia ei tarvita.
**Sijoitus:** $h = \dfrac{\left(10{,}0\,\tfrac{\text{m}}{\text{s}}\right)^2}{2 \cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2}} = 5{,}097\,\text{m}$
**Vastaus:** $5{,}10\,\text{m}$. Vastauksessa on kolme merkitsevää numeroa, koska tuulen nopeus $10{,}0\,\text{m/s}$ on annettu kolmella numerolla.
**Järkevyys:** Kilogrammalla tuulta on liike-energiaa vain $50\,\text{J}$. Imatran $24\,\text{m}$:n putouksessa kilogramma vettä antaa noin $235\,\text{J}$. Tuulessa on siis vähän energiaa kilogrammaa kohden, ja ilma on lisäksi kevyttä. Siksi tuulivoimalan roottorin on oltava suuri. Yksikkö: $\tfrac{\text{m}^2/\text{s}^2}{\text{m}/\text{s}^2} = \text{m}$.

## fy4-15-L1-06
**Kysytty:** mikä selittää, miksi kaksinkertaisen putouskorkeuden voimalan teho on kaksinkertainen, kun virtaama ja hyötysuhde ovat samat
**Periaate:** Turbiinin läpi putoava vesi menettää potentiaalienergiaa $mgh$. Se on suoraan verrannollinen putouskorkeuteen $h$. Turbiinin läpi kulkeva massa sekunnissa $\rho Q$ on sama. Siksi veden tuoma teho $\rho Q g h$ on verrannollinen putouskorkeuteen. Samalla hyötysuhteella myös sähköteho on verrannollinen putouskorkeuteen.
**Mallivastaus:** Jokainen turbiinin läpi virtaava vesikilogramma menettää pudotessaan kaksi kertaa enemmän potentiaalienergiaa. Massa sekunnissa ja hyötysuhde pysyvät samoina. Siksi teho kaksinkertaistuu, kun putouskorkeus kaksinkertaistuu. Muut selitykset eivät päde. Virtaama on tehtävän mukaan sama. Veden massa ei kasva pudotessa. Hyötysuhde ei muutu.

## fy4-15-L1-07
**Annettu:** virtaama $Q = 35{,}0\,\text{m}^3\text{/s}$, putouskorkeus $h = 8{,}50\,\text{m}$; veden tiheys $\rho = 1000\,\text{kg/m}^3$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** veden tuoma teho $P_\text{o}$ yksikössä $\text{MW}$
**Periaate:** Sekunnissa turbiinien läpi putoaa vesimassa $\rho Q$. Jokainen kilogramma menettää potentiaalienergiaa $gh$. Hyötysuhdetta ei oteta huomioon. Siksi kysytty teho on se, kuinka nopeasti potentiaalienergia pienenee.
**Kaava:** $E_\text{p} = mgh$, $m = \rho V = \rho Q t$ ja $P_\text{o} = \dfrac{E_\text{p}}{t} = \dfrac{\rho Q t g h}{t}$, joten $P_\text{o} = \rho Q g h$
**Muunnokset:** Suureet ovat SI-yksiköissä, joten teho saadaan watteina. Lopuksi $1\,\text{MW} = 10^{6}\,\text{W}$.
**Sijoitus:** $$\begin{aligned} &P_\text{o} \\ &= 1000\,\tfrac{\text{kg}}{\text{m}^3} \cdot 35{,}0\,\tfrac{\text{m}^3}{\text{s}} \\ &\cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2} \cdot 8{,}50\,\text{m} \\ &= 2\,918\,475\,\text{W} \\ &\approx 2{,}92\,\text{MW} \end{aligned}$$
**Vastaus:** $2{,}92\,\text{MW}$. Vastauksessa on kolme merkitsevää numeroa, koska virtaama $35{,}0\,\text{m}^3\text{/s}$ ja putouskorkeus $8{,}50\,\text{m}$ on annettu kolmella numerolla.
**Järkevyys:** Sekunnissa putoaa $35\,000\,\text{kg}$ vettä. Kilogramma menettää $8{,}5\,\text{m}$:n pudotuksessa noin $10 \cdot 8{,}5\,\text{J} = 85\,\text{J}$. Tulo on noin $3{,}0\,\text{MW}$, joten tulos on oikean suuruinen. Hyötysuhteen kanssa sähkötehoa olisi vähemmän kuin $2{,}92\,\text{MW}$.

## fy4-15-L1-08
**Annettu:** ilman massa $m = 2{,}50 \cdot 10^{3}\,\text{kg}$, nopeus $v = 12{,}0\,\text{m/s}$
**Kysytty:** liike-energia $E_\text{k}$ yksikössä $\text{kJ}$
**Periaate:** Liikkuvan kappaleen liike-energia riippuu massasta ja nopeuden neliöstä. Ilmamassa lasketaan yhtenä kappaleena. Kaikki sen osat liikkuvat nopeudella $v$.
**Kaava:** $E_\text{k} = \tfrac{1}{2}mv^2$
**Muunnokset:** Suureet ovat SI-yksiköissä, joten energia saadaan jouleina. Lopuksi $1\,\text{kJ} = 1000\,\text{J}$.
**Sijoitus:** $E_\text{k} = \tfrac{1}{2} \cdot 2{,}50 \cdot 10^{3}\,\text{kg} \cdot \left(12{,}0\,\tfrac{\text{m}}{\text{s}}\right)^2 = 180\,000\,\text{J} = 180\,\text{kJ}$
**Vastaus:** $180\,\text{kJ}$. Vastauksessa on kolme merkitsevää numeroa, koska massa ja nopeus on annettu kolmella numerolla.
**Järkevyys:** Kilogramma ilmaa nopeudella $12\,\text{m/s}$ sisältää liike-energiaa $\tfrac{1}{2} \cdot 12^2\,\text{J} = 72\,\text{J}$. Siis $2500$ kilogrammaa sisältää $2500 \cdot 72\,\text{J} = 180\,\text{kJ}$. Tulos täsmää.

## fy4-15-L2-05
**Annettu:** taulukko: teho $P$ ja aika $t$ vuodessa viidellä tuulen nopeudella (esimerkkiaineisto); muina aikoina teho on nolla
**Kysytty:** vuosienergia $E$ yksikössä $\text{GWh}$
**Periaate:** Teho kertoo, kuinka nopeasti energia muuntuu. Siksi energia on teho kertaa aika. Kullakin nopeudella teho on vakio, joten jokaisen rivin energia on $P t$. Vuosienergia on rivien energioiden summa.
**Kaava:** $E = \sum P t$
**Muunnokset:** Kun teho on kilowatteina ja aika tunteina, energia saadaan kilowattitunteina. Lopuksi $1\,\text{GWh} = 10^{6}\,\text{kWh}$.
**Sijoitus:** Rivien energiat ovat $$\begin{aligned} &100\,\text{kW} \cdot 1500\,\text{h} \\ &= 150\,000\,\text{kWh} \end{aligned}$$, $340 \cdot 2200 = 748\,000\,\text{kWh}$, $850 \cdot 1800 = 1\,530\,000\,\text{kWh}$, $1650 \cdot 1000 = 1\,650\,000\,\text{kWh}$ ja $2000 \cdot 700 = 1\,400\,000\,\text{kWh}$. Summa on $5\,478\,000\,\text{kWh}$, joten $E = 5{,}478\,\text{GWh}$.
**Vastaus:** $5{,}5\,\text{GWh}$. Vastauksessa on kaksi merkitsevää numeroa, koska taulukon tehot on annettu kahdella tai kolmella numerolla.
**Järkevyys:** Jos voimala tuottaisi koko vuoden ($8760\,\text{h}$) nimellistehoa $2000\,\text{kW}$, energia olisi $17{,}5\,\text{GWh}$. Saatu $5{,}5\,\text{GWh}$ on noin $31\,\%$ siitä. Se sopii siihen, että tuulivoimalan keskiteho on selvästi nimellistehoa pienempi.

## fy4-15-L2-06
**Annettu:** virtaamat huhtikuusta syyskuuhun $85$, $120$, $45$, $30$, $28$ ja $40\,\text{m}^3\text{/s}$ (esimerkkiaineisto), putouskorkeus $h = 9{,}0\,\text{m}$, hyötysuhde $\eta = 0{,}85$, kuukauden pituus $30\,\text{vrk}$; $\rho = 1000\,\text{kg/m}^3$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** a) sähköenergia $E$ yksikössä $\text{GWh}$; b) toukokuun ja elokuun tehojen suhde sekä selitys vaihtelulle
**Periaate:** Vesivoimalan teho kuukauden virtaamalla on $P = \eta\rho Q g h$. Suureet $\eta$, $\rho$ ja $h$ ovat vakioita, joten teho on verrannollinen virtaamaan. Energia on teho kertaa aika. Kaikki kuukaudet ovat yhtä pitkiä. Siksi lasketaan yhteen kuukausien tehot ja kerrotaan summa yhden kuukauden pituudella.
**Kaava:** $E_\text{p} = mgh$, $m = \rho V = \rho Q t$, $P_\text{o} = \dfrac{E_\text{p}}{t} = \dfrac{\rho Q t g h}{t} = \rho Q g h$ ja $\eta = \dfrac{P}{P_\text{o}}$, joten $P = \eta P_\text{o} = \eta\rho Q g h$, $E = Pt$, joten $E = \eta\rho g h\,\left(\sum Q\right) t$
**Muunnokset:** Kuukauden pituus on $t = 30 \cdot 24\,\text{h} = 720\,\text{h}$. Teho lasketaan watteina ja muunnetaan megawateiksi, $1\,\text{MW} = 10^{6}\,\text{W}$. Silloin energia saadaan megawattitunteina. Lopuksi $1\,\text{GWh} = 1000\,\text{MWh}$.
**Sijoitus:** Virtaamien summa on $$\begin{aligned} &85 + 120 + 45 + 30 \\ &+ 28 + 40 \\ &= 348\,\text{m}^3\text{/s} \end{aligned}$$. Kuukausitehojen summa on
$$\begin{aligned}\textstyle\sum P &= 0{,}85 \cdot 1000 \cdot 9{,}81 \cdot 9{,}0 \cdot 348\,\text{W} \\ &= 26{,}12\,\text{MW}\end{aligned}$$
ja energia
$$\begin{aligned}E &= 26{,}12\,\text{MW} \cdot 720\,\text{h} \\ &= 18\,804\,\text{MWh} \\ &= 18{,}8\,\text{GWh}\end{aligned}$$
**Vastaus:** $19\,\text{GWh}$. Vastauksessa on kaksi merkitsevää numeroa, koska putouskorkeus $9{,}0\,\text{m}$ ja hyötysuhde $0{,}85$ on annettu kahdella numerolla.
**Mallivastaus kohtaan b:** Teho on verrannollinen virtaamaan. Siksi toukokuun ja elokuun tehojen suhde on sama kuin virtaamien suhde $120 : 28 = 4{,}3$. Toukokuussa teho on noin $9{,}0\,\text{MW}$ ja elokuussa noin $2{,}1\,\text{MW}$. Taulukossa virtaama on suurin keväällä ja pienin loppukesällä. Tuotanto vaihtelee siis sen mukaan, kuinka paljon vettä joessa virtaa. Putouskorkeus ja hyötysuhde pysyvät vakioina, joten ne eivät selitä vaihtelua.
**Järkevyys:** Keskivirtaama on $348 : 6 = 58\,\text{m}^3\text{/s}$. Sillä teho olisi $0{,}85 \cdot 1000 \cdot 58 \cdot 9{,}81 \cdot 9{,}0\,\text{W} \approx 4{,}35\,\text{MW}$. Kuuden kuukauden ($4320\,\text{h}$) aikana energia olisi $$\begin{aligned} &4{,}35\,\text{MW} \cdot 4320\,\text{h} \\ &\approx 18{,}8\,\text{GWh} \end{aligned}$$. Tulos on sama.

## fy4-15-L2-07
**Annettu:** halkaisija $d = 60\,\text{m}$, tuulen nopeus $v = 7{,}0\,\text{m/s}$, ilman tiheys $\rho = 1{,}25\,\text{kg/m}^3$, hyötysuhde $\eta = 0{,}40$; oppilaan tulos $4{,}9\,\text{kW}$
**Kysytty:** oppilaan virhe ja oikea sähköteho $P$ yksikössä $\text{kW}$
**Periaate:** Häiriötön tuuli kuljettaa pyyhkäisypinta-alan läpi sekunnissa ilmaa, jonka massa on verrannollinen nopeuteen $v$. Jokaisen ilmakilogramman liike-energia on verrannollinen nopeuden neliöön $v^2$. Siksi tuulen teho on verrannollinen nopeuden kolmanteen potenssiin $v^3$. Oppilas käytti nopeutta ensimmäisessä potenssissa.
**Kaava:** $m = \rho A v t$, $E_\text{k} = \tfrac{1}{2}mv^2$, $P_{\text{tuuli}} = \dfrac{E_\text{k}}{t} = \dfrac{\tfrac{1}{2}\rho A v t\, v^2}{t} = \tfrac{1}{2}\rho A v^3$ ja $\eta = \dfrac{P}{P_{\text{tuuli}}}$, joten $P = \eta P_{\text{tuuli}} = \tfrac{1}{2}\eta\rho A v^3$, $A = \pi r^2$
**Muunnokset:** Säde on $r = 60\,\text{m} : 2 = 30\,\text{m}$. Pinta-ala on $A = \pi \cdot (30\,\text{m})^2 = 2827\,\text{m}^2$, kuten oppilaalla. Lopuksi $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** Oikea teho on
$$\begin{aligned}P &= 0{,}5 \cdot 0{,}40 \cdot 1{,}25\,\tfrac{\text{kg}}{\text{m}^3} \\ &\quad \cdot 2827\,\text{m}^2 \cdot \left(7{,}0\,\tfrac{\text{m}}{\text{s}}\right)^3 \\ &= 242\,452\,\text{W}\end{aligned}$$
**Vastaus:** $240\,\text{kW}$ eli $2{,}4 \cdot 10^{2}\,\text{kW}$. Vastauksessa on kaksi merkitsevää numeroa, koska tuulen nopeus $7{,}0\,\text{m/s}$ ja hyötysuhde $0{,}40$ on annettu kahdella numerolla.
**Mallivastaus virheestä:** Oppilaan kaavassa tuulen nopeus on ensimmäisessä potenssissa. Sen pitää olla kolmannessa potenssissa. Virheen huomaa yksiköistä. Yksikkö $\tfrac{\text{kg}}{\text{m}^3} \cdot \text{m}^2 \cdot \tfrac{\text{m}}{\text{s}}$ on $\tfrac{\text{kg}}{\text{s}}$. Se ei ole watti $\tfrac{\text{kg} \cdot \text{m}^2}{\text{s}^3}$. Tulokselta puuttuu tekijä $v^2$ eli yksikkö $\tfrac{\text{m}^2}{\text{s}^2}$. Oikea teho on $7{,}0^2 = 49$ kertaa oppilaan tulos.
**Järkevyys:** Oppilaan tulos $4948\,\text{W}$ kerrottuna luvulla $49$ on $242\,452\,\text{W}$. Se on sama kuin oikea tulos. Tuulen teho on $240 : 0{,}40 = 600\,\text{kW}$, ja siitä $40\,\%$ muuttuu sähköksi, kuten pitääkin.

## fy4-15-L3-04
**Annettu:** taulukko: nopeudet $v = 4$–$9\,\text{m/s}$ ja tehot $P = 80$–$905\,\text{kW}$ (esimerkkiaineisto), halkaisija $d = 80\,\text{m}$, ilman tiheys $\rho = 1{,}25\,\text{kg/m}^3$, nimellisteho $2{,}0\,\text{MW}$
**Kysytty:** a) onko $P \propto v^3$; b) hyötysuhde $\eta$ prosentteina; c) mallin teho nopeudella $13\,\text{m/s}$ ja sen vertaus nimellistehoon
**Periaate:** Jos teho noudattaa mallia $P = k v^3$, suhde $P/v^3 = k$ on vakio. Tuulivoimalan kaavassa $P = \tfrac{1}{2}\eta\rho A v^3$ vakio on $k = \tfrac{1}{2}\eta\rho A$. Siksi hyötysuhde saadaan vakiosta $k$, kun roottorin pinta-ala tunnetaan.
**Kaava:** $m = \rho A v t$, $E_\text{k} = \tfrac{1}{2}mv^2$, $P_{\text{tuuli}} = \dfrac{E_\text{k}}{t} = \dfrac{\tfrac{1}{2}\rho A v t\, v^2}{t} = \tfrac{1}{2}\rho A v^3$ ja $\eta = \dfrac{P}{P_{\text{tuuli}}}$, joten $P = \eta P_{\text{tuuli}} = \tfrac{1}{2}\eta\rho A v^3$, $k = \dfrac{P}{v^3} = \tfrac{1}{2}\eta\rho A$, joten $\eta = \dfrac{2k}{\rho A}$ ja $A = \pi r^2$
**Muunnokset:** Säde on $r = 80\,\text{m} : 2 = 40\,\text{m}$, ja $A = \pi \cdot (40\,\text{m})^2 = 5027\,\text{m}^2$. Suhteet lasketaan yksikössä $\text{kW}/(\text{m/s})^3$. Keskiarvo muunnetaan watteihin, $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** Suhteet $P/v^3$ nopeuksilla $4$–$9\,\text{m/s}$ ovat $1{,}250$, $1{,}240$, $1{,}273$, $1{,}239$, $1{,}270$ ja $1{,}241$ yksikössä $\tfrac{\text{kW}}{(\text{m/s})^3}$.
Suhteiden summa on $7{,}513$, joten keskiarvo on $k_\text{ka} = 7{,}513 : 6 = 1{,}252\,\tfrac{\text{kW}}{(\text{m/s})^3} = 1252\,\tfrac{\text{W}}{(\text{m/s})^3}$. Hyötysuhde on
$$\begin{aligned}\eta &= \frac{2 \cdot 1252}{1{,}25 \cdot 5027} \\ &= 0{,}3986\end{aligned}$$
**Vastaus:** $40\,\%$. Vastauksessa on kaksi merkitsevää numeroa, koska taulukon tehot on annettu kahdella tai kolmella numerolla.
**Mallivastaus kohtiin a ja c:** Nopeus kasvaa nopeudesta $4\,\text{m/s}$ nopeuteen $9\,\text{m/s}$ eli $2{,}25$-kertaiseksi. Silloin $v^3$ kasvaa yli $11$-kertaiseksi, ja teho kasvaa saman verran: $905 : 80 \approx 11{,}3$. Suhde $P/v^3$ pysyy välillä $1{,}24$–$1{,}27$. Se vaihtelee siis vain noin $\pm 2\,\%$ koko nopeusalueella. Pisteiden satunnainen hajonta selittää pienen vaihtelun.

Suhde ei kasva eikä pienene nopeuden mukana, joten malli $P = k v^3$ sopii aineistoon. Tuplaus tukee tulosta. Nopeudesta $4\,\text{m/s}$ nopeuteen $8\,\text{m/s}$ teho kasvaa $650 : 80 \approx 8{,}1$-kertaiseksi, ja $2^3 = 8$.

Mallin ennuste nopeudella $13\,\text{m/s}$ on $$\begin{aligned} &1{,}252 \cdot 13^3\,\text{kW} \\ &\approx 2750\,\text{kW} \\ &= 2{,}8\,\text{MW} \end{aligned}$$. Se on suurempi kuin nimellisteho $2{,}0\,\text{MW}$. Voimala ei voi tuottaa nimellistehoaan enempää. Lapoja käännetään niin, että osa tuulesta menee ohi. Siksi malli $P = k v^3$ pätee vain nimellistehon alapuolella.
**Järkevyys:** Tuulen teho nopeudella $9\,\text{m/s}$ on $\tfrac{1}{2} \cdot 1{,}25 \cdot 5027 \cdot 9^3\,\text{W} \approx 2290\,\text{kW}$. Teho $905\,\text{kW}$ on siitä $905 : 2290 \approx 0{,}40$, sama kuin saatu hyötysuhde. Tulos on alle teoreettisen ylärajan $59\,\%$ ja alle puolet, kuten tuulivoimalalla.

## fy4-15-L3-05
**Annettu:** ylijäämätehot $40$, $52$, $62$, $58$, $48$ ja $40\,\text{MW}$ kuuden tunnin ajan, kunkin tunnin keskiarvoina (esimerkkiaineisto); nostokorkeus $h = 85{,}0\,\text{m}$, pumppujen hyötysuhde $\eta = 0{,}800$, yläaltaan tilavuus $1{,}20 \cdot 10^{6}\,\text{m}^3$, kulutus $40{,}0\,\text{MW}$; $\rho = 1000\,\text{kg/m}^3$, $g = 9{,}81\,\text{m/s}^2$
**Kysytty:** a) pumpatun veden tilavuus $V$ yksikössä $\text{m}^3$; b) mahtuuko vesi yläaltaaseen; c) varastoidun energian kestoaika kulutukselle $40{,}0\,\text{MW}$
**Periaate:** Ylijäämäsähköenergia on teho kertaa aika. Pumput muuttavat siitä osuuden $\eta$ veden potentiaalienergiaksi $mgh$. Siitä ratkaistaan nostetun veden massa ja sitten tilavuus $V = m/\rho$.
**Kaava:** $E = \sum P t$, $\eta E = mgh$, joten $m = \dfrac{\eta E}{gh}$ ja $V = \dfrac{m}{\rho}$
**Muunnokset:** Jokaisen tunnin teho on vakio, joten $E$ saadaan megawattitunteina. Lopuksi $1\,\text{MWh} = 10^{6}\,\text{W} \cdot 3600\,\text{s} = 3{,}6 \cdot 10^{9}\,\text{J}$.
**Sijoitus:** Tehojen summa on $$\begin{aligned} &40 + 52 + 62 + 58 + 48 \\ &+ 40 \\ &= 300\,\text{MW} \end{aligned}$$. Jokainen teho kestää yhden tunnin, joten $E = 300\,\text{MWh} = 300 \cdot 3{,}6 \cdot 10^{9}\,\text{J} = 1{,}08 \cdot 10^{12}\,\text{J}$. Veteen siirtyy energiaa $\eta E = 0{,}800 \cdot 1{,}08 \cdot 10^{12}\,\text{J} = 8{,}64 \cdot 10^{11}\,\text{J}$. Massa ja tilavuus ovat
$$\begin{aligned}m &= \frac{8{,}64 \cdot 10^{11}\,\text{J}}{9{,}81\,\tfrac{\text{m}}{\text{s}^2} \cdot 85{,}0\,\text{m}} \\ &= 1{,}036 \cdot 10^{9}\,\text{kg} \\ V &= \frac{m}{\rho} = 1{,}036 \cdot 10^{6}\,\text{m}^3\end{aligned}$$
**Vastaus:** $1{,}04 \cdot 10^{6}\,\text{m}^3$. Vastauksessa on kolme merkitsevää numeroa, koska korkeus $85{,}0\,\text{m}$ ja hyötysuhde $0{,}800$ on annettu kolmella numerolla.
**Mallivastaus kohtiin b ja c:** Pumpattu vesi $1{,}04 \cdot 10^{6}\,\text{m}^3$ on pienempi kuin yläaltaan tilavuus $1{,}20 \cdot 10^{6}\,\text{m}^3$. Vesi mahtuu siis altaaseen, ja allas täyttyy noin $86\,\%$:iin. Veteen varastoitunut energia on $0{,}800 \cdot 300\,\text{MWh} = 240\,\text{MWh}$. Teholla $40{,}0\,\text{MW}$ se riittäisi ajaksi $240\,\text{MWh} : 40{,}0\,\text{MW} = 6{,}00\,\text{h}$, jos turbiinin ja generaattorin häviöt jätetään huomiotta. Todellisuudessa häviöt lyhentävät aikaa.

Pumppuvoimala sopii tuulivoiman rinnalle. Tuulivoima riippuu säästä, ja sen teho voi ylittää kulutuksen. Vesivoimaa taas on helppo säätää. Ylijäämäsähkö voidaan varastoida veden potentiaalienergiaksi. Kun tuuli tyyntyy ja kulutus on suurempi kuin tuotanto, energia muutetaan takaisin sähköksi.
**Järkevyys:** Tarkistetaan potentiaalienergia: $$\begin{aligned} &1{,}036 \cdot 10^{9}\,\text{kg} \\ &\cdot 9{,}81\,\text{m/s}^2 \cdot 85{,}0\,\text{m} \\ &= 8{,}64 \cdot 10^{11}\,\text{J} \end{aligned}$$, joka on $240\,\text{MWh}$. Kuutiometri vettä sitoo $85\,\text{m}$:n korkeudella noin $$\begin{aligned} &1000 \cdot 9{,}81 \cdot 85\,\text{J} \\ &= 0{,}83\,\text{MJ} \end{aligned}$$. Energia $240\,\text{MWh} = 8{,}64 \cdot 10^{5}\,\text{MJ}$ vaatii siis noin $10^{6}$ kuutiometriä, kuten saatiin.

## fy4-15-L2-08
**Kysytty:** tuulivoimalan sähkötehon $P$ suuruusluokka.
**Periaate:** Häiriötön tuuli tuo roottorin pyyhkäisemän alueen läpi tehon $\tfrac{1}{2}\rho A v^3$. Voimala muuttaa tästä vertailutehosta sähköksi osuuden $\eta$. Voimala ei saavuta nimellistehoaan, joten kaava $P = \tfrac{1}{2}\eta\rho A v^3$ kuvaa sitä. Nopeus on muunnettava yksikköön $\text{m/s}$, koska se on kaavassa kolmannessa potenssissa.
**Mallivastaus:** Säde on $r = 100\,\text{m} : 2 = 50\,\text{m}$ ja $\eta = 0{,}40$. Tuulen nopeus muunnetaan yksikköön $\text{m/s}$. Sitten lasketaan roottorin pyyhkäisemä pinta-ala ja sähköteho:

$$\begin{aligned}
&v = 36\,\text{km/h} \\
&\phantom{v} = \dfrac{36\,000\,\text{m}}{3600\,\text{s}} \\
&\phantom{v} = 10\,\text{m/s} \\
&A = \pi r^2 = \pi \cdot (50\,\text{m})^2 \\
&\phantom{A} \approx 7854\,\text{m}^2 \\
&P = \tfrac{1}{2}\eta\rho A v^3 \\
&\phantom{P} = 0{,}5 \cdot 0{,}40 \cdot 1{,}25\,\tfrac{\text{kg}}{\text{m}^3} \\
&\qquad \cdot 7854\,\text{m}^2 \cdot \left(10\,\tfrac{\text{m}}{\text{s}}\right)^3 \\
&\phantom{P} \approx 1{,}96 \cdot 10^{6}\,\text{W}
\end{aligned}$$

Sähköteho on suuruusluokaltaan $2\,\text{MW}$. Teho voidaan kirjoittaa muotoon $P = \eta \cdot \tfrac{1}{2}v^2 \cdot \rho A v$.

Siinä $\tfrac{1}{2}v^2$ on yhden ilmakilogramman liike-energia ja $\rho A v$ on häiriöttömän tuulen sekunnissa pyyhkäisypinta-alan läpi kuljettaman ilman massa. Molemmat kasvavat nopeuden mukana.

Vaihtoehto $0{,}2\,\text{MW}$ syntyy, kun teho lasketaan verrannolliseksi neliöön $v^2$: mukana on vain liike-energia kilogrammaa kohti, ja massavirran kasvu unohtuu.

Vaihtoehto $20\,\text{kW}$ syntyy, kun teho lasketaan verrannolliseksi nopeuteen $v$: mukana on vain massavirta, ja kilogrammaa kohti lasketun liike-energian kasvu unohtuu.

Jos nopeus sijoitetaan lukuna $36$ muuntamatta, tulos on noin $47$ kertaa liian suuri, noin $90\,\text{MW}$.

Tulos on järkevä. Tuulen teho on $P : \eta \approx 4{,}9\,\text{MW}$, ja siitä saadaan sähköksi alle puolet. Luvun esimerkissä $120\,\text{m}$:n roottori tuotti tuulen nopeudella $9{,}0\,\text{m/s}$ noin $2{,}3\,\text{MW}$. Tulos on siis samaa suuruusluokkaa.

## fy4-15-L1-09
**Annettu:** roottorin halkaisija $d = 82\,\text{m}$, tuulen nopeus $v = 9{,}0\,\text{m/s}$, hyötysuhde $\eta = 0{,}45$. MAFY-taulukosta (*Tiheyksiä: Kaasujen tiheyksiä*) ilman tiheys lämpötilassa $0\,{}^\circ\text{C}$ on $\rho = 1{,}29\,\text{kg/m}^3$.
**Kysytty:** sähköteho $P$ yksikössä $\text{kW}$
**Periaate:** Häiriötön tuuli kuljettaa roottorin pyyhkäisypinta-alan läpi tehon $\tfrac{1}{2}\rho A v^3$. Voimala muuttaa tästä sähköksi osuuden $\eta$. Kylmä ilma on tiheämpää kuin luvussa käytetty $1{,}25\,\text{kg/m}^3$. Siksi kaavaan sijoitetaan taulukon tiheys.
**Kaava:** $m = \rho A v t$, $E_\text{k} = \tfrac{1}{2}mv^2$, $P_{\text{tuuli}} = \dfrac{E_\text{k}}{t} = \dfrac{\tfrac{1}{2}\rho A v t\, v^2}{t} = \tfrac{1}{2}\rho A v^3$ ja $\eta = \dfrac{P}{P_{\text{tuuli}}}$, joten $P = \eta P_{\text{tuuli}} = \tfrac{1}{2}\eta\rho A v^3$, $A = \pi r^2$, joten $P = \tfrac{1}{2}\eta\rho \pi r^2 v^3$
**Muunnokset:** Säde on $r = 82\,\text{m} : 2 = 41\,\text{m}$. Lopuksi $1\,\text{kW} = 1000\,\text{W}$.
**Sijoitus:** $A = \pi \cdot (41\,\text{m})^2 = 5281{,}0\,\text{m}^2$ ja $$\begin{aligned} &P \\ &= \tfrac{1}{2} \cdot 0{,}45 \cdot 1{,}29\,\tfrac{\text{kg}}{\text{m}^3} \\ &\cdot 5281{,}0\,\text{m}^2 \cdot \left(9{,}0\,\tfrac{\text{m}}{\text{s}}\right)^3 \\ &= 1\,117\,422\,\text{W} \\ &\approx 1100\,\text{kW} \end{aligned}$$
**Vastaus:** $1100\,\text{kW}$ eli noin $1{,}1\,\text{MW}$. Vastauksessa on kaksi merkitsevää numeroa, koska hyötysuhde $0{,}45$ ja tuulen nopeus $9{,}0\,\text{m/s}$ on annettu kahdella numerolla.
**Järkevyys:** Tiheydellä $1{,}25\,\text{kg/m}^3$ teho olisi $1{,}08\,\text{MW}$. Taulukon tiheys on noin $3\,\%$ suurempi. Teho on suoraan verrannollinen tiheyteen, joten pakkasella teho on noin $3\,\%$ suurempi. Tulos on pienempi kuin luvun $120\,\text{m}$:n voimalan tulos, koska tämän voimalan roottori on pienempi.

## fy4-15-L2-09
**Annettu:** tehokäyrä pisteinä, tuulen nopeus $v = 7\,\text{m/s}$, aika $t = 120\,\text{h}$
**Kysytty:** sähköenergia $E$ yksikössä $\text{MWh}$
**Periaate:** Kun tuuli puhaltaa tasaisesti, sähköteho pysyy samana. Silloin energia on teho kertaa aika. Tehon voi lukea valmistajan tehokäyrästä, koska se kertoo sähkötehon suoraan.
**Kuvaajan lukeminen:** Etsi vaaka-akselilta nopeus $7\,\text{m/s}$. Lue sen kohdalla olevan pisteen korkeus: noin $P = 510\,\text{kW}$.
**Kaava:** $E = Pt$
**Muunnokset:** $P = 510\,\text{kW} = 0{,}51\,\text{MW}$. Aika pidetään tunteina, joten energia tulee megawattitunteina.
**Sijoitus:** $E = 0{,}51\,\text{MW} \cdot 120\,\text{h} = 61{,}2\,\text{MWh} \approx 61\,\text{MWh}$
**Vastaus:** noin $61\,\text{MWh}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea tehon vain noin kahden numeron tarkkuudella.
**Järkevyys:** Teho on noin $0{,}5\,\text{MW}$ ja aikaa on noin $100\,\text{h}$, joten energia on noin $50\,\text{MWh}$. Energia on tehon ja ajan tulo vain siksi, että tuuli on oletettu tasaiseksi. Vaihtelevassa tuulessa teho muuttuu koko ajan. Silloin keskinopeudesta luettu teho ei anna oikeaa energiaa.

## fy4-15-L2-10
**Annettu:** tehokäyrä pisteinä, tuulen nopeus kasvaa nopeudesta $9\,\text{m/s}$ nopeuteen $12\,\text{m/s}$
**Kysytty:** tehon suhde $P_{12} : P_9$ ja sen vertailu kuutiolliseen malliin
**Periaate:** Tuulen vertailuteho on verrannollinen nopeuden kolmanteen potenssiin. Jos hyötysuhde pysyisi samana, myös sähköteho olisi verrannollinen nopeuden kolmanteen potenssiin. Todellisen voimalan tehokäyrä näyttää, miten sähköteho oikeasti muuttuu.
**Kuvaajan lukeminen:** Nopeuden $9\,\text{m/s}$ kohdalla pisteen korkeus on noin $P_9 = 1020\,\text{kW}$. Nopeuden $12\,\text{m/s}$ kohdalla se on noin $P_{12} = 1640\,\text{kW}$. Käyrä alkaa jo taipua kohti nimellistehoa $1650\,\text{kW}$.
**Kaava:** todellinen suhde $k = \dfrac{P_{12}}{P_9}$ ja kuutiollisen mallin suhde $k_\text{malli} = \left(\dfrac{v_2}{v_1}\right)^3$
**Muunnokset:** Kumpikin teho on yksikössä $\text{kW}$. Yksikkö supistuu, joten muunnoksia ei tarvita.
**Sijoitus:** $\dfrac{P_{12}}{P_9} = \dfrac{1640\,\text{kW}}{1020\,\text{kW}} = 1{,}608 \approx 1{,}6$ ja malli: $\left(\dfrac{12\,\text{m/s}}{9\,\text{m/s}}\right)^3 = 2{,}370$
**Vastaus:** teho kasvaa noin $1{,}6$-kertaiseksi. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea tehot vain noin kahden numeron tarkkuudella. Kuutiollinen malli antaisi $2{,}37$-kertaisen tehon.
**Järkevyys:** Ero johtuu siitä, että voimalan teho lähestyy nimellistehoa $1650\,\text{kW}$. Generaattori ei voi ylittää sitä, ja lapoja käännetään päästämään osa tuulesta ohi. Silloin hyötysuhde pienenee, eikä kuutiollinen malli enää päde. Heikommassa tuulessa teho kasvaa lähes kuution mukaan, esimerkiksi nopeuksilla $5\,\text{m/s}$ ja $10\,\text{m/s}$.

## fy4-15-L2-11
**Kysytty:** yhden neliömetrin läpi virtaavan ilman tehon $P$ suuruusluokka.
**Periaate:** Sekunnissa pinta-alan $A$ läpi virtaa ilmaa, jonka massa on $\rho A v$. Sen liike-energia on $\tfrac{1}{2}(\rho A v)v^2$. Siksi tuulen teho on $P = \tfrac{1}{2}\rho A v^3$, kun nopeus on metreinä sekunnissa.
**Mallivastaus:** Arvio tehdään ensin päässä. Sen jälkeen se tarkistetaan tarkemmalla laskulla.

**Oletukset.** Nopeus on $v \approx 50\,\text{km/h}$ (annettu). Järkevä väli on $45\ldots55\,\text{km/h}$. Ilman tiheys on $\rho = 1{,}29\,\text{kg/m}^3$ (MAFY, annettu tehtävässä). Pinta-ala on $A = 1\,\text{m}^2$, ja ilma virtaa kohtisuoraan sen läpi.

**Muunnokset.** $$\begin{aligned} &50\,\text{km/h} \\ &= 50 : 3{,}6\,\text{m/s} \\ &\approx 13{,}9\,\text{m/s} \end{aligned}$$.

**Kaava symbolein.** $P = \tfrac{1}{2}\rho A v^3$.

**Arvio päässä.** Nopeus on $v \approx 14\,\text{m/s}$ ja $v^3 \approx 2700\,\text{m}^3/\text{s}^3$. Siis $P \approx 1{,}8\cdot10^{3}\,\text{W}$. Suuruusluokka on noin $10^{3}\,\text{W}$.

**Tarkempi lasku.** $$\begin{aligned} &P \\ &= 0{,}5 \cdot 1{,}29\,\text{kg/m}^3 \cdot 1\,\text{m}^2 \cdot (13{,}9\,\text{m/s})^3 \\ &\approx 1{,}7\cdot10^{3}\,\text{W} \end{aligned}$$. Kerroin $1{,}7$ on alle $3$, joten suuruusluokka on $10^{3}\,\text{W}$. Rajana on noin $3$ ($\sqrt{10} \approx 3{,}2$; ks. FY1:n luku Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet).

**Vastaus:** $10^{3}\,\text{W}$. Perustelu: $P = \tfrac{1}{2}\rho A v^3$ ja $50\,\text{km/h} = 13{,}9\,\text{m/s}$.

**Järkevyys:** Kun nopeus on $45\ldots55\,\text{km/h}$, teho on $1{,}3\cdot10^{3}\ldots2{,}3\cdot10^{3}\,\text{W}$. Suuruusluokka pysyy samana. Tuulivoimala ei saa koko tehoa talteen. Hyötysuhde on yleensä noin $0{,}4\ldots0{,}5$. Kilowatti on pienen sähkölämmittimen teho.

## fy4-15-L1-10
**Kysytty:** vesivoimalan energiamuunnosten järjestys.
**Periaate:** Energia säilyy eli sitä ei häviä eikä synny. Se vain muuttuu muodosta toiseen.
**Mallivastaus:** Yläaltaan (padon takana olevan altaan) vedellä on potentiaalienergiaa. Kun vesi virtaa alas, energia muuttuu liike-energiaksi, joka pyörittää turbiinia. Turbiini pyörittää generaattoria, joka tuottaa sähköä. Osa energiasta muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön.

## fy4-15-L2-12
**Kysytty:** ovatko neljä väitettä tosia vai epätosia.
**Periaate:** Energia säilyy: voimala vain muuttaa tuulen liike-energiaa sähköksi.
**Mallivastaus:** Väite 1 on tosi, koska ilma antaa osan liike-energiastaan roottorille ja hidastuu. Väite 3 on tosi, koska roottori pyörittää generaattoria, joka tuottaa sähköä. Väite 2 on epätosi. Sivuttain kääntyneen roottorin lapojen piirtämän ympyrän läpi virtaa paljon vähemmän ilmaa, ja siksi konehuone käännetään tuulta päin. Väite 4 on epätosi, koska energiaa ei synny tyhjästä.
