# FY3:n rutiiniharjoitukset: tekstit hyväksyttäväksi (työjono 103.3, vaihe 2)

Yhdeksän pohjaa, kolme kieltä. Jokaisesta variantista näytetään yksi generaattorin poimima esimerkki: tehtävä, vastaus, ratkaisun seitsemän vaihetta ja virhepalautteet. Muut luvut vaihtuvat arvonnassa, teksti pysyy samana. Muiden kontekstien tilanne on lueteltu erikseen. Katselmointien korjaukset voivat vielä muuttaa tekstejä.

Puuttuvat tyypit (odottavat generaattorin yksiköitä): sekoituksen loppulämpötila (°C), suhteellinen kosteus (%), voimalaitoksen energiaketju (MWh, %) ja U-arvon energiavariantti (kWh).

## 1. Työ kuvaajasta (`fy3-r-tyo-kuvaajasta`)

### Variantti `tyo`, vastaus 171 J

![kuva](../../../assets/pics/fy3/rutiini-tyo-kuvaaja.png)

Virhearvot: `alku` 203; `loppu` 81,0

**suomi** · Työ kuvaajasta

Laatikkoa työnnetään liikkeen suuntaisella voimalla, jonka suuruus on kuvassa. Laatikko siirtyy lähtöpaikasta matkan $s=8{,}10\,\text{m}$. Kuinka suuren työn voima tekee tällä matkalla? Anna vastaus jouleina.

- tilanne `kelkka`: Kelkkaa vedetään liikkeen suuntaisella voimalla, jonka suuruus on kuvassa. Kelkka kulkee lähtöpaikasta matkan $s=8{,}32\,\text{m}$.
- tilanne `reki`: Rekeä vedetään liikkeen suuntaisella voimalla, jonka suuruus on kuvassa. Reki liikkuu lähtöpaikasta matkan $s=8{,}01\,\text{m}$.

1. **Annettu ja kysytty.** Kuvasta $F_1=25\,\text{N}$ välillä $0$–$6\,\text{m}$ ja $F_2=10\,\text{N}$ sen jälkeen. Matka on $s=8{,}10\,\text{m}$. Kysytty: työ $W$.
2. **Periaate.** Työ on $(s,F)$-kuvaajan alle jäävä pinta-ala. Voima muuttuu, joten ala lasketaan kahtena suorakulmiona.
3. **Kaava.** $W=F_1 s_1+F_2(s-s_1)$, missä $s_1=6\,\text{m}$.
4. **Muunnokset.** Ei muunnoksia: voimat ovat newtoneina ja matkat metreinä.
5. **Sijoitus.** $W=25\,\text{N}\cdot 6\,\text{m}+10\,\text{N}\cdot(8{,}10\,\text{m}-6\,\text{m})$
6. **Vastaus.** $W\approx 171\,\text{J}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Työ on suurempi kuin ensimmäisen osan $150\,\text{J}$ mutta pienempi kuin $25\,\text{N}$:n voima tekisi koko matkalla.

Kuvan vaihtoehtoinen teksti: Voiman F kuvaaja matkan s funktiona: voima on 25 newtonia välillä 0–6 metriä ja 10 newtonia välillä 6–10 metriä.

- palaute `alku`: Käytit alkuosan voimaa koko matkalle. Voima muuttuu kohdassa $6\,\text{m}$, joten laske kumpikin osa erikseen.
- palaute `loppu`: Käytit loppuosan voimaa koko matkalle. Voima on alussa suurempi, joten laske kumpikin osa erikseen.

**englanti** · Work from a graph

A box is pushed with a force along the motion, shown in the graph. The box moves $s=8.10\,\text{m}$ from the start. How much work does the force do over this distance? Give the answer in joules.

- tilanne `kelkka`: A sledge is pulled with a force along the motion, shown in the graph. The sledge travels $s=8.32\,\text{m}$ from the start.
- tilanne `reki`: A sleigh is pulled with a force along the motion, shown in the graph. The sleigh moves $s=8.01\,\text{m}$ from the start.

1. **Given and asked.** From the graph $F_1=25\,\text{N}$ from $0$ to $6\,\text{m}$ and $F_2=10\,\text{N}$ after that. The distance is $s=8.10\,\text{m}$. Asked: the work $W$.
2. **Principle.** Work is the area under the $(s,F)$ graph. The force changes, so the area is two rectangles.
3. **Equation.** $W=F_1 s_1+F_2(s-s_1)$, where $s_1=6\,\text{m}$.
4. **Conversions.** None: forces are in newtons and distances in metres.
5. **Substitution.** $W=25\,\text{N}\cdot 6\,\text{m}+10\,\text{N}\cdot(8.10\,\text{m}-6\,\text{m})$
6. **Answer.** $W\approx 171\,\text{J}$ (three significant figures).
7. **Check.** The work is more than the first part's $150\,\text{J}$ but less than a $25\,\text{N}$ force would do over the whole distance.

Kuvan vaihtoehtoinen teksti: Graph of the force F against the distance s: the force is 25 newtons from 0 to 6 metres and 10 newtons from 6 to 10 metres.

- palaute `alku`: You used the first force over the whole distance. The force changes at $6\,\text{m}$, so treat each part separately.
- palaute `loppu`: You used the last force over the whole distance. The force is larger at the start, so treat each part separately.

**selkosuomi** · Työ kuvaajasta

Laatikkoa työnnetään eteenpäin. Voima on liikkeen suuntainen. Kuva näyttää työntävän voiman. Laatikko liikkuu alusta matkan $s=8{,}10\,\text{m}$. Kuinka suuren työn voima tekee? Anna vastaus jouleina.

- tilanne `kelkka`: Kelkkaa vedetään eteenpäin. Voima on liikkeen suuntainen. Kuva näyttää vetävän voiman. Kelkka kulkee alusta matkan $s=8{,}32\,\text{m}$.
- tilanne `reki`: Rekeä vedetään eteenpäin. Voima on liikkeen suuntainen. Kuva näyttää vetävän voiman. Reki liikkuu alusta matkan $s=8{,}01\,\text{m}$.

1. **Annettu ja kysytty.** Kuvasta: $F_1=25\,\text{N}$, kun matka on $0$–$6\,\text{m}$. Sen jälkeen $F_2=10\,\text{N}$. Matka on $s=8{,}10\,\text{m}$. Kysytään työ $W$.
2. **Periaate.** Työ on $(s,F)$-kuvaajan alle jäävä pinta-ala. Voima muuttuu, joten laske kaksi suorakulmiota.
3. **Kaava.** $W=F_1 s_1+F_2(s-s_1)$. Tässä $s_1=6\,\text{m}$.
4. **Muunnokset.** Muunnoksia ei tarvita.
5. **Sijoitus.** $W=25\,\text{N}\cdot 6\,\text{m}+10\,\text{N}\cdot(8{,}10\,\text{m}-6\,\text{m})$
6. **Vastaus.** $W\approx 171\,\text{J}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Työ on yli $150\,\text{J}$, mutta vähemmän kuin $25\,\text{N}$:n voima tekisi koko matkalla.

Kuvan vaihtoehtoinen teksti: Kuvaaja: voima F ja matka s. Voima on 25 newtonia, kun matka on 0–6 metriä. Voima on 10 newtonia, kun matka on 6–10 metriä.

- palaute `alku`: Käytit alun voimaa koko matkalle. Voima muuttuu kohdassa $6\,\text{m}$. Laske kumpikin osa erikseen.
- palaute `loppu`: Käytit lopun voimaa koko matkalle. Alussa voima on suurempi. Laske kumpikin osa erikseen.

### Variantti `matka`, vastaus 8,19 m

![kuva](../../../assets/pics/fy3/rutiini-tyo-kuvaaja.png)

Virhearvot: `alku` 6,88; `loppu` 17,2

**suomi** · Työ kuvaajasta

Laatikkoa työnnetään liikkeen suuntaisella voimalla, jonka suuruus on kuvassa. Voima on tehnyt lähtöpaikasta alkaen työn $W=171{,}9\,\text{J}$. Kuinka pitkä matka on kuljettu? Anna vastaus metreinä.

- tilanne `kelkka`: Kelkkaa vedetään liikkeen suuntaisella voimalla, jonka suuruus on kuvassa. Voima on tehnyt lähtöpaikasta alkaen työn $W=173{,}1\,\text{J}$.
- tilanne `reki`: Rekeä vedetään liikkeen suuntaisella voimalla, jonka suuruus on kuvassa. Voima on tehnyt lähtöpaikasta alkaen työn $W=172{,}6\,\text{J}$.

1. **Annettu ja kysytty.** Kuvasta $F_1=25\,\text{N}$ välillä $0$–$6\,\text{m}$ ja $F_2=10\,\text{N}$ sen jälkeen. Työ on $W=171{,}9\,\text{J}$. Kysytty: matka $s$.
2. **Periaate.** Työ on kuvaajan alle jäävä pinta-ala. Ensimmäisen osan työ on $150\,\text{J}$, joten loput työstä tehdään voimalla $F_2$.
3. **Kaava.** $W=F_1 s_1+F_2(s-s_1)$, josta $s=s_1+\dfrac{W-F_1 s_1}{F_2}$.
4. **Muunnokset.** Ei muunnoksia: $\text{J}/\text{N}=\text{m}$.
5. **Sijoitus.** $s=6\,\text{m}+\dfrac{171{,}9\,\text{J}-25\,\text{N}\cdot 6\,\text{m}}{10\,\text{N}}$
6. **Vastaus.** $s\approx 8{,}19\,\text{m}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Matka on yli $6\,\text{m}$, koska työ on yli $150\,\text{J}$, ja enintään $10\,\text{m}$.

Kuvan vaihtoehtoinen teksti: Voiman F kuvaaja matkan s funktiona: voima on 25 newtonia välillä 0–6 metriä ja 10 newtonia välillä 6–10 metriä.

- palaute `alku`: Käytit alkuosan voimaa koko matkalle. Voima muuttuu kohdassa $6\,\text{m}$, joten laske kumpikin osa erikseen.
- palaute `loppu`: Käytit loppuosan voimaa koko matkalle. Voima on alussa suurempi, joten laske kumpikin osa erikseen.

**englanti** · Work from a graph

A box is pushed with a force along the motion, shown in the graph. Since the start the force has done work $W=171.9\,\text{J}$. How far has it travelled? Give the answer in metres.

- tilanne `kelkka`: A sledge is pulled with a force along the motion, shown in the graph. Since the start the force has done work $W=173.1\,\text{J}$.
- tilanne `reki`: A sleigh is pulled with a force along the motion, shown in the graph. Since the start the force has done work $W=172.6\,\text{J}$.

1. **Given and asked.** From the graph $F_1=25\,\text{N}$ from $0$ to $6\,\text{m}$ and $F_2=10\,\text{N}$ after that. The work is $W=171.9\,\text{J}$. Asked: the distance $s$.
2. **Principle.** Work is the area under the graph. The first part does $150\,\text{J}$, so the rest of the work is done by the force $F_2$.
3. **Equation.** $W=F_1 s_1+F_2(s-s_1)$, so $s=s_1+\dfrac{W-F_1 s_1}{F_2}$.
4. **Conversions.** None: $\text{J}/\text{N}=\text{m}$.
5. **Substitution.** $s=6\,\text{m}+\dfrac{171.9\,\text{J}-25\,\text{N}\cdot 6\,\text{m}}{10\,\text{N}}$
6. **Answer.** $s\approx 8.19\,\text{m}$ (three significant figures).
7. **Check.** The distance is over $6\,\text{m}$ because the work is over $150\,\text{J}$, and at most $10\,\text{m}$.

Kuvan vaihtoehtoinen teksti: Graph of the force F against the distance s: the force is 25 newtons from 0 to 6 metres and 10 newtons from 6 to 10 metres.

- palaute `alku`: You used the first force over the whole distance. The force changes at $6\,\text{m}$, so treat each part separately.
- palaute `loppu`: You used the last force over the whole distance. The force is larger at the start, so treat each part separately.

**selkosuomi** · Työ kuvaajasta

Laatikkoa työnnetään eteenpäin. Voima on liikkeen suuntainen. Kuva näyttää työntävän voiman. Voima on tehnyt alusta lähtien työn $W=171{,}9\,\text{J}$. Kuinka pitkä matka on kuljettu? Anna vastaus metreinä.

- tilanne `kelkka`: Kelkkaa vedetään eteenpäin. Voima on liikkeen suuntainen. Kuva näyttää vetävän voiman. Voima on tehnyt alusta lähtien työn $W=173{,}1\,\text{J}$.
- tilanne `reki`: Rekeä vedetään eteenpäin. Voima on liikkeen suuntainen. Kuva näyttää vetävän voiman. Voima on tehnyt alusta lähtien työn $W=172{,}6\,\text{J}$.

1. **Annettu ja kysytty.** Kuvasta: $F_1=25\,\text{N}$, kun matka on $0$–$6\,\text{m}$. Sen jälkeen $F_2=10\,\text{N}$. Työ on $W=171{,}9\,\text{J}$. Kysytään matka $s$.
2. **Periaate.** Työ on kuvaajan alle jäävä pinta-ala. Ensimmäinen osa on $150\,\text{J}$. Loput työstä tekee voima $F_2$.
3. **Kaava.** $W=F_1 s_1+F_2(s-s_1)$. Ratkaise matka: $s=s_1+\dfrac{W-F_1 s_1}{F_2}$.
4. **Muunnokset.** Muunnoksia ei tarvita: $\text{J}/\text{N}=\text{m}$.
5. **Sijoitus.** $s=6\,\text{m}+\dfrac{171{,}9\,\text{J}-25\,\text{N}\cdot 6\,\text{m}}{10\,\text{N}}$
6. **Vastaus.** $s\approx 8{,}19\,\text{m}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Matka on yli $6\,\text{m}$, koska työ on yli $150\,\text{J}$. Matka on enintään $10\,\text{m}$.

Kuvan vaihtoehtoinen teksti: Kuvaaja: voima F ja matka s. Voima on 25 newtonia, kun matka on 0–6 metriä. Voima on 10 newtonia, kun matka on 6–10 metriä.

- palaute `alku`: Käytit alun voimaa koko matkalle. Voima muuttuu kohdassa $6\,\text{m}$. Laske kumpikin osa erikseen.
- palaute `loppu`: Käytit lopun voimaa koko matkalle. Alussa voima on suurempi. Laske kumpikin osa erikseen.

## 2. Kokonaispaine syvyydessä (`fy3-r-kokonaispaine`)

### Variantti `paine`, vastaus 120 kPa

Virhearvot: `ilman-p0` 20,9; `muunnos` 21000

**suomi** · Kokonaispaine syvyydessä

Sukeltaja on meressä, jonka veden tiheys on $\rho=1030\,\text{kg/m}^3$. Ilmanpaine nesteen pinnalla on $p_0=99{,}0\,\text{kPa}$. Tarkastellaan kohtaa, jonka syvyys on $h=2{,}07\,\text{m}$. Kuinka suuri paine tässä kohdassa on? Anna vastaus kilopascaleina.

