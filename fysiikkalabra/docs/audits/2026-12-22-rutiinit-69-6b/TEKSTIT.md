# 69.6b: FY9:n rutiinipohjien tekstit hyväksyttäväksi (PR #1419)

Tila: **odottaa opettajan hyväksyntää** (B-rivi mainissa puuttuu). Kymmenen pohjaa, suomenkieliset tekstit sanatarkasti lähdetiedostoista `content/fi/FY9/rutiinit/<id>.json`. Ainoa muutos: arvottavan luvun paikka `{{x}}` on merkitty ⟨x⟩ (⟨a⟩ = vastaus, ⟨sn⟩ = merkitsevien numeroiden määrä). Kaavat ovat LaTeXia; renderöity ulkoasu näkyy kaappauksissa. en- ja selkosuomitekstit ovat samoissa poluissa (`content/en/…`, `content/fi-easy/…`).

Kaappauksissa on kustakin pohjasta ensimmäinen variantti ratkaisu avattuna, leveyksillä 390 ja 1280 px.

## 1. Lämpömäärä ja lämpötilan muutos (`fy9-r-lampomaara`)

Kaappaukset: [390 px](fy9-r-lampomaara-390.png) · [1280 px](fy9-r-lampomaara-1280.png)

### Variantti `lampomaara-kj`

**Tilanne**

- `kupari`: Kuparikappaleen massa on $⟨m⟩\,\text{kg}$ ja sen lämpötila nousee $⟨dT⟩\,\text{K}$. Kuparin ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$.
- `alumiini`: Alumiinilevyn massa on $⟨m⟩\,\text{kg}$ ja sen lämpötila nousee $⟨dT⟩\,\text{K}$. Alumiinin ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$.
- `rauta`: Rautapadan massa on $⟨m⟩\,\text{kg}$ ja sen lämpötila nousee $⟨dT⟩\,\text{K}$. Raudan ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$.

**Kysymys:** Laske kappaleeseen siirtyvä lämpömäärä yksikössä $\text{kJ}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $c=⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$, $m=⟨m⟩\,\text{kg}$, $\Delta T=⟨dT⟩\,\text{K}$. Kysytty: lämpömäärä $Q$ yksikössä $\text{kJ}$.
2. **Periaate.** Kappaleeseen siirtyvä lämpömäärä on suoraan verrannollinen massaan ja lämpötilan muutokseen. Ominaislämpökapasiteetti $c$ kertoo, kuinka suuri lämpömäärä tarvitaan yhden kilogramman lämmittämiseen yhdellä kelvinillä.
3. **Kaava.** $Q=cm\Delta T$
4. **Muunnokset.** Ominaislämpökapasiteetti on yksikössä $\text{J}/(\text{kg}\cdot\text{K})$, joten tulos tulee jouleina. Vastaus kysytään kilojouleina: $1\,\text{kJ}=1000\,\text{J}$. Lämpötilan muutos $\Delta T$ on sama kelvineinä ja celsiusasteina.
5. **Sijoitus.** $Q=⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}\cdot⟨m⟩\,\text{kg}\cdot⟨dT⟩\,\text{K}=⟨c⟩\cdot⟨m⟩\cdot⟨dT⟩\,\text{J}=\dfrac{ ⟨c⟩\cdot⟨m⟩\cdot⟨dT⟩ }{1000}\,\text{kJ}$
6. **Vastaus.** $Q=⟨a⟩\,\text{kJ}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: yhden kilogramman lämmittäminen yhdellä kelvinillä vaatii $ ⟨c⟩\,\text{J}$. Kun massa ja lämpötilan muutos ovat $⟨m⟩\,\text{kg}$ ja $⟨dT⟩\,\text{K}$, lämpömäärä on tämän monikerta, ja kilojouleina luku on tuhannesosa joulejen luvusta.

### Variantti `lampomaara-vesi-g`

**Tilanne**

- `tee`: Kuumaan teehen käytetään vettä, jonka massa on $⟨m⟩\,\text{g}$. Veden lämpötila nousee $⟨dT⟩\,\text{K}$. Veden ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
- `kylpy`: Pesuvadissa on vettä, jonka massa on $⟨m⟩\,\text{g}$. Vettä lämmitetään niin, että sen lämpötila nousee $⟨dT⟩\,\text{K}$. Veden ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
- `keitto`: Kattilassa keitetään vettä, jonka massa on $⟨m⟩\,\text{g}$. Veden lämpötila nousee $⟨dT⟩\,\text{K}$. Veden ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.

**Kysymys:** Laske veteen siirtyvä lämpömäärä yksikössä $\text{kJ}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $c=⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$, $m=⟨m⟩\,\text{g}$, $\Delta T=⟨dT⟩\,\text{K}$. Kysytty: lämpömäärä $Q$ yksikössä $\text{kJ}$.
2. **Periaate.** Kappaleeseen siirtyvä lämpömäärä on suoraan verrannollinen massaan ja lämpötilan muutokseen. Ominaislämpökapasiteetti $c$ kertoo, kuinka suuri lämpömäärä tarvitaan yhden kilogramman lämmittämiseen yhdellä kelvinillä.
3. **Kaava.** $Q=cm\Delta T$
4. **Muunnokset.** Kaavan massa pitää olla kilogrammoina, koska $c$ on yksikössä $\text{kJ}/(\text{kg}\cdot\text{K})$: $1\,\text{g}=\dfrac{1}{1000}\,\text{kg}$, joten $m=\dfrac{ ⟨m⟩ }{1000}\,\text{kg}$. Lämpötilan muutos $\Delta T$ on sama kelvineinä ja celsiusasteina.
5. **Sijoitus.** $Q=⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}\cdot\dfrac{ ⟨m⟩ }{1000}\,\text{kg}\cdot⟨dT⟩\,\text{K}$
6. **Vastaus.** $Q=⟨a⟩\,\text{kJ}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: vettä on alle kilogramma, ja yhden kilogramman lämmittäminen yhdellä kelvinillä vaatii $ ⟨c⟩\,\text{kJ}$. Lämpömäärän pitää siis olla pienempi kuin $ ⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}\cdot1\,\text{kg}\cdot⟨dT⟩\,\text{K}$.

### Variantti `lampomaara-dt`

**Tilanne**

- `kupari`: Kuparikappaleen massa on $⟨m⟩\,\text{kg}$. Siihen siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$. Kuparin ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$.
- `alumiini`: Alumiinikattilan massa on $⟨m⟩\,\text{kg}$. Siihen siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$. Alumiinin ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$.
- `rauta`: Valurautapannun massa on $⟨m⟩\,\text{kg}$. Siihen siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$. Raudan ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$.

**Kysymys:** Laske kappaleen lämpötilan muutos yksikössä $\text{K}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $Q=⟨Q⟩\,\text{kJ}$, $c=⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}$, $m=⟨m⟩\,\text{kg}$. Kysytty: lämpötilan muutos $\Delta T$ yksikössä $\text{K}$.
2. **Periaate.** Kappaleeseen siirtyvä lämpömäärä on suoraan verrannollinen massaan ja lämpötilan muutokseen. Ominaislämpökapasiteetti $c$ kertoo, kuinka suuri lämpömäärä tarvitaan yhden kilogramman lämmittämiseen yhdellä kelvinillä.
3. **Kaava.** $Q=cm\Delta T\;\Rightarrow\;\Delta T=\dfrac{Q}{cm}$
4. **Muunnokset.** $c$ on jouleina, joten lämpömäärä muunnetaan jouleiksi: $1\,\text{kJ}=1000\,\text{J}$, joten $Q=⟨Q⟩\cdot1000\,\text{J}$. Lämpötilan muutos $\Delta T$ on sama kelvineinä ja celsiusasteina.
5. **Sijoitus.** $\Delta T=\dfrac{ ⟨Q⟩\cdot1000\,\text{J} }{ ⟨c⟩\,\dfrac{\text{J}}{\text{kg}\cdot\text{K}}\cdot⟨m⟩\,\text{kg} }$
6. **Vastaus.** $\Delta T=⟨a⟩\,\text{K}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: kun $\Delta T=⟨a⟩\,\text{K}$, takaisin laskettu lämpömäärä $cm\Delta T=⟨c⟩\cdot⟨m⟩\cdot⟨a⟩\,\text{J}$ on noin $⟨Q⟩\cdot1000\,\text{J}$. Lämpötila ei myöskään nouse tuhansia asteita, joten luku on uskottava.

### Variantti `lampomaara-m`

**Tilanne**

- `kahvi`: Kahvinkeittimessä vesi lämpenee $⟨dT⟩\,\text{K}$, ja siihen siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$. Veden ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
- `kattila`: Kattilassa vesi lämpenee $⟨dT⟩\,\text{K}$, ja siihen siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$. Veden ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.
- `pesu`: Pesuvesi lämpenee $⟨dT⟩\,\text{K}$, ja siihen siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$. Veden ominaislämpökapasiteetti on $ ⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$.

**Kysymys:** Laske veden massa yksikössä $\text{g}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $Q=⟨Q⟩\,\text{kJ}$, $c=⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}$, $\Delta T=⟨dT⟩\,\text{K}$. Kysytty: massa $m$ yksikössä $\text{g}$.
2. **Periaate.** Kappaleeseen siirtyvä lämpömäärä on suoraan verrannollinen massaan ja lämpötilan muutokseen. Ominaislämpökapasiteetti $c$ kertoo, kuinka suuri lämpömäärä tarvitaan yhden kilogramman lämmittämiseen yhdellä kelvinillä.
3. **Kaava.** $Q=cm\Delta T\;\Rightarrow\;m=\dfrac{Q}{c\Delta T}$
4. **Muunnokset.** Lämpömäärä ja $c$ ovat kilojouleina, joten ne supistuvat, ja massa tulee kilogrammoina. Vastaus kysytään grammoina: $1\,\text{kg}=1000\,\text{g}$. Lämpötilan muutos $\Delta T$ on sama kelvineinä ja celsiusasteina.
5. **Sijoitus.** $m=\dfrac{ ⟨Q⟩\,\text{kJ} }{ ⟨c⟩\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}\cdot⟨dT⟩\,\text{K} }=\dfrac{ ⟨Q⟩ }{ ⟨c⟩\cdot⟨dT⟩ }\,\text{kg}=\dfrac{ ⟨Q⟩ }{ ⟨c⟩\cdot⟨dT⟩ }\cdot1000\,\text{g}$
6. **Vastaus.** $m=⟨a⟩\,\text{g}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $ ⟨a⟩\,\text{g}$ on alle kilogramma vettä, mikä sopii kotitalouden astiaan. Takaisin laskettuna $cm\Delta T=⟨c⟩\,\text{kJ}/(\text{kg}\cdot\text{K})\cdot\dfrac{ ⟨a⟩ }{1000}\,\text{kg}\cdot⟨dT⟩\,\text{K}\approx⟨Q⟩\,\text{kJ}$.

### Virhepalautteet

- `lampomaara-kj-ei-kilo`: Tulos on joulejen luku. Kun $c$ on yksikössä $\text{J}/(\text{kg}\cdot\text{K})$, $cm\Delta T$ on jouleina, ja kilojouleiksi se muutetaan jakamalla luvulla $1000$.
- `lampomaara-kj-kerroin-vaarin`: Kerroin $1000$ meni väärin päin. Joulet muutetaan kilojouleiksi jakamalla luvulla $1000$, ei kertomalla.
- `lampomaara-vesi-g-ei-kilo`: Massa on vielä grammoina. Kun $c$ on yksikössä $\text{kJ}/(\text{kg}\cdot\text{K})$, massa muunnetaan kilogrammoiksi jakamalla luvulla $1000$.
- `lampomaara-vesi-g-kerroin-vaarin`: Kerroin $1000$ meni väärin päin. Grammat muutetaan kilogrammoiksi jakamalla luvulla $1000$, ei kertomalla.
- `lampomaara-dt-ei-kilo`: Lämpömäärä on vielä kilojouleina. Kun $c$ on yksikössä $\text{J}/(\text{kg}\cdot\text{K})$, lämpömäärä muunnetaan jouleiksi kertomalla luvulla $1000$.
- `lampomaara-m-ei-grammoja`: Tulos on kilogrammoina. Vastaus kysytään grammoina, joten luku kerrotaan luvulla $1000$: $1\,\text{kg}=1000\,\text{g}$.
- `lampomaara-m-kaanteinen`: Suhde on väärin päin. Massa on lämpömäärä jaettuna tulolla $c\Delta T$, ei päinvastoin: $m=Q/(c\Delta T)$.

## 2. Olomuodon muutoksen lämpö (`fy9-r-olomuodon-lampo`)

Kaappaukset: [390 px](fy9-r-olomuodon-lampo-390.png) · [1280 px](fy9-r-olomuodon-lampo-1280.png)

