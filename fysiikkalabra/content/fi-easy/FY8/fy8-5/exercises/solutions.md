## fy8-5-L1-01
**Annettu:** kuoren pääkvanttiluku $n = 5$
**Kysytty:** kuorelle mahtuvien elektronien enimmäismäärä $N_\text{max}$
**Periaate:** Kuorella $n$ on $n^2$ orbitaalia, koska sen alikuorilla s, p, d, … on $1$, $3$, $5$, … orbitaalia. Kullakin orbitaalilla voi olla enintään kaksi elektronia, joilla on vastakkainen spin (Paulin kieltosääntö). Enimmäismäärä on siis kaksi kertaa orbitaalien määrä.
**Kaava:** $N_\text{max} = 2n^2$
**Muunnokset:** Ei tarvita, koska kysytään lukumäärää.
**Sijoitus:** $N_\text{max} = 2 \cdot 5^2 = 2 \cdot 25 = 50$
**Vastaus:** $50$ elektronia. Tulos on tarkka kokonaisluku, koska se on laskettu lukumääristä.
**Järkevyys:** Tulos jatkaa taulukon sarjaa $2, 8, 18, 32$. Peräkkäisten kuorten erotukset $6$, $10$ ja $14$ kasvavat neljällä, joten seuraava erotus on $18$ ja $32 + 18 = 50$. Kuorelle $n = 5$ mahtuu siis enemmän elektroneja kuin kuorelle $n = 4$, kuten pitääkin.

## fy8-5-L1-02
**Annettu:** mittauksia $N = 8000$, solmupallon sisäpuolelle osuneita $k = 421$
**Kysytty:** todennäköisyys $P$ havaita $2\text{s}$-elektroni solmupallon sisäpuolella, prosentteina
**Periaate:** Todennäköisyystulkinnan mukaan aallosta voidaan laskea vain todennäköisyyksiä. Kun mittauksia on tehty monessa samassa tilassa olevassa atomissa, todennäköisyys arvioidaan alueeseen osuneiden mittausten osuutena. Arvio on sitä tarkempi, mitä enemmän mittauksia on.
**Kaava:** todennäköisyyden arvio on $P = \dfrac{k}{N}$
**Muunnokset:** Osuus muunnetaan prosenteiksi kertomalla sadalla: $1 = 100\,\%$.
**Sijoitus:** $P = \dfrac{421}{8000} = 0{,}052\,625 = 5{,}2625\,\%$
**Vastaus:** $5{,}26\,\%$. Vastauksessa on kolme merkitsevää numeroa, koska osumien määrässä $421$ on kolme.
**Järkevyys:** Noin joka kahdeskymmenes mittaus osuu solmupallon sisään, sillä $8000 : 20 = 400$. Se on lähellä lukua $421$. Osuus on pieni, koska solmupallon säde on vain noin $0{,}11\,\text{nm}$ ja suurin osa $2\text{s}$-elektronin todennäköisyydestä on sen ulkopuolella.

## fy8-5-L1-03
**Annettu:** mittauksia $N = 3000$, orbitaalin raja $90\,\%$
**Kysytty:** rajan ulkopuolelle osuvien mittausten odotettu määrä $k_\text{ulko}$
**Periaate:** Raja on piirretty niin, että sen sisällä elektroni havaitaan todennäköisyydellä $0{,}90$. Ulkopuolelle osumisen todennäköisyys on siis $1 - 0{,}90 = 0{,}10$. Monessa mittauksessa ulkopuolelle osuvien osuus on likimain tämä todennäköisyys, $P \approx \tfrac{k}{N}$.
**Kaava:** $$\begin{aligned} P_\text{ulko} &= 1 - p \\
k_\text{ulko} &= P_\text{ulko}\,N \\
&= (1 - p)\,N
\end{aligned}
$$
**Muunnokset:** $p = 90\,\% = 0{,}90$
**Sijoitus:** $k_\text{ulko} = (1 - 0{,}90) \cdot 3000 = 0{,}10 \cdot 3000 = 300$
**Vastaus:** noin $300$ mittausta. Luku on odotusarvo (keskimääräinen luku monen sarjan jälkeen), ja todellinen määrä vaihtelee sarjasta toiseen.
**Järkevyys:** Joka kymmenes mittaus osuu rajan ulkopuolelle, ja $3000$:n kymmenesosa on $300$. Jos raja olisi seinä, ulkopuolella ei olisi yhtään osumaa. Orbitaalin raja on kuitenkin vain sovittu todennäköisyysraja.

## fy8-5-L1-04
**Annettu:** elektroni $3\text{p}$-tilassa, joten $n = 3$. Vetyatomin energiatasot ovat $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$.
**Kysytty:** irrottamiseen tarvittava pienin energia $E_\text{i}$ elektronivoltteina
**Periaate:** Elektroni on irti atomista, kun sen energia on vähintään $0$. Vetyatomissa tilan energia riippuu vain pääkvanttiluvusta. Tilan $3\text{p}$ energia on siis kuoren $n = 3$ energia. Tarvittava energia on erotus $0 - E_3$.
**Kaava:** $$\begin{aligned} E_3 + E_\text{i} &= 0 \\
E_\text{i} &= 0 - E_3 \\
E_3 &= -\frac{13{,}6\,\text{eV}}{3^2} \\
E_\text{i} &= \frac{13{,}6\,\text{eV}}{3^2}
\end{aligned}
$$
**Muunnokset:** Ei tarvita, koska energiatasot ja kysytty energia ovat elektronivoltteina.
**Sijoitus:** $E_\text{i} = \dfrac{13{,}6\,\text{eV}}{9} = 1{,}5111\,\text{eV}$
**Vastaus:** $1{,}51\,\text{eV}$. Vastauksessa on kolme merkitsevää numeroa, koska energiassa $13{,}6\,\text{eV}$ on kolme.
**Järkevyys:** Kuorella $n = 3$ elektroni on kauempana ytimestä ja heikommin sidottu kuin perustilassa. Irrottaminen vaatii siksi vain yhdeksäsosan perustilan energiasta $13{,}6\,\text{eV}$. Energia on positiivinen, koska se tuodaan atomiin.

## fy8-5-L1-05
**Annettu:** kuori $n = 5$. Vetyatomin energiatasot ovat $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$.
**Kysytty:** elektronin energia $E_5$ elektronivoltteina
**Periaate:** Vetyatomissa elektronin tilan energia riippuu vain pääkvanttiluvusta. Energiatasot saadaan annetusta kaavasta. Energia on negatiivinen, koska sidottu elektroni tarvitsee energiaa irrotakseen.
**Kaava:** $E_5 = -\dfrac{13{,}6\,\text{eV}}{5^2}$
**Muunnokset:** Ei tarvita, koska energia kysytään elektronivoltteina.
**Sijoitus:** $E_5 = -\dfrac{13{,}6\,\text{eV}}{25} = -0{,}544\,\text{eV}$
**Vastaus:** $-0{,}544\,\text{eV}$. Vastauksessa on kolme merkitsevää numeroa, koska energiassa $13{,}6\,\text{eV}$ on kolme.
**Järkevyys:** Energia on lähellä nollaa, koska kuoren $n = 5$ elektroni on heikosti sidottu. Energia on suurempi kuin $E_4 = -0{,}85\,\text{eV}$, kuten pitääkin, koska energia kasvaa kuoren numeron kasvaessa.

