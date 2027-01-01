## fy5-16-L1-01
**Annettu:** melutaso $L = 91\,\text{dB}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$
**Kysytty:** päivittäinen vertailuaika $t_\text{v}$ tunteina
**Periaate:** Melualtistus lasketaan energian keskiarvona: jokainen $3\,\text{dB}$:n nousu kaksinkertaistaa intensiteetin, joten sama annos täyttyy puolessa ajassa.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} n &= \dfrac{L - L_0}{3\,\text{dB}} \\ I &= 2^{\,n}\,I_\text{v} \\ I\,t_\text{v} &= I_\text{v}\,t_0 \\ t_\text{v} &= t_0\,\dfrac{I_\text{v}}{I} = \dfrac{t_0}{2^{\,n}} \end{aligned}$$
**Muunnokset:** Ei tarvita: tasot ovat desibeleinä ja aika saadaan tunteina.
**Sijoitus:** $n = \dfrac{91\,\text{dB} - 85\,\text{dB}}{3\,\text{dB}} = 2$, $t_\text{v} = \dfrac{8\,\text{h}}{2^2} = 2{,}0\,\text{h}$
**Vastaus:** $2{,}0\,\text{h}$. Tasot ovat kokonaisia desibelejä ja sääntö on arvio, joten kaksi merkitsevää numeroa riittää.
**Järkevyys:** Kaksi puolitusta: $8\,\text{h} \to 4\,\text{h} \to 2\,\text{h}$. Intensiteetti on nelinkertainen, ja $4 \cdot 2\,\text{h} = 8\,\text{h}$, joten annos on sama kuin vertailussa.

## fy5-16-L1-02
**Annettu:** yhden puhaltimen taso $L_1 = 70\,\text{dB}$; kaksi samanlaista puhallinta
**Kysytty:** yhteinen taso $L$ desibeleinä
**Periaate:** Kahden lähteen intensiteetit summautuvat, eivät tasot. Kaksi yhtä voimakasta lähdettä kaksinkertaistaa intensiteetin (luku *Intensiteetti ja desibeliasteikko*).
**Kaava:** $$\begin{aligned} L_1 &= 10\,\text{dB}\cdot\lg\dfrac{I_1}{I_0} \\ L &= 10\,\text{dB}\cdot\lg\dfrac{2I_1}{I_0} \\ L - L_1 &= 10\,\text{dB}\cdot\lg\dfrac{2I_1}{I_1} \\ L &= L_1 + 10\,\text{dB}\cdot\lg 2 \end{aligned}$$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $L = 70\,\text{dB} + 10\,\text{dB} \cdot \lg 2 = 70\,\text{dB} + 3{,}01\,\text{dB} = 73{,}01\,\text{dB}$
**Vastaus:** $73\,\text{dB}$, kokonaisina desibeleinä kuten lähtötieto.
**Järkevyys:** Taso nousee vain vähän, vaikka melua tuottava laite kaksinkertaistuu. Tulos $140\,\text{dB}$ olisi kipukynnyksen yläpuolella, mikä ei sovi kahdelle puhaltimelle.

## fy5-16-L1-03
**Annettu:** $L_1 = 88\,\text{dB}$ etäisyydellä $r_1 = 4{,}0\,\text{m}$, uusi etäisyys $r_2 = 8{,}0\,\text{m}$; pistemäinen lähde avoimessa tilassa
**Kysytty:** taso $L_2$ etäisyydellä $r_2$
**Periaate:** Pistemäisen lähteen intensiteetti on kääntäen verrannollinen etäisyyden neliöön, joten kaksinkertainen etäisyys antaa neljäsosan intensiteetistä. Se laskee tasoa $10\,\text{dB} \cdot \lg 4 \approx 6\,\text{dB}$ (luku *Intensiteetti ja desibeliasteikko*).
**Kaava:** $$\begin{aligned} \dfrac{I_2}{I_1} &= \dfrac{r_1^2}{r_2^2} \\ &= \dfrac{r_1^2}{(2r_1)^2} = \dfrac{1}{4} \\ L_2 - L_1 &= 10\,\text{dB}\cdot\lg\dfrac{I_2}{I_1} \\ L_2 &= L_1 + 10\,\text{dB}\cdot\lg\dfrac{1}{4} \\ &\approx L_1 - 6\,\text{dB} \end{aligned}$$
**Muunnokset:** Ei tarvita: $r_2 : r_1 = 8{,}0\,\text{m} : 4{,}0\,\text{m} = 2$.
**Sijoitus:** $L_2 = 88\,\text{dB} - 6\,\text{dB} = 82\,\text{dB}$
**Vastaus:** $82\,\text{dB}$, kokonaisina desibeleinä kuten lähtötieto.
**Järkevyys:** Taso pienenee mutta pysyy samaa suuruusluokkaa: neljäsosa intensiteetistä ei ole neljäsosa desibeliluvusta. Heijastavassa tilassa pudotus olisi pienempi.

## fy5-16-L1-04
**Annettu:** melutaso $L_\text{m} = 106\,\text{dB}$, suojainten vaimennus $\Delta L = 23\,\text{dB}$
**Kysytty:** korvaan pääsevä taso $L$
**Periaate:** Kuulonsuojaimen vaimennus kertoo, kuinka monta desibeliä se pienentää korvaan pääsevää tasoa, joten vaimennus vähennetään melutasosta.
**Kaava:** $L = L_\text{m} - \Delta L$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $L = 106\,\text{dB} - 23\,\text{dB} = 83\,\text{dB}$
**Vastaus:** $83\,\text{dB}$, kokonaisina desibeleinä kuten lähtötiedot.
**Järkevyys:** Toiminta-arvoihin verrataan altistusta ilman suojaimia: $106\,\text{dB}$ ylittää kummankin toiminta-arvon, joten suojaimia on käytettävä. Korvalle tuleva $83\,\text{dB}$ jää altistuksen raja-arvon $87\,\text{dB(A)}$ alle, ja vertailuannos ei täyty työpäivän aikana, jos suojaimet ovat hyvin paikallaan ja niitä pidetään koko ajan. Vertailuannoksen alittaminen ei silti takaa kuulon turvallisuutta. Ilman suojaimia vertailuaika olisi noin $4\,\text{min}$.

## fy5-16-L1-05
**Kysytty:** kuuluuko kukin keino lähteeseen, kulkutiehen vai korvaan
**Periaate:** Lähteessä vähennetään syntyvää ääntä, kulkutiellä estetään tai vaimennetaan äänen eteneminen lähteestä kuulijaan, ja korvalla vähennetään korvaan pääsevää ääntä.
**Mallivastaus:** a) Meluseinä pysäyttää suoran äänen tien ja asuntojen välissä, joten se on kulkutien keino. b) Kotelo sulkee äänen heti koneen ympärille, joten se torjuu melua lähteessä. c) Korvatulpat vaimentavat ääntä vasta korvalla. d) Kattoon asennetut levyt eivät hiljennä konetta, mutta ne vaimentavat heijastuksia, joiden kautta ääni kulkee työntekijälle, joten ne ovat kulkutien keino.

