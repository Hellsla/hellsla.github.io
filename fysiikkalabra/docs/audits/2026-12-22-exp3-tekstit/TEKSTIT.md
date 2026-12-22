# 52.2: fy3-4 exp-3, uudet opiskelijalle näkyvät tekstit sanatarkasti (odottavat opettajan hyväksyntää)

## fi

### Kokeen otsikko

Lisätutkimus: nesteen tiheys sovituksesta

### Johdanto

Nesteen tiheys ei ole tiedossa, kun mittaat vain painetta. Aseta alkutila: neste on Kuolleenmeren vettä ja mittari on $4\,\text{m}$:n syvyydessä. Kirjaa paine syvyyksillä $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ ja $20\,\text{m}$. Lataa sitten tiedosto ja avaa se Graphical Analysis Prossa. Aineisto on simulaation tuottamaa, ja tietokone on lisännyt paineisiin mittausvirheen. Sovita pisteisiin suora valinnoilla **Käyrän sovitus** ja **Lineaarinen**.

### Kysymys

Mikä on nesteen tiheys sovitetun suoran kulmakertoimesta laskettuna? Vastaa yksikössä $\text{kg/m}^3$.

### Palaute, vastaus 12,2

Tämä on kulmakerroin yksikössä $\text{kPa/m}$, ei tiheys. Kulmakerroin on $\rho g$: muuta se pascaleiksi metriä kohti ja jaa $g$:llä.

### Palaute, vastaus 119

Kerroit kulmakertoimen $g$:llä. Kulmakerroin on jo $\rho g$, joten tiheys saadaan jakamalla: $\rho = m/g$, kun $m$ on yksikössä $\text{Pa/m}$.

### Vihje 1

Kulmakerroin kertoo, kuinka monta kilopascalia paine kasvaa metriä kohti: $\Delta p / \Delta h = \rho g$.

### Vihje 2

Muuta kilopascalit pascaleiksi ennen jakamista: $1\,\text{kPa} = 1000\,\text{Pa}$.

### Ratkaisu

**Annettu:** syvyydet $h = 4$–$20\,\text{m}$, ladatun tiedoston paineet $151{,}7$; $196{,}8$; $246{,}6$; $296{,}2$ ja $345{,}3\,\text{kPa}$, $g = 9{,}81\,\text{m/s}^2$. Aineisto on simuloitu mittausvirheineen.

**Kysytty:** nesteen tiheys $\rho$

**Periaate:** Nesteessä $p = p_0 + \rho g h$, joten $(h, p)$-kuvaaja on suora, jonka kulmakerroin on $m = \rho g$ ja vakiotermi $p_0$.

**Kaava:**

$$\rho = \frac{m}{g}$$

**Muunnokset:** Sovitus antaa $m = 12{,}165\,\text{kPa/m} = 12\,165\,\text{Pa/m} = 12\,165\,\text{N/m}^3$.

**Sijoitus:** $\rho = \dfrac{12\,165\,\text{N/m}^3}{9{,}81\,\text{m/s}^2} = 1240{,}06\,\tfrac{\text{kg}}{\text{m}^3}$

**Vastaus:** $1{,}24\cdot 10^{3}\,\text{kg/m}^3$, kolme merkitsevää numeroa, koska paineet on annettu $0{,}1\,\text{kPa}$:n tarkkuudella ja hajonta on noin $1\,\text{kPa}$.

**Järkevyys:** Kuolleenmeren vesi on tiheämpää kuin vesi ($1000\,\text{kg/m}^3$), joten tulos on oikeaa suuruusluokkaa. Sovituksen vakiotermi $101{,}3\,\text{kPa}$ on lähellä ilmanpainetta $101\,\text{kPa}$.

### Johtopäätöksen otsikko

Johtopäätös: kuinka tarkka tiheys on?

### Johtopäätöksen tehtävä

Anna kulmakertoimelle ja tiheydelle virhearvio ja sano, sopiiko tulos liukusäätimen lukemaan $1240\,\text{kg/m}^3$ sekä vakiotermi tunnettuun ilmanpaineeseen $101\,\text{kPa}$. Perustele.