### Variantti `olomuoto-sulaminen-q`

**Tilanne**

- `jaapala`: Jääpalat, joiden massa on yhteensä $⟨m⟩\,\text{g}$, sulavat sulamispisteessään. Jään ominaissulamislämpö on $ ⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}$.
- `jaalohkare`: Jäälohkareen massa on $⟨m⟩\,\text{g}$, ja se sulaa sulamispisteessään. Jään ominaissulamislämpö on $ ⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}$.
- `lumi`: Jääpallo, jonka massa on $⟨m⟩\,\text{g}$, sulaa sulamispisteessään. Jään ominaissulamislämpö on $ ⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}$.

**Kysymys:** Laske jäähän siirtyvä lämpömäärä yksikössä $\text{kJ}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $s=⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}$, $m=⟨m⟩\,\text{g}$. Kysytty: lämpömäärä $Q$ yksikössä $\text{kJ}$.
2. **Periaate.** Kun aine sulaa sulamispisteessään, siihen siirtyvä lämpömäärä on suoraan verrannollinen massaan. Ominaissulamislämpö $s$ kertoo, kuinka suuri lämpömäärä tarvitaan yhden kilogramman sulattamiseen. Sulamisen aikana lämpötila ei muutu.
3. **Kaava.** $Q=sm$
4. **Muunnokset.** $s$ on yksikössä $\text{kJ/kg}$, joten massa muunnetaan kilogrammoiksi: $1\,\text{g}=\dfrac{1}{1000}\,\text{kg}$, joten $m=\dfrac{ ⟨m⟩ }{1000}\,\text{kg}$.
5. **Sijoitus.** $Q=⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}\cdot\dfrac{ ⟨m⟩ }{1000}\,\text{kg}$
6. **Vastaus.** $Q=⟨a⟩\,\text{kJ}$. Massan luvussa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: alle kilogramma jäätä vaatii alle $ ⟨s⟩\,\text{kJ}$, koska kilogramman sulattamiseen kuluu $ ⟨s⟩\,\text{kJ}$. Vastaus $⟨a⟩\,\text{kJ}$ on tätä pienempi.

### Variantti `olomuoto-hoyrystyminen-q`

**Tilanne**

- `kiuas`: Kiukaalle heitetty vesi, jonka massa on $⟨m⟩\,\text{g}$, höyrystyy kiehumispisteessään. Veden ominaishöyrystymislämpö on $ ⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}$.
- `keitto`: Kattilassa kiehuvaa vettä, jonka massa on $⟨m⟩\,\text{g}$, höyrystyy kiehumispisteessään. Veden ominaishöyrystymislämpö on $ ⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}$.
- `kuivuu`: Kuumalla levyllä vettä, jonka massa on $⟨m⟩\,\text{g}$, höyrystyy kiehumispisteessään. Veden ominaishöyrystymislämpö on $ ⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}$.

**Kysymys:** Laske veteen siirtyvä lämpömäärä yksikössä $\text{kJ}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $r=⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}$, $m=⟨m⟩\,\text{g}$. Kysytty: lämpömäärä $Q$ yksikössä $\text{kJ}$.
2. **Periaate.** Kun neste höyrystyy kiehumispisteessään, siihen siirtyvä lämpömäärä on suoraan verrannollinen massaan. Ominaishöyrystymislämpö $r$ kertoo, kuinka suuri lämpömäärä tarvitaan yhden kilogramman höyrystämiseen. Höyrystymisen aikana lämpötila ei muutu.
3. **Kaava.** $Q=rm$
4. **Muunnokset.** $r$ on yksikössä $\text{kJ/kg}$, joten massa muunnetaan kilogrammoiksi: $1\,\text{g}=\dfrac{1}{1000}\,\text{kg}$, joten $m=\dfrac{ ⟨m⟩ }{1000}\,\text{kg}$.
5. **Sijoitus.** $Q=⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}\cdot\dfrac{ ⟨m⟩ }{1000}\,\text{kg}$
6. **Vastaus.** $Q=⟨a⟩\,\text{kJ}$. Massan luvussa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: alle kilogramma vettä vaatii alle $ ⟨r⟩\,\text{kJ}$. Höyrystäminen vaatii paljon enemmän lämpömäärää kuin sulattaminen: vastaus $⟨a⟩\,\text{kJ}$ on noin $6{,}8$ kertaa saman massan sulattamiseen tarvittava lämpömäärä.

### Variantti `olomuoto-hoyrystyminen-mj`

**Tilanne**

- `kattila`: Höyrykattilassa vettä, jonka massa on $⟨m⟩\,\text{kg}$, höyrystyy kiehumispisteessään. Veden ominaishöyrystymislämpö on $ ⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}$.
- `teollisuus`: Teollisuuden haihduttimessa vettä, jonka massa on $⟨m⟩\,\text{kg}$, höyrystyy kiehumispisteessään. Veden ominaishöyrystymislämpö on $ ⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}$.
- `pyykki`: Pyykinkuivaajassa pyykistä haihtuu vettä, jonka massa on $⟨m⟩\,\text{kg}$. Oletetaan, että se höyrystyy kiehumispisteessä. Veden ominaishöyrystymislämpö on $ ⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}$.

**Kysymys:** Laske veteen siirtyvä lämpömäärä yksikössä $\text{MJ}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $r=⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}$, $m=⟨m⟩\,\text{kg}$. Kysytty: lämpömäärä $Q$ yksikössä $\text{MJ}$.
2. **Periaate.** Kun neste höyrystyy kiehumispisteessään, siihen siirtyvä lämpömäärä on suoraan verrannollinen massaan. Ominaishöyrystymislämpö $r$ kertoo, kuinka suuri lämpömäärä tarvitaan yhden kilogramman höyrystämiseen. Höyrystymisen aikana lämpötila ei muutu.
3. **Kaava.** $Q=rm$
4. **Muunnokset.** Tulos tulee kilojouleina. Vastaus kysytään megajouleina: $1\,\text{MJ}=1000\,\text{kJ}$, joten kilojoulet jaetaan luvulla $1000$.
5. **Sijoitus.** $Q=⟨r⟩\,\dfrac{\text{kJ}}{\text{kg}}\cdot⟨m⟩\,\text{kg}=⟨r⟩\cdot⟨m⟩\,\text{kJ}=\dfrac{ ⟨r⟩\cdot⟨m⟩ }{1000}\,\text{MJ}$
6. **Vastaus.** $Q=⟨a⟩\,\text{MJ}$. Massan luvussa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: jokaista kilogrammaa kohti tarvitaan noin $2{,}26\,\text{MJ}$, joten $⟨m⟩\,\text{kg}$ vaatii noin $⟨m⟩\cdot2{,}26\,\text{MJ}$, eli $⟨a⟩\,\text{MJ}$.

### Variantti `olomuoto-sulaminen-m`

**Tilanne**

- `jaahdytys`: Jäähän siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$, ja jää sulaa sulamispisteessään. Jään ominaissulamislämpö on $ ⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}$.
- `jaatikko`: Jäälohkareeseen siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$, ja jää sulaa sulamispisteessään. Jään ominaissulamislämpö on $ ⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}$.
- `jaakaappi`: Jääpaloihin siirtyy lämpömäärä $⟨Q⟩\,\text{kJ}$, ja jää sulaa sulamispisteessään. Jään ominaissulamislämpö on $ ⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}$.

**Kysymys:** Laske sulaneen jään massa yksikössä $\text{g}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $Q=⟨Q⟩\,\text{kJ}$, $s=⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}}$. Kysytty: massa $m$ yksikössä $\text{g}$.
2. **Periaate.** Kun aine sulaa sulamispisteessään, siihen siirtyvä lämpömäärä on suoraan verrannollinen massaan. Ominaissulamislämpö $s$ kertoo, kuinka suuri lämpömäärä tarvitaan yhden kilogramman sulattamiseen. Sulamisen aikana lämpötila ei muutu.
3. **Kaava.** $Q=sm\;\Rightarrow\;m=\dfrac{Q}{s}$
4. **Muunnokset.** Lämpömäärä ja $s$ ovat kilojouleina, joten massa tulee kilogrammoina. Vastaus kysytään grammoina: $1\,\text{kg}=1000\,\text{g}$.
5. **Sijoitus.** $m=\dfrac{ ⟨Q⟩\,\text{kJ} }{ ⟨s⟩\,\dfrac{\text{kJ}}{\text{kg}} }=\dfrac{ ⟨Q⟩ }{ ⟨s⟩ }\,\text{kg}=\dfrac{ ⟨Q⟩ }{ ⟨s⟩ }\cdot1000\,\text{g}$
6. **Vastaus.** $m=⟨a⟩\,\text{g}$. Lämpömäärän luvussa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: jokaista kilogrammaa kohti tarvitaan $ ⟨s⟩\,\text{kJ}$, joten lämpömäärä $⟨Q⟩\,\text{kJ}$ riittää alle kilogramman sulattamiseen. Takaisin laskettuna $sm=\dfrac{ ⟨a⟩ }{1000}\,\text{kg}\cdot⟨s⟩\,\text{kJ/kg}\approx⟨Q⟩\,\text{kJ}$.

### Virhepalautteet

- `olomuoto-sulaminen-q-ei-kilo`: Massa on vielä grammoina. Kun $s$ on yksikössä $\text{kJ/kg}$, massa muunnetaan kilogrammoiksi jakamalla luvulla $1000$.
- `olomuoto-sulaminen-q-kerroin-vaarin`: Kerroin $1000$ meni väärin päin. Grammat muutetaan kilogrammoiksi jakamalla luvulla $1000$, ei kertomalla.
- `olomuoto-hoyrystyminen-q-ei-kilo`: Massa on vielä grammoina. Kun $r$ on yksikössä $\text{kJ/kg}$, massa muunnetaan kilogrammoiksi jakamalla luvulla $1000$.
- `olomuoto-hoyrystyminen-q-kerroin-vaarin`: Kerroin $1000$ meni väärin päin. Grammat muutetaan kilogrammoiksi jakamalla luvulla $1000$, ei kertomalla.
- `olomuoto-hoyrystyminen-mj-ei-mega`: Tulos on kilojouleina. Vastaus kysytään megajouleina, joten luku jaetaan luvulla $1000$: $1\,\text{MJ}=1000\,\text{kJ}$.
- `olomuoto-hoyrystyminen-mj-kerroin-vaarin`: Kerroin $1000$ meni väärin päin. Kilojoulet muutetaan megajouleiksi jakamalla luvulla $1000$, ei kertomalla.
- `olomuoto-sulaminen-m-ei-grammoja`: Tulos on kilogrammoina. Vastaus kysytään grammoina, joten luku kerrotaan luvulla $1000$: $1\,\text{kg}=1000\,\text{g}$.
- `olomuoto-sulaminen-m-kaanteinen`: Suhde on väärin päin. Massa on lämpömäärä jaettuna ominaissulamislämmöllä, ei päinvastoin: $m=Q/s$.

## 3. Paine (`fy9-r-paine`)

Kaappaukset: [390 px](fy9-r-paine-390.png) · [1280 px](fy9-r-paine-1280.png)

### Variantti `paine-kpa`

**Tilanne**

- `jalka`: Retkeilijä seisoo yhdellä jalalla. Hän painaa maata voimalla $ ⟨F⟩\,\text{N}$, ja kengän pohjan pinta-ala on $ ⟨A⟩\,\text{cm}^{2}$.
- `manta`: Pumpun mäntää painetaan voimalla $ ⟨F⟩\,\text{N}$. Männän pinta-ala on $ ⟨A⟩\,\text{cm}^{2}$.
- `rengas`: Polkupyörän rengas painaa tietä voimalla $ ⟨F⟩\,\text{N}$. Renkaan ja tien kosketuspinnan pinta-ala on $ ⟨A⟩\,\text{cm}^{2}$.

**Kysymys:** Laske paine yksikössä $\text{kPa}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F=⟨F⟩\,\text{N}$, $A=⟨A⟩\,\text{cm}^{2}$. Kysytty: paine $p$ yksikössä $\text{kPa}$.
2. **Periaate.** Paine on pintaa vasten kohtisuoraan vaikuttavan voiman suuruus jaettuna pinta-alalla.
3. **Kaava.** $p=\dfrac{F}{A}$
4. **Muunnokset.** Pinta-ala on neliösenttimetreinä: $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$, joten $A=⟨A⟩\cdot0{,}0001\,\text{m}^{2}$. Paine tulee pascaleina, ja $1\,\text{kPa}=1000\,\text{Pa}$.
5. **Sijoitus.** $p=\dfrac{ ⟨F⟩\,\text{N} }{ ⟨A⟩\cdot0{,}0001\,\text{m}^{2} }$ pascaleina; kilopascaleina tulos on tämän tuhannesosa.
6. **Vastaus.** $p=⟨a⟩\,\text{kPa}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $pA=⟨a⟩\cdot1000\,\text{Pa}\cdot⟨A⟩\cdot0{,}0001\,\text{m}^{2}\approx⟨F⟩\,\text{N}$. Vertailuksi ilmanpaine on noin $101\,\text{kPa}$.