## fy5-16-L2-01
**Annettu:** kaksi samanlaista konetta, kumpikin $L_1 = 85\,\text{dB}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$
**Kysytty:** päivittäinen vertailuaika $t_\text{v}$ tunteina
**Periaate:** Kahden yhtä voimakkaan lähteen intensiteetit summautuvat, joten intensiteetti kaksinkertaistuu ja taso nousee noin $3\,\text{dB}$. Sitten jokainen $3\,\text{dB}$ toiminta-arvon yli puolittaa vertailuajan.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} L &= L_1 + 10\,\text{dB}\cdot\lg\dfrac{2I_1}{I_1} \\ &\approx L_1 + 3\,\text{dB} \\ n &= \dfrac{L - L_0}{3\,\text{dB}} \\ I &= 2^{\,n}\,I_\text{v} \\ I\,t_\text{v} &= I_\text{v}\,t_0 \\ t_\text{v} &= t_0\,\dfrac{I_\text{v}}{I} = \dfrac{t_0}{2^{\,n}} \end{aligned}$$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $L = 85\,\text{dB} + 3\,\text{dB} = 88\,\text{dB}$, $n = \dfrac{88\,\text{dB} - 85\,\text{dB}}{3\,\text{dB}} = 1$, $t_\text{v} = \dfrac{8\,\text{h}}{2^1} = 4{,}0\,\text{h}$
**Vastaus:** $4{,}0\,\text{h}$. Sääntö on arvio, joten kaksi merkitsevää numeroa riittää.
**Järkevyys:** Toinen kone tuo saman energian lisää, joten kokonaisenergia kertyy kaksinkertaisella nopeudella, ja annos täyttyy puolessa ajassa. Tulos on johdonmukainen: $2 \cdot 4\,\text{h} = 8\,\text{h}$.

## fy5-16-L2-02
**Annettu:** taso korvassa $L = 94\,\text{dB}$, kuunteluaika $t = 1{,}5\,\text{h}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$
**Kysytty:** annos prosentteina vertailuannoksesta
**Periaate:** Lasketaan ensin vertailuaika tasolla $94\,\text{dB}$: siinä ajassa kertyy täsmälleen vertailuannos. Annoksen osuus on kuunteluajan ja vertailuajan suhde, koska taso on koko ajan sama.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} n &= \dfrac{L - L_0}{3\,\text{dB}} \\ I &= 2^{\,n}\,I_\text{v} \\ I\,t_\text{v} &= I_\text{v}\,t_0 \\ t_\text{v} &= t_0\,\dfrac{I_\text{v}}{I} = \dfrac{t_0}{2^{\,n}} \\ \text{osuus} &= \dfrac{t}{t_\text{v}}\cdot 100\,\% \end{aligned}$$
**Muunnokset:** Ei tarvita: ajat ovat tunteina, ja yksikkö supistuu.
**Sijoitus:** $n = \dfrac{94\,\text{dB} - 85\,\text{dB}}{3\,\text{dB}} = 3$, $t_\text{v} = \dfrac{8\,\text{h}}{2^3} = 1{,}0\,\text{h}$, osuus $= \dfrac{1{,}5\,\text{h}}{1{,}0\,\text{h}} \cdot 100\,\% = 150\,\%$
**Vastaus:** $150\,\%$, kaksi merkitsevää numeroa kuten ajassa $1{,}5\,\text{h}$.
**Järkevyys:** Kuunteluaika on pidempi kuin vertailuaika, joten annos ylittää vertailun, eli yli $100\,\%$ on odotettu. Jos ääntä pienennettäisiin $3\,\text{dB}$, annos puolittuisi $75\,\%$:iin.

## fy5-16-L2-03
**Annettu:** $L_1 = 78\,\text{dB}$ etäisyydellä $r_1 = 2{,}0\,\text{m}$, toivottu taso $L_2 = 60\,\text{dB}$; pistemäinen lähde avoimessa tilassa
**Kysytty:** etäisyys $r_2$ metreinä
**Periaate:** Avoimessa tilassa jokainen etäisyyden kaksinkertaistuminen laskee tasoa $6\,\text{dB}$, koska intensiteetti pienenee neljäsosaan (luku *Intensiteetti ja desibeliasteikko*). Lasketaan, montako kaksinkertaistumista tarvitaan.
**Kaava:** $$\begin{aligned} \dfrac{r_2}{r_1} &= 2^{\,k} \\ L_1 - L_2 &= 10\,\text{dB}\cdot\lg\dfrac{I_1}{I_2} \\ &= 10\,\text{dB}\cdot\lg\dfrac{r_2^2}{r_1^2} \\ &= 20\,\text{dB}\cdot\lg 2^{\,k} \\ &\approx k\cdot 6\,\text{dB} \\ k &= \dfrac{L_1 - L_2}{6\,\text{dB}} \\ r_2 &= 2^{\,k}\,r_1 \end{aligned}$$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $k = \dfrac{78\,\text{dB} - 60\,\text{dB}}{6\,\text{dB}} = 3$, $r_2 = 2^3 \cdot 2{,}0\,\text{m} = 16\,\text{m}$
**Vastaus:** $16\,\text{m}$, kaksi merkitsevää numeroa kuten etäisyydessä $2{,}0\,\text{m}$.
**Järkevyys:** Etäisyyksillä $2\,\text{m}$, $4\,\text{m}$, $8\,\text{m}$ ja $16\,\text{m}$ tasot ovat $78\,\text{dB}$, $72\,\text{dB}$, $66\,\text{dB}$ ja $60\,\text{dB}$. Pihalla talojen seinät heijastavat ääntä, joten todellisuudessa tarvittaisiin hieman pidempi matka.

## fy5-16-L2-04
**Annettu:** taso laskee $L_1 = 92\,\text{dB}$:stä $L_2 = 62\,\text{dB}$:iin ajassa $\Delta t = 0{,}45\,\text{s}$; lasku on tasainen
**Kysytty:** jälkikaiunta-aika $T$ eli aika, jossa taso laskee $60\,\text{dB}$
**Periaate:** Kun taso laskee tasaisesti, se laskee yhtä monta desibeliä jokaisessa sekunnissa. Jälkikaiunta-aika saadaan laskunopeudesta: mitattu aika kerrotaan luvulla, joka kertoo, kuinka moninkertainen $60\,\text{dB}$:n lasku on mitattuun laskuun verrattuna. Mittaus tehdään usein näin, koska huoneen taustamelu peittää täyden $60\,\text{dB}$:n pudotuksen.
**Kaava:** $$\begin{aligned} \dfrac{L_1 - L_2}{\Delta t} &= \dfrac{60\,\text{dB}}{T} \\ T &= \dfrac{60\,\text{dB}}{L_1 - L_2}\cdot\Delta t \end{aligned}$$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $T = \dfrac{60\,\text{dB}}{92\,\text{dB} - 62\,\text{dB}} \cdot 0{,}45\,\text{s} = 2 \cdot 0{,}45\,\text{s} = 0{,}90\,\text{s}$
**Vastaus:** $0{,}90\,\text{s}$, kaksi merkitsevää numeroa kuten ajassa $0{,}45\,\text{s}$.
**Järkevyys:** Mitattu lasku $30\,\text{dB}$ on puolet $60\,\text{dB}$:stä, joten aika kaksinkertaistuu. Tulos on pidempi kuin luokille tavoiteltu noin puoli sekuntia, mikä sopii tyhjään, kovapintaiseen luokkaan.

