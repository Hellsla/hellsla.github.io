## fy5-6-L1-01
**Annettu:** radan säde $r = 7196\,\text{km}$, Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** ratanopeus $v$ kilometreinä sekunnissa
**Periaate:** Satelliittiin vaikuttaa vain Maan gravitaatiovoima. Se on siis ympyräliikkeen kokonaisvoima: $\gamma \tfrac{Mm}{r^2} = \tfrac{mv^2}{r}$. Satelliitin massa supistuu pois.

<svg data-fig="fy5-6/voima-maa-satelliitti"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v^2 &= \dfrac{\gamma M}{r} \\ v &= \sqrt{\dfrac{\gamma M}{r}} \end{aligned}$$
**Muunnokset:** $r = 7196\,\text{km} = 7{,}196 \cdot 10^{6}\,\text{m}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 5{,}97 \cdot 10^{24}\,\text{kg} \\ &= 3{,}984 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $v = \sqrt{\dfrac{3{,}984 \cdot 10^{14}\,\text{m}^3/\text{s}^2}{7{,}196 \cdot 10^{6}\,\text{m}}} = 7441\,\text{m/s} = 7{,}441\,\text{km/s}$
**Vastaus:** $7{,}44\,\text{km/s}$, kolme merkitsevää numeroa kuten Maan massassa $5{,}97 \cdot 10^{24}\,\text{kg}$.
**Järkevyys:** NOAA-20 kiertää noin $825\,\text{km}$:n korkeudella eli ylempänä kuin ISS. ISS:n nopeus on noin $7{,}66\,\text{km/s}$. Kauempana kiertävä satelliitti on hitaampi, joten hieman pienempi nopeus on odotettu.

## fy5-6-L1-02
**Annettu:** radan säde $r = 26\,560\,\text{km}$, ratanopeus $v = 3{,}87\,\text{km/s}$
**Kysytty:** kiertoaika $T$ tunteina
**Periaate:** Satelliitin vauhti on tasainen. Yhden kierroksen aikana se kulkee ympyrän kehän $2\pi r$. Siihen kuluu kiertoaika $T$.
**Kaava:** $v = \dfrac{2\pi r}{T}$, josta $T = \dfrac{2\pi r}{v}$
**Muunnokset:** $r = 26\,560\,\text{km} = 2{,}656 \cdot 10^{7}\,\text{m}$, $v = 3{,}87\,\text{km/s} = 3870\,\text{m/s}$; lopuksi $1\,\text{h} = 3600\,\text{s}$.
**Sijoitus:** $T = \dfrac{2\pi \cdot 2{,}656 \cdot 10^{7}\,\text{m}}{3870\,\text{m/s}} = 43\,122\,\text{s} = 43\,122 : 3600\,\text{h} = 11{,}98\,\text{h}$
**Vastaus:** $12{,}0\,\text{h}$, kolme merkitsevää numeroa kuten nopeudessa $3{,}87\,\text{km/s}$.
**Järkevyys:** GPS-satelliitit kiertävät Maan kahdesti vuorokaudessa, joten noin $12\,\text{h}$:n kiertoaika on oikea. Ympyrän kehä on noin $1{,}7 \cdot 10^{5}\,\text{km}$. Noin $4\,\text{km/s}$:n vauhdilla siihen kuluu noin $4 \cdot 10^{4}\,\text{s}$ eli yli $11\,\text{h}$.

## fy5-6-L1-03
**Annettu:** radan säde $r = 42\,164\,\text{km}$, Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** normaalikiihtyvyys $a_\text{n}$
**Periaate:** Satelliittiin vaikuttaa vain gravitaatiovoima, joten se on kokonaisvoima. Newtonin toisen lain mukaan $\gamma \tfrac{Mm}{r^2} = m a_\text{n}$. Normaalikiihtyvyys on siis sama kuin gravitaatiovoiman antama kiihtyvyys samalla etäisyydellä.

<svg data-fig="fy5-6/voima-maa-satelliitti"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ a_\text{n} &= \dfrac{\gamma M}{r^2} \end{aligned}$$
**Muunnokset:** $r = 42\,164\,\text{km} = 4{,}2164 \cdot 10^{7}\,\text{m}$
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 5{,}97 \cdot 10^{24}\,\text{kg} \\ &= 3{,}984 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $a_\text{n} = \dfrac{3{,}984 \cdot 10^{14}\,\text{m}^3/\text{s}^2}{(4{,}2164 \cdot 10^{7}\,\text{m})^2} = 0{,}2241\,\text{m/s}^2$
**Vastaus:** $0{,}224\,\text{m/s}^2$, kolme merkitsevää numeroa kuten Maan massassa.
**Järkevyys:** Satelliitti on noin $6{,}6$ kertaa kauempana Maan keskipisteestä kuin maanpinta. Siksi kiihtyvyys on noin $\tfrac{9{,}81\,\text{m/s}^2}{6{,}6^2} \approx 0{,}23\,\text{m/s}^2$. Yksikkö: $\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \cdot \tfrac{\text{kg}}{\text{m}^2} = \tfrac{\text{N}}{\text{kg}} = \text{m/s}^2$.

## fy5-6-L1-04
**Annettu:** radan säde $r = 384\,400\,\text{km}$, kiertoaika $T = 27{,}3\,\text{d}$
**Kysytty:** Kuun ratanopeus $v$ kilometreinä sekunnissa
**Periaate:** Kuu kiertää lähes ympyrärataa lähes tasaisella vauhdilla. Kiertoajassa $T$ se kulkee ympyrän kehän $2\pi r$.
**Kaava:** $v = \dfrac{2\pi r}{T}$
**Muunnokset:** $r = 384\,400\,\text{km} = 3{,}844 \cdot 10^{8}\,\text{m}$, $T = 27{,}3 \cdot 24 \cdot 3600\,\text{s} = 2{,}3587 \cdot 10^{6}\,\text{s}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $v = \dfrac{2\pi \cdot 3{,}844 \cdot 10^{8}\,\text{m}}{2{,}3587 \cdot 10^{6}\,\text{s}} = 1024\,\text{m/s} = 1{,}024\,\text{km/s}$
**Vastaus:** $1{,}02\,\text{km/s}$, kolme merkitsevää numeroa kuten kiertoajassa $27{,}3\,\text{d}$.
**Järkevyys:** Kuu on noin $57$ kertaa kauempana kuin ISS ($384\,400 : 6790 \approx 57$). Ympyrämallin mukaan sen nopeuden pitäisi olla noin $\tfrac{1}{\sqrt{57}} \approx \tfrac{1}{7{,}5}$ ISS:n nopeudesta $7{,}66\,\text{km/s}$, eli noin $1{,}0\,\text{km/s}$.

## fy5-6-L1-05
**Annettu:** radan säde $r = 1847\,\text{km}$, Kuun massa $M = 7{,}35 \cdot 10^{22}\,\text{kg}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** luotaimen ratanopeus $v$ kilometreinä sekunnissa
**Periaate:** Luotaimeen vaikuttaa vain Kuun gravitaatiovoima. Se on siis ympyräliikkeen kokonaisvoima. Keskuskappaleena on nyt Kuu.

<svg data-fig="fy5-6/voima-kuu-luotain"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v^2 &= \dfrac{\gamma M}{r} \\ v &= \sqrt{\dfrac{\gamma M}{r}} \end{aligned}$$
**Muunnokset:** $r = 1847\,\text{km} = 1{,}847 \cdot 10^{6}\,\text{m}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 7{,}35 \cdot 10^{22}\,\text{kg} \\ &= 4{,}905 \cdot 10^{12}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $v = \sqrt{\dfrac{4{,}905 \cdot 10^{12}\,\text{m}^3/\text{s}^2}{1{,}847 \cdot 10^{6}\,\text{m}}} = 1630\,\text{m/s} = 1{,}630\,\text{km/s}$
**Vastaus:** $1{,}63\,\text{km/s}$, kolme merkitsevää numeroa kuten Kuun massassa $7{,}35 \cdot 10^{22}\,\text{kg}$.
**Järkevyys:** Kuun massa on noin $\tfrac{1}{81}$ Maan massasta. Radan säde on noin $0{,}27$ kertaa ISS:n radan säde. Siksi nopeus on noin $7{,}7\,\text{km/s} \cdot \sqrt{\tfrac{1}{81 \cdot 0{,}27}} \approx 1{,}6\,\text{km/s}$.

## fy5-6-L2-01
**Annettu:** ratanopeus $v = 5{,}00\,\text{km/s}$, Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$ ja säde $R = 6371\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** korkeus maanpinnasta $h$ kilometreinä
**Periaate:** Gravitaatiovoima on satelliitin ainoa voima ja siis ympyräliikkeen kokonaisvoima. Yhtälöstä ratkaistaan ensin radan säde $r$. Se mitataan Maan keskipisteestä. Korkeus on $h = r - R$.

