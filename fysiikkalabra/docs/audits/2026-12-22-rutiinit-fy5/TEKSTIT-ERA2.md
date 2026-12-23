# FY5:n rutiiniharjoitukset: hyväksyttävät suomenkieliset tekstit ja kuvat (työjono 103.5)

Tekstit on poimittu sanasta sanaan tiedostoista `content/fi/FY5/rutiinit/`. `{{m}}`, `{{a}}` jne. ovat paikkoja, joihin sivu arpoo luvun (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä). Englanninkieliset ja selkosuomen tekstit noudattavat näitä. Kunkin variantin lopussa on yksi esimerkkirivi vastauksineen; luvut ovat pohjan käsin laskettujen testien ensimmäinen rivi.

Erän 2 viisi pohjaa ovat läpäisseet kolme katselmointia.

Aiheluettelon loput tyypit: 5, 7, 8 sekä tyyppien 4 ja 11 lisävariantit.

## Intensiteettitaso (`fy5-r-intensiteettitaso`, luku fy5-15)

### taso

- Tilanne: Äänen intensiteetti mittauspaikalla on ${{I}}\,\text{mW/m}^2\text{}$.
- Kysymys: Mikä on äänen intensiteettitaso?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $I={{I}}\,\text{mW/m}^2$, $I_0=1{,}00\cdot10^{-12}\,\text{W/m}^2$. Kysytty: intensiteettitaso $L$
2. **Periaate.** Intensiteettitaso vertaa intensiteettiä kuulokynnyksen intensiteettiin $I_0$ logaritmisella asteikolla.
3. **Kaava.** $L=10\lg\dfrac{I}{I_0}\,\text{dB}$
4. **Muunnokset.** Milliwatit wateiksi: $1\,\text{mW}=10^{-3}\,\text{W}$
5. **Sijoitus.** $L=10\lg\dfrac{ {{I}}\cdot10^{-3}\,\text{W/m}^2 }{ 1{,}00\cdot10^{-12}\,\text{W/m}^2 }\,\text{dB}$
6. **Vastaus.** $L={{a}}\,\text{dB}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Keskustelun taso on noin $60\,\text{dB}$ ja kipukynnys noin $130\,\text{dB}$

**Esimerkki:** I = 0,320 mW/m^2, O = 1,00 pW/m^2. **Vastaus: 85,1 dB.** Virhearvot: ei-kymmenta → 8,51, ln → 196, milli → 115.

### intensiteetti

- Tilanne: Äänen intensiteettitaso mittauspaikalla on ${{L}}\,\text{dB}$.
- Kysymys: Mikä on äänen intensiteetti?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $L={{L}}\,\text{dB}$, $I_0=1{,}00\cdot10^{-12}\,\text{W/m}^2$. Kysytty: intensiteetti $I$
2. **Periaate.** Intensiteettitaso vertaa intensiteettiä kuulokynnyksen intensiteettiin $I_0$ logaritmisella asteikolla.
3. **Kaava.** $L=10\lg\dfrac{I}{I_0}\,\text{dB}$, $\lg\dfrac{I}{I_0}=\dfrac{L}{10\,\text{dB}}$, $I=I_0\cdot10^{L/(10\,\text{dB})}$
4. **Muunnokset.** Lopuksi watit milliwateiksi: $1\,\text{W}=1000\,\text{mW}$
5. **Sijoitus.** $I=1{,}00\cdot10^{-12}\,\text{W/m}^2\cdot10^{ {{L}}\,\text{dB}/(10\,\text{dB})}$
6. **Vastaus.** $I={{a}}\,\text{mW/m}^2$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Keskustelun taso on noin $60\,\text{dB}$ ja kipukynnys noin $130\,\text{dB}$

**Esimerkki:** L = 85,0 dB, O = 1,00 pW/m^2. **Vastaus: 0,316 mW/m^2.** Virhearvot: ilman-milli → 0,000316.

### Palautteet tyypillisiin virheisiin

- `ei-kymmenta`: Desibeleissä logaritmi kerrotaan kymmenellä.
- `ln`: Kaavassa on kymmenkantainen logaritmi $\lg$, ei luonnollinen logaritmi.
- `milli`: Muunna milliwatit wateiksi, ennen kuin jaat luvulla $I_0$.
- `ilman-milli`: Kaava antaa intensiteetin yksikössä $\text{W/m}^2$. Muunna se milliwateiksi: $1\,\text{W}=1000\,\text{mW}$.

