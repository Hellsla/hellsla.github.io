# FY4:n viimeistely: NYT → UUSI (ei vielä tehty sisältöön)

Tekstit ovat tiedostojen lähdemuodossa. JSON-tiedostoissa kenoviiva on kahdennettuna.

## A. Fysiikka

### A1. fy4-7: ”nopeus pienenee joka sekunti määrän g” (g:n yksikkö on m/s², ei m/s)

**fi** `content/fi/FY4/fy4-7/lesson.md`

NYT:
````
nopeus pienenee joka sekunti määrän $g$, joten
````
UUSI:
````
nopeus pienenee joka sekunti $9{,}81\,\text{m/s}$, joten
````

**en** `content/en/FY4/fy4-7/lesson.md`

NYT:
````
decreases by $g$ every second, so
````
UUSI:
````
decreases by $9.81\,\text{m/s}$ every second, so
````

**fi-easy** `content/fi-easy/FY4/fy4-7/lesson.md`

NYT:
````
nopeus pienenee joka sekunti määrän $g$, joten
````
UUSI:
````
nopeus pienenee joka sekunti $9{,}81\,\text{m/s}$, joten
````

### A2. fy4-14, L2-01: ”0,400 g” näyttää grammoilta

**fi** `content/fi/FY4/fy4-14/exercises/solutions.md`

NYT:
````
$a = 0{,}400\,g$
````
UUSI:
````
$a = 0{,}400 \cdot g$
````

**en** `content/en/FY4/fy4-14/exercises/solutions.md`

NYT:
````
$a = 0.400\,g$
````
UUSI:
````
$a = 0.400 \cdot g$
````

**fi-easy** `content/fi-easy/FY4/fy4-14/exercises/solutions.md`

NYT:
````
$a = 0{,}400\,g$
````
UUSI:
````
$a = 0{,}400 \cdot g$
````

### A3. fy4-17, venetehtävä: 0,300 m³ ei ole kolmasosakuutiometri (se painaisi 333 kg)

**fi** `content/fi/FY4/fy4-17/inquiry.json`

NYT:
````
Kolmasosa kuutiometriä vettä painaa noin $300\\,\\text{kg}$,
````
UUSI:
````
Vettä, jota on $0{,}300\\,\\text{m}^3$, on massaltaan $300\\,\\text{kg}$,
````

**en** `content/en/FY4/fy4-17/inquiry.json`

NYT:
````
A third of a cubic metre of water weighs about $300\\,\\text{kg}$,
````
UUSI:
````
$0.300\\,\\text{m}^3$ of water has a mass of $300\\,\\text{kg}$,
````

**fi-easy** `content/fi-easy/FY4/fy4-17/inquiry.json`

NYT:
````
Kolmasosa kuutiometriä vettä painaa noin $300\\,\\text{kg}$.
````
UUSI:
````
Vettä, jota on $0{,}300\\,\\text{m}^3$, on massaltaan $300\\,\\text{kg}$.
````

### A4. fy4-2, putoamistehtävä: polynomi on s = At² + Bt + C, mutta vihje vertaa sitä x:n yhtälöön

**fi** `content/fi/FY4/fy4-2/inquiry.json`

NYT:
````
paikan yhtälöön $x = x_0 + v_0\\,t + \\tfrac{1}{2}\\,a\\,t^2$. Mikä
````
UUSI:
````
paikan yhtälöön $s = s_0 + v_0\\,t + \\tfrac{1}{2}\\,a\\,t^2$. Mikä
````

**en** `content/en/FY4/fy4-2/inquiry.json`

NYT:
````
"Compare the polynomial with the equation of position $x = x_0 + v_0\\,t + \\tfrac{1}{2}\\,a\\,t^2$. Which coefficient of the polynomial corresponds to the term $\\tfrac{1}{2}\\,a$?"
````
UUSI:
````
"Compare the polynomial with the equation of position $s = s_0 + v_0\\,t + \\tfrac{1}{2}\\,a\\,t^2$. Which coefficient of the polynomial corresponds to the term $\\tfrac{1}{2}\\,a$?"
````

**fi-easy** `content/fi-easy/FY4/fy4-2/inquiry.json`

NYT:
````
"Vertaa polynomia paikan yhtälöön $x = x_0 + v_0\\,t + \\tfrac{1}{2}\\,a\\,t^2$. Mikä polynomin kerroin vastaa termiä $\\tfrac{1}{2}\\,a$?"
````
UUSI:
````
"Vertaa polynomia paikan yhtälöön $s = s_0 + v_0\\,t + \\tfrac{1}{2}\\,a\\,t^2$. Mikä polynomin kerroin vastaa termiä $\\tfrac{1}{2}\\,a$?"
````

### A5. fy4-11, täyden pidon jarrutukset: lepokitkakertoimen merkki on μ₀ (luvun teoria), ratkaisuissa on μ