### Variantti `paine-pa`

**Tilanne**

- `kirja`: Kirja lepää pöydällä. Pöytä kantaa kirjaa voimalla $ ⟨F⟩\,\text{N}$, ja kirjan alapinnan pinta-ala on $ ⟨A⟩\,\text{m}^{2}$.
- `patja`: Henkilö makaa ilmapatjalla, joka on lattialla. Lattia tukee patjaa voimalla $ ⟨F⟩\,\text{N}$, ja patjan pohjan pinta-ala on $ ⟨A⟩\,\text{m}^{2}$.
- `laatikko`: Laatikko on lattialla. Laatikko painaa lattiaa voimalla $ ⟨F⟩\,\text{N}$, ja sen pohjan pinta-ala on $ ⟨A⟩\,\text{m}^{2}$.

**Kysymys:** Laske paine yksikössä $\text{Pa}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F=⟨F⟩\,\text{N}$, $A=⟨A⟩\,\text{m}^{2}$. Kysytty: paine $p$ yksikössä $\text{Pa}$.
2. **Periaate.** Paine on pintaa vasten kohtisuoraan vaikuttavan voiman suuruus jaettuna pinta-alalla.
3. **Kaava.** $p=\dfrac{F}{A}$
4. **Muunnokset.** Ei tarvita: voima on newtoneina ja pinta-ala neliömetreinä, joten paine tulee suoraan pascaleina: $1\,\text{Pa}=1\,\text{N/m}^{2}$.
5. **Sijoitus.** $p=\dfrac{ ⟨F⟩\,\text{N} }{ ⟨A⟩\,\text{m}^{2} }$
6. **Vastaus.** $p=⟨a⟩\,\text{Pa}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $pA=⟨a⟩\,\text{Pa}\cdot⟨A⟩\,\text{m}^{2}\approx⟨F⟩\,\text{N}$. Vertailuksi ilmanpaine on noin $101\,000\,\text{Pa}$, ja tässä paine on paljon pienempi.

### Variantti `paine-voima`

**Tilanne**

- `rengas`: Autonrenkaan sisällä paine on $ ⟨p⟩\,\text{kPa}$. Paine vaikuttaa renkaan sisäpinnan osaan, jonka pinta-ala on $ ⟨A⟩\,\text{cm}^{2}$.
- `manta`: Kaasun paine on $ ⟨p⟩\,\text{kPa}$ ja se vaikuttaa pumpun mäntään. Männän pinta-ala on $ ⟨A⟩\,\text{cm}^{2}$.
- `imukuppi`: Imukupin ja seinän välissä on alipaine, joten ulkoilma painaa kuppia paine-eron $ ⟨p⟩\,\text{kPa}$ verran. Kupin pinta-ala on $ ⟨A⟩\,\text{cm}^{2}$.

**Kysymys:** Laske pinta-alaan kohdistuvan voiman suuruus yksikössä $\text{N}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $p=⟨p⟩\,\text{kPa}$, $A=⟨A⟩\,\text{cm}^{2}$. Kysytty: voiman suuruus $F$ yksikössä $\text{N}$.
2. **Periaate.** Paine on pintaa vasten kohtisuoraan vaikuttavan voiman suuruus jaettuna pinta-alalla, joten voima saadaan, kun paine kerrotaan pinta-alalla.
3. **Kaava.** $p=\dfrac{F}{A}$, josta $F=pA$.
4. **Muunnokset.** Paine on kilopascaleina ja pinta-ala neliösenttimetreinä: $1\,\text{kPa}=1000\,\text{Pa}$ ja $1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$, joten $p=⟨p⟩\cdot1000\,\text{Pa}$ ja $A=⟨A⟩\cdot0{,}0001\,\text{m}^{2}$.
5. **Sijoitus.** $F=⟨p⟩\cdot1000\,\text{Pa}\cdot⟨A⟩\cdot0{,}0001\,\text{m}^{2}$
6. **Vastaus.** $F=⟨a⟩\,\text{N}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $F/A=⟨a⟩\,\text{N}/(⟨A⟩\cdot0{,}0001\,\text{m}^{2})\approx⟨p⟩\cdot1000\,\text{Pa}$. Voima on joidenkin kymmenien tai satojen newtonien suuruinen, kun pinta-ala on kymmeniä neliösenttimetrejä.

### Virhepalautteet

- `paine-kpa-ei-muunnoksia`: Tulos on yksikössä $\text{N/cm}^{2}$, ei kilopascaleina. Muunna pinta-ala neliömetreiksi ($1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$) ja paine kilopascaleiksi ($1\,\text{kPa}=1000\,\text{Pa}$).
- `paine-kpa-tulo`: Voiman ja pinta-alan tulo ei ole paine. Paine on voima jaettuna pinta-alalla: $p=F/A$.
- `paine-kpa-neliokerroin`: Neliösenttimetri ei ole $0{,}01\,\text{m}^{2}$. Pinta-alan muunnoskerroin on neliö: $1\,\text{cm}^{2}=(0{,}01\,\text{m})^{2}=0{,}0001\,\text{m}^{2}$.
- `paine-pa-kaanteinen`: Tulos on paineen käänteisluku. Paine on voima jaettuna pinta-alalla, ei pinta-ala jaettuna voimalla: $p=F/A$.
- `paine-voima-ei-muunnoksia`: Tulos on yksikössä $\text{kPa}\cdot\text{cm}^{2}$, ei newtoneina. Muunna paine pascaleiksi ($1\,\text{kPa}=1000\,\text{Pa}$) ja pinta-ala neliömetreiksi ($1\,\text{cm}^{2}=0{,}0001\,\text{m}^{2}$).
- `paine-voima-neliokerroin`: Neliösenttimetri ei ole $0{,}01\,\text{m}^{2}$. Pinta-alan muunnoskerroin on neliö: $1\,\text{cm}^{2}=(0{,}01\,\text{m})^{2}=0{,}0001\,\text{m}^{2}$.
- `paine-voima-jako`: Voima saadaan kertomalla paine pinta-alalla, ei jakamalla: $F=pA$.

## 4. Hydrostaattinen paine (`fy9-r-hydrostaattinen-paine`)

Kaappaukset: [390 px](fy9-r-hydrostaattinen-paine-390.png) · [1280 px](fy9-r-hydrostaattinen-paine-1280.png)

### Variantti `hp-kpa`

**Tilanne**

- `bensiini`: Bensiinitankissa on bensiiniä, jonka tiheys on $ ⟨rho⟩\,\text{kg/m}^{3}$. Tankin pohja on syvyydellä $ ⟨h⟩\,\text{m}$ bensiinin pinnasta. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `oljy`: Varastosäiliössä on öljyä, jonka tiheys on $ ⟨rho⟩\,\text{kg/m}^{3}$. Öljyn syvyys säiliössä on $ ⟨h⟩\,\text{m}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `kasvioljy`: Pullossa on ruokaöljyä, jonka tiheys on $ ⟨rho⟩\,\text{kg/m}^{3}$. Öljypatsaan korkeus on $ ⟨h⟩\,\text{m}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske nesteen hydrostaattinen paine pohjalla yksikössä $\text{kPa}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\rho=⟨rho⟩\,\text{kg/m}^{3}$, $h=⟨h⟩\,\text{m}$, $g=⟨g⟩\,\text{m/s}^{2}$. Kysytty: hydrostaattinen paine $p$ yksikössä $\text{kPa}$.
2. **Periaate.** Nesteen omasta painosta syntyvä paine kasvaa syvyyden mukana ja riippuu nesteen tiheydestä, putoamiskiihtyvyydestä ja syvyydestä.
3. **Kaava.** $p=\rho g h$
4. **Muunnokset.** Tiheys, putoamiskiihtyvyys ja syvyys ovat SI-yksiköissä, joten paine tulee pascaleina. Kilopascaleiksi: $1\,\text{kPa}=1000\,\text{Pa}$.
5. **Sijoitus.** $p=⟨rho⟩\,\text{kg/m}^{3}\cdot⟨g⟩\,\text{m/s}^{2}\cdot⟨h⟩\,\text{m}$ pascaleina; kilopascaleina tulos on tämän tuhannesosa.
6. **Vastaus.** $p=⟨a⟩\,\text{kPa}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $p/(\rho g)=⟨a⟩\cdot1000\,\text{Pa}/(⟨rho⟩\,\text{kg/m}^{3}\cdot⟨g⟩\,\text{m/s}^{2})\approx⟨h⟩\,\text{m}$. Paine on pienempi kuin ilmanpaine ($101\,\text{kPa}$), koska syvyys on vain muutama metri tai vähemmän.

### Variantti `hp-vesi`

**Tilanne**

- `allas`: Uima-altaan veden tiheys on $ ⟨rho⟩\,\text{g/cm}^{3}$. Altaan pohja on syvyydellä $ ⟨h⟩\,\text{m}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `meri`: Sukeltaja on meressä. Merivedessä tiheys on $ ⟨rho⟩\,\text{g/cm}^{3}$ ja sukeltaja on syvyydellä $ ⟨h⟩\,\text{m}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `jarvi`: Mittalaite on laskettu järveen. Veden tiheys on $ ⟨rho⟩\,\text{g/cm}^{3}$ ja laite on syvyydellä $ ⟨h⟩\,\text{m}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske veden hydrostaattinen paine kyseisellä syvyydellä yksikössä $\text{kPa}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\rho=⟨rho⟩\,\text{g/cm}^{3}$, $h=⟨h⟩\,\text{m}$, $g=⟨g⟩\,\text{m/s}^{2}$. Kysytty: hydrostaattinen paine $p$ yksikössä $\text{kPa}$.
2. **Periaate.** Nesteen omasta painosta syntyvä paine kasvaa syvyyden mukana ja riippuu nesteen tiheydestä, putoamiskiihtyvyydestä ja syvyydestä.
3. **Kaava.** $p=\rho g h$
4. **Muunnokset.** Tiheys on yksikössä $\text{g/cm}^{3}$: $1\,\text{g/cm}^{3}=1000\,\text{kg/m}^{3}$, joten $\rho=⟨rho⟩\cdot1000\,\text{kg/m}^{3}$. Paine tulee pascaleina, ja $1\,\text{kPa}=1000\,\text{Pa}$.
5. **Sijoitus.** $p=⟨rho⟩\cdot1000\,\text{kg/m}^{3}\cdot⟨g⟩\,\text{m/s}^{2}\cdot⟨h⟩\,\text{m}$ pascaleina; kilopascaleina tulos on tämän tuhannesosa.
6. **Vastaus.** $p=⟨a⟩\,\text{kPa}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: vesi lisää painetta noin $10\,\text{kPa}$ jokaista metriä kohti, joten syvyydellä $ ⟨h⟩\,\text{m}$ paine on noin $10\,\text{kPa/m}\cdot⟨h⟩\,\text{m}\approx⟨a⟩\,\text{kPa}$.

### Variantti `hp-syvyys`

**Tilanne**

- `sukeltaja`: Sukeltaja mittaa järvessä veden aiheuttamaksi paineeksi $ ⟨p⟩\,\text{kPa}$. Veden tiheys on $ ⟨rho⟩\,\text{g/cm}^{3}$ ja putoamiskiihtyvyys $g=⟨g⟩\,\text{m/s}^{2}$.
- `torni`: Vesitornin putkessa vesi aiheuttaa paineen $ ⟨p⟩\,\text{kPa}$. Syvyys mitataan säiliön vedenpinnasta. Veden tiheys on $ ⟨rho⟩\,\text{g/cm}^{3}$ ja putoamiskiihtyvyys $g=⟨g⟩\,\text{m/s}^{2}$.
- `sukellusvene`: Sukellusveneen ulkopuolella meriveden aiheuttama paine on $ ⟨p⟩\,\text{kPa}$. Meriveden tiheys on $ ⟨rho⟩\,\text{g/cm}^{3}$ ja putoamiskiihtyvyys $g=⟨g⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske syvyys veden pinnasta yksikössä $\text{m}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $p=⟨p⟩\,\text{kPa}$, $\rho=⟨rho⟩\,\text{g/cm}^{3}$, $g=⟨g⟩\,\text{m/s}^{2}$. Kysytty: syvyys $h$ yksikössä $\text{m}$.
2. **Periaate.** Nesteen omasta painosta syntyvä paine on suoraan verrannollinen syvyyteen, joten syvyys saadaan jakamalla paine tekijällä $\rho g$.
3. **Kaava.** $p=\rho g h$, josta $h=\dfrac{p}{\rho g}$.
4. **Muunnokset.** Paine on kilopascaleina ja tiheys yksikössä $\text{g/cm}^{3}$: $1\,\text{kPa}=1000\,\text{Pa}$ ja $1\,\text{g/cm}^{3}=1000\,\text{kg/m}^{3}$, joten $p=⟨p⟩\cdot1000\,\text{Pa}$ ja $\rho=⟨rho⟩\cdot1000\,\text{kg/m}^{3}$.
5. **Sijoitus.** $h=\dfrac{ ⟨p⟩\cdot1000\,\text{Pa} }{ ⟨rho⟩\cdot1000\,\text{kg/m}^{3}\cdot⟨g⟩\,\text{m/s}^{2} }$
6. **Vastaus.** $h=⟨a⟩\,\text{m}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: vesi lisää painetta noin $10\,\text{kPa}$ jokaista metriä kohti, joten paine $ ⟨p⟩\,\text{kPa}$ vastaa syvyyttä noin $ ⟨p⟩\,\text{kPa}/(10\,\text{kPa/m})\approx⟨a⟩\,\text{m}$.