- tilanne `jarvi`: Sukeltaja on järvessä, jonka veden tiheys on $\rho=1000\,\text{kg/m}^3$. Ilmanpaine nesteen pinnalla on $p_0=99{,}2\,\text{kPa}$. Tarkastellaan kohtaa, jonka syvyys on $h=19{,}7\,\text{m}$.
- tilanne `sailio`: Avoimessa säiliössä on glyserolia, jonka tiheys on $\rho=1260\,\text{kg/m}^3$. Ilmanpaine nesteen pinnalla on $p_0=99{,}0\,\text{kPa}$. Tarkastellaan kohtaa, jonka syvyys on $h=6{,}60\,\text{m}$.

1. **Annettu ja kysytty.** $\rho=1030\,\text{kg/m}^3$, $p_0=99{,}0\,\text{kPa}$, $h=2{,}07\,\text{m}$. Kysytty: paine $p$.
2. **Periaate.** Paine syvyydessä on pinnan ilmanpaine ja nesteen hydrostaattinen paine yhteensä.
3. **Kaava.** $p=p_0+\rho g h$.
4. **Muunnokset.** $p_0=99{,}0\,\text{kPa}$ muutetaan pascaleiksi kertomalla luvulla $1000$, ja lopuksi tulos ilmoitetaan kilopascaleina.
5. **Sijoitus.** $p=99{,}0\cdot10^{3}\,\text{Pa}+1030\,\text{kg/m}^3\cdot 9{,}81\,\text{m/s}^2\cdot 2{,}07\,\text{m}$
6. **Vastaus.** $p\approx 120\,\text{kPa}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Paine on suurempi kuin ilmanpaine pinnalla, ja se kasvaa noin $10$–$12\,\text{kPa}$ metriä kohti.

- palaute `ilman-p0`: Laskit vain nesteen aiheuttaman paineen. Pinnalla vaikuttaa jo ilmanpaine, joka kuuluu mukaan kokonaispaineeseen.
- palaute `muunnos`: Lisäsit pascaleina olevan paineen kilopascaleina olevaan ilmanpaineeseen. Muuta paineet samaan yksikköön ennen yhteenlaskua.

**englanti** · Total pressure at depth

A diver is in the sea, whose water has the density $\rho=1030\,\text{kg/m}^3$. The air pressure on the surface is $p_0=99.0\,\text{kPa}$. Consider a point at the depth $h=2.07\,\text{m}$. What is the pressure at this point? Give the answer in kilopascals.

- tilanne `jarvi`: A diver is in a lake whose water has the density $\rho=1000\,\text{kg/m}^3$. The air pressure on the surface is $p_0=99.2\,\text{kPa}$. Consider a point at the depth $h=19.7\,\text{m}$.
- tilanne `sailio`: An open tank holds glycerol with the density $\rho=1260\,\text{kg/m}^3$. The air pressure on the surface is $p_0=99.0\,\text{kPa}$. Consider a point at the depth $h=6.60\,\text{m}$.

1. **Given and asked.** $\rho=1030\,\text{kg/m}^3$, $p_0=99.0\,\text{kPa}$, $h=2.07\,\text{m}$. Asked: the pressure $p$.
2. **Principle.** The pressure at depth is the air pressure on the surface plus the hydrostatic pressure of the liquid.
3. **Equation.** $p=p_0+\rho g h$.
4. **Conversions.** $p_0=99.0\,\text{kPa}$ is changed to pascals by multiplying by $1000$, and the result is given in kilopascals.
5. **Substitution.** $p=99.0\cdot10^{3}\,\text{Pa}+1030\,\text{kg/m}^3\cdot 9.81\,\text{m/s}^2\cdot 2.07\,\text{m}$
6. **Answer.** $p\approx 120\,\text{kPa}$ (three significant figures).
7. **Check.** The pressure is more than the air pressure on the surface and rises by about $10$–$12\,\text{kPa}$ per metre.

- palaute `ilman-p0`: You calculated only the pressure of the liquid. The air pressure already acts on the surface and belongs to the total pressure.
- palaute `muunnos`: You added a pressure in pascals to the air pressure in kilopascals. Change the pressures to the same unit before adding.

**selkosuomi** · Kokonaispaine syvyydessä

Sukeltaja on meressä. Veden tiheys on $\rho=1030\,\text{kg/m}^3$. Ilmanpaine pinnalla on $p_0=99{,}0\,\text{kPa}$. Kohdan syvyys on $h=2{,}07\,\text{m}$. Kuinka suuri paine kohdassa on? Anna vastaus kilopascaleina.

- tilanne `jarvi`: Sukeltaja on järvessä. Veden tiheys on $\rho=1000\,\text{kg/m}^3$. Ilmanpaine pinnalla on $p_0=99{,}2\,\text{kPa}$. Kohdan syvyys on $h=19{,}7\,\text{m}$.
- tilanne `sailio`: Säiliö on auki. Siinä on glyserolia. Sen tiheys on $\rho=1260\,\text{kg/m}^3$. Ilmanpaine pinnalla on $p_0=99{,}0\,\text{kPa}$. Kohdan syvyys on $h=6{,}60\,\text{m}$.

1. **Annettu ja kysytty.** $\rho=1030\,\text{kg/m}^3$, $p_0=99{,}0\,\text{kPa}$, $h=2{,}07\,\text{m}$. Kysytään paine $p$.
2. **Periaate.** Paine syvällä on ilmanpaine ja nesteen paine yhteensä. Nesteen paine on hydrostaattinen paine.
3. **Kaava.** $p=p_0+\rho g h$.
4. **Muunnokset.** $p_0=99{,}0\,\text{kPa}$ muutetaan pascaleiksi: kerro luvulla $1000$. Vastaus annetaan kilopascaleina.
5. **Sijoitus.** $p=99{,}0\cdot10^{3}\,\text{Pa}+1030\,\text{kg/m}^3\cdot 9{,}81\,\text{m/s}^2\cdot 2{,}07\,\text{m}$
6. **Vastaus.** $p\approx 120\,\text{kPa}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Paine on suurempi kuin ilmanpaine pinnalla. Se kasvaa noin $10$–$12\,\text{kPa}$ metriä kohti.

- palaute `ilman-p0`: Laskit vain nesteen paineen. Myös ilmanpaine kuuluu koko paineeseen.
- palaute `muunnos`: Lisäsit pascalit kilopascaleihin. Muuta paineet samaan yksikköön ennen yhteenlaskua.

### Variantti `syvyys`, vastaus 19,0 m

Virhearvot: `koko-paine` 28,8; `lisatty` 38,6

**suomi** · Kokonaispaine syvyydessä

Sukeltaja on meressä, jonka veden tiheys on $\rho=1030\,\text{kg/m}^3$. Ilmanpaine nesteen pinnalla on $p_0=99{,}1\,\text{kPa}$. Painemittari näyttää kokonaispaineen $p=291\,\text{kPa}$. Kuinka syvällä mittari on? Anna vastaus metreinä.

- tilanne `jarvi`: Sukeltaja on järvessä, jonka veden tiheys on $\rho=1000\,\text{kg/m}^3$. Ilmanpaine nesteen pinnalla on $p_0=98{,}9\,\text{kPa}$. Painemittari näyttää kokonaispaineen $p=303\,\text{kPa}$.
- tilanne `sailio`: Avoimessa säiliössä on glyserolia, jonka tiheys on $\rho=1260\,\text{kg/m}^3$. Ilmanpaine nesteen pinnalla on $p_0=99{,}2\,\text{kPa}$. Painemittari näyttää kokonaispaineen $p=216\,\text{kPa}$.

1. **Annettu ja kysytty.** $\rho=1030\,\text{kg/m}^3$, $p_0=99{,}1\,\text{kPa}$, $p=291\,\text{kPa}$. Kysytty: syvyys $h$.
2. **Periaate.** Kokonaispaineesta vähennetään pinnan ilmanpaine, jolloin jäljelle jää hydrostaattinen paine.
3. **Kaava.** $p=p_0+\rho g h$, josta $h=\dfrac{p-p_0}{\rho g}$.
4. **Muunnokset.** Paineet muutetaan pascaleiksi kertomalla luvulla $1000$.
5. **Sijoitus.** $h=\dfrac{291\cdot10^{3}\,\text{Pa}-99{,}1\cdot10^{3}\,\text{Pa}}{1030\,\text{kg/m}^3\cdot 9{,}81\,\text{m/s}^2}$
6. **Vastaus.** $h\approx 19{,}0\,\text{m}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Noin $10\,\text{kPa}$ lisää painetta vastaa noin metriä, joten tulos on oikeaa suuruusluokkaa.

- palaute `koko-paine`: Käytit koko painetta nesteen paineena. Vähennä siitä ensin ilmanpaine.
- palaute `lisatty`: Lisäsit ilmanpaineen kokonaispaineeseen. Se sisältyy jo mittarin lukemaan, joten se vähennetään.

**englanti** · Total pressure at depth

A diver is in the sea, whose water has the density $\rho=1030\,\text{kg/m}^3$. The air pressure on the surface is $p_0=99.1\,\text{kPa}$. A pressure gauge shows the total pressure $p=291\,\text{kPa}$. How deep is the gauge? Give the answer in metres.

- tilanne `jarvi`: A diver is in a lake whose water has the density $\rho=1000\,\text{kg/m}^3$. The air pressure on the surface is $p_0=98.9\,\text{kPa}$. A pressure gauge shows the total pressure $p=303\,\text{kPa}$.
- tilanne `sailio`: An open tank holds glycerol with the density $\rho=1260\,\text{kg/m}^3$. The air pressure on the surface is $p_0=99.2\,\text{kPa}$. A pressure gauge shows the total pressure $p=216\,\text{kPa}$.

1. **Given and asked.** $\rho=1030\,\text{kg/m}^3$, $p_0=99.1\,\text{kPa}$, $p=291\,\text{kPa}$. Asked: the depth $h$.
2. **Principle.** Subtract the air pressure on the surface from the total pressure; what is left is the hydrostatic pressure.
3. **Equation.** $p=p_0+\rho g h$, so $h=\dfrac{p-p_0}{\rho g}$.
4. **Conversions.** The pressures are changed to pascals by multiplying by $1000$.
5. **Substitution.** $h=\dfrac{291\cdot10^{3}\,\text{Pa}-99.1\cdot10^{3}\,\text{Pa}}{1030\,\text{kg/m}^3\cdot 9.81\,\text{m/s}^2}$
6. **Answer.** $h\approx 19.0\,\text{m}$ (three significant figures).
7. **Check.** About $10\,\text{kPa}$ of extra pressure corresponds to about a metre, so the size is right.

- palaute `koko-paine`: You used the total pressure as the pressure of the liquid. Subtract the air pressure first.
- palaute `lisatty`: You added the air pressure to the total pressure. The gauge reading already contains it, so it is subtracted.

**selkosuomi** · Kokonaispaine syvyydessä

Sukeltaja on meressä. Veden tiheys on $\rho=1030\,\text{kg/m}^3$. Ilmanpaine pinnalla on $p_0=99{,}1\,\text{kPa}$. Painemittari näyttää kokonaispaineen (koko paineen) $p=291\,\text{kPa}$. Kuinka syvällä mittari on? Anna vastaus metreinä.

- tilanne `jarvi`: Sukeltaja on järvessä. Veden tiheys on $\rho=1000\,\text{kg/m}^3$. Ilmanpaine pinnalla on $p_0=98{,}9\,\text{kPa}$. Painemittari näyttää kokonaispaineen (koko paineen) $p=303\,\text{kPa}$.
- tilanne `sailio`: Säiliö on auki. Siinä on glyserolia. Sen tiheys on $\rho=1260\,\text{kg/m}^3$. Ilmanpaine pinnalla on $p_0=99{,}2\,\text{kPa}$. Painemittari näyttää kokonaispaineen (koko paineen) $p=216\,\text{kPa}$.

1. **Annettu ja kysytty.** $\rho=1030\,\text{kg/m}^3$, $p_0=99{,}1\,\text{kPa}$, $p=291\,\text{kPa}$. Kysytään syvyys $h$.
2. **Periaate.** Vähennä koko paineesta ilmanpaine. Jäljelle jää nesteen paine.
3. **Kaava.** $p=p_0+\rho g h$. Ratkaise syvyys: $h=\dfrac{p-p_0}{\rho g}$.
4. **Muunnokset.** Muuta paineet pascaleiksi: kerro luvulla $1000$.
5. **Sijoitus.** $h=\dfrac{291\cdot10^{3}\,\text{Pa}-99{,}1\cdot10^{3}\,\text{Pa}}{1030\,\text{kg/m}^3\cdot 9{,}81\,\text{m/s}^2}$
6. **Vastaus.** $h\approx 19{,}0\,\text{m}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Noin $10\,\text{kPa}$ lisää painetta tarkoittaa noin metriä lisää syvyyttä.

- palaute `koko-paine`: Käytit koko painetta nesteen paineena. Vähennä ensin ilmanpaine.
- palaute `lisatty`: Lisäsit ilmanpaineen. Se on jo mukana mittarin lukemassa, joten se vähennetään.

## 3. Ominaislämpökapasiteetti kuvaajasta (`fy3-r-ominaislampo`)

### Variantti `c`, vastaus 484 J/kg/K

![kuva](../../../assets/pics/fy3/rutiini-lammityskuvaaja.png)

Virhearvot: `loppu` 323; `aika` 2,69

**suomi** · Ominaislämpökapasiteetti kuvaajasta

Metallikappaletta, jonka massa on $m=0{,}850\,\text{kg}$, lämmitetään tasaisella teholla $P=91{,}4\,\text{W}$. Lämpötila muuttuu kuvan mukaisesti. Lämpöhäviöitä ei oteta huomioon. Mikä on metallin ominaislämpökapasiteetti? Anna vastaus yksikössä $\text{J/(kg}\cdot\text{K)}$.

1. **Annettu ja kysytty.** $m=0{,}850\,\text{kg}$, $P=91{,}4\,\text{W}$. Kuvasta $\Delta T=40{,}0\,\text{K}$ ajassa $\Delta t=180\,\text{s}$. Kysytty: $c$.
2. **Periaate.** Lämmitin siirtää energian $Q=P\Delta t$, joka lämmittää kappaletta: $Q=cm\Delta T$.
3. **Kaava.** $P\Delta t=cm\Delta T$, josta $c=\dfrac{P\Delta t}{m\Delta T}$.
4. **Muunnokset.** Lämpötilan muutos on sama kelvineinä ja celsiusasteina: $60\,{}^\circ\text{C}-20\,{}^\circ\text{C}=40{,}0\,\text{K}$
5. **Sijoitus.** $c=\dfrac{91{,}4\,\text{W}\cdot 180\,\text{s}}{0{,}850\,\text{kg}\cdot 40{,}0\,\text{K}}$
6. **Vastaus.** $c\approx 484\,\text{J/(kg}\cdot\text{K)}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Metalleilla ominaislämpökapasiteetti on tyypillisesti $100$–$1000\,\text{J/(kg}\cdot\text{K)}$, ja veden arvo on paljon suurempi.