## fy8-5-L2-01
**Annettu:** alkutila $3\text{p}$, joten $n = 3$. Lopputila $1\text{s}$, joten $n = 1$. Lisäksi $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$, $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$ ja $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$.
**Kysytty:** fotonin aallonpituus $\lambda$ nanometreinä
**Periaate:** Energia säilyy. Atomin energia pienenee tilojen energioiden erotuksen verran, ja sama energia lähtee fotonina. Fotonin energia on $hf = \tfrac{hc}{\lambda}$. Vetyatomissa tilan energia riippuu vain pääkvanttiluvusta.
**Kaava:** $$\begin{aligned} E_\text{f} &= hf \\
c &= f\lambda \\
E_\text{f} &= \frac{hc}{\lambda} \\
E_\text{f} &= E_3 - E_1 \\
\frac{hc}{\lambda} &= E_3 - E_1 \\
\lambda &= \frac{hc}{E_3 - E_1}
\end{aligned}
$$
**Muunnokset:** Energiaero elektronivoltteina on $E_3 - E_1 = -\tfrac{13{,}6\,\text{eV}}{9} + 13{,}6\,\text{eV} = 12{,}089\,\text{eV}$. Sijoitetaan $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$: $E_3 - E_1 = 12{,}089 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} = 1{,}9366 \cdot 10^{-18}\,\text{J}$. Lopuksi tarvitaan vielä $1\,\text{nm} = 10^{-9}\,\text{m}$.
**Sijoitus:** Ensin $$
\begin{aligned}
hc &= 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2{,}998 \cdot 10^{8}\,\text{m/s} \\
&= 1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$. Sitten $\lambda = \dfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{1{,}9366 \cdot 10^{-18}\,\text{J}} = 1{,}0257 \cdot 10^{-7}\,\text{m} = 102{,}57\,\text{nm}$
**Vastaus:** $103\,\text{nm}$. Vastauksessa on kolme merkitsevää numeroa, koska energiassa $13{,}6\,\text{eV}$ on kolme.
**Järkevyys:** Fotonin energia on noin $12\,\text{eV}$. Se on enemmän kuin siirtymän $2\text{p} \to 1\text{s}$ energia $10{,}2\,\text{eV}$. Aallonpituuden on siis oltava lyhyempi kuin tämän siirtymän aallonpituus $122\,\text{nm}$. Säteily on ultraviolettia, kuten vedyn kaikki perustilaan päättyvät viivat.

## fy8-5-L2-02
**Annettu:** argonissa on $18$ elektronia. Täyttöjärjestys on $1\text{s}$, $2\text{s}$, $2\text{p}$, $3\text{s}$, $3\text{p}$. Orbitaalille mahtuu enintään kaksi elektronia.
**Kysytty:** uloimman kuoren elektronien määrä $N_\text{ulko}$
**Periaate:** Perustilassa elektronit täyttävät orbitaalit alimmasta energiasta alkaen. Kuorelle $n$ mahtuu enintään $2n^2$ elektronia. Ensin täyttyvät kuoret $n = 1$ ja $n = 2$. Loput elektronit jäävät kuorelle $n = 3$, joka on argonin uloin kuori.
**Kaava:** $$\begin{aligned} N &= N_1 + N_2 + N_\text{ulko} \\
N_n &= 2n^2 \\
N_\text{ulko} &= N - N_1 - N_2 \\
&= N - 2 \cdot 1^2 - 2 \cdot 2^2
\end{aligned}
$$
**Muunnokset:** Ei tarvita, koska kysytään lukumäärää.
**Sijoitus:** $N_\text{ulko} = 18 - 2 - 8 = 8$
**Vastaus:** $8$ elektronia. Tulos on tarkka kokonaisluku.
**Järkevyys:** Kuorella $n = 3$ elektronit ovat alikuorilla $3\text{s}$ ja $3\text{p}$: $2 + 6 = 8$. Molemmat alikuoret ovat siis täynnä. Konfiguraatio $1\text{s}^2\,2\text{s}^2\,2\text{p}^6\,3\text{s}^2\,3\text{p}^6$ sisältää $18$ elektronia. Täysi uloin s- ja p-alikuori sopii siihen, että argon on jalokaasu, joka ei juuri muodosta sidoksia.

## fy8-5-L2-03
**Annettu:** mittauksia $N = 2400$. Rajat ovat $50\,\%$:n raja $0{,}071\,\text{nm}$ ja $90\,\%$:n raja $0{,}14\,\text{nm}$.
**Kysytty:** rajojen väliin osuvien mittausten odotettu määrä $k$
**Periaate:** $50\,\%$:n raja on kokonaan $90\,\%$:n rajan sisällä. Rajojen väliseen kuoreen jää siis todennäköisyys $0{,}90 - 0{,}50 = 0{,}40$. Monessa mittauksessa alueeseen osuvien osuus on likimain alueen todennäköisyys. Rajojen säteitä ei tarvita.
**Kaava:** $$\begin{aligned} P &= p_{90} - p_{50} \\
k &= PN \\
&= (p_{90} - p_{50})\,N
\end{aligned}
$$
**Muunnokset:** $p_{90} = 90\,\% = 0{,}90$ ja $p_{50} = 50\,\% = 0{,}50$
**Sijoitus:** $k = (0{,}90 - 0{,}50) \cdot 2400 = 0{,}40 \cdot 2400 = 960$
**Vastaus:** noin $960$ mittausta. Luku on odotusarvo (keskimääräinen luku monen sarjan jälkeen), ja todellinen määrä vaihtelee sarjasta toiseen.
**Järkevyys:** Puolet eli $1200$ mittausta osuu $50\,\%$:n rajan sisään. $90\,\%$:n rajan sisään osuu $2160$ mittausta. Niiden erotus on $960$. Rajojen välissä on vähemmän osumia kuin sisemmän rajan sisällä, vaikka kuori on tilavuudeltaan suurempi. Syy on se, että pilvi harvenee ulospäin.

## fy8-5-L2-04
**Annettu:** elektroni kuorella $n = 2$. Lisäksi $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$, $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$ ja $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$.
**Kysytty:** suurin aallonpituus $\lambda_\text{max}$, jolla fotoni irrottaa elektronin, nanometreinä
**Periaate:** Fotonin energian on oltava vähintään irrottamiseen tarvittava energia $0 - E_2$. Fotonin energia $\tfrac{hc}{\lambda}$ pienenee, kun aallonpituus kasvaa. Suurin kelpaava aallonpituus vastaa siis juuri tätä energiaa.
**Kaava:** $$\begin{aligned} E_\text{f} &= hf \\
c &= f\lambda \\
E_\text{f} &= \frac{hc}{\lambda} \\
E_\text{f} &= 0 - E_2 \\
\frac{hc}{\lambda_\text{max}} &= -E_2 \\
\lambda_\text{max} &= \frac{hc}{-E_2}
\end{aligned}
$$
**Muunnokset:** $-E_2 = \tfrac{13{,}6\,\text{eV}}{4} = 3{,}40\,\text{eV}$. Sijoitetaan $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$: $-E_2 = 3{,}40 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} = 5{,}4468 \cdot 10^{-19}\,\text{J}$. Lopuksi tarvitaan vielä $1\,\text{nm} = 10^{-9}\,\text{m}$.
**Sijoitus:** Ensin $$
\begin{aligned}
hc &= 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2{,}998 \cdot 10^{8}\,\text{m/s} \\
&= 1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$. Sitten $\lambda_\text{max} = \dfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{5{,}4468 \cdot 10^{-19}\,\text{J}} = 3{,}6470 \cdot 10^{-7}\,\text{m} = 364{,}70\,\text{nm}$
**Vastaus:** $364\,\text{nm}$. Kysytään suurinta aallonpituutta, joka vielä riittää. Siksi $364{,}70\,\text{nm}$ pyöristetään alaspäin. Esimerkiksi $365\,\text{nm}$:n fotonin energia ei enää riittäisi. Vastauksessa on kolme merkitsevää numeroa, koska energiassa $13{,}6\,\text{eV}$ on kolme.
**Järkevyys:** Energia $3{,}4\,\text{eV}$ on hieman yli violetin valon fotonin energian. Aallonpituus on siis ultraviolettia, juuri näkyvän alueen ulkopuolella. Tätä pidempiaaltoinen näkyvä valo ei irrota elektronia kuorelta $n = 2$.