Liukukitkatehtävä (MAFY-taulukko) pysyy ennallaan.

**fi, fy4-11-L1-08** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Annettu:** kitkakerroin $\mu = 0{,}75$, vaakasuora tie, täysi pito; $g = 9{,}81\,\text{m/s}^2$
````
UUSI:
````
**Annettu:** lepokitkakerroin $\mu_0 = 0{,}75$, vaakasuora tie, täysi pito; $g = 9{,}81\,\text{m/s}^2$
````

**fi, fy4-11-L1-08** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Periaate:** Vaakasuoralla tiellä auto ei kiihdy pystysuunnassa, joten tukivoima on yhtä suuri kuin paino, $N = mg$. Täydessä jarrutuksessa kitka $F_\mu = \mu N$ on ainoa vaakasuora voima, joten Newtonin toisen lain mukaan $\mu mg = ma$. Massa supistuu.
````
UUSI:
````
**Periaate:** Vaakasuoralla tiellä auto ei kiihdy pystysuunnassa, joten tukivoima on yhtä suuri kuin paino, $N = mg$. Täydessä jarrutuksessa kitka $F_{\mu 0} = \mu_0 N$ on ainoa vaakasuora voima, joten Newtonin toisen lain mukaan $\mu_0 mg = ma$. Massa supistuu.
````

**fi, fy4-11-L1-08** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Kaava:** $\Sigma F = ma$, $F_\mu = \mu N$ ja $N = mg$, joten $\mu m g = m a$ ja $a = \mu g$
````
UUSI:
````
**Kaava:** $\Sigma F = ma$, $F_{\mu 0} = \mu_0 N$ ja $N = mg$, joten $\mu_0 m g = m a$ ja $a = \mu_0 g$
````

**fi, fy4-11-L1-08** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Järkevyys:** Kitkakerroin on pienempi kuin kuivalla asfaltilla ($0{,}92$), joten hidastuvuus on pienempi kuin kuivan asfaltin $9{,}0\,\text{m/s}^2$. Se on kuitenkin noin $2{,}5$-kertainen lumeen verrattuna ($\mu = 0{,}30$ antaa noin $2{,}9\,\text{m/s}^2$), kuten kitkakertoimienkin suhde $0{,}75 : 0{,}30 = 2{,}5$.
````
UUSI:
````
**Järkevyys:** Kitkakerroin on pienempi kuin kuivalla asfaltilla ($0{,}92$), joten hidastuvuus on pienempi kuin kuivan asfaltin $9{,}0\,\text{m/s}^2$. Se on kuitenkin noin $2{,}5$-kertainen lumeen verrattuna ($\mu_0 = 0{,}30$ antaa noin $2{,}9\,\text{m/s}^2$), kuten kitkakertoimienkin suhde $0{,}75 : 0{,}30 = 2{,}5$.
````

**fi, fy4-11-L2-02** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Annettu:** $v_0 = 100\,\text{km/h}$, kitkakerroin $\mu = 0{,}30$, vaakasuora tie; $g = 9{,}81\,\text{m/s}^2$
````
UUSI:
````
**Annettu:** $v_0 = 100\,\text{km/h}$, lepokitkakerroin $\mu_0 = 0{,}30$, vaakasuora tie; $g = 9{,}81\,\text{m/s}^2$
````

**fi, fy4-11-L2-02** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Periaate:** Vaakasuoralla tiellä kitka on ainoa vaakasuora voima, ja tukivoima on yhtä suuri kuin paino, joten täysi pito antaa hidastuvuuden $a = \mu g$. Hidastuvuus on vakio, joten jarrutusmatka on $(t,v)$-kuvaajan kolmion ala.
````
UUSI:
````
**Periaate:** Vaakasuoralla tiellä kitka on ainoa vaakasuora voima, ja tukivoima on yhtä suuri kuin paino, joten täysi pito antaa hidastuvuuden $a = \mu_0 g$. Hidastuvuus on vakio, joten jarrutusmatka on $(t,v)$-kuvaajan kolmion ala.
````

**fi, fy4-11-L2-02** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Kaava:** $\Sigma F = ma$, $F_\mu = \mu N$ ja $N = mg$, joten $\mu m g = m a$ ja $a = \mu g$. Lisäksi $s_\text{j} = \tfrac{1}{2}\,v_0\,t_\text{j}$ ja $t_\text{j} = \dfrac{v_0}{a}$, joten $s_\text{j} = \dfrac{v_0^2}{2a} = \dfrac{v_0^2}{2\mu g}$
````
UUSI:
````
**Kaava:** $\Sigma F = ma$, $F_{\mu 0} = \mu_0 N$ ja $N = mg$, joten $\mu_0 m g = m a$ ja $a = \mu_0 g$. Lisäksi $s_\text{j} = \tfrac{1}{2}\,v_0\,t_\text{j}$ ja $t_\text{j} = \dfrac{v_0}{a}$, joten $s_\text{j} = \dfrac{v_0^2}{2a} = \dfrac{v_0^2}{2\mu_0 g}$
````