Kuvan vaihtoehtoinen teksti: Kuvaaja: metallikappaleen lämpötila T ajan t funktiona. Lämpötila nousee suoraviivaisesti pisteestä (0 sekuntia, 20 celsiusastetta) pisteeseen (180 sekuntia, 60 celsiusastetta).

- palaute `loppu`: Käytit loppulämpötilaa $60\,{}^\circ\text{C}$. Kaavaan tarvitaan lämpötilan muutos eli loppu- ja alkulämpötilan erotus.
- palaute `aika`: Aika puuttuu laskusta. Energia on teho kertaa aika.

**englanti** · Specific heat from a graph

A metal block of mass $m=0.850\,\text{kg}$ is heated with a constant power $P=91.4\,\text{W}$. Its temperature changes as the graph shows. Heat losses are ignored. What is the specific heat capacity of the metal? Give the answer in $\text{J/(kg}\cdot\text{K)}$.

1. **Given and asked.** $m=0.850\,\text{kg}$, $P=91.4\,\text{W}$. From the graph $\Delta T=40.0\,\text{K}$ in $\Delta t=180\,\text{s}$. Asked: $c$.
2. **Principle.** The heater transfers the energy $Q=P\Delta t$, which warms the block: $Q=cm\Delta T$.
3. **Equation.** $P\Delta t=cm\Delta T$, so $c=\dfrac{P\Delta t}{m\Delta T}$.
4. **Conversions.** A temperature change is the same in kelvins and degrees Celsius: $60\,{}^\circ\text{C}-20\,{}^\circ\text{C}=40.0\,\text{K}$
5. **Substitution.** $c=\dfrac{91.4\,\text{W}\cdot 180\,\text{s}}{0.850\,\text{kg}\cdot 40.0\,\text{K}}$
6. **Answer.** $c\approx 484\,\text{J/(kg}\cdot\text{K)}$ (three significant figures).
7. **Check.** For metals the specific heat capacity is typically $100$–$1000\,\text{J/(kg}\cdot\text{K)}$, far below that of water.

Kuvan vaihtoehtoinen teksti: Graph of the temperature T of a metal block against time t. The temperature rises in a straight line from (0 seconds, 20 degrees Celsius) to (180 seconds, 60 degrees Celsius).

- palaute `loppu`: You used the final temperature $60\,{}^\circ\text{C}$. The equation needs the temperature change, final minus initial.
- palaute `aika`: The time is missing. Energy is power times time.

**selkosuomi** · Ominaislämpökapasiteetti kuvaajasta

Metallikappaleen massa on $m=0{,}850\,\text{kg}$. Sitä lämmitetään koko ajan samalla teholla $P=91{,}4\,\text{W}$. Kuva näyttää lämpötilan. Lämpöä ei mene hukkaan. Mikä on metallin ominaislämpökapasiteetti? Anna vastaus yksikössä $\text{J/(kg}\cdot\text{K)}$.

1. **Annettu ja kysytty.** $m=0{,}850\,\text{kg}$, $P=91{,}4\,\text{W}$. Kuvasta: lämpötila muuttuu $\Delta T=40{,}0\,\text{K}$ ajassa $\Delta t=180\,\text{s}$. Kysytään $c$.
2. **Periaate.** Lämmitin antaa energian $Q=P\Delta t$. Se lämmittää kappaletta: $Q=cm\Delta T$.
3. **Kaava.** $P\Delta t=cm\Delta T$. Ratkaise: $c=\dfrac{P\Delta t}{m\Delta T}$.
4. **Muunnokset.** $60\,{}^\circ\text{C}-20\,{}^\circ\text{C}=40{,}0\,\text{K}$
5. **Sijoitus.** $c=\dfrac{91{,}4\,\text{W}\cdot 180\,\text{s}}{0{,}850\,\text{kg}\cdot 40{,}0\,\text{K}}$
6. **Vastaus.** $c\approx 484\,\text{J/(kg}\cdot\text{K)}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Metallien arvo on yleensä $100$–$1000\,\text{J/(kg}\cdot\text{K)}$.

Kuvan vaihtoehtoinen teksti: Kuvaaja: metallin lämpötila T ja aika t. Lämpötila nousee suoraan. Alussa aika on 0 sekuntia ja lämpötila 20 astetta. Lopussa aika on 180 sekuntia ja lämpötila 60 astetta.

- palaute `loppu`: Käytit loppulämpötilaa $60\,{}^\circ\text{C}$. Tarvitset lämpötilan muutoksen: loppu miinus alku.
- palaute `aika`: Aika puuttuu. Energia on teho kertaa aika.

### Variantti `teho`, vastaus 152 W

![kuva](../../../assets/pics/fy3/rutiini-lammityskuvaaja.png)

Virhearvot: `loppu` 228; `aika` 27400

**suomi** · Ominaislämpökapasiteetti kuvaajasta

Kappaletta, jonka massa on $m=0{,}782\,\text{kg}$ ja ominaislämpökapasiteetti $c=876\,\text{J/(kg}\cdot\text{K)}$, lämmitetään tasaisella teholla. Lämpötila muuttuu kuvan mukaisesti. Lämpöhäviöitä ei oteta huomioon. Mikä on lämmittimen teho? Anna vastaus watteina.

1. **Annettu ja kysytty.** Kysytty: $P$. Annettu: $m=0{,}782\,\text{kg}$ ja kuvasta $\Delta T=40{,}0\,\text{K}$ ajassa $\Delta t=180\,\text{s}$. Ominaislämpökapasiteetti on $c=876\,\text{J/(kg}\cdot\text{K)}$
2. **Periaate.** Lämmittimen siirtämä energia $Q=P\Delta t$ lämmittää kappaletta: $Q=cm\Delta T$.
3. **Kaava.** $P\Delta t=cm\Delta T$, josta $P=\dfrac{cm\Delta T}{\Delta t}$.
4. **Muunnokset.** $\Delta T=60\,{}^\circ\text{C}-20\,{}^\circ\text{C}=40{,}0\,\text{K}$
5. **Sijoitus.** $P=\dfrac{876\,\text{J/(kg}\cdot\text{K)}\cdot 0{,}782\,\text{kg}}{180\,\text{s}}\cdot 40{,}0\,\text{K}$
6. **Vastaus.** $P\approx 152\,\text{W}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Teho on pienen sähkölämmittimen suuruusluokkaa.

Kuvan vaihtoehtoinen teksti: Kuvaaja: metallikappaleen lämpötila T ajan t funktiona. Lämpötila nousee suoraviivaisesti pisteestä (0 sekuntia, 20 celsiusastetta) pisteeseen (180 sekuntia, 60 celsiusastetta).

- palaute `loppu`: Käytit loppulämpötilaa $60\,{}^\circ\text{C}$. Kaavaan tarvitaan lämpötilan muutos eli loppu- ja alkulämpötilan erotus.
- palaute `aika`: Aika puuttuu laskusta. Energia on teho kertaa aika.

**englanti** · Specific heat from a graph

A block of mass $m=0.782\,\text{kg}$ and specific heat capacity $c=876\,\text{J/(kg}\cdot\text{K)}$ is heated with a constant power. Its temperature changes as the graph shows. Heat losses are ignored. What is the power of the heater? Give the answer in watts.

1. **Given and asked.** Asked: $P$. Given: $m=0.782\,\text{kg}$ and from the graph $\Delta T=40.0\,\text{K}$ in $\Delta t=180\,\text{s}$. The specific heat capacity is $c=876\,\text{J/(kg}\cdot\text{K)}$
2. **Principle.** The energy $Q=P\Delta t$ from the heater warms the block: $Q=cm\Delta T$.
3. **Equation.** $P\Delta t=cm\Delta T$, so $P=\dfrac{cm\Delta T}{\Delta t}$.
4. **Conversions.** $\Delta T=60\,{}^\circ\text{C}-20\,{}^\circ\text{C}=40.0\,\text{K}$
5. **Substitution.** $P=\dfrac{876\,\text{J/(kg}\cdot\text{K)}\cdot 0.782\,\text{kg}}{180\,\text{s}}\cdot 40.0\,\text{K}$
6. **Answer.** $P\approx 152\,\text{W}$ (three significant figures).
7. **Check.** The power is of the size of a small electric heater.

Kuvan vaihtoehtoinen teksti: Graph of the temperature T of a metal block against time t. The temperature rises in a straight line from (0 seconds, 20 degrees Celsius) to (180 seconds, 60 degrees Celsius).

- palaute `loppu`: You used the final temperature $60\,{}^\circ\text{C}$. The equation needs the temperature change, final minus initial.
- palaute `aika`: The time is missing. Energy is power times time.

**selkosuomi** · Ominaislämpökapasiteetti kuvaajasta

Kappaleen massa on $m=0{,}782\,\text{kg}$. Sen ominaislämpökapasiteetti on $c=876\,\text{J/(kg}\cdot\text{K)}$. Sitä lämmitetään samalla teholla koko ajan. Kuva näyttää lämpötilan. Lämpöä ei mene hukkaan. Mikä on lämmittimen teho? Anna vastaus watteina.

1. **Annettu ja kysytty.** Kysytään $P$. Annettu: $m=0{,}782\,\text{kg}$ ja kuvasta $\Delta T=40{,}0\,\text{K}$ ajassa $\Delta t=180\,\text{s}$. Ominaislämpökapasiteetti on $c=876\,\text{J/(kg}\cdot\text{K)}$
2. **Periaate.** Lämmitin antaa energian $Q=P\Delta t$. Se lämmittää kappaletta: $Q=cm\Delta T$.
3. **Kaava.** $P\Delta t=cm\Delta T$. Ratkaise: $P=\dfrac{cm\Delta T}{\Delta t}$.
4. **Muunnokset.** $\Delta T=60\,{}^\circ\text{C}-20\,{}^\circ\text{C}=40{,}0\,\text{K}$
5. **Sijoitus.** $P=\dfrac{876\,\text{J/(kg}\cdot\text{K)}\cdot 0{,}782\,\text{kg}}{180\,\text{s}}\cdot 40{,}0\,\text{K}$
6. **Vastaus.** $P\approx 152\,\text{W}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Teho sopii pienelle sähkölämmittimelle.

Kuvan vaihtoehtoinen teksti: Kuvaaja: metallin lämpötila T ja aika t. Lämpötila nousee suoraan. Alussa aika on 0 sekuntia ja lämpötila 20 astetta. Lopussa aika on 180 sekuntia ja lämpötila 60 astetta.

- palaute `loppu`: Käytit loppulämpötilaa $60\,{}^\circ\text{C}$. Tarvitset lämpötilan muutoksen: loppu miinus alku.
- palaute `aika`: Aika puuttuu. Energia on teho kertaa aika.

## 4. Lämmitys ja sulaminen (`fy3-r-sulatus`)

### Variantti `sulatus`, vastaus 207 kJ

Virhearvot: `ilman-sulamista` 59,9; `ilman-jaata` 185

**suomi** · Lämmitys ja sulaminen

Jääpaloja, joiden massa on yhteensä $m=0{,}442\,\text{kg}$ ja lämpötila $-24\,{}^\circ\text{C}$, lämmitetään, kunnes ne ovat vettä lämpötilassa $20{,}3\,{}^\circ\text{C}$. Jään ominaislämpökapasiteetti on $c_\text{j}=2{,}10\,\text{kJ/(kg}\cdot\text{K)}$, ominaissulamislämpö $s=334\,\text{kJ/kg}$ ja veden ominaislämpökapasiteetti $c_\text{v}=4{,}19\,\text{kJ/(kg}\cdot\text{K)}$. Astian lämpenemistä ja lämpöhäviöitä ei oteta huomioon. Kuinka paljon energiaa tarvitaan? Anna vastaus kilojouleina.

- tilanne `lumi`: Kattilaan laitetaan $m=0{,}553\,\text{kg}$ lunta, jonka lämpötila on $-15\,{}^\circ\text{C}$. Se sulatetaan ja lämmitetään vedeksi, jonka lämpötila on $30{,}5\,{}^\circ\text{C}$. Jään ominaislämpökapasiteetti on $c_\text{j}=2{,}10\,\text{kJ/(kg}\cdot\text{K)}$, ominaissulamislämpö $s=334\,\text{kJ/kg}$ ja veden ominaislämpökapasiteetti $c_\text{v}=4{,}19\,\text{kJ/(kg}\cdot\text{K)}$. Astian lämpenemistä ja lämpöhäviöitä ei oteta huomioon.
- tilanne `pakaste`: Pakastimesta otetaan $m=0{,}488\,\text{kg}$ jäätä, jonka lämpötila on $-12\,{}^\circ\text{C}$. Jää sulatetaan ja vesi lämmitetään lämpötilaan $19{,}9\,{}^\circ\text{C}$. Jään ominaislämpökapasiteetti on $c_\text{j}=2{,}10\,\text{kJ/(kg}\cdot\text{K)}$, ominaissulamislämpö $s=334\,\text{kJ/kg}$ ja veden ominaislämpökapasiteetti $c_\text{v}=4{,}19\,\text{kJ/(kg}\cdot\text{K)}$. Astian lämpenemistä ja lämpöhäviöitä ei oteta huomioon.

1. **Annettu ja kysytty.** $m=0{,}442\,\text{kg}$, jää $-24\,{}^\circ\text{C}$, vesi $20{,}3\,{}^\circ\text{C}$. Kysytty: energia $Q$.
2. **Periaate.** Lämmitys tapahtuu kolmessa vaiheessa: jää lämpenee $0\,{}^\circ\text{C}$:seen, sulaa, ja vesi lämpenee.
3. **Kaava.** $Q=c_\text{j}m\Delta T_1+sm+c_\text{v}m\Delta T_2$
4. **Muunnokset.** $\Delta T_1=24\,\text{K}$ ja $\Delta T_2=20{,}3\,\text{K}$, koska sulaminen tapahtuu lämpötilassa $0\,{}^\circ\text{C}$.
5. **Sijoitus.** $Q=0{,}442\,\text{kg}\cdot(2{,}10\cdot 24+334+4{,}19\cdot 20{,}3)\,\text{kJ/kg}$
6. **Vastaus.** $Q\approx 207\,\text{kJ}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Sulamiseen kuluu yleensä suurin osa energiasta.

- palaute `ilman-sulamista`: Sulamisvaihe puuttuu. Jään sulattaminen vaatii energiaa $sm$, vaikka lämpötila ei muutu.
- palaute `ilman-jaata`: Jään lämmittäminen $0\,{}^\circ\text{C}$:seen puuttuu. Jää on aluksi pakkasen puolella.

**englanti** · Heating and melting

Ice cubes with a total mass of $m=0.442\,\text{kg}$ at $-24\,{}^\circ\text{C}$ are heated until they are water at $20.3\,{}^\circ\text{C}$. The specific heat capacity of ice is $c_\text{j}=2.10\,\text{kJ/(kg}\cdot\text{K)}$, the specific latent heat of melting $s=334\,\text{kJ/kg}$ and the specific heat capacity of water $c_\text{v}=4.19\,\text{kJ/(kg}\cdot\text{K)}$. The warming of the container and heat losses are ignored. How much energy is needed? Give the answer in kilojoules.