### Virhepalautteet

- `hp-kpa-ilman-g`: Putoamiskiihtyvyys $g$ puuttuu laskusta. Hydrostaattinen paine on $p=\rho g h$, ei $\rho h$.
- `hp-kpa-pascaleina`: Tulos on pascaleina. Jaa se luvulla $1000$, kun haluat kilopascaleina: $1\,\text{kPa}=1000\,\text{Pa}$.
- `hp-kpa-jaettu-h`: Syvyys kerrotaan, ei jaeta. Hydrostaattinen paine on suoraan verrannollinen syvyyteen: $p=\rho g h$.
- `hp-vesi-ei-tiheyden-muunnosta`: Tiheys on vielä yksikössä $\text{g/cm}^{3}$. Muunna se: $1\,\text{g/cm}^{3}=1000\,\text{kg/m}^{3}$.
- `hp-vesi-pascaleina`: Tulos on pascaleina. Jaa se luvulla $1000$, kun haluat kilopascaleina: $1\,\text{kPa}=1000\,\text{Pa}$.
- `hp-vesi-ilman-g`: Putoamiskiihtyvyys $g$ puuttuu laskusta. Hydrostaattinen paine on $p=\rho g h$, ei $\rho h$.
- `hp-syvyys-ei-tiheyden-muunnosta`: Tiheys on vielä yksikössä $\text{g/cm}^{3}$. Muunna se: $1\,\text{g/cm}^{3}=1000\,\text{kg/m}^{3}$.
- `hp-syvyys-ei-paineen-muunnosta`: Paine on vielä kilopascaleina. Muunna se pascaleiksi: $1\,\text{kPa}=1000\,\text{Pa}$.
- `hp-syvyys-ilman-g`: Putoamiskiihtyvyys $g$ puuttuu laskusta. Syvyys saadaan kaavasta $h=\dfrac{p}{\rho g}$.

## 5. Ideaalikaasun tilanyhtälö (`fy9-r-tilanyhtalo`)

Kaappaukset: [390 px](fy9-r-tilanyhtalo-390.png) · [1280 px](fy9-r-tilanyhtalo-1280.png)

### Variantti `ty-p`

**Tilanne**

- `astia`: Suljetussa astiassa on ideaalikaasua $ ⟨n⟩\,\text{mol}$. Kaasun lämpötila on $ ⟨T⟩\,\text{K}$ ja astian tilavuus $ ⟨V⟩\,\text{L}$. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.
- `rengas`: Auton renkaassa on ilmaa $ ⟨n⟩\,\text{mol}$ lämpötilassa $ ⟨T⟩\,\text{K}$. Renkaan sisätilavuus on $ ⟨V⟩\,\text{L}$. Paine tarkoittaa kokonaispainetta, ilmanpaine mukaan lukien. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.
- `pullo`: Kaasupullossa on kaasua $ ⟨n⟩\,\text{mol}$ lämpötilassa $ ⟨T⟩\,\text{K}$. Pullon tilavuus on $ ⟨V⟩\,\text{L}$. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.

**Kysymys:** Laske kaasun paine yksikössä $\text{kPa}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $n=⟨n⟩\,\text{mol}$, $T=⟨T⟩\,\text{K}$, $V=⟨V⟩\,\text{L}$, $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$. Kysytty: paine $p$ yksikössä $\text{kPa}$.
2. **Periaate.** Ideaalikaasun tilanyhtälö sitoo yhteen kaasun paineen, tilavuuden, ainemäärän ja lämpötilan.
3. **Kaava.** $pV=nRT$, josta $p=\dfrac{nRT}{V}$.
4. **Muunnokset.** Tilavuus on litroina: $1\,\text{L}=0{,}001\,\text{m}^{3}$, joten $V=⟨V⟩\cdot0{,}001\,\text{m}^{3}$. Lämpötila on jo kelvineinä. Paine tulee pascaleina, ja $1\,\text{kPa}=1000\,\text{Pa}$.
5. **Sijoitus.** $p=\dfrac{ \begin{gathered} ⟨n⟩\,\text{mol} \\ {}\cdot⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K}) \\ {}\cdot⟨T⟩\,\text{K} \end{gathered} }{ ⟨V⟩\cdot0{,}001\,\text{m}^{3} }$ pascaleina; kilopascaleina tulos on tämän tuhannesosa.
6. **Vastaus.** $p=⟨a⟩\,\text{kPa}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{pV}{nT}=⟨a⟩\cdot1000\,\text{Pa}\cdot⟨V⟩\cdot0{,}001\,\text{m}^{3}/(⟨n⟩\,\text{mol}\cdot⟨T⟩\,\text{K})\approx⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$. Paine on ilmanpaineen ($101\,\text{kPa}$) kokoluokkaa tai suurempi, mikä sopii suljettuun kaasuun.

### Variantti `ty-v`

**Tilanne**

- `ilmapallo`: Ilmapallossa on ilmaa $ ⟨n⟩\,\text{mol}$ lämpötilassa $ ⟨T⟩\,\text{K}$. Ilman paine pallossa on $ ⟨p⟩\,\text{kPa}$. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.
- `pullo`: Kaasupullossa on kaasua $ ⟨n⟩\,\text{mol}$ lämpötilassa $ ⟨T⟩\,\text{K}$ ja paineessa $ ⟨p⟩\,\text{kPa}$. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.
- `pumppu`: Polkupyöräpumpun sylinterissä on ilmaa $ ⟨n⟩\,\text{mol}$ lämpötilassa $ ⟨T⟩\,\text{K}$ ja paineessa $ ⟨p⟩\,\text{kPa}$. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.

**Kysymys:** Laske kaasun tilavuus yksikössä $\text{L}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $n=⟨n⟩\,\text{mol}$, $T=⟨T⟩\,\text{K}$, $p=⟨p⟩\,\text{kPa}$, $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$. Kysytty: tilavuus $V$ yksikössä $\text{L}$.
2. **Periaate.** Ideaalikaasun tilanyhtälö sitoo yhteen kaasun paineen, tilavuuden, ainemäärän ja lämpötilan.
3. **Kaava.** $pV=nRT$, josta $V=\dfrac{nRT}{p}$.
4. **Muunnokset.** Paine on kilopascaleina: $1\,\text{kPa}=1000\,\text{Pa}$, joten $p=⟨p⟩\cdot1000\,\text{Pa}$. Lämpötila on jo kelvineinä. Tilavuus tulee kuutiometreinä, ja $1\,\text{m}^{3}=1000\,\text{L}$.
5. **Sijoitus.** $V=\dfrac{ \begin{gathered} ⟨n⟩\,\text{mol} \\ {}\cdot⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K}) \\ {}\cdot⟨T⟩\,\text{K} \end{gathered} }{ ⟨p⟩\cdot1000\,\text{Pa} }$ kuutiometreinä; litroina tulos on tämän tuhatkertainen.
6. **Vastaus.** $V=⟨a⟩\,\text{L}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $pV=⟨p⟩\cdot1000\,\text{Pa}\cdot⟨a⟩\cdot0{,}001\,\text{m}^{3}\approx⟨n⟩\,\text{mol}\cdot⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})\cdot⟨T⟩\,\text{K}$. Vertailuksi: yksi mooli kaasua vie ilmanpaineessa ($101\,\text{kPa}$) ja huoneenlämmössä noin $24\,\text{L}$, joten tilavuus on noin $ ⟨n⟩\,\text{mol}\cdot24\,\text{L/mol}\cdot\dfrac{101\,\text{kPa}}{ ⟨p⟩\,\text{kPa} }$.

### Variantti `ty-n`

**Tilanne**

- `ilmapallo`: Ilmapallon paine on $ ⟨p⟩\,\text{kPa}$, tilavuus $ ⟨V⟩\,\text{L}$ ja lämpötila $ ⟨T⟩\,\text{K}$. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.
- `rengas`: Auton renkaassa kokonaispaine (ilmanpaine mukaan lukien) on $ ⟨p⟩\,\text{kPa}$ ja sisätilavuus $ ⟨V⟩\,\text{L}$. Ilman lämpötila on $ ⟨T⟩\,\text{K}$. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.
- `pullo`: Kaasupullossa paine on $ ⟨p⟩\,\text{kPa}$ ja tilavuus $ ⟨V⟩\,\text{L}$. Kaasun lämpötila on $ ⟨T⟩\,\text{K}$. Kaasuvakio on $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$.

**Kysymys:** Laske kaasun ainemäärä yksikössä $\text{mol}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $p=⟨p⟩\,\text{kPa}$, $V=⟨V⟩\,\text{L}$, $T=⟨T⟩\,\text{K}$, $R=⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})$. Kysytty: ainemäärä $n$ yksikössä $\text{mol}$.
2. **Periaate.** Ideaalikaasun tilanyhtälö sitoo yhteen kaasun paineen, tilavuuden, ainemäärän ja lämpötilan.
3. **Kaava.** $pV=nRT$, josta $n=\dfrac{pV}{RT}$.
4. **Muunnokset.** Paine on kilopascaleina ja tilavuus litroina: $1\,\text{kPa}=1000\,\text{Pa}$ ja $1\,\text{L}=0{,}001\,\text{m}^{3}$, joten $p=⟨p⟩\cdot1000\,\text{Pa}$ ja $V=⟨V⟩\cdot0{,}001\,\text{m}^{3}$. Lämpötila on jo kelvineinä.
5. **Sijoitus.** $n=\dfrac{ ⟨p⟩\cdot1000\,\text{Pa}\cdot⟨V⟩\cdot0{,}001\,\text{m}^{3} }{ ⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})\cdot⟨T⟩\,\text{K} }$
6. **Vastaus.** $n=⟨a⟩\,\text{mol}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $nRT=⟨a⟩\,\text{mol}\cdot⟨R⟩\,\text{J}/(\text{mol}\cdot\text{K})\cdot⟨T⟩\,\text{K}\approx⟨p⟩\cdot1000\,\text{Pa}\cdot⟨V⟩\cdot0{,}001\,\text{m}^{3}$. Vertailuksi: yksi mooli kaasua vie ilmanpaineessa ($101\,\text{kPa}$) noin $24\,\text{L}$, joten ainemäärä on noin $\dfrac{ ⟨V⟩\,\text{L} }{24\,\text{L/mol}}\cdot\dfrac{ ⟨p⟩\,\text{kPa} }{101\,\text{kPa}}$.

### Virhepalautteet

- `ty-p-ei-litroja`: Tilavuus on vielä litroina. Muunna se kuutiometreiksi: $1\,\text{L}=0{,}001\,\text{m}^{3}$.
- `ty-p-pascaleina`: Tulos on pascaleina. Jaa se luvulla $1000$, kun haluat kilopascaleina: $1\,\text{kPa}=1000\,\text{Pa}$.
- `ty-p-ilman-r`: Kaasuvakio $R$ puuttuu laskusta. Tilanyhtälö on $pV=nRT$, josta $p=\dfrac{nRT}{V}$.
- `ty-v-ei-paineen-muunnosta`: Paine on vielä kilopascaleina. Muunna se pascaleiksi: $1\,\text{kPa}=1000\,\text{Pa}$.
- `ty-v-ei-litroja`: Tulos on kuutiometreinä. Muunna se litroiksi: $1\,\text{m}^{3}=1000\,\text{L}$.
- `ty-v-ilman-r`: Kaasuvakio $R$ puuttuu laskusta. Tilanyhtälö on $pV=nRT$, josta $V=\dfrac{nRT}{p}$.
- `ty-n-ei-paineen-muunnosta`: Paine on vielä kilopascaleina. Muunna se pascaleiksi: $1\,\text{kPa}=1000\,\text{Pa}$.
- `ty-n-ei-litroja`: Tilavuus on vielä litroina. Muunna se kuutiometreiksi: $1\,\text{L}=0{,}001\,\text{m}^{3}$.
- `ty-n-ilman-r`: Kaasuvakio $R$ puuttuu laskusta. Tilanyhtälö on $pV=nRT$, josta $n=\dfrac{pV}{RT}$.

