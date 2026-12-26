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


## FY3/fy3-12/exercises

### exercises.json level1[fy3-12-L1-09].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Hirsimökin seinä on tehty männystä yhtenä hirsikerroksena. Seinän pinta-ala on $10\,\text{m}^2$ ja paksuus $d = 0{,}20\,\text{m}$. Seinän U-arvo saadaan kaavasta $U = \dfrac{\lambda}{d}$, jossa $\lambda$ on aineen lämmönjohtavuus. Mökissä on $20\,{}^\circ\text{C}$ ja ulkona $-10\,{}^\circ\text{C}$. | Hirsimökin seinä on tehty männystä yhtenä hirsikerroksena. Seinän pinta-ala on $10\,\text{m}^2$ ja paksuus $d = 0{,}20\,\text{m}$. Seinän U-arvoa arvioidaan kaavalla $U = \dfrac{\lambda}{d}$, jossa $\lambda$ on aineen lämmönjohtavuus. Kaava ei ota huomioon seinän pintojen lämmönvastusta, joten todellinen U-arvo on hieman pienempi. Mökissä on $20\,{}^\circ\text{C}$ ja ulkona $-10\,{}^\circ\text{C}$. |
| en | The wall of a log cabin is made of pine as a single layer of logs. The area of the wall is $10\,\text{m}^2$ and its thickness is $d = 0.20\,\text{m}$. The U-value of the wall is given by $U = \dfrac{\lambda}{d}$, where $\lambda$ is the thermal conductivity of the material. It is $20\,{}^\circ\text{C}$ in the cabin and $-10\,{}^\circ\text{C}$ outdoors. | The wall of a log cabin is made of pine as a single layer of logs. The area of the wall is $10\,\text{m}^2$ and its thickness is $d = 0.20\,\text{m}$. The U-value of the wall is estimated with $U = \dfrac{\lambda}{d}$, where $\lambda$ is the thermal conductivity of the material. The formula leaves out the thermal resistance at the wall's surfaces, so the real U-value is slightly smaller. It is $20\,{}^\circ\text{C}$ in the cabin and $-10\,{}^\circ\text{C}$ outdoors. |
| fi-easy | Hirsimökin seinä on tehty männystä. Seinä on yksi hirsikerros. Seinän pinta-ala on $10\,\text{m}^2$ ja paksuus $d = 0{,}20\,\text{m}$. Seinän U-arvo saadaan kaavasta $U = \dfrac{\lambda}{d}$. Siinä $\lambda$ on aineen lämmönjohtavuus. Se kertoo, kuinka hyvin aine johtaa lämpöä. Mökissä on $20\,{}^\circ\text{C}$ ja ulkona $-10\,{}^\circ\text{C}$. | Hirsimökin seinä on tehty männystä. Seinä on yksi hirsikerros. Seinän pinta-ala on $10\,\text{m}^2$ ja paksuus $d = 0{,}20\,\text{m}$. Seinän U-arvoa arvioidaan kaavalla $U = \dfrac{\lambda}{d}$. Kaava ei ota huomioon seinän pintojen lämmönvastusta. Todellinen U-arvo on siksi hieman pienempi. Siinä $\lambda$ on aineen lämmönjohtavuus. Se kertoo, kuinka hyvin aine johtaa lämpöä. Mökissä on $20\,{}^\circ\text{C}$ ja ulkona $-10\,{}^\circ\text{C}$. |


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


## FY3/fy3-3/exercises

### exercises.json level2[fy3-3-L2-08].tolerance