## fy8-5-L3-01
**Annettu:** fotonin aallonpituus $\lambda = 97{,}3\,\text{nm}$. Atomi on perustilassa, $n = 1$. Lisäksi $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$, $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$ ja $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$.
**Kysytty:** orbitaalien määrä sillä kuorella $n$, jolle elektroni siirtyy
**Periaate:** Atomi voi absorboida fotonin vain, jos fotonin energia on täsmälleen kahden tilan energioiden erotus. Fotonin energiasta saadaan ylemmän tilan energia $E_n = E_1 + \tfrac{hc}{\lambda}$. Siitä saadaan kuoren numero $n$. Kuorella $n$ on $n^2$ orbitaalia.
**Kaava:** $$\begin{aligned} E_\text{f} &= hf \\
c &= f\lambda \\
E_\text{f} &= \frac{hc}{\lambda} \\
E_\text{f} &= E_n - E_1 \\
E_n &= E_1 + \frac{hc}{\lambda} \\
E_n &= -\frac{13{,}6\,\text{eV}}{n^2} \\
n &= \sqrt{\frac{13{,}6\,\text{eV}}{-E_n}} \\
N_\text{orb} &= n^2
\end{aligned}
$$
**Muunnokset:** $\lambda = 97{,}3\,\text{nm} = 97{,}3 \cdot 10^{-9}\,\text{m}$. Kun $$
\begin{aligned}
hc &= 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2{,}998 \cdot 10^{8}\,\text{m/s} \\
&= 1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$, fotonin energia on $\tfrac{hc}{\lambda} = \tfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{97{,}3 \cdot 10^{-9}\,\text{m}} = 2{,}0416 \cdot 10^{-18}\,\text{J}$. Elektronivolteiksi energia muunnetaan sijoittamalla $1\,\text{J} = \tfrac{1}{1{,}602 \cdot 10^{-19}}\,\text{eV}$: $\tfrac{2{,}0416 \cdot 10^{-18}}{1{,}602 \cdot 10^{-19}}\,\text{eV} = 12{,}744\,\text{eV}$.
**Sijoitus:** $E_n = -13{,}6\,\text{eV} + 12{,}744\,\text{eV} = -0{,}856\,\text{eV}$ ja $n = \sqrt{\dfrac{13{,}6\,\text{eV}}{0{,}856\,\text{eV}}} = \sqrt{15{,}9} = 3{,}99 \approx 4$. Orbitaaleja on siis $4^2 = 16$.
**Vastaus:** $16$ orbitaalia (kuori $n = 4$: $4\text{s}$, kolme $4\text{p}$, viisi $4\text{d}$ ja seitsemän $4\text{f}$). Luku $n$ on kokonaisluku, joten pyöristys $3{,}99 \to 4$ on luotettava.
**Järkevyys:** Kuoren $n = 4$ energia $-\tfrac{13{,}6\,\text{eV}}{16} = -0{,}85\,\text{eV}$ on sama kuin laskettu $-0{,}856\,\text{eV}$ aallonpituuden kolmen numeron tarkkuudella. Kuorien $n = 3$ ($-1{,}51\,\text{eV}$) ja $n = 5$ ($-0{,}54\,\text{eV}$) energiat ovat selvästi kauempana. Muu kuori ei siis sovi.

## fy8-5-L3-02
**Annettu:** täyttöjärjestys on $1\text{s}$, $2\text{s}$, $2\text{p}$, $3\text{s}$, $3\text{p}$. Orbitaalille mahtuu enintään kaksi elektronia. Alikuori $3\text{p}$ on puoliksi täynnä.
**Kysytty:** atomin elektronien määrä $N$
**Periaate:** Perustilassa elektronit täyttävät orbitaalit alimmasta energiasta alkaen. Alikuorelle $3\text{p}$ tulee elektroneja vasta, kun $1\text{s}$, $2\text{s}$, $2\text{p}$ ja $3\text{s}$ ovat täynnä. Alikuorella s on yksi orbitaali ja alikuorella p kolme, joten niille mahtuu $2$ ja $6$ elektronia. Puoliksi täyteen alikuoreen $3\text{p}$ kuuluu puolet sen enimmäismäärästä.
**Kaava:** $$\begin{aligned} N &= N_\text{1s} + N_\text{2s} + N_\text{2p} + N_\text{3s} \\
&+ \dfrac{N_\text{3p,max}}{2}
\end{aligned}$$
**Muunnokset:** Ei tarvita, koska kysytään lukumäärää.
**Sijoitus:** $N = 2 + 2 + 6 + 2 + \dfrac{6}{2} = 2 + 2 + 6 + 2 + 3 = 15$
**Vastaus:** $15$ elektronia (alkuaine on fosfori, konfiguraatio $1\text{s}^2\,2\text{s}^2\,2\text{p}^6\,3\text{s}^2\,3\text{p}^3$). Tulos on tarkka kokonaisluku.
**Järkevyys:** Täysiin kuoriin $n = 1$ ja $n = 2$ mahtuu $2 + 8 = 10$ elektronia. Kuorella $n = 3$ on $2 + 3 = 5$ elektronia. Yhteensä niitä on $15$. Jaksollisessa järjestelmässä järjestysluku $15$ on fosfori. Se on kolmannen jakson keskellä, kuten puolillaan oleva alikuori $3\text{p}$ antaa odottaa.

## fy8-5-L3-03
**Annettu:** mittauksia $N = 5000$, orbitaalin raja $90\,\%$. Solmupallon sisäpuolelle osuu $5{,}3\,\%$ mittauksista, ja tämä sisäosa kuuluu käytännössä kokonaan orbitaalin alueeseen.
**Kysytty:** orbitaalin alueeseen solmupallon ulkopuolelle osuvien mittausten odotettu määrä $k$
**Periaate:** Orbitaalin alueen todennäköisyys $0{,}90$ jakautuu kahteen osaan: solmupallon sisäosaan ja solmupallon ulkopuoliseen kuoreen. Sisäosa kuuluu alueeseen kokonaan, joten ulko-osan todennäköisyys on erotus $0{,}90 - 0{,}053$. Monessa mittauksessa alueeseen osuvien osuus on likimain alueen todennäköisyys.
**Kaava:** $$\begin{aligned} P &= p - p_\text{sisä} \\
k &= PN \\
&= (p - p_\text{sisä})\,N
\end{aligned}
$$
**Muunnokset:** $p = 90\,\% = 0{,}90$ ja $p_\text{sisä} = 5{,}3\,\% = 0{,}053$
**Sijoitus:** $k = (0{,}90 - 0{,}053) \cdot 5000 = 0{,}847 \cdot 5000 = 4235$
**Vastaus:** noin $4240$ mittausta. Luku on odotusarvo, jonka todellinen sarja toteuttaa vain likimain. Sisäosan osuus $5{,}3\,\%$ rajaa tarkkuuden noin kahteen tai kolmeen merkitsevään numeroon.
**Järkevyys:** Alueeseen osuu kaikkiaan noin $0{,}90 \cdot 5000 = 4500$ mittausta. Solmupallon sisään niistä osuu noin $0{,}053 \cdot 5000 = 265$. Erotus $4235$ on selvästi suurin osa. Tämä sopii siihen, että $2\text{s}$-elektronin yleisin etäisyys on solmupallon ulkopuolella.

