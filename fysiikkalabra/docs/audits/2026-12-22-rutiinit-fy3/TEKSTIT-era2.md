# FY3:n rutiiniharjoitukset, erä 2: tekstit hyväksyttäväksi (työjono 103.3)

Neljä pohjaa, kolme kieltä. Jokaisesta variantista näytetään yksi generaattorin poimima esimerkki. Tiede-, pedagogiikka- ja ulkoasukatselmointi: kaikki neljä PASS.

## 1. Loppulämpötila sekoituksessa (`fy3-r-sekoitus`)

### Variantti `loppu`, vastaus 16,4 °C

![kuva](../../../assets/pics/fy3/rutiini-ominaislampokapasiteetit.png)

Virhearvot: `keskiarvo` 47,7; `massat` 36,3

**suomi** · Loppulämpötila sekoituksessa

Rautakappale, jonka massa on $m_1=0{,}352\,\text{kg}$ ja lämpötila $82{,}5\,{}^\circ\text{C}$, upotetaan veteen. Veden massa on $m_2=0{,}692\,\text{kg}$ ja lämpötila $12{,}8\,{}^\circ\text{C}$. Lämpöhäviöitä ei oteta huomioon. Mikä on loppulämpötila? Lue ominaislämpökapasiteetit kuvasta. Anna vastaus celsiusasteina.

- tilanne `al`: Alumiinikappale, jonka massa on $m_1=0{,}319\,\text{kg}$ ja lämpötila $61{,}9\,{}^\circ\text{C}$, upotetaan veteen. Veden massa on $m_2=0{,}765\,\text{kg}$ ja lämpötila $23{,}8\,{}^\circ\text{C}$. Lämpöhäviöitä ei oteta huomioon.
- tilanne `cu`: Kuparikappale, jonka massa on $m_1=0{,}302\,\text{kg}$ ja lämpötila $60{,}1\,{}^\circ\text{C}$, upotetaan veteen. Veden massa on $m_2=0{,}777\,\text{kg}$ ja lämpötila $10{,}2\,{}^\circ\text{C}$. Lämpöhäviöitä ei oteta huomioon.

1. **Annettu ja kysytty.** Kysytty: loppulämpötila $t$. Annettu: $m_1=0{,}352\,\text{kg}$, $m_2=0{,}692\,\text{kg}$, $t_1=82{,}5\,{}^\circ\text{C}$, $t_2=12{,}8\,{}^\circ\text{C}$. Kuvasta $c_1=450\,\text{J/(kg}\cdot\text{K)}$ ja veden $c_2=4190\,\text{J/(kg}\cdot\text{K)}$.
2. **Periaate.** Kappaleen luovuttama lämpö siirtyy veteen: luovutettu lämpö on yhtä suuri kuin vastaanotettu.
3. **Kaava.** $Q_1=Q_2$, eli $c_1m_1(t_1-t)=c_2m_2(t-t_2)$. Siitä $t=\dfrac{c_1m_1t_1+c_2m_2t_2}{c_1m_1+c_2m_2}$
4. **Muunnokset.** Ei muunnoksia: yhtälössä on vain lämpötilojen eroja, joten celsiusasteet käyvät.
5. **Sijoitus.** Lämpökapasiteeteilla $C_1=450\cdot 0{,}352\,\tfrac{\text{J}}{\text{K}}$ ja $C_2=4190\cdot 0{,}692\,\tfrac{\text{J}}{\text{K}}$ saadaan: $t=\dfrac{C_1\cdot 82{,}5+C_2\cdot 12{,}8}{C_1+C_2}\,{}^\circ\text{C}$
6. **Vastaus.** $t\approx 16{,}4\,{}^\circ\text{C}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Loppulämpötila on alkulämpötilojen välissä ja lähempänä veden lämpötilaa, koska veden ominaislämpökapasiteetti on suuri.

Kuvan vaihtoehtoinen teksti: Pylväskaavio ominaislämpökapasiteeteista yksikössä J/(kg·K): vesi 4190, jää 2100, alumiini 900, hiekka 800, rauta 450 ja kupari 385.

- palaute `keskiarvo`: Laskit lämpötilojen keskiarvon. Vettä ja metallia on eri määrät, ja niiden ominaislämpökapasiteetit ovat eri suuret.
- palaute `massat`: Painotit lämpötiloja vain massoilla. Myös ominaislämpökapasiteetti vaikuttaa.

**englanti** · Final temperature of a mixture

