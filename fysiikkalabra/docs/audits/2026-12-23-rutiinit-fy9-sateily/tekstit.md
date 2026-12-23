# Uudet opiskelijalle näkyvät tekstit (fi; en ja selkosuomi samassa rakenteessa tiedostoissa content/{en,fi-easy}/FY9/rutiinit/)
Paikkamerkit {{…}} ovat arvottavia lukuja.

## fy9-r-aktiivisuus: Aktiivisuus (FY9:n sivu Rutiiniharjoitukset)

### Variantti lambda
- Tilanne (merkkiaine): Sairaalassa valmistetaan radioaktiivista merkkiainetta kuvantamista varten. Hajoamisvakio on $\lambda={{lam}}\,\text{1/s}$. Tietyllä hetkellä hajoamattomia ytimiä on $N={{N}}$.
- Tilanne (vuoto): Maanalaisen putken vuotoa etsitään lisäämällä veteen radioaktiivista merkkiainetta. Hajoamisvakio on $\lambda={{lam}}\,\text{1/s}$. Tietyllä hetkellä hajoamattomia ytimiä on $N={{N}}$.
- Tilanne (tutkimus): Tutkimuslaboratoriossa näytteeseen on syntynyt radioaktiivisia ytimiä. Hajoamisvakio on $\lambda={{lam}}\,\text{1/s}$. Tietyllä hetkellä hajoamattomia ytimiä on $N={{N}}$.
- Kysymys: Laske aktiivisuus yksikössä $\text{MBq}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{1/s}$, $N={{N}}$. Kysytty: aktiivisuus $A$ yksikössä $\text{MBq}$.
- Ratkaisu 2: **Periaate.** Aktiivisuus on hajoamisten määrä sekunnissa. Se on verrannollinen hajoamattomien ytimien määrään.
- Ratkaisu 3: **Kaava.** $A=\lambda N$
- Ratkaisu 4: **Muunnokset.** $1\,\text{Bq}=1\,\text{1/s}$ ja $1\,\text{MBq}=10^{6}\,\text{Bq}$.
- Ratkaisu 5: **Sijoitus.** $A={{lam}}\,\text{1/s}\cdot{ {{N}} }\cdot\dfrac{1\,\text{MBq}}{10^{6}\,\text{1/s}}$
- Ratkaisu 6: **Vastaus.** $A={{a}}\,\text{MBq}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $\dfrac{A}{\lambda}=\dfrac{ {{a}}\cdot10^{6}\,\text{1/s} }{ {{lam}}\,\text{1/s} }\approx{{N}}\text{.}$

### Variantti puoliintumisaika
- Tilanne (merkkiaine): Sairaalassa valmistetaan radioaktiivista merkkiainetta kuvantamista varten. Puoliintumisaika on $T_{1/2}={{T}}\,\text{h}$. Tietyllä hetkellä hajoamattomia ytimiä on $N={{N}}$.
- Tilanne (vuoto): Maanalaisen putken vuotoa etsitään lisäämällä veteen radioaktiivista merkkiainetta. Puoliintumisaika on $T_{1/2}={{T}}\,\text{h}$. Tietyllä hetkellä hajoamattomia ytimiä on $N={{N}}$.
- Tilanne (tutkimus): Tutkimuslaboratoriossa näytteeseen on syntynyt radioaktiivisia ytimiä. Puoliintumisaika on $T_{1/2}={{T}}\,\text{h}$. Tietyllä hetkellä hajoamattomia ytimiä on $N={{N}}$.
- Kysymys: Laske aktiivisuus yksikössä $\text{MBq}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $T_{1/2}={{T}}\,\text{h}$, $N={{N}}$. Kysytty: aktiivisuus $A$ yksikössä $\text{MBq}$.
- Ratkaisu 2: **Periaate.** Aktiivisuus on hajoamisten määrä sekunnissa. Se on verrannollinen hajoamattomien ytimien määrään. Hajoamisvakio saadaan puoliintumisajasta.
- Ratkaisu 3: **Kaava.** $A=\lambda N=\dfrac{\ln 2}{T_{1/2}}\,N$
- Ratkaisu 4: **Muunnokset.** $T_{1/2}={{T}}\cdot3600\,\text{s}$, $1\,\text{Bq}=1\,\text{1/s}$ ja $1\,\text{MBq}=10^{6}\,\text{Bq}$.
- Ratkaisu 5: **Sijoitus.** $A=\dfrac{ {{N}}\cdot\ln 2}{ {{T}}\cdot3600\,\text{s} }\cdot\dfrac{1\,\text{MBq}}{10^{6}\,\text{1/s}}$
- Ratkaisu 6: **Vastaus.** $A={{a}}\,\text{MBq}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $\dfrac{A\,T_{1/2}}{\ln 2}\approx{{N}}$, kun $A={{a}}\cdot10^{6}\,\text{1/s}$ ja $T_{1/2}={{T}}\cdot3600\,\text{s}$.