<svg data-fig="fy5-6/voima-maa-satelliitti"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v^2 &= \dfrac{\gamma M}{r} \\ r &= \dfrac{\gamma M}{v^2} \\ h &= r - R \end{aligned}$$
**Muunnokset:** $v = 5{,}00\,\text{km/s} = 5000\,\text{m/s}$, $R = 6371\,\text{km} = 6{,}371 \cdot 10^{6}\,\text{m}$
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 5{,}97 \cdot 10^{24}\,\text{kg} \\ &= 3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $r = \dfrac{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2}{(5000\,\text{m/s})^2} = 1{,}5938 \cdot 10^{7}\,\text{m}$, joten $h = 1{,}5938 \cdot 10^{7}\,\text{m} - 6{,}371 \cdot 10^{6}\,\text{m} = 9{,}567 \cdot 10^{6}\,\text{m} = 9567\,\text{km}$
**Vastaus:** $9{,}57 \cdot 10^{3}\,\text{km}$ eli noin $9570\,\text{km}$, kolme merkitsevää numeroa kuten nopeudessa $5{,}00\,\text{km/s}$.
**Järkevyys:** Nopeus $5{,}00\,\text{km/s}$ on ISS:n $7{,}66\,\text{km/s}$ ja GPS-satelliitin $3{,}87\,\text{km/s}$ välissä. Myös radan säde $15\,900\,\text{km}$ on näiden satelliittien säteiden välissä ($6790\,\text{km}$ ja $26\,560\,\text{km}$). Tarkistus: $\sqrt{\tfrac{\gamma M}{r}} = \sqrt{\tfrac{3{,}984 \cdot 10^{14}}{1{,}594 \cdot 10^{7}}}\,\text{m/s} \approx 5000\,\text{m/s}$.

## fy5-6-L2-02
**Annettu:** korkeus $h = 400\,\text{km}$, Marsin massa $M = 6{,}42 \cdot 10^{23}\,\text{kg}$ ja säde $R = 3390\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** ratanopeus $v$ kilometreinä sekunnissa
**Periaate:** Luotaimeen vaikuttaa vain Marsin gravitaatiovoima. Se on siis ympyräliikkeen kokonaisvoima. Radan säde mitataan Marsin keskipisteestä: $r = R + h$.

<svg data-fig="fy5-6/voima-mars-luotain"></svg>

**Kaava:** $$\begin{aligned} r &= R + h \\ \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v^2 &= \dfrac{\gamma M}{r} \\ v &= \sqrt{\dfrac{\gamma M}{R + h}} \end{aligned}$$
**Muunnokset:** $r = 3390\,\text{km} + 400\,\text{km} = 3790\,\text{km} = 3{,}790 \cdot 10^{6}\,\text{m}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 6{,}42 \cdot 10^{23}\,\text{kg} \\ &= 4{,}285 \cdot 10^{13}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $v = \sqrt{\dfrac{4{,}285 \cdot 10^{13}\,\text{m}^3/\text{s}^2}{3{,}790 \cdot 10^{6}\,\text{m}}} = 3362\,\text{m/s} = 3{,}362\,\text{km/s}$
**Vastaus:** $3{,}36\,\text{km/s}$, kolme merkitsevää numeroa kuten Marsin massassa $6{,}42 \cdot 10^{23}\,\text{kg}$.
**Järkevyys:** Samalla korkeudella Maan ympäri nopeus on noin $7{,}7\,\text{km/s}$. Marsin massa on vain noin kymmenesosa Maan massasta, ja säde on noin puolet. Siksi nopeuden pitää olla selvästi pienempi: $7{,}7\,\text{km/s} \cdot \sqrt{0{,}107 \cdot \tfrac{6771}{3790}} \approx 3{,}4\,\text{km/s}$.

## fy5-6-L2-03
**Annettu:** Kuun pinnan putoamiskiihtyvyys $g = 1{,}62\,\text{m/s}^2$ ja säde $R = 1737\,\text{km}$; ei ilmakehää
**Kysytty:** ympyräradan nopeus $v$ aivan Kuun pinnan yläpuolella
**Periaate:** Luotaimeen vaikuttaa vain Kuun gravitaatiovoima. Se on ympyräliikkeen kokonaisvoima. Pinnan tasolla gravitaatiovoiman antama kiihtyvyys on $\tfrac{\gamma M}{R^2} = g$ (luku *Kappaleiden välinen gravitaatiovoima*). Kuun massaa ei siis tarvita. Normaalikiihtyvyyden on oltava $g$.

<svg data-fig="fy5-6/voima-kuu-luotain"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ mg &= m\dfrac{v^2}{R} \\ v^2 &= gR \\ v &= \sqrt{gR} \end{aligned}$$
**Muunnokset:** $R = 1737\,\text{km} = 1{,}737 \cdot 10^{6}\,\text{m}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $v = \sqrt{1{,}62\,\text{m/s}^2 \cdot 1{,}737 \cdot 10^{6}\,\text{m}} = 1677\,\text{m/s} = 1{,}677\,\text{km/s}$
**Vastaus:** $1{,}68\,\text{km/s}$, kolme merkitsevää numeroa kuten putoamiskiihtyvyydessä $1{,}62\,\text{m/s}^2$.
**Järkevyys:** Tulos on hieman suurempi kuin tason 1 luotaimen $1{,}63\,\text{km/s}$. Se luotain kiertää $110\,\text{km}$ ylempänä. Alempana kiertävä kappale on nopeampi. Yksikkö: $\sqrt{\tfrac{\text{m}}{\text{s}^2} \cdot \text{m}} = \tfrac{\text{m}}{\text{s}}$.

## fy5-6-L2-04
**Annettu:** astronautin massa $m = 75\,\text{kg}$, korkeus $h = 410\,\text{km}$, Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$ ja säde $R = 6371\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** astronauttiin vaikuttava gravitaatiovoima $F$
**Periaate:** Painottomuus ei tarkoita, että gravitaatiota ei olisi. Astronauttiin vaikuttaa Maan gravitaatiovoima. Se lasketaan gravitaatiolaista etäisyydellä $r = R + h$ Maan keskipisteestä. Leijuminen johtuu vapaasta putoamisesta, ei voiman puuttumisesta.

<svg data-fig="fy5-6/voima-maa-astronautti"></svg>

**Kaava:** $F = \gamma \dfrac{M m}{r^2}$, missä $r = R + h$
**Muunnokset:** $r = 6371\,\text{km} + 410\,\text{km} = 6781\,\text{km} = 6{,}781 \cdot 10^{6}\,\text{m}$
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 5{,}97 \cdot 10^{24}\,\text{kg} \\ &= 3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $F = \dfrac{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \cdot 75\,\text{kg}}{(6{,}781 \cdot 10^{6}\,\text{m})^2} = 649{,}9\,\text{N}$
**Vastaus:** $650\,\text{N}$ eli $6{,}5 \cdot 10^{2}\,\text{N}$, kaksi merkitsevää numeroa kuten massassa $75\,\text{kg}$.
**Järkevyys:** Maanpinnalla sama astronautti painaa $75\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 736\,\text{N}$. Asemalla voima on noin $88\,\%$ tästä. Syy on se, että etäisyys keskipisteestä on vain noin $6\,\%$ suurempi: $\left(\tfrac{6371}{6781}\right)^2 \approx 0{,}88$.

## fy5-6-L3-01
**Annettu:** Marsin pyörähdysaika $T = 24\,\text{h}\;37\,\text{min}$, massa $M = 6{,}42 \cdot 10^{23}\,\text{kg}$ ja säde $R = 3390\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** satelliitin korkeus Marsin pinnasta $h$ kilometreinä
**Periaate:** Satelliitti pysyy saman pinnan kohdan yläpuolella, kun kaksi ehtoa täyttyy. Sen kiertoajan on oltava Marsin pyörähdysaika. Sen on myös kierrettävä päiväntasaajan yläpuolella samaan suuntaan kuin Mars pyörii. Gravitaatiovoima on satelliitin ympyräliikkeen kokonaisvoima, ja nopeus on $v = \tfrac{2\pi r}{T}$.

<svg data-fig="fy5-6/voima-mars-satelliitti"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v &= \dfrac{2\pi r}{T} \\ \dfrac{\gamma M}{r} &= \dfrac{4\pi^2 r^2}{T^2} \\ r^3 &= \dfrac{\gamma M T^2}{4\pi^2} \\ r &= \sqrt[3]{\dfrac{\gamma M T^2}{4\pi^2}} \\ h &= r - R \end{aligned}$$
**Muunnokset:** $T = 24 \cdot 3600\,\text{s} + 37 \cdot 60\,\text{s} = 88\,620\,\text{s}$, $R = 3390\,\text{km} = 3{,}390 \cdot 10^{6}\,\text{m}$
**Sijoitus:** $\gamma M T^2$ $= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \cdot$ $6{,}42 \cdot 10^{23}\,\text{kg} \cdot (88\,620\,\text{s})^2$ $= 3{,}3650 \cdot 10^{23}\,\text{m}^3$, joten $r = \sqrt[3]{\dfrac{3{,}3650 \cdot 10^{23}\,\text{m}^3}{4\pi^2}} = \sqrt[3]{8{,}524 \cdot 10^{21}\,\text{m}^3} = 2{,}0427 \cdot 10^{7}\,\text{m}$, joten $h = 2{,}0427 \cdot 10^{7}\,\text{m} - 3{,}390 \cdot 10^{6}\,\text{m} = 1{,}7037 \cdot 10^{7}\,\text{m} = 17\,037\,\text{km}$
**Vastaus:** noin $1{,}70 \cdot 10^{4}\,\text{km}$ eli $17\,000\,\text{km}$, kolme merkitsevää numeroa kuten Marsin massassa $6{,}42 \cdot 10^{23}\,\text{kg}$.
**Järkevyys:** Maan geostationaarinen rata on noin $35\,800\,\text{km}$:n korkeudella. Marsin pyörähdysaika on lähes sama kuin Maan, mutta massa on vain noin kymmenesosa. Siksi sama kiertoaika saavutetaan pienemmällä säteellä: $r \propto \sqrt[3]{M}$ antaa $$\begin{aligned} &42\,164\,\text{km} \cdot \sqrt[3]{0{,}107} \\ &\approx 20\,000\,\text{km} \end{aligned}$$, mikä vastaa saatua kiertoradan sädettä $r = 20\,400\,\text{km}$.