- tilanne `lumi`: $m=0.553\,\text{kg}$ of snow at $-15\,{}^\circ\text{C}$ is put in a pot. It is melted and heated to water at $30.5\,{}^\circ\text{C}$. The specific heat capacity of ice is $c_\text{j}=2.10\,\text{kJ/(kg}\cdot\text{K)}$, the specific latent heat of melting $s=334\,\text{kJ/kg}$ and the specific heat capacity of water $c_\text{v}=4.19\,\text{kJ/(kg}\cdot\text{K)}$. The warming of the container and heat losses are ignored.
- tilanne `pakaste`: $m=0.488\,\text{kg}$ of ice at $-12\,{}^\circ\text{C}$ is taken from a freezer. The ice is melted and the water heated to $19.9\,{}^\circ\text{C}$. The specific heat capacity of ice is $c_\text{j}=2.10\,\text{kJ/(kg}\cdot\text{K)}$, the specific latent heat of melting $s=334\,\text{kJ/kg}$ and the specific heat capacity of water $c_\text{v}=4.19\,\text{kJ/(kg}\cdot\text{K)}$. The warming of the container and heat losses are ignored.

1. **Given and asked.** $m=0.442\,\text{kg}$, ice at $-24\,{}^\circ\text{C}$, water at $20.3\,{}^\circ\text{C}$. Asked: the energy $Q$.
2. **Principle.** Heating has three stages: the ice warms to $0\,{}^\circ\text{C}$, melts, and the water warms.
3. **Equation.** $Q=c_\text{j}m\Delta T_1+sm+c_\text{v}m\Delta T_2$
4. **Conversions.** $\Delta T_1=24\,\text{K}$ and $\Delta T_2=20.3\,\text{K}$, because melting happens at $0\,{}^\circ\text{C}$.
5. **Substitution.** $Q=0.442\,\text{kg}\cdot(2.10\cdot 24+334+4.19\cdot 20.3)\,\text{kJ/kg}$
6. **Answer.** $Q\approx 207\,\text{kJ}$ (three significant figures).
7. **Check.** Melting usually takes most of the energy.

- palaute `ilman-sulamista`: The melting stage is missing. Melting the ice needs the energy $sm$ although the temperature does not change.
- palaute `ilman-jaata`: Warming the ice to $0\,{}^\circ\text{C}$ is missing. The ice starts below zero.

**selkosuomi** · Lämmitys ja sulaminen

Jääpalojen massa on $m=0{,}442\,\text{kg}$. Niiden lämpötila on $-24\,{}^\circ\text{C}$. Niitä lämmitetään, kunnes ne ovat vettä. Veden lämpötila on lopussa $20{,}3\,{}^\circ\text{C}$. Jään ominaislämpökapasiteetti on $c_\text{j}=2{,}10\,\text{kJ/(kg}\cdot\text{K)}$. Ominaissulamislämpö on $s=334\,\text{kJ/kg}$. Veden ominaislämpökapasiteetti on $c_\text{v}=4{,}19\,\text{kJ/(kg}\cdot\text{K)}$. Astia ei vie lämpöä. Lämpö ei karkaa ympäristöön. Kuinka paljon energiaa tarvitaan? Anna vastaus kilojouleina.

- tilanne `lumi`: Kattilassa on $m=0{,}553\,\text{kg}$ lunta. Lumen lämpötila on $-15\,{}^\circ\text{C}$. Lumi sulatetaan vedeksi. Vesi lämmitetään lämpötilaan $30{,}5\,{}^\circ\text{C}$. Jään ominaislämpökapasiteetti on $c_\text{j}=2{,}10\,\text{kJ/(kg}\cdot\text{K)}$. Ominaissulamislämpö on $s=334\,\text{kJ/kg}$. Veden ominaislämpökapasiteetti on $c_\text{v}=4{,}19\,\text{kJ/(kg}\cdot\text{K)}$. Astia ei vie lämpöä. Lämpö ei karkaa ympäristöön.
- tilanne `pakaste`: Pakastimessa on $m=0{,}488\,\text{kg}$ jäätä. Jään lämpötila on $-12\,{}^\circ\text{C}$. Jää sulatetaan. Vesi lämmitetään lämpötilaan $19{,}9\,{}^\circ\text{C}$. Jään ominaislämpökapasiteetti on $c_\text{j}=2{,}10\,\text{kJ/(kg}\cdot\text{K)}$. Ominaissulamislämpö on $s=334\,\text{kJ/kg}$. Veden ominaislämpökapasiteetti on $c_\text{v}=4{,}19\,\text{kJ/(kg}\cdot\text{K)}$. Astia ei vie lämpöä. Lämpö ei karkaa ympäristöön.

1. **Annettu ja kysytty.** $m=0{,}442\,\text{kg}$. Jään lämpötila on $-24\,{}^\circ\text{C}$ ja veden $20{,}3\,{}^\circ\text{C}$. Kysytään energia $Q$.
2. **Periaate.** Vaiheita on kolme: jää lämpenee $0\,{}^\circ\text{C}$:seen, jää sulaa ja vesi lämpenee.
3. **Kaava.** $Q=c_\text{j}m\Delta T_1+sm+c_\text{v}m\Delta T_2$
4. **Muunnokset.** $\Delta T_1=24\,\text{K}$ ja $\Delta T_2=20{,}3\,\text{K}$. Jää sulaa lämpötilassa $0\,{}^\circ\text{C}$.
5. **Sijoitus.** $Q=0{,}442\,\text{kg}\cdot(2{,}10\cdot 24+334+4{,}19\cdot 20{,}3)\,\text{kJ/kg}$
6. **Vastaus.** $Q\approx 207\,\text{kJ}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Sulaminen vie yleensä suurimman osan energiasta.

- palaute `ilman-sulamista`: Sulaminen puuttuu. Jään sulattaminen vaatii energiaa $sm$.
- palaute `ilman-jaata`: Jään lämmittäminen $0\,{}^\circ\text{C}$:seen puuttuu. Jää on aluksi pakkasella.

## 5. Pituuden lämpölaajeneminen (`fy3-r-lampolaajeneminen`)

### Variantti `alfa`, vastaus 0,0000099 K^-1

![kuva](../../../assets/pics/fy3/rutiini-pituudenmuutos.png)

Virhearvot: `loppulampotila` 0,0000071; `millimetrit` 0,0099

**suomi** · Pituuden lämpölaajeneminen

Kuvassa on mittaus metallipalkista, jonka pituus lämpötilassa $20\,{}^\circ\text{C}$ on $l_0=6{,}06\,\text{m}$. Mikä on metallin pituuden lämpötilakerroin? Anna vastaus yksikössä $1/\text{K}$.

1. **Annettu ja kysytty.** $l_0=6{,}06\,\text{m}$. Kuvasta $\Delta l=3{,}0\,\text{mm}$, kun lämpötila nousee $20\,{}^\circ\text{C}$:sta $70\,{}^\circ\text{C}$:seen. Kysytty: $\alpha$.
2. **Periaate.** Pituuden muutos on suoraan verrannollinen alkupituuteen ja lämpötilan muutokseen.
3. **Kaava.** $\Delta l=\alpha l_0\Delta T$, josta $\alpha=\dfrac{\Delta l}{l_0\Delta T}$
4. **Muunnokset.** $\Delta T=50{,}0\,\text{K}$ ja $\Delta l=3{,}0\,\text{mm}=0{,}0030\,\text{m}$
5. **Sijoitus.** $\alpha=\dfrac{0{,}0030\,\text{m}}{6{,}06\,\text{m}\cdot 50{,}0\,\text{K}}$
6. **Vastaus.** $\alpha\approx 0{,}0000099\,\tfrac{1}{\text{K}}$ (kaksi merkitsevää numeroa, koska $\Delta l$ on luettu kahdella).
7. **Järkevyys.** Metallien kertoimet ovat noin $10^{-5}\,\tfrac{1}{\text{K}}$.

Kuvan vaihtoehtoinen teksti: Kuvaaja: metallipalkin pituuden muutos millimetreinä lämpötilan funktiona. Suora kulkee pisteestä (20 astetta, 0 millimetriä) pisteeseen (70 astetta, 3,0 millimetriä).

- palaute `loppulampotila`: Käytit lämpötilan muutoksena $70\,\text{K}$. Mittaus alkaa $20\,{}^\circ\text{C}$:sta, joten muutos on loppu- ja alkulämpötilan erotus.
- palaute `millimetrit`: Pituuden muutos on millimetreinä. Muuta se metreiksi ennen jakamista.

**englanti** · Linear expansion

The graph shows a measurement on a metal beam whose length at $20\,{}^\circ\text{C}$ is $l_0=6.06\,\text{m}$. What is the coefficient of linear expansion of the metal? Give the answer in $1/\text{K}$.

1. **Given and asked.** $l_0=6.06\,\text{m}$. From the graph $\Delta l=3.0\,\text{mm}$ as the temperature rises from $20\,{}^\circ\text{C}$ to $70\,{}^\circ\text{C}$. Asked: $\alpha$.
2. **Principle.** The change in length is proportional to the original length and the temperature change.
3. **Equation.** $\Delta l=\alpha l_0\Delta T$, so $\alpha=\dfrac{\Delta l}{l_0\Delta T}$
4. **Conversions.** $\Delta T=50.0\,\text{K}$ and $\Delta l=3.0\,\text{mm}=0.0030\,\text{m}$
5. **Substitution.** $\alpha=\dfrac{0.0030\,\text{m}}{6.06\,\text{m}\cdot 50.0\,\text{K}}$
6. **Answer.** $\alpha\approx 0.0000099\,\tfrac{1}{\text{K}}$ (two significant figures, because $\Delta l$ is read with two).
7. **Check.** For metals the coefficient is about $10^{-5}\,\tfrac{1}{\text{K}}$.

Kuvan vaihtoehtoinen teksti: Graph of the change in length of a metal beam, in millimetres, against temperature. A straight line from (20 degrees, 0 millimetres) to (70 degrees, 3.0 millimetres).

- palaute `loppulampotila`: You used $70\,\text{K}$ as the temperature change. The measurement starts at $20\,{}^\circ\text{C}$, so the change is final minus initial.
- palaute `millimetrit`: The change in length is in millimetres. Change it to metres before dividing.

**selkosuomi** · Pituuden lämpölaajeneminen

Kuvassa on mittaus metallipalkista. Palkin pituus on $l_0=6{,}06\,\text{m}$, kun lämpötila on $20\,{}^\circ\text{C}$. Mikä on metallin pituuden lämpötilakerroin? Anna vastaus yksikössä $1/\text{K}$.

1. **Annettu ja kysytty.** $l_0=6{,}06\,\text{m}$. Kuvasta: $\Delta l=3{,}0\,\text{mm}$, kun lämpötila nousee $20\,{}^\circ\text{C}$:sta $70\,{}^\circ\text{C}$:seen. Kysytään $\alpha$.
2. **Periaate.** Pituuden muutos riippuu alkupituudesta ja lämpötilan muutoksesta.
3. **Kaava.** $\Delta l=\alpha l_0\Delta T$. Ratkaise: $\alpha=\dfrac{\Delta l}{l_0\Delta T}$
4. **Muunnokset.** $\Delta T=50{,}0\,\text{K}$ ja $\Delta l=3{,}0\,\text{mm}=0{,}0030\,\text{m}$
5. **Sijoitus.** $\alpha=\dfrac{0{,}0030\,\text{m}}{6{,}06\,\text{m}\cdot 50{,}0\,\text{K}}$
6. **Vastaus.** $\alpha\approx 0{,}0000099\,\tfrac{1}{\text{K}}$ (kaksi merkitsevää numeroa, koska $\Delta l$ on luettu kahdella).
7. **Tarkistus.** Metallien kerroin on noin $10^{-5}\,\tfrac{1}{\text{K}}$.

Kuvan vaihtoehtoinen teksti: Kuvaaja: metallipalkin pituuden muutos ja lämpötila. Suora alkaa: 20 astetta, 0 millimetriä. Suora loppuu: 70 astetta, 3,0 millimetriä.

- palaute `loppulampotila`: Käytit muutoksena $70\,\text{K}$. Mittaus alkaa $20\,{}^\circ\text{C}$:sta. Muutos on loppu miinus alku.
- palaute `millimetrit`: Pituuden muutos on millimetreinä. Muuta se ensin metreiksi.

### Variantti `pidentyma`, vastaus 5,7 mm

Virhearvot: `miinus` 3,3; `vain-kesa` 4,5

**suomi** · Pituuden lämpölaajeneminen

Alumiiniprofiilin pituus on $l_0=6{,}76\,\text{m}$ talven lämpötilassa $-7{,}8\,{}^\circ\text{C}$. Pituuden lämpötilakerroin on $\alpha=23\cdot10^{-6}\,\tfrac{1}{\text{K}}$. Kesällä lämpötila on $29\,{}^\circ\text{C}$. Kuinka paljon pituus kasvaa talvesta kesään? Anna vastaus millimetreinä.

- tilanne `teras`: Teräskiskon pituus on $l_0=7{,}43\,\text{m}$ talven lämpötilassa $-8{,}9\,{}^\circ\text{C}$. Pituuden lämpötilakerroin on $\alpha=12\cdot10^{-6}\,\tfrac{1}{\text{K}}$. Kesällä lämpötila on $28\,{}^\circ\text{C}$.
- tilanne `kupari`: Kupariputken pituus on $l_0=8{,}25\,\text{m}$ talven lämpötilassa $-9{,}9\,{}^\circ\text{C}$. Pituuden lämpötilakerroin on $\alpha=17\cdot10^{-6}\,\tfrac{1}{\text{K}}$. Kesällä lämpötila on $34\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** Kysytty: $\Delta l$. Annettu: lämpötilan muutos $-7{,}8\,{}^\circ\text{C}\to 29\,{}^\circ\text{C}$, kerroin $\alpha=23\cdot10^{-6}\,\tfrac{1}{\text{K}}$ ja pituus $l_0=6{,}76\,\text{m}$.
2. **Periaate.** Pituus muuttuu verrannollisena alkupituuteen ja lämpötilan muutokseen.
3. **Kaava.** $\Delta l=\alpha l_0\Delta T$.
4. **Muunnokset.** Tulos muutetaan lopuksi millimetreiksi. Lämpötilan muutos on: $\Delta T=29\,{}^\circ\text{C}-(-7{,}8\,{}^\circ\text{C})=(29+7{,}8)\,\text{K}$
5. **Sijoitus.** $\Delta l=23\cdot10^{-6}\,\tfrac{1}{\text{K}}\cdot 6{,}76\,\text{m}\cdot(29+7{,}8)\,\text{K}$
6. **Vastaus.** $\Delta l\approx 5{,}7\,\text{mm}$ (kaksi merkitsevää numeroa).
7. **Järkevyys.** Pidentymä on millimetrien tai senttimetrien suuruinen, mikä selittää rakenteiden liikuntasaumat.