| kieli | NYT | UUSI |
|---|---|---|
| fi | 0.05 | 0.08 |
| en | 0.05 | 0.08 |
| fi-easy | 0.05 | 0.08 |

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
| fi | **Vastaus:** $\theta \approx 91\,{}^\circ\text{C}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea paineen noin yhden kilopascalin tarkkuudella. Luentavirheen takia $5\,\%$ sisällä oleva arvo $87$–$95\,{}^\circ\text{C}$ hyväksytään. | **Vastaus:** $\theta \approx 91\,{}^\circ\text{C}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea paineen noin kahden kilopascalin tarkkuudella. Luentavirheen takia $8\,\%$ sisällä oleva arvo $84$–$98\,{}^\circ\text{C}$ hyväksytään. |
| en | **Answer:** $\theta \approx 91\,{}^\circ\text{C}$, two significant figures, because the pressure can be read from the graph to about one kilopascal. Because of the reading error, a value within $5\,\%$, $87$ to $95\,{}^\circ\text{C}$, is accepted. | **Answer:** $\theta \approx 91\,{}^\circ\text{C}$, two significant figures, because the pressure can be read from the graph to about two kilopascals. Because of the reading error, a value within $8\,\%$, $84$ to $98\,{}^\circ\text{C}$, is accepted. |
| fi-easy | **Vastaus:** $\theta \approx 91\,{}^\circ\text{C}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea paineen noin yhden kilopascalin tarkkuudella. Luentavirheen takia $5\,\%$ sisällä oleva arvo $87$–$95\,{}^\circ\text{C}$ hyväksytään. | **Vastaus:** $\theta \approx 91\,{}^\circ\text{C}$. Vastauksessa on kaksi merkitsevää numeroa, koska kuvaajasta voi lukea paineen noin kahden kilopascalin tarkkuudella. Luentavirheen takia $8\,\%$ sisällä oleva arvo $84$–$98\,{}^\circ\text{C}$ hyväksytään. |

### solutions.md fy3-3-L3-04

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Kysytty:** otsamittarin keskiarvon ero viitemenetelmään, $\Delta\theta = \theta_\text{suu,ka} - \theta_\text{otsa,ka}$, kelvineinä (kohta b) | **Kysytty:** kuinka paljon pienempi otsamittarin keskiarvo on kuin viitemenetelmän keskiarvo, $\Delta\theta = \theta_\text{suu,ka} - \theta_\text{otsa,ka}$, kelvineinä (kohta b) |
| en | **Find:** the difference between the mean of the forehead thermometer and the reference method, $\Delta\theta = \theta_\text{mouth,avg} - \theta_\text{forehead,avg}$, in kelvins (part b) | **Find:** how much lower the mean of the forehead thermometer is than the mean of the reference method, $\Delta\theta = \theta_\text{mouth,avg} - \theta_\text{forehead,avg}$, in kelvins (part b) |
| fi-easy | **Kysytty:** otsamittarin keskiarvon ero viitemenetelmään, $\Delta\theta = \theta_\text{suu,ka} - \theta_\text{otsa,ka}$, kelvineinä (kohta b) | **Kysytty:** kuinka paljon pienempi otsamittarin keskiarvo on kuin viitemenetelmän keskiarvo, $\Delta\theta = \theta_\text{suu,ka} - \theta_\text{otsa,ka}$, kelvineinä (kohta b) |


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


## FY3/fy3-9/exercises

### solutions.md fy3-9-L3-02

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Järkevyys:** Kokonaispaine pienenee noin $14\,\%$ ($253/293 \approx 0{,}86$): $351\,\text{kPa} \cdot 0{,}86 \approx 303\,\text{kPa}$. Jos lukema sijoitettaisiin suoraan kaavaan, tulos olisi $250\,\text{kPa} \cdot 0{,}86 \approx 216\,\text{kPa}$, mikä on väärin, koska ylipaine ei ole verrannollinen lämpötilaan. Lukema laskee $250\,\text{kPa}$:sta $202\,\text{kPa}$:iin eli lähes viidenneksen, joten renkaat kannattaa tarkistaa pakkasella. | **Järkevyys:** Kokonaispaine pienenee noin $14\,\%$ ($253/293 \approx 0{,}864$): $351\,\text{kPa} \cdot 0{,}864 \approx 303\,\text{kPa}$. Jos lukema sijoitettaisiin suoraan kaavaan, tulos olisi $250\,\text{kPa} \cdot 0{,}864 \approx 216\,\text{kPa}$, mikä on väärin, koska ylipaine ei ole verrannollinen lämpötilaan. Lukema laskee $250\,\text{kPa}$:sta $202\,\text{kPa}$:iin eli lähes viidenneksen, joten renkaat kannattaa tarkistaa pakkasella. |
| en | **Reasonableness:** The total pressure decreases by about $14\,\%$ ($253/293 \approx 0.86$): $351\,\text{kPa} \cdot 0.86 \approx 303\,\text{kPa}$. If the reading were substituted directly into the formula, the result would be $250\,\text{kPa} \cdot 0.86 \approx 216\,\text{kPa}$, which is wrong, because the gauge pressure is not proportional to the temperature. | **Reasonableness:** The total pressure decreases by about $14\,\%$ ($253/293 \approx 0.864$): $351\,\text{kPa} \cdot 0.864 \approx 303\,\text{kPa}$. If the reading were substituted directly into the formula, the result would be $250\,\text{kPa} \cdot 0.864 \approx 216\,\text{kPa}$, which is wrong, because the gauge pressure is not proportional to the temperature. |
| fi-easy | **Järkevyys:** Kokonaispaine pienenee noin $14\,\%$ ($253/293 \approx 0{,}86$): $351\,\text{kPa} \cdot 0{,}86 \approx 303\,\text{kPa}$. Jos lukema sijoitettaisiin suoraan kaavaan, tulos olisi $250\,\text{kPa} \cdot 0{,}86 \approx 216\,\text{kPa}$. Se on väärin, koska ylipaine ei ole verrannollinen lämpötilaan. Lukema laskee $250\,\text{kPa}$:sta $202\,\text{kPa}$:iin eli lähes viidenneksen. Renkaat kannattaa siis tarkistaa pakkasella. | **Järkevyys:** Kokonaispaine pienenee noin $14\,\%$ ($253/293 \approx 0{,}864$): $351\,\text{kPa} \cdot 0{,}864 \approx 303\,\text{kPa}$. Jos lukema sijoitettaisiin suoraan kaavaan, tulos olisi $250\,\text{kPa} \cdot 0{,}864 \approx 216\,\text{kPa}$. Se on väärin, koska ylipaine ei ole verrannollinen lämpötilaan. Lukema laskee $250\,\text{kPa}$:sta $202\,\text{kPa}$:iin eli lähes viidenneksen. Renkaat kannattaa siis tarkistaa pakkasella. |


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