**fi, fy4-11-L3-04** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Järkevyys:** Hidastuvuus $5{,}1\,\text{m/s}^2$ vastaa kitkakerrointa $\mu = \dfrac{5{,}1}{9{,}81} = 0{,}52$, mikä on uskottava märälle asfaltille ja pienempi kuin kuivan asfaltin $0{,}92$. Reaktioaika $1{,}2\,\text{s}$ on tavallinen. Tarkistus: nopeudella $66\,\text{km/h} = 18{,}3\,\text{m/s}$ saadaan $18{,}3\,\text{m/s} \cdot 1{,}2\,\text{s} + \dfrac{(18{,}3\,\text{m/s})^2}{2 \cdot 5{,}1\,\text{m/s}^2} = 22{,}0\,\text{m} + 32{,}8\,\text{m} = 54{,}8\,\text{m} \approx 55\,\text{m}$. Nopeudella $80\,\text{km/h}$ nopeus esteen kohdalla olisi $\sqrt{(22{,}22\,\text{m/s})^2 - 2 \cdot 5{,}1\,\text{m/s}^2 \cdot (55 - 26{,}7)\,\text{m}} = 14{,}3\,\text{m/s} \approx 51\,\text{km/h}$.
````
UUSI:
````
**Järkevyys:** Hidastuvuus $5{,}1\,\text{m/s}^2$ vastaa kitkakerrointa $\mu_0 = \dfrac{5{,}1}{9{,}81} = 0{,}52$, mikä on uskottava märälle asfaltille ja pienempi kuin kuivan asfaltin $0{,}92$. Reaktioaika $1{,}2\,\text{s}$ on tavallinen. Tarkistus: nopeudella $66\,\text{km/h} = 18{,}3\,\text{m/s}$ saadaan $18{,}3\,\text{m/s} \cdot 1{,}2\,\text{s} + \dfrac{(18{,}3\,\text{m/s})^2}{2 \cdot 5{,}1\,\text{m/s}^2} = 22{,}0\,\text{m} + 32{,}8\,\text{m} = 54{,}8\,\text{m} \approx 55\,\text{m}$. Nopeudella $80\,\text{km/h}$ nopeus esteen kohdalla olisi $\sqrt{(22{,}22\,\text{m/s})^2 - 2 \cdot 5{,}1\,\text{m/s}^2 \cdot (55 - 26{,}7)\,\text{m}} = 14{,}3\,\text{m/s} \approx 51\,\text{km/h}$.
````

**fi, fy4-11-L2-10** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
Kohdassa d Newtonin toisesta laista $\Sigma F = ma$ saadaan $\mu mg = ma$, joten $\mu = \dfrac{a}{g}$. Törmäysnopeus on $v = \sqrt{v_0^2 - 2a\,(d - v_0\,t_\text{r})}$
````
UUSI:
````
Kohdassa d Newtonin toisesta laista $\Sigma F = ma$ saadaan $\mu_0 mg = ma$, joten $\mu_0 = \dfrac{a}{g}$. Törmäysnopeus on $v = \sqrt{v_0^2 - 2a\,(d - v_0\,t_\text{r})}$
````

**fi, fy4-11-L2-10** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
ja pysähtymismatka $s_\text{p} = 22{,}22\,\text{m} + 164{,}6\,\text{m} = 186{,}8\,\text{m}$. Kitkakertoimet ovat $\mu = \dfrac{9\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}92$ kuivalla ja $\mu = \dfrac{1{,}5\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}15$ jäisellä tiellä.
````
UUSI:
````
ja pysähtymismatka $s_\text{p} = 22{,}22\,\text{m} + 164{,}6\,\text{m} = 186{,}8\,\text{m}$. Kitkakertoimet ovat $\mu_0 = \dfrac{9\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}92$ kuivalla ja $\mu_0 = \dfrac{1{,}5\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}15$ jäisellä tiellä.
````

**fi, fy4-11-L2-10** `content/fi/FY4/fy4-11/exercises/solutions.md`

NYT:
````
d) Pysähtymismatka on kuivalla tiellä noin $50\,\text{m}$ ja jäisellä noin $187\,\text{m}$, kuten laskurissakin. Reaktiomatka on sama, mutta jarrutusmatka on kuusinkertainen, koska hidastuvuus on kuudesosa ($9 : 1{,}5 = 6$). Pystysuunnassa paino ja tukivoima kumoavat toisensa. Ainoa vaakasuora voima on renkaiden ja tien välinen kitka, joten $\mu mg = ma$ ja $a = \mu g$.
````
UUSI:
````
d) Pysähtymismatka on kuivalla tiellä noin $50\,\text{m}$ ja jäisellä noin $187\,\text{m}$, kuten laskurissakin. Reaktiomatka on sama, mutta jarrutusmatka on kuusinkertainen, koska hidastuvuus on kuudesosa ($9 : 1{,}5 = 6$). Pystysuunnassa paino ja tukivoima kumoavat toisensa. Ainoa vaakasuora voima on renkaiden ja tien välinen kitka, joten $\mu_0 mg = ma$ ja $a = \mu_0 g$.
````