## fy5-16-L2-08
**Kysytty:** mitä päätelmää kompressorin melutason mittaukset neljältä etäisyydeltä tukevat, kun lukeman epävarmuus on $\Delta L = 1\,\text{dB}$
**Periaate:** Pistemäisen lähteen intensiteetti on avoimessa tilassa kääntäen verrannollinen etäisyyden neliöön. Kun etäisyys kaksinkertaistuu, intensiteetti putoaa neljäsosaan ja taso pienenee $10\,\text{dB} \cdot \lg 4 \approx 6{,}0\,\text{dB}$. Kahden lukeman erotuksen epävarmuus on enintään $2\Delta L = 2\,\text{dB}$, joten tätä pienemmät erot eivät ole mitattavia.
**Mallivastaus:** Aineisto tukee päätelmää, että taso laskee noin $6\,\text{dB}$ joka kerta, kun etäisyys kaksinkertaistuu. Peräkkäisten lukemien erotukset ovat

$91\,\text{dB} - 85\,\text{dB} = 6\,\text{dB}$

$85\,\text{dB} - 79\,\text{dB} = 6\,\text{dB}$

$79\,\text{dB} - 74\,\text{dB} = 5\,\text{dB}$

Kaikki erotukset ovat odotetun $6{,}0\,\text{dB}$:n tuntumassa, ja suurin poikkeama $1\,\text{dB}$ on pienempi kuin erotuksen epävarmuus $2\,\text{dB}$. Siksi myöskään viimeisen välin pienempi lasku ei osoita, että ääni vaimenisi kauempana hitaammin. Taso ei puolitu: puolet $91\,\text{dB}$:stä olisi noin $46\,\text{dB}$, kun mitattiin $85\,\text{dB}$.

Etäisyydellä $4{,}0\,\text{m}$ lukema on $85\,\text{dB}$, mutta epävarmuuden vuoksi todellinen taso voi olla $84$–$86\,\text{dB}$, joten ylempi toiminta-arvo voi ylittyä. Toiminta-arvo ei myöskään ole turvallisuusraja, joten mittaus ei osoita $8\,\text{h}$:n työskentelyä turvalliseksi.

## fy5-16-L3-01
**Annettu:** $t_1 = 4{,}0\,\text{h}$ tasolla $L_1 = 88\,\text{dB}$, $t_2 = 4{,}0\,\text{h}$ tasolla $L_2 = 82\,\text{dB}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$
**Kysytty:** päivän annos prosentteina vertailuannoksesta
**Periaate:** Annos on korvaan kertynyt energia, joten eri jaksojen osuudet lasketaan yhteen. Kunkin jakson osuus on sen keston ja kyseisen tason vertailuajan suhde.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} n_i &= \dfrac{L_i - L_0}{3\,\text{dB}} \\ I_i &= 2^{\,n_i}\,I_\text{v} \\ I_i\,t_{\text{v},i} &= I_\text{v}\,t_0 \\ t_{\text{v},i} &= \dfrac{t_0}{2^{\,n_i}} \\ \text{annos} &= \left(\dfrac{t_1}{t_{\text{v},1}} + \dfrac{t_2}{t_{\text{v},2}}\right)\cdot 100\,\% \end{aligned}$$
**Muunnokset:** Ei tarvita: ajat ovat tunteina, ja yksikkö supistuu.
**Sijoitus:** $n_1 = 1$, joten $t_{\text{v},1} = 8\,\text{h} : 2 = 4{,}0\,\text{h}$. $n_2 = \dfrac{82\,\text{dB} - 85\,\text{dB}}{3\,\text{dB}} = -1$, joten $t_{\text{v},2} = 8\,\text{h} \cdot 2 = 16\,\text{h}$. Annos $D = \dfrac{4{,}0\,\text{h}}{4{,}0\,\text{h}} + \dfrac{4{,}0\,\text{h}}{16\,\text{h}} = 1 + 0{,}25 = 1{,}25 = 125\,\%$
**Vastaus:** $125\,\%$. Ajat on annettu kahden numeron tarkkuudella, joten tulos on arvio, noin $1{,}3$-kertainen annos. Päivittäinen altistus ylittää ylemmän toiminta-arvon, joten kuulonsuojaimia on käytettävä ja melua on vähennettävä.
**Järkevyys:** Jo lastauslaiturin $4\,\text{h}$ täyttää koko annoksen, joten tuloksen täytyy olla yli $100\,\%$. Pakkaamon osuus on pieni, koska siellä intensiteetti on vain neljäsosa laiturin intensiteetistä.

## fy5-16-L3-02
**Annettu:** kaksi samanlaista yksikköä, kumpikin $L_1 = 55\,\text{dB}$ etäisyydellä $r_1 = 3{,}0\,\text{m}$; ikkunan etäisyys kummastakin $r_2 = 12\,\text{m}$; pistemäiset lähteet avoimessa tilassa
**Kysytty:** taso $L$ ikkunan kohdalla, kun molemmat käyvät
**Periaate:** Lasketaan ensin yhden yksikön taso ikkunalla: jokainen etäisyyden kaksinkertaistuminen laskee tasoa $6\,\text{dB}$. Kahden yhtä voimakkaan lähteen intensiteetit summautuvat, joten yhteinen taso on $3\,\text{dB}$ suurempi.
**Kaava:** $$\begin{aligned} \dfrac{r_2}{r_1} &= 2^{\,k} \\ L_1 - L_\text{yksi} &= 10\,\text{dB}\cdot\lg\dfrac{I_1}{I_\text{yksi}} \\ &= 20\,\text{dB}\cdot\lg 2^{\,k} \\ &\approx k\cdot 6\,\text{dB} \\ L_\text{yksi} &= L_1 - k\cdot 6\,\text{dB} \\ L &= L_\text{yksi} + 10\,\text{dB}\cdot\lg 2 \\ &\approx L_\text{yksi} + 3\,\text{dB} \end{aligned}$$
**Muunnokset:** Ei tarvita: $r_2 : r_1 = 12\,\text{m} : 3{,}0\,\text{m} = 4$, joten $2^{\,k} = 4$ ja $k = 2$.
**Sijoitus:** $L_\text{yksi} = 55\,\text{dB} - 2 \cdot 6\,\text{dB} = 43\,\text{dB}$. $L = 43\,\text{dB} + 3\,\text{dB} = 46\,\text{dB}$
**Vastaus:** $46\,\text{dB}$, kokonaisina desibeleinä kuten lähtötieto.
**Järkevyys:** Yhden yksikön taso on etäisyyden vuoksi selvästi pienempi kuin lähellä, ja toinen yksikkö nostaa sitä vain vähän. Taso on pienempi kuin hiljaisen keskustelun taso, mutta makuuhuoneessa tasainen humina voi silti häiritä unta.