### Variantti ytimet
- Tilanne (merkkiaine): Sairaalassa valmistetaan radioaktiivista merkkiainetta kuvantamista varten. Tietyllä hetkellä merkkiaineen aktiivisuus on $A={{A}}\,\text{MBq}$ ja hajoamisvakio $\lambda={{lam}}\,\text{1/s}$.
- Tilanne (vuoto): Maanalaisen putken vuotoa etsitään lisäämällä veteen radioaktiivista merkkiainetta. Tietyllä hetkellä merkkiaineen aktiivisuus on $A={{A}}\,\text{MBq}$ ja hajoamisvakio $\lambda={{lam}}\,\text{1/s}$.
- Tilanne (tutkimus): Tutkimuslaboratoriossa näytteeseen on syntynyt radioaktiivisia ytimiä. Tietyllä hetkellä näytteen aktiivisuus on $A={{A}}\,\text{MBq}$ ja hajoamisvakio $\lambda={{lam}}\,\text{1/s}$.
- Kysymys: Kuinka monta hajoamatonta ydintä sillä hetkellä on?
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $A={{A}}\,\text{MBq}$, $\lambda={{lam}}\,\text{1/s}$. Kysytty: ytimien määrä $N$.
- Ratkaisu 2: **Periaate.** Aktiivisuus on hajoamisten määrä sekunnissa. Se on verrannollinen hajoamattomien ytimien määrään.
- Ratkaisu 3: **Kaava.** $A=\lambda N$, joten $N=\dfrac{A}{\lambda}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{MBq}=10^{6}\,\text{Bq}=10^{6}\,\text{1/s}$.
- Ratkaisu 5: **Sijoitus.** $N=\dfrac{ {{A}}\cdot10^{6}\,\text{1/s} }{ {{lam}}\,\text{1/s} }$
- Ratkaisu 6: **Vastaus.** $N={{a}}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $\lambda N={{lam}}\,\text{1/s}\cdot{ {{a}} }\approx{{A}}\cdot10^{6}\,\text{Bq}$.

### Palautteet väärille vastauksille
- lambda-ei-mbq: Tulos on yksikössä $\text{Bq}$. Kun vastaus halutaan megabecquereleina, jaa miljoonalla: $1\,\text{MBq}=10^{6}\,\text{Bq}$.
- lambda-jaettu: Ytimien määrä on jaettu hajoamisvakiolla. Aktiivisuus on niiden tulo: $A=\lambda N$.
- puoli-ei-ln2: Hajoamisvakiosta puuttuu $\ln 2$. Se on $\lambda=\dfrac{\ln 2}{T_{1/2}}$.
- puoli-ei-tunnit: Puoliintumisaika on vielä tunteina. Muunna se sekunneiksi: $1\,\text{h}=3600\,\text{s}$.
- puoli-nurin: Hajoamisvakio on väärin päin: se on $\lambda=\dfrac{\ln 2}{T_{1/2}}$, ei $\dfrac{T_{1/2}}{\ln 2}$.
- ytimet-ei-mbq: Aktiivisuus on vielä megabecquereleina. Muunna se: $1\,\text{MBq}=10^{6}\,\text{Bq}$.

## fy9-r-sateilyannos: Säteilyannos (FY9:n sivu Rutiiniharjoitukset)