## fy5-6-L3-02
**Annettu:** korkeus ennen $h_1 = 400\,\text{km}$ ja jälkeen $h_2 = 398\,\text{km}$, Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$ ja säde $R = 6371\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** ratanopeuden muutos $\Delta v = v_2 - v_1$ metreinä sekunnissa
**Periaate:** Rata pysyy lähes ympyränä koko ajan. Siksi kummallakin korkeudella ratanopeus on ympyräradan nopeus, jonka gravitaatio määrää. Jarrutus madaltaa rataa. Alempana ympyräradan nopeus on suurempi, joten asema päätyy liikkumaan nopeammin. Ilmanvastus on hyvin pieni gravitaatiovoimaan verrattuna. Siksi se jätetään voimakuviosta pois. Ilmanvastus madaltaa rataa vähitellen viikkojen aikana.

<svg data-fig="fy5-6/voima-maa-asema"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v &= \sqrt{\dfrac{\gamma M}{r}} \\ \Delta v &= v_2 - v_1 \\ v_1 &= \sqrt{\dfrac{\gamma M}{R + h_1}} \\ v_2 &= \sqrt{\dfrac{\gamma M}{R + h_2}} \end{aligned}$$
**Muunnokset:** $r_1 = 6771\,\text{km} = 6{,}771 \cdot 10^{6}\,\text{m}$, $r_2 = 6769\,\text{km} = 6{,}769 \cdot 10^{6}\,\text{m}$, ja $\gamma M = 3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2$. Kaksi nopeutta on lähes yhtä suuria. Niiden erotus on vain noin yksi metri sekunnissa. Siksi välituloksia ei pyöristetä ennen vähennystä. Nopeudet lasketaan kolmen desimaalin tarkkuudella, ja vasta sitten ne vähennetään.
**Sijoitus:** $v_1 = \sqrt{\dfrac{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2}{6{,}771 \cdot 10^{6}\,\text{m}}} = 7671{,}033\,\text{m/s}$, $v_2 = \sqrt{\dfrac{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2}{6{,}769 \cdot 10^{6}\,\text{m}}} = 7672{,}166\,\text{m/s}$, joten $\Delta v = 7672{,}166\,\text{m/s} - 7671{,}033\,\text{m/s} = 1{,}133\,\text{m/s}$
**Vastaus:** Ratanopeus kasvaa noin $1{,}13\,\text{m/s}$. Kolme merkitsevää numeroa kuten Maan massassa $5{,}97 \cdot 10^{24}\,\text{kg}$: korkeudet käsitellään tässä mallin tarkkoina arvoina, koska tehtävä ei anna niille mittausepävarmuutta. Kilometrin tarkkuudella mitattujen korkeuksien erotuksessa $2\,\text{km}$ olisi vain yksi merkitsevä numero, ja tulos olisi noin $1\,\text{m/s}$.
**Järkevyys:** Säde pienenee vain $2\,\text{km}$ eli noin $0{,}03\,\%$. Siksi nopeuden muutos on pieni: $1{,}13\,\text{m/s}$ on noin $0{,}015\,\%$ nopeudesta $7671\,\text{m/s}$, mikä sopii niin pieneen säteen muutokseen. Etumerkki on positiivinen, vaikka ilma jarruttaa. Rata madaltuu, ja alempana gravitaatio vaatii suuremman nopeuden.

## fy5-6-L3-03
**Annettu:** Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$ ja säde $R = 6371\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$; Maa oletetaan palloksi
**Kysytty:** pyörähdysaika $T$, jolla päiväntasaajalla seisova ihminen olisi painoton, minuutteina
**Periaate:** Kun Maa pyörii, ihminen kiertää ympyrää, jonka säde on $R$. Hän on painoton, kun maa ei paina häntä eli tukivoima on nolla. Silloin gravitaatiovoima yksin on juuri ympyräliikkeen kokonaisvoima, kuten ympyräradalla kiertävällä satelliitilla.

<svg data-fig="fy5-6/voima-maa-ihminen"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{R^2} &= m\dfrac{v^2}{R} \\ v &= \dfrac{2\pi R}{T} \\ \dfrac{\gamma M}{R} &= \dfrac{4\pi^2 R^2}{T^2} \\ T^2 &= \dfrac{4\pi^2 R^3}{\gamma M} \\ T &= 2\pi\sqrt{\dfrac{R^3}{\gamma M}} \end{aligned}$$
**Muunnokset:** $R = 6371\,\text{km} = 6{,}371 \cdot 10^{6}\,\text{m}$; lopuksi $1\,\text{min} = 60\,\text{s}$.
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 5{,}97 \cdot 10^{24}\,\text{kg} \\ &= 3{,}984 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $T = 2\pi\sqrt{\dfrac{(6{,}371 \cdot 10^{6}\,\text{m})^3}{3{,}984 \cdot 10^{14}\,\text{m}^3/\text{s}^2}} = 5062\,\text{s} = 5062 : 60\,\text{min} = 84{,}36\,\text{min}$
**Vastaus:** noin $84{,}4\,\text{min}$, kolme merkitsevää numeroa kuten Maan massassa.
**Järkevyys:** Tämä on maanpinnan tasolla kiertävän satelliitin kiertoaika. ISS kiertää vain vähän ylempänä, ja sen kiertoaika on $92{,}8\,\text{min}$. Tulos on siis oikeaa suuruusluokkaa ja hieman lyhyempi, kuten pitääkin. Todellinen pyörähdysaika on noin $24\,\text{h}$. Se on noin $17$ kertaa pidempi, joten painottomuudesta ollaan kaukana.

## fy5-6-L1-06
**Kysytty:** miksi astronautti leijuu avaruusasemalla, vaikka Maan gravitaatio vaikuttaa häneen.
**Periaate:** Aseman korkeudella etäisyys Maan keskipisteestä on noin $6\,\%$ suurempi kuin maanpinnalla. Siksi gravitaatiovoima on yhä noin $89\,\%$ maanpinnan arvosta. Asema ja astronautti liikkuvat vain gravitaation vaikutuksesta samalla kiihtyvyydellä. Ne siis putoavat vapaasti. Painottomuus tarkoittaa, että tukivoimaa ei ole. Se ei tarkoita, että gravitaatiota ei ole.
**Mallivastaus:** Astronautti ja asema putoavat vapaasti samalla kiihtyvyydellä. Siksi asema ei työnnä astronauttia tukivoimalla. Hän leijuu aseman sisällä, vaikka gravitaatiovoima vaikuttaa häneen. Vaihtoehto, jonka mukaan gravitaatio on korkeudella lähes olematon, on väärä. Voima on yhä noin $89\,\%$ maanpinnan arvosta. Keskipakoisvoima ei vaikuta astronauttiin, kun tarkastellaan liikettä paikallaan olevasta koordinaatistosta.

Sitä ei siis tarvita selitykseen. Gravitaatio on ainoa voima ja ympyräliikkeen kokonaisvoima, joten voimat eivät kumoa toisiaan. Vaihtoehto, jonka mukaan vauhti poistaa gravitaation vaikutuksen, on väärä. Suuri sivuttainen vauhti ei poista gravitaatiota. Se saa aseman putoamaan koko ajan Maan ohi.

## fy5-6-L1-07
**Annettu:** radan säde $r = 4{,}22 \cdot 10^{5}\,\text{km}$, Jupiterin massa $M = 1{,}90 \cdot 10^{27}\,\text{kg}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** Ion ratanopeus $v$ kilometreinä sekunnissa
**Periaate:** Ioon vaikuttaa vain Jupiterin gravitaatiovoima. Se on siis ympyräliikkeen kokonaisvoima. Keskuskappale on nyt Jupiter.

<svg data-fig="fy5-6/voima-jupiter-io"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v^2 &= \dfrac{\gamma M}{r} \\ v &= \sqrt{\dfrac{\gamma M}{r}} \end{aligned}$$
**Muunnokset:** $r = 4{,}22 \cdot 10^{5}\,\text{km} = 4{,}22 \cdot 10^{8}\,\text{m}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 1{,}90 \cdot 10^{27}\,\text{kg} \\ &= 1{,}268 \cdot 10^{17}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $v = \sqrt{\dfrac{1{,}268 \cdot 10^{17}\,\text{m}^3/\text{s}^2}{4{,}22 \cdot 10^{8}\,\text{m}}} = 17\,335\,\text{m/s} = 17{,}335\,\text{km/s}$
**Vastaus:** $17{,}3\,\text{km/s}$, kolme merkitsevää numeroa kuten massassa $1{,}90 \cdot 10^{27}\,\text{kg}$.
**Järkevyys:** Jupiterin massa on noin $318$ kertaa Maan massa. Ion rata on noin $62$ kertaa niin suuri kuin ISS:n rata ($4{,}22 \cdot 10^{8} : 6{,}79 \cdot 10^{6}$). Nopeus on noin $$7{,}66\,\text{km/s} \cdot \sqrt{\tfrac{318}{62}} \approx 17\,\text{km/s}$$.