## fy8-5-L1-06
**Kysytty:** mikä on aaltomallin orbitaalin tärkein ero Bohrin mallin rataan.
**Periaate:** Aaltomallissa elektronin tilaa kuvaa seisova aalto, joka levittäytyy ytimen ympärille. Aalto kertoo, kuinka todennäköisesti elektroni havaitaan kussakin kohdassa. Orbitaali piirretään alueena, jonka sisällä elektroni havaitaan valitulla todennäköisyydellä, yleensä $90\,\%$.
**Mallivastaus:** Orbitaali ei ole rata vaan alue, jonka sisällä elektroni havaitaan valitulla todennäköisyydellä. Elektronille ei voi piirtää reittiä. Bohrin mallissa elektronilla on tarkka rata. Aaltomallissa mittaus antaa aina yhden pisteen. Orbitaali kuvaa vasta monen mittauksen jakaumaa. Väite, että orbitaali olisi epätarkka rata, on väärä, koska rataa ei ole lainkaan.

Pallopinta ei kelpaa, koska mittaustulokset hajaantuvat eri etäisyyksille. Pilvi ei myöskään tarkoita, että elektroni olisi levinnyt osiin. Jokaisessa mittauksessa havaitaan kokonainen elektroni yhdessä kohdassa.

## fy8-5-L1-07
**Kysytty:** mitä $5000$ mittauksen pistepilvi kuvaa.
**Periaate:** Todennäköisyystulkinnan mukaan aalto ei kerro hiukkasen paikkaa. Aalto kertoo, kuinka todennäköisesti hiukkanen havaitaan kussakin kohdassa. Yksi mittaus antaa yhden satunnaisen tuloksen. Jakauma näkyy vasta monesta mittauksesta.
**Mallivastaus:** Pilvi kuvaa mittaustulosten jakaumaa. Pisteitä on eniten siellä, missä elektroni havaitaan todennäköisimmin. Siksi pilvi on tiheimmillään ytimen lähellä. Jokainen piste on oma mittaustulos, joka ei riipu muista. Pisteet eivät siis ole elektronin reitti. Mittalaitteen kohina ei kelpaa selitykseksi, koska jokainen piste on yhtä pätevä mittaustulos. Pilvi syntyy vasta, kun tulokset kertyvät.

Elektroni ei myöskään hajoa osiin. Jokaisessa mittauksessa havaitaan kokonainen elektroni.

## fy8-5-L1-08
**Annettu:** alikuori $4\text{f}$. F-alikuorella on seitsemän orbitaalia. Orbitaalilla on enintään kaksi elektronia.
**Kysytty:** alikuoren $4\text{f}$ elektronien enimmäismäärä $N_\text{max}$
**Periaate:** Alikuoren orbitaalien määrä riippuu aallon muodosta. F-alikuorella orbitaaleja on seitsemän. Elektronilla on spin, jolla on vain kaksi arvoa. Siksi kullekin orbitaalille mahtuu enintään kaksi elektronia, joilla on vastakkainen spin (Paulin kieltosääntö). Enimmäismäärä on kaksi kertaa orbitaalien määrä.
**Kaava:** $N_\text{max} = 2 \cdot N_\text{orbitaalit}$
**Muunnokset:** Ei tarvita, koska kysytään lukumäärää.
**Sijoitus:** $N_\text{max} = 2 \cdot 7 = 14$
**Vastaus:** $14$ elektronia. Tulos on tarkka kokonaisluku, koska se on laskettu lukumääristä.
**Järkevyys:** Samalla säännöllä s-alikuorelle mahtuu $2 \cdot 1 = 2$, p-alikuorelle $2 \cdot 3 = 6$ ja d-alikuorelle $2 \cdot 5 = 10$ elektronia. Kuoren $n = 4$ alikuorille s, p, d ja f mahtuu yhteensä $2 + 6 + 10 + 14 = 32$ elektronia. Tämä on yhtä suuri kuin $2n^2 = 2 \cdot 4^2 = 32$.

## fy8-5-L1-09
**Kysytty:** tilojen A–E järjestys elektronin energian $E_n$ mukaan pienimmästä suurimpaan.
**Periaate:** Vetyatomissa tilan energia riippuu vain pääkvanttiluvusta $n$. Se on tilan nimen numero. Kirjain kertoo aallon muodon, mutta se ei muuta vetyatomin tilan energiaa. Energiat ovat negatiivisia. Siksi pienin energia on tilalla, jonka energian itseisarvo on suurin.
**Mallivastaus:** Lasketaan energiat:

$E_1 = -\tfrac{13{,}6\,\text{eV}}{1^2} = -13{,}6\,\text{eV}$ (tila B)

$E_2 = -\tfrac{13{,}6\,\text{eV}}{2^2} = -3{,}40\,\text{eV}$ (tila D)

$E_3 = -\tfrac{13{,}6\,\text{eV}}{3^2} = -1{,}51\,\text{eV}$ (tila A)

$E_4 = -\tfrac{13{,}6\,\text{eV}}{4^2} = -0{,}850\,\text{eV}$ (tila C)

$E_5 = -\tfrac{13{,}6\,\text{eV}}{5^2} = -0{,}544\,\text{eV}$ (tila E)

Pienimmästä suurimpaan energian mukaan järjestys on B, D, A, C, E.

Kirjaimen perusteella tiloja ei voi järjestää. Tila $3\text{d}$ on alempana kuin tila $4\text{s}$, koska sen pääkvanttiluku on pienempi. Samoin tila $5\text{p}$ on ylempänä kuin tila $4\text{s}$, koska sen pääkvanttiluku on suurempi. Jos tilat järjestää energian itseisarvon mukaan, järjestys menee väärin päin. Tila $1\text{s}$ on sidotuin eli sitä on vaikeinta irrottaa ytimestä, ja sen energia on pienin.

