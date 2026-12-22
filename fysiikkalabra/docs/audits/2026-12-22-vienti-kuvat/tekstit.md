# 52.2: fy3-4 koe 3 (exp-3), uudet opiskelijalle näkyvät tekstit sanatarkasti

Odottavat opettajan hyväksyntää.

## exp-3.title

### fi

Lisätutkimus: saatko tiheyden mittausdatasta?

### en

Extra investigation: can you get the density from measurement data?

### fi-easy

Lisätutkimus: saatko tiheyden mittauksista?

## exp-3.intro

### fi

Liukusäädin kertoo nesteen tiheyden. Neste on Kuolleenmeren vettä. Tutki, antaako mittausaineisto saman tiheyden, kun paineissa on mittausvirhettä. Aseta alkutila: mittari on $4\,\text{m}$:n syvyydessä. Kirjaa paine syvyyksillä $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ ja $20\,\text{m}$. Lataa sitten tiedosto ja avaa se Graphical Analysis Prossa. Aineisto on simulaation tuottamaa, ja tietokone on lisännyt paineisiin mittausvirheen. Tiedoston jokaisen paineen epävarmuus on $\pm 2\,\text{kPa}$. Sovita pisteisiin suora valinnoilla **Käyrän sovitus** ja **Lineaarinen**.

### en

The slider tells you the density of the liquid. The liquid is Dead Sea water. Find out whether measurement data give the same density when the pressures contain measurement error. Set the initial state: the gauge is at a depth of $4\,\text{m}$. Record the pressure at depths of $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ and $20\,\text{m}$. Then download the file and open it in Graphical Analysis Pro. The data come from the simulation, and the computer has added a measurement error to the pressures. Each pressure in the file has an uncertainty of $\pm 2\,\text{kPa}$. Fit a straight line to the points with **Curve Fit** and **Linear**.

### fi-easy

Liukusäädin kertoo nesteen tiheyden. Neste on Kuolleenmeren vettä. Paineissa on mittausvirhettä. Tutki, saatko mittauksista silti saman tiheyden. Aseta alkutila: mittari on $4\,\text{m}$:n syvyydessä. Kirjaa paine syvyyksillä $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ ja $20\,\text{m}$. Lataa sitten tiedosto ja avaa se Graphical Analysis Prossa. Tiedot tulevat simulaatiosta, ja tietokone on lisännyt paineisiin mittausvirheen. Tiedoston jokaisen paineen epävarmuus on $\pm 2\,\text{kPa}$. Sovita pisteisiin suora valinnoilla **Käyrän sovitus** ja **Lineaarinen**.

## exp-3.question.prompt

### fi

Minkä tiheyden sovitetun suoran kulmakerroin antaa? Arvioi tiheyden epävarmuus jyrkimmän ja loivimman suoran avulla. Antaako aineisto saman tiheyden kuin liukusäädin? Sopiiko vakiotermi ilmanpaineeseen $101\,\text{kPa}$?

### en

What density does the slope of the fitted line give? Estimate the uncertainty of the density with the steepest and shallowest lines. Do the data give the same density as the slider? Does the intercept agree with the air pressure of $101\,\text{kPa}$?

### fi-easy

Minkä tiheyden saat sovitetun suoran kulmakertoimesta? Arvioi tiheyden epävarmuus jyrkimmän ja loivimman suoran avulla. Saatko saman tiheyden kuin liukusäädin näyttää? Sopiiko vakiotermi ilmanpaineeseen $101\,\text{kPa}$?

## exp-3.question.hints[0]

### fi

Kulmakerroin kertoo, kuinka monta kilopascalia paine kasvaa metriä kohti: $\Delta p / \Delta h = \rho g$.

### en

The slope tells how many kilopascals the pressure grows per metre: $\Delta p / \Delta h = \rho g$.

### fi-easy

Kulmakerroin kertoo, kuinka monta kilopascalia paine kasvaa yhtä metriä kohti: $\Delta p / \Delta h = \rho g$.