## fy5-6-L1-08
**Annettu:** radan säde $r = 1{,}496 \cdot 10^{8}\,\text{km}$, kiertoaika $T = 365{,}25\,\text{d}$
**Kysytty:** Maan ratanopeus $v$ kilometreinä sekunnissa
**Periaate:** Maa kiertää Aurinkoa lähes ympyrärataa lähes tasaisella vauhdilla. Se kulkee kiertoajassa $T$ ympyrän kehän $2\pi r$.
**Kaava:** $v = \dfrac{2\pi r}{T}$
**Muunnokset:** $r = 1{,}496 \cdot 10^{8}\,\text{km} = 1{,}496 \cdot 10^{11}\,\text{m}$, $T = 365{,}25 \cdot 24 \cdot 3600\,\text{s} = 3{,}15576 \cdot 10^{7}\,\text{s}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $v = \dfrac{2\pi \cdot 1{,}496 \cdot 10^{11}\,\text{m}}{3{,}15576 \cdot 10^{7}\,\text{s}} = 29\,786\,\text{m/s} = 29{,}786\,\text{km/s}$
**Vastaus:** $29{,}79\,\text{km/s}$, neljä merkitsevää numeroa kuten radan säteessä $1{,}496 \cdot 10^{8}\,\text{km}$.
**Järkevyys:** Kehä on noin $2\pi \cdot 1{,}5 \cdot 10^{11}\,\text{m} \approx 9{,}4 \cdot 10^{11}\,\text{m}$. Vuodessa on noin $3{,}16 \cdot 10^{7}\,\text{s}$. Nopeus on siis noin $9{,}4 \cdot 10^{11}\,\text{m} : 3{,}16 \cdot 10^{7}\,\text{s} \approx 30\,\text{km/s}$. Se on noin neljä kertaa ISS:n nopeus $7{,}66\,\text{km/s}$.

## fy5-6-L2-05
**Annettu:** taulukosta $r$ ja $T$ neljälle kuulle, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** Jupiterin massa $M$ yksikössä $10^{27}\,\text{kg}$
**Periaate:** Kuuhun vaikuttaa vain Jupiterin gravitaatiovoima. Se on ympyräliikkeen kokonaisvoima: $\gamma \tfrac{Mm}{r^2} = \tfrac{mv^2}{r}$ ja $v = \tfrac{2\pi r}{T}$. Tämä on oppitunnin kaava $v = \sqrt{\tfrac{\gamma M}{r}}$ yhdistettynä kaavaan $v = \tfrac{2\pi r}{T}$. Siitä seuraa, että suhde $\tfrac{r^3}{T^2}$ on sama kaikille kuille. Suhde riippuu vain keskuskappaleen massasta. Mittausten pienet erot tasataan keskiarvolla.

<svg data-fig="fy5-6/voima-jupiter-kuu"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v &= \dfrac{2\pi r}{T} \\ \dfrac{\gamma M}{r} &= \dfrac{4\pi^2 r^2}{T^2} \\ \dfrac{r^3}{T^2} &= \dfrac{\gamma M}{4\pi^2} \\ M &= \dfrac{4\pi^2}{\gamma} \cdot \dfrac{r^3}{T^2} \end{aligned}$$
**Muunnokset:** $r$ metreiksi: $421{,}7 \cdot 10^{3}\,\text{km} = 4{,}217 \cdot 10^{8}\,\text{m}$, $6{,}711 \cdot 10^{8}\,\text{m}$, $1{,}070 \cdot 10^{9}\,\text{m}$ ja $1{,}883 \cdot 10^{9}\,\text{m}$. $T$ sekunneiksi: $1{,}769 \cdot 86\,400\,\text{s} = 152\,842\,\text{s}$, $3{,}551 \cdot 86\,400\,\text{s} = 306\,806\,\text{s}$, $7{,}155 \cdot 86\,400\,\text{s} = 618\,192\,\text{s}$ ja $16{,}69 \cdot 86\,400\,\text{s} = 1\,442\,016\,\text{s}$.
**Sijoitus:** Suhteet ovat Iolle $3{,}2102 \cdot 10^{15}\,\text{m}^3/\text{s}^2$, Europalle $3{,}2110 \cdot 10^{15}\,\text{m}^3/\text{s}^2$, Ganymedekselle $3{,}2056 \cdot 10^{15}\,\text{m}^3/\text{s}^2$ ja Callistolle $3{,}2108 \cdot 10^{15}\,\text{m}^3/\text{s}^2$. Ne eroavat toisistaan alle $0{,}2\,\%$. Summa on $1{,}2837 \cdot 10^{16}\,\text{m}^3/\text{s}^2$, joten keskiarvo on $3{,}2094 \cdot 10^{15}\,\text{m}^3/\text{s}^2$. Tällöin $4\pi^2 \cdot 3{,}2094 \cdot 10^{15}\,\text{m}^3/\text{s}^2 = 1{,}2670 \cdot 10^{17}\,\text{m}^3/\text{s}^2$, joten $M = \dfrac{1{,}2670 \cdot 10^{17}\,\text{m}^3/\text{s}^2}{6{,}674 \cdot 10^{-11}\,\text{N}\cdot\text{m}^2/\text{kg}^2} = 1{,}898 \cdot 10^{27}\,\text{kg}$
**Vastaus:** $1{,}90 \cdot 10^{27}\,\text{kg}$, kolme merkitsevää numeroa: taulukon arvoissa on neljä, mutta kuiden suhteet eroavat toisistaan jo neljännessä numerossa, joten massan neljäs numero on epävarma.
**Järkevyys:** Tulos on noin $318$ kertaa Maan massa $5{,}97 \cdot 10^{24}\,\text{kg}$. Se on Jupiterin tunnettu massa. Myös suhteet sopivat yhteen: Callisto on $1883 : 421{,}7 \approx 4{,}47$ kertaa kauempana kuin Io. Sen kiertoaika on $4{,}47^{1{,}5} \approx 9{,}4$ kertaa pidempi. Se vastaa suhdetta $16{,}69 : 1{,}769 \approx 9{,}4$.

## fy5-6-L2-06
**Annettu:** taulukosta korkeudet $h$ ja nopeudet $v$, Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$ ja säde $R = 6371\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** väärän nopeuden oikea arvo $v$ kilometreinä sekunnissa
**Periaate:** Satelliittiin vaikuttaa vain gravitaatiovoima. Se on ympyräliikkeen kokonaisvoima. Siksi ratanopeus riippuu radan säteestä $r = R + h$. Säde mitataan Maan keskipisteestä. Lasketaan jokaisen rivin nopeus ja verrataan sitä taulukon arvoon.

<svg data-fig="fy5-6/voima-maa-satelliitti"></svg>

**Kaava:** $$\begin{aligned} r &= R + h \\ \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v^2 &= \dfrac{\gamma M}{r} \\ v &= \sqrt{\dfrac{\gamma M}{R + h}} \end{aligned}$$
**Muunnokset:** $r = R + h$ on riveillä $6771\,\text{km}$, $7571\,\text{km}$, $25\,471\,\text{km}$ ja $42\,157\,\text{km}$. Ne muutetaan metreiksi, esimerkiksi $7571\,\text{km} = 7{,}571 \cdot 10^{6}\,\text{m}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $\gamma M = 3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2$. Rivien nopeudet ovat A: $7{,}67\,\text{km/s}$, C: $3{,}96\,\text{km/s}$ ja D: $3{,}07\,\text{km/s}$. Ne täsmäävät taulukon kanssa. Riville B tulee $v = \sqrt{\dfrac{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2}{7{,}571 \cdot 10^{6}\,\text{m}}} = 7254\,\text{m/s} = 7{,}254\,\text{km/s}$, kun taulukossa on $7{,}52\,\text{km/s}$.
**Vastaus:** satelliitin B nopeus on $7{,}25\,\text{km/s}$, kolme merkitsevää numeroa kuten Maan massassa $5{,}97 \cdot 10^{24}\,\text{kg}$ ja taulukon nopeuksissa. Taulukossa kaksi numeroa on vaihtanut paikkaa ($7{,}52$ ja $7{,}25$).
**Järkevyys:** Satelliitin B säde on $7571 : 6771 \approx 1{,}118$ kertaa A:n säde. Nopeus on siis $\tfrac{7{,}67\,\text{km/s}}{\sqrt{1{,}118}} \approx 7{,}25\,\text{km/s}$. Nopeus pienenee, kun korkeus kasvaa. B:n oikea arvo sopii A:n ja C:n arvojen väliin.

## fy5-6-L2-07
**Annettu:** massat $m_1 = 500\,\text{kg}$ ja $m_2 = 2000\,\text{kg}$, korkeus $h = 800\,\text{km}$, Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$ ja säde $R = 6371\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** a) gravitaatiovoimat $F_1$ ja $F_2$, b) raskaamman satelliitin ratanopeus $v$ kilometreinä sekunnissa, c) virhe opiskelijan päättelyssä
**Periaate:** Satelliittiin vaikuttaa vain Maan gravitaatiovoima. Se on ympyräliikkeen kokonaisvoima: $\gamma \tfrac{Mm}{r^2} = \tfrac{mv^2}{r}$. Raskaampaan satelliittiin vaikuttaa todella suurempi voima. Mutta myös sen massa on suurempi, joten sen tarvitsema voima $\tfrac{mv^2}{r}$ kasvaa samassa suhteessa. Massa supistuu pois. Ratanopeus riippuu vain radan säteestä ja Maan massasta.