**en, fy4-11-L1-08** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Given:** coefficient of friction $\mu = 0.75$, horizontal road, full grip; $g = 9.81\,\text{m/s}^2$
````
UUSI:
````
**Given:** coefficient of static friction $\mu_0 = 0.75$, horizontal road, full grip; $g = 9.81\,\text{m/s}^2$
````

**en, fy4-11-L1-08** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Principle:** On a horizontal road the car does not accelerate vertically, so the normal force equals the weight, $N = mg$. In full braking the friction $F_\mu = \mu N$ is the only horizontal force, so by Newton's second law $\mu mg = ma$. The mass cancels.
````
UUSI:
````
**Principle:** On a horizontal road the car does not accelerate vertically, so the normal force equals the weight, $N = mg$. In full braking the friction $F_{\mu 0} = \mu_0 N$ is the only horizontal force, so by Newton's second law $\mu_0 mg = ma$. The mass cancels.
````

**en, fy4-11-L1-08** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Formula:** $\Sigma F = ma$, $F_\mu = \mu N$ and $N = mg$, so $\mu m g = m a$ and $a = \mu g$
````
UUSI:
````
**Formula:** $\Sigma F = ma$, $F_{\mu 0} = \mu_0 N$ and $N = mg$, so $\mu_0 m g = m a$ and $a = \mu_0 g$
````

**en, fy4-11-L1-08** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Reasonableness:** The coefficient of friction is smaller than on dry asphalt ($0.92$), so the deceleration is smaller than the $9.0\,\text{m/s}^2$ of dry asphalt. It is, however, about $2.5$ times that on snow ($\mu = 0.30$ gives about $2.9\,\text{m/s}^2$), as is the ratio of the coefficients of friction, $0.75 : 0.30 = 2.5$.
````
UUSI:
````
**Reasonableness:** The coefficient of friction is smaller than on dry asphalt ($0.92$), so the deceleration is smaller than the $9.0\,\text{m/s}^2$ of dry asphalt. It is, however, about $2.5$ times that on snow ($\mu_0 = 0.30$ gives about $2.9\,\text{m/s}^2$), as is the ratio of the coefficients of friction, $0.75 : 0.30 = 2.5$.
````

**en, fy4-11-L2-02** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Given:** $v_0 = 100\,\text{km/h}$, coefficient of friction $\mu = 0.30$, horizontal road; $g = 9.81\,\text{m/s}^2$
````
UUSI:
````
**Given:** $v_0 = 100\,\text{km/h}$, coefficient of static friction $\mu_0 = 0.30$, horizontal road; $g = 9.81\,\text{m/s}^2$
````

**en, fy4-11-L2-02** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Principle:** On a horizontal road friction is the only horizontal force and the normal force equals the weight, so full grip gives the deceleration $a = \mu g$. The deceleration is constant, so the braking distance is the area of the triangle on the $(t,v)$ graph.
````
UUSI:
````
**Principle:** On a horizontal road friction is the only horizontal force and the normal force equals the weight, so full grip gives the deceleration $a = \mu_0 g$. The deceleration is constant, so the braking distance is the area of the triangle on the $(t,v)$ graph.
````

**en, fy4-11-L2-02** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Formula:** $\Sigma F = ma$, $F_\mu = \mu N$ and $N = mg$, so $\mu m g = m a$ and $a = \mu g$. In addition, $s_\text{b} = \tfrac{1}{2}\,v_0\,t_\text{b}$ and $t_\text{b} = \dfrac{v_0}{a}$, so $s_\text{b} = \dfrac{v_0^2}{2a} = \dfrac{v_0^2}{2\mu g}$
````
UUSI:
````
**Formula:** $\Sigma F = ma$, $F_{\mu 0} = \mu_0 N$ and $N = mg$, so $\mu_0 m g = m a$ and $a = \mu_0 g$. In addition, $s_\text{b} = \tfrac{1}{2}\,v_0\,t_\text{b}$ and $t_\text{b} = \dfrac{v_0}{a}$, so $s_\text{b} = \dfrac{v_0^2}{2a} = \dfrac{v_0^2}{2\mu_0 g}$
````

