# Muutetut tekstit (NYT → UUSI)

Koneellisesti `git diff origin/main` -muutoksista. Kuvien sisäiset muutokset ovat kuvapareissa (`kuvat/`).


## FY3/fy3-10/exercises

### exercises.json level2[fy3-10-L2-07].choices[2].feedback

| kieli | NYT | UUSI |
|---|---|---|
| fi | Väärin: kummassakin sarjassa tulo $pV$ pysyy vakiona, joten paine pienenee tilavuuden kasvaessa samalla tavalla, kääntäen verrannollisesti. Paineen pienenemisen nopeus ei kerro lämpötilasta. | Väärin: kummassakin sarjassa tulo $pV$ pysyy vakiona, joten paine on kääntäen verrannollinen tilavuuteen. Samasta tilavuudesta lähdettäessä paine laskee nopeammin siinä sarjassa, jonka tulo $pV$ on suurempi, eli lämpimämmässä kaasussa. Hitaampi lasku ei siis merkitse korkeampaa lämpötilaa. |
| en | Wrong: in both series the product $pV$ stays constant, so as the volume increases, the pressure decreases in the same way in both series, in inverse proportion. How fast the pressure decreases does not tell the temperature. | Wrong: in both series the product $pV$ stays constant, so the pressure is inversely proportional to the volume. Starting from the same volume, the pressure falls faster in the series whose product $pV$ is greater, that is, in the warmer gas. A slower fall therefore does not mean a higher temperature. |
| fi-easy | Väärin: kummassakin sarjassa tulo $pV$ pysyy vakiona. Paine pienenee tilavuuden kasvaessa samalla tavalla, kääntäen verrannollisesti. Paineen pienenemisen nopeus ei kerro lämpötilasta. | Väärin: kummassakin sarjassa tulo $pV$ pysyy vakiona. Paine on siis kääntäen verrannollinen tilavuuteen. Kun tilavuus on aluksi sama, paine laskee nopeammin siinä sarjassa, jonka tulo $pV$ on suurempi. Se on lämpimämpi kaasu. Hitaampi lasku ei siis merkitse korkeampaa lämpötilaa. |

### exercises.json level2[fy3-10-L2-10].choices[0].feedback

| kieli | NYT | UUSI |
|---|---|---|
| fi | Virhe: tilavuudeksi otetaan lattian ala $56\,\text{m}^2$. Silloin $n = \tfrac{10^{5}\,\text{Pa}\cdot56\,\text{m}^3}{8{,}31\cdot293\,\text{K}} = 2{,}3\cdot10^{3}\,\text{mol}$. Ilma täyttää kuitenkin koko huoneen, joten korkeus $3\,\text{m}$ kuuluu tilavuuteen. | Virhe: tilavuudeksi otetaan lattian ala $56\,\text{m}^2$. Silloin $n = \tfrac{10^{5}\,\text{Pa}\cdot56\,\text{m}^3}{8{,}31\cdot293\,\text{K}} = 2{,}3\cdot10^{3}\,\text{mol}$. Ilma täyttää kuitenkin koko huoneen, joten korkeus $3\,\text{m}$ kuuluu tilavuuteen. Jos sait noin $7\cdot10^{3}\,\text{mol}$, lasku on oikein, mutta kerroin on yli $3$, joten suuruusluokka on $10^{4}\,\text{mol}$. |
| en | The error: the floor area $56\,\text{m}^2$ is used as the volume. Then $n = \tfrac{10^{5}\,\text{Pa}\cdot56\,\text{m}^3}{8.31\cdot293\,\text{K}} = 2.3\cdot10^{3}\,\text{mol}$. But the air fills the whole room, so the height $3\,\text{m}$ belongs in the volume. | The error: the floor area $56\,\text{m}^2$ is used as the volume. Then $n = \tfrac{10^{5}\,\text{Pa}\cdot56\,\text{m}^3}{8.31\cdot293\,\text{K}} = 2.3\cdot10^{3}\,\text{mol}$. But the air fills the whole room, so the height $3\,\text{m}$ belongs in the volume. If you got about $7\cdot10^{3}\,\text{mol}$, the calculation is right, but the factor is greater than $3$, so the order of magnitude is $10^{4}\,\text{mol}$. |
| fi-easy | Virhe: tilavuudeksi otetaan lattian ala $56\,\text{m}^2$. Silloin $n = \tfrac{10^{5}\,\text{Pa}\cdot56\,\text{m}^3}{8{,}31\cdot293\,\text{K}} = 2{,}3\cdot10^{3}\,\text{mol}$. Ilma täyttää kuitenkin koko huoneen, joten korkeus $3\,\text{m}$ kuuluu tilavuuteen. | Virhe: tilavuudeksi otetaan lattian ala $56\,\text{m}^2$. Silloin $n = \tfrac{10^{5}\,\text{Pa}\cdot56\,\text{m}^3}{8{,}31\cdot293\,\text{K}} = 2{,}3\cdot10^{3}\,\text{mol}$. Ilma täyttää kuitenkin koko huoneen, joten korkeus $3\,\text{m}$ kuuluu tilavuuteen. Jos sait noin $7\cdot10^{3}\,\text{mol}$, lasku on oikein, mutta kerroin on yli $3$, joten suuruusluokka on $10^{4}\,\text{mol}$. |

### exercises.json level2[fy3-10-L2-10].reasons[3].feedback

| kieli | NYT | UUSI |
|---|---|---|
| fi | Yhtälö pätee vain kelvineillä: $T = 293\,\text{K}$. Luvulla $20$ tulos olisi $14{,}6$-kertainen. | Yhtälö pätee vain kelvineillä: $T = 293\,\text{K}$. Luvulla $20$ tulos olisi noin $15$-kertainen. |
| en | The equation holds only in kelvins: $T = 293\,\text{K}$. With $20$ the result would be $14.6$ times too large. | The equation holds only in kelvins: $T = 293\,\text{K}$. With $20$ the result would be about $15$ times too large. |
| fi-easy | Yhtälö pätee vain kelvineillä: $T = 293\,\text{K}$. Luvulla $20$ tulos olisi $14{,}6$-kertainen. | Yhtälö pätee vain kelvineillä: $T = 293\,\text{K}$. Luvulla $20$ tulos olisi noin $15$-kertainen. |


## FY3/fy3-10/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (129 passed, 0 failed) | ok   inquiry (132 passed, 0 failed) |
| fi | fy3-10: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) | fy3-10: reviewed (science=PASS, pedagogy=PASS, visual=PASS); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY3/fy3-12/exercises

### exercises.json level1[fy3-12-L1-09].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Hirsimökin seinä on tehty männystä yhtenä hirsikerroksena. Seinän pinta-ala on $10\,\text{m}^2$ ja paksuus $d = 0{,}20\,\text{m}$. Seinän U-arvo saadaan kaavasta $U = \dfrac{\lambda}{d}$, jossa $\lambda$ on aineen lämmönjohtavuus. Mökissä on $20\,{}^\circ\text{C}$ ja ulkona $-10\,{}^\circ\text{C}$. | Hirsimökin seinä on tehty männystä yhtenä hirsikerroksena. Seinän pinta-ala on $10\,\text{m}^2$ ja paksuus $d = 0{,}20\,\text{m}$. Seinän U-arvoa arvioidaan kaavalla $U = \dfrac{\lambda}{d}$, jossa $\lambda$ on aineen lämmönjohtavuus. Kaava ei ota huomioon seinän pintojen lämmönvastusta, joten todellinen U-arvo on hieman pienempi. Mökissä on $20\,{}^\circ\text{C}$ ja ulkona $-10\,{}^\circ\text{C}$. |
| en | The wall of a log cabin is made of pine as a single layer of logs. The area of the wall is $10\,\text{m}^2$ and its thickness is $d = 0.20\,\text{m}$. The U-value of the wall is given by $U = \dfrac{\lambda}{d}$, where $\lambda$ is the thermal conductivity of the material. It is $20\,{}^\circ\text{C}$ in the cabin and $-10\,{}^\circ\text{C}$ outdoors. | The wall of a log cabin is made of pine as a single layer of logs. The area of the wall is $10\,\text{m}^2$ and its thickness is $d = 0.20\,\text{m}$. The U-value of the wall is estimated with $U = \dfrac{\lambda}{d}$, where $\lambda$ is the thermal conductivity of the material. The formula leaves out the thermal resistance at the wall's surfaces, so the real U-value is slightly smaller. It is $20\,{}^\circ\text{C}$ in the cabin and $-10\,{}^\circ\text{C}$ outdoors. |
| fi-easy | Hirsimökin seinä on tehty männystä. Seinä on yksi hirsikerros. Seinän pinta-ala on $10\,\text{m}^2$ ja paksuus $d = 0{,}20\,\text{m}$. Seinän U-arvo saadaan kaavasta $U = \dfrac{\lambda}{d}$. Siinä $\lambda$ on aineen lämmönjohtavuus. Se kertoo, kuinka hyvin aine johtaa lämpöä. Mökissä on $20\,{}^\circ\text{C}$ ja ulkona $-10\,{}^\circ\text{C}$. | Hirsimökin seinä on tehty männystä. Seinä on yksi hirsikerros. Seinän pinta-ala on $10\,\text{m}^2$ ja paksuus $d = 0{,}20\,\text{m}$. Seinän U-arvoa arvioidaan kaavalla $U = \dfrac{\lambda}{d}$. Kaava ei ota huomioon seinän pintojen lämmönvastusta. Todellinen U-arvo on siksi hieman pienempi. Siinä $\lambda$ on aineen lämmönjohtavuus. Se kertoo, kuinka hyvin aine johtaa lämpöä. Mökissä on $20\,{}^\circ\text{C}$ ja ulkona $-10\,{}^\circ\text{C}$. |


## FY3/fy3-12/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (60 passed, 0 failed) | ok   inquiry (61 passed, 0 failed) |
| fi | fy3-12: reviewed (science=PASS, pedagogy=PASS, visual=PASS); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy3-12: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY3/fy3-13/exercises

### exercises.json level2[fy3-13-L2-09].tolerance

| kieli | NYT | UUSI |
|---|---|---|
| fi | 0.05 | 0.08 |
| en | 0.05 | 0.08 |
| fi-easy | 0.05 | 0.08 |

### solutions.md fy3-13-L2-09

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Kuvaajan lukeminen:** Ensimmäinen piste on ruudukon risteyksessä $(0\,{}^\circ\text{C};\ 75\,\text{kPa})$. Viimeinen piste on hieman $100\,\text{kPa}$:n viivan yläpuolella, $102{,}5\,\text{kPa}$, lämpötilassa $100\,{}^\circ\text{C}$. Näistä kahdesta pisteestä lasketaan suoran kulmakerroin. Kuvaajan vaaka-akseli ei ulotu nollapaineeseen asti, joten nollakohtaa ei voi lukea kuvaajasta vaan se lasketaan kulmakertoimen avulla. Laskettu arvo hyväksytään $5\,\%$:n toleranssilla. | **Kuvaajan lukeminen:** Ensimmäinen piste on ruudukon risteyksessä $(0\,{}^\circ\text{C};\ 75\,\text{kPa})$. Viimeinen piste on hieman $100\,\text{kPa}$:n viivan yläpuolella, $102{,}5\,\text{kPa}$, lämpötilassa $100\,{}^\circ\text{C}$. Näistä kahdesta pisteestä lasketaan suoran kulmakerroin. Kuvaajan vaaka-akseli ei ulotu nollapaineeseen asti, joten nollakohtaa ei voi lukea kuvaajasta vaan se lasketaan kulmakertoimen avulla. Laskettu arvo hyväksytään $8\,\%$:n toleranssilla. |
| en | The horizontal axis of the graph does not reach the zero-pressure point, so the zero point cannot be read from the graph but is calculated from the slope. The calculated value is accepted within a $5\,\%$ tolerance. | The horizontal axis of the graph does not reach the zero-pressure point, so the zero point cannot be read from the graph but is calculated from the slope. The calculated value is accepted within an $8\,\%$ tolerance. |
| fi-easy | **Kuvaajan lukeminen:** Ensimmäinen piste on ruudukon risteyksessä $(0\,{}^\circ\text{C};\ 75\,\text{kPa})$. Viimeinen piste on lämpötilassa $100\,{}^\circ\text{C}$. Se on hieman $100\,\text{kPa}$:n viivan yläpuolella, $102{,}5\,\text{kPa}$. Näistä pisteistä lasketaan suoran kulmakerroin. Kuvaajan vaaka-akseli ei ulotu nollapaineeseen asti. Siksi nollakohtaa ei voi lukea kuvaajasta. Se lasketaan kulmakertoimen avulla. Laskettu arvo hyväksytään $5\,\%$:n toleranssilla. | **Kuvaajan lukeminen:** Ensimmäinen piste on ruudukon risteyksessä $(0\,{}^\circ\text{C};\ 75\,\text{kPa})$. Viimeinen piste on lämpötilassa $100\,{}^\circ\text{C}$. Se on hieman $100\,\text{kPa}$:n viivan yläpuolella, $102{,}5\,\text{kPa}$. Näistä pisteistä lasketaan suoran kulmakerroin. Kuvaajan vaaka-akseli ei ulotu nollapaineeseen asti. Siksi nollakohtaa ei voi lukea kuvaajasta. Se lasketaan kulmakertoimen avulla. Laskettu arvo hyväksytään $8\,\%$:n toleranssilla. |

### solutions.md fy3-13-L3-05

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** $-17{,}5\,{}^\circ\text{C}$ ja epävarmuus noin $2{,}7\,{}^\circ\text{C}$, eli tulos on $-17{,}5 \pm 2{,}7\,{}^\circ\text{C}$. Rajoittava tieto on paine-ero $94{,}0 - 100{,}4 = -6{,}4\,\text{kPa}$ (kaksi numeroa), joten yksinkertaisimmillaan tulos on $-17 \pm 3\,{}^\circ\text{C}$; desimaali annetaan, jotta tulos vastaa vastauskentän arvoa. | **Vastaus:** $-17{,}5\,{}^\circ\text{C}$ ja epävarmuus noin $2{,}7\,{}^\circ\text{C}$, eli tulos on $-17{,}5 \pm 2{,}7\,{}^\circ\text{C}$. Rajoittava tieto on paine-ero $94{,}0 - 100{,}4 = -6{,}4\,\text{kPa}$ (kaksi numeroa), joten yksinkertaisimmillaan tulos on $-17 \pm 3\,{}^\circ\text{C}$; desimaali annetaan, kun epävarmuuskin ilmoitetaan kymmenesosan tarkkuudella ($2{,}7\,{}^\circ\text{C}$). |
| en | **Answer:** $-17.5\,{}^\circ\text{C}$ with an uncertainty of about $2.7\,{}^\circ\text{C}$, so the result is $-17.5 \pm 2.7\,{}^\circ\text{C}$. The limiting piece of data is the pressure difference $94.0 - 100.4 = -6.4\,\text{kPa}$ (two figures), so in its simplest form the result is $-17 \pm 3\,{}^\circ\text{C}$; the decimal is given so that the result matches the value in the answer field. | **Answer:** $-17.5\,{}^\circ\text{C}$ with an uncertainty of about $2.7\,{}^\circ\text{C}$, so the result is $-17.5 \pm 2.7\,{}^\circ\text{C}$. The limiting piece of data is the pressure difference $94.0 - 100.4 = -6.4\,\text{kPa}$ (two figures), so in its simplest form the result is $-17 \pm 3\,{}^\circ\text{C}$; the decimal is given when the uncertainty is also stated to a tenth of a degree ($2.7\,{}^\circ\text{C}$). |
| fi-easy | **Vastaus:** $-17{,}5\,{}^\circ\text{C}$, ja epävarmuus on noin $2{,}7\,{}^\circ\text{C}$. Tulos on siis $-17{,}5 \pm 2{,}7\,{}^\circ\text{C}$. Rajoittava tieto on paine-ero $94{,}0 - 100{,}4 = -6{,}4\,\text{kPa}$ (kaksi numeroa). Yksinkertaisimmillaan tulos on siis $-17 \pm 3\,{}^\circ\text{C}$. Desimaali annetaan, jotta tulos vastaa vastauskentän arvoa. | **Vastaus:** $-17{,}5\,{}^\circ\text{C}$, ja epävarmuus on noin $2{,}7\,{}^\circ\text{C}$. Tulos on siis $-17{,}5 \pm 2{,}7\,{}^\circ\text{C}$. Rajoittava tieto on paine-ero $94{,}0 - 100{,}4 = -6{,}4\,\text{kPa}$ (kaksi numeroa). Yksinkertaisimmillaan tulos on siis $-17 \pm 3\,{}^\circ\text{C}$. Desimaali annetaan, kun epävarmuuskin ilmoitetaan kymmenesosan tarkkuudella ($2{,}7\,{}^\circ\text{C}$). |


## FY3/fy3-13/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (56 passed, 0 failed) | ok   inquiry (57 passed, 0 failed) |
| fi | fy3-13: reviewed (science=PASS, pedagogy=PASS, visual=PASS); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy3-13: reviewed (science=PASS, pedagogy=PASS, visual=PASS); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY3/fy3-14/exercises

### exercises.json level2[fy3-14-L2-02].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Jääkaapista otetulla jäällä, jonka lämpötila on $0\,{}^\circ\text{C}$, halutaan jäähdyttää $0{,}30\,\text{kg}$ vettä $18\,{}^\circ\text{C}$:sta $0\,{}^\circ\text{C}$:seen. Kuinka monta grammaa jäätä on sulatettava? Oleta, ettei lämpöä siirry ympäristöön. Anna vastaus grammoina. Veden ominaislämpökapasiteetti on $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$ ja jään ominaissulamislämpö on $s = 334\,\tfrac{\text{kJ}}{\text{kg}}$. | Sulavalla jäällä, jonka lämpötila on $0\,{}^\circ\text{C}$, halutaan jäähdyttää $0{,}30\,\text{kg}$ vettä $18\,{}^\circ\text{C}$:sta $0\,{}^\circ\text{C}$:seen. Kuinka monta grammaa jäätä on sulatettava? Oleta, ettei lämpöä siirry ympäristöön. Anna vastaus grammoina. Veden ominaislämpökapasiteetti on $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$ ja jään ominaissulamislämpö on $s = 334\,\tfrac{\text{kJ}}{\text{kg}}$. |
| en | Ice at $0\,{}^\circ\text{C}$ taken from the fridge is used to cool $0.30\,\text{kg}$ of water from $18\,{}^\circ\text{C}$ to $0\,{}^\circ\text{C}$. How many grams of ice must melt? Assume that no heat is transferred to the surroundings. Give the answer in grams. The specific heat capacity of water is $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$ and the specific latent heat of fusion of ice is $s = 334\,\tfrac{\text{kJ}}{\text{kg}}$. | Melting ice at $0\,{}^\circ\text{C}$ is used to cool $0.30\,\text{kg}$ of water from $18\,{}^\circ\text{C}$ to $0\,{}^\circ\text{C}$. How many grams of ice must melt? Assume that no heat is transferred to the surroundings. Give the answer in grams. The specific heat capacity of water is $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$ and the specific latent heat of fusion of ice is $s = 334\,\tfrac{\text{kJ}}{\text{kg}}$. |
| fi-easy | Jääkaapista otetulla jäällä halutaan jäähdyttää $0{,}30\,\text{kg}$ vettä $18\,{}^\circ\text{C}$:sta $0\,{}^\circ\text{C}$:seen. Jään lämpötila on $0\,{}^\circ\text{C}$. Kuinka monta grammaa jäätä on sulatettava? Oleta, ettei lämpöä siirry ympäristöön. Anna vastaus grammoina. Veden ominaislämpökapasiteetti on $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$. Jään ominaissulamislämpö on $s = 334\,\tfrac{\text{kJ}}{\text{kg}}$. | Sulavalla jäällä halutaan jäähdyttää $0{,}30\,\text{kg}$ vettä $18\,{}^\circ\text{C}$:sta $0\,{}^\circ\text{C}$:seen. Jään lämpötila on $0\,{}^\circ\text{C}$. Kuinka monta grammaa jäätä on sulatettava? Oleta, ettei lämpöä siirry ympäristöön. Anna vastaus grammoina. Veden ominaislämpökapasiteetti on $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$. Jään ominaissulamislämpö on $s = 334\,\tfrac{\text{kJ}}{\text{kg}}$. |

### solutions.md fy3-14-L2-04

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** $333\,\tfrac{\text{kJ}}{\text{kg}}$, kolme merkitsevää numeroa, koska jään massa $0{,}0500\,\text{kg}$, veden massa $0{,}200\,\text{kg}$ ja lämpötilaero $30{,}0\,{}^\circ\text{C} - 8{,}1\,{}^\circ\text{C} = 21{,}9\,\text{K}$ ovat kolmella numerolla. | **Vastaus:** $333\,\tfrac{\text{kJ}}{\text{kg}}$, kolme merkitsevää numeroa, koska jään massa $0{,}0500\,\text{kg}$, veden massa $0{,}200\,\text{kg}$ ja lämpötilaero $30{,}0\,{}^\circ\text{C} - 8{,}1\,{}^\circ\text{C} = 21{,}9\,\text{K}$ ovat kolmella numerolla. Lämpötila $8{,}1\,{}^\circ\text{C}$ on kahdella numerolla, mutta se vaikuttaa muuten vain pieneen termiin $m_\text{j} T$, joten se ei rajoita tulosta. |
| en | **Answer:** $333\,\tfrac{\text{kJ}}{\text{kg}}$, three significant figures, because the mass of the ice $0.0500\,\text{kg}$, the mass of the water $0.200\,\text{kg}$ and the temperature difference $30.0\,{}^\circ\text{C} - 8.1\,{}^\circ\text{C} = 21.9\,\text{K}$ have three figures. | **Answer:** $333\,\tfrac{\text{kJ}}{\text{kg}}$, three significant figures, because the mass of the ice $0.0500\,\text{kg}$, the mass of the water $0.200\,\text{kg}$ and the temperature difference $30.0\,{}^\circ\text{C} - 8.1\,{}^\circ\text{C} = 21.9\,\text{K}$ have three figures. The temperature $8.1\,{}^\circ\text{C}$ has two figures, but otherwise it affects only the small term $m_\text{i} T$, so it does not limit the result. |
| fi-easy | **Vastaus:** $333\,\tfrac{\text{kJ}}{\text{kg}}$. Vastauksessa on kolme merkitsevää numeroa. Jään massa $0{,}0500\,\text{kg}$, veden massa $0{,}200\,\text{kg}$ ja lämpötilaero $30{,}0\,{}^\circ\text{C} - 8{,}1\,{}^\circ\text{C} = 21{,}9\,\text{K}$ ovat kolmella numerolla. | **Vastaus:** $333\,\tfrac{\text{kJ}}{\text{kg}}$. Vastauksessa on kolme merkitsevää numeroa. Jään massa $0{,}0500\,\text{kg}$, veden massa $0{,}200\,\text{kg}$ ja lämpötilaero $30{,}0\,{}^\circ\text{C} - 8{,}1\,{}^\circ\text{C} = 21{,}9\,\text{K}$ ovat kolmella numerolla. Lämpötilassa $8{,}1\,{}^\circ\text{C}$ on kaksi numeroa. Se vaikuttaa muuten vain pieneen termiin $m_\text{j} T$, joten se ei rajoita tulosta. |

### solutions.md fy3-14-L3-04

| kieli | NYT | UUSI |
|---|---|---|
| fi | c) Korjattu sulamislämpö on $335\,\tfrac{\text{kJ}}{\text{kg}}$, kolme merkitsevää numeroa kuten massoissa ja lämpötiloissa; se poikkeaa taulukkoarvosta alle $1\,\%$. | c) Korjattu sulamislämpö on $335\,\tfrac{\text{kJ}}{\text{kg}}$, kolme merkitsevää numeroa kuten massoissa ja lämpötilaerossa $23{,}8\,\text{K}$; se poikkeaa taulukkoarvosta alle $1\,\%$. |
| en | c) The corrected latent heat of fusion is $335\,\tfrac{\text{kJ}}{\text{kg}}$, three significant figures like the masses and temperatures; it differs from the table value by less than $1\,\%$. | c) The corrected latent heat of fusion is $335\,\tfrac{\text{kJ}}{\text{kg}}$, three significant figures like the masses and the temperature difference $23.8\,\text{K}$; it differs from the table value by less than $1\,\%$. |
| fi-easy | **Vastaus:** a) Alkuperäiset tulokset ovat mittaukselle 1 noin $331\,\tfrac{\text{kJ}}{\text{kg}}$ ja mittaukselle 2 noin $373\,\tfrac{\text{kJ}}{\text{kg}}$. Jälkimmäinen poikkeaa taulukkoarvosta noin $12\,\%$ ylöspäin. b) Pakastimesta otetun jään lämmittäminen $0\,{}^\circ\text{C}$:seen vei osan veden luovuttamasta lämmöstä. Lasku katsoi sen kuitenkin sulamisen lämmöksi, joten $s$ tuli liian suureksi. c) Korjattu sulamislämpö on $335\,\tfrac{\text{kJ}}{\text{kg}}$. Vastauksessa on kolme merkitsevää numeroa, kuten massoissa ja lämpötiloissa. | **Vastaus:** a) Alkuperäiset tulokset ovat mittaukselle 1 noin $331\,\tfrac{\text{kJ}}{\text{kg}}$ ja mittaukselle 2 noin $373\,\tfrac{\text{kJ}}{\text{kg}}$. Jälkimmäinen poikkeaa taulukkoarvosta noin $12\,\%$ ylöspäin. b) Pakastimesta otetun jään lämmittäminen $0\,{}^\circ\text{C}$:seen vei osan veden luovuttamasta lämmöstä. Lasku katsoi sen kuitenkin sulamisen lämmöksi, joten $s$ tuli liian suureksi. c) Korjattu sulamislämpö on $335\,\tfrac{\text{kJ}}{\text{kg}}$. Vastauksessa on kolme merkitsevää numeroa, kuten massoissa ja lämpötilaerossa $23{,}8\,\text{K}$. |

### solutions.md fy3-14-L3-05

| kieli | NYT | UUSI |
|---|---|---|
| fi | c) Pienin veden alkulämpötila on $29\,{}^\circ\text{C}$, kaksi merkitsevää numeroa, koska mitattu $T = 8{,}1\,{}^\circ\text{C}$ ja massat ovat kahdella tai kolmella numerolla. | c) Pienin veden alkulämpötila on $29\,{}^\circ\text{C}$, kaksi merkitsevää numeroa, koska veden alkulämpötila $40\,{}^\circ\text{C}$ on annettu asteen tarkkuudella. |
| en | c) The lowest initial temperature of the water is $29\,{}^\circ\text{C}$, two significant figures, because the measured $T = 8.1\,{}^\circ\text{C}$ and the masses have two or three figures. | c) The lowest initial temperature of the water is $29\,{}^\circ\text{C}$, two significant figures, because the initial temperature of the water $40\,{}^\circ\text{C}$ is given to the nearest degree. |
| fi-easy | Vastauksessa on kaksi merkitsevää numeroa, koska mitattu $T = 8{,}1\,{}^\circ\text{C}$ ja massat ovat kahdella tai kolmella numerolla. Taulukko on sopusoinnussa: kun $20\,{}^\circ\text{C} < 29\,{}^\circ\text{C}$, jäätä jää. Kun $30\,{}^\circ\text{C} > 29\,{}^\circ\text{C}$, kaikki jää sulaa pienellä ylijäämällä ($T = 0{,}6\,{}^\circ\text{C}$). | Vastauksessa on kaksi merkitsevää numeroa, koska veden alkulämpötila $40\,{}^\circ\text{C}$ on annettu asteen tarkkuudella. Taulukko on sopusoinnussa: kun $20\,{}^\circ\text{C} < 29\,{}^\circ\text{C}$, jäätä jää. Kun $30\,{}^\circ\text{C} > 29\,{}^\circ\text{C}$, kaikki jää sulaa pienellä ylijäämällä ($T = 0{,}6\,{}^\circ\text{C}$). |


## FY3/fy3-14/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (130 passed, 0 failed) | ok   inquiry (133 passed, 0 failed) |


## FY3/fy3-15/exercises

### exercises.json level3[fy3-15-L3-03].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Vertaa tulosta suoraan sähkölämmitykseen ja öljykattilaan (hyötysuhde 0,900) ja päättele, mikä tavoista säästää polttoainetta eniten. | Vertaa tulosta öljykattilaan (hyötysuhde 0,900) ja suoraan sähkölämmitykseen, jossa sähkö muuttuu lämmitysenergiaksi ilman lämpöpumppua, ja päättele, mikä tavoista säästää polttoainetta eniten. |
| en | Compare the result directly with electric heating and an oil boiler (efficiency 0.900) and conclude which way saves the most fuel. | Compare the result with direct electric heating and with an oil boiler (efficiency 0.900) and conclude which way saves the most fuel. |
| fi-easy | Vertaa tulosta suoraan sähkölämmitykseen ja öljykattilaan (hyötysuhde 0,900). Päättele, mikä tavoista säästää polttoainetta eniten. | Vertaa tulosta öljykattilaan (hyötysuhde 0,900). Vertaa sitä myös suoraan sähkölämmitykseen, jossa ei ole lämpöpumppua. Päättele, mikä tavoista säästää polttoainetta eniten. |

### solutions.md fy3-15-L1-04

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** Eniten teho pienenee höyrykierrossa, jossa lämpönä ympäristöön siirtyy $200\,\text{MW}$. Pylväiden $P_1$ ja $P_2$ päät ovat tarkasti ruudukon viivoilla, joten lukemat $350\,\text{MW}$ ja $150\,\text{MW}$ ovat täysiä megawatteja, kolmen numeron arvoja, ja tulos $200\,\text{MW}$ on kolmen merkitsevän numeron tarkkuudella. | **Vastaus:** Eniten teho pienenee höyrykierrossa, jossa lämpönä ympäristöön siirtyy $200\,\text{MW}$. Pylväiden $P_1$ ja $P_2$ päät ovat tarkasti ruudukon viivoilla, joten lukemat ovat $350\,\text{MW}$ ja $150\,\text{MW}$. Kuvaajasta luetun tuloksen $200\,\text{MW}$ tarkkuus on noin kaksi merkitsevää numeroa. |
| en | **Answer:** The power decreases the most in the steam cycle, where $200\,\text{MW}$ is transferred to the surroundings as heat. The ends of the bars $P_1$ and $P_2$ lie exactly on gridlines, so the readings $350\,\text{MW}$ and $150\,\text{MW}$ are whole megawatts with three figures, and the result $200\,\text{MW}$ has three significant figures. | **Answer:** The power decreases the most in the steam cycle, where $200\,\text{MW}$ is transferred to the surroundings as heat. The ends of the bars $P_1$ and $P_2$ lie exactly on gridlines, so the readings are $350\,\text{MW}$ and $150\,\text{MW}$. The result $200\,\text{MW}$, read from a graph, is accurate to about two significant figures. |
| fi-easy | **Vastaus:** Eniten teho pienenee höyrykierrossa. Siinä lämpönä ympäristöön siirtyy $200\,\text{MW}$. Pylväiden $P_1$ ja $P_2$ päät ovat tarkasti ruudukon viivoilla. Lukemat $350\,\text{MW}$ ja $150\,\text{MW}$ ovat siis täysiä megawatteja eli kolmen numeron arvoja. Tulos $200\,\text{MW}$ on kolmen merkitsevän numeron tarkkuudella. | **Vastaus:** Eniten teho pienenee höyrykierrossa. Siinä lämpönä ympäristöön siirtyy $200\,\text{MW}$. Pylväiden $P_1$ ja $P_2$ päät ovat tarkasti ruudukon viivoilla. Lukemat ovat siis $350\,\text{MW}$ ja $150\,\text{MW}$. Tulos $200\,\text{MW}$ on luettu kuvaajasta. Sen tarkkuus on noin kaksi merkitsevää numeroa. |