## fy8-5-L2-05
**Annettu:** mittauksia $N = 400$. Luokan leveys on $0{,}05\,\text{nm}$. Luokkien lukumäärät $k$ ovat $118$, $171$, $79$, $23$, $7$ ja $2$. Rajan $90\,\%$ säde on $0{,}14\,\text{nm}$.
**Kysytty:** a) yleisin luokka, b) alle $0{,}10\,\text{nm}$:n etäisyydelle osuvien mittausten osuus $P$ prosentteina, c) sopiiko aineisto $90\,\%$:n rajaan
**Periaate:** Todennäköisyys arvioidaan alueeseen osuneiden mittausten osuutena kaikista mittauksista, $P \approx \tfrac{k}{N}$. Alle $0{,}10\,\text{nm}$:n etäisyyteen kuuluvat kaksi ensimmäistä luokkaa. $90\,\%$:n raja on etäisyys, jonka sisään osuu $90\,\%$ mittauksista.
**Kuvaajan lukeminen:** Taulukosta luetaan lukumäärät luokittain. Luokissa $0{,}00$–$0{,}05\,\text{nm}$ ja $0{,}05$–$0{,}10\,\text{nm}$ on $118$ ja $171$ mittausta. Luokka $0{,}05$–$0{,}10\,\text{nm}$ on yleisin, koska siinä on suurin lukumäärä $171$.
**Kaava:** $P = \dfrac{k}{N}$, missä $k$ on alueeseen osuneiden mittausten summa
**Muunnokset:** Osuus muunnetaan prosenteiksi kertomalla sadalla: $1 = 100\,\%$.
**Sijoitus:** Kahden ensimmäisen luokan mittausten summa on $k = 118 + 171 = 289$, joten $P = \dfrac{289}{400} = 0{,}7225 = 72{,}25\,\%$. Kohdassa c) lasketaan samoin kolmen ensimmäisen luokan summa $289 + 79 = 368$. Osuus on $\dfrac{368}{400} = 0{,}920 = 92{,}0\,\%$.
**Vastaus:** Vastauslaatikkoon $72{,}3\,\%$.

a) Yleisin luokka on $0{,}05$–$0{,}10\,\text{nm}$.

b) $72{,}3\,\%$. Vastauksessa on kolme merkitsevää numeroa, kuten lukumäärissä.

c) Alle $0{,}10\,\text{nm}$:n etäisyydelle osuu $72{,}3\,\%$ mittauksista. Alle $0{,}15\,\text{nm}$:n etäisyydelle osuu $92{,}0\,\%$. Raja $90\,\%$ on siis näiden välissä. Lineaarisella interpoloinnilla (suoran viivan avulla arvioiden) raja on noin $$
\begin{aligned}
&0{,}10\,\text{nm} \\
&+ \tfrac{90{,}0 - 72{,}3}{92{,}0 - 72{,}3} \cdot 0{,}05\,\text{nm} \\
&= 0{,}145\,\text{nm}
\end{aligned}
$$. Tämä on lähellä arvoa $0{,}14\,\text{nm}$. Aineisto sopii siis rajaan. Rajan ulkopuolellakin on osumia. Etäisyydellä yli $0{,}15\,\text{nm}$ on $23 + 7 + 2 = 32$ mittausta, eli $8{,}0\,\%$.
**Järkevyys:** Yleisin luokka $0{,}05$–$0{,}10\,\text{nm}$ sisältää Bohrin säteen $0{,}053\,\text{nm}$. Ydintä lähinnä oleva luokka on toiseksi yleisin. Lukumäärät pienenevät nopeasti ulospäin. Yhteensä $$
\begin{aligned}
&118 + 171 + 79 + 23 + 7 + 2 \\
&= 400
\end{aligned}
$$, kuten pitää.

## fy8-5-L2-06
**Annettu:** kielen pituus $L = 0{,}80\,\text{m}$. Aallon nopeus $v = 64\,\text{m/s}$. Kielen päät on kiinnitetty.
**Kysytty:** a) aallonpituus $\lambda$ kussakin tilassa, b) taajuus $f$ kussakin tilassa, c) selitys solmujen ja taajuuden yhteydestä
**Periaate:** Kielen päät pysyvät paikallaan, joten päät ovat solmuja. Kieleen mahtuu kokonainen määrä kupuja. Kupu on kohta, jossa kieli liikkuu eniten. Kun kupuja on $m$, kunkin kuvun pituus on puoli aallonpituutta, joten $L = m \cdot \tfrac{\lambda}{2}$. Aallolle pätee $v = f\lambda$.
**Kuvaajan lukeminen:** Kuvassa ylimmässä tilassa on yksi kupu eikä solmua päiden välissä. Keskimmäisessä on kaksi kupua ja yksi solmu. Alimmassa on kolme kupua ja kaksi solmua. Kupuja on siis aina yksi enemmän kuin solmuja: $m = 1, 2, 3$. Kuvan aallonpituuksia ei voi lukea, joten ne lasketaan kielen pituudesta.
**Kaava:** $$\begin{aligned} L &= m\,\frac{\lambda}{2} \\
\lambda &= \frac{2L}{m} \\
v &= f\lambda \\
f &= \frac{v}{\lambda}
\end{aligned}
$$
**Muunnokset:** Ei tarvita, koska pituus on metreinä ja nopeus yksikössä $\text{m/s}$.
**Sijoitus:** a) Tilassa $m = 1$ aallonpituus on $\lambda = \dfrac{2 \cdot 0{,}80\,\text{m}}{1} = 1{,}6\,\text{m}$. Tilassa $m = 2$ se on $\lambda = \dfrac{2 \cdot 0{,}80\,\text{m}}{2} = 0{,}80\,\text{m}$. Tilassa $m = 3$ se on $\lambda = \dfrac{2 \cdot 0{,}80\,\text{m}}{3} = 0{,}53\,\text{m}$. b) Tilassa $m = 1$ taajuus on $f_1 = \dfrac{64\,\text{m/s}}{1{,}6\,\text{m}} = 40\,\text{Hz}$. Tilassa $m = 2$ se on $f_2 = \dfrac{64\,\text{m/s}}{0{,}80\,\text{m}} = 80\,\text{Hz}$. Tilassa $m = 3$ (kaksi solmua) se on $f_3 = \dfrac{64\,\text{m/s}}{0{,}5333\,\text{m}} = 120\,\text{Hz}$.
**Vastaus:** kahden solmun tilan taajuus on $120\,\text{Hz}$. Vastauksessa on kaksi merkitsevää numeroa, kuten nopeudessa $64\,\text{m/s}$.

a) Aallonpituudet ovat $1{,}6\,\text{m}$, $0{,}80\,\text{m}$ ja $0{,}53\,\text{m}$.

b) Taajuudet ovat $40\,\text{Hz}$, $80\,\text{Hz}$ ja $120\,\text{Hz}$.

c) Kun solmuja on enemmän, kieleen mahtuu enemmän kupuja. Silloin aallonpituus lyhenee ja taajuus kasvaa. Aallonpituudet $1{,}6\,\text{m}$, $0{,}80\,\text{m}$ ja $0{,}53\,\text{m}$ antavat taajuudet $40\,\text{Hz}$, $80\,\text{Hz}$ ja $120\,\text{Hz}$. Atomin elektronin tilaa kuvaa myös seisova aalto. Siksi vain tietyt aallon muodot ovat mahdollisia ja energia on kvantittunut (energia voi saada vain tiettyjä arvoja).

Vetyatomissa mitä enemmän solmuja, sitä suurempi energia. Kielellä mitä enemmän solmuja, sitä suurempi taajuus.

**Järkevyys:** Tilassa $m = 2$ aallonpituus $0{,}80\,\text{m}$ on yhtä suuri kuin kielen pituus. Sen taajuus $\dfrac{64\,\text{m/s}}{0{,}80\,\text{m}} = 80\,\text{Hz}$ on lukujen $40\,\text{Hz}$ ja $120\,\text{Hz}$ välissä. Taajuudet $40\,\text{Hz}$, $80\,\text{Hz}$ ja $120\,\text{Hz}$ ovat peräkkäisiä perustaajuuden $40\,\text{Hz}$ monikertoja, kuten kupujen lukumäärän mukaan pitääkin.