- palaute `miinus`: Talven lämpötila on pakkasella, joten lämpötilan muutos on lämpötilojen itseisarvojen summa, ei erotus.
- palaute `vain-kesa`: Muutos lasketaan talven lämpötilasta, ei nollasta asteesta.

**englanti** · Linear expansion

An aluminium profile has the length $l_0=6.76\,\text{m}$ at the winter temperature $-7.8\,{}^\circ\text{C}$. Its coefficient of linear expansion is $\alpha=23\cdot10^{-6}\,\tfrac{1}{\text{K}}$. In summer the temperature is $29\,{}^\circ\text{C}$. How much longer is it in summer than in winter? Give the answer in millimetres.

- tilanne `teras`: A steel rail has the length $l_0=7.43\,\text{m}$ at the winter temperature $-8.9\,{}^\circ\text{C}$. Its coefficient of linear expansion is $\alpha=12\cdot10^{-6}\,\tfrac{1}{\text{K}}$. In summer the temperature is $28\,{}^\circ\text{C}$.
- tilanne `kupari`: A copper pipe has the length $l_0=8.25\,\text{m}$ at the winter temperature $-9.9\,{}^\circ\text{C}$. Its coefficient of linear expansion is $\alpha=17\cdot10^{-6}\,\tfrac{1}{\text{K}}$. In summer the temperature is $34\,{}^\circ\text{C}$.

1. **Given and asked.** Asked: $\Delta l$. Given: the temperature change $-7.8\,{}^\circ\text{C}\to 29\,{}^\circ\text{C}$, the coefficient $\alpha=23\cdot10^{-6}\,\tfrac{1}{\text{K}}$ and the length $l_0=6.76\,\text{m}$.
2. **Principle.** The length changes in proportion to the original length and the temperature change.
3. **Equation.** $\Delta l=\alpha l_0\Delta T$.
4. **Conversions.** The result is changed to millimetres at the end. The temperature change is: $\Delta T=29\,{}^\circ\text{C}-(-7.8\,{}^\circ\text{C})=(29+7.8)\,\text{K}$
5. **Substitution.** $\Delta l=23\cdot10^{-6}\,\tfrac{1}{\text{K}}\cdot 6.76\,\text{m}\cdot(29+7.8)\,\text{K}$
6. **Answer.** $\Delta l\approx 5.7\,\text{mm}$ (two significant figures).
7. **Check.** The change is millimetres or centimetres, which is why structures have expansion joints.

- palaute `miinus`: The winter temperature is below zero, so the change is the sum of the two magnitudes, not their difference.
- palaute `vain-kesa`: The change is counted from the winter temperature, not from zero.

**selkosuomi** · Pituuden lämpölaajeneminen

Alumiiniprofiilin pituus on talvella $l_0=6{,}76\,\text{m}$. Lämpötila on silloin $-7{,}8\,{}^\circ\text{C}$. Pituuden lämpötilakerroin on $\alpha=23\cdot10^{-6}\,\tfrac{1}{\text{K}}$. Kesällä lämpötila on $29\,{}^\circ\text{C}$. Kuinka paljon pidempi se on kesällä? Anna vastaus millimetreinä.

- tilanne `teras`: Teräskiskon pituus on talvella $l_0=7{,}43\,\text{m}$. Lämpötila on silloin $-8{,}9\,{}^\circ\text{C}$. Pituuden lämpötilakerroin on $\alpha=12\cdot10^{-6}\,\tfrac{1}{\text{K}}$. Kesällä lämpötila on $28\,{}^\circ\text{C}$.
- tilanne `kupari`: Kupariputken pituus on talvella $l_0=8{,}25\,\text{m}$. Lämpötila on silloin $-9{,}9\,{}^\circ\text{C}$. Pituuden lämpötilakerroin on $\alpha=17\cdot10^{-6}\,\tfrac{1}{\text{K}}$. Kesällä lämpötila on $34\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** Kysytään $\Delta l$. Annettu: lämpötilan muutos $-7{,}8\,{}^\circ\text{C}\to 29\,{}^\circ\text{C}$, kerroin $\alpha=23\cdot10^{-6}\,\tfrac{1}{\text{K}}$ ja pituus $l_0=6{,}76\,\text{m}$.
2. **Periaate.** Kun lämpötila nousee, pituus kasvaa.
3. **Kaava.** $\Delta l=\alpha l_0\Delta T$.
4. **Muunnokset.** Talvella on pakkasta. Lopuksi tulos on millimetreinä. Lämpötila muuttuu: $\Delta T=29\,{}^\circ\text{C}-(-7{,}8\,{}^\circ\text{C})=(29+7{,}8)\,\text{K}$
5. **Sijoitus.** $\Delta l=23\cdot10^{-6}\,\tfrac{1}{\text{K}}\cdot 6{,}76\,\text{m}\cdot(29+7{,}8)\,\text{K}$
6. **Vastaus.** $\Delta l\approx 5{,}7\,\text{mm}$ (kaksi merkitsevää numeroa).
7. **Tarkistus.** Siksi rakenteissa on liikuntasaumoja.

- palaute `miinus`: Talvella on pakkasta. Laske lämpötilojen lukuarvot yhteen.
- palaute `vain-kesa`: Laske muutos talven lämpötilasta.

## 6. Kaasun tila muuttuu (`fy3-r-kaasun-tila`)

### Variantti `paine`, vastaus 342 kPa

Virhearvot: `celsius` 1260; `tilavuus` 85,2; `lampo` 281

**suomi** · Kaasun tila muuttuu

Kompressorin suljetussa sylinterissä on kaasua, jonka paine on $p_1=140\,\text{kPa}$, tilavuus $V_1=1{,}74\,\text{l}$ ja lämpötila $18{,}3\,{}^\circ\text{C}$. Kaasu puristetaan tilavuuteen $V_2=0{,}868\,\text{l}$, ja sen lämpötila nousee arvoon $82{,}3\,{}^\circ\text{C}$. Mikä on kaasun uusi paine? Anna vastaus kilopascaleina.

- tilanne `sylinteri`: Männällä suljetussa sylinterissä on kaasua, jonka paine on $p_1=180\,\text{kPa}$, tilavuus $V_1=1{,}48\,\text{l}$ ja lämpötila $18{,}6\,{}^\circ\text{C}$. Kaasu puristetaan tilavuuteen $V_2=0{,}890\,\text{l}$, ja sen lämpötila nousee arvoon $55{,}8\,{}^\circ\text{C}$.
- tilanne `kokeilu`: Koelaitteen mäntäsylinterissä on kaasua, jonka paine on $p_1=153\,\text{kPa}$, tilavuus $V_1=5{,}00\,\text{l}$ ja lämpötila $17{,}0\,{}^\circ\text{C}$. Kaasu puristetaan tilavuuteen $V_2=2{,}09\,\text{l}$, ja sen lämpötila nousee arvoon $50{,}6\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** $p_1=140\,\text{kPa}$, $V_1=1{,}74\,\text{l}$, $V_2=0{,}868\,\text{l}$, lämpötilat $18{,}3\,{}^\circ\text{C}$ ja $82{,}3\,{}^\circ\text{C}$. Kysytty: $p_2$.
2. **Periaate.** Kaasu käyttäytyy kuin ideaalikaasu ja sen ainemäärä pysyy samana, joten $\dfrac{pV}{T}$ on vakio.
3. **Kaava.** $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$ Siitä ratkaistaan: $p_2=\dfrac{p_1V_1T_2}{V_2T_1}$
4. **Muunnokset.** Lämpötilat muutetaan kelvineiksi: $T=t+273{,}15$. Litrat ja kilopascalit supistuvat, joten niitä ei tarvitse muuntaa.
5. **Sijoitus.** Lämpötilojen suhde on: $k=\dfrac{(82{,}3+273{,}15)\,\text{K}}{(18{,}3+273{,}15)\,\text{K}}$ Paine on silloin: $p_2=140\,\text{kPa}\cdot\dfrac{1{,}74\,\text{l}}{0{,}868\,\text{l}}\cdot k$
6. **Vastaus.** $p_2\approx 342\,\text{kPa}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Puristus ja lämmitys kasvattavat molemmat painetta, joten $p_2>p_1$.

- palaute `celsius`: Kaavaan tarvitaan kelvinlämpötilat. Muuta celsiusasteet kelvineiksi.
- palaute `tilavuus`: Tilavuuksien suhde on väärin päin. Kun tilavuus pienenee, paine kasvaa.
- palaute `lampo`: Lämpötilan muutos puuttuu. Lämpötila muuttuu, joten se on mukana yhtälössä.

**englanti** · Gas changes state

The closed cylinder of a compressor holds gas at the pressure $p_1=140\,\text{kPa}$, volume $V_1=1.74\,\text{l}$ and temperature $18.3\,{}^\circ\text{C}$. The gas is compressed to the volume $V_2=0.868\,\text{l}$ and its temperature rises to $82.3\,{}^\circ\text{C}$. What is the new pressure of the gas? Give the answer in kilopascals.

- tilanne `sylinteri`: A cylinder closed by a piston holds gas at the pressure $p_1=180\,\text{kPa}$, volume $V_1=1.48\,\text{l}$ and temperature $18.6\,{}^\circ\text{C}$. The gas is compressed to the volume $V_2=0.890\,\text{l}$ and its temperature rises to $55.8\,{}^\circ\text{C}$.
- tilanne `kokeilu`: The piston cylinder of a test rig holds gas at the pressure $p_1=153\,\text{kPa}$, volume $V_1=5.00\,\text{l}$ and temperature $17.0\,{}^\circ\text{C}$. The gas is compressed to the volume $V_2=2.09\,\text{l}$ and its temperature rises to $50.6\,{}^\circ\text{C}$.

1. **Given and asked.** $p_1=140\,\text{kPa}$, $V_1=1.74\,\text{l}$, $V_2=0.868\,\text{l}$, temperatures $18.3\,{}^\circ\text{C}$ and $82.3\,{}^\circ\text{C}$. Asked: $p_2$.
2. **Principle.** The gas behaves as an ideal gas and its amount of substance stays the same, so $\dfrac{pV}{T}$ is constant.
3. **Equation.** $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$ Solved for the unknown: $p_2=\dfrac{p_1V_1T_2}{V_2T_1}$
4. **Conversions.** Change the temperatures to kelvins: $T=t+273.15$. Litres and kilopascals cancel, so they need no conversion.
5. **Substitution.** The ratio of the temperatures is: $k=\dfrac{(82.3+273.15)\,\text{K}}{(18.3+273.15)\,\text{K}}$ The pressure is then: $p_2=140\,\text{kPa}\cdot\dfrac{1.74\,\text{l}}{0.868\,\text{l}}\cdot k$
6. **Answer.** $p_2\approx 342\,\text{kPa}$ (three significant figures).
7. **Check.** Both the compression and the heating raise the pressure, so $p_2>p_1$.

- palaute `celsius`: The equation needs temperatures in kelvins. Change the degrees Celsius to kelvins.
- palaute `tilavuus`: The ratio of the volumes is upside down. When the volume gets smaller, the pressure rises.
- palaute `lampo`: The temperature change is missing. The temperature changes, so it belongs in the equation.

**selkosuomi** · Kaasun tila muuttuu

Kompressorin suljetussa sylinterissä on kaasua. Sen paine on $p_1=140\,\text{kPa}$. Tilavuus on $V_1=1{,}74\,\text{l}$ ja lämpötila $18{,}3\,{}^\circ\text{C}$. Kaasu puristetaan tilavuuteen $V_2=0{,}868\,\text{l}$. Lämpötila nousee arvoon $82{,}3\,{}^\circ\text{C}$. Mikä on kaasun uusi paine? Anna vastaus kilopascaleina.

- tilanne `sylinteri`: Männällä suljetussa sylinterissä on kaasua. Sen paine on $p_1=180\,\text{kPa}$. Tilavuus on $V_1=1{,}48\,\text{l}$ ja lämpötila $18{,}6\,{}^\circ\text{C}$. Kaasu puristetaan tilavuuteen $V_2=0{,}890\,\text{l}$. Lämpötila nousee arvoon $55{,}8\,{}^\circ\text{C}$.
- tilanne `kokeilu`: Koelaitteen mäntäsylinterissä on kaasua. Sen paine on $p_1=153\,\text{kPa}$. Tilavuus on $V_1=5{,}00\,\text{l}$ ja lämpötila $17{,}0\,{}^\circ\text{C}$. Kaasu puristetaan tilavuuteen $V_2=2{,}09\,\text{l}$. Lämpötila nousee arvoon $50{,}6\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** $p_1=140\,\text{kPa}$, $V_1=1{,}74\,\text{l}$, $V_2=0{,}868\,\text{l}$. Lämpötilat ovat $18{,}3\,{}^\circ\text{C}$ ja $82{,}3\,{}^\circ\text{C}$. Kysytään $p_2$.
2. **Periaate.** Oletetaan, että kaasu on ideaalikaasu. Sen ainemäärä ei muutu. Siksi $\dfrac{pV}{T}$ pysyy samana.
3. **Kaava.** $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$ Ratkaise: $p_2=\dfrac{p_1V_1T_2}{V_2T_1}$
4. **Muunnokset.** Muuta lämpötilat kelvineiksi: $T=t+273{,}15$. Litroja ja kilopascaleja ei tarvitse muuttaa.
5. **Sijoitus.** Laske ensin lämpötilojen suhde: $k=\dfrac{(82{,}3+273{,}15)\,\text{K}}{(18{,}3+273{,}15)\,\text{K}}$ Sitten paine: $p_2=140\,\text{kPa}\cdot\dfrac{1{,}74\,\text{l}}{0{,}868\,\text{l}}\cdot k$
6. **Vastaus.** $p_2\approx 342\,\text{kPa}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Puristus ja lämmitys nostavat painetta. Siksi $p_2>p_1$.

- palaute `celsius`: Kaavaan tarvitaan kelvinit. Muuta celsiusasteet kelvineiksi.
- palaute `tilavuus`: Tilavuudet ovat väärin päin. Kun tilavuus pienenee, paine kasvaa.
- palaute `lampo`: Lämpötilan muutos puuttuu yhtälöstä.

## 7. Ainemäärä ja massa (`fy3-r-ainemaara`)

### Variantti `n-a`, vastaus 0,171 mol

![kuva](../../../assets/pics/fy3/rutiini-pt-suorat.png)

Virhearvot: `kelvin` 0,101; `kpa` 0,000171

**suomi** · Ainemäärä ja massa

Kuvassa on kahden suljetun, jäykän astian kaasun paine lämpötilan funktiona. Kaasun A astian tilavuus on $V=5{,}68\,\text{l}$. Kuinka suuri on kaasun A ainemäärä? Anna vastaus mooleina.