## fy5-16-L3-03
**Kysytty:** miksi vastamelu vaimentaa matalaa huminaa paremmin kuin puhetta
**Periaate:** Vastamelu kumoaa melun heikentävällä interferenssillä vain, jos se on korvan kohdalla vastakkaisessa vaiheessa. Aallonpituus $\lambda = \dfrac{v}{f}$ ja jaksonaika $T = \dfrac{1}{f}$ kertovat, kuinka tarkasti ajoituksen ja paikan on osuttava.
**Mallivastaus:** Huminan aallonpituus on $\lambda = \dfrac{343\,\text{m/s}}{100\,\text{Hz}} \approx 3{,}4\,\text{m}$ ja jaksonaika $10\,\text{ms}$. Koko korvakäytävä ja kuvun sisus ovat pieniä aallonpituuteen verrattuna, ja elektroniikalla on aikaa muodostaa vastakkainen signaali, joten vastamelu pysyy korvan kohdalla vastakkaisessa vaiheessa. Puheen aallonpituudet ovat $\dfrac{343\,\text{m/s}}{3000\,\text{Hz}} \approx 11\,\text{cm}$ ja $\dfrac{343\,\text{m/s}}{1000\,\text{Hz}} \approx 34\,\text{cm}$, ja jaksonaika on enintään $1\,\text{ms}$.

Pienikin ajoitusvirhe tai muutaman senttimetrin paikkaero siirtää vaihetta paljon, jolloin aallot eivät enää kumoa toisiaan. Lisäksi puhe vaihtelee nopeasti, kun taas humina on tasaista. Korkeita ääniä vaimentavat lähinnä kuulokkeiden kuvut.

## fy5-16-L1-06
**Kysytty:** mikä toimenpide lyhentää luokan jälkikaiunta-aikaa
**Periaate:** Jälkikaiunta-aika on aika, jossa taso laskee $60\,\text{dB}$ äänilähteen vaiettua. Kovat pinnat heijastavat ääntä ja pitävät sen huoneessa, pehmeät ja huokoiset pinnat vaimentavat heijastuksia, joten taso laskee nopeammin.
**Mallivastaus:** Jälkikaiunta-aikaa lyhentää se, että kattoon asennetaan huokoisia vaimennuslevyjä, jotka imevät osan niihin osuvasta äänestä. Kiiltävät laatat ja lasipinnat ovat kovia pintoja, jotka heijastavat ääntä takaisin huoneeseen ja pidentäisivät aikaa. Äänen voimakkuuden pienentäminen ei auta, koska jälkikaiunta-aika mitataan $60\,\text{dB}$:n pudotuksena eikä se riipu alkutasosta.

## fy5-16-L1-07
**Annettu:** ulkotaso $L_\text{ulko} = 68\,\text{dB}$, sisätaso $L_\text{sisä} = 41\,\text{dB}$
**Kysytty:** seinän ja ikkunoiden vaimennus $\Delta L$
**Periaate:** Vaimennus kertoo, kuinka monta desibeliä rakenne pienentää tasoa, joten se on ulko- ja sisätason erotus.
**Kaava:** $\Delta L = L_\text{ulko} - L_\text{sisä}$
**Muunnokset:** Ei tarvita.
**Sijoitus:** $\Delta L = 68\,\text{dB} - 41\,\text{dB} = 27\,\text{dB}$
**Vastaus:** $27\,\text{dB}$, kokonaisina desibeleinä kuten lähtötiedot.
**Järkevyys:** Vaimennus lisättynä sisätasoon antaa ulkotason: $41\,\text{dB} + 27\,\text{dB} = 68\,\text{dB}$. Sisällä on hiljaisempaa kuin ulkona, kuten pitääkin.

## fy5-16-L1-08
**Kysytty:** miten kaiutin tuottaa äänen sähköisestä signaalista
**Periaate:** Kaiuttimessa signaali on vaihtovirta, joka kulkee magneetin kentässä olevassa kelassa. Magneettikenttä kohdistaa virtaan vaihtuvan voiman, joten kela ja siihen kiinnitetty kartio värähtelevät, ja kartio synnyttää ilmaan ääniaallon.
**Mallivastaus:** Kelan vaihtovirta ja magneetti saavat kartion värähtelemään signaalin tahdissa, ja kartio työntää ilmaa edestakaisin. Mikrofonissa tapahtuu päinvastoin: ääni liikuttaa kalvoa, ja liike synnyttää jännitteen. Magneetti on kaiuttimessa paikallaan, eikä äänen synty perustu ilman lämpenemiseen.

## fy5-16-L2-05
**Annettu:** ennen levyjä taso laskee $90{,}3\,\text{dB}$:stä $74{,}4\,\text{dB}$:iin ja levyjen jälkeen $90{,}2\,\text{dB}$:stä $50{,}1\,\text{dB}$:iin ajassa $\Delta t = 0{,}40\,\text{s}$; lasku on tasainen
**Kysytty:** jälkikaiunta-ajan lyhenemä prosentteina
**Periaate:** Kun taso laskee tasaisesti, jälkikaiunta-aika on aika, jossa lasku on $60\,\text{dB}$. Lasketaan se kummallekin mittaukselle mitatun pudotuksen ja ajan avulla ja verrataan aikoja.
**Taulukon lukeminen:** Pudotus ennen levyjä on $$\begin{aligned} \Delta L_1 &= 90{,}3\,\text{dB} - 74{,}4\,\text{dB} \\ &= 15{,}9\,\text{dB} \end{aligned}$$ ja levyjen jälkeen $$\begin{aligned} \Delta L_2 &= 90{,}2\,\text{dB} - 50{,}1\,\text{dB} \\ &= 40{,}1\,\text{dB} \end{aligned}$$.
**Kaava:** $$\begin{aligned} \dfrac{\Delta L}{\Delta t} &= \dfrac{60\,\text{dB}}{T} \\ T &= \dfrac{60\,\text{dB}}{\Delta L}\cdot\Delta t \\ \text{lyhenemä} &= \dfrac{T_1 - T_2}{T_1}\cdot 100\,\% \end{aligned}$$
**Muunnokset:** Ei tarvita.
**Sijoitus:**
$$\begin{aligned}
T_1 &= \frac{60\,\text{dB}}{15{,}9\,\text{dB}} \cdot 0{,}40\,\text{s} \\
&= 1{,}51\,\text{s} \\
T_2 &= \frac{60\,\text{dB}}{40{,}1\,\text{dB}} \cdot 0{,}40\,\text{s} \\
&= 0{,}599\,\text{s} \\
\text{lyhenemä} &= \frac{1{,}51 - 0{,}599}{1{,}51} \cdot 100\,\% \\
&= 60{,}3\,\%
\end{aligned}$$
**Vastaus:** $60{,}3\,\%$. Lähtötiedoissa on kolme merkitsevää numeroa, joten tulos annetaan kolmella.
**Järkevyys:** Jälkikaiunta-aika lyheni noin $1{,}5\,\text{s}$:sta noin $0{,}6\,\text{s}$:iin, eli se on noin $0{,}4$-kertainen. Levyjen jälkeen taso laskee $40{,}1\,\text{dB} : 15{,}9\,\text{dB} \approx 2{,}5$-kertaisella nopeudella, ja $1 - 1 : 2{,}5 = 0{,}6$ vastaa tulosta. Aika $0{,}6\,\text{s}$ sopii puheluokkaan.