**en, fy4-11-L3-04** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Reasonableness:** The deceleration $5.1\,\text{m/s}^2$ corresponds to a coefficient of friction $\mu = \dfrac{5.1}{9.81} = 0.52$, which is plausible for wet asphalt and smaller than $0.92$ for dry asphalt. A reaction time of $1.2\,\text{s}$ is typical. Check: at $66\,\text{km/h} = 18.3\,\text{m/s}$ we get $18.3\,\text{m/s} \cdot 1.2\,\text{s} + \dfrac{(18.3\,\text{m/s})^2}{2 \cdot 5.1\,\text{m/s}^2} = 22.0\,\text{m} + 32.8\,\text{m} = 54.8\,\text{m} \approx 55\,\text{m}$. At $80\,\text{km/h}$ the speed at the obstacle would be $\sqrt{(22.22\,\text{m/s})^2 - 2 \cdot 5.1\,\text{m/s}^2 \cdot (55 - 26.7)\,\text{m}} = 14.3\,\text{m/s} \approx 51\,\text{km/h}$.
````
UUSI:
````
**Reasonableness:** The deceleration $5.1\,\text{m/s}^2$ corresponds to a coefficient of static friction $\mu_0 = \dfrac{5.1}{9.81} = 0.52$, which is plausible for wet asphalt and smaller than $0.92$ for dry asphalt. A reaction time of $1.2\,\text{s}$ is typical. Check: at $66\,\text{km/h} = 18.3\,\text{m/s}$ we get $18.3\,\text{m/s} \cdot 1.2\,\text{s} + \dfrac{(18.3\,\text{m/s})^2}{2 \cdot 5.1\,\text{m/s}^2} = 22.0\,\text{m} + 32.8\,\text{m} = 54.8\,\text{m} \approx 55\,\text{m}$. At $80\,\text{km/h}$ the speed at the obstacle would be $\sqrt{(22.22\,\text{m/s})^2 - 2 \cdot 5.1\,\text{m/s}^2 \cdot (55 - 26.7)\,\text{m}} = 14.3\,\text{m/s} \approx 51\,\text{km/h}$.
````

**en, fy4-11-L2-10** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
If the car cannot stop, the distance $s = d - s_\text{r}$ is left for braking. Stopping from the speed $v$ would still need the distance $\dfrac{v^2}{2a}$, so $\dfrac{v_0^2}{2a} = s + \dfrac{v^2}{2a}$, that is, $v^2 = v_0^2 - 2as$. In part d Newton's second law $\Sigma F = ma$ gives $\mu mg = ma$, so $\mu = \dfrac{a}{g}$. The collision speed is $v = \sqrt{v_0^2 - 2a\,(d - v_0\,t_\text{r})}$
````
UUSI:
````
If the car cannot stop, the distance $s = d - s_\text{r}$ is left for braking. Stopping from the speed $v$ would still need the distance $\dfrac{v^2}{2a}$, so $\dfrac{v_0^2}{2a} = s + \dfrac{v^2}{2a}$, that is, $v^2 = v_0^2 - 2as$. In part d Newton's second law $\Sigma F = ma$ gives $\mu_0 mg = ma$, so $\mu_0 = \dfrac{a}{g}$. The collision speed is $v = \sqrt{v_0^2 - 2a\,(d - v_0\,t_\text{r})}$
````

**en, fy4-11-L2-10** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
and the stopping distance $s_\text{stop} = 22.22\,\text{m} + 164.6\,\text{m} = 186.8\,\text{m}$. The coefficients of friction are $\mu = \dfrac{9\,\text{m/s}^2}{9.81\,\text{m/s}^2} = 0.92$ on the dry road and $\mu = \dfrac{1.5\,\text{m/s}^2}{9.81\,\text{m/s}^2} = 0.15$ on the icy road.
````
UUSI:
````
and the stopping distance $s_\text{stop} = 22.22\,\text{m} + 164.6\,\text{m} = 186.8\,\text{m}$. The coefficients of friction are $\mu_0 = \dfrac{9\,\text{m/s}^2}{9.81\,\text{m/s}^2} = 0.92$ on the dry road and $\mu_0 = \dfrac{1.5\,\text{m/s}^2}{9.81\,\text{m/s}^2} = 0.15$ on the icy road.
````

**en, fy4-11-L2-10** `content/en/FY4/fy4-11/exercises/solutions.md`

NYT:
````
In the vertical direction the weight and the normal force cancel each other. The only horizontal force is the friction between the tyres and the road, so $\mu mg = ma$ and $a = \mu g$. The mass cancels.
````
UUSI:
````
In the vertical direction the weight and the normal force cancel each other. The only horizontal force is the friction between the tyres and the road, so $\mu_0 mg = ma$ and $a = \mu_0 g$. The mass cancels.
````

**fi-easy, fy4-11-L1-08** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Annettu:** kitkakerroin $\mu = 0{,}75$, vaakasuora tie, täysi pito; $g = 9{,}81\,\text{m/s}^2$
````
UUSI:
````
**Annettu:** lepokitkakerroin $\mu_0 = 0{,}75$, vaakasuora tie, täysi pito; $g = 9{,}81\,\text{m/s}^2$
````