<svg data-fig="fy5-6/voima-massat"></svg>

**Kaava:** $$\begin{aligned} r &= R + h \\ F &= \gamma\dfrac{Mm}{r^2} \\ F &= m\dfrac{v^2}{r} \\ v^2 &= \dfrac{\gamma M}{r} \\ v &= \sqrt{\dfrac{\gamma M}{r}} \end{aligned}$$
**Muunnokset:** $r = 6371\,\text{km} + 800\,\text{km} = 7171\,\text{km} = 7{,}171 \cdot 10^{6}\,\text{m}$; lopuksi $1\,\text{km/s} = 1000\,\text{m/s}$.
**Sijoitus:** $\gamma M = 3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2$. a) $F_1 = \dfrac{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \cdot 500\,\text{kg}}{(7{,}171 \cdot 10^{6}\,\text{m})^2} = 3874\,\text{N}$ ja $F_2 = \dfrac{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \cdot 2000\,\text{kg}}{(7{,}171 \cdot 10^{6}\,\text{m})^2} = 15\,496\,\text{N}$. b) $v = \sqrt{\dfrac{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2}{7{,}171 \cdot 10^{6}\,\text{m}}} = 7454\,\text{m/s} = 7{,}454\,\text{km/s}$
**Vastaus:** raskaamman satelliitin ratanopeus on $7{,}45\,\text{km/s}$, kolme merkitsevää numeroa kuten Maan massassa. Voimat ovat $3{,}87\,\text{kN}$ ja $15{,}5\,\text{kN}$. Voima on siis neljä kertaa suurempi raskaammalla. Virhe: opiskelija ottaa huomioon vain voiman kasvun. Hän ei huomaa, että myös kiihdytettävä massa kasvaa nelinkertaiseksi. Kevyen satelliitin ratanopeus on sama $7{,}45\,\text{km/s}$.
**Järkevyys:** Voima ja ympyräliike täsmäävät: $\tfrac{m v^2}{r} = \tfrac{2000\,\text{kg} \cdot (7454\,\text{m/s})^2}{7{,}171 \cdot 10^{6}\,\text{m}} = 15\,496\,\text{N}$. Se on sama kuin $F_2$. ISS kiertää $400\,\text{km}$:n korkeudella nopeudella $7{,}67\,\text{km/s}$. $800\,\text{km}$:n korkeudella nopeuden pitääkin olla hieman pienempi.

## fy5-6-L3-04
**Annettu:** taulukosta $r$ ja $T$ planeetoille b, c, d ja e, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$; tähden massa tuntematon
**Kysytty:** a) väärä kiertoaika ja perustelu, b) tähden massa $M$ yksikössä $10^{30}\,\text{kg}$, c) väärin mitatun planeetan oikea kiertoaika
**Periaate:** Planeettaan vaikuttaa vain tähden gravitaatiovoima. Se on ympyräliikkeen kokonaisvoima: $\gamma \tfrac{Mm}{r^2} = \tfrac{mv^2}{r}$ ja $v = \tfrac{2\pi r}{T}$. Siitä seuraa, että suhde $\tfrac{r^3}{T^2} = \tfrac{\gamma M}{4\pi^2}$ on sama kaikille planeetoille. Planeettojen massoja ei tarvita. Suhteesta tunnistetaan mittaus, joka poikkeaa muista.

<svg data-fig="fy5-6/voima-tahti-planeetta"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v &= \dfrac{2\pi r}{T} \\ \dfrac{\gamma M}{r} &= \dfrac{4\pi^2 r^2}{T^2} \\ \dfrac{r^3}{T^2} &= \dfrac{\gamma M}{4\pi^2} \\ M &= \dfrac{4\pi^2}{\gamma} \cdot \dfrac{r^3}{T^2} \end{aligned}$$
**Muunnokset:** $r$ metreiksi: $6{,}0 \cdot 10^{9}\,\text{m}$, $1{,}05 \cdot 10^{10}\,\text{m}$, $1{,}70 \cdot 10^{10}\,\text{m}$ ja $2{,}70 \cdot 10^{10}\,\text{m}$. $T$ sekunneiksi: $3{,}29 \cdot 86\,400\,\text{s} = 284\,256\,\text{s}$, $7{,}57 \cdot 86\,400\,\text{s} = 654\,048\,\text{s}$, $7{,}82 \cdot 86\,400\,\text{s} = 675\,648\,\text{s}$ ja $31{,}4 \cdot 86\,400\,\text{s} = 2{,}713 \cdot 10^{6}\,\text{s}$.
**Sijoitus:** a) Suhteet $\tfrac{r^3}{T^2}$ ovat b: $2{,}67 \cdot 10^{18}\,\text{m}^3/\text{s}^2$, c: $2{,}71 \cdot 10^{18}\,\text{m}^3/\text{s}^2$, d: $1{,}08 \cdot 10^{19}\,\text{m}^3/\text{s}^2$ ja e: $2{,}67 \cdot 10^{18}\,\text{m}^3/\text{s}^2$. Planeetan d suhde on noin nelinkertainen muihin verrattuna. b) Kolmen muun suhteen summa on $8{,}054 \cdot 10^{18}\,\text{m}^3/\text{s}^2$, joten keskiarvo on $2{,}685 \cdot 10^{18}\,\text{m}^3/\text{s}^2$ ja $4\pi^2 \cdot 2{,}685 \cdot 10^{18}\,\text{m}^3/\text{s}^2 = 1{,}0599 \cdot 10^{20}\,\text{m}^3/\text{s}^2$, joten $M = \dfrac{1{,}0599 \cdot 10^{20}\,\text{m}^3/\text{s}^2}{6{,}674 \cdot 10^{-11}\,\text{N}\cdot\text{m}^2/\text{kg}^2} = 1{,}588 \cdot 10^{30}\,\text{kg}$. c) $T_\text{d} = \sqrt{\dfrac{r^3}{2{,}685 \cdot 10^{18}\,\text{m}^3/\text{s}^2}} = \sqrt{\dfrac{4{,}913 \cdot 10^{30}\,\text{m}^3}{2{,}685 \cdot 10^{18}\,\text{m}^3/\text{s}^2}} = 1{,}353 \cdot 10^{6}\,\text{s} = 15{,}7\,\text{d}$
**Vastaus:** tähden massa on $1{,}59 \cdot 10^{30}\,\text{kg}$, kolme merkitsevää numeroa kuten kiertoajoissa ja säteissä $10{,}5 \cdot 10^{9}\,\text{m}$ ja $27{,}0 \cdot 10^{9}\,\text{m}$. Säteessä $6{,}0 \cdot 10^{9}\,\text{m}$ on vain kaksi merkitsevää numeroa. Siksi planeetan b suhde on epävarmempi. Se sopii kuitenkin planeettojen c ja e suhteisiin, ja niiden keskiarvo antaa yksinään saman tuloksen $1{,}59 \cdot 10^{30}\,\text{kg}$.

Perustelu: kolmen planeetan suhteet eroavat toisistaan alle $2\,\%$, mutta planeetan d suhde on noin nelinkertainen. Sen kiertoaika ei siis sovi malliin. Vertailu on perustelu: kun säde kasvaa noin $60\,\%$ planeetasta c planeettaan d, kiertoaika kasvaa vain noin $3\,\%$. Sen pitäisi kasvaa yli kaksinkertaiseksi.

Pois jättäminen on perusteltua, koska ero on selvä ja sille on looginen selitys. Arvo pitää tarkistaa mittaamalla uudelleen. Sitä ei hylätä vain siksi, että se poikkeaa.

Oikea kiertoaika on noin $15{,}7\,\text{d}$. Listattu $7{,}82\,\text{d}$ on siitä likimain puolet. Suhteessa $\tfrac{r^3}{T^2}$ kiertoaika on toisessa potenssissa, ja nelinkertainen suhde vastaa puolta kiertoajasta.

Selitys: jokaisella kierroksella on tulkittu kaksi kirkkauden heikkenemistä ohitukseksi (esimerkiksi myös hetki, jolloin planeetta kulkee tähden taakse). Tai kahden eri planeetan ohitukset on sekoitettu. Silloin havaittu väli on puolet todellisesta kiertoajasta.
**Järkevyys:** Tähden massa on $$\begin{aligned} &1{,}588 \cdot 10^{30}\,\text{kg} : 1{,}99 \cdot 10^{30}\,\text{kg} \\ &\approx 0{,}80 \end{aligned}$$ aurinkomassaa. Se on tavallisen tähden suuruusluokkaa. Planeetan d korjattu kiertoaika sopii radan paikkaan. Se on planeettojen c ($7{,}57\,\text{d}$) ja e ($31{,}4\,\text{d}$) välissä, kuten ratasäde $17{,}0 \cdot 10^{9}\,\text{m}$ on säteiden $10{,}5 \cdot 10^{9}\,\text{m}$ ja $27{,}0 \cdot 10^{9}\,\text{m}$ välissä.