An iron block of mass $m_1=0.352\,\text{kg}$ at the temperature $82.5\,{}^\circ\text{C}$ is put into water. The water has the mass $m_2=0.692\,\text{kg}$ and the temperature $12.8\,{}^\circ\text{C}$. Heat losses are ignored. What is the final temperature? Read the specific heat capacities from the graph. Give the answer in degrees Celsius.

- tilanne `al`: An aluminium block of mass $m_1=0.319\,\text{kg}$ at the temperature $61.9\,{}^\circ\text{C}$ is put into water. The water has the mass $m_2=0.765\,\text{kg}$ and the temperature $23.8\,{}^\circ\text{C}$. Heat losses are ignored.
- tilanne `cu`: A copper block of mass $m_1=0.302\,\text{kg}$ at the temperature $60.1\,{}^\circ\text{C}$ is put into water. The water has the mass $m_2=0.777\,\text{kg}$ and the temperature $10.2\,{}^\circ\text{C}$. Heat losses are ignored.

1. **Given and asked.** Asked: the final temperature $t$. Given: $m_1=0.352\,\text{kg}$, $m_2=0.692\,\text{kg}$, $t_1=82.5\,{}^\circ\text{C}$, $t_2=12.8\,{}^\circ\text{C}$. From the graph $c_1=450\,\text{J/(kg}\cdot\text{K)}$ and for water $c_2=4190\,\text{J/(kg}\cdot\text{K)}$.
2. **Principle.** The heat given by the block goes into the water: heat released equals heat received.
3. **Equation.** $Q_1=Q_2$, that is $c_1m_1(t_1-t)=c_2m_2(t-t_2)$. Solved for the temperature: $t=\dfrac{c_1m_1t_1+c_2m_2t_2}{c_1m_1+c_2m_2}$
4. **Conversions.** None: only temperature differences appear in the equation, so degrees Celsius work.
5. **Substitution.** With the heat capacities $C_1=450\cdot 0.352\,\tfrac{\text{J}}{\text{K}}$ and $C_2=4190\cdot 0.692\,\tfrac{\text{J}}{\text{K}}$ we get: $t=\dfrac{C_1\cdot 82.5+C_2\cdot 12.8}{C_1+C_2}\,{}^\circ\text{C}$
6. **Answer.** $t\approx 16.4\,{}^\circ\text{C}$ (three significant figures).
7. **Check.** The final temperature lies between the starting temperatures and closer to that of the water, because water has a large specific heat capacity.

Kuvan vaihtoehtoinen teksti: Bar chart of specific heat capacities in J/(kg·K): water 4190, ice 2100, aluminium 900, sand 800, iron 450 and copper 385.

- palaute `keskiarvo`: You took the average of the temperatures. The masses and specific heat capacities of water and metal differ.
- palaute `massat`: You weighted the temperatures with the masses only. The specific heat capacity matters too.

**selkosuomi** · Loppulämpötila sekoituksessa

Kuuma rautapala upotetaan veteen. Palan massa on $m_1=0{,}352\,\text{kg}$ ja lämpötila $82{,}5\,{}^\circ\text{C}$. Veden massa on $m_2=0{,}692\,\text{kg}$ ja lämpötila $12{,}8\,{}^\circ\text{C}$. Lämpö ei karkaa ympäristöön. Mikä on lopussa veden ja palan lämpötila? Lue ominaislämpökapasiteetit kuvasta. Anna vastaus celsiusasteina.

- tilanne `al`: Kuuma alumiinipala upotetaan veteen. Palan massa on $m_1=0{,}319\,\text{kg}$ ja lämpötila $61{,}9\,{}^\circ\text{C}$. Veden massa on $m_2=0{,}765\,\text{kg}$ ja lämpötila $23{,}8\,{}^\circ\text{C}$. Lämpö ei karkaa ympäristöön.
- tilanne `cu`: Kuuma kuparipala upotetaan veteen. Palan massa on $m_1=0{,}302\,\text{kg}$ ja lämpötila $60{,}1\,{}^\circ\text{C}$. Veden massa on $m_2=0{,}777\,\text{kg}$ ja lämpötila $10{,}2\,{}^\circ\text{C}$. Lämpö ei karkaa ympäristöön.