## fy5-16-L2-06
**Annettu:** vaimennus $\Delta L = L_\text{ilman} - L_\text{este}$ taajuuksilla $125$, $500$, $2000$ ja $4000\,\text{Hz}$ taulukon arvoista; äänen nopeus $v = 343\,\text{m/s}$
**Kysytty:** a) ero vaimennuksessa taajuuksilla $4000\,\text{Hz}$ ja $500\,\text{Hz}$; b) miksi matala ääni vaimenee huonommin
**Periaate:** Esteen vaimennus on tason pudotus esteen takana. Aalto taipuu esteen taakse sitä paremmin, mitä pidempi sen aallonpituus $\lambda = \dfrac{v}{f}$ on esteen kokoon verrattuna.
**Taulukon lukeminen:** Taulukosta vaimennukset ovat $125\,\text{Hz}$: $8{,}1\,\text{dB}$, $500\,\text{Hz}$: $13{,}4\,\text{dB}$, $2000\,\text{Hz}$: $22{,}2\,\text{dB}$ ja $4000\,\text{Hz}$: $25{,}2\,\text{dB}$.
**Kaava:** $\Delta L = L_\text{ilman} - L_\text{este}$ ja $\lambda = \dfrac{v}{f}$
**Muunnokset:** Ei tarvita.
**Sijoitus:**
$$\begin{aligned}
\Delta L_{500} &= 68{,}4\,\text{dB} - 55{,}0\,\text{dB} \\
&= 13{,}4\,\text{dB} \\
\Delta L_{4000} &= 60{,}3\,\text{dB} - 35{,}1\,\text{dB} \\
&= 25{,}2\,\text{dB} \\
\Delta L_{4000} - \Delta L_{500} &= 11{,}8\,\text{dB}
\end{aligned}$$
Aallonpituudet ovat $\lambda_{125} = \dfrac{343\,\text{m/s}}{125\,\text{Hz}} = 2{,}7\,\text{m}$ ja $\lambda_{4000} = \dfrac{343\,\text{m/s}}{4000\,\text{Hz}} = 0{,}086\,\text{m}$.
**Vastaus:** a) $11{,}8\,\text{dB}$. b) Matalan äänen aallonpituus $2{,}7\,\text{m}$ on esteen korkeuden luokkaa, joten aalto taipuu esteen yli ja äänen taso esteen takana pysyy suurempana. Korkean äänen aallonpituus $0{,}086\,\text{m}$ on paljon esteen kokoa pienempi, joten este jättää sen varjoonsa.
**Järkevyys:** Vaimennus kasvaa taajuuden mukana joka rivillä: $8{,}1 < 13{,}4 < 22{,}2 < 25{,}2\,\text{dB}$. Siksi tulos on positiivinen, ja ero on pienempi kuin suurin vaimennus $25{,}2\,\text{dB}$.

## fy5-16-L2-07
**Annettu:** työpisteen taso $L = 109\,\text{dB}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$; opiskelijan tulos $1{,}0\,\text{h}$
**Kysytty:** a) mikä opiskelijan päättelyssä on väärin; b) oikea vertailuaika $t_\text{v}$ minuutteina
**Periaate:** Jokainen $3\,\text{dB}$ toiminta-arvon yli puolittaa vertailuajan, joten aika jaetaan kahdella jokaista $3\,\text{dB}$:n askelta kohti. Askeleet kertautuvat: aika jaetaan luvulla $2^{\,n}$, ei luvulla $n$.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} n &= \dfrac{L - L_0}{3\,\text{dB}} \\ I &= 2^{\,n}\,I_\text{v} \\ I\,t_\text{v} &= I_\text{v}\,t_0 \\ t_\text{v} &= t_0\,\dfrac{I_\text{v}}{I} = \dfrac{t_0}{2^{\,n}} \end{aligned}$$
**Muunnokset:** $1\,\text{h} = 60\,\text{min}$.
**Sijoitus:**
$$\begin{aligned}
n &= \frac{109\,\text{dB} - 85\,\text{dB}}{3\,\text{dB}} \\
&= 8 \\
t_\text{v} &= \frac{8\,\text{h}}{2^{\,8}} \\
&= \frac{480\,\text{min}}{256} \\
&= 1{,}875\,\text{min} \\
&\approx 1{,}9\,\text{min}
\end{aligned}$$
**Vastaus:** a) Opiskelija laski askelten määrän $n = 8$ oikein mutta jakoi ajan luvulla $8$. Jokainen askel puolittaa jäljellä olevan ajan, joten aika jaetaan kahdella kahdeksan kertaa eli kaikkiaan luvulla $256$. b) Vertailuaika on noin $1{,}9\,\text{min}$, eli vajaat kaksi minuuttia.
**Järkevyys:** Opiskelijan tulos $1{,}0\,\text{h}$ eli $60\,\text{min}$ on $32$-kertainen oikeaan nähden. Hänen tavallaan jokainen lisäaskel lyhentäisi aikaa yhä vähemmän, vaikka energia kasvaa joka askeleella samassa suhteessa. Tarkistus puolittamalla: kolme puolitusta vie ajan $8\,\text{h} \to 1\,\text{h}$, ja viisi lisää vie ajan $60\,\text{min} \to 1{,}875\,\text{min}$, yhteensä kahdeksan puolitusta.