## 6. Kaasun tekemä työ (`fy9-r-kaasun-tyo`)

Kaappaukset: [390 px](fy9-r-kaasun-tyo-390.png) · [1280 px](fy9-r-kaasun-tyo-1280.png)

### Variantti `tyo-j`

**Tilanne**

- `ilmapallo`: Ilmapallo paisuu vakiopaineessa $ ⟨p⟩\,\text{kPa}$, ja sen tilavuus kasvaa $ ⟨dV⟩\,\text{L}$.
- `manta`: Sylinterissä oleva kaasu laajenee vakiopaineessa $ ⟨p⟩\,\text{kPa}$ ja työntää mäntää. Kaasun tilavuus kasvaa $ ⟨dV⟩\,\text{L}$.
- `sylinteri`: Kuumentunut kaasu laajenee männän takana vakiopaineessa $ ⟨p⟩\,\text{kPa}$. Tilavuus kasvaa $ ⟨dV⟩\,\text{L}$.

**Kysymys:** Laske laajenevan kaasun tekemä työ yksikössä $\text{J}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $p=⟨p⟩\,\text{kPa}$, $\Delta V=⟨dV⟩\,\text{L}$. Kysytty: kaasun tekemä työ $W$ yksikössä $\text{J}$.
2. **Periaate.** Kun kaasu laajenee vakiopaineessa, se tekee työtä ympäristöön; työ on paineen ja tilavuuden muutoksen tulo.
3. **Kaava.** $W=p\Delta V$
4. **Muunnokset.** Paine on kilopascaleina ja tilavuuden muutos litroina: $1\,\text{kPa}=1000\,\text{Pa}$ ja $1\,\text{L}=0{,}001\,\text{m}^{3}$, joten $p=⟨p⟩\cdot1000\,\text{Pa}$ ja $\Delta V=⟨dV⟩\cdot0{,}001\,\text{m}^{3}$.
5. **Sijoitus.** $W=⟨p⟩\cdot1000\,\text{Pa}\cdot⟨dV⟩\cdot0{,}001\,\text{m}^{3}$
6. **Vastaus.** $W=⟨a⟩\,\text{J}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $W/p=⟨a⟩\,\text{J}/(⟨p⟩\cdot1000\,\text{Pa})\approx⟨dV⟩\cdot0{,}001\,\text{m}^{3}$. Kun $1\,\text{kPa}\cdot1\,\text{L}=1\,\text{J}$, työ on kymmeniä tai satoja joulea, kun paine on satoja kilopascaleja ja tilavuus kasvaa alle litran tai muutaman litran.

### Variantti `tyo-kj`

**Tilanne**

- `hoyry`: Höyrykoneen sylinterissä höyry laajenee vakiopaineessa $ ⟨p⟩\,\text{kPa}$. Höyryn tilavuus kasvaa $ ⟨dV⟩\,\text{m}^{3}$.
- `kuumailma`: Suuren ilmapussin ilma laajenee ilmanpaineessa $ ⟨p⟩\,\text{kPa}$, ja sen tilavuus kasvaa $ ⟨dV⟩\,\text{m}^{3}$.
- `astia`: Kaasu laajenee männällä suljetussa astiassa vakiopaineessa $ ⟨p⟩\,\text{kPa}$. Tilavuus kasvaa $ ⟨dV⟩\,\text{m}^{3}$.

**Kysymys:** Laske laajenevan kaasun tekemä työ yksikössä $\text{kJ}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $p=⟨p⟩\,\text{kPa}$, $\Delta V=⟨dV⟩\,\text{m}^{3}$. Kysytty: kaasun tekemä työ $W$ yksikössä $\text{kJ}$.
2. **Periaate.** Kun kaasu laajenee vakiopaineessa, se tekee työtä ympäristöön; työ on paineen ja tilavuuden muutoksen tulo.
3. **Kaava.** $W=p\Delta V$
4. **Muunnokset.** Paine on kilopascaleina: $1\,\text{kPa}=1000\,\text{Pa}$, joten $p=⟨p⟩\cdot1000\,\text{Pa}$. Työ tulee jouleina, ja $1\,\text{kJ}=1000\,\text{J}$.
5. **Sijoitus.** $W=⟨p⟩\cdot1000\,\text{Pa}\cdot⟨dV⟩\,\text{m}^{3}$ jouleina; kilojouleina tulos on tämän tuhannesosa.
6. **Vastaus.** $W=⟨a⟩\,\text{kJ}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $W/\Delta V=⟨a⟩\cdot1000\,\text{J}/(⟨dV⟩\,\text{m}^{3})\approx⟨p⟩\cdot1000\,\text{Pa}$. Kilopascalin ja kuutiometrin tulo on kilojoule, joten suuruusluokka täsmää.

### Variantti `tyo-cm3`

**Tilanne**

- `ruisku`: Ruiskussa oleva kaasu laajenee vakiopaineessa $ ⟨p⟩\,\text{kPa}$ ja työntää mäntää. Tilavuus kasvaa $ ⟨dV⟩\,\text{cm}^{3}$.
- `manta`: Kaasu laajenee vakiopaineessa $ ⟨p⟩\,\text{kPa}$ ja työntää mäntää. Kaasun tilavuus kasvaa $ ⟨dV⟩\,\text{cm}^{3}$.
- `moottori`: Pienmoottorin sylinterissä kaasu laajenee vakiopaineessa $ ⟨p⟩\,\text{kPa}$. Tilavuus kasvaa $ ⟨dV⟩\,\text{cm}^{3}$.

**Kysymys:** Laske laajenevan kaasun tekemä työ yksikössä $\text{J}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $p=⟨p⟩\,\text{kPa}$, $\Delta V=⟨dV⟩\,\text{cm}^{3}$. Kysytty: kaasun tekemä työ $W$ yksikössä $\text{J}$.
2. **Periaate.** Kun kaasu laajenee vakiopaineessa, se tekee työtä ympäristöön; työ on paineen ja tilavuuden muutoksen tulo.
3. **Kaava.** $W=p\Delta V$
4. **Muunnokset.** Paine on kilopascaleina ja tilavuuden muutos kuutiosenttimetreinä: $1\,\text{kPa}=1000\,\text{Pa}$ ja $1\,\text{cm}^{3}=10^{-6}\,\text{m}^{3}$, joten $p=⟨p⟩\cdot1000\,\text{Pa}$ ja $\Delta V=⟨dV⟩\cdot10^{-6}\,\text{m}^{3}$.
5. **Sijoitus.** $W=⟨p⟩\cdot1000\,\text{Pa}\cdot⟨dV⟩\cdot10^{-6}\,\text{m}^{3}$
6. **Vastaus.** $W=⟨a⟩\,\text{J}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $W/p=⟨a⟩\,\text{J}/(⟨p⟩\cdot1000\,\text{Pa})\approx⟨dV⟩\cdot10^{-6}\,\text{m}^{3}$. Kuutiosenttimetri on pieni tilavuus, joten työ on joulesta muutamaan sataan jouleen.

### Variantti `tyo-dv`

**Tilanne**

- `ilmapallo`: Ilmapallo paisuu vakiopaineessa $ ⟨p⟩\,\text{kPa}$ ja ilma tekee työtä $ ⟨W⟩\,\text{J}$.
- `sylinteri`: Sylinterin kaasu laajenee vakiopaineessa $ ⟨p⟩\,\text{kPa}$ ja tekee työtä $ ⟨W⟩\,\text{J}$.
- `manta`: Kaasu työntää mäntää vakiopaineessa $ ⟨p⟩\,\text{kPa}$ ja tekee työtä $ ⟨W⟩\,\text{J}$.

**Kysymys:** Laske kaasun tilavuuden muutos yksikössä $\text{L}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $W=⟨W⟩\,\text{J}$, $p=⟨p⟩\,\text{kPa}$. Kysytty: tilavuuden muutos $\Delta V$ yksikössä $\text{L}$.
2. **Periaate.** Kun kaasu laajenee vakiopaineessa, työ on paineen ja tilavuuden muutoksen tulo; tilavuuden muutos saadaan jakamalla työ paineella.
3. **Kaava.** $W=p\Delta V$, josta $\Delta V=\dfrac{W}{p}$.
4. **Muunnokset.** Paine on kilopascaleina: $1\,\text{kPa}=1000\,\text{Pa}$, joten $p=⟨p⟩\cdot1000\,\text{Pa}$. Tilavuus tulee kuutiometreinä, ja $1\,\text{m}^{3}=1000\,\text{L}$.
5. **Sijoitus.** $\Delta V=\dfrac{ ⟨W⟩\,\text{J} }{ ⟨p⟩\cdot1000\,\text{Pa} }$ kuutiometreinä; litroina tulos on tämän tuhatkertainen.
6. **Vastaus.** $\Delta V=⟨a⟩\,\text{L}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $p\Delta V=⟨p⟩\cdot1000\,\text{Pa}\cdot⟨a⟩\cdot0{,}001\,\text{m}^{3}\approx⟨W⟩\,\text{J}$. Tilavuuden muutos on suoraan verrannollinen työhön ja kääntäen verrannollinen paineeseen: sadan kilopascalin paineessa yksi litra tuottaa noin sata joulea.

### Virhepalautteet

- `tyo-j-ei-litroja`: Tilavuuden muutos on vielä litroina. Muunna se kuutiometreiksi: $1\,\text{L}=0{,}001\,\text{m}^{3}$.
- `tyo-j-ei-kilopascaleja`: Paine on vielä kilopascaleina. Muunna se pascaleiksi: $1\,\text{kPa}=1000\,\text{Pa}$.
- `tyo-j-jako`: Työ on paineen ja tilavuuden muutoksen tulo, ei osamäärä: $W=p\Delta V$.
- `tyo-kj-joulina`: Tulos on jouleina. Jaa se luvulla $1000$, kun haluat kilojouleina: $1\,\text{kJ}=1000\,\text{J}$.
- `tyo-kj-ei-kilopascaleja`: Paine on vielä kilopascaleina. Muunna se pascaleiksi: $1\,\text{kPa}=1000\,\text{Pa}$, jolloin tulos on jouleina.
- `tyo-kj-jako`: Työ on paineen ja tilavuuden muutoksen tulo, ei osamäärä: $W=p\Delta V$.
- `tyo-cm3-ei-muunnoksia`: Tulos on yksikössä $\text{kPa}\cdot\text{cm}^{3}$, ei jouleina. Muunna paine pascaleiksi ($1\,\text{kPa}=1000\,\text{Pa}$) ja tilavuus kuutiometreiksi ($1\,\text{cm}^{3}=10^{-6}\,\text{m}^{3}$).
- `tyo-cm3-ei-kilopascaleja`: Paine on vielä kilopascaleina. Muunna se pascaleiksi: $1\,\text{kPa}=1000\,\text{Pa}$.
- `tyo-cm3-kuutiokerroin`: Kuutiosenttimetri ei ole $0{,}01\,\text{m}^{3}$. Tilavuuden muunnoskerroin on kuutio: $1\,\text{cm}^{3}=(0{,}01\,\text{m})^{3}=10^{-6}\,\text{m}^{3}$.
- `tyo-dv-ei-kilopascaleja`: Paine on vielä kilopascaleina. Muunna se pascaleiksi: $1\,\text{kPa}=1000\,\text{Pa}$.
- `tyo-dv-ei-litroja`: Tulos on kuutiometreinä. Muunna se litroiksi: $1\,\text{m}^{3}=1000\,\text{L}$.

## 7. Tilanyhtälö vakioainemäärälle (`fy9-r-kaasulaki-vakio`)

Kaappaukset: [390 px](fy9-r-kaasulaki-vakio-390.png) · [1280 px](fy9-r-kaasulaki-vakio-1280.png)

### Variantti `kl-isobaari-v`

**Tilanne**

- `ilmapallo`: Ilmapallo tuodaan kylmästä lämpimään. Sen tilavuus on aluksi $ ⟨va⟩\,\text{L}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Lämpimässä ilman lämpötila on $ ⟨tb⟩\,\text{K}$. Paine pysyy vakiona ja ilmamäärä ennallaan.
- `manta`: Sylinterissä on kaasua, jonka tilavuus on $ ⟨va⟩\,\text{L}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Kaasua lämmitetään männän liikkuessa vapaasti, kunnes lämpötila on $ ⟨tb⟩\,\text{K}$. Paine pysyy vakiona.
- `astia`: Joustavan kannen sulkemassa astiassa on ilmaa, jonka tilavuus on $ ⟨va⟩\,\text{L}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Astia lämmitetään lämpötilaan $ ⟨tb⟩\,\text{K}$ kannen liikkuessa vapaasti. Paine pysyy vakiona.