### Variantti annos
- Tilanne (kilpirauhanen): Kilpirauhasen massa on ${{m}}\,\text{kg}$. Se absorboi säteilystä energian $E={{E}}\,\text{mJ}$.
- Tilanne (keuhkot): Keuhkojen massa on ${{m}}\,\text{kg}$. Ne absorboivat säteilystä energian $E={{E}}\,\text{mJ}$.
- Tilanne (maksa): Maksan massa on ${{m}}\,\text{kg}$. Se absorboi säteilystä energian $E={{E}}\,\text{mJ}$.
- Kysymys: Laske absorboitunut annos yksikössä $\text{mGy}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{mJ}$, $m={{m}}\,\text{kg}$. Kysytty: absorboitunut annos $D$ yksikössä $\text{mGy}$.
- Ratkaisu 2: **Periaate.** Absorboitunut annos on kudokseen jäänyt energia massaa kohti.
- Ratkaisu 3: **Kaava.** $D=\dfrac{E}{m}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{mJ}=10^{-3}\,\text{J}$ ja $1\,\text{Gy}=1\,\text{J/kg}$, joten $1\,\text{mJ/kg}=1\,\text{mGy}$.
- Ratkaisu 5: **Sijoitus.** $D=\dfrac{ {{E}}\cdot10^{-3}\,\text{J} }{ {{m}}\,\text{kg} }$
- Ratkaisu 6: **Vastaus.** $D={{a}}\,\text{mGy}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $Dm={{a}}\,\text{mGy}\cdot{{m}}\,\text{kg}\approx{{E}}\,\text{mJ}$.

### Variantti energia
- Tilanne (kilpirauhanen): Kilpirauhasen massa on ${{m}}\,\text{kg}$ ja sen absorboitunut annos on $D={{D}}\,\text{mGy}$.
- Tilanne (keuhkot): Keuhkojen massa on ${{m}}\,\text{kg}$ ja niiden absorboitunut annos on $D={{D}}\,\text{mGy}$.
- Tilanne (maksa): Maksan massa on ${{m}}\,\text{kg}$ ja sen absorboitunut annos on $D={{D}}\,\text{mGy}$.
- Kysymys: Laske absorboitunut energia yksikössä $\text{mJ}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $D={{D}}\,\text{mGy}$, $m={{m}}\,\text{kg}$. Kysytty: energia $E$ yksikössä $\text{mJ}$.
- Ratkaisu 2: **Periaate.** Absorboitunut annos on kudokseen jäänyt energia massaa kohti.
- Ratkaisu 3: **Kaava.** $D=\dfrac{E}{m}$, joten $E=Dm$
- Ratkaisu 4: **Muunnokset.** $1\,\text{mGy}=10^{-3}\,\text{J/kg}$.
- Ratkaisu 5: **Sijoitus.** $E={{D}}\cdot10^{-3}\,\text{J/kg}\cdot{{m}}\,\text{kg}$
- Ratkaisu 6: **Vastaus.** $E={{a}}\,\text{mJ}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $\dfrac{E}{m}=\dfrac{ {{a}}\,\text{mJ} }{ {{m}}\,\text{kg} }\approx{{D}}\,\text{mGy}$.

### Variantti ekvivalentti
- Tilanne (keuhkot): Radonin hajoamistuotteiden alfasäteily aiheuttaa keuhkoihin absorboituneen annoksen $D={{D}}\,\text{mGy}$. Annos on koko kudoksen keskiarvo. Alfasäteilyn painotuskerroin on $w_\text{R}={{w}}$.
- Tilanne (maksa): Elimistöön joutunut alfasäteilijä aiheuttaa maksaan absorboituneen annoksen $D={{D}}\,\text{mGy}$. Annos on koko kudoksen keskiarvo. Alfasäteilyn painotuskerroin on $w_\text{R}={{w}}$.
- Tilanne (luuydin): Luustoon kertynyt alfasäteilijä aiheuttaa luuytimeen absorboituneen annoksen $D={{D}}\,\text{mGy}$. Annos on koko kudoksen keskiarvo. Alfasäteilyn painotuskerroin on $w_\text{R}={{w}}$.
- Kysymys: Laske ekvivalenttiannos yksikössä $\text{mSv}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $D={{D}}\,\text{mGy}$, $w_\text{R}={{w}}$. Kysytty: ekvivalenttiannos $H$ yksikössä $\text{mSv}$.
- Ratkaisu 2: **Periaate.** Sama absorboitunut annos on eri säteilylajeilla eri lailla haitallinen. Painotuskerroin ottaa tämän huomioon.
- Ratkaisu 3: **Kaava.** $H=w_\text{R}D$
- Ratkaisu 4: **Muunnokset.** $w_\text{R}$ on paljas luku ja $1\,\text{Sv}=1\,\text{J/kg}$, joten $\text{mGy}$ kertaa $w_\text{R}$ antaa $\text{mSv}$.
- Ratkaisu 5: **Sijoitus.** $H={{w}}\cdot{{D}}\,\text{mGy}$
- Ratkaisu 6: **Vastaus.** $H={{a}}\,\text{mSv}$. Annoksessa on {{sn}} merkitsevää numeroa ja $w_\text{R}$ on sovittu tarkka kerroin, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $\dfrac{H}{w_\text{R}}=\dfrac{ {{a}}\,\text{mSv} }{ {{w}} }\approx{{D}}\,\text{mGy}$.