1. **Annettu ja kysytty.** $V=5{,}68\,\text{l}$. Kuvasta kaasun A piste $(400\,\text{K};\,100\,\text{kPa})$. Kysytty: $n$.
2. **Periaate.** Kaasu on ideaalikaasu, joten sen tila noudattaa tilanyhtälöä. Suoralta voi lukea minkä tahansa pisteen.
3. **Kaava.** $pV=nRT$, josta $n=\dfrac{pV}{RT}$.
4. **Muunnokset.** Lämpötila on jo kelvineinä. Painetta ja tilavuutta ei tarvitse muuntaa, koska: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Sijoitus.** Kaasuvakio on: $R=8{,}314\,\text{J/(mol}\cdot\text{K)}$ Ainemäärä on: $n=\dfrac{100\,\text{kPa}\cdot 5{,}68\,\text{l}}{R\cdot 400\,\text{K}}$
6. **Vastaus.** $n\approx 0{,}171\,\text{mol}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Muutaman litran astiassa on näin pienessä paineessa alle mooli kaasua.

Kuvan vaihtoehtoinen teksti: Kuvaaja: kahden kaasun paine p lämpötilan T funktiona. Kaasun A suora kulkee pisteiden (200 kelviniä, 50 kilopascalia) ja (400 kelviniä, 100 kilopascalia) kautta, kaasun B suora pisteiden (200 kelviniä, 30 kilopascalia) ja (400 kelviniä, 60 kilopascalia) kautta.

- palaute `kelvin`: Kuvan lämpötilat ovat jo kelvineinä. Niihin ei lisätä mitään.
- palaute `kpa`: Paine on kuvassa kilopascaleina. Kun tilavuus on kuutiometreinä, muuta paine pascaleiksi.

**englanti** · Amount of substance and mass

The graph shows the pressure of the gas in two closed rigid vessels against temperature. The vessel of gas A has the volume $V=5.68\,\text{l}$. What is the amount of substance of gas A? Give the answer in moles.

1. **Given and asked.** $V=5.68\,\text{l}$. From the graph, the point $(400\,\text{K};\,100\,\text{kPa})$ of gas A. Asked: $n$.
2. **Principle.** The gas is an ideal gas, so it obeys the ideal gas law. Any point on the line can be read.
3. **Equation.** $pV=nRT$, so $n=\dfrac{pV}{RT}$.
4. **Conversions.** The temperature is already in kelvins. Pressure and volume need no conversion, because: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Substitution.** The gas constant is: $R=8.314\,\text{J/(mol}\cdot\text{K)}$ The amount of substance is: $n=\dfrac{100\,\text{kPa}\cdot 5.68\,\text{l}}{R\cdot 400\,\text{K}}$
6. **Answer.** $n\approx 0.171\,\text{mol}$ (three significant figures).
7. **Check.** A few litres of gas at such a low pressure hold less than a mole.

Kuvan vaihtoehtoinen teksti: Graph of the pressure p of two gases against temperature T. The line of gas A passes through (200 kelvins, 50 kilopascals) and (400 kelvins, 100 kilopascals), the line of gas B through (200 kelvins, 30 kilopascals) and (400 kelvins, 60 kilopascals).

- palaute `kelvin`: The temperatures in the graph are already in kelvins. Nothing is added to them.
- palaute `kpa`: The pressure in the graph is in kilopascals. When the volume is in cubic metres, change the pressure to pascals.

**selkosuomi** · Ainemäärä ja massa

Kuva näyttää kahden astian kaasun paineen eri lämpötiloissa. Kuva näyttää kaasun paineen ja lämpötilan. Kaasun A astian tilavuus on $V=5{,}68\,\text{l}$. Kuinka suuri on kaasun A ainemäärä? Anna vastaus mooleina.

1. **Annettu ja kysytty.** $V=5{,}68\,\text{l}$. Kuvasta: kaasun A piste $(400\,\text{K};\,100\,\text{kPa})$. Kysytään $n$.
2. **Periaate.** Käytä ideaalikaasun tilanyhtälöä. Voit lukea minkä tahansa pisteen suoralta.
3. **Kaava.** $pV=nRT$. Ratkaise: $n=\dfrac{pV}{RT}$.
4. **Muunnokset.** Lämpötila on jo kelvineinä. Painetta ja tilavuutta ei tarvitse muuttaa, koska: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Sijoitus.** Kaasuvakio on: $R=8{,}314\,\text{J/(mol}\cdot\text{K)}$ Ainemäärä on: $n=\dfrac{100\,\text{kPa}\cdot 5{,}68\,\text{l}}{R\cdot 400\,\text{K}}$
6. **Vastaus.** $n\approx 0{,}171\,\text{mol}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Pienessä astiassa on alle mooli kaasua.

Kuvan vaihtoehtoinen teksti: Kuvaaja: kahden kaasun paine ja lämpötila. Kaasun A suora menee pisteiden (200 kelviniä, 50 kilopascalia) ja (400 kelviniä, 100 kilopascalia) läpi. Kaasun B suora menee pisteiden (200 kelviniä, 30 kilopascalia) ja (400 kelviniä, 60 kilopascalia) läpi.

- palaute `kelvin`: Kuvan lämpötilat ovat jo kelvineitä. Älä lisää niihin mitään.
- palaute `kpa`: Paine on kilopascaleina. Jos tilavuus on kuutiometreinä, muuta paine pascaleiksi.

### Variantti `n-b`, vastaus 0,102 mol

![kuva](../../../assets/pics/fy3/rutiini-pt-suorat.png)

Virhearvot: `kelvin` 0,0606; `kpa` 0,000102

**suomi** · Ainemäärä ja massa

Kuvassa on kahden suljetun, jäykän astian kaasun paine lämpötilan funktiona. Kaasun B astian tilavuus on $V=5{,}65\,\text{l}$. Kuinka suuri on kaasun B ainemäärä? Anna vastaus mooleina.

1. **Annettu ja kysytty.** $V=5{,}65\,\text{l}$. Kuvasta kaasun B piste $(400\,\text{K};\,60\,\text{kPa})$. Kysytty: $n$.
2. **Periaate.** Kaasu on ideaalikaasu, joten sen tila noudattaa tilanyhtälöä. Suoralta voi lukea minkä tahansa pisteen.
3. **Kaava.** $pV=nRT$, josta $n=\dfrac{pV}{RT}$.
4. **Muunnokset.** Lämpötila on jo kelvineinä. Painetta ja tilavuutta ei tarvitse muuntaa, koska: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Sijoitus.** Kaasuvakio on: $R=8{,}314\,\text{J/(mol}\cdot\text{K)}$ Ainemäärä on: $n=\dfrac{60\,\text{kPa}\cdot 5{,}65\,\text{l}}{R\cdot 400\,\text{K}}$
6. **Vastaus.** $n\approx 0{,}102\,\text{mol}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Muutaman litran astiassa on näin pienessä paineessa alle mooli kaasua.

Kuvan vaihtoehtoinen teksti: Kuvaaja: kahden kaasun paine p lämpötilan T funktiona. Kaasun A suora kulkee pisteiden (200 kelviniä, 50 kilopascalia) ja (400 kelviniä, 100 kilopascalia) kautta, kaasun B suora pisteiden (200 kelviniä, 30 kilopascalia) ja (400 kelviniä, 60 kilopascalia) kautta.

- palaute `kelvin`: Kuvan lämpötilat ovat jo kelvineinä. Niihin ei lisätä mitään.
- palaute `kpa`: Paine on kuvassa kilopascaleina. Kun tilavuus on kuutiometreinä, muuta paine pascaleiksi.

**englanti** · Amount of substance and mass

The graph shows the pressure of the gas in two closed rigid vessels against temperature. The vessel of gas B has the volume $V=5.65\,\text{l}$. What is the amount of substance of gas B? Give the answer in moles.

1. **Given and asked.** $V=5.65\,\text{l}$. From the graph, the point $(400\,\text{K};\,60\,\text{kPa})$ of gas B. Asked: $n$.
2. **Principle.** The gas is an ideal gas, so it obeys the ideal gas law. Any point on the line can be read.
3. **Equation.** $pV=nRT$, so $n=\dfrac{pV}{RT}$.
4. **Conversions.** The temperature is already in kelvins. Pressure and volume need no conversion, because: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Substitution.** The gas constant is: $R=8.314\,\text{J/(mol}\cdot\text{K)}$ The amount of substance is: $n=\dfrac{60\,\text{kPa}\cdot 5.65\,\text{l}}{R\cdot 400\,\text{K}}$
6. **Answer.** $n\approx 0.102\,\text{mol}$ (three significant figures).
7. **Check.** A few litres of gas at such a low pressure hold less than a mole.

Kuvan vaihtoehtoinen teksti: Graph of the pressure p of two gases against temperature T. The line of gas A passes through (200 kelvins, 50 kilopascals) and (400 kelvins, 100 kilopascals), the line of gas B through (200 kelvins, 30 kilopascals) and (400 kelvins, 60 kilopascals).

- palaute `kelvin`: The temperatures in the graph are already in kelvins. Nothing is added to them.
- palaute `kpa`: The pressure in the graph is in kilopascals. When the volume is in cubic metres, change the pressure to pascals.

**selkosuomi** · Ainemäärä ja massa

Kuva näyttää kahden astian kaasun paineen eri lämpötiloissa. Kuva näyttää kaasun paineen ja lämpötilan. Kaasun B astian tilavuus on $V=5{,}65\,\text{l}$. Kuinka suuri on kaasun B ainemäärä? Anna vastaus mooleina.

1. **Annettu ja kysytty.** $V=5{,}65\,\text{l}$. Kuvasta: kaasun B piste $(400\,\text{K};\,60\,\text{kPa})$. Kysytään $n$.
2. **Periaate.** Käytä ideaalikaasun tilanyhtälöä. Voit lukea minkä tahansa pisteen suoralta.
3. **Kaava.** $pV=nRT$. Ratkaise: $n=\dfrac{pV}{RT}$.
4. **Muunnokset.** Lämpötila on jo kelvineinä. Painetta ja tilavuutta ei tarvitse muuttaa, koska: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Sijoitus.** Kaasuvakio on: $R=8{,}314\,\text{J/(mol}\cdot\text{K)}$ Ainemäärä on: $n=\dfrac{60\,\text{kPa}\cdot 5{,}65\,\text{l}}{R\cdot 400\,\text{K}}$
6. **Vastaus.** $n\approx 0{,}102\,\text{mol}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Pienessä astiassa on alle mooli kaasua.

Kuvan vaihtoehtoinen teksti: Kuvaaja: kahden kaasun paine ja lämpötila. Kaasun A suora menee pisteiden (200 kelviniä, 50 kilopascalia) ja (400 kelviniä, 100 kilopascalia) läpi. Kaasun B suora menee pisteiden (200 kelviniä, 30 kilopascalia) ja (400 kelviniä, 60 kilopascalia) läpi.

- palaute `kelvin`: Kuvan lämpötilat ovat jo kelvineitä. Älä lisää niihin mitään.
- palaute `kpa`: Paine on kilopascaleina. Jos tilavuus on kuutiometreinä, muuta paine pascaleiksi.

### Variantti `massa`, vastaus 1,20 g

Virhearvot: `moolimassa` 0,0429; `celsius` 34,0

**suomi** · Ainemäärä ja massa

Pullossa on typpeä ($\text{N}_2$), jonka moolimassa on $M=28{,}0\,\text{g/mol}$. Kaasun paine on $p=101\,\text{kPa}$, tilavuus $V=1{,}00\,\text{l}$ ja lämpötila $10{,}0\,{}^\circ\text{C}$. Mikä on kaasun massa? Anna vastaus grammoina.

- tilanne `co2`: Pullossa on hiilidioksidia ($\text{CO}_2$), jonka moolimassa on $M=44{,}0\,\text{g/mol}$. Kaasun paine on $p=218\,\text{kPa}$, tilavuus $V=3{,}62\,\text{l}$ ja lämpötila $27{,}1\,{}^\circ\text{C}$.
- tilanne `o2`: Pullossa on happea ($\text{O}_2$), jonka moolimassa on $M=32{,}0\,\text{g/mol}$. Kaasun paine on $p=207\,\text{kPa}$, tilavuus $V=4{,}11\,\text{l}$ ja lämpötila $30{,}8\,{}^\circ\text{C}$.
- tilanne `he`: Pullossa on heliumia ($\text{He}$), jonka moolimassa on $M=4{,}00\,\text{g/mol}$. Kaasun paine on $p=178\,\text{kPa}$, tilavuus $V=4{,}05\,\text{l}$ ja lämpötila $27{,}8\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** $M=28{,}0\,\text{g/mol}$, $p=101\,\text{kPa}$, $V=1{,}00\,\text{l}$, lämpötila $10{,}0\,{}^\circ\text{C}$. Kysytty: massa $m$.
2. **Periaate.** Ideaalikaasun tilanyhtälöstä saadaan ainemäärä, ja massa on ainemäärä kertaa moolimassa.
3. **Kaava.** $pV=nRT$ ja $m=nM$, joten $m=\dfrac{MpV}{RT}$.
4. **Muunnokset.** $T=t+273{,}15$. Painetta ja tilavuutta ei muunneta, koska: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Sijoitus.** Kaasuvakio on: $R=8{,}314\,\text{J/(mol}\cdot\text{K)}$ Ainemäärä on: $n=\dfrac{101\,\text{kPa}\cdot 1{,}00\,\text{l}}{R\cdot(10{,}0+273{,}15)\,\text{K}}$ Massa on silloin: $m=28{,}0\,\text{g/mol}\cdot n$
6. **Vastaus.** $m\approx 1{,}20\,\text{g}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Muutaman litran kaasumäärä painaa grammoja, keveimmät kaasut vähemmän.

- palaute `moolimassa`: Sait ainemäärän. Massa on ainemäärä kertaa moolimassa.
- palaute `celsius`: Kaavaan tarvitaan kelvinlämpötila, ei celsiusasteita.

**englanti** · Amount of substance and mass

A bottle holds nitrogen ($\text{N}_2$) with the molar mass $M=28.0\,\text{g/mol}$. The gas has the pressure $p=101\,\text{kPa}$, the volume $V=1.00\,\text{l}$ and the temperature $10.0\,{}^\circ\text{C}$. What is the mass of the gas? Give the answer in grams.

- tilanne `co2`: A bottle holds carbon dioxide ($\text{CO}_2$) with the molar mass $M=44.0\,\text{g/mol}$. The gas has the pressure $p=218\,\text{kPa}$, the volume $V=3.62\,\text{l}$ and the temperature $27.1\,{}^\circ\text{C}$.
- tilanne `o2`: A bottle holds oxygen ($\text{O}_2$) with the molar mass $M=32.0\,\text{g/mol}$. The gas has the pressure $p=207\,\text{kPa}$, the volume $V=4.11\,\text{l}$ and the temperature $30.8\,{}^\circ\text{C}$.
- tilanne `he`: A bottle holds helium ($\text{He}$) with the molar mass $M=4.00\,\text{g/mol}$. The gas has the pressure $p=178\,\text{kPa}$, the volume $V=4.05\,\text{l}$ and the temperature $27.8\,{}^\circ\text{C}$.