## exp-3.question.hints[1]

### fi

Muuta kilopascalit pascaleiksi ennen jakamista: $1\,\text{kPa} = 1000\,\text{Pa}$.

### en

Change kilopascals to pascals before dividing: $1\,\text{kPa} = 1000\,\text{Pa}$.

### fi-easy

Muuta kilopascalit pascaleiksi ennen jakamista: $1\,\text{kPa} = 1000\,\text{Pa}$.

## exp-3.question.hints[2]

### fi

Jyrkin ja loivin suora kulkevat vielä jokaisen $\pm 2\,\text{kPa}$:n epävarmuusjanan kautta. Tiheyden epävarmuus on puolet niiden antamien tiheyksien erotuksesta.

### en

The steepest and shallowest lines still pass through every $\pm 2\,\text{kPa}$ uncertainty bar. The uncertainty of the density is half the difference of the densities they give.

### fi-easy

Jyrkin ja loivin suora kulkevat vielä jokaisen $\pm 2\,\text{kPa}$:n epävarmuusjanan kautta. Tiheyden epävarmuus on puolet näiden kahden tiheyden erotuksesta.

## exp-3.question.model

### fi

Ohjeen viidellä syvyydellä parhaan suoran kulmakerroin on $k = 12{,}165\,\text{kPa/m}$ ja vakiotermi $101{,}3\,\text{kPa}$. Koska $p = p_0 + \rho g h$, kulmakerroin on $k = \rho g$. Muunnos: $k = 12\,165\,\text{Pa/m} = 12\,165\,\text{N/m}^3$. Tiheys on $\rho = \dfrac{k}{g}$, eli $\rho = \dfrac{12\,165\,\text{N/m}^3}{9{,}81\,\text{m/s}^2}$, noin $1240\,\text{kg/m}^3$.

Jyrkin suora, joka vielä kulkee jokaisen epävarmuusjanan kautta, koskettaa janojen päitä syvyyksillä $4\,\text{m}$ ja $8\,\text{m}$. Sen kulmakerroin on $12{,}275\,\text{kPa/m}$. Loivin koskettaa niitä syvyyksillä $8\,\text{m}$ ja $20\,\text{m}$, ja sen kulmakerroin on $12{,}042\,\text{kPa/m}$.

Näitä vastaavat tiheydet ovat $1251\,\text{kg/m}^3$ ja $1227\,\text{kg/m}^3$. Epävarmuus on puolet välistä: $\Delta\rho = (1251 - 1227)/2$ eli $12\,\text{kg/m}^3$.

Tulos on $(1{,}24 \pm 0{,}01)\cdot 10^{3}\,\text{kg/m}^3$. Liukusäätimen $1240\,\text{kg/m}^3$ on tällä välillä, joten aineisto antaa saman tiheyden. Pisteet eivät ole täsmälleen suoralla, koska paineissa on mittausvirhe. Toisilla syvyyksillä ero liukusäätimen arvoon voi olla suurempi.

Jyrkimmän suoran vakiotermi on $100{,}6\,\text{kPa}$ ja loivimman $102{,}5\,\text{kPa}$. Ilmanpaine $101\,\text{kPa}$ on niiden välissä.

### en

With the five depths of the instructions, the best line has the slope $k = 12.165\,\text{kPa/m}$ and the intercept $101.3\,\text{kPa}$. Because $p = p_0 + \rho g h$, the slope is $k = \rho g$. Converted, $k = 12\,165\,\text{Pa/m} = 12\,165\,\text{N/m}^3$. The density is $\rho = \dfrac{k}{g}$, that is, $\rho = \dfrac{12\,165\,\text{N/m}^3}{9.81\,\text{m/s}^2}$, about $1240\,\text{kg/m}^3$.