### solutions.md fy3-15-L2-09

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** $\eta_2 \approx 42{,}9\,\%$, kolme merkitsevää numeroa: pylväiden $P_1$ ja $P_2$ päät ovat tarkasti ruudukon viivoilla, joten lukemat $350\,\text{MW}$ ja $150\,\text{MW}$ ovat täysiä megawatteja, kolmen numeron arvoja. | **Vastaus:** $\eta_2 \approx 43\,\%$, kaksi merkitsevää numeroa, koska tehot luetaan kuvaajasta, jonka ruudukon väli on $50\,\text{MW}$. |
| en | **Answer:** $\eta_2 \approx 42.9\,\%$, three significant figures: the ends of the bars $P_1$ and $P_2$ lie exactly on gridlines, so the readings $350\,\text{MW}$ and $150\,\text{MW}$ are whole megawatts with three figures. | **Answer:** $\eta_2 \approx 43\,\%$, two significant figures, because the powers are read from a graph with a grid spacing of $50\,\text{MW}$. |
| fi-easy | **Vastaus:** $\eta_2 \approx 42{,}9\,\%$. Vastaus annetaan kolmella merkitsevällä numerolla. Pylväiden $P_1$ ja $P_2$ päät ovat tarkasti ruudukon viivoilla, joten lukemat $350\,\text{MW}$ ja $150\,\text{MW}$ ovat täysiä megawatteja eli kolmen numeron arvoja. | **Vastaus:** $\eta_2 \approx 43\,\%$. Vastaus annetaan kahdella merkitsevällä numerolla, koska tehot luetaan kuvaajasta. Kuvaajan ruudukon väli on $50\,\text{MW}$. |


## FY3/fy3-15/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (55 passed, 0 failed) | ok   inquiry (56 passed, 0 failed) |
| fi | fy3-15: reviewed (science=PASS, pedagogy=PASS, visual=PASS); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy3-15: reviewed (science=PASS, pedagogy=PASS, visual=PASS); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY3/fy3-3/exercises

### exercises.json level2[fy3-3-L2-08].tolerance

| kieli | NYT | UUSI |
|---|---|---|
| fi | 0.05 | 0.07 |
| en | 0.05 | 0.07 |
| fi-easy | 0.05 | 0.07 |

### exercises.json level3[fy3-3-L3-04].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | b) Laske otsamittarin keskiarvon ero viitemenetelmän keskiarvoon, $\theta_\text{suu} - \theta_\text{otsa}$, kelvineinä. | b) Laske, kuinka paljon pienempi otsamittarin keskiarvo on kuin viitemenetelmän keskiarvo, $\theta_\text{suu} - \theta_\text{otsa}$, kelvineinä. |
| en | b) Calculate the difference between the mean of the forehead thermometer and the mean of the reference method, $\theta_\text{mouth} - \theta_\text{forehead}$, in kelvins. | b) Calculate how much lower the mean of the forehead thermometer is than the mean of the reference method, $\theta_\text{mouth} - \theta_\text{forehead}$, in kelvins. |
| fi-easy | b) Laske otsamittarin keskiarvon ero viitemenetelmän keskiarvoon, $\theta_\text{suu} - \theta_\text{otsa}$, kelvineinä. | b) Laske, kuinka paljon pienempi otsamittarin keskiarvo on kuin viitemenetelmän keskiarvo, $\theta_\text{suu} - \theta_\text{otsa}$, kelvineinä. |

### solutions.md fy3-3-L2-03

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** $p \approx 48\,\text{kPa}$, kaksi merkitsevää numeroa, koska kuvaajasta luettu paine-ero $27{,}5\,\text{kPa}$ on kolmen numeron arvo mutta lukutarkkuus on noin $1\,\text{kPa}$. | **Vastaus:** $p \approx 48\,\text{kPa}$, kaksi merkitsevää numeroa, koska kuvaajasta luettu paine-ero $27{,}5\,\text{kPa}$ on kolmen numeron arvo mutta lukutarkkuus on noin $2\,\text{kPa}$. |
| en | **Answer:** $p \approx 48\,\text{kPa}$, two significant figures, because the pressure difference $27.5\,\text{kPa}$ read from the graph is a three-figure value but the reading accuracy is about $1\,\text{kPa}$. | **Answer:** $p \approx 48\,\text{kPa}$, two significant figures, because the pressure difference $27.5\,\text{kPa}$ read from the graph is a three-figure value but the reading accuracy is about $2\,\text{kPa}$. |
| fi-easy | **Vastaus:** $p \approx 48\,\text{kPa}$. Vastaus annetaan kahdella merkitsevällä numerolla. Kuvaajasta luettu paine-ero $27{,}5\,\text{kPa}$ on kolmen numeron arvo, mutta lukutarkkuus on vain noin $1\,\text{kPa}$. | **Vastaus:** $p \approx 48\,\text{kPa}$. Vastaus annetaan kahdella merkitsevällä numerolla. Kuvaajasta luettu paine-ero $27{,}5\,\text{kPa}$ on kolmen numeron arvo, mutta lukutarkkuus on vain noin $2\,\text{kPa}$. |

### solutions.md fy3-3-L2-08

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** $\theta \approx 91\,{}^\circ\text{C}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea paineen noin yhden kilopascalin tarkkuudella. Luentavirheen takia $5\,\%$ sisällä oleva arvo $87$–$95\,{}^\circ\text{C}$ hyväksytään. | **Vastaus:** $\theta \approx 91\,{}^\circ\text{C}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea paineen noin kahden kilopascalin tarkkuudella. Luentavirheen takia $7\,\%$ sisällä oleva arvo $85$–$97\,{}^\circ\text{C}$ hyväksytään. |
| en | **Answer:** $\theta \approx 91\,{}^\circ\text{C}$, two significant figures, because the pressure can be read from the graph to about one kilopascal. Because of the reading error, a value within $5\,\%$, $87$ to $95\,{}^\circ\text{C}$, is accepted. | **Answer:** $\theta \approx 91\,{}^\circ\text{C}$, two significant figures, because the pressure can be read from the graph to about two kilopascals. Because of the reading error, a value within $7\,\%$, $85$ to $97\,{}^\circ\text{C}$, is accepted. |
| fi-easy | **Vastaus:** $\theta \approx 91\,{}^\circ\text{C}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea paineen noin yhden kilopascalin tarkkuudella. Luentavirheen takia $5\,\%$ sisällä oleva arvo $87$–$95\,{}^\circ\text{C}$ hyväksytään. | **Vastaus:** $\theta \approx 91\,{}^\circ\text{C}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea paineen noin kahden kilopascalin tarkkuudella. Luentavirheen takia $7\,\%$ sisällä oleva arvo $85$–$97\,{}^\circ\text{C}$ hyväksytään. |

### solutions.md fy3-3-L3-04

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Kysytty:** otsamittarin keskiarvon ero viitemenetelmään, $\Delta\theta = \theta_\text{suu,ka} - \theta_\text{otsa,ka}$, kelvineinä (kohta b) | **Kysytty:** kuinka paljon pienempi otsamittarin keskiarvo on kuin viitemenetelmän keskiarvo, $\Delta\theta = \theta_\text{suu,ka} - \theta_\text{otsa,ka}$, kelvineinä (kohta b) |
| en | **Find:** the difference between the mean of the forehead thermometer and the reference method, $\Delta\theta = \theta_\text{mouth,avg} - \theta_\text{forehead,avg}$, in kelvins (part b) | **Find:** how much lower the mean of the forehead thermometer is than the mean of the reference method, $\Delta\theta = \theta_\text{mouth,avg} - \theta_\text{forehead,avg}$, in kelvins (part b) |
| fi-easy | **Kysytty:** otsamittarin keskiarvon ero viitemenetelmään, $\Delta\theta = \theta_\text{suu,ka} - \theta_\text{otsa,ka}$, kelvineinä (kohta b) | **Kysytty:** kuinka paljon pienempi otsamittarin keskiarvo on kuin viitemenetelmän keskiarvo, $\Delta\theta = \theta_\text{suu,ka} - \theta_\text{otsa,ka}$, kelvineinä (kohta b) |


## FY3/fy3-3/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (128 passed, 0 failed) | ok   inquiry (131 passed, 0 failed) |


## FY3/fy3-4

### inquiry.json activities[exp-1].question.solution

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** $9{,}8\,\text{kPa/m}$ (lukemistasi), kaksi merkitsevää numeroa, koska syvyysero $5{,}0\,\text{m}$ tunnetaan kahden numeron tarkkuudella, vaikka paine-ero $49{,}0\,\text{kPa}$ on kolmen. Mallin arvo on $\rho g = 9{,}81\,\text{kPa/m}$. | **Vastaus:** Paine kasvaa $9{,}8\,\text{kPa}$ jokaista metriä kohti (lukemistasi). Vastauksessa on kaksi merkitsevää numeroa, koska syvyysero $5{,}0\,\text{m}$ tunnetaan kahden numeron tarkkuudella, vaikka paine-ero $49{,}0\,\text{kPa}$ on kolmen. Mallin arvo on $\rho g = 9{,}81\,\text{kPa/m}$. |
| en | **Answer:** $9.8\,\text{kPa/m}$ (from your readings), two significant figures, because the depth difference $5.0\,\text{m}$ is known to two figures, although the pressure difference $49.0\,\text{kPa}$ has three. The value of the model is $\rho g = 9.81\,\text{kPa/m}$. | **Answer:** The pressure grows $9.8\,\text{kPa}$ for each metre (from your readings). There are two significant figures, because the depth difference $5.0\,\text{m}$ is known to two figures, although the pressure difference $49.0\,\text{kPa}$ has three. The value of the model is $\rho g = 9.81\,\text{kPa/m}$. |
| fi-easy | **Vastaus:** $9{,}8\,\text{kPa/m}$ (lukemistasi). Vastauksessa on kaksi merkitsevää numeroa, koska syvyysero $5{,}0\,\text{m}$ tunnetaan kahden numeron tarkkuudella. Paine-ero $49{,}0\,\text{kPa}$ on kolmen numeron tarkkuudella. Mallin arvo on $\rho g = 9{,}81\,\text{kPa/m}$. | **Vastaus:** Paine kasvaa $9{,}8\,\text{kPa}$ jokaista metriä kohti (lukemistasi). Vastauksessa on kaksi merkitsevää numeroa, koska syvyysero $5{,}0\,\text{m}$ tunnetaan kahden numeron tarkkuudella. Paine-ero $49{,}0\,\text{kPa}$ on kolmen numeron tarkkuudella. Mallin arvo on $\rho g = 9{,}81\,\text{kPa/m}$. |


## FY3/fy3-6/exercises

### exercises.json level2[fy3-6-L2-05].answer

| kieli | NYT | UUSI |
|---|---|---|
| fi | 4100 | 4200 |
| en | 4100 | 4200 |
| fi-easy | 4100 | 4200 |

### exercises.json level2[fy3-6-L2-05].data.rows[1][1]

| kieli | NYT | UUSI |
|---|---|---|
| fi | 22.8 | 22.9 |
| en | 22.8 | 22.9 |
| fi-easy | 22.8 | 22.9 |

### exercises.json level2[fy3-6-L2-05].data.rows[2][1]

| kieli | NYT | UUSI |
|---|---|---|
| fi | 25.8 | 25.6 |
| en | 25.8 | 25.6 |
| fi-easy | 25.8 | 25.6 |

### exercises.json level2[fy3-6-L2-05].data.rows[3][1]

| kieli | NYT | UUSI |
|---|---|---|
| fi | 28.9 | 28.6 |
| en | 28.9 | 28.6 |
| fi-easy | 28.9 | 28.6 |

### exercises.json level2[fy3-6-L2-05].data.rows[4][1]

| kieli | NYT | UUSI |
|---|---|---|
| fi | 31.6 | 31.3 |
| en | 31.6 | 31.3 |
| fi-easy | 31.6 | 31.3 |

### exercises.json level2[fy3-6-L2-05].data.rows[5][1]

| kieli | NYT | UUSI |
|---|---|---|
| fi | 34.5 | 34.2 |
| en | 34.5 | 34.2 |
| fi-easy | 34.5 | 34.2 |

### exercises.json level2[fy3-6-L2-05].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | a) Vedä lämpötila-aikakuvaajaan suora pisteiden lomaan. Se kulkee likimain pisteiden $(0\,\text{s};\ 20{,}0\,{}^\circ\text{C})$ ja $(300\,\text{s};\ 34{,}5\,{}^\circ\text{C})$ kautta. Laske suoran kulmakertoimen avulla nesteen ominaislämpökapasiteetti. | a) Vedä lämpötila-aikakuvaajaan suora pisteiden lomaan. Se kulkee likimain pisteiden $(0\,\text{s};\ 20{,}0\,{}^\circ\text{C})$ ja $(300\,\text{s};\ 34{,}2\,{}^\circ\text{C})$ kautta. Laske suoran kulmakertoimen avulla nesteen ominaislämpökapasiteetti. |
| en | a) In the temperature–time graph, draw a straight line that fits the points. The line passes approximately through the points $(0\,\text{s};\ 20.0\,{}^\circ\text{C})$ and $(300\,\text{s};\ 34.5\,{}^\circ\text{C})$. Use the slope of the line to calculate the specific heat capacity of the liquid. | a) In the temperature–time graph, draw a straight line that fits the points. The line passes approximately through the points $(0\,\text{s};\ 20.0\,{}^\circ\text{C})$ and $(300\,\text{s};\ 34.2\,{}^\circ\text{C})$. Use the slope of the line to calculate the specific heat capacity of the liquid. |
| fi-easy | a) Vedä lämpötila-aikakuvaajaan suora pisteiden lomaan. Se kulkee likimain pisteiden $(0\,\text{s};\ 20{,}0\,{}^\circ\text{C})$ ja $(300\,\text{s};\ 34{,}5\,{}^\circ\text{C})$ kautta. Laske suoran kulmakertoimen avulla nesteen ominaislämpökapasiteetti. | a) Vedä lämpötila-aikakuvaajaan suora pisteiden lomaan. Se kulkee likimain pisteiden $(0\,\text{s};\ 20{,}0\,{}^\circ\text{C})$ ja $(300\,\text{s};\ 34{,}2\,{}^\circ\text{C})$ kautta. Laske suoran kulmakertoimen avulla nesteen ominaislämpökapasiteetti. |

### solutions.md fy3-6-L2-05

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Annettu:** $m = 0{,}50\,\text{kg}$, $P = 100\,\text{W}$; suoran päät $(0\,\text{s};\ 20{,}0\,{}^\circ\text{C})$ ja $(300\,\text{s};\ 34{,}5\,{}^\circ\text{C})$; kaikki vastuksen energia siirtyy nesteeseen | **Annettu:** $m = 0{,}50\,\text{kg}$, $P = 100\,\text{W}$; suoran päät $(0\,\text{s};\ 20{,}0\,{}^\circ\text{C})$ ja $(300\,\text{s};\ 34{,}2\,{}^\circ\text{C})$; kaikki vastuksen energia siirtyy nesteeseen |
| fi | **Kuvaajan lukeminen:** Pisteet ovat suoran lomassa: suora antaa ajalla $120\,\text{s}$ arvon $25{,}8\,{}^\circ\text{C}$ ja ajalla $240\,\text{s}$ arvon $31{,}6\,{}^\circ\text{C}$, kuten taulukossa. Suoran päät antavat lämpötilan muutoksen $\Delta T = 34{,}5\,{}^\circ\text{C} - 20{,}0\,{}^\circ\text{C} = 14{,}5\,\text{K}$ ajassa $\Delta t = 300\,\text{s}$, joten kulmakerroin on $\dfrac{\Delta T}{\Delta t} = \dfrac{14{,}5\,\text{K}}{300\,\text{s}} = 0{,}04833\,\tfrac{\text{K}}{\text{s}}$. | **Kuvaajan lukeminen:** Pisteet ovat suoran lomassa: suora antaa ajalla $120\,\text{s}$ arvon $25{,}7\,{}^\circ\text{C}$ ja ajalla $240\,\text{s}$ arvon $31{,}4\,{}^\circ\text{C}$, ja taulukossa ovat $25{,}6\,{}^\circ\text{C}$ ja $31{,}3\,{}^\circ\text{C}$. Suoran päät antavat lämpötilan muutoksen $\Delta T = 34{,}2\,{}^\circ\text{C} - 20{,}0\,{}^\circ\text{C} = 14{,}2\,\text{K}$ ajassa $\Delta t = 300\,\text{s}$, joten kulmakerroin on $\dfrac{\Delta T}{\Delta t} = \dfrac{14{,}2\,\text{K}}{300\,\text{s}} = 0{,}04733\,\tfrac{\text{K}}{\text{s}}$. |
| fi | **Sijoitus:** $c = \dfrac{100\,\tfrac{\text{J}}{\text{s}}}{0{,}50\,\text{kg} \cdot 0{,}04833\,\tfrac{\text{K}}{\text{s}}} = 4138\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$<br>**Vastaus:** $4100\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$, kaksi merkitsevää numeroa kuten massassa $0{,}50\,\text{kg}$. | **Sijoitus:** $c = \dfrac{100\,\tfrac{\text{J}}{\text{s}}}{0{,}50\,\text{kg} \cdot 0{,}04733\,\tfrac{\text{K}}{\text{s}}} = 4225\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$<br>**Vastaus:** $4200\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$, kaksi merkitsevää numeroa kuten massassa $0{,}50\,\text{kg}$. |
| fi | **Järkevyys:** Energiatase: vastus antaa $100\,\text{W} \cdot 300\,\text{s} = 30\,000\,\text{J}$, ja neste vastaanottaa $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 0{,}50\,\text{kg} \cdot 14{,}5\,\text{K} = 30\,378\,\text{J}$. Luvut eroavat noin $1\,\%$, mikä on mittaushajonnan suuruinen, joten häviöt ovat tällä välillä pienet. | **Järkevyys:** Energiatase: vastus antaa $100\,\text{W} \cdot 300\,\text{s} = 30\,000\,\text{J}$, ja neste vastaanottaa $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 0{,}50\,\text{kg} \cdot 14{,}2\,\text{K} = 29\,749\,\text{J}$. Erotus on noin $1\,\%$, joten häviöt ovat tällä välillä pienet, ja laskettu $c$ on hieman taulukkoarvoa suurempi. |
| en | **Given:** $m = 0.50\,\text{kg}$, $P = 100\,\text{W}$; the ends of the line $(0\,\text{s};\ 20.0\,{}^\circ\text{C})$ and $(300\,\text{s};\ 34.5\,{}^\circ\text{C})$; all the energy of the resistor is transferred to the liquid | **Given:** $m = 0.50\,\text{kg}$, $P = 100\,\text{W}$; the ends of the line $(0\,\text{s};\ 20.0\,{}^\circ\text{C})$ and $(300\,\text{s};\ 34.2\,{}^\circ\text{C})$; all the energy of the resistor is transferred to the liquid |
| en | **Reading the graph:** The points lie close to the line: the line gives $25.8\,{}^\circ\text{C}$ at $120\,\text{s}$ and $31.6\,{}^\circ\text{C}$ at $240\,\text{s}$, as in the table. The ends of the line give the change in temperature $\Delta T = 34.5\,{}^\circ\text{C} - 20.0\,{}^\circ\text{C} = 14.5\,\text{K}$ in the time $\Delta t = 300\,\text{s}$, so the slope is $\dfrac{\Delta T}{\Delta t} = \dfrac{14.5\,\text{K}}{300\,\text{s}} = 0.04833\,\tfrac{\text{K}}{\text{s}}$. | **Reading the graph:** The points lie close to the line: the line gives $25.7\,{}^\circ\text{C}$ at $120\,\text{s}$ and $31.4\,{}^\circ\text{C}$ at $240\,\text{s}$, and the table has $25.6\,{}^\circ\text{C}$ and $31.3\,{}^\circ\text{C}$. The ends of the line give the change in temperature $\Delta T = 34.2\,{}^\circ\text{C} - 20.0\,{}^\circ\text{C} = 14.2\,\text{K}$ in the time $\Delta t = 300\,\text{s}$, so the slope is $\dfrac{\Delta T}{\Delta t} = \dfrac{14.2\,\text{K}}{300\,\text{s}} = 0.04733\,\tfrac{\text{K}}{\text{s}}$. |
| en | **Substitution:** $c = \dfrac{100\,\tfrac{\text{J}}{\text{s}}}{0.50\,\text{kg} \cdot 0.04833\,\tfrac{\text{K}}{\text{s}}} = 4138\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$<br>**Answer:** $4100\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$, two significant figures as in the mass $0.50\,\text{kg}$. | **Substitution:** $c = \dfrac{100\,\tfrac{\text{J}}{\text{s}}}{0.50\,\text{kg} \cdot 0.04733\,\tfrac{\text{K}}{\text{s}}} = 4225\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$<br>**Answer:** $4200\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$, two significant figures as in the mass $0.50\,\text{kg}$. |
| en | **Reasonableness:** Energy balance: the resistor gives $100\,\text{W} \cdot 300\,\text{s} = 30\,000\,\text{J}$, and the liquid receives $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 0.50\,\text{kg} \cdot 14.5\,\text{K} = 30\,378\,\text{J}$. The numbers differ by about $1\,\%$, which is the size of the scatter of the measurements, so the losses in this interval are small. | **Reasonableness:** Energy balance: the resistor gives $100\,\text{W} \cdot 300\,\text{s} = 30\,000\,\text{J}$, and the liquid receives $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 0.50\,\text{kg} \cdot 14.2\,\text{K} = 29\,749\,\text{J}$. The difference is about $1\,\%$, so the losses in this interval are small, and the calculated $c$ is slightly greater than the table value. |
| fi-easy | **Annettu:** $m = 0{,}50\,\text{kg}$, $P = 100\,\text{W}$; suoran päät $(0\,\text{s};\ 20{,}0\,{}^\circ\text{C})$ ja $(300\,\text{s};\ 34{,}5\,{}^\circ\text{C})$; kaikki vastuksen energia siirtyy nesteeseen | **Annettu:** $m = 0{,}50\,\text{kg}$, $P = 100\,\text{W}$; suoran päät $(0\,\text{s};\ 20{,}0\,{}^\circ\text{C})$ ja $(300\,\text{s};\ 34{,}2\,{}^\circ\text{C})$; kaikki vastuksen energia siirtyy nesteeseen |
| fi-easy | **Kuvaajan lukeminen:** Pisteet ovat lähellä suoraa. Suora antaa ajalla $120\,\text{s}$ arvon $25{,}8\,{}^\circ\text{C}$ ja ajalla $240\,\text{s}$ arvon $31{,}6\,{}^\circ\text{C}$, kuten taulukossa. Suoran päistä saadaan lämpötilan muutos $\Delta T = 34{,}5\,{}^\circ\text{C} - 20{,}0\,{}^\circ\text{C} = 14{,}5\,\text{K}$ ajassa $\Delta t = 300\,\text{s}$. Kulmakerroin on siis $\dfrac{\Delta T}{\Delta t} = \dfrac{14{,}5\,\text{K}}{300\,\text{s}} = 0{,}04833\,\tfrac{\text{K}}{\text{s}}$. | **Kuvaajan lukeminen:** Pisteet ovat lähellä suoraa. Suora antaa ajalla $120\,\text{s}$ arvon $25{,}7\,{}^\circ\text{C}$ ja ajalla $240\,\text{s}$ arvon $31{,}4\,{}^\circ\text{C}$. Taulukossa ovat $25{,}6\,{}^\circ\text{C}$ ja $31{,}3\,{}^\circ\text{C}$. Suoran päistä saadaan lämpötilan muutos $\Delta T = 34{,}2\,{}^\circ\text{C} - 20{,}0\,{}^\circ\text{C} = 14{,}2\,\text{K}$ ajassa $\Delta t = 300\,\text{s}$. Kulmakerroin on siis $\dfrac{\Delta T}{\Delta t} = \dfrac{14{,}2\,\text{K}}{300\,\text{s}} = 0{,}04733\,\tfrac{\text{K}}{\text{s}}$. |
| fi-easy | **Sijoitus:** $c = \dfrac{100\,\tfrac{\text{J}}{\text{s}}}{0{,}50\,\text{kg} \cdot 0{,}04833\,\tfrac{\text{K}}{\text{s}}} = 4138\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$<br>**Vastaus:** $4100\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$, kaksi merkitsevää numeroa kuten massassa $0{,}50\,\text{kg}$. | **Sijoitus:** $c = \dfrac{100\,\tfrac{\text{J}}{\text{s}}}{0{,}50\,\text{kg} \cdot 0{,}04733\,\tfrac{\text{K}}{\text{s}}} = 4225\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$<br>**Vastaus:** $4200\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$, kaksi merkitsevää numeroa kuten massassa $0{,}50\,\text{kg}$. |
| fi-easy | **Järkevyys:** Energiatase: vastus antaa $100\,\text{W} \cdot 300\,\text{s} = 30\,000\,\text{J}$. Neste vastaanottaa $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 0{,}50\,\text{kg} \cdot 14{,}5\,\text{K} = 30\,378\,\text{J}$. Luvut eroavat noin $1\,\%$. Se on mittausten epätarkkuuden suuruinen, joten häviöt ovat tällä välillä pienet. | **Järkevyys:** Energiatase: vastus antaa $100\,\text{W} \cdot 300\,\text{s} = 30\,000\,\text{J}$. Neste vastaanottaa $4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 0{,}50\,\text{kg} \cdot 14{,}2\,\text{K} = 29\,749\,\text{J}$. Erotus on noin $1\,\%$, joten häviöt ovat tällä välillä pienet. Laskettu $c$ on hieman taulukkoarvoa suurempi. |

### solutions.md fy3-6-L2-07

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Sijoitus:** Osoittaja on $77\,\tfrac{\text{J}}{\text{K}} \cdot 100\,{}^\circ\text{C} + 2095\,\tfrac{\text{J}}{\text{K}} \cdot 20\,{}^\circ\text{C} = 49\,600\,\text{J}$ ja nimittäjä $77\,\tfrac{\text{J}}{\text{K}} + 2095\,\tfrac{\text{J}}{\text{K}} = 2172\,\tfrac{\text{J}}{\text{K}}$, joten $T = \dfrac{49\,600\,\text{J}}{2172\,\tfrac{\text{J}}{\text{K}}} = 22{,}84\,{}^\circ\text{C}$ | **Sijoitus:** Osoittaja on $77\,\tfrac{\text{J}}{\text{K}} \cdot 100\,{}^\circ\text{C} + 2095\,\tfrac{\text{J}}{\text{K}} \cdot 20\,{}^\circ\text{C} = 49\,600\,\tfrac{\text{J}}{\text{K}} \cdot {}^\circ\text{C}$ ja nimittäjä $77\,\tfrac{\text{J}}{\text{K}} + 2095\,\tfrac{\text{J}}{\text{K}} = 2172\,\tfrac{\text{J}}{\text{K}}$, joten $T = \dfrac{49\,600\,\tfrac{\text{J}}{\text{K}} \cdot {}^\circ\text{C}}{2172\,\tfrac{\text{J}}{\text{K}}} = 22{,}84\,{}^\circ\text{C}$ |
| en | **Substitution:** The numerator is $77\,\tfrac{\text{J}}{\text{K}} \cdot 100\,{}^\circ\text{C} + 2095\,\tfrac{\text{J}}{\text{K}} \cdot 20\,{}^\circ\text{C} = 49\,600\,\text{J}$ and the denominator $77\,\tfrac{\text{J}}{\text{K}} + 2095\,\tfrac{\text{J}}{\text{K}} = 2172\,\tfrac{\text{J}}{\text{K}}$, so $T = \dfrac{49\,600\,\text{J}}{2172\,\tfrac{\text{J}}{\text{K}}} = 22.84\,{}^\circ\text{C}$ | **Substitution:** The numerator is $77\,\tfrac{\text{J}}{\text{K}} \cdot 100\,{}^\circ\text{C} + 2095\,\tfrac{\text{J}}{\text{K}} \cdot 20\,{}^\circ\text{C} = 49\,600\,\tfrac{\text{J}}{\text{K}} \cdot {}^\circ\text{C}$ and the denominator $77\,\tfrac{\text{J}}{\text{K}} + 2095\,\tfrac{\text{J}}{\text{K}} = 2172\,\tfrac{\text{J}}{\text{K}}$, so $T = \dfrac{49\,600\,\tfrac{\text{J}}{\text{K}} \cdot {}^\circ\text{C}}{2172\,\tfrac{\text{J}}{\text{K}}} = 22.84\,{}^\circ\text{C}$ |
| fi-easy | **Sijoitus:** Osoittaja on $77\,\tfrac{\text{J}}{\text{K}} \cdot 100\,{}^\circ\text{C} + 2095\,\tfrac{\text{J}}{\text{K}} \cdot 20\,{}^\circ\text{C} = 49\,600\,\text{J}$ ja nimittäjä $77\,\tfrac{\text{J}}{\text{K}} + 2095\,\tfrac{\text{J}}{\text{K}} = 2172\,\tfrac{\text{J}}{\text{K}}$, joten $T = \dfrac{49\,600\,\text{J}}{2172\,\tfrac{\text{J}}{\text{K}}} = 22{,}84\,{}^\circ\text{C}$ | **Sijoitus:** Osoittaja on $77\,\tfrac{\text{J}}{\text{K}} \cdot 100\,{}^\circ\text{C} + 2095\,\tfrac{\text{J}}{\text{K}} \cdot 20\,{}^\circ\text{C} = 49\,600\,\tfrac{\text{J}}{\text{K}} \cdot {}^\circ\text{C}$ ja nimittäjä $77\,\tfrac{\text{J}}{\text{K}} + 2095\,\tfrac{\text{J}}{\text{K}} = 2172\,\tfrac{\text{J}}{\text{K}}$, joten $T = \dfrac{49\,600\,\tfrac{\text{J}}{\text{K}} \cdot {}^\circ\text{C}}{2172\,\tfrac{\text{J}}{\text{K}}} = 22{,}84\,{}^\circ\text{C}$ |