## fy5-16-L3-04
**Annettu:** sahaus $L_1 = 97\,\text{dB}$, $t_1 = 1{,}0\,\text{h}$; höyläys $L_2 = 91\,\text{dB}$, $t_2 = 2{,}0\,\text{h}$; kokoaminen $L_3 = 85\,\text{dB}$, $t_3 = 3{,}0\,\text{h}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$
**Kysytty:** a) päivän annos prosentteina; b) kuulonsuojainten pienin vaimennus $\Delta L$; c) riittääkö sahan koteloiminen
**Periaate:** Annos on korvaan kertynyt energia, joten vaiheiden osuudet lasketaan yhteen. Osuus on keston ja kyseisen tason vertailuajan suhde. Kuulonsuojain pienentää kaikkien vaiheiden intensiteettiä samalla kertoimella, joten annos jaetaan luvulla $2^{\,\Delta L / (3\,\text{dB})}$.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} n_i &= \dfrac{L_i - L_0}{3\,\text{dB}} \\ I_i &= 2^{\,n_i}\,I_\text{v} \\ I_i\,t_{\text{v},i} &= I_\text{v}\,t_0 \\ t_{\text{v},i} &= \dfrac{t_0}{2^{\,n_i}} \\ D &= \sum\dfrac{t_i}{t_{\text{v},i}} \\ I_\text{korva} &= \dfrac{I}{2^{\,\Delta L/(3\,\text{dB})}} \\ D_\text{korva} &= \dfrac{D}{2^{\,\Delta L/(3\,\text{dB})}} \\ D_\text{korva} &\le 1 \end{aligned}$$
**Muunnokset:** Ei tarvita: ajat ovat tunteina, ja yksikkö supistuu.
**Sijoitus:**
Sahaus: $n_1 = \dfrac{97 - 85}{3} = 4$, joten $t_{\text{v},1} = 8\,\text{h} : 16 = 0{,}50\,\text{h}$ ja osuus on $1{,}0\,\text{h} : 0{,}50\,\text{h} = 2{,}0$. Höyläys: $n_2 = 2$, $t_{\text{v},2} = 2{,}0\,\text{h}$ ja osuus $1{,}0$. Kokoaminen: $n_3 = 0$, $t_{\text{v},3} = 8\,\text{h}$ ja osuus $0{,}375$.
$$\begin{aligned}
D &= 2{,}0 + 1{,}0 + 0{,}375 \\
&= 3{,}375
\end{aligned}$$
Kohta b:
$$\begin{aligned}
2^{\,\Delta L / (3\,\text{dB})} &\ge 3{,}375
\end{aligned}$$
Tuntematon on eksponentissa, joten otetaan molemmista puolista $\lg$. Koska $\lg(2^x) = x \cdot \lg 2$, saadaan $\dfrac{\Delta L}{3\,\text{dB}} \cdot \lg 2 \ge \lg 3{,}375$.
$$\begin{aligned}
\Delta L &\ge 3\,\text{dB} \cdot \frac{\lg 3{,}375}{\lg 2} \\
&= 3\,\text{dB} \cdot 1{,}755 \\
&= 5{,}26\,\text{dB}
\end{aligned}$$
Kohta c: kotelo laskee sahauksen tason arvoon $87\,\text{dB}$, jolloin $n_1 = \dfrac{2}{3}$ ja $t_{\text{v},1} = \dfrac{8\,\text{h}}{2^{2/3}} = 5{,}04\,\text{h}$, osuus $1{,}0 : 5{,}04 = 0{,}198$. Uusi annos on $$\begin{aligned} D &= 0{,}198 + 1{,}0 + 0{,}375 \\ &= 1{,}57 \end{aligned}$$.
**Vastaus:** a) noin $340\,\%$. b) vähintään $5{,}3\,\text{dB}$. c) Ei riitä yksin, koska annos on edelleen noin $160\,\%$ vertailuannoksesta. Kotelon lisäksi tarvitaan esimerkiksi kuulonsuojaimet, joiden vaimennus on vähintään $\dfrac{3\,\text{dB} \cdot \lg 1{,}57}{\lg 2} = 2{,}0\,\text{dB}$, tai höyläyskoneen sijoittaminen erilleen työpisteestä.
**Järkevyys:** Sahaus ja höyläys ovat yli toiminta-arvon, joten annoksen täytyy olla yli $100\,\%$. Tavalliset suojaimet vaimentavat $20$–$30\,\text{dB}$, joten vaatimus $5{,}3\,\text{dB}$ täyttyy helposti.

## fy5-16-L3-05
**Annettu:** $L_1 = 112\,\text{dB}$ etäisyydellä $r_1 = 2{,}0\,\text{m}$, kuulija etäisyydellä $r_2 = 8{,}0\,\text{m}$; tulppien vaimennus $\Delta L = 8\,\text{dB}$; konsertin kesto $t = 3{,}0\,\text{h}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$
**Kysytty:** a) taso ilman tulppia; b) vertailuaika tulppien kanssa; c) annos prosentteina ja jääkö se vertailuannoksen alle etäisyydellä $16\,\text{m}$
**Periaate:** Pistemäisen lähteen taso laskee $6\,\text{dB}$ jokaisella etäisyyden kaksinkertaistumisella. Tulpat vähentävät korvaan pääsevää tasoa vaimennuksensa verran, ja vertailuaika saadaan säännöstä, jossa jokainen $3\,\text{dB}$ toiminta-arvon yli puolittaa ajan. Annos on kuunteluajan ja vertailuajan suhde.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} \dfrac{r_2}{r_1} &= 2^{\,k} \\ L_1 - L_2 &= 20\,\text{dB}\cdot\lg\dfrac{r_2}{r_1} \\ &\approx k\cdot 6\,\text{dB} \\ L_2 &= L_1 - k\cdot 6\,\text{dB} \\ L &= L_2 - \Delta L \\ n &= \dfrac{L - L_0}{3\,\text{dB}} \\ I &= 2^{\,n}\,I_\text{v} \\ I\,t_\text{v} &= I_\text{v}\,t_0 \\ t_\text{v} &= t_0\,\dfrac{I_\text{v}}{I} = \dfrac{t_0}{2^{\,n}} \end{aligned}$$
**Muunnokset:** Ei tarvita: $r_2 : r_1 = 8{,}0\,\text{m} : 2{,}0\,\text{m} = 4$, joten $k = 2$.
**Sijoitus:**
Kohta a: $L_2 = 112\,\text{dB} - 2 \cdot 6\,\text{dB} = 100\,\text{dB}$.
Kohta b: tulppien kanssa taso on $L = 100\,\text{dB} - 8\,\text{dB} = 92\,\text{dB}$.
$$\begin{aligned}
n &= \frac{92\,\text{dB} - 85\,\text{dB}}{3\,\text{dB}} \\
&= 2{,}33 \\
t_\text{v} &= \frac{8\,\text{h}}{2^{\,2{,}33}} \\
&= 1{,}59\,\text{h}
\end{aligned}$$
Kohta c: annos on $\dfrac{3{,}0\,\text{h}}{1{,}59\,\text{h}} = 1{,}89$ eli $190\,\%$. Etäisyydellä $16\,\text{m}$ taso on $100\,\text{dB} - 6\,\text{dB} = 94\,\text{dB}$ ja tulpat korvissa $86\,\text{dB}$. Silloin $n = \dfrac{1}{3}$, $t_\text{v} = \dfrac{8\,\text{h}}{2^{1/3}} = 6{,}35\,\text{h}$ ja annos on $\dfrac{3{,}0\,\text{h}}{6{,}35\,\text{h}} = 0{,}47$ eli $47\,\%$.
**Vastaus:** a) $100\,\text{dB}$. b) $1{,}6\,\text{h}$, kaksi merkitsevää numeroa, koska tasot on annettu kokonaisina desibeleinä. c) Paikallaan etäisyydellä $8{,}0\,\text{m}$ annos on $190\,\%$ vertailuannoksesta. Jos kuulija pitää tulpat korvissa myös etäisyydellä $16\,\text{m}$, annos putoaa noin $47\,\%$:iin eli jää vertailuannoksen alle. Se ei takaa kuulon turvallisuutta, mutta pienentää rasitusta selvästi.
**Järkevyys:** Ilman tulppia vertailuaika olisi vain $8\,\text{h} : 2^5 = 0{,}25\,\text{h}$, joten $8\,\text{dB}$:n vaimennus pidentää sitä noin kuusinkertaiseksi, ja $1{,}587\,\text{h} : 0{,}25\,\text{h} \approx 6{,}35 \approx 2^{8/3}$.