## fy5-6-L3-05
**Annettu:** korkeudet $h_\text{A} = 400\,\text{km}$ ja $h_\text{B} = 1000\,\text{km}$, Maan massa $M = 5{,}97 \cdot 10^{24}\,\text{kg}$ ja säde $R = 6371\,\text{km}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$; ilmanvastus ja satelliittien massan vaikutus oletetaan merkityksettömiksi
**Kysytty:** a) kiertoajat $T_\text{A}$ ja $T_\text{B}$, b) aika $t$ seuraavaan samalle suoralle tuloon tunteina, c) miksi massoja ei tarvita
**Periaate:** Kumpaankin satelliittiin vaikuttaa vain Maan gravitaatiovoima. Se on ympyräliikkeen kokonaisvoima: $\gamma \tfrac{Mm}{r^2} = \tfrac{mv^2}{r}$ ja $v = \tfrac{2\pi r}{T}$. Siitä saadaan kiertoaika. Massa $m$ supistuu pois, joten massoja ei tarvita (kohta c). Alempi satelliitti A kiertää nopeammin. Kun satelliitit ovat ensimmäisen kerran taas samalla suoralla samalla puolella, A on kiertänyt yhden kierroksen enemmän kuin B.

<svg data-fig="fy5-6/voima-maa-satelliitti"></svg>

**Kaava:** a) $$\begin{aligned} r &= R + h \\ \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v &= \dfrac{2\pi r}{T} \\ \dfrac{\gamma M}{r} &= \dfrac{4\pi^2 r^2}{T^2} \\ T^2 &= \dfrac{4\pi^2 r^3}{\gamma M} \\ T &= 2\pi\sqrt{\dfrac{r^3}{\gamma M}} \end{aligned}$$ b) Ajassa $t$ satelliitti A tekee $\tfrac{t}{T_\text{A}}$ ja B $\tfrac{t}{T_\text{B}}$ kierrosta, ja A on tehnyt yhden kierroksen enemmän: $$\begin{aligned} N_\text{A} &= \dfrac{t}{T_\text{A}} \\ N_\text{B} &= \dfrac{t}{T_\text{B}} \\ N_\text{A} - N_\text{B} &= 1 \\ t\left(\dfrac{1}{T_\text{A}} - \dfrac{1}{T_\text{B}}\right) &= 1 \\ t &= \dfrac{T_\text{A} T_\text{B}}{T_\text{B} - T_\text{A}} \end{aligned}$$
**Muunnokset:** $r_\text{A} = 6371\,\text{km} + 400\,\text{km} = 6771\,\text{km} = 6{,}771 \cdot 10^{6}\,\text{m}$ ja $r_\text{B} = 6371\,\text{km} + 1000\,\text{km} = 7371\,\text{km} = 7{,}371 \cdot 10^{6}\,\text{m}$; lopuksi $1\,\text{h} = 3600\,\text{s}$.
**Sijoitus:** $\gamma M = 3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2$. a) $T_\text{A} = 2\pi\sqrt{\dfrac{(6{,}771 \cdot 10^{6}\,\text{m})^3}{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2}} = 5546{,}0\,\text{s} = 92{,}4\,\text{min}$ ja $T_\text{B} = 2\pi\sqrt{\dfrac{(7{,}371 \cdot 10^{6}\,\text{m})^3}{3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2}} = 6299{,}3\,\text{s} = 105{,}0\,\text{min}$. b) $t = \dfrac{5546{,}0\,\text{s} \cdot 6299{,}3\,\text{s}}{6299{,}3\,\text{s} - 5546{,}0\,\text{s}} = 46\,379\,\text{s} = 46\,379 : 3600\,\text{h} = 12{,}88\,\text{h}$
**Vastaus:** satelliitit ovat taas samalla suoralla noin $12{,}9\,\text{h}$:n kuluttua, kolme merkitsevää numeroa kuten Maan massassa. Kiertoajat ovat $92{,}4\,\text{min}$ ja $105{,}0\,\text{min}$. Massoja ei tarvita, koska satelliitin massa supistuu liikeyhtälöstä pois.
**Järkevyys:** Ajassa $46\,379\,\text{s}$ satelliitti A tekee $46\,379 : 5546 \approx 8{,}36$ ja B $46\,379 : 6299 \approx 7{,}36$ kierrosta. Ero on siis yksi kierros. Kiertoajat ovat lähellä ISS:n aikaa $92{,}8\,\text{min}$ (A). Ylempänä (B) kiertoaika on hieman pidempi, kuten pitääkin.

## fy5-6-L1-09
**Kysytty:** Phoboksen kiertoajan $T$ suuruusluokka, kun radan säde on $r = 9380\,\text{km}$ ja Marsin massa $M = 6{,}42 \cdot 10^{23}\,\text{kg}$.
**Periaate:** Phobokseen vaikuttaa vain Marsin gravitaatiovoima. Se on ympyräliikkeen kokonaisvoima: $\gamma \tfrac{Mm}{r^2} = \tfrac{mv^2}{r}$. Siitä saadaan ratanopeus $v = \sqrt{\tfrac{\gamma M}{r}}$ ja kiertoaika $T = \tfrac{2\pi r}{v}$. Säde muutetaan metreiksi ennen sijoitusta. Lopuksi sekunnit muutetaan tunneiksi.

<svg data-fig="fy5-6/voima-mars-phobos"></svg>

**Mallivastaus:** Säde on $r = 9380\,\text{km} = 9{,}38 \cdot 10^{6}\,\text{m}$.

$$\begin{aligned}
&\gamma M = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\
&\quad \cdot 6{,}42 \cdot 10^{23}\,\text{kg} \\
&\quad = 4{,}285 \cdot 10^{13}\,\text{m}^3/\text{s}^2 \\
&v = \sqrt{\frac{4{,}285 \cdot 10^{13}\,\text{m}^3/\text{s}^2}{9{,}38 \cdot 10^{6}\,\text{m}}} \\
&\phantom{v} \approx 2137\,\text{m/s} \\
&T = \frac{2\pi \cdot 9{,}38 \cdot 10^{6}\,\text{m}}{2137\,\text{m/s}} \\
&\phantom{T} \approx 2{,}76 \cdot 10^{4}\,\text{s}
\end{aligned}$$

Tunneiksi muutettuna $T = \tfrac{2{,}76 \cdot 10^{4}\,\text{s}}{3600\,\text{s/h}} \approx 7{,}7\,\text{h}$. Kiertoaika on siis noin $7{,}7\,\text{h}$ eli muutama tunti. Muut vaihtoehdot syntyvät tyypillisistä virheistä. Neliöjuuren unohtaminen antaa noin $0{,}0036\,\text{h}$. Säteen jättäminen kilometreiksi neliöjuuren alle antaa noin $0{,}24\,\text{h}$.

Sekuntien jakaminen luvulla $60$ antaa noin $460\,\text{h}$. Tulos on järkevä: ratanopeus $2{,}1\,\text{km/s}$ on pienempi kuin Maan lähellä kiertävän satelliitin. Syy on se, että Marsin massa on noin kymmenesosa Maan massasta.

## fy5-6-L1-10
**Annettu:** kuvasta Maan rata: pienin etäisyys Auringosta $147{,}1\,\text{milj. km}$ ja suurin $152{,}1\,\text{milj. km}$; Auringon massa $M = 1{,}99 \cdot 10^{30}\,\text{kg}$, $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** Maan kiihtyvyys $a$ yksikössä $\text{mm/s}^2$
**Periaate:** Maahan vaikuttaa vain Auringon gravitaatiovoima, joka on ympyräliikkeen kokonaisvoima. Newtonin toisen lain mukaan $ma = \gamma\tfrac{Mm}{r^2}$, joten kiihtyvyys on $a = \gamma\tfrac{M}{r^2}$ ja se osoittaa kohti Aurinkoa. Maan rata on lähes ympyrä, joten säteeksi kelpaa etäisyyksien keskiarvo.
**Kuvaajan lukeminen:** Kuvan vasemman puolen alle on merkitty Maan radan etäisyydet: pienin $147{,}1\,\text{milj. km}$ ja suurin $152{,}1\,\text{milj. km}$. Rata ja sen päälle piirretty katkoviivaympyrä eivät eroa toisistaan, joten ympyrämalli sopii.

<svg data-fig="fy5-6/voima-aurinko-maa"></svg>

**Kaava:** $$\begin{aligned} r &= \dfrac{r_\text{min} + r_\text{max}}{2} \\ \Sigma F &= ma \\ \gamma\dfrac{Mm}{r^2} &= ma \\ a &= \dfrac{\gamma M}{r^2} \end{aligned}$$
**Muunnokset:** $r = \dfrac{147{,}1 + 152{,}1}{2}\,\text{milj. km} = 149{,}6\,\text{milj. km} = 1{,}496 \cdot 10^{11}\,\text{m}$; lopuksi $1\,\text{mm/s}^2 = 10^{-3}\,\text{m/s}^2$.
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 1{,}99 \cdot 10^{30}\,\text{kg} \\ &= 1{,}3281 \cdot 10^{20}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $a = \dfrac{1{,}3281 \cdot 10^{20}\,\text{m}^3/\text{s}^2}{(1{,}496 \cdot 10^{11}\,\text{m})^2} = 5{,}934 \cdot 10^{-3}\,\text{m/s}^2 = 5{,}934\,\text{mm/s}^2$
**Vastaus:** $5{,}93\,\text{mm/s}^2$, kolme merkitsevää numeroa kuten Auringon massassa.
**Järkevyys:** Kiihtyvyys on $\dfrac{v^2}{r} = \dfrac{(29{,}8 \cdot 10^{3}\,\text{m/s})^2}{1{,}496 \cdot 10^{11}\,\text{m}} \approx 5{,}9 \cdot 10^{-3}\,\text{m/s}^2$, sama kuin yllä. Se on alle tuhannesosa Maan putoamiskiihtyvyydestä $9{,}81\,\text{m/s}^2$, ja Aurinko on hyvin kaukana.