### Palautteet väärille vastauksille
- annos-kerrottu: Energia ja massa on kerrottu keskenään. Absorboitunut annos on energia massaa kohti: $D=\dfrac{E}{m}$.
- annos-muunnos: Yksikkömuunnos meni väärin: $1\,\text{mJ}=10^{-3}\,\text{J}$ ja $1\,\text{mJ/kg}=1\,\text{mGy}$, joten lukua ei tarvitse kertoa tuhannella.
- energia-jaettu: Annos on jaettu massalla. Koska $D=\dfrac{E}{m}$, energia on $E=Dm$.
- energia-nurin: Massa on jaettu annoksella. Ratkaise yhtälö $D=\dfrac{E}{m}$ energian suhteen: $E=Dm$.
- ekv-ei-painotusta: Säteilylajin painotuskerroin puuttuu. Ekvivalenttiannos on $H=w_\text{R}D$.
- ekv-nurin: Painotuskerroin on jaettu annoksella. Ekvivalenttiannos on tulo $H=w_\text{R}D$.

## fy9-r-fotonin-energia: Fotonin energia (FY9:n sivu Rutiiniharjoitukset)

### Variantti taajuus
- Tilanne (infrapuna): Infrapunalediä käyttävän kaukosäätimen lähettämän säteilyn taajuus on $f={{f}}\,\text{THz}$. Käytä arvoa $h={{h}}\,\text{J}\cdot\text{s}$.
- Tilanne (nakyva): Näkyvän valon taajuus on $f={{f}}\,\text{THz}$. Käytä arvoa $h={{h}}\,\text{J}\cdot\text{s}$.
- Tilanne (uv): Ultraviolettisäteilyn taajuus on $f={{f}}\,\text{THz}$. Käytä arvoa $h={{h}}\,\text{J}\cdot\text{s}$.
- Kysymys: Laske yhden fotonin energia yksikössä $\text{J}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $f={{f}}\,\text{THz}$, $h={{h}}\,\text{J}\cdot\text{s}$. Kysytty: fotonin energia $E$ yksikössä $\text{J}$.
- Ratkaisu 2: **Periaate.** Valo ja muu sähkömagneettinen säteily koostuu fotoneista. Fotonin energia on verrannollinen taajuuteen.
- Ratkaisu 3: **Kaava.** $E=hf$
- Ratkaisu 4: **Muunnokset.** $1\,\text{THz}=10^{12}\,\text{Hz}=10^{12}\,\text{1/s}$.
- Ratkaisu 5: **Sijoitus.** $E={{h}}\,\text{J}\cdot\text{s}\cdot{ {{f}}\cdot10^{12} }\,\text{1/s}$
- Ratkaisu 6: **Vastaus.** $E={{a}}\,\text{J}$. Taajuudessa on {{sn}} merkitsevää numeroa ja vakio $h$ on tarkempi, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $\dfrac{E}{h}=\dfrac{ {{a}}\,\text{J} }{ {{h}}\,\text{J}\cdot\text{s} }\approx{{f}}\cdot10^{12}\,\text{1/s}$.

