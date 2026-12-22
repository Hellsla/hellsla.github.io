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

Neste on Kuolleenmeren vettä, ja simulaatio näyttää sen tiheyden. Tutki, saatko saman arvon pelkistä painemittauksista. Aseta alkutila: mittari on $4\,\text{m}$:n syvyydessä. Kirjaa paine syvyyksillä $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ ja $20\,\text{m}$. Lataa sitten tiedosto ja avaa se Graphical Analysis Prossa. Aineisto on simulaation tuottamaa, ja tietokone on lisännyt paineisiin mittausvirheen. Sovita pisteisiin suora valinnoilla **Käyrän sovitus** ja **Lineaarinen**.

### en

The liquid is Dead Sea water, and the simulation shows its density. Find out whether you get the same value from pressure measurements alone. Set the initial state: the gauge is at a depth of $4\,\text{m}$. Record the pressure at depths of $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ and $20\,\text{m}$. Then download the file and open it in Graphical Analysis Pro. The data come from the simulation, and the computer has added a measurement error to the pressures. Fit a straight line to the points with **Curve Fit** and **Linear**.

### fi-easy

Neste on Kuolleenmeren vettä. Simulaatio näyttää sen tiheyden. Tutki, saatko saman arvon, kun käytät vain painemittauksia. Aseta alkutila: mittari on $4\,\text{m}$:n syvyydessä. Kirjaa paine syvyyksillä $4\,\text{m}$, $8\,\text{m}$, $12\,\text{m}$, $16\,\text{m}$ ja $20\,\text{m}$. Lataa sitten tiedosto ja avaa se Graphical Analysis Prossa. Tiedot tulevat simulaatiosta, ja tietokone on lisännyt paineisiin mittausvirheen. Sovita pisteisiin suora valinnoilla **Käyrän sovitus** ja **Lineaarinen**.

## exp-3.question.prompt

### fi

Laske nesteen tiheys sovitetun suoran kulmakertoimesta ja arvioi sen virhe. Vertaa tulosta simulaation arvoon $1240\,\text{kg/m}^3$ ja selitä ero. Sopiiko suoran vakiotermi ilmanpaineeseen $101\,\text{kPa}$?

### en

Calculate the density of the liquid from the slope of the fitted line and estimate its error. Compare the result with the value in the simulation, $1240\,\text{kg/m}^3$, and explain the difference. Does the intercept of the line agree with the air pressure of $101\,\text{kPa}$?

### fi-easy

Laske nesteen tiheys sovitetun suoran kulmakertoimesta. Arvioi, kuinka suuri sen virhe on. Vertaa tulosta simulaation arvoon $1240\,\text{kg/m}^3$ ja selitä ero. Sopiiko suoran vakiotermi ilmanpaineeseen $101\,\text{kPa}$?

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

## exp-3.question.model

### fi

Ohjeen viidellä syvyydellä sovitus antaa kulmakertoimen $m = 12{,}165\,\text{kPa/m}$ ja vakiotermin $101{,}3\,\text{kPa}$. Koska $p = p_0 + \rho g h$, kulmakerroin on $m = \rho g$.

Tiheys on $\rho = \dfrac{m}{g}$. Muunnetaan $m = 12\,165\,\text{N/m}^3$, jolloin $\rho = \dfrac{12\,165\,\text{N/m}^3}{9{,}81\,\text{m/s}^2}$ eli noin $1240\,\text{kg/m}^3$.

Suurin poikkeama sovitussuorasta on $1{,}86\,\text{kPa}$, ja syvyyksien poikkeamien neliöiden summan neliöjuuri on $12{,}65\,\text{m}$. Kulmakertoimen virhe on noin $0{,}15\,\text{kPa/m}$ ja tiheyden virhe noin $15\,\text{kg/m}^3$.

Tulos $(1{,}24 \pm 0{,}02)\cdot 10^{3}\,\text{kg/m}^3$ sopii simulaation arvoon. Pisteet eivät ole täsmälleen suoralla, koska paineissa on mittausvirhe. Siksi sovitettu arvo voi poiketa simulaation arvosta. Tällä mittaussarjalla ero on paljon virherajaa pienempi, mutta toisilla syvyyksillä se voi olla suurempi.