## fy5-6-L1-11
**Annettu:** radan säde Kuun keskipisteestä $r = 1840\,\text{km}$; MAFY-taulukosta (Aurinkokunta, Kuu) massa $M = 7{,}346 \cdot 10^{22}\,\text{kg}$; $\gamma = 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}$
**Kysytty:** Kuun gravitaatiokiihtyvyys $g$ radalla yksikössä $\text{m/s}^2$
**Periaate:** Kuun gravitaatiovoima massaltaan $m$ olevaan luotaimeen on $F = \gamma \tfrac{Mm}{r^2}$, ja sen aiheuttama kiihtyvyys on $g = \tfrac{F}{m}$; luotaimen massa $m$ supistuu pois.
**Kaava:** $$\begin{aligned} F &= \gamma\dfrac{Mm}{r^2} \\ g &= \dfrac{F}{m} \\ g &= \dfrac{\gamma M}{r^2} \end{aligned}$$
**Muunnokset:** $r = 1840\,\text{km} = 1840 \cdot 1000\,\text{m} = 1{,}840 \cdot 10^{6}\,\text{m}$
**Sijoitus:** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2} \\ &\quad \cdot 7{,}346 \cdot 10^{22}\,\text{kg} \\ &= 4{,}9027 \cdot 10^{12}\,\text{m}^3/\text{s}^2 \end{aligned}$$, joten $g = \dfrac{4{,}9027 \cdot 10^{12}\,\text{m}^3/\text{s}^2}{(1{,}840 \cdot 10^{6}\,\text{m})^2} = 1{,}448\,\text{m/s}^2$
**Vastaus:** $1{,}45\,\text{m/s}^2$, kolme merkitsevää numeroa: säteessä $1840\,\text{km}$ ja massassa $7{,}346 \cdot 10^{22}\,\text{kg}$ on neljä, mutta eri taulukoiden arvot poikkeavat hieman, joten neljäs numero ei olisi luotettava. Arvo on MAFY-taulukosta (Aurinkokunta, Kuu), ja vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella.
**Järkevyys:** Kuun pinnalla (säde $1737\,\text{km}$) kiihtyvyys on $1{,}62\,\text{m/s}^2$. Rata on hieman kauempana keskipisteestä, ja suhde $\left(\tfrac{1737}{1840}\right)^2 = 0{,}891$ antaa $$1{,}62\,\text{m/s}^2 \cdot 0{,}891 = 1{,}44\,\text{m/s}^2$$, eli sama pyöristyksen tarkkuudella.

## fy5-6-L2-08
**Annettu:** kuvasta Halleyn komeetan rata: pienin etäisyys Auringosta $r_1 = 88\,\text{milj. km}$ ja suurin $r_2 = 5250\,\text{milj. km}$
**Kysytty:** ympyräradan ratanopeuksien suhde $\dfrac{v_1}{v_2}$ näillä säteillä
**Periaate:** Ympyräradalla gravitaatiovoima on kokonaisvoima: $\gamma \tfrac{Mm}{r^2} = \tfrac{mv^2}{r}$. Siitä saadaan $v = \sqrt{\tfrac{\gamma M}{r}}$. Auringon massa $M$ on kummassakin tapauksessa sama. Siksi se supistuu suhteesta pois.
**Kuvaajan lukeminen:** Kuvan oikean puolen alla ovat Halleyn komeetan radan etäisyydet. Pienin on $88\,\text{milj. km}$ ja suurin $5250\,\text{milj. km}$.

<svg data-fig="fy5-6/voima-aurinko-kappale"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v &= \sqrt{\dfrac{\gamma M}{r}} \\ \dfrac{v_1}{v_2} &= \dfrac{\sqrt{\gamma M / r_1}}{\sqrt{\gamma M / r_2}} \\ &= \sqrt{\dfrac{r_2}{r_1}} \end{aligned}$$
**Muunnokset:** Muunnoksia ei tarvita. Etäisyydet ovat samassa yksikössä, ja suhteella ei ole yksikköä.
**Sijoitus:** $\dfrac{v_1}{v_2} = \sqrt{\dfrac{5250\,\text{milj. km}}{88\,\text{milj. km}}} = \sqrt{59{,}66} = 7{,}724$
**Vastaus:** noin $7{,}7$-kertainen, kaksi merkitsevää numeroa, koska etäisyys $88\,\text{milj. km}$ on ilmoitettu vain kahdella (pyöristämätön arvo $7{,}724$). Suurin etäisyys on noin $60$ kertaa pienin. Neliöjuuren vuoksi nopeus on vain noin $7{,}7$-kertainen. Komeetan oikea rata on kuvan mukaan hyvin pitkä ellipsi. Ympyrämalli ei kuvaa sitä. Tehtävässä verrataan vain mallin nopeuksia.
**Järkevyys:** Koska $7{,}7^2 \approx 59$, tulos sopii etäisyyksien suhteeseen $59{,}7$. Nopeus on suurempi lähempänä Aurinkoa, kuten kaava $v \propto \tfrac{1}{\sqrt{r}}$ sanoo.

## fy5-6-L2-09
**Annettu:** NASAn *Planetary Fact Sheet* -taulukosta luetaan kaksi riviä. Rivi *Distance from Sun* on keskietäisyys Auringosta eli radan isoakselin puolikas $a$ (yksikkö $10^{6}\,\text{km}$). Rivi *Orbital Period* on kiertoaika $T$ vuorokausina. Kohta a), esimerkki, aineisto luettu 15. marraskuuta 2026. Jos valitset eri planeetat tai luet taulukon myöhemmin, luvut voivat olla hieman erilaiset. Menetelmä on silti sama.

| Planeetta | $a\,(10^{6}\,\text{km})$ | $T\,(\text{d})$ |
|---|---|---|
| Merkurius | $57{,}9$ | $88{,}0$ |
| Venus | $108{,}2$ | $224{,}7$ |
| Maa | $149{,}6$ | $365{,}2$ |
| Mars | $228{,}0$ | $687{,}0$ |
| Jupiter | $778{,}5$ | $4331$ |

**Kysytty:** a) taulukko viiden planeetan arvoista $a$ ja $T$, b) pisteiden $(a^3, T^2)$ kuvaaja, c) miten aineisto tukee Keplerin kolmatta lakia, d) Marsin kiertoaika $T_\text{Mars}$ vuorokausina Maan ratatiedoista ja vertailu NASAn arvoon
**Periaate:** Planeettaan vaikuttaa käytännössä vain Auringon gravitaatiovoima. Se on ympyräliikkeen kokonaisvoima. Tämän luvun ympyräratamallista seuraa, että $T^2$ on suoraan verrannollinen suureeseen $r^3$. Verrannollisuuskerroin riippuu vain Auringon massasta $M$, ei planeetasta.

Malli siis ennustaa Keplerin kolmannen lain, kun radan säde $r$ on isoakselin puolikas $a$: pisteet $(a^3, T^2)$ ovat samalla suoralla. Suora kulkee origon kautta, koska yhtälössä ei ole vakiotermiä eli lukua, joka lisätään erikseen.
**Kuvaajan lukeminen:** Kohta b): jokaiselle planeetalle lasketaan $a^3$ ja $T^2$. Pisteet piirretään koordinaatistoon. Vaaka-akselilla on $a^3$ ja pystyakselilla $T^2$.

| Planeetta | $a^3\,\left((10^{8}\,\text{km})^3\right)$ | $T^2\,\left((10^{3}\,\text{d})^2\right)$ | $\dfrac{T^2}{a^3}$ |
|---|---|---|---|
| Merkurius | $0{,}194$ | $0{,}00774$ | $0{,}0399$ |
| Venus | $1{,}267$ | $0{,}0505$ | $0{,}0399$ |
| Maa | $3{,}348$ | $0{,}1334$ | $0{,}0398$ |
| Mars | $11{,}85$ | $0{,}4720$ | $0{,}0398$ |
| Jupiter | $471{,}8$ | $18{,}76$ | $0{,}0398$ |

Kohta c): pisteet ovat samalla suoralla, joka kulkee origon kautta. Jupiterin piste on kaukana, ja neljä muuta pistettä ovat lähellä origoa. Siksi sisäplaneetat kannattaa piirtää myös omaan kuvaajaansa. Kulmakerroin luetaan sovitetun suoran kahdesta pisteestä, jotka ovat kaukana toisistaan. Esimerkiksi pisteistä $(100;\ 4{,}0)$ ja $(400;\ 15{,}9)$ saadaan $k = \dfrac{15{,}9 - 4{,}0}{400 - 100} \approx 0{,}040$ taulukon yksiköissä. Sama näkyy suhteista $\tfrac{T^2}{a^3}$: ne eroavat toisistaan alle $0{,}4\,\%$.