1. **Annettu ja kysytty.** Kysytään loppulämpötila $t$. Annettu: $m_1=0{,}352\,\text{kg}$, $m_2=0{,}692\,\text{kg}$, $t_1=82{,}5\,{}^\circ\text{C}$, $t_2=12{,}8\,{}^\circ\text{C}$. Kuvasta $c_1=450\,\text{J/(kg}\cdot\text{K)}$ ja veden $c_2=4190\,\text{J/(kg}\cdot\text{K)}$.
2. **Periaate.** Pala antaa lämpöä vedelle. Annettu lämpö on yhtä suuri kuin saatu lämpö.
3. **Kaava.** $Q_1=Q_2$, eli $c_1m_1(t_1-t)=c_2m_2(t-t_2)$. Ratkaise: $t=\dfrac{c_1m_1t_1+c_2m_2t_2}{c_1m_1+c_2m_2}$
4. **Muunnokset.** Et tarvitse muunnoksia. Celsiusasteet käyvät, koska yhtälössä on lämpötilaeroja.
5. **Sijoitus.** Lämpökapasiteeteilla $C_1=450\cdot 0{,}352\,\tfrac{\text{J}}{\text{K}}$ ja $C_2=4190\cdot 0{,}692\,\tfrac{\text{J}}{\text{K}}$ saadaan: $t=\dfrac{C_1\cdot 82{,}5+C_2\cdot 12{,}8}{C_1+C_2}\,{}^\circ\text{C}$
6. **Vastaus.** $t\approx 16{,}4\,{}^\circ\text{C}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Loppulämpötila on alkulämpötilojen välissä. Se on lähempänä veden lämpötilaa kuin palan lämpötilaa.

Kuvan vaihtoehtoinen teksti: Kuva: ominaislämpökapasiteetit, yksikkö J/(kg·K). Vesi 4190, jää 2100, alumiini 900, hiekka 800, rauta 450 ja kupari 385.

- palaute `keskiarvo`: Laskit lämpötilojen keskiarvon. Massat ja ominaislämpökapasiteetit ovat erilaiset.
- palaute `massat`: Käytit vain massoja. Tarvitset myös ominaislämpökapasiteetit.

## 2. Suhteellinen kosteus (`fy3-r-kosteus`)

### Variantti `phi`, vastaus 35,6 %

Virhearvot: `vaarinpain` 281

**suomi** · Suhteellinen kosteus

Luokkahuoneessa lämpötila on $20{,}0\,{}^\circ\text{C}$. Vesihöyryn osapaine on $p=0{,}832\,\text{kPa}$. Kylläisen vesihöyryn paine tässä lämpötilassa on $p_\text{k}=2{,}339\,\text{kPa}$. Mikä on ilman suhteellinen kosteus? Anna vastaus prosentteina.

- tilanne `t10`: Viileässä varastossa lämpötila on $10{,}0\,{}^\circ\text{C}$. Vesihöyryn osapaine on $p=0{,}715\,\text{kPa}$. Kylläisen vesihöyryn paine tässä lämpötilassa on $p_\text{k}=1{,}227\,\text{kPa}$.
- tilanne `t30`: Kasvihuoneessa lämpötila on $30{,}0\,{}^\circ\text{C}$. Vesihöyryn osapaine on $p=2{,}72\,\text{kPa}$. Kylläisen vesihöyryn paine tässä lämpötilassa on $p_\text{k}=4{,}246\,\text{kPa}$.

1. **Annettu ja kysytty.** Kysytty: suhteellinen kosteus $\varphi$. Annettu: $p=0{,}832\,\text{kPa}$ ja $p_\text{k}=2{,}339\,\text{kPa}$.
2. **Periaate.** Suhteellinen kosteus kertoo, kuinka suuri höyryn osapaine on kylläisen höyryn paineeseen verrattuna.
3. **Kaava.** $\varphi=\dfrac{p}{p_\text{k}}$
4. **Muunnokset.** Ei muunnoksia: molemmat paineet ovat kilopascaleina.
5. **Sijoitus.** $\varphi=\dfrac{0{,}832\,\text{kPa}}{2{,}339\,\text{kPa}}$
6. **Vastaus.** $\varphi\approx 35{,}6\,\%$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Kosteus on alle sata prosenttia, koska osapaine on pienempi kuin kylläisen höyryn paine.

- palaute `vaarinpain`: Osamäärä on väärin päin. Jaa höyryn osapaine kylläisen höyryn paineella.

**englanti** · Relative humidity

In a classroom the temperature is $20.0\,{}^\circ\text{C}$. The partial pressure of water vapour is $p=0.832\,\text{kPa}$. The saturated vapour pressure at this temperature is $p_\text{k}=2.339\,\text{kPa}$. What is the relative humidity of the air? Give the answer in per cent.