**Kysymys:** Laske kaasun tilavuus lämmityksen jälkeen yksikössä $\text{L}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $V_1=⟨va⟩\,\text{L}$, $T_1=⟨ta⟩\,\text{K}$, $T_2=⟨tb⟩\,\text{K}$. Kysytty: tilavuus $V_2$ yksikössä $\text{L}$.
2. **Periaate.** Suljetun kaasumäärän suure $\dfrac{pV}{T}$ pysyy vakiona. Kun paine pysyy vakiona, $\dfrac{V}{T}$ on vakio.
3. **Kaava.** $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$; kun $p_1=p_2$, saadaan $\dfrac{V_1}{T_1}=\dfrac{V_2}{T_2}$, josta $V_2=V_1\dfrac{T_2}{T_1}$.
4. **Muunnokset.** Ei tarvita: lämpötilat ovat jo kelvineinä, ja suhteessa samat yksiköt supistuvat.
5. **Sijoitus.** $V_2=⟨va⟩\,\text{L}\cdot\dfrac{ ⟨tb⟩\,\text{K} }{ ⟨ta⟩\,\text{K} }$
6. **Vastaus.** $V_2=⟨a⟩\,\text{L}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{V_2}{T_2}=\dfrac{ ⟨a⟩\,\text{L} }{ ⟨tb⟩\,\text{K} }\approx\dfrac{ ⟨va⟩\,\text{L} }{ ⟨ta⟩\,\text{K} }$. Lämpötila nousi, joten tilavuuden pitää kasvaa: $V_2>V_1$.

### Variantti `kl-isobaari-t`

**Tilanne**

- `ilmapallo`: Ilmapallon tilavuus on aluksi $ ⟨va⟩\,\text{L}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Pallo lämpenee, ja sen tilavuus kasvaa arvoon $ ⟨vb⟩\,\text{L}$. Paine pysyy vakiona ja ilmamäärä ennallaan.
- `manta`: Sylinterissä on kaasua, jonka tilavuus on $ ⟨va⟩\,\text{L}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Kaasua lämmitetään männän liikkuessa vapaasti, kunnes tilavuus on $ ⟨vb⟩\,\text{L}$. Paine pysyy vakiona.
- `sylinteri`: Kaasun tilavuus on $ ⟨va⟩\,\text{L}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Kaasu lämpenee vakiopaineessa ja laajenee tilavuuteen $ ⟨vb⟩\,\text{L}$.

**Kysymys:** Laske kaasun lämpötila lämmityksen jälkeen yksikössä $\text{K}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $V_1=⟨va⟩\,\text{L}$, $V_2=⟨vb⟩\,\text{L}$, $T_1=⟨ta⟩\,\text{K}$. Kysytty: lämpötila $T_2$ yksikössä $\text{K}$.
2. **Periaate.** Suljetun kaasumäärän suure $\dfrac{pV}{T}$ pysyy vakiona. Kun paine pysyy vakiona, $\dfrac{V}{T}$ on vakio.
3. **Kaava.** $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$; kun $p_1=p_2$, saadaan $\dfrac{V_1}{T_1}=\dfrac{V_2}{T_2}$, josta $T_2=T_1\dfrac{V_2}{V_1}$.
4. **Muunnokset.** Ei tarvita: lämpötilat ovat jo kelvineinä, ja suhteessa samat yksiköt supistuvat.
5. **Sijoitus.** $T_2=⟨ta⟩\,\text{K}\cdot\dfrac{ ⟨vb⟩\,\text{L} }{ ⟨va⟩\,\text{L} }$
6. **Vastaus.** $T_2=⟨a⟩\,\text{K}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{V_2}{T_2}=\dfrac{ ⟨vb⟩\,\text{L} }{ ⟨a⟩\,\text{K} }\approx\dfrac{ ⟨va⟩\,\text{L} }{ ⟨ta⟩\,\text{K} }$. Tilavuus kasvoi, joten lämpötilan pitää nousta: $T_2>T_1$.

### Variantti `kl-isokoori-p`

**Tilanne**

- `pullo`: Jäykässä kaasupullossa on kaasua, jonka paine on $ ⟨pa⟩\,\text{kPa}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Pullo lämpenee lämpötilaan $ ⟨tb⟩\,\text{K}$. Pullon tilavuus ja kaasun määrä pysyvät ennallaan.
- `rengas`: Auton renkaassa on ilmaa, jonka kokonaispaine (ilmanpaine mukaan lukien) on $ ⟨pa⟩\,\text{kPa}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Ajossa ilma lämpenee lämpötilaan $ ⟨tb⟩\,\text{K}$. Renkaan tilavuuden oletetaan pysyvän vakiona.
- `astia`: Suljetussa jäykässä astiassa on kaasua, jonka paine on $ ⟨pa⟩\,\text{kPa}$ ja lämpötila $ ⟨ta⟩\,\text{K}$. Astiaa kuumennetaan, kunnes kaasun lämpötila on $ ⟨tb⟩\,\text{K}$. Tilavuus ja kaasun määrä pysyvät ennallaan.

**Kysymys:** Laske kaasun paine lämpenemisen jälkeen yksikössä $\text{kPa}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $p_1=⟨pa⟩\,\text{kPa}$, $T_1=⟨ta⟩\,\text{K}$, $T_2=⟨tb⟩\,\text{K}$. Kysytty: paine $p_2$ yksikössä $\text{kPa}$.
2. **Periaate.** Suljetun kaasumäärän suure $\dfrac{pV}{T}$ pysyy vakiona. Kun tilavuus pysyy vakiona, $\dfrac{p}{T}$ on vakio.
3. **Kaava.** $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$; kun $V_1=V_2$, saadaan $\dfrac{p_1}{T_1}=\dfrac{p_2}{T_2}$, josta $p_2=p_1\dfrac{T_2}{T_1}$.
4. **Muunnokset.** Ei tarvita: lämpötilat ovat jo kelvineinä, ja suhteessa samat yksiköt supistuvat.
5. **Sijoitus.** $p_2=⟨pa⟩\,\text{kPa}\cdot\dfrac{ ⟨tb⟩\,\text{K} }{ ⟨ta⟩\,\text{K} }$
6. **Vastaus.** $p_2=⟨a⟩\,\text{kPa}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{p_2}{T_2}=\dfrac{ ⟨a⟩\,\text{kPa} }{ ⟨tb⟩\,\text{K} }\approx\dfrac{ ⟨pa⟩\,\text{kPa} }{ ⟨ta⟩\,\text{K} }$. Lämpötila nousi, joten paineen pitää kasvaa: $p_2>p_1$.

### Variantti `kl-isoterminen-p`

**Tilanne**

- `pumppu`: Polkupyöräpumpun sylinterissä on ilmaa, jonka paine on $ ⟨pa⟩\,\text{kPa}$ ja tilavuus $ ⟨va⟩\,\text{L}$. Mäntää painetaan niin hitaasti, että lämpötila pysyy vakiona, kunnes tilavuus on $ ⟨vb⟩\,\text{L}$.
- `astia`: Männällä suljetussa astiassa on ilmaa, jonka paine on $ ⟨pa⟩\,\text{kPa}$ ja tilavuus $ ⟨va⟩\,\text{L}$. Mäntää painetaan hitaasti lämpötilan pysyessä vakiona, kunnes tilavuus on $ ⟨vb⟩\,\text{L}$.
- `manta`: Sylinterissä oleva kaasu, jonka paine on $ ⟨pa⟩\,\text{kPa}$ ja tilavuus $ ⟨va⟩\,\text{L}$, laajenee hitaasti lämpötilan pysyessä vakiona tilavuuteen $ ⟨vb⟩\,\text{L}$.

**Kysymys:** Laske kaasun paine lopussa yksikössä $\text{kPa}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $p_1=⟨pa⟩\,\text{kPa}$, $V_1=⟨va⟩\,\text{L}$, $V_2=⟨vb⟩\,\text{L}$. Kysytty: paine $p_2$ yksikössä $\text{kPa}$.
2. **Periaate.** Suljetun kaasumäärän suure $\dfrac{pV}{T}$ pysyy vakiona. Kun lämpötila pysyy vakiona, $pV$ on vakio.
3. **Kaava.** $\dfrac{p_1V_1}{T_1}=\dfrac{p_2V_2}{T_2}$; kun $T_1=T_2$, saadaan $p_1V_1=p_2V_2$, josta $p_2=p_1\dfrac{V_1}{V_2}$.
4. **Muunnokset.** Ei tarvita: paineet ovat samassa yksikössä ja tilavuudet samassa yksikössä, joten ne supistuvat suhteessa. Lämpötilaa ei tarvita, koska se pysyy vakiona.
5. **Sijoitus.** $p_2=⟨pa⟩\,\text{kPa}\cdot\dfrac{ ⟨va⟩\,\text{L} }{ ⟨vb⟩\,\text{L} }$
6. **Vastaus.** $p_2=⟨a⟩\,\text{kPa}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $p_2V_2=⟨a⟩\,\text{kPa}\cdot⟨vb⟩\,\text{L}\approx⟨pa⟩\,\text{kPa}\cdot⟨va⟩\,\text{L}$. Kun tilavuus pienenee, paineen pitää kasvaa, ja kun tilavuus kasvaa, paineen pitää pienentyä.

### Virhepalautteet

- `kl-isobaari-v-kaanteinen`: Suhde on väärin päin. Vakiopaineessa tilavuus on suoraan verrannollinen lämpötilaan, joten $V_2=V_1\cdot\dfrac{T_2}{T_1}$.
- `kl-isobaari-v-erotus`: Lämpötilan muutosta ei lisätä tilavuuteen. Tilavuus kerrotaan lämpötilojen suhteella: $V_2=V_1\cdot\dfrac{T_2}{T_1}$.
- `kl-isobaari-t-kaanteinen`: Suhde on väärin päin. Vakiopaineessa lämpötila on suoraan verrannollinen tilavuuteen, joten $T_2=T_1\cdot\dfrac{V_2}{V_1}$.
- `kl-isobaari-t-erotus`: Tilavuuden muutosta ei lisätä lämpötilaan. Lämpötila kerrotaan tilavuuksien suhteella: $T_2=T_1\cdot\dfrac{V_2}{V_1}$.
- `kl-isokoori-p-kaanteinen`: Suhde on väärin päin. Vakiotilavuudessa paine on suoraan verrannollinen lämpötilaan, joten $p_2=p_1\cdot\dfrac{T_2}{T_1}$.
- `kl-isoterminen-p-suora`: Suhde on väärin päin. Vakiolämpötilassa paine on kääntäen verrannollinen tilavuuteen: kun tilavuus pienenee, paine kasvaa. Siksi $p_2=p_1\cdot\dfrac{V_1}{V_2}$.

## 8. Painovoima (`fy9-r-painovoima`)

Kaappaukset: [390 px](fy9-r-painovoima-390.png) · [1280 px](fy9-r-painovoima-1280.png)

### Variantti `g-kg`

**Tilanne**

- `kirja`: Paksun kirjan massa on $⟨m⟩\,\text{kg}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `reppu`: Koululaisen reppu on täynnä kirjoja, ja sen massa on $⟨m⟩\,\text{kg}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `pyora`: Polkupyörän massa on $⟨m⟩\,\text{kg}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske painovoima yksikössä $\text{N}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m=⟨m⟩\,\text{kg}$, $g=⟨g⟩\,\text{m/s}^{2}$. Kysytty: painovoima $G$ yksikössä $\text{N}$.
2. **Periaate.** Painovoima eli paino $G$ on Maan kappaleeseen kohdistama voima. Se on suoraan verrannollinen massaan: jokaista kilogrammaa kohti se on $g$ newtonia.
3. **Kaava.** $G=mg$
4. **Muunnokset.** Ei tarvita: massa on kilogrammoina.
5. **Sijoitus.** $G=⟨m⟩\,\text{kg}\cdot⟨g⟩\,\text{m/s}^{2}$
6. **Vastaus.** $G=⟨a⟩\,\text{N}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{G}{m}=\dfrac{ ⟨a⟩\,\text{N} }{ ⟨m⟩\,\text{kg} }\approx⟨g⟩\,\text{m/s}^{2}$, mikä on putoamiskiihtyvyyden arvo.

### Variantti `g-g`

**Tilanne**