<svg data-fig="fy5-6/voima-aurinko-planeetta"></svg>

**Kaava:** $$\begin{aligned} \Sigma F &= m a_\text{n} \\ \gamma\dfrac{Mm}{r^2} &= m\dfrac{v^2}{r} \\ v &= \dfrac{2\pi r}{T} \\ \dfrac{\gamma M}{r} &= \dfrac{4\pi^2 r^2}{T^2} \\ T^2 &= \dfrac{4\pi^2}{\gamma M} r^3 \end{aligned}$$ Kohta d): Maalle ja Marsille kerroin on sama, joten $\dfrac{T_\text{Mars}^2}{T_\text{Maa}^2} = \dfrac{a_\text{Mars}^3}{a_\text{Maa}^3}$, josta $T_\text{Mars} = T_\text{Maa}\left(\dfrac{a_\text{Mars}}{a_\text{Maa}}\right)^{3/2}$
**Muunnokset:** Kuvaajaa varten $a$ muutetaan yksikköön $10^{8}\,\text{km}$ ja $T$ yksikköön $10^{3}\,\text{d}$. Esimerkiksi Maalle $$
\begin{aligned}
&149{,}6 \cdot 10^{6}\,\text{km} \\
&= 1{,}496 \cdot 10^{8}\,\text{km}
\end{aligned}
$$ ja $365{,}2\,\text{d} = 0{,}3652 \cdot 10^{3}\,\text{d}$. Kohdassa d) muunnoksia ei tarvita. Etäisyyksien suhteesta yksikkö supistuu pois, ja kiertoaika saadaan vuorokausina.
**Sijoitus:** $$
\begin{aligned}
T_\text{Mars} &= 365{,}2\,\text{d} \\
&\cdot \left(\dfrac{228{,}0 \cdot 10^{6}\,\text{km}}{149{,}6 \cdot 10^{6}\,\text{km}}\right)^{3/2} \\
&= 365{,}2\,\text{d} \cdot 1{,}52406^{3/2} \\
&= 365{,}2\,\text{d} \cdot 1{,}8815 \\
&= 687{,}12\,\text{d}
\end{aligned}
$$
**Vastaus:** $687{,}1\,\text{d}$, neljä merkitsevää numeroa kuten lähtöarvoissa $365{,}2\,\text{d}$, $228{,}0 \cdot 10^{6}\,\text{km}$ ja $149{,}6 \cdot 10^{6}\,\text{km}$.

Kohta c): aineisto tukee lakia. Viiden planeetan pisteet ovat samalla origon kautta kulkevalla suoralla, vaikka $a^3$ kasvaa Merkuriuksesta Jupiteriin yli $2000$-kertaiseksi. Viisi planeettaa ei silti todista lakia yleisesti.

NASAn arvoilla suhde $\tfrac{T^2}{a^3}$ pysyy samana noin $0{,}2\,\%$:n tarkkuudella Merkuriuksesta Marsiin. Kun Jupiter on mukana eli viiden planeetan taulukossa, suhteet eroavat toisistaan alle $0{,}4\,\%$. Uloimmilla planeetoilla taulukon luvuista laskettu suhde poikkeaa enemmän. Neptunuksella ero on noin $2{,}5\,\%$. Se ei ole poikkeama Keplerin laista. Näillä planeetoilla taulukon keskietäisyys ja kiertoaika eivät vastaa tarkasti toisiaan.

Kohta d): NASAn arvo on $687{,}0\,\text{d}$, joten ero on $0{,}1\,\text{d}$ eli noin $0{,}02\,\%$.

Ero selittyy pyöristyksellä. Taulukon arvoissa on neljä merkitsevää numeroa. Jo Marsin etäisyyden viimeisen numeron muutos arvoon $227{,}9 \cdot 10^{6}\,\text{km}$ muuttaisi tuloksen arvoon $686{,}7\,\text{d}$.

Lisäksi laki tässä muodossa olettaa kaksi asiaa: planeetan massa on mitätön Auringon massan rinnalla, ja muut planeetat eivät vaikuta. Radan soikeus ei ole syy. Keplerin kolmas laki pätee myös ellipsiradalle eli soikealle radalle, kun säteen paikalla on isoakselin puolikas.
**Järkevyys:** Mars on noin $1{,}5$ kertaa niin kaukana Auringosta kuin Maa. Sen kiertoaika $687{,}1\,\text{d} : 365{,}2\,\text{d} \approx 1{,}9$ vuotta on Marsin tunnettu vuoden pituus. Myös kulmakerroin sopii malliin. SI-yksiköissä $k = 0{,}0398 \cdot \dfrac{(8{,}64 \cdot 10^{7}\,\text{s})^2}{(10^{11}\,\text{m})^3} = 2{,}97 \cdot 10^{-19}\,\text{s}^2/\text{m}^3$. Auringon massaksi saadaan $M = \dfrac{4\pi^2}{\gamma k} = 1{,}99 \cdot 10^{30}\,\text{kg}$. Se on Auringon massan taulukkoarvo.

## fy5-6-L1-12
**Kysytty:** Maan Kuuhun kohdistaman gravitaatiovoiman $F$ suuruusluokka.
**Periaate:** Kuuhun vaikuttaa Maan gravitaatiovoima, jonka suuruus on $F = \gamma\dfrac{Mm}{r^2}$. Suuruusluokan arvioimiseen riittää, että jokainen tekijä on oikeaa kymmenpotenssia ja etäisyys on muunnettu metreiksi.

<svg data-fig="fy5-6/voima-maa-kuu"></svg>

**Mallivastaus:** Arvio tehdään ensin päässä. Sitten se tarkistetaan tarkemmalla laskulla. Suuruusluokka tarkoittaa lähintä kymmenen potenssia.

**Oletukset.** Kaikki arvot on annettu: $M = 5{,}97 \cdot 10^{24}\,\text{kg}$, $m = 7{,}346 \cdot 10^{22}\,\text{kg}$ (MAFY, Aurinkokunta), $r = 3{,}844 \cdot 10^{8}\,\text{m}$ (eli $384\,400\,\text{km}$). Rata on ympyrä, joten etäisyys on koko ajan sama.

**Kaava symbolein.** $F = \gamma\dfrac{Mm}{r^2}$.

**Arvio päässä.** Pyöristetään $\gamma \approx 7 \cdot 10^{-11}$, $M \approx 6 \cdot 10^{24}$, $m \approx 7 \cdot 10^{22}$ ja $r \approx 4 \cdot 10^{8}$. Kertoimet ovat $7 \cdot 6 \cdot 7 : 16 \approx 18$ ja kymmenpotenssit $10^{-11+24+22-16} = 10^{19}$, joten $F \approx 1{,}8 \cdot 10^{20}\,\text{N}$, noin $10^{20}\,\text{N}$.

**Tarkempi lasku.** $$\begin{aligned} \gamma M &= 6{,}674 \cdot 10^{-11} \cdot 5{,}97 \cdot 10^{24} \\ &= 3{,}984 \cdot 10^{14}\,\text{m}^3/\text{s}^2 \end{aligned}$$ $$\begin{aligned} g &= \dfrac{\gamma M}{r^2} \\ &= \dfrac{3{,}984 \cdot 10^{14}\,\text{m}^3/\text{s}^2}{(3{,}844 \cdot 10^{8}\,\text{m})^2} \\ &= 2{,}696 \cdot 10^{-3}\,\text{m/s}^2 \end{aligned}$$ Tässä $g$ on Maan gravitaatiokentän voimakkuus Kuun etäisyydellä.

$$\begin{aligned} F &= mg \\ &= 7{,}346 \cdot 10^{22}\,\text{kg} \cdot 2{,}696 \cdot 10^{-3}\,\text{m/s}^2 \\ &= 1{,}98 \cdot 10^{20}\,\text{N} \end{aligned}$$

Kerroin $1{,}98$ on alle noin $3$ (raja $\sqrt{10} \approx 3{,}2$; luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*), joten suuruusluokka on $10^{20}\,\text{N}$.

**Vastaus:** $10^{20}\,\text{N}$.

**Järkevyys:** Pyöristetyillä arvoilla ($M = 5{,}9\ldots6{,}0 \cdot 10^{24}\,\text{kg}$, $m = 7{,}3\ldots7{,}4 \cdot 10^{22}\,\text{kg}$, $r = 3{,}8\ldots3{,}9 \cdot 10^{8}\,\text{m}$) tulos on $1{,}89\ldots2{,}05 \cdot 10^{20}\,\text{N}$, aina sama suuruusluokka. Tarkistus kiertoliikkeestä: $F = m\dfrac{v^2}{r}$ antaa nopeudella $v = 1020\,\text{m/s}$ arvon $1{,}99 \cdot 10^{20}\,\text{N}$, sama.

## fy5-6-L2-10
**Kysytty:** kumman kappaleen radalle ympyrämalli sopii
**Periaate:** Ympyräradalla etäisyys keskuskappaleesta pysyy samana.
**Mallivastaus:** Kappaleella X vaihtelu on $102 - 98 = 4\,\text{milj. km}$. Se on $4\,\%$ keskietäisyydestä $100\,\text{milj. km}$. Kappaleella Y vaihtelu on $320\,\text{milj. km}$, ja keskietäisyys on $200\,\text{milj. km}$. Vaihtelu on siis $160\,\%$. Ympyrämalli sopii siksi X:n rataan.