## FY4/fy4-14/exercises

### solutions.md fy4-14-L1-05

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Voimakuvio:** Pyöräilijä ja pyörä yhtenä suorakulmiona, positiivinen suunta eteenpäin. Paino $\overline{G}$ keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös, yhtä pitkinä. Tien kitkavoima $\overline{F}$ vetävän pyörän alapinnasta eteenpäin, ilmanvastus $\overline{F}_\text{v}$ ja vierimisvastus $\overline{F}_\text{r}$ taaksepäin. | **Voimakuvio:** Pyöräilijä ja pyörä yhtenä suorakulmiona, positiivinen suunta eteenpäin. Paino $\overline{G}$ keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös, yhtä pitkinä. Tien kitkavoima $\overline{F}$ vetävän pyörän alapinnasta eteenpäin, ilmanvastus $\overline{F}_\text{v}$ edestä taaksepäin etupintaan asti ja vierimisvastus $\overline{F}_\text{r}$ alapinnasta taaksepäin. |
| fi | F_v 18 vasen<br>F_r 6,0 vasen | F_v 18 vasen työntö @oikea<br>F_r 6,0 vasen kitka |
| en | The friction force of the road $\overline{F}$ from the bottom surface of the driving wheel forward, the air resistance $\overline{F}_\text{v}$ and the rolling resistance $\overline{F}_\text{r}$ backward. | The friction force of the road $\overline{F}$ from the bottom surface of the driving wheel forward, the air resistance $\overline{F}_\text{v}$ from the front backward, ending at the front surface, and the rolling resistance $\overline{F}_\text{r}$ from the bottom surface backward. |
| en | F_v 18 vasen<br>F_r 6,0 vasen | F_v 18 vasen työntö @oikea<br>F_r 6,0 vasen kitka |
| fi-easy | **Voimakuvio:** Pyöräilijä ja pyörä ovat yhtenä suorakulmiona, ja positiivinen suunta on eteenpäin. Paino $\overline{G}$ lähtee keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös. Nuolet ovat yhtä pitkät. Tien kitkavoima $\overline{F}$ lähtee vetävän pyörän alapinnasta eteenpäin. Ilmanvastus $\overline{F}_\text{v}$ ja vierimisvastus $\overline{F}_\text{r}$ osoittavat taaksepäin. | **Voimakuvio:** Pyöräilijä ja pyörä ovat yhtenä suorakulmiona, ja positiivinen suunta on eteenpäin. Paino $\overline{G}$ lähtee keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös. Nuolet ovat yhtä pitkät. Tien kitkavoima $\overline{F}$ lähtee vetävän pyörän alapinnasta eteenpäin. Ilmanvastus $\overline{F}_\text{v}$ tulee edestä ja päättyy etupintaan. Vierimisvastus $\overline{F}_\text{r}$ lähtee alapinnasta taaksepäin. |
| fi-easy | F_v 18 vasen<br>F_r 6,0 vasen | F_v 18 vasen työntö @oikea<br>F_r 6,0 vasen kitka |