The steepest line that still passes through every uncertainty bar touches the ends of the bars at depths of $4\,\text{m}$ and $8\,\text{m}$. Its slope is $12.275\,\text{kPa/m}$. The shallowest one touches them at depths of $8\,\text{m}$ and $20\,\text{m}$, and its slope is $12.042\,\text{kPa/m}$.

The corresponding densities are $1251\,\text{kg/m}^3$ and $1227\,\text{kg/m}^3$. The uncertainty is half of the interval: $\Delta\rho = (1251 - 1227)/2$, that is, $12\,\text{kg/m}^3$.

The result is $(1.24 \pm 0.01)\cdot 10^{3}\,\text{kg/m}^3$. The slider value $1240\,\text{kg/m}^3$ is inside this interval, so the data give the same density. The points are not exactly on a line because the pressures contain a measurement error. With other depths the difference from the slider value can be larger.

The intercept of the steepest line is $100.6\,\text{kPa}$ and that of the shallowest one $102.5\,\text{kPa}$. The air pressure $101\,\text{kPa}$ lies between them.

### fi-easy

Kun käytät ohjeen viittä syvyyttä, parhaan suoran kulmakerroin on $k = 12{,}165\,\text{kPa/m}$ ja vakiotermi $101{,}3\,\text{kPa}$. Koska $p = p_0 + \rho g h$, kulmakerroin on $k = \rho g$. Muunnos: $k = 12\,165\,\text{Pa/m} = 12\,165\,\text{N/m}^3$. Tiheys on $\rho = \dfrac{k}{g}$, eli $\rho = \dfrac{12\,165\,\text{N/m}^3}{9{,}81\,\text{m/s}^2}$, noin $1240\,\text{kg/m}^3$.

Jyrkin suora kulkee vielä jokaisen epävarmuusjanan kautta. Se koskettaa janojen päitä syvyyksillä $4\,\text{m}$ ja $8\,\text{m}$. Sen kulmakerroin on $12{,}275\,\text{kPa/m}$. Loivin suora koskettaa janojen päitä syvyyksillä $8\,\text{m}$ ja $20\,\text{m}$. Sen kulmakerroin on $12{,}042\,\text{kPa/m}$.

Näistä saadaan tiheydet $1251\,\text{kg/m}^3$ ja $1227\,\text{kg/m}^3$. Epävarmuus on puolet välistä: $\Delta\rho = (1251 - 1227)/2$ eli $12\,\text{kg/m}^3$.

Tulos on $(1{,}24 \pm 0{,}01)\cdot 10^{3}\,\text{kg/m}^3$. Liukusäätimen arvo $1240\,\text{kg/m}^3$ on tällä välillä. Siis mittaukset antavat saman tiheyden. Pisteet eivät ole tarkasti suoralla, koska paineissa on mittausvirhe. Muilla syvyyksillä ero liukusäätimen arvoon voi olla suurempi.

Jyrkimmän suoran vakiotermi on $100{,}6\,\text{kPa}$ ja loivimman $102{,}5\,\text{kPa}$. Ilmanpaine $101\,\text{kPa}$ on niiden välissä.

## exp-3.question.criteria

### fi

- Laskin tiheyden sovitetun suoran kulmakertoimesta ja muunsin yksiköt.
- Arvioin epävarmuuden jyrkimmän ja loivimman suoran avulla.
- Vertasin tiheyttä liukusäätimen arvoon epävarmuuden avulla.
- Vertasin vakiotermiä ilmanpaineeseen.

### en

- I calculated the density from the slope of the fitted line and converted the units.
- I estimated the uncertainty with the steepest and shallowest lines.
- I compared the density with the slider value using the uncertainty.
- I compared the intercept with the air pressure.

### fi-easy

- Laskin tiheyden kulmakertoimesta ja muunsin yksiköt.
- Arvioin epävarmuuden jyrkimmän ja loivimman suoran avulla.
- Vertasin tiheyttä liukusäätimen arvoon epävarmuuden avulla.
- Vertasin vakiotermiä ilmanpaineeseen.