1. **Given and asked.** $M=28.0\,\text{g/mol}$, $p=101\,\text{kPa}$, $V=1.00\,\text{l}$, temperature $10.0\,{}^\circ\text{C}$. Asked: the mass $m$.
2. **Principle.** The ideal gas law gives the amount of substance, and the mass is the amount times the molar mass.
3. **Equation.** $pV=nRT$ and $m=nM$, so $m=\dfrac{MpV}{RT}$.
4. **Conversions.** $T=t+273.15$. Pressure and volume need no conversion, because: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Substitution.** The gas constant is: $R=8.314\,\text{J/(mol}\cdot\text{K)}$ The amount of substance is: $n=\dfrac{101\,\text{kPa}\cdot 1.00\,\text{l}}{R\cdot(10.0+273.15)\,\text{K}}$ The mass is then: $m=28.0\,\text{g/mol}\cdot n$
6. **Answer.** $m\approx 1.20\,\text{g}$ (three significant figures).
7. **Check.** A few litres of gas weigh grams, the lightest gases less.

- palaute `moolimassa`: You found the amount of substance. The mass is the amount times the molar mass.
- palaute `celsius`: The equation needs the temperature in kelvins, not degrees Celsius.

**selkosuomi** · Ainemäärä ja massa

Pullossa on typpeä ($\text{N}_2$). Sen moolimassa on $M=28{,}0\,\text{g/mol}$. Paine on $p=101\,\text{kPa}$. Tilavuus on $V=1{,}00\,\text{l}$ ja lämpötila $10{,}0\,{}^\circ\text{C}$. Mikä on kaasun massa? Anna vastaus grammoina.

- tilanne `co2`: Pullossa on hiilidioksidia ($\text{CO}_2$). Sen moolimassa on $M=44{,}0\,\text{g/mol}$. Paine on $p=218\,\text{kPa}$. Tilavuus on $V=3{,}62\,\text{l}$ ja lämpötila $27{,}1\,{}^\circ\text{C}$.
- tilanne `o2`: Pullossa on happea ($\text{O}_2$). Sen moolimassa on $M=32{,}0\,\text{g/mol}$. Paine on $p=207\,\text{kPa}$. Tilavuus on $V=4{,}11\,\text{l}$ ja lämpötila $30{,}8\,{}^\circ\text{C}$.
- tilanne `he`: Pullossa on heliumia ($\text{He}$). Sen moolimassa on $M=4{,}00\,\text{g/mol}$. Paine on $p=178\,\text{kPa}$. Tilavuus on $V=4{,}05\,\text{l}$ ja lämpötila $27{,}8\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** $M=28{,}0\,\text{g/mol}$, $p=101\,\text{kPa}$, $V=1{,}00\,\text{l}$, lämpötila $10{,}0\,{}^\circ\text{C}$. Kysytään massa $m$.
2. **Periaate.** Laske ensin ainemäärä tilanyhtälöstä. Massa on ainemäärä kertaa moolimassa.
3. **Kaava.** $pV=nRT$ ja $m=nM$. Siis $m=\dfrac{MpV}{RT}$.
4. **Muunnokset.** $T=t+273{,}15$. Painetta ja tilavuutta ei tarvitse muuttaa, koska: $1\,\text{kPa}\cdot 1\,\text{l}=1\,\text{J}$
5. **Sijoitus.** Kaasuvakio on: $R=8{,}314\,\text{J/(mol}\cdot\text{K)}$ Ainemäärä on: $n=\dfrac{101\,\text{kPa}\cdot 1{,}00\,\text{l}}{R\cdot(10{,}0+273{,}15)\,\text{K}}$ Massa on silloin: $m=28{,}0\,\text{g/mol}\cdot n$
6. **Vastaus.** $m\approx 1{,}20\,\text{g}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Pieni määrä kaasua painaa vain grammoja.

- palaute `moolimassa`: Sait ainemäärän. Massa on ainemäärä kertaa moolimassa.
- palaute `celsius`: Kaavaan tarvitaan kelvinit, ei celsiusasteita.

## 8. Lämpöopin ensimmäinen pääsääntö (`fy3-r-paasaanto`)

### Variantti `kuva`, vastaus 2,74 kJ

![kuva](../../../assets/pics/fy3/rutiini-pv-isobaari.png)

Virhearvot: `merkki` 4,24; `vain-tyo` 0,750

**suomi** · Lämpöopin ensimmäinen pääsääntö

Sylinterissä olevaan kaasuun siirretään lämpöä $3{,}49\,\text{kJ}$. Kaasu laajenee samalla kuvan mukaisesti. Kuinka paljon kaasun sisäenergia kasvaa? Anna vastaus kilojouleina.

1. **Annettu ja kysytty.** Kysytty: $\Delta V=4{,}0\,\text{l}-1{,}0\,\text{l}=3{,}0\,\text{l}$. Annettu: kuvasta $Q=3{,}49\,\text{kJ}$ ja $p=250\,\text{kPa}$, lisäksi $\Delta U$.
2. **Periaate.** Lämpöopin ensimmäinen pääsääntö: sisäenergian muutos on kaasuun siirtynyt lämpö ja kaasuun tehty työ yhteensä. Sisään siirtyvä energia on positiivista, ulos siirtyvä negatiivista.
3. **Kaava.** $\Delta U=Q+W$, missä $W$ on kaasuun tehty työ.
4. **Muunnokset.** Kaasun tekemä työ on: $p\Delta V=250\,\text{kPa}\cdot 3{,}0\,\text{l}=750\,\text{J}$ Siksi kaasuun tehty työ on: $W=-0{,}750\,\text{kJ}$
5. **Sijoitus.** $\Delta U=3{,}49\,\text{kJ}+(-0{,}750\,\text{kJ})$
6. **Vastaus.** $\Delta U\approx +2{,}74\,\text{kJ}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Osa lämmöstä kuluu kaasun tekemään työhön, joten sisäenergia kasvaa vähemmän kuin $Q$.

Kuvan vaihtoehtoinen teksti: Kuvaaja: kaasun paine tilavuuden funktiona. Paine pysyy 250 kilopascalina, kun tilavuus kasvaa 1,0 litrasta 4,0 litraan.

- palaute `merkki`: Työn tai lämmön etumerkki on väärin. Kaasusta ulos siirtyvä energia pienentää sisäenergiaa.
- palaute `vain-tyo`: Vastauksesi on pelkkä työ. Myös lämpö muuttaa sisäenergiaa.

**englanti** · First law of thermodynamics

Heat $3.49\,\text{kJ}$ is transferred to the gas in a cylinder. At the same time the gas expands as the graph shows. How much does the internal energy of the gas increase? Give the answer in kilojoules.

1. **Given and asked.** Asked: $\Delta V=4.0\,\text{l}-1.0\,\text{l}=3.0\,\text{l}$. Given: from the graph $Q=3.49\,\text{kJ}$ and $p=250\,\text{kPa}$, and also $\Delta U$.
2. **Principle.** The first law of thermodynamics: the change of internal energy is the heat into the gas plus the work done on the gas. Energy going in is positive, energy going out negative.
3. **Equation.** $\Delta U=Q+W$, where $W$ is the work done on the gas.
4. **Conversions.** The work done by the gas is: $p\Delta V=250\,\text{kPa}\cdot 3.0\,\text{l}=750\,\text{J}$ So the work done on the gas is: $W=-0.750\,\text{kJ}$
5. **Substitution.** $\Delta U=3.49\,\text{kJ}+(-0.750\,\text{kJ})$
6. **Answer.** $\Delta U\approx +2.74\,\text{kJ}$ (three significant figures).
7. **Check.** Part of the heat goes into the work the gas does, so the internal energy increases by less than $Q$.

Kuvan vaihtoehtoinen teksti: Graph of the pressure of a gas against volume. The pressure stays at 250 kilopascals while the volume grows from 1.0 litre to 4.0 litres.

- palaute `merkki`: The sign of the work or the heat is wrong. Energy leaving the gas lowers its internal energy.
- palaute `vain-tyo`: Your answer is only the work. Heat changes the internal energy too.

**selkosuomi** · Lämpöopin ensimmäinen pääsääntö

Sylinterissä olevaan kaasuun siirtyy lämpöä $3{,}49\,\text{kJ}$. Kaasu laajenee. Kuva näyttää laajenemisen. Kuinka paljon kaasun sisäenergia kasvaa? Anna vastaus kilojouleina.

1. **Annettu ja kysytty.** Kysytään $\Delta V=4{,}0\,\text{l}-1{,}0\,\text{l}=3{,}0\,\text{l}$. Annettu: kuvasta $Q=3{,}49\,\text{kJ}$ ja $p=250\,\text{kPa}$, lisäksi $\Delta U$.
2. **Periaate.** Ensimmäinen pääsääntö: sisäenergia muuttuu lämmön ja työn verran. Sisään tuleva energia on plussaa. Ulos menevä energia on miinusta.
3. **Kaava.** $\Delta U=Q+W$. Tässä $W$ on kaasuun tehty työ.
4. **Muunnokset.** Kaasu tekee työn: $p\Delta V=250\,\text{kPa}\cdot 3{,}0\,\text{l}=750\,\text{J}$ Siksi kaasuun tehty työ on: $W=-0{,}750\,\text{kJ}$
5. **Sijoitus.** $\Delta U=3{,}49\,\text{kJ}+(-0{,}750\,\text{kJ})$
6. **Vastaus.** $\Delta U\approx +2{,}74\,\text{kJ}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Kaasu tekee työtä. Siksi sisäenergia kasvaa vähemmän kuin $Q$.

Kuvan vaihtoehtoinen teksti: Kuvaaja: kaasun paine ja tilavuus. Paine on koko ajan 250 kilopascalia. Tilavuus kasvaa 1,0 litrasta 4,0 litraan.

- palaute `merkki`: Etumerkki on väärin. Kun energiaa lähtee kaasusta, sisäenergia pienenee.
- palaute `vain-tyo`: Vastaus on pelkkä työ. Myös lämpö muuttaa sisäenergiaa.

### Variantti `laajenee`, vastaus 0,938 kJ

Virhearvot: `merkki` 2,14; `vain-tyo` 0,602

**suomi** · Lämpöopin ensimmäinen pääsääntö

Höyrykoneen sylinterissä olevaan höyryyn siirtyy lämpöä $1{,}54\,\text{kJ}$. Samalla kaasu laajenee ja tekee ympäristöön työn $0{,}602\,\text{kJ}$. Kuinka paljon kaasun sisäenergia kasvaa? Anna vastaus kilojouleina.

- tilanne `moottori`: Moottorin sylinterissä olevaan kaasuun siirtyy lämpöä $2{,}10\,\text{kJ}$. Samalla kaasu laajenee ja tekee ympäristöön työn $0{,}279\,\text{kJ}$.
- tilanne `sylinteri`: Männällä suljetussa sylinterissä olevaan kaasuun siirtyy lämpöä $2{,}14\,\text{kJ}$. Samalla kaasu laajenee ja tekee ympäristöön työn $0{,}233\,\text{kJ}$.

1. **Annettu ja kysytty.** $Q=1{,}54\,\text{kJ}$, kaasun tekemä työ $0{,}602\,\text{kJ}$. Kysytty: $\Delta U$.
2. **Periaate.** Lämpöopin ensimmäinen pääsääntö: sisäenergian muutos on kaasuun siirtynyt lämpö ja kaasuun tehty työ yhteensä. Sisään siirtyvä energia on positiivista, ulos siirtyvä negatiivista.
3. **Kaava.** $\Delta U=Q+W$, missä $W$ on kaasuun tehty työ.
4. **Muunnokset.** Kaasu tekee työn, joten kaasuun tehty työ on $W=-0{,}602\,\text{kJ}$.
5. **Sijoitus.** $\Delta U=1{,}54\,\text{kJ}+(-0{,}602\,\text{kJ})$
6. **Vastaus.** $\Delta U\approx +0{,}938\,\text{kJ}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Osa lämmöstä kuluu työhön, joten sisäenergia kasvaa vähemmän kuin $Q$.

- palaute `merkki`: Työn tai lämmön etumerkki on väärin. Kaasusta ulos siirtyvä energia pienentää sisäenergiaa.
- palaute `vain-tyo`: Vastauksesi on pelkkä työ. Myös lämpö muuttaa sisäenergiaa.

**englanti** · First law of thermodynamics

Heat $1.54\,\text{kJ}$ is transferred to the steam in a steam engine cylinder. At the same time the gas expands and does work $0.602\,\text{kJ}$ on the surroundings. How much does the internal energy of the gas increase? Give the answer in kilojoules.

- tilanne `moottori`: Heat $2.10\,\text{kJ}$ is transferred to the gas in an engine cylinder. At the same time the gas expands and does work $0.279\,\text{kJ}$ on the surroundings.
- tilanne `sylinteri`: Heat $2.14\,\text{kJ}$ is transferred to the gas in a cylinder closed by a piston. At the same time the gas expands and does work $0.233\,\text{kJ}$ on the surroundings.

1. **Given and asked.** $Q=1.54\,\text{kJ}$, work done by the gas $0.602\,\text{kJ}$. Asked: $\Delta U$.
2. **Principle.** The first law of thermodynamics: the change of internal energy is the heat into the gas plus the work done on the gas. Energy going in is positive, energy going out negative.
3. **Equation.** $\Delta U=Q+W$, where $W$ is the work done on the gas.
4. **Conversions.** The gas does the work, so the work done on the gas is $W=-0.602\,\text{kJ}$.
5. **Substitution.** $\Delta U=1.54\,\text{kJ}+(-0.602\,\text{kJ})$
6. **Answer.** $\Delta U\approx +0.938\,\text{kJ}$ (three significant figures).
7. **Check.** Part of the heat goes into work, so the internal energy increases by less than $Q$.

- palaute `merkki`: The sign of the work or the heat is wrong. Energy leaving the gas lowers its internal energy.
- palaute `vain-tyo`: Your answer is only the work. Heat changes the internal energy too.

**selkosuomi** · Lämpöopin ensimmäinen pääsääntö

Höyrykoneen sylinterissä olevaan höyryyn siirtyy lämpöä $1{,}54\,\text{kJ}$. Kaasu laajenee. Se tekee ympäristöön työn $0{,}602\,\text{kJ}$. Kuinka paljon kaasun sisäenergia kasvaa? Anna vastaus kilojouleina.

- tilanne `moottori`: Moottorin sylinterissä olevaan kaasuun siirtyy lämpöä $2{,}10\,\text{kJ}$. Kaasu laajenee. Se tekee ympäristöön työn $0{,}279\,\text{kJ}$.
- tilanne `sylinteri`: Männällä suljetussa sylinterissä olevaan kaasuun siirtyy lämpöä $2{,}14\,\text{kJ}$. Kaasu laajenee. Se tekee ympäristöön työn $0{,}233\,\text{kJ}$.

1. **Annettu ja kysytty.** $Q=1{,}54\,\text{kJ}$, kaasun tekemä työ $0{,}602\,\text{kJ}$. Kysytään $\Delta U$.
2. **Periaate.** Ensimmäinen pääsääntö: sisäenergia muuttuu lämmön ja työn verran. Sisään tuleva energia on plussaa. Ulos menevä energia on miinusta.
3. **Kaava.** $\Delta U=Q+W$. Tässä $W$ on kaasuun tehty työ.
4. **Muunnokset.** Kaasu tekee työtä. Siksi $W=-0{,}602\,\text{kJ}$.
5. **Sijoitus.** $\Delta U=1{,}54\,\text{kJ}+(-0{,}602\,\text{kJ})$
6. **Vastaus.** $\Delta U\approx +0{,}938\,\text{kJ}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Sisäenergia kasvaa vähemmän kuin $Q$.