## FY3/fy3-6/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (127 passed, 0 failed) | ok   inquiry (130 passed, 0 failed) |
| fi | fy3-6: draft (science=stale, pedagogy=stale, visual=stale, legacy=stale); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy3-6: draft (science=stale, pedagogy=stale, visual=stale, legacy=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY3/fy3-8/exercises

### exercises.json level2[fy3-8-L2-05].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | c) Vertaa tulosta lämpötilassa $20\,{}^\circ\text{C}$ pätevään arvoon $\gamma = 210 \cdot 10^{-6}\,\tfrac{1}{\text{K}}$ ja selitä, miksi vesi poikkeaa muista nesteistä lämpötilavälillä $0\,{}^\circ\text{C} \ldots 4\,{}^\circ\text{C}$ ja miksi syvän järven pohjalla veden lämpötila on talvella noin $4\,{}^\circ\text{C}$. | c) Vertaa tulosta lämpötilassa $20\,{}^\circ\text{C}$ pätevään arvoon $\gamma = 210 \cdot 10^{-6}\,\tfrac{1}{\text{K}}$ ja selitä, miten vesi poikkeaa muista nesteistä lämpötilavälillä $0\,{}^\circ\text{C} \ldots 4\,{}^\circ\text{C}$ ja miksi syvän järven pohjalla veden lämpötila on talvella noin $4\,{}^\circ\text{C}$. |
| en | c) Compare the result with the value $\gamma = 210 \cdot 10^{-6}\,\tfrac{1}{\text{K}}$ valid at $20\,{}^\circ\text{C}$ and explain why water differs from other liquids over the temperature range $0\,{}^\circ\text{C} \ldots 4\,{}^\circ\text{C}$ and why the temperature of the water at the bottom of a deep lake in winter is about $4\,{}^\circ\text{C}$. | c) Compare the result with the value $\gamma = 210 \cdot 10^{-6}\,\tfrac{1}{\text{K}}$ valid at $20\,{}^\circ\text{C}$ and explain how water differs from other liquids over the temperature range $0\,{}^\circ\text{C} \ldots 4\,{}^\circ\text{C}$ and why the temperature of the water at the bottom of a deep lake in winter is about $4\,{}^\circ\text{C}$. |
| fi-easy | c) Vertaa tulosta arvoon $\gamma = 210 \cdot 10^{-6}\,\tfrac{1}{\text{K}}$, joka pätee lämpötilassa $20\,{}^\circ\text{C}$. Selitä, miksi vesi poikkeaa muista nesteistä lämpötilavälillä $0\,{}^\circ\text{C} \ldots 4\,{}^\circ\text{C}$. Selitä myös, miksi syvän järven pohjalla veden lämpötila on talvella noin $4\,{}^\circ\text{C}$. | c) Vertaa tulosta arvoon $\gamma = 210 \cdot 10^{-6}\,\tfrac{1}{\text{K}}$, joka pätee lämpötilassa $20\,{}^\circ\text{C}$. Selitä, miten vesi poikkeaa muista nesteistä lämpötilavälillä $0\,{}^\circ\text{C} \ldots 4\,{}^\circ\text{C}$. Selitä myös, miksi syvän järven pohjalla veden lämpötila on talvella noin $4\,{}^\circ\text{C}$. |

### exercises.json level2[fy3-8-L2-11].choices[0].feedback

| kieli | NYT | UUSI |
|---|---|---|
| fi | Tämä syntyy, jos $\Delta T$ jää pois: $\alpha l_0 = 0{,}012\,\text{m}$. Muutos on verrannollinen myös lämpötilan muutokseen. | Tämä syntyy, jos $\Delta T$ jää pois: $\alpha l_0 = 0{,}012\,\tfrac{\text{m}}{\text{K}}$. Se on pidennys yhtä kelviniä kohti. Muutos on verrannollinen myös lämpötilan muutokseen. |
| en | This comes from leaving $\Delta T$ out: $\alpha l_0 = 0.012\,\text{m}$. The change is also proportional to the change in temperature. | This comes from leaving $\Delta T$ out: $\alpha l_0 = 0.012\,\tfrac{\text{m}}{\text{K}}$. That is the elongation per kelvin. The change is also proportional to the change in temperature. |
| fi-easy | Tämä syntyy, jos $\Delta T$ jää pois: $\alpha l_0 = 0{,}012\,\text{m}$. Muutos on verrannollinen myös lämpötilan muutokseen. | Tämä syntyy, jos $\Delta T$ jää pois: $\alpha l_0 = 0{,}012\,\tfrac{\text{m}}{\text{K}}$. Se on pidennys yhtä kelviniä kohti. Muutos on verrannollinen myös lämpötilan muutokseen. |

### solutions.md fy3-8-L2-05

| kieli | NYT | UUSI |
|---|---|---|
| fi | Talvella järven pintavesi jäähtyy, tihenee ja vajoaa, kunnes koko vesi on noin $4\,{}^\circ\text{C}$:ssa. Sen jälkeen kylmempi vesi on kevyempää ja jää pintaan, joten pohjan vesi pysyy noin $4\,{}^\circ\text{C}$:ssa ja järvi jäätyy pinnalta. | Syksyllä järven pintavesi jäähtyy, tihenee ja vajoaa, kunnes koko vesi on noin $4\,{}^\circ\text{C}$:ssa. Sen jälkeen kylmempi vesi on harvempaa ja jää pintaan, joten pohjan vesi pysyy talvellakin noin $4\,{}^\circ\text{C}$:ssa ja järvi jäätyy pinnalta. |
| en | In winter the surface water of a lake cools, becomes denser and sinks until all the water is at about $4\,{}^\circ\text{C}$. | In autumn the surface water of a lake cools, becomes denser and sinks until all the water is at about $4\,{}^\circ\text{C}$. |
| en | After that the colder water is lighter and stays at the surface, so the water at the bottom stays at about $4\,{}^\circ\text{C}$ and the lake freezes from the surface. | After that the colder water is less dense and stays at the surface, so even in winter the water at the bottom stays at about $4\,{}^\circ\text{C}$ and the lake freezes from the surface. |
| fi-easy | Talvella järven pintavesi jäähtyy, tihenee ja vajoaa. Tämä jatkuu, kunnes koko vesi on noin $4\,{}^\circ\text{C}$:ssa. | Syksyllä järven pintavesi jäähtyy, tihenee ja vajoaa. Tämä jatkuu, kunnes koko vesi on noin $4\,{}^\circ\text{C}$:ssa. |
| fi-easy | Sen jälkeen kylmempi vesi on kevyempää ja jää pintaan. Pohjan vesi pysyy noin $4\,{}^\circ\text{C}$:ssa, ja järvi jäätyy pinnalta. | Sen jälkeen kylmempi vesi on kevyempää ja jää pintaan. Pohjan vesi pysyy talvellakin noin $4\,{}^\circ\text{C}$:ssa, ja järvi jäätyy pinnalta. |

### solutions.md fy3-8-L2-09

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Periaate:** Mittauspisteet ovat suoralla, joten pituuden muutos on suoraan verrannollinen lämpötilan muutokseen: $\Delta l = k\,\Delta T$. Kulmakerroin $k$ saadaan kuvaajan päätepisteistä, ja sen avulla ratkaistaan $\Delta T$. | **Periaate:** Kuvaaja on suora, joten pituuden muutos on suoraan verrannollinen lämpötilan muutokseen: $\Delta l = k\,\Delta T$. Kulmakerroin $k$ saadaan kuvaajan päätepisteistä, ja sen avulla ratkaistaan $\Delta T$. |
| fi | **Vastaus:** $53\,{}^\circ\text{C}$, kaksi merkitsevää numeroa kuten tiedossa $2{,}0\,\text{mm}$. Arvot luetaan ruudukon risteyksistä, joten hyväksytään $51{,}7\ldots54{,}9\,{}^\circ\text{C}$. | **Vastaus:** $53\,{}^\circ\text{C}$, kaksi merkitsevää numeroa kuten tiedossa $2{,}0\,\text{mm}$. Lämpötilan voi lukea myös suoraan kuvaajasta korkeudelta $2{,}0\,\text{mm}$. Lukemistarkkuuden vuoksi hyväksytään $51{,}7\ldots54{,}9\,{}^\circ\text{C}$. |
| en | **Principle:** The measurement points lie on a line, so the change in length is directly proportional to the change in temperature: $\Delta l = k\,\Delta T$. The slope $k$ comes from the end points of the graph, and it is used to solve $\Delta T$. | **Principle:** The graph is a straight line, so the change in length is directly proportional to the change in temperature: $\Delta l = k\,\Delta T$. The slope $k$ comes from the end points of the graph, and it is used to solve $\Delta T$. |
| en | **Answer:** $53\,{}^\circ\text{C}$, two significant figures, like the datum $2.0\,\text{mm}$. The values are read from grid intersections, so $51.7\ldots54.9\,{}^\circ\text{C}$ is accepted. | **Answer:** $53\,{}^\circ\text{C}$, two significant figures, like the datum $2.0\,\text{mm}$. The temperature can also be read directly from the graph at the height $2.0\,\text{mm}$. Because of the reading accuracy, $51.7\ldots54.9\,{}^\circ\text{C}$ is accepted. |
| fi-easy | **Periaate:** Mittauspisteet ovat suoralla. Siksi pituuden muutos on suoraan verrannollinen lämpötilan muutokseen: $\Delta l = k\,\Delta T$. Kulmakerroin $k$ saadaan kuvaajan päätepisteistä. Sen avulla ratkaistaan $\Delta T$. | **Periaate:** Kuvaaja on suora. Siksi pituuden muutos on suoraan verrannollinen lämpötilan muutokseen: $\Delta l = k\,\Delta T$. Kulmakerroin $k$ saadaan kuvaajan päätepisteistä. Sen avulla ratkaistaan $\Delta T$. |
| fi-easy | **Vastaus:** $53\,{}^\circ\text{C}$, kaksi merkitsevää numeroa kuten tiedossa $2{,}0\,\text{mm}$. Arvot luetaan ruudukon risteyksistä. Siksi hyväksytään $51{,}7\ldots54{,}9\,{}^\circ\text{C}$. | **Vastaus:** $53\,{}^\circ\text{C}$, kaksi merkitsevää numeroa kuten tiedossa $2{,}0\,\text{mm}$. Lämpötilan voi lukea myös suoraan kuvaajasta korkeudelta $2{,}0\,\text{mm}$. Lukemistarkkuuden vuoksi hyväksytään $51{,}7\ldots54{,}9\,{}^\circ\text{C}$. |