**fi-easy, fy4-11-L1-08** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Periaate:** Vaakasuoralla tiellä auto ei kiihdy pystysuunnassa, joten tukivoima on yhtä suuri kuin paino, $N = mg$. Täydessä jarrutuksessa kitka $F_\mu = \mu N$ on ainoa vaakasuora voima. Newtonin toisen lain mukaan $\mu mg = ma$. Massa supistuu pois.
````
UUSI:
````
**Periaate:** Vaakasuoralla tiellä auto ei kiihdy pystysuunnassa, joten tukivoima on yhtä suuri kuin paino, $N = mg$. Täydessä jarrutuksessa kitka $F_{\mu 0} = \mu_0 N$ on ainoa vaakasuora voima. Newtonin toisen lain mukaan $\mu_0 mg = ma$. Massa supistuu pois.
````

**fi-easy, fy4-11-L1-08** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Kaava:** Newtonin toinen laki on $\Sigma F = ma$. Kitka on $F_\mu = \mu N$ ja tukivoima on $N = mg$, joten $\mu m g = m a$ ja $a = \mu g$
````
UUSI:
````
**Kaava:** Newtonin toinen laki on $\Sigma F = ma$. Kitka on $F_{\mu 0} = \mu_0 N$ ja tukivoima on $N = mg$, joten $\mu_0 m g = m a$ ja $a = \mu_0 g$
````

**fi-easy, fy4-11-L1-08** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Järkevyys:** Kitkakerroin on pienempi kuin kuivalla asfaltilla ($0{,}92$). Siksi hidastuvuus on pienempi kuin kuivan asfaltin $9{,}0\,\text{m/s}^2$. Se on kuitenkin noin $2{,}5$-kertainen lumeen verrattuna ($\mu = 0{,}30$ antaa noin $2{,}9\,\text{m/s}^2$). Sama suhde on kitkakertoimilla: $0{,}75 : 0{,}30 = 2{,}5$.
````
UUSI:
````
**Järkevyys:** Kitkakerroin on pienempi kuin kuivalla asfaltilla ($0{,}92$). Siksi hidastuvuus on pienempi kuin kuivan asfaltin $9{,}0\,\text{m/s}^2$. Se on kuitenkin noin $2{,}5$-kertainen lumeen verrattuna ($\mu_0 = 0{,}30$ antaa noin $2{,}9\,\text{m/s}^2$). Sama suhde on kitkakertoimilla: $0{,}75 : 0{,}30 = 2{,}5$.
````

**fi-easy, fy4-11-L2-02** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Annettu:** $v_0 = 100\,\text{km/h}$, kitkakerroin $\mu = 0{,}30$, vaakasuora tie; $g = 9{,}81\,\text{m/s}^2$
````
UUSI:
````
**Annettu:** $v_0 = 100\,\text{km/h}$, lepokitkakerroin $\mu_0 = 0{,}30$, vaakasuora tie; $g = 9{,}81\,\text{m/s}^2$
````

**fi-easy, fy4-11-L2-02** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Periaate:** Vaakasuoralla tiellä kitka on ainoa vaakasuora voima. Tukivoima on yhtä suuri kuin paino. Täysi pito antaa siksi hidastuvuuden $a = \mu g$. Hidastuvuus on vakio, joten jarrutusmatka on $(t,v)$-kuvaajan kolmion ala.
````
UUSI:
````
**Periaate:** Vaakasuoralla tiellä kitka on ainoa vaakasuora voima. Tukivoima on yhtä suuri kuin paino. Täysi pito antaa siksi hidastuvuuden $a = \mu_0 g$. Hidastuvuus on vakio, joten jarrutusmatka on $(t,v)$-kuvaajan kolmion ala.
````

**fi-easy, fy4-11-L2-02** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Kaava:** Newtonin toinen laki on $\Sigma F = ma$. Kitka on $F_\mu = \mu N$ ja tukivoima on $N = mg$, joten $\mu m g = m a$ ja $a = \mu g$. Lisäksi Jarrutusmatka on kolmion ala $s_\text{j} = \tfrac{1}{2}\,v_0\,t_\text{j}$ ja jarrutusaika on $t_\text{j} = \dfrac{v_0}{a}$, joten $s_\text{j} = \dfrac{v_0^2}{2a} = \dfrac{v_0^2}{2\mu g}$
````
UUSI:
````
**Kaava:** Newtonin toinen laki on $\Sigma F = ma$. Kitka on $F_{\mu 0} = \mu_0 N$ ja tukivoima on $N = mg$, joten $\mu_0 m g = m a$ ja $a = \mu_0 g$. Lisäksi Jarrutusmatka on kolmion ala $s_\text{j} = \tfrac{1}{2}\,v_0\,t_\text{j}$ ja jarrutusaika on $t_\text{j} = \dfrac{v_0}{a}$, joten $s_\text{j} = \dfrac{v_0^2}{2a} = \dfrac{v_0^2}{2\mu_0 g}$
````