### solutions.md fy4-14-L2-04

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Voimakuvio:** Auto suorakulmiona, positiivinen suunta liikkeen suuntaan. Paino $\overline{G}$ keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös, yhtä pitkinä. Ilmanvastus $\overline{F}_\text{v}$ ja vierimisvastus $\overline{F}_\text{r}$ taaksepäin. Eteenpäin vievää voimaa ei ole. | **Voimakuvio:** Auto suorakulmiona, positiivinen suunta liikkeen suuntaan. Paino $\overline{G}$ keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös, yhtä pitkinä. Ilmanvastus $\overline{F}_\text{v}$ edestä taaksepäin etupintaan asti ja vierimisvastus $\overline{F}_\text{r}$ alapinnasta taaksepäin. Eteenpäin vievää voimaa ei ole. |
| fi | F_v 450 vasen<br>F_r 180 vasen | F_v 450 vasen työntö @oikea<br>F_r 180 vasen kitka |
| en | **Free-body diagram:** The car as a rectangle, positive direction in the direction of motion. The weight $\overline{G}$ from the centre down and the normal force of the road $\overline{N}$ from the bottom surface up, equally long. The air resistance $\overline{F}_\text{v}$ and the rolling resistance $\overline{F}_\text{r}$ backward. There is no force forward. | **Free-body diagram:** The car as a rectangle, positive direction in the direction of motion. The weight $\overline{G}$ from the centre down and the normal force of the road $\overline{N}$ from the bottom surface up, equally long. The air resistance $\overline{F}_\text{v}$ from the front backward, ending at the front surface, and the rolling resistance $\overline{F}_\text{r}$ from the bottom surface backward. There is no force forward. |
| en | F_v 450 vasen<br>F_r 180 vasen | F_v 450 vasen työntö @oikea<br>F_r 180 vasen kitka |
| fi-easy | **Voimakuvio:** Auto on suorakulmio, ja positiivinen suunta on liikkeen suunta. Paino $\overline{G}$ lähtee keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös. Nuolet ovat yhtä pitkät. Ilmanvastus $\overline{F}_\text{v}$ ja vierimisvastus $\overline{F}_\text{r}$ osoittavat taaksepäin. Eteenpäin vievää voimaa ei ole. | **Voimakuvio:** Auto on suorakulmio, ja positiivinen suunta on liikkeen suunta. Paino $\overline{G}$ lähtee keskipisteestä alas ja tien tukivoima $\overline{N}$ alapinnasta ylös. Nuolet ovat yhtä pitkät. Ilmanvastus $\overline{F}_\text{v}$ tulee edestä ja päättyy etupintaan. Vierimisvastus $\overline{F}_\text{r}$ lähtee alapinnasta taaksepäin. Eteenpäin vievää voimaa ei ole. |
| fi-easy | F_v 450 vasen<br>F_r 180 vasen | F_v 450 vasen työntö @oikea<br>F_r 180 vasen kitka |


## FY4/fy4-15/exercises

### exercises.json level1[fy4-15-L1-09].tolerance

| kieli | NYT | UUSI |
|---|---|---|
| fi | 0.04 | 0.02 |
| en | 0.04 | 0.02 |
| fi-easy | 0.04 | 0.02 |


## FY4/fy4-17/exercises

### exercises.json level3[fy4-17-L3-03].text