- palaute `merkki`: Etumerkki on väärin. Kun energiaa lähtee kaasusta, sisäenergia pienenee.
- palaute `vain-tyo`: Vastaus on pelkkä työ. Myös lämpö muuttaa sisäenergiaa.

### Variantti `puristus`, vastaus 2,88 kJ

Virhearvot: `merkki` 3,94; `vain-lampo` 0,526

**suomi** · Lämpöopin ensimmäinen pääsääntö

Männällä suljetussa sylinterissä kaasua puristetaan, jolloin kaasuun tehdään työ $3{,}41\,\text{kJ}$. Samalla kaasusta siirtyy lämpöä ympäristöön $0{,}526\,\text{kJ}$. Kuinka paljon kaasun sisäenergia kasvaa? Anna vastaus kilojouleina.

- tilanne `kompressori`: Kompressorin sylinterissä kaasua puristetaan, jolloin kaasuun tehdään työ $2{,}66\,\text{kJ}$. Samalla kaasusta siirtyy lämpöä ympäristöön $0{,}580\,\text{kJ}$.
- tilanne `diesel`: Suuren laivadieselin sylinterissä kaasua puristetaan, jolloin kaasuun tehdään työ $4{,}56\,\text{kJ}$. Samalla kaasusta siirtyy lämpöä ympäristöön $0{,}544\,\text{kJ}$.

1. **Annettu ja kysytty.** $W=3{,}41\,\text{kJ}$, lämpöä ympäristöön $0{,}526\,\text{kJ}$. Kysytty: $\Delta U$.
2. **Periaate.** Lämpöopin ensimmäinen pääsääntö: sisäenergian muutos on kaasuun siirtynyt lämpö ja kaasuun tehty työ yhteensä. Sisään siirtyvä energia on positiivista, ulos siirtyvä negatiivista.
3. **Kaava.** $\Delta U=Q+W$, missä $W$ on kaasuun tehty työ.
4. **Muunnokset.** Lämpöä siirtyy pois kaasusta, joten $Q=-0{,}526\,\text{kJ}$. Kaasuun tehty työ on positiivinen.
5. **Sijoitus.** $\Delta U=(-0{,}526\,\text{kJ})+3{,}41\,\text{kJ}$
6. **Vastaus.** $\Delta U\approx +2{,}88\,\text{kJ}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Osa työn tuomasta energiasta siirtyy lämpönä pois, joten sisäenergia kasvaa vähemmän kuin $W$.

- palaute `merkki`: Työn tai lämmön etumerkki on väärin. Kaasusta ulos siirtyvä energia pienentää sisäenergiaa.
- palaute `vain-lampo`: Vastauksesi on pelkkä lämpö. Myös kaasuun tehty työ muuttaa sisäenergiaa.

**englanti** · First law of thermodynamics

A cylinder closed by a piston compresses gas: work $3.41\,\text{kJ}$ is done on the gas. At the same time the gas transfers heat $0.526\,\text{kJ}$ to the surroundings. How much does the internal energy of the gas increase? Give the answer in kilojoules.

- tilanne `kompressori`: A compressor cylinder compresses gas: work $2.66\,\text{kJ}$ is done on the gas. At the same time the gas transfers heat $0.580\,\text{kJ}$ to the surroundings.
- tilanne `diesel`: A cylinder of a large ship diesel engine compresses gas: work $4.56\,\text{kJ}$ is done on the gas. At the same time the gas transfers heat $0.544\,\text{kJ}$ to the surroundings.

1. **Given and asked.** $W=3.41\,\text{kJ}$, heat to the surroundings $0.526\,\text{kJ}$. Asked: $\Delta U$.
2. **Principle.** The first law of thermodynamics: the change of internal energy is the heat into the gas plus the work done on the gas. Energy going in is positive, energy going out negative.
3. **Equation.** $\Delta U=Q+W$, where $W$ is the work done on the gas.
4. **Conversions.** Heat leaves the gas, so $Q=-0.526\,\text{kJ}$. The work done on the gas is positive.
5. **Substitution.** $\Delta U=(-0.526\,\text{kJ})+3.41\,\text{kJ}$
6. **Answer.** $\Delta U\approx +2.88\,\text{kJ}$ (three significant figures).
7. **Check.** Part of the energy brought in by work leaves as heat, so the internal energy increases by less than $W$.

- palaute `merkki`: The sign of the work or the heat is wrong. Energy leaving the gas lowers its internal energy.
- palaute `vain-lampo`: Your answer is only the heat. Work done on the gas changes the internal energy too.

**selkosuomi** · Lämpöopin ensimmäinen pääsääntö

Männällä suljetussa sylinterissä kaasua puristetaan. Kaasuun tehdään työ $3{,}41\,\text{kJ}$. Kaasusta siirtyy ympäristöön lämpöä $0{,}526\,\text{kJ}$. Kuinka paljon kaasun sisäenergia kasvaa? Anna vastaus kilojouleina.

- tilanne `kompressori`: Kompressorin sylinterissä kaasua puristetaan. Kaasuun tehdään työ $2{,}66\,\text{kJ}$. Kaasusta siirtyy ympäristöön lämpöä $0{,}580\,\text{kJ}$.
- tilanne `diesel`: Suuren laivan moottorin sylinterissä kaasua puristetaan. Kaasuun tehdään työ $4{,}56\,\text{kJ}$. Kaasusta siirtyy ympäristöön lämpöä $0{,}544\,\text{kJ}$.

1. **Annettu ja kysytty.** $W=3{,}41\,\text{kJ}$, lämpöä ympäristöön $0{,}526\,\text{kJ}$. Kysytään $\Delta U$.
2. **Periaate.** Ensimmäinen pääsääntö: sisäenergia muuttuu lämmön ja työn verran. Sisään tuleva energia on plussaa. Ulos menevä energia on miinusta.
3. **Kaava.** $\Delta U=Q+W$. Tässä $W$ on kaasuun tehty työ.
4. **Muunnokset.** Lämpöä lähtee kaasusta. Siksi $Q=-0{,}526\,\text{kJ}$.
5. **Sijoitus.** $\Delta U=(-0{,}526\,\text{kJ})+3{,}41\,\text{kJ}$
6. **Vastaus.** $\Delta U\approx +2{,}88\,\text{kJ}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Sisäenergia kasvaa vähemmän kuin $W$.

- palaute `merkki`: Etumerkki on väärin. Kun energiaa lähtee kaasusta, sisäenergia pienenee.
- palaute `vain-lampo`: Vastaus on pelkkä lämpö. Myös työ muuttaa sisäenergiaa.

## 9. Lämpöteho rakenteen läpi (`fy3-r-uarvo`)

### Variantti `teho`, vastaus 36,0 W

Virhearvot: `erotus` 32,4; `ilman-alaa` 20,0

**suomi** · Lämpöteho rakenteen läpi

Ulko-oven U-arvo on $U=1{,}00\,\text{W/(m}^2\cdot\text{K)}$ ja pinta-ala $A=1{,}80\,\text{m}^2$. Sisällä on $19{,}0\,{}^\circ\text{C}$ ja ulkona $-1{,}00\,{}^\circ\text{C}$. Kuinka suuri lämpöteho siirtyy rakenteen läpi ulos? Anna vastaus watteina.

- tilanne `seina`: Talon ulkoseinän U-arvo on $U=0{,}170\,\text{W/(m}^2\cdot\text{K)}$ ja pinta-ala $A=40{,}1\,\text{m}^2$. Sisällä on $22{,}9\,{}^\circ\text{C}$ ja ulkona $-8{,}61\,{}^\circ\text{C}$.
- tilanne `ikkuna`: Ikkunan U-arvo on $U=0{,}901\,\text{W/(m}^2\cdot\text{K)}$ ja pinta-ala $A=2{,}68\,\text{m}^2$. Sisällä on $22{,}5\,{}^\circ\text{C}$ ja ulkona $-3{,}08\,{}^\circ\text{C}$.
- tilanne `katto`: Talon yläpohjan U-arvo on $U=0{,}130\,\text{W/(m}^2\cdot\text{K)}$ ja pinta-ala $A=75{,}7\,\text{m}^2$. Sisällä on $22{,}1\,{}^\circ\text{C}$ ja ulkona $-5{,}26\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** Kysytty: lämpöteho $P$. Annettu: $A=1{,}80\,\text{m}^2$, sisällä $19{,}0\,{}^\circ\text{C}$ ja ulkona $-1{,}00\,{}^\circ\text{C}$. U-arvo on: $U=1{,}00\,\text{W/(m}^2\cdot\text{K)}$
2. **Periaate.** U-arvo kertoo, kuinka suuri lämpöteho siirtyy neliömetriä ja yhden asteen lämpötilaeroa kohti.
3. **Kaava.** $P=UA\Delta T$.
4. **Muunnokset.** $\Delta T=19{,}0\,{}^\circ\text{C}-(-1{,}00\,{}^\circ\text{C})=(19{,}0+1{,}00)\,\text{K}$
5. **Sijoitus.** $P=1{,}00\,\text{W/(m}^2\cdot\text{K)}\cdot 1{,}80\,\text{m}^2\cdot(19{,}0+1{,}00)\,\text{K}$
6. **Vastaus.** $P\approx 36{,}0\,\text{W}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Mitä suurempi U-arvo, ala ja lämpötilaero, sitä suurempi teho.

- palaute `erotus`: Ulkona on pakkasta, joten lämpötilaero on lämpötilojen lukuarvojen summa.
- palaute `ilman-alaa`: Pinta-ala puuttuu. U-arvo on teho neliömetriä ja astetta kohti.

**englanti** · Heat power through a structure

A front door has the U-value $U=1.00\,\text{W/(m}^2\cdot\text{K)}$ and the area $A=1.80\,\text{m}^2$. It is $19.0\,{}^\circ\text{C}$ inside and $-1.00\,{}^\circ\text{C}$ outside. How much heat power passes out through the structure? Give the answer in watts.

- tilanne `seina`: An outer wall of a house has the U-value $U=0.170\,\text{W/(m}^2\cdot\text{K)}$ and the area $A=40.1\,\text{m}^2$. It is $22.9\,{}^\circ\text{C}$ inside and $-8.61\,{}^\circ\text{C}$ outside.
- tilanne `ikkuna`: A window has the U-value $U=0.901\,\text{W/(m}^2\cdot\text{K)}$ and the area $A=2.68\,\text{m}^2$. It is $22.5\,{}^\circ\text{C}$ inside and $-3.08\,{}^\circ\text{C}$ outside.
- tilanne `katto`: The roof of a house has the U-value $U=0.130\,\text{W/(m}^2\cdot\text{K)}$ and the area $A=75.7\,\text{m}^2$. It is $22.1\,{}^\circ\text{C}$ inside and $-5.26\,{}^\circ\text{C}$ outside.

1. **Given and asked.** Asked: the heat power $P$. Given: $A=1.80\,\text{m}^2$, inside $19.0\,{}^\circ\text{C}$ and outside $-1.00\,{}^\circ\text{C}$. The U-value is: $U=1.00\,\text{W/(m}^2\cdot\text{K)}$
2. **Principle.** The U-value tells how much heat power passes per square metre and per degree of temperature difference.
3. **Equation.** $P=UA\Delta T$.
4. **Conversions.** $\Delta T=19.0\,{}^\circ\text{C}-(-1.00\,{}^\circ\text{C})=(19.0+1.00)\,\text{K}$
5. **Substitution.** $P=1.00\,\text{W/(m}^2\cdot\text{K)}\cdot 1.80\,\text{m}^2\cdot(19.0+1.00)\,\text{K}$
6. **Answer.** $P\approx 36.0\,\text{W}$ (three significant figures).
7. **Check.** The larger the U-value, area and temperature difference, the larger the power.

- palaute `erotus`: It is below zero outside, so the temperature difference is the sum of the two magnitudes.
- palaute `ilman-alaa`: The area is missing. The U-value is the power per square metre and per degree.

**selkosuomi** · Lämpöteho rakenteen läpi

Ulko-oven U-arvo on $U=1{,}00\,\text{W/(m}^2\cdot\text{K)}$. Pinta-ala on $A=1{,}80\,\text{m}^2$. Sisällä on $19{,}0\,{}^\circ\text{C}$ ja ulkona $-1{,}00\,{}^\circ\text{C}$. Kuinka suuri lämpöteho menee rakenteen läpi ulos? Anna vastaus watteina.

- tilanne `seina`: Talon ulkoseinän U-arvo on $U=0{,}170\,\text{W/(m}^2\cdot\text{K)}$. Pinta-ala on $A=40{,}1\,\text{m}^2$. Sisällä on $22{,}9\,{}^\circ\text{C}$ ja ulkona $-8{,}61\,{}^\circ\text{C}$.
- tilanne `ikkuna`: Ikkunan U-arvo on $U=0{,}901\,\text{W/(m}^2\cdot\text{K)}$. Pinta-ala on $A=2{,}68\,\text{m}^2$. Sisällä on $22{,}5\,{}^\circ\text{C}$ ja ulkona $-3{,}08\,{}^\circ\text{C}$.
- tilanne `katto`: Talon yläpohjan U-arvo on $U=0{,}130\,\text{W/(m}^2\cdot\text{K)}$. Pinta-ala on $A=75{,}7\,\text{m}^2$. Sisällä on $22{,}1\,{}^\circ\text{C}$ ja ulkona $-5{,}26\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** Kysytään lämpöteho $P$. Annettu: $A=1{,}80\,\text{m}^2$, sisällä $19{,}0\,{}^\circ\text{C}$ ja ulkona $-1{,}00\,{}^\circ\text{C}$. U-arvo on: $U=1{,}00\,\text{W/(m}^2\cdot\text{K)}$
2. **Periaate.** U-arvo kertoo lämpötehon yhtä neliömetriä ja yhden asteen lämpötilaeroa kohti.
3. **Kaava.** $P=UA\Delta T$.
4. **Muunnokset.** Ulkona on pakkasta. Lämpötilaero on: $\Delta T=19{,}0\,{}^\circ\text{C}-(-1{,}00\,{}^\circ\text{C})=(19{,}0+1{,}00)\,\text{K}$
5. **Sijoitus.** $P=1{,}00\,\text{W/(m}^2\cdot\text{K)}\cdot 1{,}80\,\text{m}^2\cdot(19{,}0+1{,}00)\,\text{K}$
6. **Vastaus.** $P\approx 36{,}0\,\text{W}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Iso ala ja kylmä sää antavat suuren tehon.

- palaute `erotus`: Ulkona on pakkasta. Laske lämpötilojen lukuarvot yhteen.
- palaute `ilman-alaa`: Pinta-ala puuttuu laskusta.