**fi-easy, fy4-11-L3-04** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
**Järkevyys:** Hidastuvuus $5{,}1\,\text{m/s}^2$ vastaa kitkakerrointa $\mu = \dfrac{5{,}1}{9{,}81} = 0{,}52$. Se on uskottava märälle asfaltille ja pienempi kuin kuivan asfaltin $0{,}92$. Reaktioaika $1{,}2\,\text{s}$ on tavallinen. Tarkistus: nopeudella $66\,\text{km/h} = 18{,}3\,\text{m/s}$ saadaan $18{,}3\,\text{m/s} \cdot 1{,}2\,\text{s} + \dfrac{(18{,}3\,\text{m/s})^2}{2 \cdot 5{,}1\,\text{m/s}^2} = 22{,}0\,\text{m} + 32{,}8\,\text{m} = 54{,}8\,\text{m} \approx 55\,\text{m}$. Nopeudella $80\,\text{km/h}$ nopeus esteen kohdalla olisi $\sqrt{(22{,}22\,\text{m/s})^2 - 2 \cdot 5{,}1\,\text{m/s}^2 \cdot (55 - 26{,}7)\,\text{m}} = 14{,}3\,\text{m/s} \approx 51\,\text{km/h}$.
````
UUSI:
````
**Järkevyys:** Hidastuvuus $5{,}1\,\text{m/s}^2$ vastaa kitkakerrointa $\mu_0 = \dfrac{5{,}1}{9{,}81} = 0{,}52$. Se on uskottava märälle asfaltille ja pienempi kuin kuivan asfaltin $0{,}92$. Reaktioaika $1{,}2\,\text{s}$ on tavallinen. Tarkistus: nopeudella $66\,\text{km/h} = 18{,}3\,\text{m/s}$ saadaan $18{,}3\,\text{m/s} \cdot 1{,}2\,\text{s} + \dfrac{(18{,}3\,\text{m/s})^2}{2 \cdot 5{,}1\,\text{m/s}^2} = 22{,}0\,\text{m} + 32{,}8\,\text{m} = 54{,}8\,\text{m} \approx 55\,\text{m}$. Nopeudella $80\,\text{km/h}$ nopeus esteen kohdalla olisi $\sqrt{(22{,}22\,\text{m/s})^2 - 2 \cdot 5{,}1\,\text{m/s}^2 \cdot (55 - 26{,}7)\,\text{m}} = 14{,}3\,\text{m/s} \approx 51\,\text{km/h}$.
````

**fi-easy, fy4-11-L2-10** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
Kohdassa d Newtonin toisesta laista $\Sigma F = ma$ saadaan $\mu mg = ma$, joten $\mu = \dfrac{a}{g}$. Törmäysnopeus on $v = \sqrt{v_0^2 - 2a\,(d - v_0\,t_\text{r})}$
````
UUSI:
````
Kohdassa d Newtonin toisesta laista $\Sigma F = ma$ saadaan $\mu_0 mg = ma$, joten $\mu_0 = \dfrac{a}{g}$. Törmäysnopeus on $v = \sqrt{v_0^2 - 2a\,(d - v_0\,t_\text{r})}$
````

**fi-easy, fy4-11-L2-10** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
ja pysähtymismatka $s_\text{p} = 22{,}22\,\text{m} + 164{,}6\,\text{m} = 186{,}8\,\text{m}$. Kitkakerroin kertoo, kuinka hyvin renkaat pitävät tiellä. Kuivalla tiellä se on $\mu = \dfrac{9\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}92$ ja jäisellä tiellä $\mu = \dfrac{1{,}5\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}15$.
````
UUSI:
````
ja pysähtymismatka $s_\text{p} = 22{,}22\,\text{m} + 164{,}6\,\text{m} = 186{,}8\,\text{m}$. Kitkakerroin kertoo, kuinka hyvin renkaat pitävät tiellä. Kuivalla tiellä se on $\mu_0 = \dfrac{9\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}92$ ja jäisellä tiellä $\mu_0 = \dfrac{1{,}5\,\text{m/s}^2}{9{,}81\,\text{m/s}^2} = 0{,}15$.
````

**fi-easy, fy4-11-L2-10** `content/fi-easy/FY4/fy4-11/exercises/solutions.md`

NYT:
````
d) Pysähtymismatka on kuivalla tiellä noin $50\,\text{m}$ ja jäisellä tiellä noin $187\,\text{m}$, kuten laskurissakin. Reaktiomatka on sama. Jarrutusmatka on kuusinkertainen, koska hidastuvuus on kuudesosa ($9 : 1{,}5 = 6$). Pystysuunnassa paino ja tukivoima kumoavat toisensa. Ainoa vaakasuora voima on renkaiden ja tien välinen kitka, joten $\mu mg = ma$ ja $a = \mu g$.
````
UUSI:
````
d) Pysähtymismatka on kuivalla tiellä noin $50\,\text{m}$ ja jäisellä tiellä noin $187\,\text{m}$, kuten laskurissakin. Reaktiomatka on sama. Jarrutusmatka on kuusinkertainen, koska hidastuvuus on kuudesosa ($9 : 1{,}5 = 6$). Pystysuunnassa paino ja tukivoima kumoavat toisensa. Ainoa vaakasuora voima on renkaiden ja tien välinen kitka, joten $\mu_0 mg = ma$ ja $a = \mu_0 g$.
````