Vakiotermin virhe on noin $2\,\text{kPa}$, joten $101 \pm 2\,\text{kPa}$ sopii ilmanpaineeseen.

### en

With the five depths of the instructions, the fit gives the slope $m = 12.165\,\text{kPa/m}$ and the intercept $101.3\,\text{kPa}$. Because $p = p_0 + \rho g h$, the slope is $m = \rho g$.

The density is $\rho = \dfrac{m}{g}$. With $m = 12\,165\,\text{N/m}^3$ we get $\rho = \dfrac{12\,165\,\text{N/m}^3}{9.81\,\text{m/s}^2}$, about $1240\,\text{kg/m}^3$.

The largest deviation from the fitted line is $1.86\,\text{kPa}$, and the square root of the sum of the squared depth deviations is $12.65\,\text{m}$. The error of the slope is about $0.15\,\text{kPa/m}$ and the error of the density about $15\,\text{kg/m}^3$.

The result $(1.24 \pm 0.02)\cdot 10^{3}\,\text{kg/m}^3$ agrees with the value in the simulation. The points are not exactly on a line because the pressures contain a measurement error. So the fitted value can differ from the value in the simulation. In this series the difference is much smaller than the error limit, but with other depths it can be larger.

The error of the intercept is about $2\,\text{kPa}$, so $101 \pm 2\,\text{kPa}$ agrees with the air pressure.

### fi-easy

Kun käytät ohjeen viittä syvyyttä, sovitus antaa kulmakertoimen $m = 12{,}165\,\text{kPa/m}$ ja vakiotermin $101{,}3\,\text{kPa}$. Koska $p = p_0 + \rho g h$, kulmakerroin on $m = \rho g$.

Tiheys on $\rho = \dfrac{m}{g}$. Muunnetaan ensin $m = 12\,165\,\text{N/m}^3$. Silloin $\rho = \dfrac{12\,165\,\text{N/m}^3}{9{,}81\,\text{m/s}^2}$ eli noin $1240\,\text{kg/m}^3$.

Suurin poikkeama suorasta on $1{,}86\,\text{kPa}$. Syvyyksien poikkeamien neliöiden summan neliöjuuri on $12{,}65\,\text{m}$. Kulmakertoimen virhe on noin $0{,}15\,\text{kPa/m}$. Tiheyden virhe on noin $15\,\text{kg/m}^3$.

Tulos $(1{,}24 \pm 0{,}02)\cdot 10^{3}\,\text{kg/m}^3$ sopii simulaation arvoon. Pisteet eivät ole tarkasti suoralla, koska paineissa on mittausvirhe. Siksi sovitettu arvo voi olla eri kuin simulaation arvo. Näissä mittauksissa ero on paljon virherajaa pienempi. Muilla syvyyksillä ero voi olla suurempi.

Vakiotermin virhe on noin $2\,\text{kPa}$. Siksi $101 \pm 2\,\text{kPa}$ sopii ilmanpaineeseen.

## exp-3.question.criteria

### fi

- Laskin tiheyden sovituksen kulmakertoimesta ja muunsin yksiköt.
- Arvioin virheen pisteiden poikkeamista.
- Vertasin tiheyttä simulaation arvoon virherajan avulla ja selitin eron.
- Vertasin vakiotermiä ilmanpaineeseen.

### en

- I calculated the density from the slope of the fit and converted the units.
- I estimated the error from the deviations of the points.
- I compared the density with the value in the simulation using the error limit and explained the difference.
- I compared the intercept with the air pressure.

### fi-easy

- Laskin tiheyden kulmakertoimesta ja muunsin yksiköt.
- Arvioin virheen pisteiden poikkeamista.
- Vertasin tiheyttä simulaation arvoon virherajan avulla ja selitin eron.
- Vertasin vakiotermiä ilmanpaineeseen.