| kieli | NYT | UUSI |
|---|---|---|
| fi | Lautta tehdään kahdeksasta männynrungosta. Kunkin rungon tilavuus on $0{,}150\,\text{m}^3$ ja tiheys $520\,\text{kg/m}^3$. Lautta kelluu makeassa vedessä. Piirrä lautan voimakuvio, kun lautta on juuri ja juuri kokonaan veden alla kuormattuna. Kuinka suuri massa lautalle voidaan lastata? Vastaa kilogrammoina. | Lautta tehdään kahdeksasta männynrungosta. Kunkin rungon tilavuus on $0{,}150\,\text{m}^3$ ja tiheys $520\,\text{kg/m}^3$. Lautta kelluu makeassa vedessä. Piirrä lautan ja kuorman voimakuvio yhtenä kappaleena, kun lautta on juuri ja juuri kokonaan veden alla. Kuinka suuri massa lautalle voidaan lastata? Vastaa kilogrammoina. |
| en | A raft is made of eight pine logs. The volume of each log is $0.150\,\text{m}^3$ and its density $520\,\text{kg/m}^3$. The raft floats in fresh water. Draw the free-body diagram of the raft when it is just barely completely under water with its load. How large a mass can be loaded onto the raft? Answer in kilograms. | A raft is made of eight pine logs. The volume of each log is $0.150\,\text{m}^3$ and its density $520\,\text{kg/m}^3$. The raft floats in fresh water. Draw the free-body diagram of the raft and the load as one body when the raft is just barely completely under water. How large a mass can be loaded onto the raft? Answer in kilograms. |
| fi-easy | Lautta tehdään kahdeksasta männynrungosta. Kunkin rungon tilavuus on $0{,}150\,\text{m}^3$ ja tiheys $520\,\text{kg/m}^3$. Lautta kelluu makeassa vedessä. Piirrä lautan voimakuvio sillä hetkellä, kun lautta on juuri ja juuri kokonaan veden alla kuormattuna. Kuinka suuri massa lautalle voidaan lastata? Vastaa kilogrammoina. | Lautta tehdään kahdeksasta männynrungosta. Kunkin rungon tilavuus on $0{,}150\,\text{m}^3$ ja tiheys $520\,\text{kg/m}^3$. Lautta kelluu makeassa vedessä. Lautalla on kuorma. Piirrä lautan ja kuorman voimakuvio yhtenä kappaleena sillä hetkellä, kun lautta on juuri ja juuri kokonaan veden alla. Kuinka suuri massa lautalle voidaan lastata? Vastaa kilogrammoina. |


## FY4/fy4-3

### inquiry.json activities[siirto].solution

| kieli | NYT | UUSI |
|---|---|---|
| fi | F_i 420 vasen<br>F_r 260 vasen | F_i 420 vasen työntö<br>F_r 260 vasen kitka |
| en | F_i 420 vasen<br>F_r 260 vasen | F_i 420 vasen työntö<br>F_r 260 vasen kitka |
| fi-easy | F_i 420 vasen<br>F_r 260 vasen | F_i 420 vasen työntö<br>F_r 260 vasen kitka |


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


## FY4/koe

### solutions.md c)

| kieli | NYT | UUSI |
|---|---|---|
| fi | **Vastaus:** Opiskelijan nopeus irtoamishetkellä on noin $2{,}5\,\text{m/s}$ ylöspäin. Kaksi merkitsevää numeroa riittää, koska pinta-ala on arvio ja impulssi on kahden lähes yhtä suuren luvun erotus. | **Vastaus:** Opiskelijan nopeus irtoamishetkellä on noin $2{,}5\,\text{m/s}$ ylöspäin. Kaksi merkitsevää numeroa riittää, koska pinta-ala on arvio ja impulssi on kahden suuren luvun erotus. |
| en | **Answer:** The speed of the student at the moment of leaving the plate is about $2.5\,\text{m/s}$ upwards. Two significant figures are enough, because the area is an estimate and the impulse is the difference of two almost equal numbers. | **Answer:** The speed of the student at the moment of leaving the plate is about $2.5\,\text{m/s}$ upwards. Two significant figures are enough, because the area is an estimate and the impulse is the difference of two large numbers. |
| fi-easy | **Vastaus:** Opiskelijan nopeus irtoamishetkellä on noin $2{,}5\,\text{m/s}$ ylöspäin. Kaksi merkitsevää numeroa riittää, koska pinta-ala on arvio ja impulssi on kahden lähes yhtä suuren luvun erotus. | **Vastaus:** Opiskelijan nopeus irtoamishetkellä on noin $2{,}5\,\text{m/s}$ ylöspäin. Kaksi merkitsevää numeroa riittää, koska pinta-ala on arvio ja impulssi on kahden suuren luvun erotus. |


## Tehtäväkuvan vaihtoteksti (lessons/FY3/fy3-8/figures.py, `length_graph`)

| kieli | NYT | UUSI |
|---|---|---|
| fi | Mittauspisteet ovat suoralla. | Kuvaaja on suora. |