## FY3/fy3-8/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (130 passed, 0 failed) | ok   inquiry (134 passed, 0 failed) |
| fi | fy3-8: draft (science=stale, pedagogy=stale, visual=stale, legacy=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) | fy3-8: reviewed (science=PASS, pedagogy=PASS, visual=PASS, legacy=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY3/fy3-9/exercises

### solutions.md fy3-9-L3-02

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Järkevyys:** Kokonaispaine pienenee noin $14\,\%$ ($253/293 \approx 0{,}86$): $351\,\text{kPa} \cdot 0{,}86 \approx 303\,\text{kPa}$. Jos lukema sijoitettaisiin suoraan kaavaan, tulos olisi $250\,\text{kPa} \cdot 0{,}86 \approx 216\,\text{kPa}$, mikä on väärin, koska ylipaine ei ole verrannollinen lämpötilaan. Lukema laskee $250\,\text{kPa}$:sta $202\,\text{kPa}$:iin eli lähes viidenneksen, joten renkaat kannattaa tarkistaa pakkasella. | **Järkevyys:** Kokonaispaine pienenee noin $14\,\%$ ($253/293 \approx 0{,}864$): $351\,\text{kPa} \cdot 0{,}864 \approx 303\,\text{kPa}$. Jos lukema sijoitettaisiin suoraan kaavaan, tulos olisi $250\,\text{kPa} \cdot 0{,}864 \approx 216\,\text{kPa}$, mikä on väärin, koska ylipaine ei ole verrannollinen lämpötilaan. Lukema laskee $250\,\text{kPa}$:sta $202\,\text{kPa}$:iin eli lähes viidenneksen, joten renkaat kannattaa tarkistaa pakkasella. |
| en | **Reasonableness:** The total pressure decreases by about $14\,\%$ ($253/293 \approx 0.86$): $351\,\text{kPa} \cdot 0.86 \approx 303\,\text{kPa}$. If the reading were substituted directly into the formula, the result would be $250\,\text{kPa} \cdot 0.86 \approx 216\,\text{kPa}$, which is wrong, because the gauge pressure is not proportional to the temperature. | **Reasonableness:** The total pressure decreases by about $14\,\%$ ($253/293 \approx 0.864$): $351\,\text{kPa} \cdot 0.864 \approx 303\,\text{kPa}$. If the reading were substituted directly into the formula, the result would be $250\,\text{kPa} \cdot 0.864 \approx 216\,\text{kPa}$, which is wrong, because the gauge pressure is not proportional to the temperature. |
| fi-easy | **Järkevyys:** Kokonaispaine pienenee noin $14\,\%$ ($253/293 \approx 0{,}86$): $351\,\text{kPa} \cdot 0{,}86 \approx 303\,\text{kPa}$. Jos lukema sijoitettaisiin suoraan kaavaan, tulos olisi $250\,\text{kPa} \cdot 0{,}86 \approx 216\,\text{kPa}$. Se on väärin, koska ylipaine ei ole verrannollinen lämpötilaan. Lukema laskee $250\,\text{kPa}$:sta $202\,\text{kPa}$:iin eli lähes viidenneksen. Renkaat kannattaa siis tarkistaa pakkasella. | **Järkevyys:** Kokonaispaine pienenee noin $14\,\%$ ($253/293 \approx 0{,}864$): $351\,\text{kPa} \cdot 0{,}864 \approx 303\,\text{kPa}$. Jos lukema sijoitettaisiin suoraan kaavaan, tulos olisi $250\,\text{kPa} \cdot 0{,}864 \approx 216\,\text{kPa}$. Se on väärin, koska ylipaine ei ole verrannollinen lämpötilaan. Lukema laskee $250\,\text{kPa}$:sta $202\,\text{kPa}$:iin eli lähes viidenneksen. Renkaat kannattaa siis tarkistaa pakkasella. |


## FY3/fy3-9/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | ok   inquiry (131 passed, 0 failed) | ok   inquiry (134 passed, 0 failed) |
| fi | fy3-9: draft (science=stale, pedagogy=stale, visual=stale); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy3-9: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY4/fy4-12/exercises

### exercises.json level2[fy4-12-L2-08].answer

| kieli | NYT | UUSI |
|---|---|---|
| fi | Kuvaaja 3 | Kuvaaja 4 |
| en | Graph 3 | Graph 4 |
| fi-easy | Kuvaaja 3 | Kuvaaja 4 |

### exercises.json level2[fy4-12-L2-08].choices[0].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Kuvaaja 1 | Kuvaaja 2 |
| en | Graph 1 | Graph 2 |
| fi-easy | Kuvaaja 1 | Kuvaaja 2 |

### exercises.json level2[fy4-12-L2-08].choices[1].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Kuvaaja 2 | Kuvaaja 3 |
| en | Graph 2 | Graph 3 |
| fi-easy | Kuvaaja 2 | Kuvaaja 3 |

### exercises.json level2[fy4-12-L2-08].choices[2].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Kuvaaja 3 | Kuvaaja 4 |
| en | Graph 3 | Graph 4 |
| fi-easy | Kuvaaja 3 | Kuvaaja 4 |

### exercises.json level2[fy4-12-L2-08].choices[3].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Kuvaaja 4 | Kuvaaja 1 |
| en | Graph 4 | Graph 1 |
| fi-easy | Kuvaaja 4 | Kuvaaja 1 |

### solutions.md fy4-12-L2-08

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Mallivastaus:** Oikea on kuvaaja 3. Auton nopeus on | **Mallivastaus:** Oikea on kuvaaja 4. Auton nopeus on |
| fi | Kuvaaja 3 kulkee pisteiden $(0;\ 20\,\text{m/s})$, $(4{,}0\,\text{s};\ 12\,\text{m/s})$ ja $(10\,\text{s};\ 0)$ kautta. Kohtaaminen hetkellä $8{,}0\,\text{s}$ ei näy nopeuskuvaajan leikkauspisteenä. Tarkistus paikoista hetkellä $t = 8{,}0\,\text{s}$: | Kuvaaja 4 kulkee pisteiden $(0;\ 20\,\text{m/s})$, $(4{,}0\,\text{s};\ 12\,\text{m/s})$ ja $(10\,\text{s};\ 0)$ kautta. Kohtaaminen hetkellä $8{,}0\,\text{s}$ ei näy nopeuskuvaajan leikkauspisteenä. Tarkistus paikoista hetkellä $t = 8{,}0\,\text{s}$: |
| fi | Kuvaajassa 2 leikkaus on hetkellä $8{,}0\,\text{s}$, mikä sekoittaa saman nopeuden ja kohtaamisen. Kuvaajassa 1 nopeus pienenee kaarevasti, vaikka tasaisesti hidastuvan nopeus on suora. Kuvaajassa 4 auto alkaa mopon nopeudella, ikään kuin sama paikka tarkoittaisi samaa nopeutta. | Kuvaajassa 3 leikkaus on hetkellä $8{,}0\,\text{s}$, mikä sekoittaa saman nopeuden ja kohtaamisen. Kuvaajassa 2 nopeus pienenee kaarevasti, vaikka tasaisesti hidastuvan nopeus on suora. Kuvaajassa 1 auto alkaa mopon nopeudella, ikään kuin sama paikka tarkoittaisi samaa nopeutta. |
| fi | **Kuvaajan lukeminen:** Jokaisesta kuvaajasta luetaan auton nopeus hetkillä $0$, $4\,\text{s}$ ja $10\,\text{s}$ sekä mopon vaakasuoran suoran korkeus. Vain kuvaajassa 3 auton suora alkaa arvosta $20\,\text{m/s}$, leikkaa mopon suoran $12\,\text{m/s}$ hetkellä $4\,\text{s}$ ja päättyy nollaan hetkellä $10\,\text{s}$. | **Kuvaajan lukeminen:** Jokaisesta kuvaajasta luetaan auton nopeus hetkillä $0$, $4\,\text{s}$ ja $10\,\text{s}$ sekä mopon vaakasuoran suoran korkeus. Vain kuvaajassa 4 auton suora alkaa arvosta $20\,\text{m/s}$, leikkaa mopon suoran $12\,\text{m/s}$ hetkellä $4\,\text{s}$ ja päättyy nollaan hetkellä $10\,\text{s}$. |
| en | **Model answer:** The correct one is graph 3. The velocity of the car is | **Model answer:** The correct one is graph 4. The velocity of the car is |
| en | Graph 3 passes through the points $(0;\ 20\,\text{m/s})$, $(4.0\,\text{s};\ 12\,\text{m/s})$ and $(10\,\text{s};\ 0)$. The meeting at the moment $8.0\,\text{s}$ does not show as the intersection of the velocity graphs. Check of the positions at the moment $t = 8.0\,\text{s}$: | Graph 4 passes through the points $(0;\ 20\,\text{m/s})$, $(4.0\,\text{s};\ 12\,\text{m/s})$ and $(10\,\text{s};\ 0)$. The meeting at the moment $8.0\,\text{s}$ does not show as the intersection of the velocity graphs. Check of the positions at the moment $t = 8.0\,\text{s}$: |
| en | In graph 2 the intersection is at the moment $8.0\,\text{s}$, which confuses the same velocity with the meeting. In graph 1 the velocity decreases along a curve, although the velocity of a uniformly decelerating body is a straight line. | In graph 3 the intersection is at the moment $8.0\,\text{s}$, which confuses the same velocity with the meeting. In graph 2 the velocity decreases along a curve, although the velocity of a uniformly decelerating body is a straight line. |
| en | In graph 4 the car starts with the velocity of the moped, as if the same place meant the same velocity. | In graph 1 the car starts with the velocity of the moped, as if the same place meant the same velocity. |
| en | Only in graph 3 does the line of the car start at $20\,\text{m/s}$, intersect the line of the moped, $12\,\text{m/s}$, at $4\,\text{s}$ and end at zero at $10\,\text{s}$. | Only in graph 4 does the line of the car start at $20\,\text{m/s}$, intersect the line of the moped, $12\,\text{m/s}$, at $4\,\text{s}$ and end at zero at $10\,\text{s}$. |
| fi-easy | **Mallivastaus:** Oikea on kuvaaja 3. Auton nopeus on | **Mallivastaus:** Oikea on kuvaaja 4. Auton nopeus on |
| fi-easy | Kuvaaja 3 kulkee pisteiden $(0;\ 20\,\text{m/s})$, $(4{,}0\,\text{s};\ 12\,\text{m/s})$ ja $(10\,\text{s};\ 0)$ kautta. Kohtaaminen hetkellä $8{,}0\,\text{s}$ ei näy nopeuskuvaajan leikkauspisteenä. Tarkistetaan paikat hetkellä $t = 8{,}0\,\text{s}$: | Kuvaaja 4 kulkee pisteiden $(0;\ 20\,\text{m/s})$, $(4{,}0\,\text{s};\ 12\,\text{m/s})$ ja $(10\,\text{s};\ 0)$ kautta. Kohtaaminen hetkellä $8{,}0\,\text{s}$ ei näy nopeuskuvaajan leikkauspisteenä. Tarkistetaan paikat hetkellä $t = 8{,}0\,\text{s}$: |
| fi-easy | Kuvaajassa 2 leikkaus on hetkellä $8{,}0\,\text{s}$. Siinä sekoitetaan sama nopeus ja kohtaaminen. Kuvaajassa 1 nopeus pienenee kaarevasti, vaikka tasaisesti hidastuvan nopeus on suora. Kuvaajassa 4 auto alkaa mopon nopeudella, ikään kuin sama paikka tarkoittaisi samaa nopeutta. | Kuvaajassa 3 leikkaus on hetkellä $8{,}0\,\text{s}$. Siinä sekoitetaan sama nopeus ja kohtaaminen. Kuvaajassa 2 nopeus pienenee kaarevasti, vaikka tasaisesti hidastuvan nopeus on suora. Kuvaajassa 1 auto alkaa mopon nopeudella, ikään kuin sama paikka tarkoittaisi samaa nopeutta. |
| fi-easy | **Kuvaajan lukeminen:** Jokaisesta kuvaajasta luetaan auton nopeus hetkillä $0$, $4\,\text{s}$ ja $10\,\text{s}$. Luetaan myös mopon vaakasuoran suoran korkeus. Vain kuvaajassa 3 auton suora alkaa arvosta $20\,\text{m/s}$. Se leikkaa mopon suoran, $12\,\text{m/s}$, hetkellä $4\,\text{s}$ ja päättyy nollaan hetkellä $10\,\text{s}$. | **Kuvaajan lukeminen:** Jokaisesta kuvaajasta luetaan auton nopeus hetkillä $0$, $4\,\text{s}$ ja $10\,\text{s}$. Luetaan myös mopon vaakasuoran suoran korkeus. Vain kuvaajassa 4 auton suora alkaa arvosta $20\,\text{m/s}$. Se leikkaa mopon suoran, $12\,\text{m/s}$, hetkellä $4\,\text{s}$ ja päättyy nollaan hetkellä $10\,\text{s}$. |


## FY4/fy4-14

### exit-ticket.json [1].a

| kieli | NYT | UUSI |
|---|---|---|
| en | During the rise air resistance points against the velocity, that is down, in the same direction as the weight. The net force $mg + F_\text{v}$ is greater than the weight, so the magnitude of the acceleration $g + \tfrac{F_\text{v}}{m}$ is greater than $g$. | During the rise air resistance points against the velocity, that is down, in the same direction as the weight. The net force $mg + F_\text{d}$ is greater than the weight, so the magnitude of the acceleration $g + \tfrac{F_\text{d}}{m}$ is greater than $g$. |

### figures.json F_v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | F_d |

### figures.json Kaksi tilannetta, mittakaavassa: suoraan ylös heitetty pallo, kun ilmanvastusta ei jätetä huomiotta. Ylhäällä tilannekuvat ja alhaalla voimakuviot, joissa pallo on suorakulmio. Vasemmalla pallo nousee: sininen nopeusnuoli ylös. Voimakuviossa paino G keskipisteestä alas ja ilmanvastus F_v ylhäältä alas yläpintaan asti. Erillään vihreä ontto kokonaisvoiman nuoli alas, painoa pidempi, ja oranssi kiihtyvyysnuoli alas. Oikealla pallo putoaa takaisin: nopeusnuoli alas. Voimakuviossa paino alas ja ilmanvastus alhaalta ylös alapintaan asti. Kokonaisvoiman nuoli alas on painoa lyhyempi, ja kiihtyvyysnuoli on lyhyempi kuin vasemmalla.

| kieli | NYT | UUSI |
|---|---|---|
| en | Two situations, to scale: a ball thrown straight up, when air resistance is not ignored. At the top are situation pictures and at the bottom free-body diagrams in which the ball is a rectangle. On the left the ball rises: a blue velocity arrow up. In the free-body diagram the weight G from the centre down and the air resistance F_v pointing down and ending at the top surface. Separately a green hollow net force arrow down, longer than the weight, and an orange acceleration arrow down. On the right the ball falls back: a velocity arrow down. In the free-body diagram the weight down and the air resistance pointing up and ending at the bottom surface. The net force arrow down is shorter than the weight, and the acceleration arrow is shorter than on the left. | Two situations, to scale: a ball thrown straight up, when air resistance is not ignored. At the top are situation pictures and at the bottom free-body diagrams in which the ball is a rectangle. On the left the ball rises: a blue velocity arrow up. In the free-body diagram the weight G from the centre down and the air resistance F_d pointing down and ending at the top surface. Separately a green hollow net force arrow down, longer than the weight, and an orange acceleration arrow down. On the right the ball falls back: a velocity arrow down. In the free-body diagram the weight down and the air resistance pointing up and ending at the bottom surface. The net force arrow down is shorter than the weight, and the acceleration arrow is shorter than on the left. |

### figures.json Kolme vaihetta laskuvarjohyppääjän pudotuksesta vatsa alaspäin, mittakaavassa. Ylhäällä tilannekuvat ja alhaalla voimakuviot, joissa hyppääjä on suorakulmio. Vasemmalla heti hypyn jälkeen: hyppääjä lähtee ilman suhteen levosta, nopeus on nolla, voimakuviossa on vain paino G keskipisteestä alas, ja oranssi kiihtyvyysnuoli osoittaa alas. Keskellä hyppääjä kiihtyy: sininen nopeusnuoli alas, paino G alas ja ilmanvastus F_v alhaalta ylös alapintaan asti, puolet painon pituudesta, ja kiihtyvyysnuoli on lyhyempi. Oikealla rajanopeus: pitkä nopeusnuoli alas, ilmanvastus yhtä pitkä kuin paino, ja kiihtyvyys on nolla.

| kieli | NYT | UUSI |
|---|---|---|
| en | Three stages of a skydiver's fall belly down, to scale. At the top are situation pictures and at the bottom free-body diagrams in which the skydiver is a rectangle. On the left, right after the jump: the skydiver starts from rest relative to the air, the speed is zero, the free-body diagram has only the weight G from the centre down, and the orange acceleration arrow points down. In the middle the skydiver accelerates: a blue velocity arrow down, the weight G down and the air resistance F_v from the bottom up to the bottom surface, half the length of the weight, and the acceleration arrow is shorter. On the right terminal velocity: a long velocity arrow down, the air resistance as long as the weight, and the acceleration is zero. | Three stages of a skydiver's fall belly down, to scale. At the top are situation pictures and at the bottom free-body diagrams in which the skydiver is a rectangle. On the left, right after the jump: the skydiver starts from rest relative to the air, the speed is zero, the free-body diagram has only the weight G from the centre down, and the orange acceleration arrow points down. In the middle the skydiver accelerates: a blue velocity arrow down, the weight G down and the air resistance F_d from the bottom up to the bottom surface, half the length of the weight, and the acceleration arrow is shorter. On the right terminal velocity: a long velocity arrow down, the air resistance as long as the weight, and the acceleration is zero. |

### figures.json Kolme vaihetta, kun laskuvarjo avataan, voimat mittakaavassa. Ylhäällä tilannekuvat ja alhaalla hyppääjän voimakuviot, joissa hyppääjä varjoineen on suorakulmio. Vasemmalla putoaminen ennen varjon avaamista rajanopeudella: pitkä sininen nopeusnuoli alas, paino G keskipisteestä alas ja ilmanvastus F_v alhaalta ylös alapintaan asti, yhtä pitkinä, kiihtyvyys nolla. Keskellä varjo aukeaa: nopeusnuoli osoittaa yhä alas, ilmanvastus lähtee yläpinnasta ylös ja on kolme kertaa painon pituinen. Erillään vihreä ontto kokonaisvoiman nuoli ylös ja oranssi kiihtyvyysnuoli ylös. Oikealla varjo on auki: lyhyt nopeusnuoli alas, ilmanvastus yläpinnasta ylös yhtä pitkänä kuin paino, kiihtyvyys nolla.

| kieli | NYT | UUSI |
|---|---|---|
| en | Three stages when the parachute is opened, forces to scale. At the top are situation pictures and at the bottom free-body diagrams of the skydiver, in which the skydiver with the parachute is a rectangle. On the left falling before the parachute is opened, at terminal velocity: a long blue velocity arrow down, the weight G from the centre down and the air resistance F_v from the bottom up to the bottom surface, equally long, acceleration zero. In the middle the parachute opens: the velocity arrow still points down, the air resistance starts from the top surface and points up and is three times the length of the weight. Separately a green hollow net force arrow up and an orange acceleration arrow up. On the right the parachute is open: a short velocity arrow down, the air resistance from the top surface up as long as the weight, acceleration zero. | Three stages when the parachute is opened, forces to scale. At the top are situation pictures and at the bottom free-body diagrams of the skydiver, in which the skydiver with the parachute is a rectangle. On the left falling before the parachute is opened, at terminal velocity: a long blue velocity arrow down, the weight G from the centre down and the air resistance F_d from the bottom up to the bottom surface, equally long, acceleration zero. In the middle the parachute opens: the velocity arrow still points down, the air resistance starts from the top surface and points up and is three times the length of the weight. Separately a green hollow net force arrow up and an orange acceleration arrow up. On the right the parachute is open: a short velocity arrow down, the air resistance from the top surface up as long as the weight, acceleration zero. |

### figures.json Mallikuvio: pallo on heitetty suoraan alas nopeammin kuin sen rajanopeus, ja se hidastuu. Kuviossa on vain pallo suorakulmiona. Keskipisteestä paino G alas ja ilmanvastus F_v alhaalta ylös alapintaan asti, selvästi painoa pidempänä. Erillään sininen nopeusnuoli alas ja oranssi kiihtyvyysnuoli ylös.

| kieli | NYT | UUSI |
|---|---|---|
| en | Model diagram: a ball has been thrown straight down faster than its terminal velocity, and it slows down. The diagram has only the ball as a rectangle. From the centre the weight G down and the air resistance F_v pointing up and ending at the bottom surface, clearly longer than the weight. Separately a blue velocity arrow down and an orange acceleration arrow up. | Model diagram: a ball has been thrown straight down faster than its terminal velocity, and it slows down. The diagram has only the ball as a rectangle. From the centre the weight G down and the air resistance F_d pointing up and ending at the bottom surface, clearly longer than the weight. Separately a blue velocity arrow down and an orange acceleration arrow up. |

### figures.json Vaihtoehto: hyppääjän voimakuvio, hyppääjä suorakulmiona, ja sen vieressä sininen nopeusnuoli alas. Paino G alkaa keskipisteestä ja osoittaa alas, ilmanvastus F_v alhaalta ylös alapintaan asti yhtä pitkänä kuin paino, ja lisäksi voima F alapinnasta alas, noin kuusikymmentä prosenttia painon pituudesta.

| kieli | NYT | UUSI |
|---|---|---|
| en | Option: the skydiver's force diagram, the skydiver as a rectangle with a blue velocity arrow beside it pointing down. The weight G starts at the centre and points down, the air resistance F_v pointing up and ending at the lower face, as long as the weight, and in addition a force F from the lower face downwards, about sixty percent of the weight's length. | Option: the skydiver's force diagram, the skydiver as a rectangle with a blue velocity arrow beside it pointing down. The weight G starts at the centre and points down, the air resistance F_d pointing up and ending at the lower face, as long as the weight, and in addition a force F from the lower face downwards, about sixty percent of the weight's length. |

### figures.json Vaihtoehto: hyppääjän voimakuvio, hyppääjä suorakulmiona, ja sen vieressä sininen nopeusnuoli alas. Paino G alkaa keskipisteestä ja osoittaa alas, ja ilmanvastus F_v osoittaa ylös ja päättyy alapintaan; nuolet ovat yhtä pitkät.

| kieli | NYT | UUSI |
|---|---|---|
| en | Option: the skydiver's force diagram, the skydiver as a rectangle with a blue velocity arrow beside it pointing down. The weight G starts at the centre and points down, and the air resistance F_v points up and ends at the lower face; the arrows are equally long. | Option: the skydiver's force diagram, the skydiver as a rectangle with a blue velocity arrow beside it pointing down. The weight G starts at the centre and points down, and the air resistance F_d points up and ends at the lower face; the arrows are equally long. |

### figures.json Vaihtoehto: hyppääjän voimakuvio, hyppääjä suorakulmiona, ja sen vieressä sininen nopeusnuoli alas. Paino G alkaa keskipisteestä ja osoittaa alas, ja ilmanvastus F_v osoittaa ylös ja päättyy alapintaan; se on painoa pidempi.

| kieli | NYT | UUSI |
|---|---|---|
| en | Option: the skydiver's force diagram, the skydiver as a rectangle with a blue velocity arrow beside it pointing down. The weight G starts at the centre and points down, and the air resistance F_v points up and ends at the lower face; it is longer than the weight. | Option: the skydiver's force diagram, the skydiver as a rectangle with a blue velocity arrow beside it pointing down. The weight G starts at the centre and points down, and the air resistance F_d points up and ends at the lower face; it is longer than the weight. |

### figures.json Vasemmalla tilannekuva: hyppääjän laskuvarjo on aukeamassa, ja hyppääjän vieressä sininen nopeusnuoli osoittaa alas. Oikealla hyppääjän voimakuvio, hyppääjä varjoineen suorakulmiona: paino G keskipisteestä alas ja ilmanvastus F_v yläpinnasta ylös, lähes kolme kertaa painon pituisena. Erillään oranssi kiihtyvyysnuoli ylös. Oikealla pieni nuoli y alas: positiivinen suunta on alas.

| kieli | NYT | UUSI |
|---|---|---|
| en | On the left a situation picture: the parachute of the skydiver is opening, and next to the skydiver a blue velocity arrow points down. On the right the free-body diagram of the skydiver, the skydiver with the parachute as a rectangle: the weight G from the centre down and the air resistance F_v from the top surface up, almost three times the length of the weight. Separately an orange acceleration arrow up. On the right a small arrow y down: the positive direction is down. | On the left a situation picture: the parachute of the skydiver is opening, and next to the skydiver a blue velocity arrow points down. On the right the free-body diagram of the skydiver, the skydiver with the parachute as a rectangle: the weight G from the centre down and the air resistance F_d from the top surface up, almost three times the length of the weight. Separately an orange acceleration arrow up. On the right a small arrow y down: the positive direction is down. |

### figures.json Vasemmalla tilannekuva: lentopallo nousee suoraan ylös, ja sen vieressä sininen nopeusnuoli osoittaa ylös. Oikealla pallon voimakuvio, pallo suorakulmiona: paino G keskipisteestä alas ja ilmanvastus F_v alhaalta ylös alapintaan asti.

| kieli | NYT | UUSI |
|---|---|---|
| en | On the left a situation picture: a volleyball rises straight up, and next to it a blue velocity arrow points up. On the right the free-body diagram of the ball, the ball as a rectangle: the weight G from the centre down and the air resistance F_v pointing up and ending at the bottom surface. | On the left a situation picture: a volleyball rises straight up, and next to it a blue velocity arrow points up. On the right the free-body diagram of the ball, the ball as a rectangle: the weight G from the centre down and the air resistance F_d pointing up and ending at the bottom surface. |

### figures.json Vasemmalla tilannekuva: lentopallo nousee suoraan ylös, ja sen vieressä sininen nopeusnuoli osoittaa ylös. Oikealla pallon voimakuvio, pallo suorakulmiona: paino G keskipisteestä alas ja ilmanvastus F_v ylhäältä alas yläpintaan asti.

| kieli | NYT | UUSI |
|---|---|---|
| en | On the left a situation picture: a volleyball rises straight up, and next to it a blue velocity arrow points up. On the right the free-body diagram of the ball, the ball as a rectangle: the weight G from the centre down and the air resistance F_v pointing down and ending at the top surface. | On the left a situation picture: a volleyball rises straight up, and next to it a blue velocity arrow points up. On the right the free-body diagram of the ball, the ball as a rectangle: the weight G from the centre down and the air resistance F_d pointing down and ending at the top surface. |

### figures.json Vasemmalla tilannekuva: lentopallo nousee suoraan ylös, ja sen vieressä sininen nopeusnuoli osoittaa ylös. Oikealla pallon voimakuvio, pallo suorakulmiona: paino G keskipisteestä alas, ilmanvastus F_v ylhäältä alas yläpintaan asti ja lisäksi voima F yläpinnasta ylös.

| kieli | NYT | UUSI |
|---|---|---|
| en | On the left a situation picture: a volleyball rises straight up, and next to it a blue velocity arrow points up. On the right the free-body diagram of the ball, the ball as a rectangle: the weight G from the centre down, the air resistance F_v pointing down and ending at the top surface and in addition a force F from the top surface up. | On the left a situation picture: a volleyball rises straight up, and next to it a blue velocity arrow points up. On the right the free-body diagram of the ball, the ball as a rectangle: the weight G from the centre down, the air resistance F_d pointing down and ending at the top surface and in addition a force F from the top surface up. |

### figures.json v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | d |

### inquiry.json activities[check-2].hints[1]

| kieli | NYT | UUSI |
|---|---|---|
| en | Draw the free-body diagram: the weight down and the air resistance up. When the positive direction is down, $mg - F_\text{v} = 0$. | Draw the free-body diagram: the weight down and the air resistance up. When the positive direction is down, $mg - F_\text{d} = 0$. |

### inquiry.json activities[check-2].hints[2]

| kieli | NYT | UUSI |
|---|---|---|
| en | The speed $5.5\,\text{m/s}$ is not needed: $F_\text{v} = mg$. | The speed $5.5\,\text{m/s}$ is not needed: $F_\text{d} = mg$. |

### inquiry.json activities[check-2].solution

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the air resistance $F_\text{v}$ in $\text{N}$ | **Find:** the air resistance $F_\text{d}$ in $\text{N}$ |
| en | **Free-body diagram:** The skydiver with the parachute as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from the top surface up, equally long. The velocity down is marked separately and not as a force. | **Free-body diagram:** The skydiver with the parachute as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from the top surface up, equally long. The velocity down is marked separately and not as a force. |
| en | **Formula:** $mg - F_\text{v} = 0$, so $F_\text{v} = mg$ | **Formula:** $mg - F_\text{d} = 0$, so $F_\text{d} = mg$ |
| en | **Substitution:** $F_\text{v} = 64.0\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 627.84\,\text{N}$ | **Substitution:** $F_\text{d} = 64.0\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 627.84\,\text{N}$ |

### inquiry.json activities[check-3].criteria[5].detail

| kieli | NYT | UUSI |
|---|---|---|
| en | $mg - F_\text{v} = ma$, where $a < 0$, because $F_\text{v} > mg$: the acceleration points up. | $mg - F_\text{d} = ma$, where $a < 0$, because $F_\text{d} > mg$: the acceleration points up. |

### inquiry.json activities[check-3].model

| kieli | NYT | UUSI |
|---|---|---|
| en | Only the Earth (weight $\overline{G}$) and the air (air resistance $\overline{F}_\text{v}$) act on the ball. The hand no longer touches the ball, so there is no force of the throw. The ball moves down, so air resistance points up. The ball slows down, so its acceleration points up, against the velocity, and the net force must point up: air resistance is greater than the weight. When the positive direction is down, the equation of motion is $mg - F_\text{v} = ma$, and $a$ is negative. As the speed decreases, air resistance decreases until at terminal velocity $F_\text{v} = mg$ and the ball falls at a steady speed. | Only the Earth (weight $\overline{G}$) and the air (air resistance $\overline{F}_\text{d}$) act on the ball. The hand no longer touches the ball, so there is no force of the throw. The ball moves down, so air resistance points up. The ball slows down, so its acceleration points up, against the velocity, and the net force must point up: air resistance is greater than the weight. When the positive direction is down, the equation of motion is $mg - F_\text{d} = ma$, and $a$ is negative. As the speed decreases, air resistance decreases until at terminal velocity $F_\text{d} = mg$ and the ball falls at a steady speed. |

### inquiry.json activities[exp-1].measure[2].label

| kieli | NYT | UUSI |
|---|---|---|
| en | $F_\text{v}$ at the end (N) | $F_\text{d}$ at the end (N) |

### inquiry.json activities[exp-1].question.choices[0].feedback

| kieli | NYT | UUSI |
|---|---|---|
| en | Correct. With both masses $F_\text{v} = G$ at the end of the jump. The speed is then the terminal velocity: the acceleration is zero although the skydiver is moving fast. | Correct. With both masses $F_\text{d} = G$ at the end of the jump. The speed is then the terminal velocity: the acceleration is zero although the skydiver is moving fast. |

### inquiry.json activities[exp-2].measure[1].label

| kieli | NYT | UUSI |
|---|---|---|
| en | greatest $F_\text{v}$ (N) | greatest $F_\text{d}$ (N) |

### inquiry.json activities[exp-3].measure[1].label

| kieli | NYT | UUSI |
|---|---|---|
| en | $F_\text{v}$ at the end (N) | $F_\text{d}$ at the end (N) |

### inquiry.json activities[johtopaatos].criteria[1]

| kieli | NYT | UUSI |
|---|---|---|
| en | The answer uses your own simulation readings: at the end of the jump $F_\text{v} = G$, and the final speed of the $100\,\text{kg}$ skydiver is greater than that of the $60\,\text{kg}$ skydiver. | The answer uses your own simulation readings: at the end of the jump $F_\text{d} = G$, and the final speed of the $100\,\text{kg}$ skydiver is greater than that of the $60\,\text{kg}$ skydiver. |

### inquiry.json activities[siirto].hints[1]

| kieli | NYT | UUSI |
|---|---|---|
| en | Choose the downhill direction as positive. Along the slope act the component of the weight $mg\sin\alpha$ downhill and friction and air resistance uphill: $mg\sin\alpha - F_\mu - F_\text{v} = 0$. | Choose the downhill direction as positive. Along the slope act the component of the weight $mg\sin\alpha$ downhill and friction and air resistance uphill: $mg\sin\alpha - F_\mu - F_\text{d} = 0$. |

### inquiry.json activities[siirto].mistakes[0].feedback

| kieli | NYT | UUSI |
|---|---|---|
| en | This is the component of the weight along the slope. Friction also opposes sliding, so air resistance only needs to cancel part of it: $F_\text{v} = mg\sin\alpha - F_\mu$. | This is the component of the weight along the slope. Friction also opposes sliding, so air resistance only needs to cancel part of it: $F_\text{d} = mg\sin\alpha - F_\mu$. |

### inquiry.json activities[siirto].mistakes[3].feedback

| kieli | NYT | UUSI |
|---|---|---|
| en | This is the weight of the snowboarder. In a vertical fall at terminal velocity $F_\text{v} = G$, but on a slope air resistance cancels only part of the component of the weight along the slope, because friction also opposes the motion. | This is the weight of the snowboarder. In a vertical fall at terminal velocity $F_\text{d} = G$, but on a slope air resistance cancels only part of the component of the weight along the slope, because friction also opposes the motion. |

### inquiry.json activities[siirto].solution

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the air resistance $F_\text{v}$ in $\text{N}$ | **Find:** the air resistance $F_\text{d}$ in $\text{N}$ |
| en | **Free-body diagram:** The snowboarder as a rectangle along the slope, positive $x$-direction downhill. The weight $\overline{G}$ from the centre straight down, the normal force of the snow $\overline{N}$ from the bottom surface perpendicular to the slope, the friction force $\overline{F}_\mu$ from the edge of the bottom surface uphill and the air resistance $\overline{F}_\text{v}$ uphill. The components of the weight with dashed lines. | **Free-body diagram:** The snowboarder as a rectangle along the slope, positive $x$-direction downhill. The weight $\overline{G}$ from the centre straight down, the normal force of the snow $\overline{N}$ from the bottom surface perpendicular to the slope, the friction force $\overline{F}_\mu$ from the edge of the bottom surface uphill and the air resistance $\overline{F}_\text{d}$ uphill. The components of the weight with dashed lines. |
| en | **Formula:** $mg\sin\alpha - F_\mu - F_\text{v} = 0$, so $F_\text{v} = mg\sin\alpha - F_\mu$ | **Formula:** $mg\sin\alpha - F_\mu - F_\text{d} = 0$, so $F_\text{d} = mg\sin\alpha - F_\mu$ |
| en | **Substitution:** $$\begin{aligned} &F_\text{v} \\ &= 75.0\,\text{kg}\cdot 9.81\,\text{m/s}^2\cdot\sin 30.0^\circ \\ &- 64.0\,\text{N} \\ &= 367.875\,\text{N} - 64.0\,\text{N} \\ &= 303.875\,\text{N} \end{aligned}$$ | **Substitution:** $$\begin{aligned} &F_\text{d} \\ &= 75.0\,\text{kg}\cdot 9.81\,\text{m/s}^2\cdot\sin 30.0^\circ \\ &- 64.0\,\text{N} \\ &= 367.875\,\text{N} - 64.0\,\text{N} \\ &= 303.875\,\text{N} \end{aligned}$$ |

### inquiry.json activities[simulaatio].calc

| kieli | NYT | UUSI |
|---|---|---|
| en | The positive direction is down. The net force is $\Sigma F = G - F_\text{v}$, where $G = mg$ and $g = 9.81\,\text{m/s}^2$, and the acceleration is $a = \dfrac{\Sigma F}{m}$. A negative $\Sigma F$ or $a$ points up. The simulation calculates the motion in steps of $2\,\text{ms}$: at every step the speed changes by the product of the acceleration and the length of the step. The speed is plotted in the graph at intervals of $0.5\,\text{s}$. | The positive direction is down. The net force is $\Sigma F = G - F_\text{d}$, where $G = mg$ and $g = 9.81\,\text{m/s}^2$, and the acceleration is $a = \dfrac{\Sigma F}{m}$. A negative $\Sigma F$ or $a$ points up. The simulation calculates the motion in steps of $2\,\text{ms}$: at every step the speed changes by the product of the acceleration and the length of the step. The speed is plotted in the graph at intervals of $0.5\,\text{s}$. |

### inquiry.json activities[simulaatio].model

| kieli | NYT | UUSI |
|---|---|---|
| en | The values are model values calculated by the simulation. Only the weight $\overline{G}$ and the air resistance $\overline{F}_\text{v}$ act on the skydiver. The skydiver starts from rest relative to the air (the speed of the plane is ignored). The air is still, and its density in the model is the same at all heights; the buoyancy in air is not taken into account. Air resistance is calculated from the model $F_\text{v} = kv^2$, in which the constant $k$ depends on the position and the parachute: belly down $0.26\,\text{kg/m}$, head first $0.10\,\text{kg/m}$ and with the parachute open $30\,\text{kg/m}$. The parachute opens in $3.0\,\text{s}$. You do not need to know this model: in the chapter air resistance is treated qualitatively. In the fall before the parachute is opened, the arrow of the air resistance ends at the bottom surface, on which the air presses; after the parachute has opened, it starts from the top surface, because the parachute pulls the skydiver from above. | The values are model values calculated by the simulation. Only the weight $\overline{G}$ and the air resistance $\overline{F}_\text{d}$ act on the skydiver. The skydiver starts from rest relative to the air (the speed of the plane is ignored). The air is still, and its density in the model is the same at all heights; the buoyancy in air is not taken into account. Air resistance is calculated from the model $F_\text{d} = kv^2$, in which the constant $k$ depends on the position and the parachute: belly down $0.26\,\text{kg/m}$, head first $0.10\,\text{kg/m}$ and with the parachute open $30\,\text{kg/m}$. The parachute opens in $3.0\,\text{s}$. You do not need to know this model: in the chapter air resistance is treated qualitatively. In the fall before the parachute is opened, the arrow of the air resistance ends at the bottom surface, on which the air presses; after the parachute has opened, it starts from the top surface, because the parachute pulls the skydiver from above. |

### inquiry.json contribution

| kieli | NYT | UUSI |
|---|---|---|
| en | Air resistance is included in the free-body diagram and the equation of motion as a qualitative force opposing the velocity: from the jumps in the simulation we see that the speed of a falling object settles at a terminal velocity when $F_\text{v} = G$, that a heavier object has a greater terminal velocity and that when the parachute opens the net force points up even though the motion is down. | Air resistance is included in the free-body diagram and the equation of motion as a qualitative force opposing the velocity: from the jumps in the simulation we see that the speed of a falling object settles at a terminal velocity when $F_\text{d} = G$, that a heavier object has a greater terminal velocity and that when the parachute opens the net force points up even though the motion is down. |

### kalvot.json slides[ennuste-massa].notes

| kieli | NYT | UUSI |
|---|---|---|
| en | Ask for a justification using the condition $F_\text{v} = G$. The graph shows it next; test it also with the simulation on the chapter page. | Ask for a justification using the condition $F_\text{d} = G$. The graph shows it next; test it also with the simulation on the chapter page. |

### kalvot.json slides[ilmanvastus].left[0].p

| kieli | NYT | UUSI |
|---|---|---|
| en | An object moving through air is acted on by **air resistance** $\qf{\overline{F}_\text{v}}$. | An object moving through air is acted on by **air resistance** $\qf{\overline{F}_\text{d}}$. |

### kalvot.json slides[kuvaaja].left[0].p

| kieli | NYT | UUSI |
|---|---|---|
| en | The speed of the heavier one has time to grow greater before $\qf{F_\text{v}} = G$. Belly down, the values of the model are about ${n:sim-vT-60:2}\,\text{m/s}$ and ${n:sim-vT-100:2}\,\text{m/s}$. | The speed of the heavier one has time to grow greater before $\qf{F_\text{d}} = G$. Belly down, the values of the model are about ${n:sim-vT-60:2}\,\text{m/s}$ and ${n:sim-vT-100:2}\,\text{m/s}$. |

### kalvot.json slides[liikeyhtalo].left[0].math

| kieli | NYT | UUSI |
|---|---|---|
| en | \overline{G} + \overline{F}_\text{v} = m\overline{a} | \overline{G} + \overline{F}_\text{d} = m\overline{a} |

### kalvot.json slides[liikeyhtalo].left[2].math

| kieli | NYT | UUSI |
|---|---|---|
| en | mg - \qf{F_\text{v}} = m\qa{a} | mg - \qf{F_\text{d}} = m\qa{a} |

### kalvot.json slides[liikeyhtalo].left[4].math

| kieli | NYT | UUSI |
|---|---|---|
| en | -mg - \qf{F_\text{v}} = m\qa{a} | -mg - \qf{F_\text{d}} = m\qa{a} |

### kalvot.json slides[otsikko].keys[0]

| kieli | NYT | UUSI |
|---|---|---|
| en | Air resistance $\qf{\overline{F}_\text{v}}$ resists motion | Air resistance $\qf{\overline{F}_\text{d}}$ resists motion |

### kalvot.json slides[otsikko].keys[2]

| kieli | NYT | UUSI |
|---|---|---|
| en | Equation of motion $\overline{G} + \overline{F}_\text{v} = m\overline{a}$ | Equation of motion $\overline{G} + \overline{F}_\text{d} = m\overline{a}$ |

### kalvot.json slides[rajanopeus].left[1].math

| kieli | NYT | UUSI |
|---|---|---|
| en | \qf{F_\text{v}} = G = mg | \qf{F_\text{d}} = G = mg |

### kalvot.json slides[ratk1].left[0].p

| kieli | NYT | UUSI |
|---|---|---|
| en | $\qf{F_\text{v}} = 2.40\,\text{kN} = 2400\,\text{N}$. Only the weight and air resistance; the positive direction is down. | $\qf{F_\text{d}} = 2.40\,\text{kN} = 2400\,\text{N}$. Only the weight and air resistance; the positive direction is down. |

### kalvot.json slides[ratk1].left[2].math

| kieli | NYT | UUSI |
|---|---|---|
| en | mg - \qf{F_\text{v}} = m\qa{a} \;\Rightarrow\; \qa{a} = \frac{mg - \qf{F_\text{v}}}{m} | mg - \qf{F_\text{d}} = m\qa{a} \;\Rightarrow\; \qa{a} = \frac{mg - \qf{F_\text{d}}}{m} |

### kalvot.json slides[ratk1].notes

| kieli | NYT | UUSI |
|---|---|---|
| en | Reasonableness: $F_\text{v}$ is about ${n:ex-ratio:2}$ times the weight, so the acceleration is about two times $g$ upward. | Reasonableness: $F_\text{d}$ is about ${n:ex-ratio:2}$ times the weight, so the acceleration is about two times $g$ upward. |

### kalvot.json slides[vaiheet].left[1].p

| kieli | NYT | UUSI |
|---|---|---|
| en | **Accelerating:** $\qf{F_\text{v}}$ grows, so the net force and the acceleration decrease. | **Accelerating:** $\qf{F_\text{d}}$ grows, so the net force and the acceleration decrease. |

### kalvot.json slides[vaiheet].left[2].p

| kieli | NYT | UUSI |
|---|---|---|
| en | **Finally** $\qf{F_\text{v}} = G$: the speed stays constant. | **Finally** $\qf{F_\text{d}} = G$: the speed stays constant. |

### kalvot.json slides[varjo].left[0].p

| kieli | NYT | UUSI |
|---|---|---|
| en | **While it is opening** $\qf{F_\text{v}} > G$: the net force and $\qa{\overline{a}}$ point **up**, the velocity still **down**. | **While it is opening** $\qf{F_\text{d}} > G$: the net force and $\qa{\overline{a}}$ point **up**, the velocity still **down**. |

### kalvot.json slides[varjo].left[1].p

| kieli | NYT | UUSI |
|---|---|---|
| en | The speed decreases, so $\qf{F_\text{v}}$ decreases until again $\qf{F_\text{v}} = G$. | The speed decreases, so $\qf{F_\text{d}}$ decreases until again $\qf{F_\text{d}} = G$. |

### kalvot.json slides[varjo].left[2].p

| kieli | NYT | UUSI |
|---|---|---|
| en | In the figure $\qf{F_\text{v}} = 3G$. The factor depends on the parachute and the moment. | In the figure $\qf{F_\text{d}} = 3G$. The factor depends on the parachute and the moment. |

### kalvot_figures.json Voimakuvio: paino G keskipisteestä alas, ilmanvastus F_v yläpinnasta ylös noin 2,9-kertaisena painoon; kiihtyvyys ylös, positiivinen suunta alas.

| kieli | NYT | UUSI |
|---|---|---|
| en | Free-body diagram: the weight G from the centre down, air resistance F_v from the top face up, about 2.9 times the weight; acceleration up, positive direction down. | Free-body diagram: the weight G from the centre down, air resistance F_d from the top face up, about 2.9 times the weight; acceleration up, positive direction down. |

### kalvot_figures.json v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | d |

### lesson.md A falling and a rising object

| kieli | NYT | UUSI |
|---|---|---|
| en | As always, first choose the object, draw its free-body diagram and choose the positive direction, and only then write the equation. The air resistance of a falling object points up, against the weight. When the positive direction is down, $mg - F_\text{v} = ma$, so the acceleration is smaller than $g$. The air resistance of a ball thrown upward points down, in the same direction as the weight. When the positive direction is up, $-mg - F_\text{v} = ma$. The magnitude of the acceleration is then greater than $g$, and the rising ball slows down faster than without air resistance. | As always, first choose the object, draw its free-body diagram and choose the positive direction, and only then write the equation. The air resistance of a falling object points up, against the weight. When the positive direction is down, $mg - F_\text{d} = ma$, so the acceleration is smaller than $g$. The air resistance of a ball thrown upward points down, in the same direction as the weight. When the positive direction is up, $-mg - F_\text{d} = ma$. The magnitude of the acceleration is then greater than $g$, and the rising ball slows down faster than without air resistance. |

### lesson.md Air resists motion

| kieli | NYT | UUSI |
|---|---|---|
| en | When an object moves through air or water, it has to push the medium out of its way. The medium pushes back on the object: the object experiences **resistance of the medium**, in air **air resistance** (also called **drag**), which this book writes as $\overline{F}_\text{v}$. It points against the velocity of the object when the air is still. In the chapter *Weight, friction and the inclined plane*, friction resisted sliding along a surface. Air resistance is a similar resistive force, but it is caused by the surrounding air, and the object does not need to touch any solid surface. A bicycle and a car also have **rolling resistance** $\overline{F}_\text{r}$, the resistance caused by the tyres and the road, which is a different force from air resistance. | When an object moves through air or water, it has to push the medium out of its way. The medium pushes back on the object: the object experiences **resistance of the medium**, in air **air resistance** (also called **drag**), which this book writes as $\overline{F}_\text{d}$. It points against the velocity of the object when the air is still. In the chapter *Weight, friction and the inclined plane*, friction resisted sliding along a surface. Air resistance is a similar resistive force, but it is caused by the surrounding air, and the object does not need to touch any solid surface. A bicycle and a car also have **rolling resistance** $\overline{F}_\text{r}$, the resistance caused by the tyres and the road, which is a different force from air resistance. |

### lesson.md Formula: Equation of motion with air resistance

| kieli | NYT | UUSI |
|---|---|---|
| en | \overline{G} + \overline{F}_\text{v} = m\overline{a} | \overline{G} + \overline{F}_\text{d} = m\overline{a} |
| en | where $\overline{G}$ is the weight of the object ($\text{N}$), $\overline{F}_\text{v}$ is the air resistance ($\text{N}$), $m$ is the mass of the object ($\text{kg}$) and $\overline{a}$ is its acceleration ($\text{m/s}^2$). In this chapter the magnitude of air resistance is not calculated from the speed, but it is given or deduced from the motion: at terminal velocity $F_\text{v} = G$. | where $\overline{G}$ is the weight of the object ($\text{N}$), $\overline{F}_\text{d}$ is the air resistance ($\text{N}$), $m$ is the mass of the object ($\text{kg}$) and $\overline{a}$ is its acceleration ($\text{m/s}^2$). In this chapter the magnitude of air resistance is not calculated from the speed, but it is given or deduced from the motion: at terminal velocity $F_\text{d} = G$. |

### lesson.md Summary

| kieli | NYT | UUSI |
|---|---|---|
| en | - Resistance of the medium (in air, air resistance) $\overline{F}_\text{v}$ points against the velocity relative to the air and grows when that speed grows. It is greater with a large cross-sectional area and a poorly streamlined shape.<br>- The acceleration of a falling object decreases as air resistance grows. When the buoyancy of the air is negligible and there are no other forces, at terminal velocity $F_\text{v} = G$, the net force is zero and the speed stays constant (buoyancy: chapter Buoyancy). | - Resistance of the medium (in air, air resistance) $\overline{F}_\text{d}$ points against the velocity relative to the air and grows when that speed grows. It is greater with a large cross-sectional area and a poorly streamlined shape.<br>- The acceleration of a falling object decreases as air resistance grows. When the buoyancy of the air is negligible and there are no other forces, at terminal velocity $F_\text{d} = G$, the net force is zero and the speed stays constant (buoyancy: chapter Buoyancy). |
| en | - The equation of motion is $\overline{G} + \overline{F}_\text{v} = m\overline{a}$. For a rising object, air resistance points down together with the weight, so the deceleration is greater than $g$. | - The equation of motion is $\overline{G} + \overline{F}_\text{d} = m\overline{a}$. For a rising object, air resistance points down together with the weight, so the deceleration is greater than $g$. |

### lesson.md Worked example

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given and find.** $m = 85.0\,\text{kg}$, $F_\text{v} = 2.40\,\text{kN}$ and $g = 9.81\,\text{m/s}^2$. We want the acceleration $a$ and its direction. | **Given and find.** $m = 85.0\,\text{kg}$, $F_\text{d} = 2.40\,\text{kN}$ and $g = 9.81\,\text{m/s}^2$. We want the acceleration $a$ and its direction. |
| en | **Rearranged formula.** In the free-body diagram the skydiver is a rectangle. The weight $\overline{G}$ starts from the centre and points down. Air resistance $\overline{F}_\text{v}$ acts mainly on the parachute, so it starts from the top surface and points up. The positive direction is chosen down, the direction of motion. | **Rearranged formula.** In the free-body diagram the skydiver is a rectangle. The weight $\overline{G}$ starts from the centre and points down. Air resistance $\overline{F}_\text{d}$ acts mainly on the parachute, so it starts from the top surface and points up. The positive direction is chosen down, the direction of motion. |
| en | From the diagram we write the net force $mg - F_\text{v}$ and solve for the acceleration: | From the diagram we write the net force $mg - F_\text{d}$ and solve for the acceleration: |
| en | &mg - F_\text{v} = ma \\<br>&a = \frac{mg - F_\text{v}}{m} | &mg - F_\text{d} = ma \\<br>&a = \frac{mg - F_\text{d}}{m} |
| en | &a = \frac{mg - F_\text{v}}{m} \\ | &a = \frac{mg - F_\text{d}}{m} \\ |

### lesson.md figure alt text

| kieli | NYT | UUSI |
|---|---|---|
| en | Three stages of a skydiver&#x27;s fall belly down, to scale. At the top are situation pictures and at the bottom free-body diagrams in which the skydiver is a rectangle. On the left, right after the jump: the skydiver starts from rest relative to the air, the speed is zero, the free-body diagram has only the weight G from the centre down, and the orange acceleration arrow points down. In the middle the skydiver accelerates: a blue velocity arrow down, the weight G down and the air resistance F_v from the bottom up to the bottom surface, half the length of the weight, and the acceleration arrow is shorter. On the right terminal velocity: a long velocity arrow down, the air resistance as long as the weight, and the acceleration is zero. | Three stages of a skydiver&#x27;s fall belly down, to scale. At the top are situation pictures and at the bottom free-body diagrams in which the skydiver is a rectangle. On the left, right after the jump: the skydiver starts from rest relative to the air, the speed is zero, the free-body diagram has only the weight G from the centre down, and the orange acceleration arrow points down. In the middle the skydiver accelerates: a blue velocity arrow down, the weight G down and the air resistance F_d from the bottom up to the bottom surface, half the length of the weight, and the acceleration arrow is shorter. On the right terminal velocity: a long velocity arrow down, the air resistance as long as the weight, and the acceleration is zero. |
| en | Two situations, to scale: a ball thrown straight up, when air resistance is not ignored. At the top are situation pictures and at the bottom free-body diagrams in which the ball is a rectangle. On the left the ball rises: a blue velocity arrow up. In the free-body diagram the weight G from the centre down and the air resistance F_v pointing down and ending at the top surface. Separately a green hollow net force arrow down, longer than the weight, and an orange acceleration arrow down. On the right the ball falls back: a velocity arrow down. In the free-body diagram the weight down and the air resistance pointing up and ending at the bottom surface. The net force arrow down is shorter than the weight, and the acceleration arrow is shorter than on the left.<br>Three stages when the parachute is opened, forces to scale. At the top are situation pictures and at the bottom free-body diagrams of the skydiver, in which the skydiver with the parachute is a rectangle. On the left falling before the parachute is opened, at terminal velocity: a long blue velocity arrow down, the weight G from the centre down and the air resistance F_v from the bottom up to the bottom surface, equally long, acceleration zero. In the middle the parachute opens: the velocity arrow still points down, the air resistance starts from the top surface and points up and is three times the length of the weight. Separately a green hollow net force arrow up and an orange acceleration arrow up. On the right the parachute is open: a short velocity arrow down, the air resistance from the top surface up as long as the weight, acceleration zero.<br>On the left a situation picture: the parachute of the skydiver is opening, and next to the skydiver a blue velocity arrow points down. On the right the free-body diagram of the skydiver, the skydiver with the parachute as a rectangle: the weight G from the centre down and the air resistance F_v from the top surface up, almost three times the length of the weight. Separately an orange acceleration arrow up. On the right a small arrow y down: the positive direction is down. | Two situations, to scale: a ball thrown straight up, when air resistance is not ignored. At the top are situation pictures and at the bottom free-body diagrams in which the ball is a rectangle. On the left the ball rises: a blue velocity arrow up. In the free-body diagram the weight G from the centre down and the air resistance F_d pointing down and ending at the top surface. Separately a green hollow net force arrow down, longer than the weight, and an orange acceleration arrow down. On the right the ball falls back: a velocity arrow down. In the free-body diagram the weight down and the air resistance pointing up and ending at the bottom surface. The net force arrow down is shorter than the weight, and the acceleration arrow is shorter than on the left.<br>Three stages when the parachute is opened, forces to scale. At the top are situation pictures and at the bottom free-body diagrams of the skydiver, in which the skydiver with the parachute is a rectangle. On the left falling before the parachute is opened, at terminal velocity: a long blue velocity arrow down, the weight G from the centre down and the air resistance F_d from the bottom up to the bottom surface, equally long, acceleration zero. In the middle the parachute opens: the velocity arrow still points down, the air resistance starts from the top surface and points up and is three times the length of the weight. Separately a green hollow net force arrow up and an orange acceleration arrow up. On the right the parachute is open: a short velocity arrow down, the air resistance from the top surface up as long as the weight, acceleration zero.<br>On the left a situation picture: the parachute of the skydiver is opening, and next to the skydiver a blue velocity arrow points down. On the right the free-body diagram of the skydiver, the skydiver with the parachute as a rectangle: the weight G from the centre down and the air resistance F_d from the top surface up, almost three times the length of the weight. Separately an orange acceleration arrow up. On the right a small arrow y down: the positive direction is down. |


## FY4/fy4-14/exercises

### exercises.json level1[fy4-14-L1-08].text

| kieli | NYT | UUSI |
|---|---|---|
| en | A student solved the magnitude of the net force like this: “The skydiver moves down, so the net force points down and its magnitude is $mg + F_\text{v} = 2089\,\text{N}$.” | A student solved the magnitude of the net force like this: “The skydiver moves down, so the net force points down and its magnitude is $mg + F_\text{d} = 2089\,\text{N}$.” |

### exercises.json level1[fy4-14-L1-09].statements[2].feedback

| kieli | NYT | UUSI |
|---|---|---|
| en | True: air resistance increases as the speed increases, so the net force $mg - F_\text{v}$ and the acceleration decrease until they are zero at the terminal speed. | True: air resistance increases as the speed increases, so the net force $mg - F_\text{d}$ and the acceleration decrease until they are zero at the terminal speed. |

### solutions.md fy4-14-L1-01

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the air resistance $F_\text{v}$ in $\text{N}$ | **Find:** the air resistance $F_\text{d}$ in $\text{N}$ |
| en | **Free-body diagram:** The skydiver as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, equally long. The velocity is not drawn as a force. | **Free-body diagram:** The skydiver as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, equally long. The velocity is not drawn as a force. |
| en | **Formula:** $\Sigma F = ma$ and $a = 0$, so $\Sigma F = G - F_\text{v} = mg - F_\text{v} = 0$ and $F_\text{v} = mg$ | **Formula:** $\Sigma F = ma$ and $a = 0$, so $\Sigma F = G - F_\text{d} = mg - F_\text{d} = 0$ and $F_\text{d} = mg$ |
| en | **Substitution:** $F_\text{v} = 75.0\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 735.75\,\text{N}$ | **Substitution:** $F_\text{d} = 75.0\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 735.75\,\text{N}$ |

### solutions.md fy4-14-L1-02

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given:** $m = 2.00\,\text{kg}$, air resistance $F_\text{v} = 5.00\,\text{N}$, the stone is falling down; $g = 9.81\,\text{m/s}^2$ | **Given:** $m = 2.00\,\text{kg}$, air resistance $F_\text{d} = 5.00\,\text{N}$, the stone is falling down; $g = 9.81\,\text{m/s}^2$ |
| en | **Free-body diagram:** The stone as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, shorter than the weight. | **Free-body diagram:** The stone as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, shorter than the weight. |
| en | **Formula:** $\Sigma F = G - F_\text{v}$, and $G = mg$, so $\Sigma F = mg - F_\text{v}$ | **Formula:** $\Sigma F = G - F_\text{d}$, and $G = mg$, so $\Sigma F = mg - F_\text{d}$ |

### solutions.md fy4-14-L1-03

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given:** $m = 0.600\,\text{kg}$, air resistance $F_\text{v} = 8.00\,\text{N}$, the ball has been thrown down and is moving down; $g = 9.81\,\text{m/s}^2$ | **Given:** $m = 0.600\,\text{kg}$, air resistance $F_\text{d} = 8.00\,\text{N}$, the ball has been thrown down and is moving down; $g = 9.81\,\text{m/s}^2$ |
| en | **Free-body diagram:** The ball as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, longer than the weight. | **Free-body diagram:** The ball as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, longer than the weight. |
| en | **Formula:** $\Sigma F = ma$ and $\Sigma F = G - F_\text{v} = mg - F_\text{v}$, so $mg - F_\text{v} = ma$ and $a = \dfrac{mg - F_\text{v}}{m}$ | **Formula:** $\Sigma F = ma$ and $\Sigma F = G - F_\text{d} = mg - F_\text{d}$, so $mg - F_\text{d} = ma$ and $a = \dfrac{mg - F_\text{d}}{m}$ |

### solutions.md fy4-14-L1-04

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given:** $m = 0.450\,\text{kg}$, air resistance $F_\text{v} = 1.20\,\text{N}$, the ball is rising; $g = 9.81\,\text{m/s}^2$ | **Given:** $m = 0.450\,\text{kg}$, air resistance $F_\text{d} = 1.20\,\text{N}$, the ball is rising; $g = 9.81\,\text{m/s}^2$ |
| en | **Free-body diagram:** The ball as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from above, ending at the top surface. The velocity up is marked separately next to the diagram. | **Free-body diagram:** The ball as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from above, ending at the top surface. The velocity up is marked separately next to the diagram. |
| en | **Formula:** $\Sigma F = -G - F_\text{v} = -mg - F_\text{v}$, so the magnitude of the net force is $\|\Sigma F\| = mg + F_\text{v}$ | **Formula:** $\Sigma F = -G - F_\text{d} = -mg - F_\text{d}$, so the magnitude of the net force is $\|\Sigma F\| = mg + F_\text{d}$ |

### solutions.md fy4-14-L1-05

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Voimakuvio:** Pyöräilijä ja pyörä yhtenä suorakulmiona, positiivinen suunta eteenpäin. Paino $\overline{G}$ keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös, yhtä pitkinä. Tien kitkavoima $\overline{F}$ vetävän pyörän alapinnasta eteenpäin, ilmanvastus $\overline{F}_\text{v}$ ja vierimisvastus $\overline{F}_\text{r}$ taaksepäin. | **Voimakuvio:** Pyöräilijä ja pyörä yhtenä suorakulmiona, positiivinen suunta eteenpäin. Paino $\overline{G}$ keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös, yhtä pitkinä. Tien kitkavoima $\overline{F}$ vetävän pyörän alapinnasta eteenpäin, ilmanvastus $\overline{F}_\text{v}$ edestä taaksepäin etupintaan asti ja vierimisvastus $\overline{F}_\text{r}$ alapinnasta taaksepäin. |
| fi | F_v 18 vasen<br>F_r 6,0 vasen | F_v 18 vasen työntö @oikea<br>F_r 6,0 vasen kitka |
| en | **Given:** the speed is constant, air resistance $F_\text{v} = 18\,\text{N}$, rolling resistance (the resistance caused by the tyres and the road) $F_\text{r} = 6.0\,\text{N}$ | **Given:** the speed is constant, air resistance $F_\text{d} = 18\,\text{N}$, rolling resistance (the resistance caused by the tyres and the road) $F_\text{r} = 6.0\,\text{N}$ |
| en | The friction force of the road $\overline{F}$ from the bottom surface of the driving wheel forward, the air resistance $\overline{F}_\text{v}$ and the rolling resistance $\overline{F}_\text{r}$ backward. | The friction force of the road $\overline{F}$ from the bottom surface of the driving wheel forward, the air resistance $\overline{F}_\text{d}$ from the front backward, ending at the front surface, and the rolling resistance $\overline{F}_\text{r}$ from the bottom surface backward. |
| en | F_v 18 vasen<br>F_r 6,0 vasen | F_v 18 vasen työntö @oikea<br>F_r 6,0 vasen kitka |
| en | **Formula:** $\Sigma F = ma$ and $a = 0$, so $\Sigma F = 0$. With forwards as positive, $\Sigma F = F - F_\text{v} - F_\text{r} = 0$ and $F = F_\text{v} + F_\text{r}$ | **Formula:** $\Sigma F = ma$ and $a = 0$, so $\Sigma F = 0$. With forwards as positive, $\Sigma F = F - F_\text{d} - F_\text{r} = 0$ and $F = F_\text{d} + F_\text{r}$ |
| fi-easy | **Voimakuvio:** Pyöräilijä ja pyörä ovat yhtenä suorakulmiona, ja positiivinen suunta on eteenpäin. Paino $\overline{G}$ lähtee keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös. Nuolet ovat yhtä pitkät. Tien kitkavoima $\overline{F}$ lähtee vetävän pyörän alapinnasta eteenpäin. Ilmanvastus $\overline{F}_\text{v}$ ja vierimisvastus $\overline{F}_\text{r}$ osoittavat taaksepäin. | **Voimakuvio:** Pyöräilijä ja pyörä ovat yhtenä suorakulmiona, ja positiivinen suunta on eteenpäin. Paino $\overline{G}$ lähtee keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös. Nuolet ovat yhtä pitkät. Tien kitkavoima $\overline{F}$ lähtee vetävän pyörän alapinnasta eteenpäin. Ilmanvastus $\overline{F}_\text{v}$ tulee edestä ja päättyy etupintaan. Vierimisvastus $\overline{F}_\text{r}$ lähtee alapinnasta taaksepäin. |
| fi-easy | F_v 18 vasen<br>F_r 6,0 vasen | F_v 18 vasen työntö @oikea<br>F_r 6,0 vasen kitka |

### solutions.md fy4-14-L1-08

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given:** $m = 60.0\,\text{kg}$, air resistance $F_\text{v} = 1500\,\text{N}$, the skydiver moves down; the student's result $2089\,\text{N}$; $g = 9.81\,\text{m/s}^2$ | **Given:** $m = 60.0\,\text{kg}$, air resistance $F_\text{d} = 1500\,\text{N}$, the skydiver moves down; the student's result $2089\,\text{N}$; $g = 9.81\,\text{m/s}^2$ |
| en | **Free-body diagram:** The skydiver with the parachute as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from the top surface upwards, longer than the weight. The velocity down is marked separately next to the diagram. | **Free-body diagram:** The skydiver with the parachute as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from the top surface upwards, longer than the weight. The velocity down is marked separately next to the diagram. |
| en | **Formula:** $\Sigma F = G - F_\text{v}$ and $G = mg$, so $\Sigma F = mg - F_\text{v}$, and the magnitude of the net force is $\|\Sigma F\|$ | **Formula:** $\Sigma F = G - F_\text{d}$ and $G = mg$, so $\Sigma F = mg - F_\text{d}$, and the magnitude of the net force is $\|\Sigma F\|$ |

### solutions.md fy4-14-L1-09

| kieli | NYT | UUSI |
|---|---|---|
| en | **Principle:** The forces acting on the ball are the weight $\overline{G}$ and the air resistance $\overline{F}_\text{v}$, and the equation of motion is $\overline{G} + \overline{F}_\text{v} = m\overline{a}$. The air resistance points against the velocity and increases as the speed increases. At the terminal speed $F_\text{v} = G$, so the net force is zero. | **Principle:** The forces acting on the ball are the weight $\overline{G}$ and the air resistance $\overline{F}_\text{d}$, and the equation of motion is $\overline{G} + \overline{F}_\text{d} = m\overline{a}$. The air resistance points against the velocity and increases as the speed increases. At the terminal speed $F_\text{d} = G$, so the net force is zero. |
| en | 3 true: during the fall the air resistance increases with the speed, so the net force $mg - F_\text{v}$ and the acceleration decrease. | 3 true: during the fall the air resistance increases with the speed, so the net force $mg - F_\text{d}$ and the acceleration decrease. |

### solutions.md fy4-14-L2-01

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given:** $m = 5.10\,\text{g}$, air resistance $F_\text{v} = 0.600\,mg$; $g = 9.81\,\text{m/s}^2$ | **Given:** $m = 5.10\,\text{g}$, air resistance $F_\text{d} = 0.600\,mg$; $g = 9.81\,\text{m/s}^2$ |
| en | **Free-body diagram:** The shuttlecock as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down, the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, shorter than the weight, and the acceleration down. | **Free-body diagram:** The shuttlecock as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down, the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, shorter than the weight, and the acceleration down. |
| en | **Formula:** $G - F_\text{v} = ma$, that is $mg - 0.600\,mg = ma$. The mass cancels: $a = 0.400 \cdot g$ | **Formula:** $G - F_\text{d} = ma$, that is $mg - 0.600\,mg = ma$. The mass cancels: $a = 0.400 \cdot g$ |

### solutions.md fy4-14-L2-02

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the air resistance $F_\text{v}$ in $\text{N}$<br>**Principle:** The acceleration of the skydiver is smaller than $g$, so some force opposes the weight: air resistance, up. By Newton's second law the net force $G - F_\text{v}$ is the mass times the acceleration, and the air resistance is solved from it.<br>**Free-body diagram:** The skydiver as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, shorter than the weight. The acceleration down is marked separately next to the diagram. | **Find:** the air resistance $F_\text{d}$ in $\text{N}$<br>**Principle:** The acceleration of the skydiver is smaller than $g$, so some force opposes the weight: air resistance, up. By Newton's second law the net force $G - F_\text{d}$ is the mass times the acceleration, and the air resistance is solved from it.<br>**Free-body diagram:** The skydiver as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, shorter than the weight. The acceleration down is marked separately next to the diagram. |
| en | **Formula:** $\Sigma F = ma$ and $\Sigma F = G - F_\text{v} = mg - F_\text{v}$, so $mg - F_\text{v} = ma$ and $F_\text{v} = mg - ma = m(g - a)$ | **Formula:** $\Sigma F = ma$ and $\Sigma F = G - F_\text{d} = mg - F_\text{d}$, so $mg - F_\text{d} = ma$ and $F_\text{d} = mg - ma = m(g - a)$ |
| en | **Substitution:** $$\begin{aligned} &F_\text{v} \\ &= 70.0\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &- 6.00\,\text{m/s}^2) \\ &= 70.0\,\text{kg}\cdot 3.81\,\text{m/s}^2 \\ &= 266.7\,\text{N} \end{aligned}$$ | **Substitution:** $$\begin{aligned} &F_\text{d} \\ &= 70.0\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &- 6.00\,\text{m/s}^2) \\ &= 70.0\,\text{kg}\cdot 3.81\,\text{m/s}^2 \\ &= 266.7\,\text{N} \end{aligned}$$ |