### Mallivastaus

Poikkeamat sovitussuorasta ovat $+1{,}70$; $-1{,}86$; $-0{,}72$; $+0{,}22$ ja $+0{,}66\,\text{kPa}$, suurin $1{,}86\,\text{kPa}$. Syvyyksien keskiarvosta ($12\,\text{m}$) poikkeamien neliösumma on $160\,\text{m}^2$ ja sen neliöjuuri $12{,}65\,\text{m}$. Kulmakertoimen virhearvio on $\Delta m \approx \dfrac{1{,}86\,\text{kPa}}{12{,}65\,\text{m}}$ eli noin $0{,}15\,\text{kPa/m}$, joten $\Delta\rho \approx \dfrac{150\,\text{Pa/m}}{9{,}81\,\text{m/s}^2} = 15\,\text{kg/m}^3$. Tulos on $\rho = (1{,}24 \pm 0{,}02)\cdot 10^{3}\,\text{kg/m}^3$, ja liukusäätimen $1240\,\text{kg/m}^3$ on tällä välillä. Vakiotermin virhearvio on $\Delta p_0 \approx 1{,}86\,\text{kPa}\cdot\sqrt{\tfrac{1}{5} + \tfrac{12^2}{160}}$ eli noin $2{,}0\,\text{kPa}$, joten $p_0 = 101 \pm 2\,\text{kPa}$ sopii ilmanpaineeseen $101\,\text{kPa}$. Aineisto tukee mallia $p = p_0 + \rho g h$.

### Itsearvioinnin kriteerit

- Arvioin kulmakertoimen virheen pisteiden poikkeamista.
- Muunsin virhearvion tiheyden virheeksi.
- Vertasin tiheyttä liukusäätimen lukemaan virherajan avulla.
- Vertasin vakiotermiä ilmanpaineeseen.

## en

### Kokeen otsikko

Extra investigation: the density of a liquid from a fit

### Johdanto

The density of the liquid is not given when you only measure pressure. Set the initial state: the liquid is Dead Sea water and the gauge is at a depth of $4\,\text{m}$. Record the pressure at depths of $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ and $20\,\text{m}$. Then download the file and open it in Graphical Analysis Pro. The data come from the simulation, and the computer has added a measurement error to the pressures. Fit a straight line to the points with **Curve Fit** and **Linear**.

### Kysymys

What is the density of the liquid, calculated from the slope of the fitted line? Give the answer in $\text{kg/m}^3$.

### Palaute, vastaus 12,2

This is the slope in $\text{kPa/m}$, not the density. The slope is $\rho g$: change it to pascals per metre and divide by $g$.

### Palaute, vastaus 119

You multiplied the slope by $g$. The slope is already $\rho g$, so the density comes from a division: $\rho = m/g$ with $m$ in $\text{Pa/m}$.

### Vihje 1

The slope tells how many kilopascals the pressure grows per metre: $\Delta p / \Delta h = \rho g$.

### Vihje 2

Change kilopascals to pascals before dividing: $1\,\text{kPa} = 1000\,\text{Pa}$.

### Ratkaisu

**Given:** depths $h = 4$–$20\,\text{m}$, pressures in the downloaded file $151.7$; $196.8$; $246.6$; $296.2$ and $345.3\,\text{kPa}$, $g = 9.81\,\text{m/s}^2$. The data are simulated and include a measurement error.

**Find:** the density of the liquid $\rho$

**Principle:** In a liquid $p = p_0 + \rho g h$, so the $(h, p)$ graph is a straight line with slope $m = \rho g$ and intercept $p_0$.

**Formula:**

$$\rho = \frac{m}{g}$$

**Conversions:** The fit gives $m = 12.165\,\text{kPa/m} = 12\,165\,\text{Pa/m} = 12\,165\,\text{N/m}^3$.

**Substitution:** $\rho = \dfrac{12\,165\,\text{N/m}^3}{9.81\,\text{m/s}^2} = 1240.06\,\tfrac{\text{kg}}{\text{m}^3}$