## fy8-5-L2-07
**Kysytty:** mikä opiskelijan päättelyssä on virheellistä.
**Periaate:** Orbitaalin raja on sovittu todennäköisyysraja eikä seinä. Rajan $90\,\%$ sisään osuu keskimäärin $90\,\%$ mittauksista. Ulkopuolelle osuu siis $1 - 0{,}90 = 0{,}10$ eli joka kymmenes mittaus. Monessa mittauksessa osuus on likimain tämä todennäköisyys, $P \approx \tfrac{k}{N}$.
**Mallivastaus:** Raja on sovittu todennäköisyysraja. Sen sisään osuu noin yhdeksän kymmenesosaa mittauksista, ja loput osuvat ulkopuolelle. Ulkopuolelle odotetaan $0{,}10 \cdot 2000 = 200$ osumaa. Havaittu luku $205$ sopii tähän: $\tfrac{205}{2000} = 10{,}25\,\%$. Simulaatio toimii siis oikein. Osumat rajan ulkopuolella kuuluvat aaltomallin todennäköisyysjakaumaan. Ne eivät johdu elektronin nopeasta kiitämisestä eivätkä mittausvirheestä. Jokainen mittaus antaa yhden pisteen. Tarkempikin mittaus löytäisi elektronin joka kymmenennellä kerralla rajan ulkopuolelta.

## fy8-5-L3-04
**Annettu:** aallonpituudet $\lambda$ ovat $657{,}1\,\text{nm}$, $485{,}4\,\text{nm}$, $433{,}5\,\text{nm}$ ja $410{,}6\,\text{nm}$. Loppukuori on $n = 2$. Energiatasot ovat $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$. Lisäksi $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$ ja $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$.
**Kysytty:** a) fotonien energiat $E_\text{f}$, b) alkukuorten numerot $n$, c) kuvaajan suoran kulmakerroin, d) kuorelta $n = 7$ lähtevän viivan aallonpituus
**Periaate:** Atomin energia pienenee tilojen energioiden erotuksen verran. Sama energia lähtee fotonina: $E_\text{f} = \tfrac{hc}{\lambda} = E_n - E_2$. Kun energiatasokaava sijoitetaan tähän, saadaan $E_\text{f} = 13{,}6\,\text{eV} \cdot \left(\tfrac{1}{4} - \tfrac{1}{n^2}\right)$. Jos pisteet piirretään tämän yhtälön mukaan, ne asettuvat suoralle. Suoran kulmakerroin on energiatasokaavan vakio.
**Kuvaajan lukeminen:** Vaaka-akselin arvot ovat $\tfrac{1}{4} - \tfrac{1}{n^2} = 0{,}139$, $0{,}188$, $0{,}210$ ja $0{,}222$ kuorille $n = 3, 4, 5, 6$. Pystyakselin arvot ovat kohdan a) energiat. Pisteet asettuvat likimain suoralle, joka kulkee origon kautta. Mittauspisteet vaihtelevat hieman suoran ympärillä. Tarkistuksena lasketaan kulmakerroin ensimmäisen ja viimeisen pisteen $(0{,}1389;\ 1{,}887\,\text{eV})$ ja $(0{,}2222;\ 3{,}020\,\text{eV})$ kautta: $\dfrac{3{,}020\,\text{eV} - 1{,}887\,\text{eV}}{0{,}2222 - 0{,}1389} = 13{,}6\,\text{eV}$.

Kaikkiin pisteisiin sovitettu suora antaa kulmakertoimen $13{,}62\,\text{eV}$ ja vakiotermin $-0{,}003\,\text{eV}$. Vastauksena käytetään tätä kulmakerrointa.

**Kaava:** $$\begin{aligned} E_\text{f} &= hf \\
c &= f\lambda \\
E_\text{f} &= \frac{hc}{\lambda} \\
E_n &= -\frac{13{,}6\,\text{eV}}{n^2} \\
E_2 &= -\frac{13{,}6\,\text{eV}}{2^2} \\
E_\text{f} &= E_n - E_2 \\
&= 13{,}6\,\text{eV} \cdot \left(\frac{1}{4} - \frac{1}{n^2}\right) \\
\frac{1}{n^2} &= \frac{1}{4} - \frac{E_\text{f}}{13{,}6\,\text{eV}} \\
k &= \frac{\Delta E_\text{f}}{\Delta\left(\frac{1}{4} - \frac{1}{n^2}\right)}
\end{aligned}
$$

**Muunnokset:** Aallonpituus $657{,}1\,\text{nm} = 657{,}1 \cdot 10^{-9}\,\text{m}$, ja samoin muut. Tulo $$
\begin{aligned}
hc &= 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2{,}998 \cdot 10^{8}\,\text{m/s} \\
&= 1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$. Joulet muunnetaan elektronivolteiksi jakamalla luvulla $1{,}602 \cdot 10^{-19}$.

**Sijoitus:** a) Ensimmäiselle viivalle $E_\text{f} = \dfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{657{,}1 \cdot 10^{-9}\,\text{m}} = 3{,}0231 \cdot 10^{-19}\,\text{J} = 1{,}887\,\text{eV}$. Muille viivoille saadaan samoin $2{,}555\,\text{eV}$, $2{,}860\,\text{eV}$ ja $3{,}020\,\text{eV}$.

b) Ensimmäiselle viivalle $\dfrac{1}{n^2} = \dfrac{1}{4} - \dfrac{1{,}887\,\text{eV}}{13{,}6\,\text{eV}} = 0{,}2500 - 0{,}1388 = 0{,}1112$, joten $n = \sqrt{\dfrac{1}{0{,}1112}} = 3{,}00$. Muille viivoille saadaan samoin $n = 4{,}01$, $5{,}02$ ja $5{,}98$.

d) Kuorelta $n = 7$ lähtevän fotonin energia on $13{,}6\,\text{eV} \cdot \left(\tfrac{1}{4} - \tfrac{1}{49}\right) = 3{,}122\,\text{eV} = 5{,}002 \cdot 10^{-19}\,\text{J}$. Aallonpituus on $\lambda = \dfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{5{,}002 \cdot 10^{-19}\,\text{J}} = 3{,}971 \cdot 10^{-7}\,\text{m} = 397{,}1\,\text{nm}$.

**Vastaus:** a) $1{,}887\,\text{eV}$, $2{,}555\,\text{eV}$, $2{,}860\,\text{eV}$ ja $3{,}020\,\text{eV}$.

b) Alkukuoret ovat $n = 3, 4, 5$ ja $6$. Luku $n$ on kuoren numero, joten sen on oltava kokonaisluku. Lasketut arvot $3{,}00$, $4{,}01$, $5{,}02$ ja $5{,}98$ poikkeavat kokonaisluvuista vain mittausepävarmuuden verran.

c) Kulmakerroin on $13{,}6\,\text{eV}$. Se on energiatasokaavan vakio eli vetyatomin perustilan energian itseisarvo.

d) Aallonpituus on noin $397\,\text{nm}$.

**Järkevyys:** Kulmakerroin $13{,}6\,\text{eV}$ on sama kuin energiatasokaavan vakio. Suora kulkee origon kautta, kuten yhtälö $E_\text{f} = 13{,}6\,\text{eV} \cdot \left(\tfrac{1}{4} - \tfrac{1}{n^2}\right)$ vaatii. Ennustettu aallonpituus $397\,\text{nm}$ on lyhyempi kuin neljännen viivan $410{,}6\,\text{nm}$. Viivat tihenevät kohti rajaa, jossa $n \to \infty$. Silloin $E_\text{f} = \tfrac{13{,}6\,\text{eV}}{4} = 3{,}40\,\text{eV}$ ja $\lambda = 364\,\text{nm}$. Raja $364{,}70\,\text{nm}$ on pyöristetty alaspäin. Sama luku on kuorelta $n = 2$ irrottavan fotonin suurin aallonpituus. Viivat ovat erillisiä, koska elektronin sallitut tilat ovat seisovia aaltoja ja energia on kvantittunut.