## fy5-16-L1-09
**Annettu:** kuvasta ruohonleikkurin taso $L = 90\,\text{dB}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$
**Kysytty:** vertailuaika $t_\text{v}$ tunteina
**Periaate:** Melualtistus lasketaan energian keskiarvona: jokainen $3\,\text{dB}$:n nousu kaksinkertaistaa intensiteetin ja puolittaa ajan, jossa sama annos kertyy.
**Kuvaajan lukeminen:** Asteikolla ruohonleikkurin merkki on kohdassa $90\,\text{dB}$, punaisella merkityn kuulovaurion vaara -alueen sisällä, joka alkaa kohdasta $85\,\text{dB}$.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} n &= \dfrac{L - L_0}{3\,\text{dB}} \\ I &= 2^{\,n}\,I_\text{v} \\ I\,t_\text{v} &= I_\text{v}\,t_0 \\ t_\text{v} &= t_0\,\dfrac{I_\text{v}}{I} = \dfrac{t_0}{2^{\,n}} \end{aligned}$$
**Muunnokset:** Ei tarvita: tasot ovat desibeleinä ja aika saadaan tunteina.
**Sijoitus:** $n = \dfrac{90\,\text{dB} - 85\,\text{dB}}{3\,\text{dB}} = \dfrac{5}{3}$, $t_\text{v} = \dfrac{8\,\text{h}}{2^{5/3}} = \dfrac{8\,\text{h}}{3{,}175} = 2{,}52\,\text{h}$
**Vastaus:** $2{,}5\,\text{h}$. Taso luetaan kuvasta kokonaisena desibelinä ja sääntö on arvio, joten kaksi merkitsevää numeroa riittää.
**Järkevyys:** Taso $90\,\text{dB}$ on tasojen $88\,\text{dB}$ ($4\,\text{h}$) ja $91\,\text{dB}$ ($2\,\text{h}$) välissä lähempänä ylempää tasoa $91\,\text{dB}$, ja $2{,}5\,\text{h}$ on kahden ja neljän tunnin välissä lähempänä kahta tuntia.

## fy5-16-L2-09
**Annettu:** kuvasta rock-konsertin taso $L = 105\,\text{dB}$; korvatulppien vaimennus $\Delta L = 12\,\text{dB}$; vertailu $L_0 = 85\,\text{dB}$ ja $t_0 = 8\,\text{h}$
**Kysytty:** vertailuaika $t_\text{v}$ minuutteina
**Periaate:** Korvatulpat laskevat korvaan tulevaa tasoa, ja annos riippuu korvan tasosta. Jokainen $3\,\text{dB}$:n nousu puolittaa vertailuajan, koska melualtistus lasketaan energian keskiarvona.
**Kuvaajan lukeminen:** Rock-konsertin merkki on asteikolla kohdassa $105\,\text{dB}$, kuulovaurion vaara -alueella.
**Kaava:** Olkoon $I_\text{v}$ tason $L_0$ intensiteetti. $$\begin{aligned} L_\text{korva} &= L - \Delta L \\ n &= \dfrac{L_\text{korva} - L_0}{3\,\text{dB}} \\ I &= 2^{\,n}\,I_\text{v} \\ I\,t_\text{v} &= I_\text{v}\,t_0 \\ t_\text{v} &= t_0\,\dfrac{I_\text{v}}{I} = \dfrac{t_0}{2^{\,n}} \end{aligned}$$
**Muunnokset:** $t_0 = 8\,\text{h} = 8 \cdot 60\,\text{min} = 480\,\text{min}$.
**Sijoitus:** $L_\text{korva} = 105\,\text{dB} - 12\,\text{dB} = 93\,\text{dB}$, $n = \dfrac{93\,\text{dB} - 85\,\text{dB}}{3\,\text{dB}} = \dfrac{8}{3}$, $t_\text{v} = \dfrac{480\,\text{min}}{2^{8/3}} = \dfrac{480\,\text{min}}{6{,}350} = 75{,}6\,\text{min}$
**Vastaus:** $76\,\text{min}$. Taso luetaan kuvasta kokonaisena desibelinä ja sääntö on arvio, joten kaksi merkitsevää numeroa riittää.
**Järkevyys:** Taso korvassa on $8\,\text{dB}$ vertailutason yläpuolella, siis $6\,\text{dB}$:n ($120\,\text{min}$) ja $9\,\text{dB}$:n ($60\,\text{min}$) ylityksen välissä, joten noin $76\,\text{min}$ on järkevä tulos. Ilman tulppia aika olisi vain $4{,}7\,\text{min}$, joten tulpat pidentävät sitä noin kuusitoistakertaiseksi.