**Answer:** $1.24\cdot 10^{3}\,\text{kg/m}^3$, three significant figures, because the pressures are given to $0.1\,\text{kPa}$ and the scatter is about $1\,\text{kPa}$.

**Reasonableness:** Dead Sea water is denser than water ($1000\,\text{kg/m}^3$), so the result has the right size. The intercept of the fit, $101.3\,\text{kPa}$, is close to atmospheric pressure, $101\,\text{kPa}$.

### Johtopäätöksen otsikko

Conclusion: how accurate is the density?

### Johtopäätöksen tehtävä

Give an error estimate for the slope and the density, and say whether the result agrees with the slider reading of $1240\,\text{kg/m}^3$, and the intercept with the known air pressure of $101\,\text{kPa}$. Justify.

### Mallivastaus

The deviations from the fitted line are $+1.70$; $-1.86$; $-0.72$; $+0.22$ and $+0.66\,\text{kPa}$, the largest $1.86\,\text{kPa}$. The sum of the squared deviations of the depths from their mean ($12\,\text{m}$) is $160\,\text{m}^2$, and its square root is $12.65\,\text{m}$. The error estimate of the slope is $\Delta m \approx \dfrac{1.86\,\text{kPa}}{12.65\,\text{m}}$, that is, about $0.15\,\text{kPa/m}$, so $\Delta\rho \approx \dfrac{150\,\text{Pa/m}}{9.81\,\text{m/s}^2} = 15\,\text{kg/m}^3$. The result is $\rho = (1.24 \pm 0.02)\cdot 10^{3}\,\text{kg/m}^3$, and the slider value $1240\,\text{kg/m}^3$ is inside this interval. The error estimate of the intercept is $\Delta p_0 \approx 1.86\,\text{kPa}\cdot\sqrt{\tfrac{1}{5} + \tfrac{12^2}{160}}$, that is, about $2.0\,\text{kPa}$, so $p_0 = 101 \pm 2\,\text{kPa}$ agrees with the air pressure of $101\,\text{kPa}$. The data support the model $p = p_0 + \rho g h$.

### Itsearvioinnin kriteerit

- I estimated the error of the slope from the deviations of the points.
- I turned that into an error of the density.
- I compared the density with the slider reading using the error limit.
- I compared the intercept with the air pressure.

## fi-easy

### Kokeen otsikko

Lisätutkimus: nesteen tiheys suoran avulla

### Johdanto

Kun mittaat vain painetta, et tiedä nesteen tiheyttä. Aseta alkutila: neste on Kuolleenmeren vettä ja mittari on $4\,\text{m}$:n syvyydessä. Kirjaa paine syvyyksillä $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ ja $20\,\text{m}$. Lataa sitten tiedosto ja avaa se Graphical Analysis Prossa. Tiedot tulevat simulaatiosta, ja tietokone on lisännyt paineisiin mittausvirheen. Sovita pisteisiin suora valinnoilla **Käyrän sovitus** ja **Lineaarinen**.

### Kysymys

Laske nesteen tiheys sovitetun suoran kulmakertoimesta. Vastaa yksikössä $\text{kg/m}^3$.

### Palaute, vastaus 12,2

Tämä on kulmakerroin yksikössä $\text{kPa/m}$. Se ei ole tiheys. Kulmakerroin on $\rho g$. Muuta se ensin yksikköön $\text{Pa/m}$ ja jaa sitten luvulla $g$.

### Palaute, vastaus 119

Kerroit kulmakertoimen luvulla $g$. Kulmakerroin on jo $\rho g$. Siksi tiheys saadaan jakamalla: $\rho = m/g$. Tässä $m$ on yksikössä $\text{Pa/m}$.

### Vihje 1

Kulmakerroin kertoo, kuinka monta kilopascalia paine kasvaa yhtä metriä kohti: $\Delta p / \Delta h = \rho g$.

### Vihje 2

Muuta kilopascalit pascaleiksi ennen jakamista: $1\,\text{kPa} = 1000\,\text{Pa}$.