- tilanne `t10`: In a cool storeroom the temperature is $10.0\,{}^\circ\text{C}$. The partial pressure of water vapour is $p=0.715\,\text{kPa}$. The saturated vapour pressure at this temperature is $p_\text{k}=1.227\,\text{kPa}$.
- tilanne `t30`: In a greenhouse the temperature is $30.0\,{}^\circ\text{C}$. The partial pressure of water vapour is $p=2.72\,\text{kPa}$. The saturated vapour pressure at this temperature is $p_\text{k}=4.246\,\text{kPa}$.

1. **Given and asked.** Asked: the relative humidity $\varphi$. Given: $p=0.832\,\text{kPa}$ and $p_\text{k}=2.339\,\text{kPa}$.
2. **Principle.** Relative humidity compares the partial pressure of the vapour with the saturated vapour pressure.
3. **Equation.** $\varphi=\dfrac{p}{p_\text{k}}$
4. **Conversions.** None: both pressures are in kilopascals.
5. **Substitution.** $\varphi=\dfrac{0.832\,\text{kPa}}{2.339\,\text{kPa}}$
6. **Answer.** $\varphi\approx 35.6\,\%$ (three significant figures).
7. **Check.** The humidity is below one hundred per cent, because the partial pressure is below the saturated vapour pressure.

- palaute `vaarinpain`: The ratio is upside down. Divide the partial pressure by the saturated vapour pressure.

**selkosuomi** · Suhteellinen kosteus

Luokassa lämpötila on $20{,}0\,{}^\circ\text{C}$. Ilmassa olevan vesihöyryn paine on $p=0{,}832\,\text{kPa}$. Suurin mahdollinen höyryn paine tässä lämpötilassa on $p_\text{k}=2{,}339\,\text{kPa}$. Mikä on ilman suhteellinen kosteus? Anna vastaus prosentteina.

- tilanne `t10`: Viileässä varastossa lämpötila on $10{,}0\,{}^\circ\text{C}$. Ilmassa olevan vesihöyryn paine on $p=0{,}715\,\text{kPa}$. Suurin mahdollinen höyryn paine tässä lämpötilassa on $p_\text{k}=1{,}227\,\text{kPa}$.
- tilanne `t30`: Kasvihuoneessa lämpötila on $30{,}0\,{}^\circ\text{C}$. Ilmassa olevan vesihöyryn paine on $p=2{,}72\,\text{kPa}$. Suurin mahdollinen höyryn paine tässä lämpötilassa on $p_\text{k}=4{,}246\,\text{kPa}$.

1. **Annettu ja kysytty.** Kysytään suhteellinen kosteus $\varphi$. Annettu: $p=0{,}832\,\text{kPa}$ ja $p_\text{k}=2{,}339\,\text{kPa}$.
2. **Periaate.** Suhteellinen kosteus kertoo, kuinka suuri osa suurimmasta höyryn paineesta ilmassa on.
3. **Kaava.** $\varphi=\dfrac{p}{p_\text{k}}$
4. **Muunnokset.** Et tarvitse muunnoksia. Molemmat paineet ovat kilopascaleina.
5. **Sijoitus.** $\varphi=\dfrac{0{,}832\,\text{kPa}}{2{,}339\,\text{kPa}}$
6. **Vastaus.** $\varphi\approx 35{,}6\,\%$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Kosteus on alle sata prosenttia.

- palaute `vaarinpain`: Jakolasku on väärin päin. Jaa höyryn paine suurimmalla paineella.

## 3. Voimalaitoksen energiaketju (`fy3-r-voimalaitos`)

### Variantti `polttoaine`, vastaus 156 MWh

![kuva](../../../assets/pics/fy3/rutiini-energiaketju.png)

Virhearvot: `kertoi` 19,1; `pylvas` 146

**suomi** · Voimalaitoksen energiaketju

Kuvassa on lauhdevoimalaitoksen teho energiaketjun vaiheissa: $P_\text{o}$ on polttoaineen teho ja $P_3$ sähköteho. Laitos tuottaa sähköenergiaa $E_\text{s}=54{,}6\,\text{MWh}$. Kuinka paljon polttoaineen energiaa kuluu? Anna vastaus megawattitunteina.

1. **Annettu ja kysytty.** Kysytty: polttoaineen energia $E_\text{o}$. Annettu: $E_\text{s}=54{,}6\,\text{MWh}$ ja kuvasta $P_\text{o}=400\,\text{MW}$ sekä $P_3=140\,\text{MW}$.
2. **Periaate.** Kokonaishyötysuhde on sähkötehon ja polttoainetehon suhde, ja sama suhde pätee energioille.
3. **Kaava.** $\eta=\dfrac{P_3}{P_\text{o}}=\dfrac{E_\text{s}}{E_\text{o}}$, josta $E_\text{o}=\dfrac{P_\text{o}}{P_3}E_\text{s}$
4. **Muunnokset.** Ei muunnoksia: tehojen suhteessa yksiköt supistuvat.
5. **Sijoitus.** $E_\text{o}=\dfrac{400\,\text{MW}}{140\,\text{MW}}\cdot 54{,}6\,\text{MWh}$
6. **Vastaus.** $E_\text{o}\approx 156\,\text{MWh}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Polttoainetta kuluu enemmän energiaa kuin sähköä saadaan, noin kolminkertaisesti.