## fy5-16-L2-10
**Annettu:** tasot $L_1 = 85\,\text{dB}$ ja $L_2 = 94\,\text{dB}$, aika $t_1 = 8\,\text{h}$; b-kohdassa tason muutos $3\,\text{dB}$ tai $10\,\text{dB}$. Aineistosta (Työterveyslaitos, *Melu*, luettu 15. marraskuuta 2026): meluasetuksen alempi toiminta-arvo $80\,\text{dB(A)}$, ylempi toiminta-arvo $85\,\text{dB(A)}$ ja raja-arvo $87\,\text{dB(A)}$ sekä tieto, että melun energia-annos määritetään aina kahdeksan tunnin laskennalliselle työpäivälle. Laskuissa kirjoitetaan lyhyesti dB.
**Kysytty:** a) miksi asteikko on logaritminen; b) intensiteettien suhde $\dfrac{I_2}{I_1}$, kun taso kasvaa $3\,\text{dB}$ tai $10\,\text{dB}$; c) tasojen vertailu ja aika $t_2$ tunteina tasolla $L_2$; d) arvio väitteestä
**Periaate:** Intensiteettitaso määritellään intensiteetin logaritmin avulla (luku *Intensiteetti ja desibeliasteikko*), joten tasojen erotuksesta saadaan intensiteettien suhde. Intensiteetti $I$ on teho pinta-alaa kohti, joten ajassa $t$ korvaan tulee pinta-alaa kohti energia $It$. Aineiston mukaan altistus arvioidaan energia-annoksena, joten kaksi altistusta ovat yhtä suuret, kun tulo $It$ on sama.
**Kaava:** Tason määritelmä on $L = 10\,\text{dB} \cdot \lg \dfrac{I}{I_0}$. Erotuksessa kuulokynnyksen intensiteetti $I_0$ supistuu:
$$\begin{aligned}
L_2 - L_1 &= 10\,\text{dB} \cdot \lg \frac{I_2}{I_1} \\
\frac{I_2}{I_1} &= 10^{\,(L_2 - L_1)/(10\,\text{dB})}
\end{aligned}$$
Sama energia-annos: $I_1 t_1 = I_2 t_2$, josta
$$\begin{aligned}
t_2 &= t_1 \cdot \frac{I_1}{I_2} \\
&= \frac{t_1}{10^{\,(L_2 - L_1)/(10\,\text{dB})}}
\end{aligned}$$
**Muunnokset:** Ei tarvita: eksponentissa desibelit supistuvat, ja aika saadaan tunteina kuten $t_1$.
**Sijoitus:**
Kohta b, kun taso kasvaa $3\,\text{dB}$:
$$\begin{aligned}
\frac{I_2}{I_1} &= 10^{\,3\,\text{dB}/(10\,\text{dB})} \\
&= 10^{\,0{,}3} \\
&\approx 1{,}995
\end{aligned}$$
Kun taso kasvaa $10\,\text{dB}$, suhde on $\dfrac{I_2}{I_1} = 10^{\,1} = 10$.
Kohta c:
$$\begin{aligned}
\frac{I_2}{I_1} &= 10^{\,(94\,\text{dB} - 85\,\text{dB})/(10\,\text{dB})} \\
&= 10^{\,0{,}9} \\
&\approx 7{,}943 \\
t_2 &= \frac{8\,\text{h}}{7{,}943} \\
&\approx 1{,}007\,\text{h}
\end{aligned}$$
**Vastaus:** $t_2 \approx 1{,}0\,\text{h}$. C-kohdan aika annetaan kahden merkitsevän numeron tarkkuudella, koska tasot on annettu kokonaisina desibeleinä.

a) Taso ei ole verrannollinen intensiteettiin $I$, vaan sen logaritmiin: yhtä suuri lisäys tasossa vastaa aina yhtä suurta kerrointa intensiteetissä. Siksi kuuloalueen intensiteetit, jotka kasvavat kuulokynnyksestä kipukynnykseen noin $10^{12}$-kertaisiksi, mahtuvat välille $0$–$120\,\text{dB}$.

b) $3\,\text{dB}$:n lisäys suunnilleen kaksinkertaistaa intensiteetin (kerroin $2{,}0$), ja $10\,\text{dB}$:n lisäys kymmenkertaistaa sen.

c) Kun altistus saavuttaa ylemmän toiminta-arvon $85\,\text{dB}$ tai ylittää sen, kuulonsuojaimia on käytettävä. Jos arvo ylittyy, työnantajan on lisäksi laadittava meluntorjuntaohjelma ja merkittävä alueet, joilla tällaista altistumista voi esiintyä.

Taulukon kolme arvoa ovat kahdeksan tunnin työpäivän altistustasoja, koska melun energia-annos määritetään aina kahdeksan tunnin työpäivälle. Jos taso $94\,\text{dB}$ kestää koko työpäivän, päivän altistustaso on $94\,\text{dB(A)}$ eli $7\,\text{dB}$ raja-arvon $87\,\text{dB(A)}$ yläpuolella. Raja-arvo arvioidaan kuulonsuojaimen sisäpuolelta, joten suojainten olisi silloin vaimennettava korvaan tulevaa tasoa vähintään $7\,\text{dB}$.

Intensiteetti on tasolla $94\,\text{dB}$ noin $7{,}9$-kertainen, joten sama energia-annos kuin kahdeksassa tunnissa tasolla $85\,\text{dB}$ kertyy jo ajassa $t_2 \approx 1{,}0\,\text{h}$. Jos työpäivän muu melu on vähäistä, tunnin altistus tasolle $94\,\text{dB}$ vastaa siis kahdeksan tunnin altistustasoa $85\,\text{dB(A)}$. Se on ylemmän toiminta-arvon suuruinen, joten suojaimet ovat pakolliset, mutta se jää raja-arvon $87\,\text{dB(A)}$ alapuolelle.

d) Väite ei pidä paikkaansa. Logaritmisella asteikolla $3\,\text{dB}$ kaksinkertaistaa korvaan tulevan energian ja puolittaa ajan, jossa sama annos kertyy, ja $9\,\text{dB}$ lyhentää ajan kahdeksasta tunnista yhteen.

Aineiston kolme viitearvoa mahtuvat $7\,\text{dB}$:n sisään, ja silti ne erottavat toisistaan tiedottamisen, suojainten käyttöpakon ja tason, jota ei saa ylittää.

Väite kuulostaa uskottavalta, koska $3\,\text{dB}$:n muutos kuulostaa korvaan pieneltä. Kuulon rasitus riippuu kuitenkin energiasta eikä siitä, miltä ääni kuulostaa.

**Järkevyys:** Luvun nyrkkisääntö antaa saman: $9\,\text{dB}$ on kolme $3\,\text{dB}$:n askelta, joten aika puolittuu kolmesti, $8\,\text{h} : 2^3 = 1\,\text{h}$. Pieni ero tulokseen $1{,}007\,\text{h}$ johtuu siitä, että $3\,\text{dB}$ vastaa kerrointa $1{,}995$ eikä tasan kahta. Mallin rajat: aika $1{,}0\,\text{h}$ on laskennallinen vertailuarvo eikä turvallinen aika, koska ihmisten kuulo kestää melua eri tavoin.

Malli ei myöskään kata iskumelua: aineiston mukaan iskumaisessa melussa yksittäinenkin riittävän kova meluhuippu voi olla kuulolle vaarallinen. Jo $1\,\text{dB}$:n virhe tasossa muuttaa intensiteettiä noin neljänneksen, joten tarkempi tulos ei olisi perusteltu.

## fy5-16-L1-10
**Kysytty:** dynaamisen mikrofonin toimintaperiaate
**Periaate:** Kun kela liikkuu magneetin navan ympärillä, siihen syntyy jännite.
**Mallivastaus:** Ääni liikuttaa kalvoa ja kelaa, ja kelaan syntyy vaihtojännite, joka vaihtelee äänen mukana.

## fy5-16-L2-11
**Kysytty:** kartion liike, kun kelassa kulkee tasavirta
**Periaate:** Magneetti kohdistaa virralliseen kelaan voiman, jonka suunta riippuu virran suunnasta.
**Mallivastaus:** Vahvistimen vaihtovirta vaihtaa voiman suuntaa, ja siksi kartio värähtelee. Pariston virta ei vaihda suuntaa, joten kartio siirtyy kerran sivuun ja pysyy paikallaan. Kytkettäessä voi kuulua vain napsahdus.