### Ratkaisu

**Annettu:** syvyydet $h = 4$–$20\,\text{m}$ ja $g = 9{,}81\,\text{m/s}^2$. Ladatun tiedoston paineet ovat $151{,}7$; $196{,}8$; $246{,}6$; $296{,}2$ ja $345{,}3\,\text{kPa}$. Tiedot ovat simulaatiosta, ja niissä on mittausvirhe.

**Kysytty:** nesteen tiheys $\rho$

**Periaate:** Nesteessä $p = p_0 + \rho g h$. Siksi $(h, p)$-kuvaaja on suora. Suoran kulmakerroin on $m = \rho g$, ja vakiotermi on $p_0$.

**Kaava:**

$$\rho = \frac{m}{g}$$

**Muunnokset:** Sovitus antaa $m = 12{,}165\,\text{kPa/m} = 12\,165\,\text{Pa/m} = 12\,165\,\text{N/m}^3$.

**Sijoitus:** $\rho = \dfrac{12\,165\,\text{N/m}^3}{9{,}81\,\text{m/s}^2} = 1240{,}06\,\tfrac{\text{kg}}{\text{m}^3}$

**Vastaus:** $1{,}24\cdot 10^{3}\,\text{kg/m}^3$. Vastauksessa on kolme merkitsevää numeroa, koska paineet on annettu $0{,}1\,\text{kPa}$:n tarkkuudella. Hajonta on noin $1\,\text{kPa}$.

**Järkevyys:** Kuolleenmeren vesi on tiheämpää kuin tavallinen vesi ($1000\,\text{kg/m}^3$). Tulos on siis sopivan kokoinen. Sovituksen vakiotermi $101{,}3\,\text{kPa}$ on lähellä ilmanpainetta $101\,\text{kPa}$.

### Johtopäätöksen otsikko

Johtopäätös: kuinka tarkka tiheys on?

### Johtopäätöksen tehtävä

Arvioi, kuinka tarkka kulmakerroin ja tiheys ovat. Sano, sopivatko tulokset liukusäätimen lukemaan $1240\,\text{kg/m}^3$ ja ilmanpaineeseen $101\,\text{kPa}$. Perustele.

### Mallivastaus

Pisteet poikkeavat suorasta $+1{,}70$; $-1{,}86$; $-0{,}72$; $+0{,}22$ ja $+0{,}66\,\text{kPa}$. Suurin poikkeama on $1{,}86\,\text{kPa}$. Syvyyksien keskiarvo on $12\,\text{m}$. Syvyyksien poikkeamien neliöiden summa on $160\,\text{m}^2$, ja sen neliöjuuri on $12{,}65\,\text{m}$. Kulmakertoimen virhearvio on $\Delta m \approx \dfrac{1{,}86\,\text{kPa}}{12{,}65\,\text{m}}$ eli noin $0{,}15\,\text{kPa/m}$. Tiheyden virhearvio on siis $\Delta\rho \approx \dfrac{150\,\text{Pa/m}}{9{,}81\,\text{m/s}^2} = 15\,\text{kg/m}^3$. Tulos on $\rho = (1{,}24 \pm 0{,}02)\cdot 10^{3}\,\text{kg/m}^3$. Liukusäätimen lukema $1240\,\text{kg/m}^3$ on tällä välillä. Vakiotermin virhearvio on $\Delta p_0 \approx 1{,}86\,\text{kPa}\cdot\sqrt{\tfrac{1}{5} + \tfrac{12^2}{160}}$ eli noin $2{,}0\,\text{kPa}$. Siis $p_0 = 101 \pm 2\,\text{kPa}$ sopii ilmanpaineeseen $101\,\text{kPa}$. Tiedot tukevat mallia $p = p_0 + \rho g h$.

### Itsearvioinnin kriteerit

- Arvioin kulmakertoimen virheen pisteiden poikkeamista.
- Laskin siitä tiheyden virheen.
- Vertasin tiheyttä liukusäätimen lukemaan virherajan avulla.
- Vertasin vakiotermiä ilmanpaineeseen.