- `omena`: Omenan massa on $⟨m⟩\,\text{g}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `puhelin`: Älypuhelimen massa on $⟨m⟩\,\text{g}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `kirja`: Vihkon ja oppikirjan yhteismassa on $⟨m⟩\,\text{g}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske painovoima yksikössä $\text{N}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m=⟨m⟩\,\text{g}$, $g=⟨g⟩\,\text{m/s}^{2}$. Kysytty: painovoima $G$ yksikössä $\text{N}$.
2. **Periaate.** Painovoima eli paino $G$ on Maan kappaleeseen kohdistama voima. Se on suoraan verrannollinen massaan: jokaista kilogrammaa kohti se on $g$ newtonia.
3. **Kaava.** $G=mg$
4. **Muunnokset.** Massa on grammoina, mutta kaavassa tarvitaan kilogrammoja: $1\,\text{g}=0{,}001\,\text{kg}$, joten $m=⟨m⟩\cdot0{,}001\,\text{kg}$.
5. **Sijoitus.** $G=⟨m⟩\cdot0{,}001\,\text{kg}\cdot⟨g⟩\,\text{m/s}^{2}$
6. **Vastaus.** $G=⟨a⟩\,\text{N}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{G}{m}=\dfrac{ ⟨a⟩\,\text{N} }{ ⟨m⟩\cdot0{,}001\,\text{kg} }\approx⟨g⟩\,\text{m/s}^{2}$. Pieni esine painaa korkeintaan noin $10\,\text{N}$.

### Variantti `g-kn`

**Tilanne**

- `henkiloauto`: Henkilöauton massa on $⟨m⟩\,\text{t}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `linja`: Linja-auton massa on $⟨m⟩\,\text{t}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `kuorma`: Kuormatun kuorma-auton massa on $⟨m⟩\,\text{t}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske painovoima yksikössä $\text{kN}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m=⟨m⟩\,\text{t}$, $g=⟨g⟩\,\text{m/s}^{2}$. Kysytty: painovoima $G$ yksikössä $\text{kN}$.
2. **Periaate.** Painovoima eli paino $G$ on Maan kappaleeseen kohdistama voima. Se on suoraan verrannollinen massaan: jokaista kilogrammaa kohti se on $g$ newtonia.
3. **Kaava.** $G=mg$
4. **Muunnokset.** Massa on tonneina ja tulos halutaan kilonewtoneina: $1\,\text{t}=1000\,\text{kg}$ ja $1\,\text{kN}=1000\,\text{N}$.
5. **Sijoitus.** $G=⟨m⟩\cdot1000\,\text{kg}\cdot⟨g⟩\,\text{m/s}^{2}\cdot\dfrac{1\,\text{kN}}{1000\,\text{N}}$
6. **Vastaus.** $G=⟨a⟩\,\text{kN}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{ ⟨a⟩\cdot1000\,\text{N} }{ ⟨m⟩\cdot1000\,\text{kg} }\approx⟨g⟩\,\text{m/s}^{2}$. Yhden tonnin massaisen kappaleen paino on noin $10\,\text{kN}$.

### Variantti `g-massa`

**Tilanne**

- `kassi`: Ostoskassiin kohdistuva painovoima on $⟨G⟩\,\text{N}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `ihminen`: Ihmiseen kohdistuva painovoima on $⟨G⟩\,\text{N}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.
- `kirja`: Kirjaan kohdistuva painovoima on $⟨G⟩\,\text{N}$. Putoamiskiihtyvyys on $g=⟨g⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske massa yksikössä $\text{kg}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $G=⟨G⟩\,\text{N}$, $g=⟨g⟩\,\text{m/s}^{2}$. Kysytty: massa $m$ yksikössä $\text{kg}$.
2. **Periaate.** Painovoima eli paino $G$ on suoraan verrannollinen massaan: $G=mg$. Kun paino tunnetaan, massa saadaan jakamalla paino putoamiskiihtyvyydellä.
3. **Kaava.** $G=mg\ \Rightarrow\ m=\dfrac{G}{g}$
4. **Muunnokset.** Ei tarvita: painovoima on newtoneina.
5. **Sijoitus.** $m=\dfrac{ ⟨G⟩\,\text{N} }{ ⟨g⟩\,\text{m/s}^{2} }$
6. **Vastaus.** $m=⟨a⟩\,\text{kg}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $mg=⟨a⟩\,\text{kg}\cdot⟨g⟩\,\text{m/s}^{2}\approx⟨G⟩\,\text{N}$, mikä on annettu painovoima.

### Virhepalautteet

- `g-kg-ilman-g`: Putoamiskiihtyvyys $g$ puuttuu laskusta. Painovoima on $G=mg$, ei pelkkä massan lukuarvo.
- `g-kg-jaettu`: Massaa ei jaeta putoamiskiihtyvyydellä. Painovoima on massan ja $g$:n tulo: $G=mg$.
- `g-g-ei-muunnosta`: Massa on vielä grammoina. Muunna se kilogrammoiksi: $1\,\text{g}=0{,}001\,\text{kg}$.
- `g-g-ilman-g`: Putoamiskiihtyvyys $g$ puuttuu laskusta. Painovoima on $G=mg$, ei pelkkä massa kilogrammoina.
- `g-g-jaettu`: Massaa ei jaeta putoamiskiihtyvyydellä. Painovoima on massan ja $g$:n tulo: $G=mg$.
- `g-kn-ei-kn`: Tulos on newtoneina. Kun vastaus halutaan kilonewtoneina, jaa tuhannella: $1\,\text{kN}=1000\,\text{N}$.
- `g-kn-t-kg`: Tonni on $1000\,\text{kg}$, ei $1\,\text{kg}$. Massa pitää muuntaa kilogrammoiksi ennen laskua: $1\,\text{t}=1000\,\text{kg}$.
- `g-kn-ilman-g`: Putoamiskiihtyvyys $g$ puuttuu laskusta. Painovoima on $G=mg$, ei pelkkä massa tonneina.
- `g-massa-kerrottu`: Massa saadaan jakamalla painovoima luvulla $g$, ei kertomalla: $G=mg$, joten $m=G/g$.
- `g-massa-ilman-g`: Painovoima ja massa eivät ole sama luku. Jaa painovoima putoamiskiihtyvyydellä: $m=G/g$.

## 9. Newtonin II laki (`fy9-r-newton2`)

Kaappaukset: [390 px](fy9-r-newton2-390.png) · [1280 px](fy9-r-newton2-1280.png)

### Variantti `n2-f`

**Tilanne**

- `karry`: Ostoskärryn massa on $⟨m⟩\,\text{kg}$ ja se kiihtyy tasaisella lattialla kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.
- `pyora`: Pyöräilijän ja pyörän yhteismassa on $⟨m⟩\,\text{kg}$ ja hän lähtee liikkeelle kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.
- `juoksija`: Juoksijan massa on $⟨m⟩\,\text{kg}$ ja hän kiihdyttää lähdössä kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske kokonaisvoima yksikössä $\text{N}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m=⟨m⟩\,\text{kg}$, $a=⟨ak⟩\,\text{m/s}^{2}$. Kysytty: kokonaisvoima $\Sigma F$ yksikössä $\text{N}$.
2. **Periaate.** Newtonin II lain mukaan kappaleeseen vaikuttava kokonaisvoima on massan ja kiihtyvyyden tulo. Kokonaisvoima on kaikkien kappaleeseen vaikuttavien voimien summa.
3. **Kaava.** $\Sigma F=ma$
4. **Muunnokset.** Ei tarvita: massa on kilogrammoina ja kiihtyvyys yksikössä $\text{m/s}^{2}$.
5. **Sijoitus.** $\Sigma F=⟨m⟩\,\text{kg}\cdot⟨ak⟩\,\text{m/s}^{2}$
6. **Vastaus.** $\Sigma F=⟨a⟩\,\text{N}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{\Sigma F}{m}=\dfrac{ ⟨a⟩\,\text{N} }{ ⟨m⟩\,\text{kg} }\approx⟨ak⟩\,\text{m/s}^{2}$. Kokonaisvoima on pienempi kuin saman massan paino, koska kiihtyvyys on pienempi kuin $g$.

### Variantti `n2-a`

**Tilanne**

- `karry`: Ostoskärryn massa on $⟨m⟩\,\text{kg}$ ja siihen vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ liikkeen suuntaan.
- `pyora`: Pyöräilijän ja pyörän yhteismassa on $⟨m⟩\,\text{kg}$ ja heihin vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ liikkeen suuntaan.
- `kelkka`: Lapsen ja kelkan yhteismassa on $⟨m⟩\,\text{kg}$ ja heihin vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ liikkeen suuntaan.

**Kysymys:** Laske kiihtyvyys yksikössä $\text{m/s}^{2}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\Sigma F=⟨fk⟩\,\text{N}$, $m=⟨m⟩\,\text{kg}$. Kysytty: kiihtyvyys $a$ yksikössä $\text{m/s}^{2}$.
2. **Periaate.** Newtonin II lain mukaan kiihtyvyys on kokonaisvoiman ja massan osamäärä: mitä suurempi kokonaisvoima, sitä suurempi kiihtyvyys, ja mitä suurempi massa, sitä pienempi kiihtyvyys.
3. **Kaava.** $\Sigma F=ma\ \Rightarrow\ a=\dfrac{\Sigma F}{m}$
4. **Muunnokset.** Ei tarvita: voima on newtoneina ja massa kilogrammoina.
5. **Sijoitus.** $a=\dfrac{ ⟨fk⟩\,\text{N} }{ ⟨m⟩\,\text{kg} }$
6. **Vastaus.** $a=⟨a⟩\,\text{m/s}^{2}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $ma=⟨m⟩\,\text{kg}\cdot⟨a⟩\,\text{m/s}^{2}\approx⟨fk⟩\,\text{N}$, mikä on annettu kokonaisvoima. Kiihtyvyys on pienempi kuin $g$.

### Variantti `n2-m`

**Tilanne**

- `karry`: Ostoskärryyn vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ ja kärry kiihtyy kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.
- `pyora`: Pyöräilijään ja pyörään vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ ja he kiihtyvät kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.
- `kelkka`: Lapseen ja kelkkaan vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ ja he kiihtyvät kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske kappaleen massa yksikössä $\text{kg}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\Sigma F=⟨fk⟩\,\text{N}$, $a=⟨ak⟩\,\text{m/s}^{2}$. Kysytty: massa $m$ yksikössä $\text{kg}$.
2. **Periaate.** Newtonin II lain mukaan $\Sigma F=ma$. Kun kokonaisvoima ja kiihtyvyys tunnetaan, massa saadaan jakamalla kokonaisvoima kiihtyvyydellä.
3. **Kaava.** $\Sigma F=ma\ \Rightarrow\ m=\dfrac{\Sigma F}{a}$
4. **Muunnokset.** Ei tarvita: voima on newtoneina ja kiihtyvyys yksikössä $\text{m/s}^{2}$.
5. **Sijoitus.** $m=\dfrac{ ⟨fk⟩\,\text{N} }{ ⟨ak⟩\,\text{m/s}^{2} }$
6. **Vastaus.** $m=⟨a⟩\,\text{kg}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $ma=⟨a⟩\,\text{kg}\cdot⟨ak⟩\,\text{m/s}^{2}\approx⟨fk⟩\,\text{N}$, mikä on annettu kokonaisvoima.

### Variantti `n2-kn`

**Tilanne**

- `auto`: Henkilöauton massa on $⟨m⟩\,\text{t}$ ja se kiihtyy kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.
- `kuorma`: Kuormatun kuorma-auton massa on $⟨m⟩\,\text{t}$ ja se kiihtyy kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.
- `juna`: Junan massa on $⟨m⟩\,\text{t}$ ja se kiihtyy kiihtyvyydellä $⟨ak⟩\,\text{m/s}^{2}$.

**Kysymys:** Laske kokonaisvoima yksikössä $\text{kN}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m=⟨m⟩\,\text{t}$, $a=⟨ak⟩\,\text{m/s}^{2}$. Kysytty: kokonaisvoima $\Sigma F$ yksikössä $\text{kN}$.
2. **Periaate.** Newtonin II lain mukaan kappaleeseen vaikuttava kokonaisvoima on massan ja kiihtyvyyden tulo. Kokonaisvoima on kaikkien kappaleeseen vaikuttavien voimien summa.
3. **Kaava.** $\Sigma F=ma$
4. **Muunnokset.** Massa on tonneina ja tulos halutaan kilonewtoneina: $1\,\text{t}=1000\,\text{kg}$ ja $1\,\text{kN}=1000\,\text{N}$.
5. **Sijoitus.** $\Sigma F=⟨m⟩\cdot1000\,\text{kg}\cdot⟨ak⟩\,\text{m/s}^{2}\cdot\dfrac{1\,\text{kN}}{1000\,\text{N}}$
6. **Vastaus.** $\Sigma F=⟨a⟩\,\text{kN}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $\dfrac{ ⟨a⟩\cdot1000\,\text{N} }{ ⟨m⟩\cdot1000\,\text{kg} }\approx⟨ak⟩\,\text{m/s}^{2}$. Kokonaisvoima on pienempi kuin saman kappaleen paino, koska kiihtyvyys on pienempi kuin $g$.