## fy8-5-L3-05
**Annettu:** $Z = 11$. Ionisaatioenergiat $E_\text{i}$ (NIST Atomic Spectra Database): Li $5{,}39\,\text{eV}$ ($n = 2$), Na $5{,}14\,\text{eV}$ ($n = 3$), K $4{,}34\,\text{eV}$ ($n = 4$). Siirtymän $3\text{s} \to 3\text{p}$ energia on $\Delta E = 2{,}10\,\text{eV}$. Lisäksi $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$ ja $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$.
**Kysytty:** a) natriumin elektronikonfiguraatio, b) ionisaatioenergian pieneneminen, c) viritysfotonin aallonpituus $\lambda$, d) ionisoivan fotonin pisin aallonpituus $\lambda_\text{max}$
**Periaate:** Perustilassa elektronit täyttävät orbitaalit alimmasta energiasta alkaen. Kullekin orbitaalille mahtuu enintään kaksi elektronia. Kun atomi absorboi fotonin, atomin energia muuttuu fotonin energian verran. Fotonin energia on siis tilojen energioiden erotus, $\tfrac{hc}{\lambda} = \Delta E$. Elektronin irrottamiseen tarvitaan vähintään ionisaatioenergia. Pisin kelpaava aallonpituus vastaa siis energiaa $E_\text{i}$.
**Kaava:** $$\begin{aligned} E_\text{f} &= hf \\
c &= f\lambda \\
E_\text{f} &= \frac{hc}{\lambda} \\
E_\text{f} &= \Delta E \\
\lambda &= \frac{hc}{\Delta E} \\
\frac{hc}{\lambda_\text{max}} &= E_\text{i} \\
\lambda_\text{max} &= \frac{hc}{E_\text{i}}
\end{aligned}
$$
**Muunnokset:** $\Delta E = 2{,}10\,\text{eV} = 2{,}10 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} = 3{,}3642 \cdot 10^{-19}\,\text{J}$ ja $E_\text{i} = 5{,}14\,\text{eV} = 5{,}14 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} = 8{,}2343 \cdot 10^{-19}\,\text{J}$. Lopuksi $1\,\text{nm} = 10^{-9}\,\text{m}$.
**Sijoitus:** Ensin $$
\begin{aligned}
hc &= 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2{,}998 \cdot 10^{8}\,\text{m/s} \\
&= 1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$. Kohdassa c) $\lambda = \dfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{3{,}3642 \cdot 10^{-19}\,\text{J}} = 5{,}905 \cdot 10^{-7}\,\text{m} = 590{,}5\,\text{nm}$. Kohdassa d) $\lambda_\text{max} = \dfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{8{,}2343 \cdot 10^{-19}\,\text{J}} = 2{,}412 \cdot 10^{-7}\,\text{m} = 241{,}2\,\text{nm}$.
**Vastaus:** a) Atomissa on $11$ elektronia. Konfiguraatio on $1\text{s}^2\,2\text{s}^2\,2\text{p}^6\,3\text{s}^1$. Kuoret $n = 1$ ja $n = 2$ täyttyvät ($2 + 8 = 10$ elektronia). Yhdestoista elektroni menee seuraavaksi alimpaan orbitaaliin $3\text{s}$. Uloimmalla kuorella on siis vain yksi elektroni.

b) Valenssielektroni on litiumissa kuorella $n = 2$, natriumissa kuorella $n = 3$ ja kaliumissa kuorella $n = 4$. Mitä ylempi kuori on, sitä kauempana ytimestä elektroni on. Elektronin ja ytimen välissä on yhä useampi täysi kuori, ja sen elektronit hylkivät valenssielektronia. Ytimen varaus kasvaa lukujen $3$, $11$ ja $19$ mukaan.

Ionisaatioenergia silti pienenee arvoista $5{,}39\,\text{eV}$ ja $5{,}14\,\text{eV}$ arvoon $4{,}34\,\text{eV}$. Kuoren kasvun vaikutus on siis suurempi kuin ytimen varauksen. Vetyatomin kaava $\tfrac{13{,}6\,\text{eV}}{n^2}$ antaisi samalla tavalla pienenevät arvot $3{,}40\,\text{eV}$, $1{,}51\,\text{eV}$ ja $0{,}85\,\text{eV}$. Alkalimetalleilla arvot ovat suurempia, koska sisäkuorten elektronit eivät peitä ytimen varausta kokonaan. Valenssielektroniin vaikuttaa siis suurempi varaus kuin vedyssä.

c) Fotonin aallonpituus on $590\,\text{nm}$. Vastauksessa on kolme merkitsevää numeroa, kuten luvussa $2{,}10\,\text{eV}$.

d) Ionisaatioon kelpaa fotoni, jonka aallonpituus on enintään $241\,\text{nm}$. Fotonin energia $2{,}10\,\text{eV}$ on pienempi kuin $E_\text{i} = 5{,}14\,\text{eV}$. Kohdan c) fotoni ei siis riitä irrottamaan elektronia. Se vain siirtää elektronin tilalle $3\text{p}$.

**Järkevyys:** Aallonpituus $590\,\text{nm}$ on näkyvän valon alueella, keltaisen valon kohdalla. Natriumlamppu hohtaa keltaisena. Energiat sopivat yhteen: ionisoiva fotoni tarvitsee energian $5{,}14\,\text{eV}$. Se on $\tfrac{5{,}14}{2{,}10} = 2{,}45$ kertaa viritysfotonin energia. Aallonpituus on vastaavasti $\tfrac{590{,}5\,\text{nm}}{241{,}2\,\text{nm}} = 2{,}45$ kertaa niin pitkä. Ionisaatioraja $241\,\text{nm}$ on ultraviolettia, kuten pitääkin.

## fy8-5-L2-08
**Annettu:** kuvassa orbitaalit $1\text{s}$, $2\text{s}$ ja $2\text{p}$; kuvan $2\text{p}$-orbitaali on yksi kolmesta $2\text{p}$-orbitaalista; orbitaalilla enintään $2$ elektronia
**Kysytty:** a) orbitaalien solmut, b) miksi elektronia ei havaita solmussa, c) alikuorten $1\text{s}$, $2\text{s}$ ja $2\text{p}$ elektronien enimmäismäärä $N_\text{max}$
**Periaate:** Orbitaali kertoo, millä todennäköisyydellä elektroni havaitaan eri kohdissa. Solmussa aalto on nolla, joten siellä elektronia ei havaita koskaan. Alikuoren elektronien enimmäismäärä on orbitaalien lukumäärä kertaa kaksi, koska orbitaalilla on enintään kaksi elektronia (Paulin kieltosääntö).
**Kuvaajan lukeminen:** Kuvassa $1\text{s}$ on pallo, jossa ei ole solmua. Orbitaalissa $2\text{s}$ on pallon sisällä solmupallo. Orbitaalissa $2\text{p}$ on kaksi lohkoa ja niiden välissä ytimen kautta kulkeva solmutaso. Kuva näyttää $2\text{p}$-alikuoresta vain yhden orbitaalin, mutta tehtävän mukaan $2\text{p}$-orbitaaleja on $3$. Orbitaaleja on siis $1$ ($1\text{s}$), $1$ ($2\text{s}$) ja $3$ ($2\text{p}$).
**Kaava:** $N_\text{max} = 2 N_\text{orb}$, missä $N_\text{orb}$ on orbitaalien lukumäärä, alikuorille $1\text{s}$, $2\text{s}$ ja $2\text{p}$ yhteensä
**Muunnokset:** Ei tarvita, koska kysytään lukumäärää.
**Sijoitus:** Orbitaaleja on yhteensä $1 + 1 + 3 = 5$.
Elektroneja mahtuu enintään $N_\text{max} = 2 \cdot 5 = 10$.
**Vastaus:** $10$ elektronia. Tulos on tarkka kokonaisluku.