### solutions.md fy4-14-L2-03

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given:** $m = 57.0\,\text{g}$, air resistance $F_\text{v} = 0.250\,\text{N}$, the ball is rising; $g = 9.81\,\text{m/s}^2$ | **Given:** $m = 57.0\,\text{g}$, air resistance $F_\text{d} = 0.250\,\text{N}$, the ball is rising; $g = 9.81\,\text{m/s}^2$ |
| en | **Free-body diagram:** The ball as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from above, ending at the top surface. The velocity up and the acceleration down are marked separately. | **Free-body diagram:** The ball as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from above, ending at the top surface. The velocity up and the acceleration down are marked separately. |
| en | **Formula:** $\Sigma F = ma$ and $\Sigma F = -G - F_\text{v} = -mg - F_\text{v}$, so $-mg - F_\text{v} = ma$ and $a = -\dfrac{mg + F_\text{v}}{m} = -\left(g + \dfrac{F_\text{v}}{m}\right)$ | **Formula:** $\Sigma F = ma$ and $\Sigma F = -G - F_\text{d} = -mg - F_\text{d}$, so $-mg - F_\text{d} = ma$ and $a = -\dfrac{mg + F_\text{d}}{m} = -\left(g + \dfrac{F_\text{d}}{m}\right)$ |

### solutions.md fy4-14-L2-04

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Voimakuvio:** Auto suorakulmiona, positiivinen suunta liikkeen suuntaan. Paino $\overline{G}$ keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös, yhtä pitkinä. Ilmanvastus $\overline{F}_\text{v}$ ja vierimisvastus $\overline{F}_\text{r}$ taaksepäin. Eteenpäin vievää voimaa ei ole. | **Voimakuvio:** Auto suorakulmiona, positiivinen suunta liikkeen suuntaan. Paino $\overline{G}$ keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös, yhtä pitkinä. Ilmanvastus $\overline{F}_\text{v}$ edestä taaksepäin etupintaan asti ja vierimisvastus $\overline{F}_\text{r}$ alapinnasta taaksepäin. Eteenpäin vievää voimaa ei ole. |
| fi | F_v 450 vasen<br>F_r 180 vasen | F_v 450 vasen työntö @oikea<br>F_r 180 vasen kitka |
| en | **Given:** $m = 1200\,\text{kg}$, air resistance $F_\text{v} = 450\,\text{N}$, rolling resistance $F_\text{r} = 180\,\text{N}$, the engine is not driving; speed $100\,\text{km/h}$ (not needed) | **Given:** $m = 1200\,\text{kg}$, air resistance $F_\text{d} = 450\,\text{N}$, rolling resistance $F_\text{r} = 180\,\text{N}$, the engine is not driving; speed $100\,\text{km/h}$ (not needed) |
| en | **Free-body diagram:** The car as a rectangle, positive direction in the direction of motion. The weight $\overline{G}$ from the centre down and the normal force of the road $\overline{N}$ from the bottom surface up, equally long. The air resistance $\overline{F}_\text{v}$ and the rolling resistance $\overline{F}_\text{r}$ backward. There is no force forward. | **Free-body diagram:** The car as a rectangle, positive direction in the direction of motion. The weight $\overline{G}$ from the centre down and the normal force of the road $\overline{N}$ from the bottom surface up, equally long. The air resistance $\overline{F}_\text{d}$ from the front backward, ending at the front surface, and the rolling resistance $\overline{F}_\text{r}$ from the bottom surface backward. There is no force forward. |
| en | F_v 450 vasen<br>F_r 180 vasen | F_v 450 vasen työntö @oikea<br>F_r 180 vasen kitka |
| en | **Formula:** $\Sigma F = ma$ and $\Sigma F = -F_\text{v} - F_\text{r}$ (positive direction forwards), so $-F_\text{v} - F_\text{r} = ma$ and $a = -\dfrac{F_\text{v} + F_\text{r}}{m}$ | **Formula:** $\Sigma F = ma$ and $\Sigma F = -F_\text{d} - F_\text{r}$ (positive direction forwards), so $-F_\text{d} - F_\text{r} = ma$ and $a = -\dfrac{F_\text{d} + F_\text{r}}{m}$ |
| fi-easy | **Voimakuvio:** Auto on suorakulmio, ja positiivinen suunta on liikkeen suunta. Paino $\overline{G}$ lähtee keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös. Nuolet ovat yhtä pitkät. Ilmanvastus $\overline{F}_\text{v}$ ja vierimisvastus $\overline{F}_\text{r}$ osoittavat taaksepäin. Eteenpäin vievää voimaa ei ole. | **Voimakuvio:** Auto on suorakulmio, ja positiivinen suunta on liikkeen suunta. Paino $\overline{G}$ lähtee keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös. Nuolet ovat yhtä pitkät. Ilmanvastus $\overline{F}_\text{v}$ tulee edestä ja päättyy etupintaan. Vierimisvastus $\overline{F}_\text{r}$ lähtee alapinnasta taaksepäin. Eteenpäin vievää voimaa ei ole. |
| fi-easy | F_v 450 vasen<br>F_r 180 vasen | F_v 450 vasen työntö @oikea<br>F_r 180 vasen kitka |

### solutions.md fy4-14-L2-05

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the air resistance $F_\text{v}$ at the moment $t = 0.60\,\text{s}$ in $\text{N}$ | **Find:** the air resistance $F_\text{d}$ at the moment $t = 0.60\,\text{s}$ in $\text{N}$ |
| en | **Free-body diagram:** The ball as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, shorter than the weight. | **Free-body diagram:** The ball as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, shorter than the weight. |
| en | **Formula:** $a = \dfrac{v_2 - v_1}{t_2 - t_1}$. Newton's second law: $\Sigma F = ma$, and $\Sigma F = G - F_\text{v} = mg - F_\text{v}$, so $mg - F_\text{v} = ma$ and $F_\text{v} = mg - ma = m(g - a)$ | **Formula:** $a = \dfrac{v_2 - v_1}{t_2 - t_1}$. Newton's second law: $\Sigma F = ma$, and $\Sigma F = G - F_\text{d} = mg - F_\text{d}$, so $mg - F_\text{d} = ma$ and $F_\text{d} = mg - ma = m(g - a)$ |
| en | **Substitution:** $a = \dfrac{5.15\,\text{m/s} - 3.35\,\text{m/s}}{0.80\,\text{s} - 0.40\,\text{s}} = 4.50\,\text{m/s}^2$ and $$\begin{aligned} &F_\text{v} \\ &= 0.0200\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &- 4.50\,\text{m/s}^2) \\ &= 0.0200\,\text{kg}\cdot 5.31\,\text{m/s}^2 \\ &= 0.1062\,\text{N} \end{aligned}$$ | **Substitution:** $a = \dfrac{5.15\,\text{m/s} - 3.35\,\text{m/s}}{0.80\,\text{s} - 0.40\,\text{s}} = 4.50\,\text{m/s}^2$ and $$\begin{aligned} &F_\text{d} \\ &= 0.0200\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &- 4.50\,\text{m/s}^2) \\ &= 0.0200\,\text{kg}\cdot 5.31\,\text{m/s}^2 \\ &= 0.1062\,\text{N} \end{aligned}$$ |

### solutions.md fy4-14-L2-06

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** a) the air resistance $F_\text{v}$ acting on cone 4 at terminal velocity in $\text{N}$; b) how many times greater it is than the one acting on cone 1 | **Find:** a) the air resistance $F_\text{d}$ acting on cone 4 at terminal velocity in $\text{N}$; b) how many times greater it is than the one acting on cone 1 |
| en | **Free-body diagram:** The cone as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, equally long. | **Free-body diagram:** The cone as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, equally long. |
| en | **Formula:** $\Sigma F = ma$ and $a = 0$, so $\Sigma F = G - F_\text{v} = mg - F_\text{v} = 0$ and $F_\text{v} = mg$ | **Formula:** $\Sigma F = ma$ and $a = 0$, so $\Sigma F = G - F_\text{d} = mg - F_\text{d} = 0$ and $F_\text{d} = mg$ |
| en | **Substitution:** a) $F_\text{v} = 4.8 \cdot 10^{-3}\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 0.047088\,\text{N}$. b) The ratio of the air resistances is the same as the ratio of the masses: $4.8\,\text{g} : 1.2\,\text{g} = 4.0$. The ratio of the speeds is $1.49\,\text{m/s} : 0.72\,\text{m/s} = 2.1$. | **Substitution:** a) $F_\text{d} = 4.8 \cdot 10^{-3}\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 0.047088\,\text{N}$. b) The ratio of the air resistances is the same as the ratio of the masses: $4.8\,\text{g} : 1.2\,\text{g} = 4.0$. The ratio of the speeds is $1.49\,\text{m/s} : 0.72\,\text{m/s} = 2.1$. |

### solutions.md fy4-14-L2-08

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** a) the air resistance $F_\text{v}$ at the moment $t = 8.0\,\text{s}$ in $\text{N}$; b) the air resistance as a percentage of the weight, and the value the speed approaches and the air resistance then | **Find:** a) the air resistance $F_\text{d}$ at the moment $t = 8.0\,\text{s}$ in $\text{N}$; b) the air resistance as a percentage of the weight, and the value the speed approaches and the air resistance then |
| en | **Free-body diagram:** The skydiver as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, shorter than the weight because the speed is still increasing. | **Free-body diagram:** The skydiver as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, shorter than the weight because the speed is still increasing. |
| en | **Formula:** $a = \dfrac{v_2 - v_1}{t_2 - t_1}$. Newton's second law: $\Sigma F = ma$, and $\Sigma F = G - F_\text{v} = mg - F_\text{v}$, so $mg - F_\text{v} = ma$ and $F_\text{v} = mg - ma = m(g - a)$ | **Formula:** $a = \dfrac{v_2 - v_1}{t_2 - t_1}$. Newton's second law: $\Sigma F = ma$, and $\Sigma F = G - F_\text{d} = mg - F_\text{d}$, so $mg - F_\text{d} = ma$ and $F_\text{d} = mg - ma = m(g - a)$ |
| en | **Substitution:** a) $a = \dfrac{46.4\,\text{m/s} - 40.4\,\text{m/s}}{10.0\,\text{s} - 6.0\,\text{s}} = 1.50\,\text{m/s}^2$ and $$\begin{aligned} &F_\text{v} \\ &= 75.0\,\text{kg} \cdot (9.81\,\text{m/s}^2 \\ &- 1.50\,\text{m/s}^2) \\ &= 75.0\,\text{kg} \cdot 8.31\,\text{m/s}^2 \\ &= 623.25\,\text{N} \end{aligned}$$. b) The weight is $G = mg = 75.0\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 735.75\,\text{N}$, so $\dfrac{F_\text{v}}{G} = \dfrac{623.25\,\text{N}}{735.75\,\text{N}} = 0.847$<br>**Answer:** a) $F_\text{v} \approx 620\,\text{N}$ upward. The acceleration $1.5\,\text{m/s}^2$ read from the graph is a two-figure estimate, so the force is an estimate too. b) The air resistance is about $85\,\%$ of the weight. The points of the graph level off near $48\,\text{m/s}$: over the last two seconds the speed increases by only $0.9\,\text{m/s}$. When the speed no longer changes, the acceleration is zero, so the net force is zero and the air resistance equals the weight, about $736\,\text{N}$. | **Substitution:** a) $a = \dfrac{46.4\,\text{m/s} - 40.4\,\text{m/s}}{10.0\,\text{s} - 6.0\,\text{s}} = 1.50\,\text{m/s}^2$ and $$\begin{aligned} &F_\text{d} \\ &= 75.0\,\text{kg} \cdot (9.81\,\text{m/s}^2 \\ &- 1.50\,\text{m/s}^2) \\ &= 75.0\,\text{kg} \cdot 8.31\,\text{m/s}^2 \\ &= 623.25\,\text{N} \end{aligned}$$. b) The weight is $G = mg = 75.0\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 735.75\,\text{N}$, so $\dfrac{F_\text{d}}{G} = \dfrac{623.25\,\text{N}}{735.75\,\text{N}} = 0.847$<br>**Answer:** a) $F_\text{d} \approx 620\,\text{N}$ upward. The acceleration $1.5\,\text{m/s}^2$ read from the graph is a two-figure estimate, so the force is an estimate too. b) The air resistance is about $85\,\%$ of the weight. The points of the graph level off near $48\,\text{m/s}$: over the last two seconds the speed increases by only $0.9\,\text{m/s}$. When the speed no longer changes, the acceleration is zero, so the net force is zero and the air resistance equals the weight, about $736\,\text{N}$. |

### solutions.md fy4-14-L3-01

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The skydiver as a rectangle, positive direction down. Before the change, the weight $\overline{G}$ and the air resistance $\overline{F}_\text{v}$ are equally long. Right after the change, the weight from the centre down and the air resistance from below, ending at the bottom surface, half the length of the weight. | **Free-body diagram:** The skydiver as a rectangle, positive direction down. Before the change, the weight $\overline{G}$ and the air resistance $\overline{F}_\text{d}$ are equally long. Right after the change, the weight from the centre down and the air resistance from below, ending at the bottom surface, half the length of the weight. |
| en | **Formula:** Before the change $\Sigma F = 0$, so $mg - F_\text{v} = 0$ and $F_\text{v} = mg$; after the change $F_\text{v}' = \tfrac{1}{2}mg$. Newton's second law $\Sigma F = ma$ with $\Sigma F = mg - F_\text{v}'$ gives $mg - F_\text{v}' = ma$ and $a = \dfrac{mg - \tfrac{1}{2}mg}{m} = \dfrac{g}{2}$ | **Formula:** Before the change $\Sigma F = 0$, so $mg - F_\text{d} = 0$ and $F_\text{d} = mg$; after the change $F_\text{d}' = \tfrac{1}{2}mg$. Newton's second law $\Sigma F = ma$ with $\Sigma F = mg - F_\text{d}'$ gives $mg - F_\text{d}' = ma$ and $a = \dfrac{mg - \tfrac{1}{2}mg}{m} = \dfrac{g}{2}$ |