### Variantti aallonpituus
- Tilanne (infrapuna): Infrapunasäteilyn aallonpituus tyhjiössä on $\lambda={{lam}}\,\text{nm}$. Käytä arvoja $h={{h}}\,\text{J}\cdot\text{s}$, $c={{c}}\,\text{m/s}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- Tilanne (nakyva): Näkyvän valon aallonpituus tyhjiössä on $\lambda={{lam}}\,\text{nm}$. Käytä arvoja $h={{h}}\,\text{J}\cdot\text{s}$, $c={{c}}\,\text{m/s}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- Tilanne (uv): Ultraviolettisäteilyn aallonpituus tyhjiössä on $\lambda={{lam}}\,\text{nm}$. Käytä arvoja $h={{h}}\,\text{J}\cdot\text{s}$, $c={{c}}\,\text{m/s}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- Kysymys: Laske yhden fotonin energia yksikössä $\text{eV}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$. Kysytty: fotonin energia $E$ yksikössä $\text{eV}$.
- Ratkaisu 2: **Periaate.** Fotonin energia on $E=hf$, ja tyhjiössä $c=f\lambda$.
- Ratkaisu 3: **Kaava.** $E=hf$ ja $f=\dfrac{c}{\lambda}$, joten $E=\dfrac{hc}{\lambda}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{nm}=10^{-9}\,\text{m}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- Ratkaisu 5: **Sijoitus.** $E=\dfrac{\begin{gathered} {{h}}\,\text{J}\cdot\text{s}\\ \cdot\,{{c}}\,\text{m/s} \end{gathered} }{ {{lam}}\cdot10^{-9}\,\text{m} }$, ja tulos jaetaan luvulla $1{,}602\cdot10^{-19}\,\text{J/eV}$.
- Ratkaisu 6: **Vastaus.** $E={{a}}\,\text{eV}$. Aallonpituudessa on {{sn}} merkitsevää numeroa ja vakiot ovat tarkempia, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $E\lambda={{a}}\,\text{eV}\cdot{{lam}}\,\text{nm}$ on noin $1240\,\text{eV}\cdot\text{nm}$.

### Variantti energiasta-aallonpituus
- Tilanne (infrapuna): Infrapunafotonin energia on $E={{E}}\,\text{eV}$. Käytä arvoja $h={{h}}\,\text{J}\cdot\text{s}$, $c={{c}}\,\text{m/s}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- Tilanne (nakyva): Näkyvän valon fotonin energia on $E={{E}}\,\text{eV}$. Käytä arvoja $h={{h}}\,\text{J}\cdot\text{s}$, $c={{c}}\,\text{m/s}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- Tilanne (uv): Ultraviolettifotonin energia on $E={{E}}\,\text{eV}$. Käytä arvoja $h={{h}}\,\text{J}\cdot\text{s}$, $c={{c}}\,\text{m/s}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- Kysymys: Laske säteilyn aallonpituus yksikössä $\text{nm}$.
- Ratkaisu 1: **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{eV}$. Kysytty: aallonpituus $\lambda$ yksikössä $\text{nm}$.
- Ratkaisu 2: **Periaate.** Fotonin energia on $E=hf$, ja tyhjiössä $c=f\lambda$.
- Ratkaisu 3: **Kaava.** $E=\dfrac{hc}{\lambda}$, joten $\lambda=\dfrac{hc}{E}$
- Ratkaisu 4: **Muunnokset.** $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$ ja $1\,\text{nm}=10^{-9}\,\text{m}$.
- Ratkaisu 5: **Sijoitus.** $\lambda=\dfrac{\begin{gathered} {{h}}\,\text{J}\cdot\text{s}\\ \cdot\,{{c}}\,\text{m/s} \end{gathered} }{ {{E}}\cdot1{,}602\cdot10^{-19}\,\text{J} }$, ja tulos muunnetaan nanometreiksi.
- Ratkaisu 6: **Vastaus.** $\lambda={{a}}\,\text{nm}$. Energiassa on {{sn}} merkitsevää numeroa ja vakiot ovat tarkempia, joten vastauksessa on {{sn}}.
- Ratkaisu 7: **Järkevyys.** Tarkistus: $E\lambda={{E}}\,\text{eV}\cdot{{a}}\,\text{nm}$ on noin $1240\,\text{eV}\cdot\text{nm}$.

### Palautteet väärille vastauksille
- taajuus-ei-thz: Taajuus on vielä terahertseinä. Muunna se: $1\,\text{THz}=10^{12}\,\text{Hz}$.
- taajuus-nurin: Taajuus on jaettu Planckin vakiolla. Fotonin energia on tulo $E=hf$.
- aallon-jouleina: Tulos on jouleina. Muunna se elektronivolteiksi jakamalla: $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- aallon-nurin: Yhtälö on väärin päin. Fotonin energia on $E=\dfrac{hc}{\lambda}$: aallonpituus on nimittäjässä.
- energiasta-ei-ev: Energia on vielä elektronivoltteina. Muunna se jouleiksi: $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- energiasta-nurin: Yhtälö on väärin päin. Ratkaise $E=\dfrac{hc}{\lambda}$ aallonpituuden suhteen: $\lambda=\dfrac{hc}{E}$.