### Virhepalautteet

- `n2-f-summa`: Massan ja kiihtyvyyden summa ei ole voima. Newtonin II laki on $\Sigma F=ma$: kerro massa kiihtyvyydellä.
- `n2-f-jaettu`: Massaa ei jaeta kiihtyvyydellä. Kokonaisvoima on massan ja kiihtyvyyden tulo: $\Sigma F=ma$.
- `n2-f-kaanteinen`: Kiihtyvyyttä ei jaeta massalla, kun lasketaan voimaa. Kokonaisvoima on massan ja kiihtyvyyden tulo: $\Sigma F=ma$.
- `n2-a-kerrottu`: Voimaa ei kerrota massalla. Kiihtyvyys saadaan jakamalla kokonaisvoima massalla: $a=\Sigma F/m$.
- `n2-a-kaanteinen`: Jakolasku meni väärin päin. Kiihtyvyys on kokonaisvoima jaettuna massalla, ei massa jaettuna voimalla: $a=\Sigma F/m$.
- `n2-m-kerrottu`: Voimaa ei kerrota kiihtyvyydellä. Massa saadaan jakamalla kokonaisvoima kiihtyvyydellä: $m=\Sigma F/a$.
- `n2-m-kaanteinen`: Jakolasku meni väärin päin. Massa on kokonaisvoima jaettuna kiihtyvyydellä, ei kiihtyvyys jaettuna voimalla: $m=\Sigma F/a$.
- `n2-kn-ei-kn`: Tulos on newtoneina. Kun vastaus halutaan kilonewtoneina, jaa tuhannella: $1\,\text{kN}=1000\,\text{N}$.
- `n2-kn-t-kg`: Tonni on $1000\,\text{kg}$, ei $1\,\text{kg}$. Massa pitää muuntaa kilogrammoiksi ennen laskua: $1\,\text{t}=1000\,\text{kg}$.

## 10. Kokonaisvoima samalla suoralla (`fy9-r-resultantti`)

Kaappaukset: [390 px](fy9-r-resultantti-390.png) · [1280 px](fy9-r-resultantti-1280.png)

### Variantti `res-n`

**Tilanne**

- `laatikko`: Laatikkoa työnnetään vaakasuoraan lattialla voimalla $⟨f1⟩\,\text{N}$ oikealle. Liukukitka vastustaa liikettä voimalla $⟨f2⟩\,\text{N}$ vasemmalle. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.
- `lapset`: Kaksi lasta vetää samaa köyttä vastakkaisiin suuntiin. Toinen vetää voimalla $⟨f1⟩\,\text{N}$ oikealle ja toinen voimalla $⟨f2⟩\,\text{N}$ vasemmalle. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.
- `kelkka`: Kelkkaa vedetään lumella voimalla $⟨f1⟩\,\text{N}$ eteenpäin. Kitka ja ilmanvastus vastustavat liikettä yhteensä voimalla $⟨f2⟩\,\text{N}$ taaksepäin. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.

**Kysymys:** Laske kokonaisvoiman suuruus yksikössä $\text{N}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F_1=⟨f1⟩\,\text{N}$, $F_2=⟨f2⟩\,\text{N}$. Kysytty: kokonaisvoiman suuruus $\Sigma F$ yksikössä $\text{N}$.
2. **Periaate.** Kun kaksi voimaa vaikuttaa samalla suoralla vastakkaisiin suuntiin, kokonaisvoiman suuruus on suurempi voima miinus pienempi voima. Kokonaisvoima on suuremman voiman suuntainen.
3. **Kaava.** $\Sigma F=F_1-F_2$
4. **Muunnokset.** Ei tarvita: kaikki voimat ovat newtoneina.
5. **Sijoitus.** $\Sigma F=⟨f1⟩\,\text{N}-⟨f2⟩\,\text{N}$
6. **Vastaus.** $\Sigma F=⟨a⟩\,\text{N}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: kokonaisvoima $⟨a⟩\,\text{N}$ on pienempi kuin suurempi voima $⟨f1⟩\,\text{N}$, koska vastakkainen voima heikentää sitä, ja $ ⟨a⟩\,\text{N}+⟨f2⟩\,\text{N}=⟨f1⟩\,\text{N}$.

### Variantti `res-kn`

**Tilanne**

- `kuorma`: Tie työntää kuorma-autoa vetopyörien kautta eteenpäin voimalla $⟨f1⟩\,\text{kN}$. Vierintävastus ja ilmanvastus vastustavat liikettä yhteensä voimalla $⟨f2⟩\,\text{kN}$ taaksepäin. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.
- `hinaaja`: Hinaaja vetää proomua eteenpäin voimalla $⟨f1⟩\,\text{kN}$. Veden vastus vastustaa liikettä voimalla $⟨f2⟩\,\text{kN}$ taaksepäin. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.
- `traktori`: Traktori vetää perävaunua eteenpäin voimalla $⟨f1⟩\,\text{kN}$. Vastusvoimat vastustavat liikettä yhteensä voimalla $⟨f2⟩\,\text{kN}$ taaksepäin. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.

**Kysymys:** Laske kokonaisvoiman suuruus yksikössä $\text{kN}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F_1=⟨f1⟩\,\text{kN}$, $F_2=⟨f2⟩\,\text{kN}$. Kysytty: kokonaisvoiman suuruus $\Sigma F$ yksikössä $\text{kN}$.
2. **Periaate.** Kun kaksi voimaa vaikuttaa samalla suoralla vastakkaisiin suuntiin, kokonaisvoiman suuruus on suurempi voima miinus pienempi voima. Kokonaisvoima on suuremman voiman suuntainen.
3. **Kaava.** $\Sigma F=F_1-F_2$
4. **Muunnokset.** Ei tarvita: molemmat voimat ovat kilonewtoneina ja vastaus halutaan kilonewtoneina.
5. **Sijoitus.** $\Sigma F=⟨f1⟩\,\text{kN}-⟨f2⟩\,\text{kN}$
6. **Vastaus.** $\Sigma F=⟨a⟩\,\text{kN}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: kokonaisvoima $⟨a⟩\,\text{kN}$ on pienempi kuin suurempi voima $⟨f1⟩\,\text{kN}$, koska vastakkainen voima heikentää sitä, ja $ ⟨a⟩\,\text{kN}+⟨f2⟩\,\text{kN}=⟨f1⟩\,\text{kN}$.

### Variantti `res-sama`

**Tilanne**

- `lapset`: Kaksi lasta työntää samaa laatikkoa samaan suuntaan. Toinen työntää voimalla $⟨f1⟩\,\text{N}$ ja toinen voimalla $⟨f2⟩\,\text{N}$. Muut voimat kumoavat toisensa.
- `kaverit`: Kaksi ystävää vetää samaa rekeä samaan suuntaan. Toinen vetää voimalla $⟨f1⟩\,\text{N}$ ja toinen voimalla $⟨f2⟩\,\text{N}$. Muut voimat kumoavat toisensa.
- `kelkka`: Kelkkaa vedetään eteenpäin voimalla $⟨f1⟩\,\text{N}$ ja samalla työnnetään takaa eteenpäin voimalla $⟨f2⟩\,\text{N}$. Muut voimat kumoavat toisensa.

**Kysymys:** Laske näiden kahden voiman kokonaisvoiman suuruus yksikössä $\text{N}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F_1=⟨f1⟩\,\text{N}$, $F_2=⟨f2⟩\,\text{N}$. Kysytty: kokonaisvoiman suuruus $\Sigma F$ yksikössä $\text{N}$.
2. **Periaate.** Kun kaksi voimaa vaikuttaa samalla suoralla samaan suuntaan, voimat vahvistavat toisiaan ja kokonaisvoima on voimien summa. Se on voimien suuntainen.
3. **Kaava.** $\Sigma F=F_1+F_2$
4. **Muunnokset.** Ei tarvita: kaikki voimat ovat newtoneina.
5. **Sijoitus.** $\Sigma F=⟨f1⟩\,\text{N}+⟨f2⟩\,\text{N}$
6. **Vastaus.** $\Sigma F=⟨a⟩\,\text{N}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: kokonaisvoima $⟨a⟩\,\text{N}$ on suurempi kuin kumpikaan voima yksin, mikä sopii voimiin, jotka vaikuttavat samaan suuntaan.

### Variantti `res-tuntematon`

**Tilanne**

- `laatikko`: Laatikkoa työnnetään lattialla voimalla $⟨f1⟩\,\text{N}$ oikealle. Liukukitka vaikuttaa vasemmalle. Laatikkoon vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ oikealle. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.
- `karry`: Kauppakärryä työnnetään lattialla voimalla $⟨f1⟩\,\text{N}$ eteenpäin. Vastusvoimat vaikuttavat taaksepäin. Kärryyn vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ eteenpäin. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.
- `kelkka`: Kelkkaa vedetään lumella voimalla $⟨f1⟩\,\text{N}$ eteenpäin. Kitka ja ilmanvastus vaikuttavat taaksepäin. Kelkkaan vaikuttava kokonaisvoima on $⟨fk⟩\,\text{N}$ eteenpäin. Merkitään ensimmäistä voimaa $F_1$ ja vastakkaista voimaa $F_2$. Valitaan voiman $F_1$ suunta positiiviseksi.

**Kysymys:** Laske vastakkaiseen suuntaan vaikuttavan voiman $F_2$ suuruus yksikössä $\text{N}$.

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $F_1=⟨f1⟩\,\text{N}$, $\Sigma F=⟨fk⟩\,\text{N}$. Kysytty: vastakkaisen voiman suuruus $F_2$ yksikössä $\text{N}$.
2. **Periaate.** Kun kaksi voimaa vaikuttaa samalla suoralla vastakkaisiin suuntiin, kokonaisvoima on suurempi voima miinus pienempi voima. Kun kokonaisvoima ja suurempi voima tunnetaan, pienempi voima saadaan vähentämällä kokonaisvoima suuremmasta voimasta.
3. **Kaava.** $\Sigma F=F_1-F_2\ \Rightarrow\ F_2=F_1-\Sigma F$
4. **Muunnokset.** Ei tarvita: kaikki voimat ovat newtoneina.
5. **Sijoitus.** $F_2=⟨f1⟩\,\text{N}-⟨fk⟩\,\text{N}$
6. **Vastaus.** $F_2=⟨a⟩\,\text{N}$. Annetuissa arvoissa on ⟨sn⟩ merkitsevää numeroa, joten vastauksessa on ⟨sn⟩.
7. **Järkevyys.** Tarkistus: $F_1-F_2=⟨f1⟩\,\text{N}-⟨a⟩\,\text{N}=⟨fk⟩\,\text{N}$, mikä on annettu kokonaisvoima. Vastakkainen voima on pienempi kuin $F_1$, koska kokonaisvoima on $F_1$:n suuntainen.

### Virhepalautteet

- `res-n-summa`: Vastakkaisten voimien suuruuksia ei lasketa yhteen. Kun voimat vaikuttavat vastakkaisiin suuntiin, vähennä pienempi voima suuremmasta: $\Sigma F=F_1-F_2$.
- `res-n-vain-f1`: Vastakkainen voima $F_2$ puuttuu laskusta. Kokonaisvoima on molempien voimien vaikutus yhdessä: $\Sigma F=F_1-F_2$.
- `res-kn-summa`: Vastakkaisten voimien suuruuksia ei lasketa yhteen. Kun voimat vaikuttavat vastakkaisiin suuntiin, vähennä pienempi voima suuremmasta: $\Sigma F=F_1-F_2$.
- `res-kn-vain-f1`: Vastakkainen voima $F_2$ puuttuu laskusta. Kokonaisvoima on molempien voimien vaikutus yhdessä: $\Sigma F=F_1-F_2$.
- `res-sama-vain-f1`: Toinen voima puuttuu laskusta. Kun voimat vaikuttavat samaan suuntaan, molemmat lasketaan mukaan: $\Sigma F=F_1+F_2$.
- `res-tuntematon-summa`: Kokonaisvoima on pienempi kuin $F_1$, joten $F_2$ ei voi olla summa. Ratkaise yhtälöstä $\Sigma F=F_1-F_2$: $F_2=F_1-\Sigma F$.
- `res-tuntematon-vain-f1`: Kokonaisvoima puuttuu laskusta. Vastakkainen voima on se osa $F_1$:stä, joka ei tule kokonaisvoimaksi: $F_2=F_1-\Sigma F$.