Kuvan vaihtoehtoinen teksti: Pylväskuvaaja: teho 400 MW polttoaineessa, 350 MW kattilan jälkeen, 150 MW höyrykierron jälkeen ja 140 MW sähkönä.

- palaute `kertoi`: Kerroit hyötysuhteella. Polttoaineen energiaa kuluu enemmän kuin sähköä saadaan, joten hyötysuhteella jaetaan.
- palaute `pylvas`: Luit väärän pylvään. Sähköteho on viimeinen pylväs $P_3$.

**englanti** · Energy chain of a power plant

The graph shows the power of a condensing power plant at the stages of the energy chain: $P_\text{o}$ is the fuel power and $P_3$ the electric power. The plant produces the electrical energy $E_\text{s}=54.6\,\text{MWh}$. How much fuel energy is used? Give the answer in megawatt hours.

1. **Given and asked.** Asked: the fuel energy $E_\text{o}$. Given: $E_\text{s}=54.6\,\text{MWh}$ and from the graph $P_\text{o}=400\,\text{MW}$ and $P_3=140\,\text{MW}$.
2. **Principle.** The total efficiency is the ratio of electric power to fuel power, and the same ratio holds for the energies.
3. **Equation.** $\eta=\dfrac{P_3}{P_\text{o}}=\dfrac{E_\text{s}}{E_\text{o}}$, so $E_\text{o}=\dfrac{P_\text{o}}{P_3}E_\text{s}$
4. **Conversions.** None: the units cancel in the ratio of the powers.
5. **Substitution.** $E_\text{o}=\dfrac{400\,\text{MW}}{140\,\text{MW}}\cdot 54.6\,\text{MWh}$
6. **Answer.** $E_\text{o}\approx 156\,\text{MWh}$ (three significant figures).
7. **Check.** The fuel energy is larger than the electrical energy, about three times as large.

Kuvan vaihtoehtoinen teksti: Bar graph: 400 MW in the fuel, 350 MW after the boiler, 150 MW after the steam cycle and 140 MW as electricity.

- palaute `kertoi`: You multiplied by the efficiency. More fuel energy is used than electricity produced, so divide by the efficiency.
- palaute `pylvas`: You read the wrong bar. The electric power is the last bar $P_3$.

**selkosuomi** · Voimalaitoksen energiaketju

Kuvassa on voimalaitoksen teho eri vaiheissa. $P_\text{o}$ on polttoaineen teho. $P_3$ on sähköteho. Laitos tekee sähköenergiaa $E_\text{s}=54{,}6\,\text{MWh}$. Kuinka paljon polttoaineen energiaa kuluu? Anna vastaus megawattitunteina.

1. **Annettu ja kysytty.** Kysytään polttoaineen energia $E_\text{o}$. Annettu: $E_\text{s}=54{,}6\,\text{MWh}$. Kuvasta: $P_\text{o}=400\,\text{MW}$ ja $P_3=140\,\text{MW}$.
2. **Periaate.** Hyötysuhde kertoo, kuinka suuri osa polttoaineen energiasta muuttuu sähköksi.
3. **Kaava.** $\eta=\dfrac{P_3}{P_\text{o}}=\dfrac{E_\text{s}}{E_\text{o}}$, eli $E_\text{o}=\dfrac{P_\text{o}}{P_3}E_\text{s}$
4. **Muunnokset.** Et tarvitse muunnoksia. Tehojen yksiköt supistuvat.
5. **Sijoitus.** $E_\text{o}=\dfrac{400\,\text{MW}}{140\,\text{MW}}\cdot 54{,}6\,\text{MWh}$
6. **Vastaus.** $E_\text{o}\approx 156\,\text{MWh}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Polttoaineen energiaa kuluu noin kolme kertaa enemmän kuin sähköä saadaan.

Kuvan vaihtoehtoinen teksti: Pylväät: polttoaine 400 MW, kattilan jälkeen 350 MW, höyrykierron jälkeen 150 MW ja sähkö 140 MW.