## Jaksonaika (`fy5-r-jaksonaika`, luku fy5-9)

### jousi

- Tilanne: Punnus, jonka massa on ${{m}}\,\text{kg}$, värähtelee jousen päässä. Jousivakio on ${{k}}\,\text{N/m}$.
- Kysymys: Mikä on värähtelyn jaksonaika?
- Kuvan vaihtoehtoinen teksti: Seinään kiinnitetyn jousen päässä on punnus vaakasuoralla alustalla.

![Seinään kiinnitetyn jousen päässä on punnus vaakasuoralla alustalla.](../../../assets/pics/fy5/rutiini-jousi.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $k={{k}}\,\text{N/m}$. Kysytty: jaksonaika $T$
2. **Periaate.** Jousivärähtelijän jaksonaika riippuu massasta ja jousivakiosta, ei amplitudista.
3. **Kaava.** $T=2\pi\sqrt{\dfrac{m}{k}}$
4. **Muunnokset.** Ei tarvita: yksiköt sopivat yhteen.
5. **Sijoitus.** $T=2\pi\sqrt{\dfrac{ {{m}}\,\text{kg} }{ {{k}}\,\text{N/m} }}$
6. **Vastaus.** $T={{a}}\,\text{s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Suurempi massa hidastaa ja jäykempi jousi nopeuttaa värähtelyä.

**Esimerkki:** m = 0,350 kg, k = 28,0 N/m. **Vastaus: 0,702 s.** Virhearvot: nurin → 56,2, ilman-juurta → 0,0785, ilman-kaksipii → 0,112.

### heiluri

- Tilanne: Heilurin pituus on ${{l}}\,\text{m}$. Heiluri heilahtelee pienin kulmin.
- Kysymys: Mikä on värähtelyn jaksonaika?
- Kuvan vaihtoehtoinen teksti: Heiluri: punnus roikkuu langan päässä. Langan pituus on l.

![Heiluri: punnus roikkuu langan päässä. Langan pituus on l.](../../../assets/pics/fy5/rutiini-heiluri.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $l={{l}}\,\text{m}$, $g=9{,}81\,\text{m/s}^2$. Kysytty: jaksonaika $T$
2. **Periaate.** Pienillä kulmilla heilurin jaksonaika riippuu langan pituudesta ja putoamiskiihtyvyydestä, ei massasta.
3. **Kaava.** $T=2\pi\sqrt{\dfrac{l}{g}}$
4. **Muunnokset.** Ei tarvita: yksiköt sopivat yhteen.
5. **Sijoitus.** $T=2\pi\sqrt{\dfrac{ {{l}}\,\text{m} }{ 9{,}81\,\text{m/s}^2 }}$
6. **Vastaus.** $T={{a}}\,\text{s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Metrin mittaisen heilurin jaksonaika on noin $2\,\text{s}$, ja pidempi heiluri on hitaampi.

**Esimerkki:** l = 1,65 m, g = 9,81 m/s^2. **Vastaus: 2,58 s.** Virhearvot: nurin → 15,3, ilman-juurta → 1,06, ilman-kaksipii → 0,410.

### Palautteet tyypillisiin virheisiin

- `nurin`: Juuren alla olevat suureet ovat väärin päin.
- `ilman-juurta`: Kaavassa on neliöjuuri.
- `ilman-kaksipii`: Kaavassa on kerroin $2\pi$.

## Putoamiskiihtyvyys toisella planeetalla (`fy5-r-putoamiskiihtyvyys`, luku fy5-5)

### planeetta

- Tilanne: Planeetan massa on ${{x}}$ kertaa Maan massa ja säde ${{y}}$ kertaa Maan säde. Maan pinnalla putoamiskiihtyvyys on $9{,}81\,\text{m/s}^2$.
- Kysymys: Kuinka suuri on putoamiskiihtyvyys planeetan pinnalla?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $M$ ja $R$ ovat Maan massa ja säde: $M_\text{p}={{x}}\,M$, $R_\text{p}={{y}}\,R$, $g=9{,}81\,\text{m/s}^2$. Kysytty: putoamiskiihtyvyys $g_\text{p}$
2. **Periaate.** Pinnalla kappaleen paino on gravitaatiovoima, joten $g=\gamma M/R^2$. Kun planeetan arvoa verrataan Maan arvoon, vakio $\gamma$ supistuu pois.
3. **Kaava.** $g=\gamma\dfrac{M}{R^2}$, $g_\text{p}=\gamma\dfrac{M_\text{p}}{R_\text{p}^2}$, $g_\text{p}=g\cdot\dfrac{M_\text{p}/M}{(R_\text{p}/R)^2}$
4. **Muunnokset.** Ei tarvita: yksiköt sopivat yhteen.
5. **Sijoitus.** $g_\text{p}=9{,}81\,\text{m/s}^2\cdot\dfrac{ {{x}} }{ {{y}}^2 }$
6. **Vastaus.** $g_\text{p}={{a}}\,\text{m/s}^2$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Suurempi massa kasvattaa ja suurempi säde pienentää putoamiskiihtyvyyttä.

**Esimerkki:** x = 4,20 1, y = 1,60 1, g = 9,81 m/s^2. **Vastaus: 16,1 m/s^2.** Virhearvot: ei-neliota → 25,8, nurin → 5,98.

### Palautteet tyypillisiin virheisiin

- `ei-neliota`: Säde korotetaan toiseen: $g=\gamma M/R^2$.
- `nurin`: Massa kasvattaa ja säde pienentää putoamiskiihtyvyyttä. Tarkista, kumpi on osoittajassa.

## Satelliitti ympyräradalla (`fy5-r-satelliitti`, luku fy5-6)

### nopeus

- Tilanne: Satelliitti kiertää Maata ympyrärataa ${{h}}\,\text{km}$ korkeudella. Maan säde on ${{R}}\,\text{km}$. Gravitaatiovakion ja Maan massan tulo on $\gamma M=398{,}6\cdot10^{12}\,\text{N}\cdot\text{m}^2/\text{kg}$.
- Kysymys: Mikä on satelliitin ratanopeus?
- Kuvan vaihtoehtoinen teksti: Maa, sen ympärillä ympyrärata ja satelliitti. R on Maan säde ja h radan korkeus maan pinnasta. Ei mittakaavassa.

![Maa, sen ympärillä ympyrärata ja satelliitti. R on Maan säde ja h radan korkeus maan pinnasta. Ei mittakaavassa.](../../../assets/pics/fy5/rutiini-satelliitti.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $h={{h}}\,\text{km}$, $R={{R}}\,\text{km}$, $\gamma M=398{,}6\cdot10^{12}\,\text{N}\cdot\text{m}^2/\text{kg}$. Kysytty: ratanopeus $v$
2. **Periaate.** Gravitaatiovoima on ainoa voima, ja se antaa normaalikiihtyvyyden. Radan säde on $r=R+h$
3. **Kaava.** $r=R+h$, $\gamma\dfrac{Mm}{r^2}=m\dfrac{v^2}{r}$, $v=\sqrt{\dfrac{\gamma M}{r}}$
4. **Muunnokset.** Kilometrit metreiksi: $1\,\text{km}=1000\,\text{m}$
5. **Sijoitus.** $v=\sqrt{\dfrac{ 398{,}6\cdot10^{12}\,\text{N}\cdot\text{m}^2/\text{kg} }{({{R}}+{{h}})\cdot10^3\,\text{m}}}$
6. **Vastaus.** $v={{a}}\,\text{km/s}$. Epätarkimmassa annetussa arvossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Matalalla radalla satelliitin nopeus on noin $8\,\text{km/s}$

**Esimerkki:** gM = 398,6 TN*m^2/kg, R = 6371 km, h = 412 km. **Vastaus: 7,67 km/s.** Virhearvot: ilman-r → 31,1.

### kiertoaika

- Tilanne: Satelliitti kiertää Maata ympyrärataa ${{h}}\,\text{km}$ korkeudella. Maan säde on ${{R}}\,\text{km}$. Gravitaatiovakion ja Maan massan tulo on $\gamma M=398{,}6\cdot10^{12}\,\text{N}\cdot\text{m}^2/\text{kg}$.
- Kysymys: Kuinka kauan yksi kierros kestää?
- Kuvan vaihtoehtoinen teksti: Maa, sen ympärillä ympyrärata ja satelliitti. R on Maan säde ja h radan korkeus maan pinnasta. Ei mittakaavassa.

![Maa, sen ympärillä ympyrärata ja satelliitti. R on Maan säde ja h radan korkeus maan pinnasta. Ei mittakaavassa.](../../../assets/pics/fy5/rutiini-satelliitti.png)

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $h={{h}}\,\text{km}$, $R={{R}}\,\text{km}$, $\gamma M=398{,}6\cdot10^{12}\,\text{N}\cdot\text{m}^2/\text{kg}$. Kysytty: kiertoaika $T$
2. **Periaate.** Gravitaatiovoima on ainoa voima, ja se antaa normaalikiihtyvyyden. Radan säde on $r=R+h$
3. **Kaava.** $r=R+h$, $v=\sqrt{\dfrac{\gamma M}{r}}$, $T=\dfrac{2\pi r}{v}$, $T=2\pi\sqrt{\dfrac{r^3}{\gamma M}}$
4. **Muunnokset.** Kilometrit metreiksi: $1\,\text{km}=1000\,\text{m}$. Lopuksi $1\,\text{min}=60\,\text{s}$
5. **Sijoitus.** $T=2\pi\sqrt{\dfrac{(({{R}}+{{h}})\cdot10^3\,\text{m})^3}{ 398{,}6\cdot10^{12}\,\text{N}\cdot\text{m}^2/\text{kg} }}$
6. **Vastaus.** $T={{a}}\,\text{min}$. Epätarkimmassa annetussa arvossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Matalalla radalla yksi kierros kestää noin puolitoista tuntia.

**Esimerkki:** gM = 398,6 TN*m^2/kg, R = 6371 km, h = 412 km. **Vastaus: 92,7 min.** Virhearvot: ilman-kaksipii → 14,7, ilman-r → 1,39.

### Palautteet tyypillisiin virheisiin

- `ilman-r`: Radan säde mitataan Maan keskipisteestä: $r=R+h$, ei pelkkä $h$.
- `ilman-kaksipii`: Yhden kierroksen matka on kehän pituus $2\pi r$.

## Värähtelijän suurin nopeus (`fy5-r-suurin-nopeus`, luku fy5-9)

### jousi

- Tilanne: Kappale, jonka massa on ${{m}}\,\text{kg}$, värähtelee jousen päässä vaakasuoralla, kitkattomalla pinnalla. Jousivakio on ${{k}}\,\text{N/m}$ ja amplitudi ${{A}}\,\text{cm}$.
- Kysymys: Mikä on kappaleen suurin nopeus?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$, $k={{k}}\,\text{N/m}$, $A={{A}}\,\text{cm}$. Kysytty: suurin nopeus $v$
2. **Periaate.** Mekaaninen energia säilyy. Ääriasennossa kaikki energia on jousen potentiaalienergiaa ja tasapainoasemassa liike-energiaa.
3. **Kaava.** $\tfrac{1}{2}kA^2=\tfrac{1}{2}mv^2$, $v=A\sqrt{\dfrac{k}{m}}$
4. **Muunnokset.** Amplitudi metreiksi: $1\,\text{cm}=10^{-2}\,\text{m}$
5. **Sijoitus.** $v={{A}}\cdot10^{-2}\,\text{m}\cdot\sqrt{\dfrac{ {{k}}\,\text{N/m} }{ {{m}}\,\text{kg} }}$
6. **Vastaus.** $v={{a}}\,\text{m/s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Jäykempi jousi ja suurempi amplitudi antavat suuremman nopeuden.

**Esimerkki:** m = 0,280 kg, k = 45,0 N/m, A = 6,50 cm. **Vastaus: 0,824 m/s.** Virhearvot: cm → 82,4, ilman-juurta → 10,4, nurin → 0,00513.

### Palautteet tyypillisiin virheisiin

- `cm`: Muunna amplitudi senttimetreistä metreiksi.
- `ilman-juurta`: Ratkaise $v^2$ ja ota neliöjuuri.
- `nurin`: Juuren alla on $k/m$, ei $m/k$.