### solutions.md fy4-14-L3-02

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given:** $m = 0.200\,\text{kg}$, air resistance $F_\text{v} = 0.600\,\text{N}$ both on the way up and on the way down; $g = 9.81\,\text{m/s}^2$ | **Given:** $m = 0.200\,\text{kg}$, air resistance $F_\text{d} = 0.600\,\text{N}$ both on the way up and on the way down; $g = 9.81\,\text{m/s}^2$ |
| en | **Free-body diagram:** Two diagrams, the ball as a rectangle. On the way up, the weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from above, ending at the top surface. On the way down, the weight down and the air resistance from below, ending at the bottom surface. In both, the positive direction is down. | **Free-body diagram:** Two diagrams, the ball as a rectangle. On the way up, the weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from above, ending at the top surface. On the way down, the weight down and the air resistance from below, ending at the bottom surface. In both, the positive direction is down. |
| en | **Formula:** Newton's second law $\Sigma F = ma$, positive direction down. On the way up the weight and the air resistance both point down: $\Sigma F = G + F_\text{v} = mg + F_\text{v}$, so $mg + F_\text{v} = ma_1$ and $a_1 = g + \dfrac{F_\text{v}}{m}$. On the way down the air resistance points up: $\Sigma F = G - F_\text{v} = mg - F_\text{v}$, so $mg - F_\text{v} = ma_2$ and $a_2 = g - \dfrac{F_\text{v}}{m}$. The difference is $\Delta a = a_1 - a_2 = \dfrac{2F_\text{v}}{m}$ | **Formula:** Newton's second law $\Sigma F = ma$, positive direction down. On the way up the weight and the air resistance both point down: $\Sigma F = G + F_\text{d} = mg + F_\text{d}$, so $mg + F_\text{d} = ma_1$ and $a_1 = g + \dfrac{F_\text{d}}{m}$. On the way down the air resistance points up: $\Sigma F = G - F_\text{d} = mg - F_\text{d}$, so $mg - F_\text{d} = ma_2$ and $a_2 = g - \dfrac{F_\text{d}}{m}$. The difference is $\Delta a = a_1 - a_2 = \dfrac{2F_\text{d}}{m}$ |

### solutions.md fy4-14-L3-03

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the air resistance $F_\text{v}$ at the moment corresponding to the point $P$, in $\text{N}$ | **Find:** the air resistance $F_\text{d}$ at the moment corresponding to the point $P$, in $\text{N}$ |
| en | **Free-body diagram:** The ball as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, shorter than the weight. | **Free-body diagram:** The ball as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, shorter than the weight. |
| en | **Formula:** $a = \dfrac{\Delta v}{\Delta t}$. Newton's second law: $\Sigma F = ma$, and $\Sigma F = G - F_\text{v} = mg - F_\text{v}$, so $mg - F_\text{v} = ma$ and $F_\text{v} = mg - ma = m(g - a)$ | **Formula:** $a = \dfrac{\Delta v}{\Delta t}$. Newton's second law: $\Sigma F = ma$, and $\Sigma F = G - F_\text{d} = mg - F_\text{d}$, so $mg - F_\text{d} = ma$ and $F_\text{d} = mg - ma = m(g - a)$ |
| en | **Substitution:** $a = \dfrac{15.0\,\text{m/s} - 2.0\,\text{m/s}}{2.0\,\text{s} - 0\,\text{s}} = 6.5\,\text{m/s}^2$ and $$\begin{aligned} &F_\text{v} \\ &= 0.150\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &- 6.5\,\text{m/s}^2) \\ &= 0.150\,\text{kg}\cdot 3.31\,\text{m/s}^2 \\ &= 0.4965\,\text{N} \end{aligned}$$ | **Substitution:** $a = \dfrac{15.0\,\text{m/s} - 2.0\,\text{m/s}}{2.0\,\text{s} - 0\,\text{s}} = 6.5\,\text{m/s}^2$ and $$\begin{aligned} &F_\text{d} \\ &= 0.150\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &- 6.5\,\text{m/s}^2) \\ &= 0.150\,\text{kg}\cdot 3.31\,\text{m/s}^2 \\ &= 0.4965\,\text{N} \end{aligned}$$ |

### solutions.md fy4-14-L3-04

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** a) the air resistance $F_\text{v}$ at the moment $t = 1.0\,\text{s}$ in $\text{N}$; b) the air resistance as a multiple of the weight and the direction of the net force; c) the air resistance at the end | **Find:** a) the air resistance $F_\text{d}$ at the moment $t = 1.0\,\text{s}$ in $\text{N}$; b) the air resistance as a multiple of the weight and the direction of the net force; c) the air resistance at the end |
| en | **Free-body diagram:** The skydiver with the parachute as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from the top surface upwards, clearly longer than the weight. The velocity down is marked separately next to the diagram. | **Free-body diagram:** The skydiver with the parachute as a rectangle, positive direction down. The weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from the top surface upwards, clearly longer than the weight. The velocity down is marked separately next to the diagram. |
| en | **Formula:** $a = \dfrac{v_2 - v_1}{t_2 - t_1}$. Newton's second law: $\Sigma F = ma$, and $\Sigma F = G - F_\text{v} = mg - F_\text{v}$, so $mg - F_\text{v} = ma$ and $F_\text{v} = mg - ma = m(g - a)$. At the end $a = 0$, so $\Sigma F = 0$ and $F_\text{v} = mg$. | **Formula:** $a = \dfrac{v_2 - v_1}{t_2 - t_1}$. Newton's second law: $\Sigma F = ma$, and $\Sigma F = G - F_\text{d} = mg - F_\text{d}$, so $mg - F_\text{d} = ma$ and $F_\text{d} = mg - ma = m(g - a)$. At the end $a = 0$, so $\Sigma F = 0$ and $F_\text{d} = mg$. |
| en | **Substitution:** a) $a = \dfrac{15.5\,\text{m/s} - 33.0\,\text{m/s}}{1.5\,\text{s} - 0.5\,\text{s}} = -17.5\,\text{m/s}^2$ and $$\begin{aligned} &F_\text{v} \\ &= 82.0\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &+ 17.5\,\text{m/s}^2) \\ &= 82.0\,\text{kg}\cdot 27.31\,\text{m/s}^2 \\ &= 2239.42\,\text{N} \end{aligned}$$. b) $mg = 82.0\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 804.42\,\text{N}$, so $F_\text{v} : mg = 2239.42\,\text{N} : 804.42\,\text{N} = 2.78$. c) $F_\text{v} = mg = 804.42\,\text{N}$.<br>**Answer:** a) $2.2 \cdot 10^3\,\text{N}$ upward, two significant figures, because the acceleration comes from a $1.0\,\text{s}$ interval. b) The air resistance is about $2.8$ times the weight $804\,\text{N}$. The net force $\Sigma F = mg - F_\text{v} = -1435\,\text{N}$ points up, because the acceleration is up. The skydiver does not rise, because the net force only decreases the downward speed: the speed is positive downward at every point of the table. c) The air resistance is about $804\,\text{N}$, the size of the weight. The speed stays constant, because the weight and the air resistance cancel each other and the net force is zero. | **Substitution:** a) $a = \dfrac{15.5\,\text{m/s} - 33.0\,\text{m/s}}{1.5\,\text{s} - 0.5\,\text{s}} = -17.5\,\text{m/s}^2$ and $$\begin{aligned} &F_\text{d} \\ &= 82.0\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &+ 17.5\,\text{m/s}^2) \\ &= 82.0\,\text{kg}\cdot 27.31\,\text{m/s}^2 \\ &= 2239.42\,\text{N} \end{aligned}$$. b) $mg = 82.0\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 804.42\,\text{N}$, so $F_\text{d} : mg = 2239.42\,\text{N} : 804.42\,\text{N} = 2.78$. c) $F_\text{d} = mg = 804.42\,\text{N}$.<br>**Answer:** a) $2.2 \cdot 10^3\,\text{N}$ upward, two significant figures, because the acceleration comes from a $1.0\,\text{s}$ interval. b) The air resistance is about $2.8$ times the weight $804\,\text{N}$. The net force $\Sigma F = mg - F_\text{d} = -1435\,\text{N}$ points up, because the acceleration is up. The skydiver does not rise, because the net force only decreases the downward speed: the speed is positive downward at every point of the table. c) The air resistance is about $804\,\text{N}$, the size of the weight. The speed stays constant, because the weight and the air resistance cancel each other and the net force is zero. |

### solutions.md fy4-14-L3-05

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** a) the air resistance $F_\text{v}$ near the ground; b) the speed $v$ of the drop at the bottom in $\text{m/s}$ if there were no air resistance; c) an explanation of why raindrops are not dangerous | **Find:** a) the air resistance $F_\text{d}$ near the ground; b) the speed $v$ of the drop at the bottom in $\text{m/s}$ if there were no air resistance; c) an explanation of why raindrops are not dangerous |
| en | **Free-body diagram:** The drop as a small rectangle, positive direction down. Near the ground the weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{v}$ from below, ending at the bottom surface, equally long. | **Free-body diagram:** The drop as a small rectangle, positive direction down. Near the ground the weight $\overline{G}$ from the centre down and the air resistance $\overline{F}_\text{d}$ from below, ending at the bottom surface, equally long. |
| en | **Formula:** a) $\Sigma F = ma$ and $a = 0$, so $\Sigma F = G - F_\text{v} = mg - F_\text{v} = 0$ and $F_\text{v} = mg$. b) The motion is uniformly accelerated: $v^2 = v_0^2 + 2as$, where $v_0 = 0$, $a = g$ and $s = h$, so $v^2 = 2gh$ and $v = \sqrt{2gh}$. Without air resistance $\Sigma F = G = mg$ and $\Sigma F = ma$, so $a = g$. | **Formula:** a) $\Sigma F = ma$ and $a = 0$, so $\Sigma F = G - F_\text{d} = mg - F_\text{d} = 0$ and $F_\text{d} = mg$. b) The motion is uniformly accelerated: $v^2 = v_0^2 + 2as$, where $v_0 = 0$, $a = g$ and $s = h$, so $v^2 = 2gh$ and $v = \sqrt{2gh}$. Without air resistance $\Sigma F = G = mg$ and $\Sigma F = ma$, so $a = g$. |
| en | **Substitution:** a) $F_\text{v} = 1.40 \cdot 10^{-5}\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 1.373 \cdot 10^{-4}\,\text{N}$. b) $v = \sqrt{2 \cdot 9.81\,\text{m/s}^2 \cdot 1500\,\text{m}} = \sqrt{29430\,\text{m}^2/\text{s}^2} = 171.55\,\text{m/s}$ | **Substitution:** a) $F_\text{d} = 1.40 \cdot 10^{-5}\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 1.373 \cdot 10^{-4}\,\text{N}$. b) $v = \sqrt{2 \cdot 9.81\,\text{m/s}^2 \cdot 1500\,\text{m}} = \sqrt{29430\,\text{m}^2/\text{s}^2} = 171.55\,\text{m/s}$ |


## FY4/fy4-14/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | fy4-14: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=PASS, pedagogy=PASS, visual=stale) | fy4-14: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY4/fy4-15/exercises

### exercises.json level1[fy4-15-L1-09].tolerance

| kieli | NYT | UUSI |
|---|---|---|
| fi | 0.04 | 0.02 |
| en | 0.04 | 0.02 |
| fi-easy | 0.04 | 0.02 |


## FY4/fy4-15/exercises/review

### carry.tsv

| kieli | NYT | UUSI |
|---|---|---|
| fi | — | 2026-12-26	visual	43ffc051eb73e302	e673a621d3e41315	9eb4136cb146	answers |
| en | — | 2026-12-26	visual	12dddaca4b53577b	8b660a13a4c76163	9eb4136cb146	answers |
| fi-easy | — | 2026-12-26	visual	7405e90213c7bc77	8f2968f504481f5c	9eb4136cb146	answers |


## FY4/fy4-15/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | fy4-15: draft (science=stale, pedagogy=stale, visual=stale); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy4-15: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY4/fy4-16

### kalvot_figures.json v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | d |


## FY4/fy4-17

### figures.json Esimerkin kelluvan kuution voimakuvio, kuutio suorakulmiona: paino G keskipisteestä alas ja noste F_noste alhaalta ylös alapintaan asti, yhtä pitkinä. Oikealla pieni nuoli y ylös: positiivinen suunta on ylös.

| kieli | NYT | UUSI |
|---|---|---|
| en | The free-body diagram of the floating cube of the example, the cube as a rectangle: the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, equally long. On the right a small arrow y pointing up: the positive direction is up. | The free-body diagram of the floating cube of the example, the cube as a rectangle: the weight G from the centre down and the buoyant force F_b pointing up and ending at the bottom surface, equally long. On the right a small arrow y pointing up: the positive direction is up. |

### figures.json F_noste

| kieli | NYT | UUSI |
|---|---|---|
| en | F_buoyancy | F_b |

### figures.json F_v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | F_d |

### figures.json Kolme tilannetta vedessä, voimat mittakaavassa. Ylhäällä vesiastia ja kappale, alhaalla kappaleen voimakuvio, jossa kappale on suorakulmio. Vasemmalla puukappaletta pienempi alumiinikappale on kokonaan veden alla: sininen nopeusnuoli alas, paino G keskipisteestä alas ja noste F_noste alhaalta ylös alapintaan asti, noin 37 prosenttia painosta, ja oranssi kiihtyvyysnuoli alas. Keskellä puukappale kelluu osittain veden alla levossa: paino alas ja noste ylös yhtä pitkinä, kiihtyvyys on nolla. Oikealla vapautettu puukappale on kokonaan veden alla pohjan lähellä: heti vapautuksen jälkeen noste ylös on painoa pidempi (puun tiheys 600 kg/m³), ja oranssi kiihtyvyysnuoli osoittaa ylös.

| kieli | NYT | UUSI |
|---|---|---|
| en | Three situations in water, forces to scale. At the top a vessel of water and a body, below the free-body diagram of the body, in which the body is a rectangle. On the left an aluminium body, smaller than the wooden body, is completely under water: a blue velocity arrow down, the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, about 37 per cent of the weight, and an orange acceleration arrow down. In the middle a wooden body floats partly under water at rest: the weight down and the buoyant force up, equally long, the acceleration is zero. On the right a released wooden body is completely under water near the bottom: just after the release the buoyant force up is longer than the weight (the density of wood is 600 kg/m³), and an orange acceleration arrow points up. | Three situations in water, forces to scale. At the top a vessel of water and a body, below the free-body diagram of the body, in which the body is a rectangle. On the left an aluminium body, smaller than the wooden body, is completely under water: a blue velocity arrow down, the weight G from the centre down and the buoyant force F_b pointing up and ending at the bottom surface, about 37 per cent of the weight, and an orange acceleration arrow down. In the middle a wooden body floats partly under water at rest: the weight down and the buoyant force up, equally long, the acceleration is zero. On the right a released wooden body is completely under water near the bottom: just after the release the buoyant force up is longer than the weight (the density of wood is 600 kg/m³), and an orange acceleration arrow points up. |

### figures.json Mallikuvio: vesiastiassa roikkuu langan varassa alumiinikappale levossa, kokonaan veden alla. Vasemmalla tilannekuva. Oikealla kappaleen voimakuvio, kappale suorakulmiona: paino G keskipisteestä alas, noste F_noste alhaalta ylös alapintaan asti ja langan jännitysvoima T yläpinnasta ylös; paino on pisin, jännitysvoima keskipitkä ja noste lyhin, ja ylöspäin osoittavat nuolet yhdessä yhtä pitkät kuin paino.

| kieli | NYT | UUSI |
|---|---|---|
| en | Model diagram: an aluminium body hangs at rest on a string in a vessel of water, completely under water. On the left a situation picture. On the right the free-body diagram of the body, the body as a rectangle: the weight G from the centre down, the buoyant force F_buoyancy pointing up and ending at the bottom surface and the tension T of the string from the top surface up; the weight is the longest, the tension of medium length and the buoyant force the shortest, and the arrows pointing up are together as long as the weight. | Model diagram: an aluminium body hangs at rest on a string in a vessel of water, completely under water. On the left a situation picture. On the right the free-body diagram of the body, the body as a rectangle: the weight G from the centre down, the buoyant force F_b pointing up and ending at the bottom surface and the tension T of the string from the top surface up; the weight is the longest, the tension of medium length and the buoyant force the shortest, and the arrows pointing up are together as long as the weight. |

### figures.json Vasemmalla tilannekuva: vesiastiassa kelluu puupalikka levossa, osittain veden alla. Oikealla palikan voimakuvio, palikka suorakulmiona: paino G keskipisteestä alas ja noste F_noste alhaalta ylös alapintaan asti, painoa pidempänä.

| kieli | NYT | UUSI |
|---|---|---|
| en | On the left a situation picture: a wooden block floats at rest in a vessel of water, partly under water. On the right the free-body diagram of the block, the block as a rectangle: the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, longer than the weight. | On the left a situation picture: a wooden block floats at rest in a vessel of water, partly under water. On the right the free-body diagram of the block, the block as a rectangle: the weight G from the centre down and the buoyant force F_b pointing up and ending at the bottom surface, longer than the weight. |

### figures.json Vasemmalla tilannekuva: vesiastiassa kelluu puupalikka levossa, osittain veden alla. Oikealla palikan voimakuvio, palikka suorakulmiona: paino G keskipisteestä alas ja noste F_noste alhaalta ylös alapintaan asti, yhtä pitkinä.

| kieli | NYT | UUSI |
|---|---|---|
| en | On the left a situation picture: a wooden block floats at rest in a vessel of water, partly under water. On the right the free-body diagram of the block, the block as a rectangle: the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, equally long. | On the left a situation picture: a wooden block floats at rest in a vessel of water, partly under water. On the right the free-body diagram of the block, the block as a rectangle: the weight G from the centre down and the buoyant force F_b pointing up and ending at the bottom surface, equally long. |

### figures.json Vasemmalla tilannekuva: vesiastiassa kelluu puupalikka levossa, osittain veden alla. Oikealla palikan voimakuvio, palikka suorakulmiona: paino G keskipisteestä alas, noste F_noste alhaalta ylös alapintaan asti yhtä pitkänä kuin paino, ja lisäksi voima F yläpinnasta ylös.

| kieli | NYT | UUSI |
|---|---|---|
| en | On the left a situation picture: a wooden block floats at rest in a vessel of water, partly under water. On the right the free-body diagram of the block, the block as a rectangle: the weight G from the centre down, the buoyant force F_buoyancy pointing up and ending at the bottom surface as long as the weight, and in addition a force F from the top surface up. | On the left a situation picture: a wooden block floats at rest in a vessel of water, partly under water. On the right the free-body diagram of the block, the block as a rectangle: the weight G from the centre down, the buoyant force F_b pointing up and ending at the bottom surface as long as the weight, and in addition a force F from the top surface up. |

### figures.json Vasemmalla vesiastia, jossa kelluu kuutio, jonka tiheys on 600 kg/m³: kuution korkeudesta 60 prosenttia on veden pinnan alla, mittakaavassa. Kuution koko tilavuutta V merkitsee pystysuora mitta kuution vasemmalla puolella ja veden alla olevaa osaa V_syrj mitta oikealla puolella. Oikealla kuution voimakuvio: paino G keskipisteestä alas ja noste F_noste alhaalta ylös alapintaan asti, yhtä pitkinä. Alla yhtälö V_syrj/V = ρ_kappale/ρ_neste = 0,60.

| kieli | NYT | UUSI |
|---|---|---|
| en | On the left a vessel of water in which a cube with a density of 600 kg/m³ floats: 60 per cent of the height of the cube is below the water surface, to scale. A vertical dimension line on the left of the cube marks the whole volume V of the cube, and one on the right marks the part under water, V_disp. On the right the free-body diagram of the cube: the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, equally long. Below, the equation V_disp/V = ρ_body/ρ_liquid = 0.60. | On the left a vessel of water in which a cube with a density of 600 kg/m³ floats: 60 per cent of the height of the cube is below the water surface, to scale. A vertical dimension line on the left of the cube marks the whole volume V of the cube, and one on the right marks the part under water, V_disp. On the right the free-body diagram of the cube: the weight G from the centre down and the buoyant force F_b pointing up and ending at the bottom surface, equally long. Below, the equation V_disp/V = ρ_body/ρ_liquid = 0.60. |

### figures.json noste

| kieli | NYT | UUSI |
|---|---|---|
| en | buoyancy | b |

### figures.json v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | d |

### inquiry.json activities[check-2].hints[1]

| kieli | NYT | UUSI |
|---|---|---|
| en | Draw the free-body diagram: the weight down and the buoyant force up. With the positive direction up, $F_\text{buoyancy} - G = 0$. The buoyant force is $\rho V_\text{disp} g$. | Draw the free-body diagram: the weight down and the buoyant force up. With the positive direction up, $F_\text{b} - G = 0$. The buoyant force is $\rho V_\text{disp} g$. |

### inquiry.json activities[check-2].solution

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The cube as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. | **Free-body diagram:** The cube as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. |
| en | **Formula:** $F_\text{buoyancy} - G = 0$, $\rho V_\text{disp} g = mg$ and $V_\text{disp} = \dfrac{m}{\rho}$ | **Formula:** $F_\text{b} - G = 0$, $\rho V_\text{disp} g = mg$ and $V_\text{disp} = \dfrac{m}{\rho}$ |

### inquiry.json activities[check-3].criteria[3].detail

| kieli | NYT | UUSI |
|---|---|---|
| en | The weight from the centre, the buoyant force pointing up and ending at the bottom surface, the tension from the top surface up; each with its own symbol, for example $\overline{G}$, $\overline{F}_\text{buoyancy}$ and $\overline{T}$. | The weight from the centre, the buoyant force pointing up and ending at the bottom surface, the tension from the top surface up; each with its own symbol, for example $\overline{G}$, $\overline{F}_\text{b}$ and $\overline{T}$. |

### inquiry.json activities[check-3].criteria[5].detail

| kieli | NYT | UUSI |
|---|---|---|
| en | $T + F_\text{buoyancy} - G = 0$, so $T = G - F_\text{buoyancy}$. | $T + F_\text{b} - G = 0$, so $T = G - F_\text{b}$. |

### inquiry.json activities[check-3].model

| kieli | NYT | UUSI |
|---|---|---|
| en | The Earth (weight $\overline{G}$), the water (buoyant force $\overline{F}_\text{buoyancy}$) and the string (tension $\overline{T}$) act on the body. The weight is $G = mg \approx 2.65\,\text{N}$ down. The buoyant force is the weight of the displaced water: the mass of the water is $0.100\,\text{kg}$ (density $1000\,\text{kg/m}^3$ times volume $0.000100\,\text{m}^3$), so $F_\text{buoyancy} \approx 0.981\,\text{N}$ up. The body is at rest, so with the positive direction up the equation of motion is $T + F_\text{buoyancy} - G = 0$ and $T = G - F_\text{buoyancy} \approx 1.67\,\text{N}$. So the string pulls with a force smaller than the weight, and a spring scale in water would show a reading of $1.67\,\text{N}$ and not $2.65\,\text{N}$. | The Earth (weight $\overline{G}$), the water (buoyant force $\overline{F}_\text{b}$) and the string (tension $\overline{T}$) act on the body. The weight is $G = mg \approx 2.65\,\text{N}$ down. The buoyant force is the weight of the displaced water: the mass of the water is $0.100\,\text{kg}$ (density $1000\,\text{kg/m}^3$ times volume $0.000100\,\text{m}^3$), so $F_\text{b} \approx 0.981\,\text{N}$ up. The body is at rest, so with the positive direction up the equation of motion is $T + F_\text{b} - G = 0$ and $T = G - F_\text{b} \approx 1.67\,\text{N}$. So the string pulls with a force smaller than the weight, and a spring scale in water would show a reading of $1.67\,\text{N}$ and not $2.65\,\text{N}$. |

### inquiry.json activities[exp-1].measure[1].label

| kieli | NYT | UUSI |
|---|---|---|
| en | $F_\text{buoyancy}$ (N) | $F_\text{b}$ (N) |

### inquiry.json activities[exp-2].measure[1].label

| kieli | NYT | UUSI |
|---|---|---|
| en | $F_\text{buoyancy}$ (N) | $F_\text{b}$ (N) |

### inquiry.json activities[exp-3].measure[1].label

| kieli | NYT | UUSI |
|---|---|---|
| en | $F_\text{buoyancy}$ (N) | $F_\text{b}$ (N) |

### inquiry.json activities[exp-4].measure[1].label

| kieli | NYT | UUSI |
|---|---|---|
| en | $F_\text{buoyancy}$ (N) | $F_\text{b}$ (N) |

### inquiry.json activities[siirto].hints[1]

| kieli | NYT | UUSI |
|---|---|---|
| en | The buoyant force is greatest when the boat displaces a volume of water equal to its whole volume: $F_\text{buoyancy} = \rho V g$. Set it equal to the combined weight of the boat and the load. | The buoyant force is greatest when the boat displaces a volume of water equal to its whole volume: $F_\text{b} = \rho V g$. Set it equal to the combined weight of the boat and the load. |

### inquiry.json activities[siirto].solution

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The boat with its load as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. | **Free-body diagram:** The boat with its load as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. |
| en | **Formula:** $F_\text{buoyancy} - G = 0$ and $G = (m_\text{boat} + m_\text{load})g$. The greatest buoyant force is $F_\text{buoyancy} = \rho V g$, so $\rho V g = (m_\text{boat} + m_\text{load})g$ and $m_\text{load} = \rho V - m_\text{boat}$ | **Formula:** $F_\text{b} - G = 0$ and $G = (m_\text{boat} + m_\text{load})g$. The greatest buoyant force is $F_\text{b} = \rho V g$, so $\rho V g = (m_\text{boat} + m_\text{load})g$ and $m_\text{load} = \rho V - m_\text{boat}$ |

### inquiry.json activities[simulaatio].calc

| kieli | NYT | UUSI |
|---|---|---|
| en | The positive direction is up. The buoyant force is $F_\text{buoyancy} = \rho_\text{liquid} V_\text{disp} g$, where $V_\text{disp}$ is the volume of the part of the cube under water, and the weight is $G = \rho_\text{body} V g$ ($g = 9.81\,\text{m/s}^2$). For a cube held on a rod the force of the rod is $F_\text{rod} = G - F_\text{buoyancy}$; a positive value points up. The motion of a free cube is calculated from the equation of motion $F_\text{buoyancy} + F_\text{d} - G = ma$ in steps of one millisecond. At rest on the bottom $N = G - F_\text{buoyancy}$. The fraction under water is $\dfrac{V_\text{disp}}{V}$. | The positive direction is up. The buoyant force is $F_\text{b} = \rho_\text{liquid} V_\text{disp} g$, where $V_\text{disp}$ is the volume of the part of the cube under water, and the weight is $G = \rho_\text{body} V g$ ($g = 9.81\,\text{m/s}^2$). For a cube held on a rod the force of the rod is $F_\text{rod} = G - F_\text{b}$; a positive value points up. The motion of a free cube is calculated from the equation of motion $F_\text{b} + F_\text{d} - G = ma$ in steps of one millisecond. At rest on the bottom $N = G - F_\text{b}$. The fraction under water is $\dfrac{V_\text{disp}}{V}$. |

### inquiry.json activities[simulaatio].model

| kieli | NYT | UUSI |
|---|---|---|
| en | The values are model values calculated by the simulation. The cube is acted on by the weight $\overline{G}$ and the buoyant force $\overline{F}_\text{buoyancy}$, and when necessary also the normal force of the bottom $\overline{N}$, the force of the rod $\overline{F}_\text{rod}$ and, when moving, the resistance of the liquid $\overline{F}_\text{d}$. The vessel is so wide that the surface of the liquid neither rises nor falls. The buoyant force is calculated as the weight of the displaced liquid according to the part of the cube under water, not from the density of the cube. In the model the resistance of the liquid is proportional to the speed and chosen so that the motion is damped quickly; it does not affect the final state. The motion during settling is only an illustration, because the model does not take into account the water that moves with the cube. When the motion has been damped, a floating cube is set exactly at the equilibrium depth. The buoyant force caused by air is not taken into account for the cube. The densities are pine $450\,\text{kg/m}^3$ and birch $650\,\text{kg/m}^3$ (averages of the ranges in the MAFY table), ice $917\,\text{kg/m}^3$, aluminium $2700\,\text{kg/m}^3$, steel $7800\,\text{kg/m}^3$; water $1000\,\text{kg/m}^3$, sea water $1020\,\text{kg/m}^3$ and mercury $13530\,\text{kg/m}^3$. | The values are model values calculated by the simulation. The cube is acted on by the weight $\overline{G}$ and the buoyant force $\overline{F}_\text{b}$, and when necessary also the normal force of the bottom $\overline{N}$, the force of the rod $\overline{F}_\text{rod}$ and, when moving, the resistance of the liquid $\overline{F}_\text{d}$. The vessel is so wide that the surface of the liquid neither rises nor falls. The buoyant force is calculated as the weight of the displaced liquid according to the part of the cube under water, not from the density of the cube. In the model the resistance of the liquid is proportional to the speed and chosen so that the motion is damped quickly; it does not affect the final state. The motion during settling is only an illustration, because the model does not take into account the water that moves with the cube. When the motion has been damped, a floating cube is set exactly at the equilibrium depth. The buoyant force caused by air is not taken into account for the cube. The densities are pine $450\,\text{kg/m}^3$ and birch $650\,\text{kg/m}^3$ (averages of the ranges in the MAFY table), ice $917\,\text{kg/m}^3$, aluminium $2700\,\text{kg/m}^3$, steel $7800\,\text{kg/m}^3$; water $1000\,\text{kg/m}^3$, sea water $1020\,\text{kg/m}^3$ and mercury $13530\,\text{kg/m}^3$. |

### inquiry.json contribution

| kieli | NYT | UUSI |
|---|---|---|
| en | The buoyant force is included in the free-body diagram and the equation of motion: the simulation shows that the buoyant force is the weight of the displaced liquid and depends on the displaced volume, not on the substance of the body, that for a floating body $F_\text{buoyancy} = G$ and the fraction of the volume under water is given by the ratio of the densities, and that completely under water the buoyant force does not depend on the depth. | The buoyant force is included in the free-body diagram and the equation of motion: the simulation shows that the buoyant force is the weight of the displaced liquid and depends on the displaced volume, not on the substance of the body, that for a floating body $F_\text{b} = G$ and the fraction of the volume under water is given by the ratio of the densities, and that completely under water the buoyant force does not depend on the depth. |

### kalvot.json slides[arkhimedes].left[1].math

| kieli | NYT | UUSI |
|---|---|---|
| en | \qf{F_\text{buoyancy}} = \rho_\text{liquid}\,V_\text{disp}\,g | \qf{F_\text{b}} = \rho_\text{liquid}\,V_\text{disp}\,g |

### kalvot.json slides[ilma].left[2].math

| kieli | NYT | UUSI |
|---|---|---|
| en | \qf{F_\text{buoyancy}} = \qf{G} + \qf{N} | \qf{F_\text{b}} = \qf{G} + \qf{N} |

### kalvot.json slides[kelluva].left[1].math

| kieli | NYT | UUSI |
|---|---|---|
| en | \qf{F_\text{buoyancy}} = \qf{G} | \qf{F_\text{b}} = \qf{G} |

### kalvot.json slides[kertaus].left[4].p

| kieli | NYT | UUSI |
|---|---|---|
| en | 3. "Always $\qf{F_\text{buoyancy}} = \qf{G}$." | 3. "Always $\qf{F_\text{b}} = \qf{G}$." |

### kalvot.json slides[lanka].left[1].math

| kieli | NYT | UUSI |
|---|---|---|
| en | \qf{T} + \qf{F_\text{buoyancy}} = \qf{G} | \qf{T} + \qf{F_\text{b}} = \qf{G} |

### kalvot.json slides[lanka].left[2].math

| kieli | NYT | UUSI |
|---|---|---|
| en | \qf{T} = \qf{G} - \qf{F_\text{buoyancy}} | \qf{T} = \qf{G} - \qf{F_\text{b}} |

### kalvot.json slides[noste].left[3].p