- palaute `kertoi`: Kerroit hyötysuhteella. Polttoaineen energiaa kuluu enemmän kuin sähköä saadaan. Siksi jaa hyötysuhteella.
- palaute `pylvas`: Luit väärän pylvään. Sähköteho on viimeinen pylväs $P_3$.

### Variantti `sahkoteho`, vastaus 167 MW

Virhearvot: `yksi` 188

**suomi** · Voimalaitoksen energiaketju

Voimalaitoksen polttoaineteho on $P_\text{o}=488\,\text{MW}$. Kattilan hyötysuhde on $90{,}9\,\%$, höyrykierron $38{,}6\,\%$ sekä generaattorin ja muuntajan yhteensä $97{,}5\,\%$. Mikä on laitoksen sähköteho? Anna vastaus megawatteina.

1. **Annettu ja kysytty.** Kysytty: sähköteho $P_\text{s}$. Annettu: $P_\text{o}=488\,\text{MW}$ ja kolmen vaiheen hyötysuhteet.
2. **Periaate.** Jokainen vaihe saa edellisen vaiheen antaman tehon, joten hyötysuhteet kerrotaan keskenään.
3. **Kaava.** $P_\text{s}=\eta_1\eta_2\eta_3P_\text{o}$
4. **Muunnokset.** Prosentit desimaalilukuina: esimerkiksi $50\,\%=0{,}50$.
5. **Sijoitus.** $P_\text{s}=90{,}9\,\%\cdot 38{,}6\,\%\cdot 97{,}5\,\%\cdot 488\,\text{MW}$
6. **Vastaus.** $P_\text{s}\approx 167\,\text{MW}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Sähköteho on pienempi kuin heikoimman vaiheen antama osuus polttoainetehosta.

- palaute `yksi`: Käytit vain yhtä hyötysuhdetta. Kerro kaikkien vaiheiden hyötysuhteet.

**englanti** · Energy chain of a power plant

The fuel power of a power plant is $P_\text{o}=488\,\text{MW}$. The efficiency of the boiler is $90.9\,\%$, of the steam cycle $38.6\,\%$, and of the generator and transformer together $97.5\,\%$. What is the electric power of the plant? Give the answer in megawatts.

1. **Given and asked.** Asked: the electric power $P_\text{s}$. Given: $P_\text{o}=488\,\text{MW}$ and the efficiencies of three stages.
2. **Principle.** Each stage receives the power given by the previous one, so the efficiencies are multiplied.
3. **Equation.** $P_\text{s}=\eta_1\eta_2\eta_3P_\text{o}$
4. **Conversions.** Per cents as decimals: for example $50\,\%=0.50$.
5. **Substitution.** $P_\text{s}=90.9\,\%\cdot 38.6\,\%\cdot 97.5\,\%\cdot 488\,\text{MW}$
6. **Answer.** $P_\text{s}\approx 167\,\text{MW}$ (three significant figures).
7. **Check.** The electric power is less than the share the weakest stage alone would give.

- palaute `yksi`: You used only one efficiency. Multiply the efficiencies of all the stages.

**selkosuomi** · Voimalaitoksen energiaketju

Voimalaitoksen polttoaineteho on $P_\text{o}=488\,\text{MW}$. Hyötysuhteet ovat: kattila $90{,}9\,\%$, höyrykierto $38{,}6\,\%$ sekä generaattori ja muuntaja yhteensä $97{,}5\,\%$. Mikä on laitoksen sähköteho? Anna vastaus megawatteina.

1. **Annettu ja kysytty.** Kysytään sähköteho $P_\text{s}$. Annettu: $P_\text{o}=488\,\text{MW}$ ja kolme hyötysuhdetta.
2. **Periaate.** Jokainen vaihe saa tehon edellisestä vaiheesta. Siksi hyötysuhteet kerrotaan keskenään.
3. **Kaava.** $P_\text{s}=\eta_1\eta_2\eta_3P_\text{o}$
4. **Muunnokset.** Muuta prosentit desimaaliluvuiksi. Esimerkiksi $50\,\%=0{,}50$.
5. **Sijoitus.** $P_\text{s}=90{,}9\,\%\cdot 38{,}6\,\%\cdot 97{,}5\,\%\cdot 488\,\text{MW}$
6. **Vastaus.** $P_\text{s}\approx 167\,\text{MW}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Sähköteho on alle puolet polttoainetehosta.

- palaute `yksi`: Käytit vain yhtä hyötysuhdetta. Kerro kaikki hyötysuhteet.

## 4. Energia rakenteen läpi (`fy3-r-uarvo-energia`)

### Variantti `vuorokausi`, vastaus 0,864 kWh