a) Orbitaalissa $1\text{s}$ ei ole solmua, orbitaalissa $2\text{s}$ on solmupallo ja orbitaalissa $2\text{p}$ on solmutaso.

b) Solmussa aalto on nolla, joten todennäköisyys havaita elektroni on siellä nolla. Solmun kummallakin puolella aalto poikkeaa nollasta, joten elektroni voi olla kummallakin puolella, vaikka se ei koskaan osu solmuun. Tämä ei tarkoita, että elektroni kulkisi solmun läpi radalla: aalto on tila, jolla ei ole rataa.
**Järkevyys:** Tulos $10$ on sama kuin kuoren $n = 2$ enimmäismäärä $2 \cdot 2^2 = 8$ lisättynä kuoren $n = 1$ määrällä $2 \cdot 1^2 = 2$, eli $8 + 2 = 10$. Neonin $10$ elektronia täyttävät juuri nämä alikuoret $1\text{s}^2\,2\text{s}^2\,2\text{p}^6$.

## fy8-5-L2-09
**Annettu:** kuvan energiat $E_4 = -0{,}850\,\text{eV}$ ($4\text{s}$) ja $E_2 = -3{,}40\,\text{eV}$ ($2\text{p}$); $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2{,}998 \cdot 10^{8}\,\text{m/s}$, $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$
**Kysytty:** a) fotonin energia $E_\text{f}$ eV, b) aallonpituus $\lambda$, c) kuoren $n = 4$ orbitaalien lukumäärä ja perustelu aallonpituuden samuudelle
**Periaate:** Energia säilyy: atomin energia pienenee tilojen energioiden erotuksen verran, ja sama energia lähtee fotonina, jonka energia on $E_\text{f} = \tfrac{hc}{\lambda}$. Vetyatomissa tilan energia riippuu vain pääkvanttiluvusta.
**Kuvaajan lukeminen:** Kuvassa $4\text{s}$-orbitaalin laatikko on energia-akselin kohdalla $-0{,}850\,\text{eV}$ ja $2\text{p}$-orbitaalien laatikot kohdalla $-3{,}40\,\text{eV}$. Nuoli alkaa ylemmältä tasolta ja päättyy alemmalle, joten fotoni syntyy siirtymässä $E_4 \to E_2$. Kuorella $n = 4$ kuva näyttää alikuoret $4\text{s}$, $4\text{p}$, $4\text{d}$ ja $4\text{f}$, joissa on $1$, $3$, $5$ ja $7$ laatikkoa.
**Kaava:** $$\begin{aligned} E_\text{f} &= hf \\
c &= f\lambda \\
E_\text{f} &= \frac{hc}{\lambda} \\
E_\text{f} &= E_4 - E_2 \\
\lambda &= \frac{hc}{E_\text{f}} \\
&= \frac{hc}{E_4 - E_2}
\end{aligned}
$$
**Muunnokset:** Energia muunnetaan jouleiksi: $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$. Lopuksi $1\,\text{nm} = 10^{-9}\,\text{m}$.
**Sijoitus:** Kohta a): $$
\begin{aligned}
E_\text{f} &= E_4 - E_2 \\
&= -0{,}850\,\text{eV} - (-3{,}40\,\text{eV}) \\
&= 2{,}55\,\text{eV}
\end{aligned}
$$
Joulemuunnos: $$
\begin{aligned}
E_\text{f} &= 2{,}55 \cdot 1{,}602 \cdot 10^{-19}\,\text{J} \\
&= 4{,}085 \cdot 10^{-19}\,\text{J}
\end{aligned}
$$
Kohta b): $$
\begin{aligned}
hc &= 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2{,}998 \cdot 10^{8}\,\text{m/s} \\
&= 1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$
ja $$
\begin{aligned}
\lambda &= \frac{hc}{E_\text{f}} \\
&= \frac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{4{,}085 \cdot 10^{-19}\,\text{J}} \\
&= 4{,}863 \cdot 10^{-7}\,\text{m} \\
&= 486\,\text{nm}
\end{aligned}
$$
**Vastaus:** $486\,\text{nm}$, kolme merkitsevää numeroa kuten energioissa $-0{,}850\,\text{eV}$ ja $-3{,}40\,\text{eV}$.

a) Fotonin energia on $E_\text{f} = 2{,}55\,\text{eV}$.

b) Aallonpituus on $\lambda = 486\,\text{nm}$.

c) Kuoren $n = 4$ orbitaalien lukumäärä on $1 + 3 + 5 + 7 = 16 = 4^2$. Vetyatomissa tilan energia riippuu vain pääkvanttiluvusta, joten kaikilla $16$ orbitaalilla on sama energia $-0{,}850\,\text{eV}$. Siirtymä $4\text{d} \to 2\text{p}$ alkaa samalta energialta ja päättyy samalle energialle kuin $4\text{s} \to 2\text{p}$, joten energiaero $2{,}55\,\text{eV}$ ja aallonpituus $486\,\text{nm}$ ovat samat.
**Järkevyys:** Aallonpituus $486\,\text{nm}$ on näkyvän valon alueella, sinivihreää valoa, ja se on vedyn Balmer-sarjan toinen viiva. Se on lyhyempi kuin siirtymän $3 \to 2$ viiva $656\,\text{nm}$, koska energiaero $2{,}55\,\text{eV}$ on suurempi kuin $1{,}89\,\text{eV}$.

## fy8-5-L1-10
**Kysytty:** mitä kielen seisovat aallot kertovat elektronin tiloista

**Periaate:** Sidottu aalto voi olla vain seisova aalto, ja vain tietyt aaltomuodot ovat mahdollisia.

**Mallivastaus:** Kielen päiden täytyy olla solmukohtia, joten vain tietyt värähtelytavat ovat mahdollisia. Atomissa ytimen vetovoima sitoo elektronin, ja elektronin aallon täytyy sopia ytimen ympärille. Siksi vain tietyt tilat ja energiat ovat mahdollisia.

## fy8-5-L2-10
**Kysytty:** mitä siirtymässä tapahtuu

**Periaate:** Tilan aallossa on $n - 1$ solmupintaa. Mitä enemmän solmupintoja on, sitä suurempi on vetyatomin energia. Fotonin energia on tilojen energioiden erotus.

**Mallivastaus:** Alkutilassa on kaksi solmupintaa, joten $n = 3$. Lopputilassa ei ole yhtään, joten $n = 1$. Energia pienenee, joten atomi lähettää fotonin, jonka energia on $$
\begin{aligned}
E_3 - E_1 &= -\tfrac{13{,}6\,\text{eV}}{9} - \left(-13{,}6\,\text{eV}\right) \\
&= 12{,}1\,\text{eV}
\end{aligned}
$$