| kieli | NYT | UUSI |
|---|---|---|
| en | What is left is the **buoyant force** $\qf{\overline{F}_\text{buoyancy}}$. In a liquid at rest it points **straight up**. | What is left is the **buoyant force** $\qf{\overline{F}_\text{b}}$. In a liquid at rest it points **straight up**. |

### kalvot.json slides[otsikko].keys[0]

| kieli | NYT | UUSI |
|---|---|---|
| en | **Buoyant force** $\qf{\overline{F}_\text{buoyancy}}$ upward | **Buoyant force** $\qf{\overline{F}_\text{b}}$ upward |

### kalvot.json slides[saanto].left[1].p

| kieli | NYT | UUSI |
|---|---|---|
| en | $\qf{F_\text{buoyancy}} < \qf{G}$: the body **sinks**. | $\qf{F_\text{b}} < \qf{G}$: the body **sinks**. |

### kalvot.json slides[saanto].left[2].p

| kieli | NYT | UUSI |
|---|---|---|
| en | $\qf{F_\text{buoyancy}} > \qf{G}$: a body completely under water **rises**. | $\qf{F_\text{b}} > \qf{G}$: a body completely under water **rises**. |

### kalvot.json slides[saanto].left[3].p

| kieli | NYT | UUSI |
|---|---|---|
| en | $\qf{F_\text{buoyancy}} = \qf{G}$: a body at rest **floats** partly submerged. | $\qf{F_\text{b}} = \qf{G}$: a body at rest **floats** partly submerged. |

### kalvot_figures.json noste

| kieli | NYT | UUSI |
|---|---|---|
| en | — | b |

### kalvot_figures.json v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | d |

### lesson.md A floating body

| kieli | NYT | UUSI |
|---|---|---|
| en | &F_\text{buoyancy} = G \\ | &F_\text{b} = G \\ |

### lesson.md A liquid pushes a body upwards

| kieli | NYT | UUSI |
|---|---|---|
| en | When a body is in a liquid or a gas, the surrounding substance presses on it from every side. The pressure is greater deeper down (chapter *Pressure and hydrostatic pressure*), so the force on the bottom surface of the body is greater than the force on its top surface. The forces on the sides cancel each other. What is left is an upward force, the **buoyant force** $\overline{F}_\text{buoyancy}$. The buoyant force is one of the forces acting on the body, like the weight $\overline{G}$, and it is caused by the liquid or gas around the body. When the liquid is at rest, the buoyant force points straight up. The figure shows the forces that hydrostatic pressure exerts on a submerged cube. | When a body is in a liquid or a gas, the surrounding substance presses on it from every side. The pressure is greater deeper down (chapter *Pressure and hydrostatic pressure*), so the force on the bottom surface of the body is greater than the force on its top surface. The forces on the sides cancel each other. What is left is an upward force, the **buoyant force** $\overline{F}_\text{b}$. The buoyant force is one of the forces acting on the body, like the weight $\overline{G}$, and it is caused by the liquid or gas around the body. When the liquid is at rest, the buoyant force points straight up. The figure shows the forces that hydrostatic pressure exerts on a submerged cube. |

### lesson.md A submerged body

| kieli | NYT | UUSI |
|---|---|---|
| en | When a body is completely inside a liquid, $V_\text{disp} = V$ and the buoyant force is $\rho_\text{liquid} V g$. The buoyant force does not depend on the depth as long as the density of the liquid, the displaced volume and $g$ stay the same. If the body is at rest hanging on a string, the string and the buoyant force act upwards and the weight downwards: $T + F_\text{buoyancy} = G$. So a spring scale shows a reading smaller than the weight. If the body is released, the equation of motion at the moment of release, when the resistance of the liquid is still zero, is $F_\text{buoyancy} - G = ma$ with the positive direction up: a body denser than the liquid sinks and a less dense one rises. The equation ignores the motion of the surrounding liquid. In reality the acceleration is smaller, because some of the liquid must also be set in motion. | When a body is completely inside a liquid, $V_\text{disp} = V$ and the buoyant force is $\rho_\text{liquid} V g$. The buoyant force does not depend on the depth as long as the density of the liquid, the displaced volume and $g$ stay the same. If the body is at rest hanging on a string, the string and the buoyant force act upwards and the weight downwards: $T + F_\text{b} = G$. So a spring scale shows a reading smaller than the weight. If the body is released, the equation of motion at the moment of release, when the resistance of the liquid is still zero, is $F_\text{b} - G = ma$ with the positive direction up: a body denser than the liquid sinks and a less dense one rises. The equation ignores the motion of the surrounding liquid. In reality the acceleration is smaller, because some of the liquid must also be set in motion. |

### lesson.md Buoyant force in air

| kieli | NYT | UUSI |
|---|---|---|
| en | Air is a gas, so it also produces a buoyant force $\rho_\text{air} V g$ on every body. The buoyant force on the volume of $0.070\,\text{m}^3$ of a person is only about $0.9\,\text{N}$, while the weight of the person is about $690\,\text{N}$, so it goes unnoticed. In a helium balloon the buoyant force is greater than the weight of the balloon and the helium together, and the balloon rises. If the balloon is pressed against the ceiling, the ceiling pushes it down with the normal force $\overline{N}$, and in equilibrium $F_\text{buoyancy} = G + N$. | Air is a gas, so it also produces a buoyant force $\rho_\text{air} V g$ on every body. The buoyant force on the volume of $0.070\,\text{m}^3$ of a person is only about $0.9\,\text{N}$, while the weight of the person is about $690\,\text{N}$, so it goes unnoticed. In a helium balloon the buoyant force is greater than the weight of the balloon and the helium together, and the balloon rises. If the balloon is pressed against the ceiling, the ceiling pushes it down with the normal force $\overline{N}$, and in equilibrium $F_\text{b} = G + N$. |

### lesson.md Common misconception

| kieli | NYT | UUSI |
|---|---|---|
| en | It is often thought that a light body floats and a heavy one sinks. What decides, however, is the density: a big ship is enormously heavy but floats, and a small steel ball sinks. Another mistake is to think that the buoyant force is greater deeper down. When a body is completely in the liquid, the buoyant force does not change with depth, because the displaced volume stays the same. A third mistake is to claim that no buoyant force acts on a sinking body. The reading of a spring scale in water is smaller than in air, even if the body sinks. A fourth mistake is to always write $F_\text{buoyancy} = G$: the buoyant force equals the weight only when the body has no vertical acceleration and no other vertical force (a string, a rod or the bottom) acts on it, as for a floating body. | It is often thought that a light body floats and a heavy one sinks. What decides, however, is the density: a big ship is enormously heavy but floats, and a small steel ball sinks. Another mistake is to think that the buoyant force is greater deeper down. When a body is completely in the liquid, the buoyant force does not change with depth, because the displaced volume stays the same. A third mistake is to claim that no buoyant force acts on a sinking body. The reading of a spring scale in water is smaller than in air, even if the body sinks. A fourth mistake is to always write $F_\text{b} = G$: the buoyant force equals the weight only when the body has no vertical acceleration and no other vertical force (a string, a rod or the bottom) acts on it, as for a floating body. |

### lesson.md Formula: Archimedes' principle

| kieli | NYT | UUSI |
|---|---|---|
| en | F_\text{buoyancy} &= G_\text{disp} \\ | F_\text{b} &= G_\text{disp} \\ |
| en | where $F_\text{buoyancy}$ is the buoyant force ($\text{N}$), $\rho_\text{liquid}$ the density of the liquid or gas ($\text{kg/m}^3$), $V_\text{disp}$ the displaced volume, that is, the volume of the part of the body inside the liquid ($\text{m}^3$), and $g = 9.81\,\text{m/s}^2$. The density of water is $1000\,\text{kg/m}^3$, of sea water $1.02 \cdot 10^3\,\text{kg/m}^3$ and of air $1.29\,\text{kg/m}^3$. | where $F_\text{b}$ is the buoyant force ($\text{N}$), $\rho_\text{liquid}$ the density of the liquid or gas ($\text{kg/m}^3$), $V_\text{disp}$ the displaced volume, that is, the volume of the part of the body inside the liquid ($\text{m}^3$), and $g = 9.81\,\text{m/s}^2$. The density of water is $1000\,\text{kg/m}^3$, of sea water $1.02 \cdot 10^3\,\text{kg/m}^3$ and of air $1.29\,\text{kg/m}^3$. |

### lesson.md Summary

| kieli | NYT | UUSI |
|---|---|---|
| en | - The buoyant force $\overline{F}_\text{buoyancy}$ is the force that a liquid or gas exerts on a body. In a liquid at rest it points straight up, and it arises because pressure increases with depth.<br>- Archimedes' principle: the buoyant force equals the weight of the displaced liquid or gas, $F_\text{buoyancy} = \rho_\text{liquid} V_\text{disp} g$. It does not depend on the substance of the body, nor on the depth when the body is completely in the liquid and the density of the liquid and $g$ are constant.<br>- A body sinks if the buoyant force is smaller than the weight and rises if it is greater. A floating body is at rest partly submerged, and then $F_\text{buoyancy} = G$. | - The buoyant force $\overline{F}_\text{b}$ is the force that a liquid or gas exerts on a body. In a liquid at rest it points straight up, and it arises because pressure increases with depth.<br>- Archimedes' principle: the buoyant force equals the weight of the displaced liquid or gas, $F_\text{b} = \rho_\text{liquid} V_\text{disp} g$. It does not depend on the substance of the body, nor on the depth when the body is completely in the liquid and the density of the liquid and $g$ are constant.<br>- A body sinks if the buoyant force is smaller than the weight and rises if it is greater. A floating body is at rest partly submerged, and then $F_\text{b} = G$. |

### lesson.md Worked example

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram.** In the free-body diagram the cube is a rectangle. The weight $\overline{G}$ starts at the centre and points down. The buoyant force $\overline{F}_\text{buoyancy}$ points up and ends at the bottom surface. The cube is at rest, so the arrows are equally long. The positive direction is up. | **Free-body diagram.** In the free-body diagram the cube is a rectangle. The weight $\overline{G}$ starts at the centre and points down. The buoyant force $\overline{F}_\text{b}$ points up and ends at the bottom surface. The cube is at rest, so the arrows are equally long. The positive direction is up. |
| en | &F_\text{buoyancy} - G = 0 \\ | &F_\text{b} - G = 0 \\ |

### lesson.md figure alt text

| kieli | NYT | UUSI |
|---|---|---|
| en | Three situations in water, forces to scale. At the top a vessel of water and a body, below the free-body diagram of the body, in which the body is a rectangle. On the left an aluminium body, smaller than the wooden body, is completely under water: a blue velocity arrow down, the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, about 37 per cent of the weight, and an orange acceleration arrow down. In the middle a wooden body floats partly under water at rest: the weight down and the buoyant force up, equally long, the acceleration is zero. On the right a released wooden body is completely under water near the bottom: just after the release the buoyant force up is longer than the weight (the density of wood is 600 kg/m³), and an orange acceleration arrow points up.<br>On the left a vessel of water in which a cube with a density of 600 kg/m³ floats: 60 per cent of the height of the cube is below the water surface, to scale. A vertical dimension line on the left of the cube marks the whole volume V of the cube, and one on the right marks the part under water, V_disp. On the right the free-body diagram of the cube: the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, equally long. Below, the equation V_disp/V = ρ_body/ρ_liquid = 0.60.<br>The free-body diagram of the floating cube of the example, the cube as a rectangle: the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, equally long. On the right a small arrow y pointing up: the positive direction is up. | Three situations in water, forces to scale. At the top a vessel of water and a body, below the free-body diagram of the body, in which the body is a rectangle. On the left an aluminium body, smaller than the wooden body, is completely under water: a blue velocity arrow down, the weight G from the centre down and the buoyant force F_b pointing up and ending at the bottom surface, about 37 per cent of the weight, and an orange acceleration arrow down. In the middle a wooden body floats partly under water at rest: the weight down and the buoyant force up, equally long, the acceleration is zero. On the right a released wooden body is completely under water near the bottom: just after the release the buoyant force up is longer than the weight (the density of wood is 600 kg/m³), and an orange acceleration arrow points up.<br>On the left a vessel of water in which a cube with a density of 600 kg/m³ floats: 60 per cent of the height of the cube is below the water surface, to scale. A vertical dimension line on the left of the cube marks the whole volume V of the cube, and one on the right marks the part under water, V_disp. On the right the free-body diagram of the cube: the weight G from the centre down and the buoyant force F_b pointing up and ending at the bottom surface, equally long. Below, the equation V_disp/V = ρ_body/ρ_liquid = 0.60.<br>The free-body diagram of the floating cube of the example, the cube as a rectangle: the weight G from the centre down and the buoyant force F_b pointing up and ending at the bottom surface, equally long. On the right a small arrow y pointing up: the positive direction is up. |


## FY4/fy4-17/exercises

### exercises.json level1[fy4-17-L1-08].text

| kieli | NYT | UUSI |
|---|---|---|
| en | A student calculated the buoyant force like this: "The buoyant force is the weight of the displaced water, so $F_\text{buoyancy} = \rho V g = 19.6\,\text{N}$." | A student calculated the buoyant force like this: "The buoyant force is the weight of the displaced water, so $F_\text{b} = \rho V g = 19.6\,\text{N}$." |

### exercises.json level3[fy4-17-L3-03].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Lautta tehdään kahdeksasta männynrungosta. Kunkin rungon tilavuus on $0{,}150\,\text{m}^3$ ja tiheys $520\,\text{kg/m}^3$. Lautta kelluu makeassa vedessä. Piirrä lautan voimakuvio, kun lautta on juuri ja juuri kokonaan veden alla kuormattuna. Kuinka suuri massa lautalle voidaan lastata? Vastaa kilogrammoina. | Lautta tehdään kahdeksasta männynrungosta. Kunkin rungon tilavuus on $0{,}150\,\text{m}^3$ ja tiheys $520\,\text{kg/m}^3$. Lautta kelluu makeassa vedessä. Piirrä lautan ja kuorman voimakuvio yhtenä kappaleena, kun lautta on juuri ja juuri kokonaan veden alla. Kuinka suuri massa lautalle voidaan lastata? Vastaa kilogrammoina. |
| en | A raft is made of eight pine logs. The volume of each log is $0.150\,\text{m}^3$ and its density $520\,\text{kg/m}^3$. The raft floats in fresh water. Draw the free-body diagram of the raft when it is just barely completely under water with its load. How large a mass can be loaded onto the raft? Answer in kilograms. | A raft is made of eight pine logs. The volume of each log is $0.150\,\text{m}^3$ and its density $520\,\text{kg/m}^3$. The raft floats in fresh water. Draw the free-body diagram of the raft and the load as one body when the raft is just barely completely under water. How large a mass can be loaded onto the raft? Answer in kilograms. |
| fi-easy | Lautta tehdään kahdeksasta männynrungosta. Kunkin rungon tilavuus on $0{,}150\,\text{m}^3$ ja tiheys $520\,\text{kg/m}^3$. Lautta kelluu makeassa vedessä. Piirrä lautan voimakuvio sillä hetkellä, kun lautta on juuri ja juuri kokonaan veden alla kuormattuna. Kuinka suuri massa lautalle voidaan lastata? Vastaa kilogrammoina. | Lautta tehdään kahdeksasta männynrungosta. Kunkin rungon tilavuus on $0{,}150\,\text{m}^3$ ja tiheys $520\,\text{kg/m}^3$. Lautta kelluu makeassa vedessä. Lautalla on kuorma. Piirrä lautan ja kuorman voimakuvio yhtenä kappaleena sillä hetkellä, kun lautta on juuri ja juuri kokonaan veden alla. Kuinka suuri massa lautalle voidaan lastata? Vastaa kilogrammoina. |

### solutions.md fy4-17-L1-01

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the buoyant force $F_\text{buoyancy}$ in $\text{N}$ | **Find:** the buoyant force $F_\text{b}$ in $\text{N}$ |
| en | **Free-body diagram:** The block as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, shorter than the weight, because the block sinks. | **Free-body diagram:** The block as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, shorter than the weight, because the block sinks. |
| en | **Formula:** $F_\text{buoyancy} = m_\text{disp}\,g$ and $m_\text{disp} = \rho V_\text{disp}$, where $V_\text{disp} = V$, so $F_\text{buoyancy} = \rho V g$ | **Formula:** $F_\text{b} = m_\text{disp}\,g$ and $m_\text{disp} = \rho V_\text{disp}$, where $V_\text{disp} = V$, so $F_\text{b} = \rho V g$ |
| en | **Substitution:** $m_\text{disp} = 1000\,\text{kg/m}^3 \cdot 0.00200\,\text{m}^3 = 2.00\,\text{kg}$ and $F_\text{buoyancy} = 2.00\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 19.62\,\text{N}$ | **Substitution:** $m_\text{disp} = 1000\,\text{kg/m}^3 \cdot 0.00200\,\text{m}^3 = 2.00\,\text{kg}$ and $F_\text{b} = 2.00\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 19.62\,\text{N}$ |

### solutions.md fy4-17-L1-02

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the buoyant force $F_\text{buoyancy}$ in $\text{N}$ | **Find:** the buoyant force $F_\text{b}$ in $\text{N}$ |
| en | **Free-body diagram:** The block as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. | **Free-body diagram:** The block as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. |
| en | **Formula:** $F_\text{buoyancy} - G = 0$ and $G = mg$, so $F_\text{buoyancy} = mg$ | **Formula:** $F_\text{b} - G = 0$ and $G = mg$, so $F_\text{b} = mg$ |
| en | **Substitution:** $F_\text{buoyancy} = 0.450\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 4.4145\,\text{N}$ | **Substitution:** $F_\text{b} = 0.450\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 4.4145\,\text{N}$ |

### solutions.md fy4-17-L1-04

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the buoyant force $F_\text{buoyancy}$ in $\text{N}$ | **Find:** the buoyant force $F_\text{b}$ in $\text{N}$ |
| en | **Free-body diagram:** The balloon as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface. The buoyant force is greater than the weight, so the balloon accelerates upwards. | **Free-body diagram:** The balloon as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface. The buoyant force is greater than the weight, so the balloon accelerates upwards. |
| en | **Formula:** $F_\text{buoyancy} = m_\text{disp}\,g$ and $m_\text{disp} = \rho_\text{air} V_\text{disp}$, where $V_\text{disp} = V$, so $F_\text{buoyancy} = \rho_\text{air} V g$ | **Formula:** $F_\text{b} = m_\text{disp}\,g$ and $m_\text{disp} = \rho_\text{air} V_\text{disp}$, where $V_\text{disp} = V$, so $F_\text{b} = \rho_\text{air} V g$ |
| en | **Substitution:** $m_\text{disp} = 1.29\,\text{kg/m}^3 \cdot 0.00500\,\text{m}^3 = 0.00645\,\text{kg}$ and $F_\text{buoyancy} = 0.00645\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 0.0632745\,\text{N}$ | **Substitution:** $m_\text{disp} = 1.29\,\text{kg/m}^3 \cdot 0.00500\,\text{m}^3 = 0.00645\,\text{kg}$ and $F_\text{b} = 0.00645\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 0.0632745\,\text{N}$ |

### solutions.md fy4-17-L1-05

| kieli | NYT | UUSI |
|---|---|---|
| en | **Given:** weight in air $G = 5.40\,\text{N}$, buoyant force in water $F_\text{buoyancy} = 2.00\,\text{N}$ | **Given:** weight in air $G = 5.40\,\text{N}$, buoyant force in water $F_\text{b} = 2.00\,\text{N}$ |
| en | **Free-body diagram:** The body as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down, the tension $\overline{T}$ upwards along the string and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface. | **Free-body diagram:** The body as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down, the tension $\overline{T}$ upwards along the string and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface. |
| en | **Formula:** $T + F_\text{buoyancy} - G = 0$, so $T = G - F_\text{buoyancy}$ | **Formula:** $T + F_\text{b} - G = 0$, so $T = G - F_\text{b}$ |

### solutions.md fy4-17-L1-06

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The body as a rectangle in water, positive direction up. The weight $\overline{G}$ from the centre down, the tension $\overline{T}$ up and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface. | **Free-body diagram:** The body as a rectangle in water, positive direction up. The weight $\overline{G}$ from the centre down, the tension $\overline{T}$ up and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface. |
| en | **Formula:** $T_2 + F_\text{buoyancy} - G = 0$ and $G = T_1$, so $F_\text{buoyancy} = T_1 - T_2$. In addition $F_\text{buoyancy} = \rho V g$, so $V = \dfrac{T_1 - T_2}{\rho g}$ | **Formula:** $T_2 + F_\text{b} - G = 0$ and $G = T_1$, so $F_\text{b} = T_1 - T_2$. In addition $F_\text{b} = \rho V g$, so $V = \dfrac{T_1 - T_2}{\rho g}$ |

### solutions.md fy4-17-L1-07

| kieli | NYT | UUSI |
|---|---|---|
| en | **Principle:** By Archimedes' principle the buoyant force is the weight of the displaced liquid, $F_\text{buoyancy} = \rho_\text{liquid} V_\text{disp} g$. It does not contain the weight or the substance of the object, and completely inside a liquid $V_\text{disp} = V$. | **Principle:** By Archimedes' principle the buoyant force is the weight of the displaced liquid, $F_\text{b} = \rho_\text{liquid} V_\text{disp} g$. It does not contain the weight or the substance of the object, and completely inside a liquid $V_\text{disp} = V$. |

### solutions.md fy4-17-L1-08

| kieli | NYT | UUSI |
|---|---|---|
| en | **Find:** the buoyant force $F_\text{buoyancy}$ in $\text{N}$ and the student's error | **Find:** the buoyant force $F_\text{b}$ in $\text{N}$ and the student's error |
| en | **Free-body diagram:** The body as a rectangle, positive direction up. The body is at rest, so the weight $\overline{G}$ and the buoyant force $\overline{F}_\text{buoyancy}$ are equally long. | **Free-body diagram:** The body as a rectangle, positive direction up. The body is at rest, so the weight $\overline{G}$ and the buoyant force $\overline{F}_\text{b}$ are equally long. |
| en | **Formula:** $F_\text{buoyancy} = \rho V_\text{disp} g$ and $V_\text{disp} = \dfrac{1}{2}V$, so $F_\text{buoyancy} = \dfrac{1}{2}\rho V g$ | **Formula:** $F_\text{b} = \rho V_\text{disp} g$ and $V_\text{disp} = \dfrac{1}{2}V$, so $F_\text{b} = \dfrac{1}{2}\rho V g$ |
| en | **Substitution:** $m_\text{disp} = 1000\,\text{kg/m}^3 \cdot 0.00100\,\text{m}^3 = 1.00\,\text{kg}$ and $F_\text{buoyancy} = 1.00\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 9.81\,\text{N}$ | **Substitution:** $m_\text{disp} = 1000\,\text{kg/m}^3 \cdot 0.00100\,\text{m}^3 = 1.00\,\text{kg}$ and $F_\text{b} = 1.00\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 9.81\,\text{N}$ |

### solutions.md fy4-17-L2-01

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The block as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. | **Free-body diagram:** The block as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. |
| en | **Formula:** $F_\text{buoyancy} - G = 0$, $\rho_\text{liquid} V_\text{disp} g = \rho_\text{body} V g$ and $V_\text{disp} = \dfrac{\rho_\text{body}}{\rho_\text{liquid}} V$ | **Formula:** $F_\text{b} - G = 0$, $\rho_\text{liquid} V_\text{disp} g = \rho_\text{body} V g$ and $V_\text{disp} = \dfrac{\rho_\text{body}}{\rho_\text{liquid}} V$ |

### solutions.md fy4-17-L2-02

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The ice floe as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. The mass of the ice floe is not given, so the arrows are equally long but not to scale. | **Free-body diagram:** The ice floe as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. The mass of the ice floe is not given, so the arrows are equally long but not to scale. |

### solutions.md fy4-17-L2-03

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The ship as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. | **Free-body diagram:** The ship as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. |
| en | **Formula:** $F_\text{buoyancy} - G = 0$, $\rho V_\text{disp} g = mg$ and $V_\text{disp} = \dfrac{m}{\rho}$ | **Formula:** $F_\text{b} - G = 0$, $\rho V_\text{disp} g = mg$ and $V_\text{disp} = \dfrac{m}{\rho}$ |

### solutions.md fy4-17-L2-04

| kieli | NYT | UUSI |
|---|---|---|
| en | **Principle:** The body is at rest, so $T + F_\text{buoyancy} = G$ and the buoyant force is the difference of the weight and the reading. Completely under water the buoyant force is $\rho_\text{liquid} V g$ and the weight $\rho_\text{body} V g$.<br>**Free-body diagram:** The body as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down, the tension $\overline{T}$ up and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface. | **Principle:** The body is at rest, so $T + F_\text{b} = G$ and the buoyant force is the difference of the weight and the reading. Completely under water the buoyant force is $\rho_\text{liquid} V g$ and the weight $\rho_\text{body} V g$.<br>**Free-body diagram:** The body as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down, the tension $\overline{T}$ up and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface. |
| en | **Formula:** $F_\text{buoyancy} = G - T$. The ratio of the weight to the buoyant force is $\dfrac{G}{F_\text{buoyancy}} = \dfrac{\rho_\text{body} V g}{\rho_\text{liquid} V g} = \dfrac{\rho_\text{body}}{\rho_\text{liquid}}$, so $\rho_\text{body} = \rho_\text{liquid} \dfrac{G}{G - T}$ | **Formula:** $F_\text{b} = G - T$. The ratio of the weight to the buoyant force is $\dfrac{G}{F_\text{b}} = \dfrac{\rho_\text{body} V g}{\rho_\text{liquid} V g} = \dfrac{\rho_\text{body}}{\rho_\text{liquid}}$, so $\rho_\text{body} = \rho_\text{liquid} \dfrac{G}{G - T}$ |

### solutions.md fy4-17-L2-05

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The barge as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. | **Free-body diagram:** The barge as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. |
| en | **Formula:** $F_\text{buoyancy} - G = 0$, $\rho V_\text{disp} g = mg$, $V_\text{disp} = Ah$ and $A = 6.00\,\text{m} \cdot 20.0\,\text{m}$, so $h = \dfrac{m}{\rho A}$ | **Formula:** $F_\text{b} - G = 0$, $\rho V_\text{disp} g = mg$, $V_\text{disp} = Ah$ and $A = 6.00\,\text{m} \cdot 20.0\,\text{m}$, so $h = \dfrac{m}{\rho A}$ |

### solutions.md fy4-17-L2-07

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The body as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. | **Free-body diagram:** The body as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. |
| en | **Formula:** $F_\text{buoyancy} - G = 0$, where $G = (m_0 + m_\text{He} + m)g$ and $m_\text{He} = \rho_\text{He} V$. The buoyant force is $\rho_\text{air} V g$, so $m = m_1 - m_0$, where $m_1 = (\rho_\text{air} - \rho_\text{He})V$ | **Formula:** $F_\text{b} - G = 0$, where $G = (m_0 + m_\text{He} + m)g$ and $m_\text{He} = \rho_\text{He} V$. The buoyant force is $\rho_\text{air} V g$, so $m = m_1 - m_0$, where $m_1 = (\rho_\text{air} - \rho_\text{He})V$ |

### solutions.md fy4-17-L3-01

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The iceberg as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. The mass of the iceberg is not given, so the arrows are equally long but not to scale. | **Free-body diagram:** The iceberg as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. The mass of the iceberg is not given, so the arrows are equally long but not to scale. |

### solutions.md fy4-17-L3-02

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The boat and the stone as one body, a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. The mass is not given, so the arrows are equally long but not to scale. | **Free-body diagram:** The boat and the stone as one body, a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. The mass is not given, so the arrows are equally long but not to scale. |

### solutions.md fy4-17-L3-03

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The raft and the load as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, equally long. | **Free-body diagram:** The raft and the load as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, equally long. |
| en | **Formula:** The volume of the logs together is $V = NV_1$. $F_\text{buoyancy} - G = 0$ gives $\rho_\text{water} V g = (\rho_\text{pine} V + m)g$, so $m = (\rho_\text{water} - \rho_\text{pine})V$ | **Formula:** The volume of the logs together is $V = NV_1$. $F_\text{b} - G = 0$ gives $\rho_\text{water} V g = (\rho_\text{pine} V + m)g$, so $m = (\rho_\text{water} - \rho_\text{pine})V$ |

### solutions.md fy4-17-L3-05

| kieli | NYT | UUSI |
|---|---|---|
| en | **Free-body diagram:** The ball as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, longer than the weight. | **Free-body diagram:** The ball as a rectangle, positive direction up. The weight $\overline{G}$ from the centre down and the buoyant force $\overline{F}_\text{b}$ pointing up and ending at the bottom surface, longer than the weight. |
| en | **Formula:** $F_\text{buoyancy} - G = ma$, $\rho_\text{water} V g - \rho_\text{ball} V g = \rho_\text{ball} V a$ and $a = g\left(\dfrac{\rho_\text{water}}{\rho_\text{ball}} - 1\right)$ | **Formula:** $F_\text{b} - G = ma$, $\rho_\text{water} V g - \rho_\text{ball} V g = \rho_\text{ball} V a$ and $a = g\left(\dfrac{\rho_\text{water}}{\rho_\text{ball}} - 1\right)$ |


## FY4/fy4-17/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | fy4-17: draft (science=stale, pedagogy=stale, visual=stale); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy4-17: reviewed (science=PASS, pedagogy=PASS, visual=PASS); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY4/fy4-3

### inquiry.json activities[siirto].solution

| kieli | NYT | UUSI |
|---|---|---|
| fi | F_i 420 vasen<br>F_r 260 vasen | F_i 420 vasen työntö<br>F_r 260 vasen kitka |
| en | F_i 420 vasen<br>F_r 260 vasen | F_i 420 vasen työntö<br>F_r 260 vasen kitka |
| fi-easy | F_i 420 vasen<br>F_r 260 vasen | F_i 420 vasen työntö<br>F_r 260 vasen kitka |

### kalvot_figures.json v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | d |


## FY4/fy4-3/exercises

### solutions.md fy4-3-L1-04

| kieli | NYT | UUSI |
|---|---|---|
| fi | F_i 380 vasen<br>F_r 240 vasen | F_i 380 vasen työntö<br>F_r 240 vasen kitka |
| en | F_i 380 vasen<br>F_r 240 vasen | F_i 380 vasen työntö<br>F_r 240 vasen kitka |
| fi-easy | F_i 380 vasen<br>F_r 240 vasen | F_i 380 vasen työntö<br>F_r 240 vasen kitka |

### solutions.md fy4-3-L2-02

| kieli | NYT | UUSI |
|---|---|---|
| fi | F_VU 65 oikea<br>F_v 65 vasen | F_VU 65 oikea työntö<br>F_v 65 vasen työntö |
| en | F_VU 65 oikea<br>F_v 65 vasen | F_VU 65 oikea työntö<br>F_v 65 vasen työntö |
| fi-easy | F_VU 65 oikea<br>F_v 65 vasen | F_VU 65 oikea työntö<br>F_v 65 vasen työntö |

### solutions.md fy4-3-L3-01

| kieli | NYT | UUSI |
|---|---|---|
| fi | F_v 270 ylös | F_v 270 ylös työntö @ala |
| en | F_v 270 ylös | F_v 270 ylös työntö @ala |
| fi-easy | F_v 270 ylös | F_v 270 ylös työntö @ala |