Virhearvot: `erotus` 0,778; `ilman-alaa` 0,480

**suomi** · Energia rakenteen läpi

Ulko-oven U-arvo on $U=1{,}00\,\text{W/(m}^2\cdot\text{K)}$ ja pinta-ala $A=1{,}80\,\text{m}^2$. Sisällä on $19{,}0\,{}^\circ\text{C}$ ja ulkona koko vuorokauden $-1{,}00\,{}^\circ\text{C}$. Kuinka paljon energiaa siirtyy rakenteen läpi ulos vuorokaudessa? Anna vastaus kilowattitunteina.

- tilanne `seina`: Talon ulkoseinän U-arvo on $U=0{,}170\,\text{W/(m}^2\cdot\text{K)}$ ja pinta-ala $A=38{,}6\,\text{m}^2$. Sisällä on $20{,}8\,{}^\circ\text{C}$ ja ulkona koko vuorokauden $-6{,}16\,{}^\circ\text{C}$.
- tilanne `ikkuna`: Ikkunan U-arvo on $U=0{,}919\,\text{W/(m}^2\cdot\text{K)}$ ja pinta-ala $A=3{,}25\,\text{m}^2$. Sisällä on $20{,}7\,{}^\circ\text{C}$ ja ulkona koko vuorokauden $-15{,}8\,{}^\circ\text{C}$.
- tilanne `katto`: Talon yläpohjan U-arvo on $U=0{,}119\,\text{W/(m}^2\cdot\text{K)}$ ja pinta-ala $A=53{,}2\,\text{m}^2$. Sisällä on $21{,}6\,{}^\circ\text{C}$ ja ulkona koko vuorokauden $-2{,}73\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** Kysytty: energia $E$. Annettu: $U=1{,}00\,\text{W/(m}^2\cdot\text{K)}$, $A=1{,}80\,\text{m}^2$, sisällä $19{,}0\,{}^\circ\text{C}$, ulkona $-1{,}00\,{}^\circ\text{C}$ ja aika $\Delta t=24\,\text{h}$.
2. **Periaate.** U-arvosta saadaan lämpöteho, ja energia on teho kertaa aika.
3. **Kaava.** $P=UA\Delta T$ ja $E=P\Delta t$, joten $E=UA\Delta T\Delta t$
4. **Muunnokset.** Koska $1\,\text{kWh}=1000\,\text{Wh}$, wattitunnit jaetaan tuhannella. Lämpötilaero on $\Delta T=(19{,}0+1{,}00)\,\text{K}$
5. **Sijoitus.** $E=1{,}00\,\tfrac{\text{W}}{\text{m}^2\text{K}}\cdot 1{,}80\,\text{m}^2\cdot(19{,}0+1{,}00)\,\text{K}\cdot 24\,\text{h}$
6. **Vastaus.** $E\approx 0{,}864\,\text{kWh}$ (kolme merkitsevää numeroa).
7. **Järkevyys.** Mitä suurempi U-arvo, ala ja lämpötilaero, sitä enemmän energiaa kuluu.

- palaute `erotus`: Ulkona on pakkasta, joten lämpötilaero on lämpötilojen lukuarvojen summa.
- palaute `ilman-alaa`: Pinta-ala puuttuu. U-arvo on teho neliömetriä ja astetta kohti.

**englanti** · Energy through a structure

The U-value of an outer door is $U=1.00\,\text{W/(m}^2\cdot\text{K)}$ and its area is $A=1.80\,\text{m}^2$. It is $19.0\,{}^\circ\text{C}$ inside and $-1.00\,{}^\circ\text{C}$ outside for a whole day. How much energy is transferred out through the structure in one day? Give the answer in kilowatt hours.

- tilanne `seina`: The U-value of an outer wall is $U=0.170\,\text{W/(m}^2\cdot\text{K)}$ and its area is $A=38.6\,\text{m}^2$. It is $20.8\,{}^\circ\text{C}$ inside and $-6.16\,{}^\circ\text{C}$ outside for a whole day.
- tilanne `ikkuna`: The U-value of a window is $U=0.919\,\text{W/(m}^2\cdot\text{K)}$ and its area is $A=3.25\,\text{m}^2$. It is $20.7\,{}^\circ\text{C}$ inside and $-15.8\,{}^\circ\text{C}$ outside for a whole day.
- tilanne `katto`: The U-value of a roof structure is $U=0.119\,\text{W/(m}^2\cdot\text{K)}$ and its area is $A=53.2\,\text{m}^2$. It is $21.6\,{}^\circ\text{C}$ inside and $-2.73\,{}^\circ\text{C}$ outside for a whole day.