## B. Muut

### B1. fy4-17: ”kevyempi” → ”harvempi” (kyse on tiheydestä)

**fi** `content/fi/FY4/fy4-17/inquiry.json`

NYT:
````
uppoaa syvemmälle ja kevyempi vähemmän
````
UUSI:
````
uppoaa syvemmälle ja harvempi vähemmän
````

**fi-easy** `content/fi-easy/FY4/fy4-17/inquiry.json`

NYT:
````
uppoaa syvemmälle ja kevyempi vähemmän
````
UUSI:
````
uppoaa syvemmälle ja harvempi vähemmän
````

### B2. fy4-6 ja fy4-8: simulaation ”Vasemmalla … oikealla (puhelimella alla)” ei pidä puhelimella

**fi, fy4-6** `content/fi/FY4/fy4-6/inquiry.json`

NYT:
````
Laatikko on lankulla, jonka kaltevuutta voit muuttaa. Vasemmalla on tilannekuva ja kuvaaja kitkavoimasta, oikealla (puhelimella alla) laatikon voimakuvio mittakaavassa.
````
UUSI:
````
Laatikko on lankulla, jonka kaltevuutta voit muuttaa. Kuvassa ovat tilannekuva ja kuvaaja kitkavoimasta sekä laatikon voimakuvio mittakaavassa.
````

**en, fy4-6** `content/en/FY4/fy4-6/inquiry.json`

NYT:
````
A box is on a plank whose slope you can change. Left: a snapshot and a graph of the friction force. Right (below on a phone): the free-body diagram of the box, to scale.
````
UUSI:
````
A box is on a plank whose slope you can change. The picture shows a snapshot, a graph of the friction force and the free-body diagram of the box, to scale.
````

**fi-easy, fy4-6** `content/fi-easy/FY4/fy4-6/inquiry.json`

NYT:
````
Laatikko on lankulla, jonka kaltevuutta voit muuttaa. Vasemmalla on tilannekuva ja kuvaaja kitkavoimasta. Oikealla (puhelimella alla) on laatikon voimakuvio mittakaavassa.
````
UUSI:
````
Laatikko on lankulla, jonka kaltevuutta voit muuttaa. Kuvassa on tilannekuva ja kuvaaja kitkavoimasta. Lisäksi näkyy laatikon voimakuvio mittakaavassa.
````

**fi, fy4-8** `content/fi/FY4/fy4-8/inquiry.json`

NYT:
````
Simulaatiossa vuoristoradan vaunu rullaa laakson läpi. Vasemmalla on tilannekuva mittatolppineen, oikealla (puhelimella alla) vaunun energiat palkkeina samassa mittakaavassa.
````
UUSI:
````
Simulaatiossa vuoristoradan vaunu rullaa laakson läpi. Kuvassa ovat tilannekuva mittatolppineen sekä vaunun energiat palkkeina samassa mittakaavassa.
````

**en, fy4-8** `content/en/FY4/fy4-8/inquiry.json`

NYT:
````
In the simulation a roller coaster car rolls through a valley. On the left is a snapshot with measuring posts, on the right (below on a phone) the energies of the car as bars on the same scale.
````
UUSI:
````
In the simulation a roller coaster car rolls through a valley. The picture shows a snapshot with measuring posts and the energies of the car as bars on the same scale.
````

**fi-easy, fy4-8** `content/fi-easy/FY4/fy4-8/inquiry.json`

NYT:
````
Simulaatiossa vuoristoradan vaunu rullaa laakson läpi. Vasemmalla on tilannekuva mittatolppineen. Oikealla (puhelimella alla) ovat vaunun energiat palkkeina samassa mittakaavassa.
````
UUSI:
````
Simulaatiossa vuoristoradan vaunu rullaa laakson läpi. Kuvassa on tilannekuva mittatolppineen. Lisäksi näkyvät vaunun energiat palkkeina samassa mittakaavassa.
````

## C. Ei tekstiehdotusta

- fy4-9 L2-07 (puolisuunnikkaiden laskurivit) ja Sovellan s1 c, listat ja G_x-nimiö ovat asetteluasioita, eivät tekstimuutoksia.
- fy4-13:n merkitsevien numeroiden perustelusta ja ”Kaava:”-viittauksesta en löytänyt varmaa kohtaa, joten en ehdota muutosta.