## FY4/fy4-3/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | fy4-3: draft (science=stale, pedagogy=stale, visual=stale); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy4-3: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY4/fy4-5

### figures.json F_v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | F_d |

### figures.json v

| kieli | NYT | UUSI |
|---|---|---|
| en | — | d |


## FY4/fy4-5/exercises/review

### carry.tsv

| kieli | NYT | UUSI |
|---|---|---|
| en | — | 2026-12-26	science	13e35375a1b0dd0a	bff3fe6a3f1094c5	-	translation-of-passed<br>2026-12-26	pedagogy	a8a7ac9fa95959a9	bff3fe6a3f1094c5	0dd05dc7eac3	figure-words-added,teacher-figure<br>2026-12-26	visual	a8a7ac9fa95959a9	bff3fe6a3f1094c5	0dd05dc7eac3	figure-words-added,teacher-figure |


## FY4/fy4-8/exercises

### exercises.json level1[fy4-8-L1-10].choices[2].feedback

| kieli | NYT | UUSI |
|---|---|---|
| fi | Tämä syntyy, jos neliöjuuri unohtuu: $gh = 9{,}81 \cdot 5{,}0 \approx 49\,\text{m/s}$. Se olisi noin $180\,\text{km/h}$. Energiayhtälöstä saadaan $v^2 = 2gh$, ja nopeus on sen neliöjuuri. | Tämä syntyy, jos neliöjuuri unohtuu: $2gh = 2 \cdot 9{,}81 \cdot 5{,}0 \approx 98$. Nopeutena $98\,\text{m/s}$ olisi noin $350\,\text{km/h}$. Energiayhtälöstä saadaan $v^2 = 2gh$, ja nopeus on sen neliöjuuri. |
| en | This comes from forgetting the square root: $gh = 9.81 \cdot 5.0 \approx 49\,\text{m/s}$. That would be about $180\,\text{km/h}$. The energy equation gives $v^2 = 2gh$, and the speed is its square root. | This comes from forgetting the square root: $2gh = 2 \cdot 9.81 \cdot 5.0 \approx 98$. As a speed, $98\,\text{m/s}$ would be about $350\,\text{km/h}$. The energy equation gives $v^2 = 2gh$, and the speed is its square root. |
| fi-easy | Tämä syntyy, jos neliöjuuri unohtuu: $gh = 9{,}81 \cdot 5{,}0 \approx 49\,\text{m/s}$. Se olisi noin $180\,\text{km/h}$. Energiayhtälöstä saadaan $v^2 = 2gh$, ja nopeus on sen neliöjuuri. | Tämä syntyy, jos neliöjuuri unohtuu: $2gh = 2 \cdot 9{,}81 \cdot 5{,}0 \approx 98$. Nopeutena $98\,\text{m/s}$ olisi noin $350\,\text{km/h}$. Energiayhtälöstä saadaan $v^2 = 2gh$, ja nopeus on sen neliöjuuri. |

### exercises.json level1[fy4-8-L1-10].choices[3].feedback

| kieli | NYT | UUSI |
|---|---|---|
| fi | Tässä on kaksi virhettä: korkeus on sijoitettu senttimetreinä, $h = 500$, ja neliöjuuri on unohtunut, $gh = 9{,}81 \cdot 500 \approx 4{,}9\cdot10^{3}$. Yksiköt on muunnettava ennen laskua, ja nopeus on $v = \sqrt{2gh}$. | Tässä on kaksi virhettä: korkeus on sijoitettu senttimetreinä, $h = 500$, ja neliöjuuri on unohtunut, $2gh = 2 \cdot 9{,}81 \cdot 500 \approx 9{,}8\cdot10^{3}$. Yksiköt on muunnettava ennen laskua, ja nopeus on $v = \sqrt{2gh}$. |
| en | There are two mistakes here: the height is substituted in centimetres, $h = 500$, and the square root is forgotten, $gh = 9.81 \cdot 500 \approx 4.9\cdot10^{3}$. Units must be converted before calculating, and the speed is $v = \sqrt{2gh}$. | There are two mistakes here: the height is substituted in centimetres, $h = 500$, and the square root is forgotten, $2gh = 2 \cdot 9.81 \cdot 500 \approx 9.8\cdot10^{3}$. Units must be converted before calculating, and the speed is $v = \sqrt{2gh}$. |
| fi-easy | Tässä on kaksi virhettä. Korkeus on sijoitettu senttimetreinä, $h = 500$. Lisäksi neliöjuuri on unohtunut: $gh = 9{,}81 \cdot 500 \approx 4{,}9\cdot10^{3}$. Yksiköt on muunnettava ennen laskua, ja nopeus on $v = \sqrt{2gh}$. | Tässä on kaksi virhettä. Korkeus on sijoitettu senttimetreinä, $h = 500$. Lisäksi neliöjuuri on unohtunut: $2gh = 2 \cdot 9{,}81 \cdot 500 \approx 9{,}8\cdot10^{3}$. Yksiköt on muunnettava ennen laskua, ja nopeus on $v = \sqrt{2gh}$. |

### solutions.md fy4-8-L1-08

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Mallivastaus:** Oppilas on kertonut kitkavoiman lankun päiden korkeuserolla, vaikka kitkan työhön tarvitaan laatikon kulkema matka pitkin lankkua. Kitkavoima toimii koko lankun pituudella, joten oikea työ on $W = -8{,}0\,\text{N} \cdot 5{,}0\,\text{m} = -40\,\text{J}$. Etumerkki $-$ oli oikein, koska kitka vastustaa liikettä; vain matka oli väärä. Oppilaan tulos $-12\,\text{J}$ on liian pieni. | **Mallivastaus:** Oppilas on kertonut kitkavoiman lankun päiden korkeuserolla, vaikka kitkan työhön tarvitaan laatikon kulkema matka pitkin lankkua. Kitkavoima toimii koko lankun pituudella, joten oikea työ on $W = -8{,}0\,\text{N} \cdot 5{,}0\,\text{m} = -40\,\text{J}$. Etumerkki $-$ oli oikein, koska kitka vastustaa liikettä; vain matka oli väärä. Oppilaan tulos $-12\,\text{J}$ on itseisarvoltaan liian pieni. |
| en | The frictional force acts along the whole length of the plank, so the correct work is $W = -8.0\,\text{N} \cdot 5.0\,\text{m} = -40\,\text{J}$. The sign $-$ was correct, because friction opposes the motion; only the distance was wrong. The student's result $-12\,\text{J}$ is too small. | The frictional force acts along the whole length of the plank, so the correct work is $W = -8.0\,\text{N} \cdot 5.0\,\text{m} = -40\,\text{J}$. The sign $-$ was correct, because friction opposes the motion; only the distance was wrong. The student's result $-12\,\text{J}$ is too small in absolute value. |
| fi-easy | **Mallivastaus:** Oppilas on kertonut kitkavoiman lankun päiden korkeuserolla. Kitkan työhön tarvitaan kuitenkin matka, jonka laatikko kulkee pitkin lankkua. Kitkavoima toimii koko lankun pituudella, joten oikea työ on $W = -8{,}0\,\text{N} \cdot 5{,}0\,\text{m} = -40\,\text{J}$. Etumerkki $-$ oli oikein, koska kitka vastustaa liikettä. Vain matka oli väärä. Oppilaan tulos $-12\,\text{J}$ on liian pieni. | **Mallivastaus:** Oppilas on kertonut kitkavoiman lankun päiden korkeuserolla. Kitkan työhön tarvitaan kuitenkin matka, jonka laatikko kulkee pitkin lankkua. Kitkavoima toimii koko lankun pituudella, joten oikea työ on $W = -8{,}0\,\text{N} \cdot 5{,}0\,\text{m} = -40\,\text{J}$. Etumerkki $-$ oli oikein, koska kitka vastustaa liikettä. Vain matka oli väärä. Oppilaan tulos $-12\,\text{J}$ on itseisarvoltaan liian pieni. |


## FY4/fy4-8/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | fy4-8: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=stale, pedagogy=stale, visual=PASS) | fy4-8: draft (science=stale, pedagogy=stale, visual=stale); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY4/fy4-9/exercises

### exercises.json level3[fy4-9-L3-05].answer

| kieli | NYT | UUSI |
|---|---|---|
| fi | 447.34 | 270.76 |
| en | 447.34 | 270.76 |
| fi-easy | 447.34 | 270.76 |

### exercises.json level3[fy4-9-L3-05].data.rows[2][1]

| kieli | NYT | UUSI |
|---|---|---|
| fi | 0.512 | 0.520 |
| en | 0.512 | 0.520 |
| fi-easy | 0.512 | 0.520 |

### exercises.json level3[fy4-9-L3-05].data.rows[3][1]

| kieli | NYT | UUSI |
|---|---|---|
| fi | 0.912 | 0.920 |
| en | 0.912 | 0.920 |
| fi-easy | 0.912 | 0.920 |

### solutions.md fy4-9-L3-05

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Annettu:** pallon massa $m = 0{,}60\,\text{kg}$, $g = 9{,}81\,\text{m/s}^2$; ajat taulukosta (esimerkkiaineisto): irrotus $0{,}000\,\text{s}$, osuma lattiaan $0{,}500\,\text{s}$, lähtö lattiasta $0{,}512\,\text{s}$, ylin kohta $0{,}912\,\text{s}$; ilmanvastus jätetään huomiotta | **Annettu:** pallon massa $m = 0{,}60\,\text{kg}$, $g = 9{,}81\,\text{m/s}^2$; ajat taulukosta (esimerkkiaineisto): irrotus $0{,}000\,\text{s}$, osuma lattiaan $0{,}500\,\text{s}$, lähtö lattiasta $0{,}520\,\text{s}$, ylin kohta $0{,}920\,\text{s}$; ilmanvastus jätetään huomiotta |
| fi | **Muunnokset:** Putoamisaika on $0{,}500\,\text{s}$, kosketusaika $\Delta t = 0{,}512\,\text{s} - 0{,}500\,\text{s} = 0{,}012\,\text{s}$ ja nousuaika $0{,}912\,\text{s} - 0{,}512\,\text{s} = 0{,}400\,\text{s}$.<br>**Sijoitus:** a) $v_1 = -9{,}81\,\text{m/s}^2 \cdot 0{,}500\,\text{s} = -4{,}905\,\text{m/s}$ ja $v_2 = 9{,}81\,\text{m/s}^2 \cdot 0{,}400\,\text{s} = 3{,}924\,\text{m/s}$. b) Liikemäärän muutos on $$\begin{aligned} &m(v_2 - v_1) \\ &= 0{,}60\,\text{kg} \\ &\cdot (3{,}924 + 4{,}905)\,\text{m/s} \\ &= 5{,}297\,\text{kg}\cdot\text{m/s} \end{aligned}$$, ja paino on $mg = 0{,}60\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 = 5{,}886\,\text{N}$. Siis $N_\text{ka} = 5{,}886\,\text{N} + \dfrac{5{,}297\,\text{N}\cdot\text{s}}{0{,}012\,\text{s}} = 5{,}886\,\text{N} + 441{,}5\,\text{N} = 447{,}3\,\text{N}$. c) Lattialle jäävälle pallolle $v_2 = 0$, joten $$\begin{aligned} &N_\text{ka} = 5{,}886\,\text{N} \\ &+ \dfrac{0{,}60\,\text{kg} \cdot 4{,}905\,\text{m/s}}{0{,}012\,\text{s}} \\ &= 5{,}886\,\text{N} + 245{,}3\,\text{N} \\ &= 251{,}1\,\text{N} \end{aligned}$$.<br>**Vastaus:** b) $4{,}5 \cdot 10^2\,\text{N}$, kaksi merkitsevää numeroa kuten massassa $0{,}60\,\text{kg}$ ja kosketusajassa $0{,}012\,\text{s}$. Nopeudet ovat a-kohdassa $-4{,}9\,\text{m/s}$ ja $+3{,}9\,\text{m/s}$, ja c-kohdan lattialle jäävälle pallolle voima on $2{,}5 \cdot 10^2\,\text{N}$.<br>**Järkevyys:** Paino $5{,}9\,\text{N}$ on vain noin $1{,}3\,\%$ lattian voimasta. Pallo putosi noin $1{,}2\,\text{m}$ ja nousi noin $0{,}78\,\text{m}$, mikä sopii koripallolle. Selitys c): lattialle jäävän pallon liikemäärän muutos on $2{,}9\,\text{kg}\cdot\text{m/s}$, mutta kimpoavan pallon liikemäärä muuttuu lisäksi ylöspäin arvoon $+2{,}4\,\text{kg}\cdot\text{m/s}$, joten sen muutos $5{,}3\,\text{kg}\cdot\text{m/s}$ on suurempi ja samassa ajassa tarvitaan suurempi voima. | **Muunnokset:** Putoamisaika on $0{,}500\,\text{s}$, kosketusaika $\Delta t = 0{,}520\,\text{s} - 0{,}500\,\text{s} = 0{,}020\,\text{s}$ ja nousuaika $0{,}920\,\text{s} - 0{,}520\,\text{s} = 0{,}400\,\text{s}$.<br>**Sijoitus:** a) $v_1 = -9{,}81\,\text{m/s}^2 \cdot 0{,}500\,\text{s} = -4{,}905\,\text{m/s}$ ja $v_2 = 9{,}81\,\text{m/s}^2 \cdot 0{,}400\,\text{s} = 3{,}924\,\text{m/s}$. b) Liikemäärän muutos on $$\begin{aligned} &m(v_2 - v_1) \\ &= 0{,}60\,\text{kg} \\ &\cdot (3{,}924 + 4{,}905)\,\text{m/s} \\ &= 5{,}297\,\text{kg}\cdot\text{m/s} \end{aligned}$$, ja paino on $mg = 0{,}60\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 = 5{,}886\,\text{N}$. Siis $N_\text{ka} = 5{,}886\,\text{N} + \dfrac{5{,}297\,\text{N}\cdot\text{s}}{0{,}020\,\text{s}} = 5{,}886\,\text{N} + 264{,}9\,\text{N} = 270{,}8\,\text{N}$. c) Lattialle jäävälle pallolle $v_2 = 0$, joten $$\begin{aligned} &N_\text{ka} = 5{,}886\,\text{N} \\ &+ \dfrac{0{,}60\,\text{kg} \cdot 4{,}905\,\text{m/s}}{0{,}020\,\text{s}} \\ &= 5{,}886\,\text{N} + 147{,}2\,\text{N} \\ &= 153{,}0\,\text{N} \end{aligned}$$.<br>**Vastaus:** b) $2{,}7 \cdot 10^2\,\text{N}$, kaksi merkitsevää numeroa kuten massassa $0{,}60\,\text{kg}$ ja kosketusajassa $0{,}020\,\text{s}$. Nopeudet ovat a-kohdassa $-4{,}9\,\text{m/s}$ ja $+3{,}9\,\text{m/s}$, ja c-kohdan lattialle jäävälle pallolle voima on $1{,}5 \cdot 10^2\,\text{N}$.<br>**Järkevyys:** Paino $5{,}9\,\text{N}$ on vain noin $2{,}2\,\%$ lattian voimasta. Pallo putosi noin $1{,}2\,\text{m}$ ja nousi noin $0{,}78\,\text{m}$, mikä sopii koripallolle. Selitys c): lattialle jäävän pallon liikemäärän muutos on $2{,}9\,\text{kg}\cdot\text{m/s}$, mutta kimpoavan pallon liikemäärä muuttuu lisäksi ylöspäin arvoon $+2{,}4\,\text{kg}\cdot\text{m/s}$, joten sen muutos $5{,}3\,\text{kg}\cdot\text{m/s}$ on suurempi ja samassa ajassa tarvitaan suurempi voima. |
| en | **Given:** mass of the ball $m = 0.60\,\text{kg}$, $g = 9.81\,\text{m/s}^2$; times from the table (example data): release $0.000\,\text{s}$, hits the floor $0.500\,\text{s}$, leaves the floor $0.512\,\text{s}$, highest point $0.912\,\text{s}$; air resistance is neglected | **Given:** mass of the ball $m = 0.60\,\text{kg}$, $g = 9.81\,\text{m/s}^2$; times from the table (example data): release $0.000\,\text{s}$, hits the floor $0.500\,\text{s}$, leaves the floor $0.520\,\text{s}$, highest point $0.920\,\text{s}$; air resistance is neglected |
| en | **Conversions:** The falling time is $0.500\,\text{s}$, the contact time $\Delta t = 0.512\,\text{s} - 0.500\,\text{s} = 0.012\,\text{s}$ and the rising time $0.912\,\text{s} - 0.512\,\text{s} = 0.400\,\text{s}$.<br>**Substitution:** a) $v_1 = -9.81\,\text{m/s}^2 \cdot 0.500\,\text{s} = -4.905\,\text{m/s}$ and $v_2 = 9.81\,\text{m/s}^2 \cdot 0.400\,\text{s} = 3.924\,\text{m/s}$. b) The change in momentum is $$\begin{aligned} &m(v_2 - v_1) \\ &= 0.60\,\text{kg} \\ &\cdot (3.924 + 4.905)\,\text{m/s} \\ &= 5.297\,\text{kg}\cdot\text{m/s} \end{aligned}$$, and the weight is $mg = 0.60\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 5.886\,\text{N}$. So $N_\text{avg} = 5.886\,\text{N} + \dfrac{5.297\,\text{N}\cdot\text{s}}{0.012\,\text{s}} = 5.886\,\text{N} + 441.5\,\text{N} = 447.3\,\text{N}$. c) For the ball that stays on the floor $v_2 = 0$, so $$\begin{aligned} &N_\text{avg} = 5.886\,\text{N} \\ &+ \dfrac{0.60\,\text{kg} \cdot 4.905\,\text{m/s}}{0.012\,\text{s}} \\ &= 5.886\,\text{N} + 245.3\,\text{N} \\ &= 251.1\,\text{N} \end{aligned}$$.<br>**Answer:** b) $4.5 \cdot 10^2\,\text{N}$, two significant figures like the mass $0.60\,\text{kg}$ and the contact time $0.012\,\text{s}$. The velocities in part a are $-4.9\,\text{m/s}$ and $+3.9\,\text{m/s}$, and for the ball of part c, which stays on the floor, the force is $2.5 \cdot 10^2\,\text{N}$.<br>**Reasonableness:** The weight $5.9\,\text{N}$ is only about $1.3\,\%$ of the force of the floor. The ball fell about $1.2\,\text{m}$ and rose about $0.78\,\text{m}$, which fits a basketball. | **Conversions:** The falling time is $0.500\,\text{s}$, the contact time $\Delta t = 0.520\,\text{s} - 0.500\,\text{s} = 0.020\,\text{s}$ and the rising time $0.920\,\text{s} - 0.520\,\text{s} = 0.400\,\text{s}$.<br>**Substitution:** a) $v_1 = -9.81\,\text{m/s}^2 \cdot 0.500\,\text{s} = -4.905\,\text{m/s}$ and $v_2 = 9.81\,\text{m/s}^2 \cdot 0.400\,\text{s} = 3.924\,\text{m/s}$. b) The change in momentum is $$\begin{aligned} &m(v_2 - v_1) \\ &= 0.60\,\text{kg} \\ &\cdot (3.924 + 4.905)\,\text{m/s} \\ &= 5.297\,\text{kg}\cdot\text{m/s} \end{aligned}$$, and the weight is $mg = 0.60\,\text{kg} \cdot 9.81\,\text{m/s}^2 = 5.886\,\text{N}$. So $N_\text{avg} = 5.886\,\text{N} + \dfrac{5.297\,\text{N}\cdot\text{s}}{0.020\,\text{s}} = 5.886\,\text{N} + 264.9\,\text{N} = 270.8\,\text{N}$. c) For the ball that stays on the floor $v_2 = 0$, so $$\begin{aligned} &N_\text{avg} = 5.886\,\text{N} \\ &+ \dfrac{0.60\,\text{kg} \cdot 4.905\,\text{m/s}}{0.020\,\text{s}} \\ &= 5.886\,\text{N} + 147.2\,\text{N} \\ &= 153.0\,\text{N} \end{aligned}$$.<br>**Answer:** b) $2.7 \cdot 10^2\,\text{N}$, two significant figures like the mass $0.60\,\text{kg}$ and the contact time $0.020\,\text{s}$. The velocities in part a are $-4.9\,\text{m/s}$ and $+3.9\,\text{m/s}$, and for the ball of part c, which stays on the floor, the force is $1.5 \cdot 10^2\,\text{N}$.<br>**Reasonableness:** The weight $5.9\,\text{N}$ is only about $2.2\,\%$ of the force of the floor. The ball fell about $1.2\,\text{m}$ and rose about $0.78\,\text{m}$, which fits a basketball. |
| fi-easy | **Annettu:** pallon massa $m = 0{,}60\,\text{kg}$, $g = 9{,}81\,\text{m/s}^2$. Ajat taulukosta (esimerkkiaineisto): irrotus $0{,}000\,\text{s}$, osuma lattiaan $0{,}500\,\text{s}$, lähtö lattiasta $0{,}512\,\text{s}$, ylin kohta $0{,}912\,\text{s}$. Ilmanvastus jätetään huomiotta | **Annettu:** pallon massa $m = 0{,}60\,\text{kg}$, $g = 9{,}81\,\text{m/s}^2$. Ajat taulukosta (esimerkkiaineisto): irrotus $0{,}000\,\text{s}$, osuma lattiaan $0{,}500\,\text{s}$, lähtö lattiasta $0{,}520\,\text{s}$, ylin kohta $0{,}920\,\text{s}$. Ilmanvastus jätetään huomiotta |
| fi-easy | **Muunnokset:** Putoamisaika on $0{,}500\,\text{s}$, kosketusaika $\Delta t = 0{,}512\,\text{s} - 0{,}500\,\text{s} = 0{,}012\,\text{s}$ ja nousuaika $0{,}912\,\text{s} - 0{,}512\,\text{s} = 0{,}400\,\text{s}$.<br>**Sijoitus:** a) $v_1 = -9{,}81\,\text{m/s}^2 \cdot 0{,}500\,\text{s} = -4{,}905\,\text{m/s}$ ja $v_2 = 9{,}81\,\text{m/s}^2 \cdot 0{,}400\,\text{s} = 3{,}924\,\text{m/s}$. b) Liikemäärän muutos on $$\begin{aligned} &m(v_2 - v_1) \\ &= 0{,}60\,\text{kg} \\ &\cdot (3{,}924 + 4{,}905)\,\text{m/s} \\ &= 5{,}297\,\text{kg}\cdot\text{m/s} \end{aligned}$$, ja paino on $mg = 0{,}60\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 = 5{,}886\,\text{N}$. Siis $N_\text{ka} = 5{,}886\,\text{N} + \dfrac{5{,}297\,\text{N}\cdot\text{s}}{0{,}012\,\text{s}} = 5{,}886\,\text{N} + 441{,}5\,\text{N} = 447{,}3\,\text{N}$. c) Lattialle jäävälle pallolle $v_2 = 0$, joten $$\begin{aligned} &N_\text{ka} = 5{,}886\,\text{N} \\ &+ \dfrac{0{,}60\,\text{kg} \cdot 4{,}905\,\text{m/s}}{0{,}012\,\text{s}} \\ &= 5{,}886\,\text{N} + 245{,}3\,\text{N} \\ &= 251{,}1\,\text{N} \end{aligned}$$.<br>**Vastaus:** b) $4{,}5 \cdot 10^2\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, kuten massassa $0{,}60\,\text{kg}$ ja kosketusajassa $0{,}012\,\text{s}$. Nopeudet ovat a-kohdassa $-4{,}9\,\text{m/s}$ ja $+3{,}9\,\text{m/s}$. C-kohdan lattialle jäävälle pallolle voima on $2{,}5 \cdot 10^2\,\text{N}$.<br>**Järkevyys:** Paino $5{,}9\,\text{N}$ on vain noin $1{,}3\,\%$ lattian voimasta. Pallo putosi noin $1{,}2\,\text{m}$ ja nousi noin $0{,}78\,\text{m}$, mikä sopii koripallolle. Selitys c): lattialle jäävän pallon liikemäärän muutos on $2{,}9\,\text{kg}\cdot\text{m/s}$. Kimpoavan pallon liikemäärä muuttuu lisäksi ylöspäin arvoon $+2{,}4\,\text{kg}\cdot\text{m/s}$. Sen muutos $5{,}3\,\text{kg}\cdot\text{m/s}$ on siis suurempi, ja samassa ajassa tarvitaan suurempi voima. | **Muunnokset:** Putoamisaika on $0{,}500\,\text{s}$, kosketusaika $\Delta t = 0{,}520\,\text{s} - 0{,}500\,\text{s} = 0{,}020\,\text{s}$ ja nousuaika $0{,}920\,\text{s} - 0{,}520\,\text{s} = 0{,}400\,\text{s}$.<br>**Sijoitus:** a) $v_1 = -9{,}81\,\text{m/s}^2 \cdot 0{,}500\,\text{s} = -4{,}905\,\text{m/s}$ ja $v_2 = 9{,}81\,\text{m/s}^2 \cdot 0{,}400\,\text{s} = 3{,}924\,\text{m/s}$. b) Liikemäärän muutos on $$\begin{aligned} &m(v_2 - v_1) \\ &= 0{,}60\,\text{kg} \\ &\cdot (3{,}924 + 4{,}905)\,\text{m/s} \\ &= 5{,}297\,\text{kg}\cdot\text{m/s} \end{aligned}$$, ja paino on $mg = 0{,}60\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 = 5{,}886\,\text{N}$. Siis $N_\text{ka} = 5{,}886\,\text{N} + \dfrac{5{,}297\,\text{N}\cdot\text{s}}{0{,}020\,\text{s}} = 5{,}886\,\text{N} + 264{,}9\,\text{N} = 270{,}8\,\text{N}$. c) Lattialle jäävälle pallolle $v_2 = 0$, joten $$\begin{aligned} &N_\text{ka} = 5{,}886\,\text{N} \\ &+ \dfrac{0{,}60\,\text{kg} \cdot 4{,}905\,\text{m/s}}{0{,}020\,\text{s}} \\ &= 5{,}886\,\text{N} + 147{,}2\,\text{N} \\ &= 153{,}0\,\text{N} \end{aligned}$$.<br>**Vastaus:** b) $2{,}7 \cdot 10^2\,\text{N}$. Vastauksessa on kaksi merkitsevää numeroa, kuten massassa $0{,}60\,\text{kg}$ ja kosketusajassa $0{,}020\,\text{s}$. Nopeudet ovat a-kohdassa $-4{,}9\,\text{m/s}$ ja $+3{,}9\,\text{m/s}$. C-kohdan lattialle jäävälle pallolle voima on $1{,}5 \cdot 10^2\,\text{N}$.<br>**Järkevyys:** Paino $5{,}9\,\text{N}$ on vain noin $2{,}2\,\%$ lattian voimasta. Pallo putosi noin $1{,}2\,\text{m}$ ja nousi noin $0{,}78\,\text{m}$, mikä sopii koripallolle. Selitys c): lattialle jäävän pallon liikemäärän muutos on $2{,}9\,\text{kg}\cdot\text{m/s}$. Kimpoavan pallon liikemäärä muuttuu lisäksi ylöspäin arvoon $+2{,}4\,\text{kg}\cdot\text{m/s}$. Sen muutos $5{,}3\,\text{kg}\cdot\text{m/s}$ on siis suurempi, ja samassa ajassa tarvitaan suurempi voima. |


## FY4/fy4-9/review

### checks.txt

| kieli | NYT | UUSI |
|---|---|---|
| fi | fy4-9: draft (science=stale, pedagogy=stale, visual=stale); exercises: reviewed (science=PASS, pedagogy=PASS, visual=PASS) | fy4-9: reviewed (science=PASS, pedagogy=PASS, visual=PASS); exercises: draft (science=stale, pedagogy=stale, visual=stale) |


## FY4/koe

### solutions.md c)

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** Opiskelijan nopeus irtoamishetkellä on noin $2{,}5\,\text{m/s}$ ylöspäin. Kaksi merkitsevää numeroa riittää, koska pinta-ala on arvio ja impulssi on kahden lähes yhtä suuren luvun erotus. | **Vastaus:** Opiskelijan nopeus irtoamishetkellä on noin $2{,}5\,\text{m/s}$ ylöspäin. Kaksi merkitsevää numeroa riittää, koska pinta-ala on arvio ja impulssi on kahden suuren luvun erotus. |
| en | **Answer:** The speed of the student at the moment of leaving the plate is about $2.5\,\text{m/s}$ upwards. Two significant figures are enough, because the area is an estimate and the impulse is the difference of two almost equal numbers. | **Answer:** The speed of the student at the moment of leaving the plate is about $2.5\,\text{m/s}$ upwards. Two significant figures are enough, because the area is an estimate and the impulse is the difference of two large numbers. |
| fi-easy | **Vastaus:** Opiskelijan nopeus irtoamishetkellä on noin $2{,}5\,\text{m/s}$ ylöspäin. Kaksi merkitsevää numeroa riittää, koska pinta-ala on arvio ja impulssi on kahden lähes yhtä suuren luvun erotus. | **Vastaus:** Opiskelijan nopeus irtoamishetkellä on noin $2{,}5\,\text{m/s}$ ylöspäin. Kaksi merkitsevää numeroa riittää, koska pinta-ala on arvio ja impulssi on kahden suuren luvun erotus. |


## FY4/rutiinit

### fy4-r-kelluminen.json variantit.kelluminen-koko.ratkaisu[2]

| kieli | NYT | UUSI |
|---|---|---|
| en | **Formula.** $F_\text{buoyancy}=G$, that is $\rho_\text{water}V_\text{sub}g=\rho Vg$. Cancelling $g$ gives $V=\dfrac{\rho_\text{water}}{\rho}\,V_\text{sub}$. | **Formula.** $F_\text{b}=G$, that is $\rho_\text{water}V_\text{sub}g=\rho Vg$. Cancelling $g$ gives $V=\dfrac{\rho_\text{water}}{\rho}\,V_\text{sub}$. |

### fy4-r-kelluminen.json variantit.kelluminen-upos.ratkaisu[2]

| kieli | NYT | UUSI |
|---|---|---|
| en | **Formula.** $F_\text{buoyancy}=G$, that is $\rho_\text{water}V_\text{sub}g=\rho Vg$. Cancelling $g$ gives $V_\text{sub}=\dfrac{\rho}{\rho_\text{water}}\,V$. | **Formula.** $F_\text{b}=G$, that is $\rho_\text{water}V_\text{sub}g=\rho Vg$. Cancelling $g$ gives $V_\text{sub}=\dfrac{\rho}{\rho_\text{water}}\,V$. |


## FY4/sovella

### solutions.md Hyväksytään myös

| kieli | NYT | UUSI |
|---|---|---|
| en | - In part b the air resistance $\overline{F}_\text{v}$ may be drawn up the slope when it is named, but the problem does not require it. The tick *I drew every force …* in part b can still be earned. | - In part b the air resistance $\overline{F}_\text{d}$ may be drawn up the slope when it is named, but the problem does not require it. The tick *I drew every force …* in part b can still be earned. |


## Tehtäväkuvan vaihtoteksti (lessons/FY3/fy3-8/figures.py, `length_graph`)

| kieli | NYT | UUSI |
|---|---|---|
| fi | Mittauspisteet ovat suoralla. | Kuvaaja on suora. |