1. **Given and asked.** Asked: the energy $E$. Given: $U=1.00\,\text{W/(m}^2\cdot\text{K)}$, $A=1.80\,\text{m}^2$, inside $19.0\,{}^\circ\text{C}$, outside $-1.00\,{}^\circ\text{C}$ and the time $\Delta t=24\,\text{h}$.
2. **Principle.** The U-value gives the heat power, and energy is power times time.
3. **Equation.** $P=UA\Delta T$ and $E=P\Delta t$, so $E=UA\Delta T\Delta t$
4. **Conversions.** Since $1\,\text{kWh}=1000\,\text{Wh}$, the watt hours are divided by a thousand. The temperature difference is $\Delta T=(19.0+1.00)\,\text{K}$
5. **Substitution.** $E=1.00\,\tfrac{\text{W}}{\text{m}^2\text{K}}\cdot 1.80\,\text{m}^2\cdot(19.0+1.00)\,\text{K}\cdot 24\,\text{h}$
6. **Answer.** $E\approx 0.864\,\text{kWh}$ (three significant figures).
7. **Check.** The larger the U-value, area and temperature difference, the more energy is lost.

- palaute `erotus`: It is below zero outside, so the temperature difference is the sum of the two numbers.
- palaute `ilman-alaa`: The area is missing. The U-value is power per square metre and degree.

**selkosuomi** · Energia rakenteen läpi

Ulko-oven U-arvo on $U=1{,}00\,\text{W/(m}^2\cdot\text{K)}$. Pinta-ala on $A=1{,}80\,\text{m}^2$. Sisällä on $19{,}0\,{}^\circ\text{C}$. Ulkona on koko vuorokauden $-1{,}00\,{}^\circ\text{C}$. Kuinka paljon energiaa siirtyy ulos yhdessä vuorokaudessa? Anna vastaus kilowattitunteina.

- tilanne `seina`: Talon ulkoseinän U-arvo on $U=0{,}170\,\text{W/(m}^2\cdot\text{K)}$. Pinta-ala on $A=38{,}6\,\text{m}^2$. Sisällä on $20{,}8\,{}^\circ\text{C}$. Ulkona on koko vuorokauden $-6{,}16\,{}^\circ\text{C}$.
- tilanne `ikkuna`: Ikkunan U-arvo on $U=0{,}919\,\text{W/(m}^2\cdot\text{K)}$. Pinta-ala on $A=3{,}25\,\text{m}^2$. Sisällä on $20{,}7\,{}^\circ\text{C}$. Ulkona on koko vuorokauden $-15{,}8\,{}^\circ\text{C}$.
- tilanne `katto`: Talon yläpohjan U-arvo on $U=0{,}119\,\text{W/(m}^2\cdot\text{K)}$. Pinta-ala on $A=53{,}2\,\text{m}^2$. Sisällä on $21{,}6\,{}^\circ\text{C}$. Ulkona on koko vuorokauden $-2{,}73\,{}^\circ\text{C}$.

1. **Annettu ja kysytty.** Kysytään energia $E$. Annettu: $U=1{,}00\,\text{W/(m}^2\cdot\text{K)}$, $A=1{,}80\,\text{m}^2$ ja aika $\Delta t=24\,\text{h}$. Sisällä on $19{,}0\,{}^\circ\text{C}$. Ulkona on $-1{,}00\,{}^\circ\text{C}$.
2. **Periaate.** U-arvon avulla lasketaan teho. Energia on teho kertaa aika.
3. **Kaava.** $P=UA\Delta T$ ja $E=P\Delta t$, siis $E=UA\Delta T\Delta t$
4. **Muunnokset.** $1\,\text{kWh}=1000\,\text{Wh}$. Siksi jaa wattitunnit tuhannella. Lämpötilaero on $\Delta T=(19{,}0+1{,}00)\,\text{K}$
5. **Sijoitus.** $E=1{,}00\,\tfrac{\text{W}}{\text{m}^2\text{K}}\cdot 1{,}80\,\text{m}^2\cdot(19{,}0+1{,}00)\,\text{K}\cdot 24\,\text{h}$
6. **Vastaus.** $E\approx 0{,}864\,\text{kWh}$ (kolme merkitsevää numeroa).
7. **Tarkistus.** Suurempi U-arvo, ala tai lämpötilaero kuluttaa enemmän energiaa.

- palaute `erotus`: Ulkona on pakkasta. Lämpötilaero on lukujen summa.
- palaute `ilman-alaa`: Pinta-ala puuttuu laskusta.
