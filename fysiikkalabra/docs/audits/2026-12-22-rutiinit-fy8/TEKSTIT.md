# FY8:n rutiiniharjoitukset (103.8, ensimmäinen erä): suomenkieliset tekstit hyväksyttäviksi

Yhdeksän pohjaa (tyypit 1–6 ja 9–11 [aiheluettelosta](AIHEET.md)). Tyypit 7, 8 ja 12 tehdään, kun generaattorin lisäykset ovat mainissa. **Katselmointeja ei ole vielä ajettu**, joten tekstit voivat vielä muuttua.

Paikkamerkit `{{…}}` ovat arvottavia lukuja (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä). Kunkin variantin lopussa on yksi esimerkkiarvonta vastauksineen. Englannin- ja selkokieliset tekstit ovat tiedostoissa `content/en/FY8/rutiinit/` ja `content/fi-easy/FY8/rutiinit/`. Kuvakaappaukset (360 px, ratkaisu auki) ovat kansiossa `kaappaukset/`.

## Valosähköinen ilmiö (`fy8-r-valosahkoinen`)


### `ek`

**Tilanteet**

- *cesium*: Cesiumpintaan osuu säteilyä, jonka aallonpituus on ${{lam}}\,\text{nm}$. Cesiumin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *natrium*: Natriumpintaan osuu säteilyä, jonka aallonpituus on ${{lam}}\,\text{nm}$. Natriumin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *kalsium*: Kalsiumpintaan osuu säteilyä, jonka aallonpituus on ${{lam}}\,\text{nm}$. Kalsiumin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.

**Kysymys:** Kuinka suuri on irtoavien elektronien suurin liike-energia elektronivoltteina?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$, $W={{W}}\,\text{eV}$ sekä vakiot $h$, $c$ ja $e$. Kysytty: $E_\text{k,max}$.
2. **Periaate.** Yksi fotoni antaa energiansa yhdelle elektronille. Irrotustyö kuluu elektronin irrottamiseen, ja loput on elektronin liike-energiaa.
3. **Kaava.** $hf=W+E_\text{k,max}$ ja $f=c/\lambda$, joten $E_\text{k,max}=\dfrac{hc}{\lambda}-W$.
4. **Muunnokset.** $hc=6{,}626\cdot10^{-34}\cdot2{,}998\cdot10^{8}\,\text{J}\cdot\text{m}\approx1{,}986\cdot10^{-25}\,\text{J}\cdot\text{m}$. Elektronivoltteina $hc\approx1240\,\text{eV}\cdot\text{nm}$, koska $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$ ja $1\,\text{m}=10^{9}\,\text{nm}$.
5. **Sijoitus.** $E_\text{k,max}=\dfrac{1240\,\text{eV}\cdot\text{nm}}{ {{lam}}\,\text{nm}}-{{W}}\,\text{eV}$
6. **Vastaus.** $E_\text{k,max}\approx{{a}}\,\text{eV}$. Tulos on kahden energian erotus, joten se annetaan sadasosan tarkkuudella kuten irrotustyö.
7. **Järkevyys.** Liike-energia on positiivinen, joten elektroneja irtoaa. Se on pienempi kuin fotonin energia, koska osa energiasta kuluu irrotustyöhön.

**Esimerkkiarvonta** (natrium): Natriumpintaan osuu säteilyä, jonka aallonpituus on $274\,\text{nm}$. Natriumin irrotustyö on $2,28\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 2,25 eV**

### `us`

**Tilanteet**

- *kalium*: Kaliumpintaan osuu säteilyä, jonka aallonpituus on ${{lam}}\,\text{nm}$. Kaliumin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *magnesium*: Magnesiumpintaan osuu säteilyä, jonka aallonpituus on ${{lam}}\,\text{nm}$. Magnesiumin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *sinkki*: Sinkkipintaan osuu säteilyä, jonka aallonpituus on ${{lam}}\,\text{nm}$. Sinkin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.

**Kysymys:** Kuinka suurella estojännitteellä nopeimmatkin elektronit pysäytetään?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$, $W={{W}}\,\text{eV}$ sekä vakiot $h$, $c$ ja $e$. Kysytty: estojännite $U_\text{s}$.
2. **Periaate.** Yksi fotoni antaa energiansa yhdelle elektronille, ja irrotustyön jälkeen jää liike-energia. Estojännite tekee elektroniin työn, joka on yhtä suuri kuin suurin liike-energia.
3. **Kaava.** $eU_\text{s}=\dfrac{hc}{\lambda}-W$, joten $U_\text{s}=\dfrac{hc}{\lambda e}-\dfrac{W}{e}$.
4. **Muunnokset.** $hc=6{,}626\cdot10^{-34}\cdot2{,}998\cdot10^{8}\,\text{J}\cdot\text{m}\approx1{,}986\cdot10^{-25}\,\text{J}\cdot\text{m}$. Kun jaetaan alkeisvarauksella, saadaan $\dfrac{hc}{e}\approx1240\,\text{V}\cdot\text{nm}$ ja $\dfrac{W}{e}={{W}}\,\text{V}$.
5. **Sijoitus.** $U_\text{s}=\dfrac{1240\,\text{V}\cdot\text{nm}}{ {{lam}}\,\text{nm}}-{{W}}\,\text{V}$
6. **Vastaus.** $U_\text{s}\approx{{a}}\,\text{V}$. Tulos on kahden energian erotus, joten se annetaan sadasosan tarkkuudella kuten irrotustyö.
7. **Järkevyys.** Estojännitteen suuruus voltteina on sama luku kuin suurin liike-energia elektronivoltteina, ja se on pienempi kuin fotonin energia elektronivoltteina.

**Esimerkkiarvonta** (kalium): Kaliumpintaan osuu säteilyä, jonka aallonpituus on $375\,\text{nm}$. Kaliumin irrotustyö on $2,30\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 1,01 V**

### `raja`

**Tilanteet**

- *katodi*: Valokennon katodi on päällystetty metallilla, josta valo irrottaa elektroneja. Metallin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *levy*: Tyhjiöputkessa olevaa metallilevyä valaistaan. Metallin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *nayte*: Laboratoriossa tutkitaan puhdasta metallinäytettä valaisemalla sitä. Metallin irrotustyö on ${{W}}\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.

**Kysymys:** Mikä on pisin aallonpituus eli raja-aallonpituus, jolla elektroneja irtoaa?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $W={{W}}\,\text{eV}$ sekä vakiot $h$, $c$ ja $e$. Kysytty: raja-aallonpituus $\lambda_0$.
2. **Periaate.** Raja-aallonpituudella fotonin energia riittää juuri irrotustyöhön, eikä elektronille jää liike-energiaa.
3. **Kaava.** $\dfrac{hc}{\lambda_0}=W$, joten $\lambda_0=\dfrac{hc}{W}$.
4. **Muunnokset.** $hc=6{,}626\cdot10^{-34}\cdot2{,}998\cdot10^{8}\,\text{J}\cdot\text{m}\approx1{,}986\cdot10^{-25}\,\text{J}\cdot\text{m}$. Elektronivoltteina $hc\approx1240\,\text{eV}\cdot\text{nm}$, koska $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$ ja $1\,\text{m}=10^{9}\,\text{nm}$.
5. **Sijoitus.** $\lambda_0=\dfrac{1240\,\text{eV}\cdot\text{nm}}{ {{W}}\,\text{eV}}$
6. **Vastaus.** $\lambda_0\approx{{a}}\,\text{nm}$. Irrotustyössä on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Suurempi irrotustyö vaatii energisemmän fotonin eli lyhyemmän aallonpituuden. Metallien raja-aallonpituudet ovat yleensä näkyvän valon tai ultraviolettisäteilyn alueella.

**Esimerkkiarvonta** (levy): Tyhjiöputkessa olevaa metallilevyä valaistaan. Metallin irrotustyö on $3,71\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 334 nm**

### Virhepalautteet

- `ek-ei-irrotustyota`: Laskit fotonin energian, mutta et vähentänyt irrotustyötä. Osa fotonin energiasta kuluu elektronin irrottamiseen metallista.
- `ek-lisatty`: Lisäsit irrotustyön fotonin energiaan. Irrotustyö kuluu elektronin irrottamiseen, joten se vähennetään.
- `ek-jouleina`: Vastauksesi on jouleina. Jaa energia alkeisvarauksen lukuarvolla, niin saat sen elektronivoltteina: $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- `us-ei-irrotustyota`: Laskit fotonin energian jaettuna alkeisvarauksella, mutta et vähentänyt irrotustyötä. Vain irrotustyön jälkeen jäävä energia on elektronin liike-energiaa.
- `us-lisatty`: Lisäsit irrotustyön fotonin energiaan. Irrotustyö kuluu elektronin irrottamiseen, joten se vähennetään.
- `us-jouleina`: Vastauksesi on suurin liike-energia jouleina. Estojännite on $U_\text{s}=E_\text{k,max}/e$, joten jaa vielä alkeisvarauksella.
- `raja-metreina`: Vastauksesi on metreinä. Muunna aallonpituus nanometreiksi: $1\,\text{m}=10^{9}\,\text{nm}$.
- `raja-taajuus`: Laskit rajataajuuden terahertseinä. Kysytty on aallonpituus: $\lambda_0=c/f_0$.

## Siirtymän fotoni (`fy8-r-siirtyman-aallonpituus`)


### `aallonpituus`

**Tilanteet**

- *lamppu*: Purkauslampun kaasun atomissa elektroni siirtyy tasolta $-{{Y}}\,\text{eV}$ alemmalle tasolle $-{{A}}\,\text{eV}$, ja syntyy fotoni. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *atomi*: Kuvitteellisessa atomissa elektroni siirtyy tasolta $-{{Y}}\,\text{eV}$ alemmalle tasolle $-{{A}}\,\text{eV}$, ja syntyy fotoni. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *ioni*: Erään ionin elektroni siirtyy tasolta $-{{Y}}\,\text{eV}$ alemmalle tasolle $-{{A}}\,\text{eV}$, ja syntyy fotoni. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.

**Kysymys:** Mikä on fotonin aallonpituus?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: ylempi taso $E_\text{y}=-{{Y}}\,\text{eV}$, alempi taso $E_\text{a}=-{{A}}\,\text{eV}$ sekä vakiot. Kysytty: $\lambda$.
2. **Periaate.** Fotonin energia on tasojen energiaero, koska energia säilyy.
3. **Kaava.** $\begin{aligned}\dfrac{hc}{\lambda}&=E_\text{y}-E_\text{a}\\[4pt]\lambda&=\dfrac{hc}{E_\text{y}-E_\text{a}}\end{aligned}$
4. **Muunnokset.** $hc=6{,}626\cdot10^{-34}\cdot2{,}998\cdot10^{8}\,\text{J}\cdot\text{m}\approx1{,}986\cdot10^{-25}\,\text{J}\cdot\text{m}$. Elektronivoltteina $hc\approx1240\,\text{eV}\cdot\text{nm}$, koska $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$ ja $1\,\text{m}=10^{9}\,\text{nm}$.
5. **Sijoitus.** $\lambda=\dfrac{1240\,\text{eV}\cdot\text{nm}}{-{{Y}}\,\text{eV}-(-{{A}}\,\text{eV})}$
6. **Vastaus.** $\lambda\approx{{a}}\,\text{nm}$. Tasoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Aallonpituus on näkyvän valon tai ultraviolettisäteilyn alueella, mikä sopii elektroniverhon siirtymään.

**Esimerkkiarvonta** (atomi): Kuvitteellisessa atomissa elektroni siirtyy tasolta $-0,836\,\text{eV}$ alemmalle tasolle $-5,22\,\text{eV}$, ja syntyy fotoni. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 283 nm**

### `energiaero`

**Tilanteet**

- *uv*: Atomi siirtyy alemmalle energiatasolle ja lähettää ultraviolettisäteilyä, jonka aallonpituus on ${{lam}}\,\text{nm}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *nakyva*: Atomi siirtyy alemmalle energiatasolle ja lähettää näkyvää valoa, jonka aallonpituus on ${{lam}}\,\text{nm}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *infrapuna*: Atomi siirtyy alemmalle energiatasolle ja lähettää infrapunasäteilyä, jonka aallonpituus on ${{lam}}\,\text{nm}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.

**Kysymys:** Kuinka suuri on näiden energiatasojen ero elektronivoltteina?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$ sekä vakiot. Kysytty: $\Delta E$.
2. **Periaate.** Fotonin energia on tasojen energiaero, koska energia säilyy.
3. **Kaava.** $\Delta E=hf=\dfrac{hc}{\lambda}$
4. **Muunnokset.** $hc=6{,}626\cdot10^{-34}\cdot2{,}998\cdot10^{8}\,\text{J}\cdot\text{m}\approx1{,}986\cdot10^{-25}\,\text{J}\cdot\text{m}$. Elektronivoltteina $hc\approx1240\,\text{eV}\cdot\text{nm}$, koska $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$ ja $1\,\text{m}=10^{9}\,\text{nm}$.
5. **Sijoitus.** $\Delta E=\dfrac{1240\,\text{eV}\cdot\text{nm}}{ {{lam}}\,\text{nm}}$
6. **Vastaus.** $\Delta E\approx{{a}}\,\text{eV}$. Aallonpituudessa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Mitä lyhyempi aallonpituus, sitä suurempi energiaero. Atomin elektroniverhon energiaerot ovat muutamia elektronivoltteja.

**Esimerkkiarvonta** (nakyva): Atomi siirtyy alemmalle energiatasolle ja lähettää näkyvää valoa, jonka aallonpituus on $542\,\text{nm}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 2,29 eV**

### `ylataso`

**Tilanteet**

- *lamppu*: Purkauslampun kaasun energiatasot mitataan perustilasta (alimmasta tasosta), jonka energiaksi valitaan nolla. Atomi siirtyy ylemmältä tasolta tasolle, jonka energia on ${{A}}\,\text{eV}$, ja lähettää fotonin, jonka aallonpituus on ${{lam}}\,\text{nm}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *kaasu*: Kuvitteellisen atomin energiatasot mitataan perustilasta, jonka energiaksi valitaan nolla. Atomi siirtyy ylemmältä tasolta tasolle, jonka energia on ${{A}}\,\text{eV}$, ja lähettää fotonin, jonka aallonpituus on ${{lam}}\,\text{nm}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *ioni*: Erään ionin energiatasot mitataan perustilasta, jonka energiaksi valitaan nolla. Ioni siirtyy ylemmältä tasolta tasolle, jonka energia on ${{A}}\,\text{eV}$, ja lähettää fotonin, jonka aallonpituus on ${{lam}}\,\text{nm}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$.

**Kysymys:** Mikä on ylemmän tason energia elektronivoltteina?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: alempi taso $E_\text{a}={{A}}\,\text{eV}$ ja $\lambda={{lam}}\,\text{nm}$. Kysytty: ylempi taso $E_\text{y}$.
2. **Periaate.** Ylemmän tason energia on alemman tason energia lisättynä fotonin energialla, koska energia säilyy.
3. **Kaava.** $E_\text{y}-E_\text{a}=\dfrac{hc}{\lambda}$, joten $E_\text{y}=E_\text{a}+\dfrac{hc}{\lambda}$.
4. **Muunnokset.** $hc=6{,}626\cdot10^{-34}\cdot2{,}998\cdot10^{8}\,\text{J}\cdot\text{m}\approx1{,}986\cdot10^{-25}\,\text{J}\cdot\text{m}$. Elektronivoltteina $hc\approx1240\,\text{eV}\cdot\text{nm}$, koska $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$ ja $1\,\text{m}=10^{9}\,\text{nm}$.
5. **Sijoitus.** $E_\text{y}={{A}}\,\text{eV}+\dfrac{1240\,\text{eV}\cdot\text{nm}}{ {{lam}}\,\text{nm}}$
6. **Vastaus.** $E_\text{y}\approx{{a}}\,\text{eV}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Ylempi taso on korkeammalla kuin alempi taso, joten tuloksen pitää olla suurempi kuin alemman tason energia.

**Esimerkkiarvonta** (kaasu): Kuvitteellisen atomin energiatasot mitataan perustilasta, jonka energiaksi valitaan nolla. Atomi siirtyy ylemmältä tasolta tasolle, jonka energia on $3,37\,\text{eV}$, ja lähettää fotonin, jonka aallonpituus on $600\,\text{nm}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 5,44 eV**

### Virhepalautteet

- `aallonpituus-summattu`: Laskit tasojen itseisarvot yhteen. Energiaero on ylemmän ja alemman tason erotus, ja miinusmerkit on otettava huomioon.
- `aallonpituus-vain-ylempi`: Käytit vain ylemmän tason energiaa. Fotonin energia on kahden tason erotus, ei yhden tason energia.
- `aallonpituus-vain-alempi`: Käytit vain alemman tason energiaa. Fotonin energia on kahden tason erotus, ei yhden tason energia.
- `energiaero-jouleina`: Vastauksesi on jouleina. Muunna se elektronivolteiksi: $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- `energiaero-taajuus`: Laskit valon taajuuden terahertseinä. Energia on taajuuden ja Planckin vakion tulo: $\Delta E=hf$.
- `ylataso-vain-ero`: Laskit vain fotonin energian. Ylemmän tason energia saadaan lisäämällä se alemman tason energiaan.
- `ylataso-jouleja-lisatty`: Lisäsit fotonin energian jouleina alemman tason elektronivoltteihin. Muunna fotonin energia ensin elektronivolteiksi.

## Fotonivirta (`fy8-r-fotonivirta`)


### `e4e2`

**Tilanteet**

- *ilmaisin*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Ilmaisimeen osuu atomien siirtymän $E_4\rightarrow E_2$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *heikko*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Himmeästä lampusta tulee mittauslaitteeseen atomien siirtymän $E_4\rightarrow E_2$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *kirkas*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Suotimen läpi valokennolle tulee atomien siirtymän $E_4\rightarrow E_2$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.

![](../../../assets/pics/fy8/rutiini-tasot.png)

Kuvan vaihtoehtoteksti: Erään kuvitteellisen atomin energiatasokaavio: tasot E1 = −8,0 eV, E2 = −5,0 eV, E3 = −3,0 eV ja E4 = −2,0 eV.

**Kysymys:** Kuinka monta fotonia laitteeseen osuu keskimäärin yhdessä nanosekunnissa?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{nW}$, ja kuvasta luetaan $E_4=-2{,}0\,\text{eV}$ ja $E_2=-5{,}0\,\text{eV}$. Kysytty: fotonien määrä nanosekunnissa $N/t$.
2. **Periaate.** Teho kertoo, kuinka paljon energiaa tulee sekunnissa. Yhden fotonin energia on siirtymän tasojen erotus.
3. **Kaava.** $E_\text{f}=E_4-E_2$ ja $P=\dfrac{N}{t}E_\text{f}$, joten $\dfrac{N}{t}=\dfrac{P}{E_\text{f}}$.
4. **Muunnokset.** $E_\text{f}=-2{,}0\,\text{eV}-(-5{,}0\,\text{eV})=3{,}0\,\text{eV}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$. Teho $P={{P}}\,\text{nW}={{P}}\cdot10^{-9}\,\text{J/s}$.
5. **Sijoitus.** $\dfrac{N}{t}=\dfrac{{{P}}\cdot10^{-9}\,\text{J/s}}{3{,}0\cdot1{,}602\cdot10^{-19}\,\text{J}}$
6. **Vastaus.** $\dfrac{N}{t}\approx{{a}}\cdot10^{9}\,\dfrac{1}{\text{s}}={{a}}\,\dfrac{1}{\text{ns}}$. Tehossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Vaikka teho on vain nanowatteja, fotoneja tulee miljardeja sekunnissa, koska yhden fotonin energia on hyvin pieni.

**Esimerkkiarvonta** (heikko): Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Himmeästä lampusta tulee mittauslaitteeseen atomien siirtymän $E_4\rightarrow E_2$ fotoneja teholla $0,779\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 1,62 1/ns**

### `e3e1`

**Tilanteet**

- *ilmaisin*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Ilmaisimeen osuu atomien siirtymän $E_3\rightarrow E_1$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *heikko*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Himmeästä lampusta tulee mittauslaitteeseen atomien siirtymän $E_3\rightarrow E_1$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *kirkas*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Suotimen läpi valokennolle tulee atomien siirtymän $E_3\rightarrow E_1$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.

![](../../../assets/pics/fy8/rutiini-tasot.png)

Kuvan vaihtoehtoteksti: Erään kuvitteellisen atomin energiatasokaavio: tasot E1 = −8,0 eV, E2 = −5,0 eV, E3 = −3,0 eV ja E4 = −2,0 eV.

**Kysymys:** Kuinka monta fotonia laitteeseen osuu keskimäärin yhdessä nanosekunnissa?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{nW}$, ja kuvasta luetaan $E_3=-3{,}0\,\text{eV}$ ja $E_1=-8{,}0\,\text{eV}$. Kysytty: fotonien määrä nanosekunnissa $N/t$.
2. **Periaate.** Teho kertoo, kuinka paljon energiaa tulee sekunnissa. Yhden fotonin energia on siirtymän tasojen erotus.
3. **Kaava.** $E_\text{f}=E_3-E_1$ ja $P=\dfrac{N}{t}E_\text{f}$, joten $\dfrac{N}{t}=\dfrac{P}{E_\text{f}}$.
4. **Muunnokset.** $E_\text{f}=-3{,}0\,\text{eV}-(-8{,}0\,\text{eV})=5{,}0\,\text{eV}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$. Teho $P={{P}}\,\text{nW}={{P}}\cdot10^{-9}\,\text{J/s}$.
5. **Sijoitus.** $\dfrac{N}{t}=\dfrac{{{P}}\cdot10^{-9}\,\text{J/s}}{5{,}0\cdot1{,}602\cdot10^{-19}\,\text{J}}$
6. **Vastaus.** $\dfrac{N}{t}\approx{{a}}\cdot10^{9}\,\dfrac{1}{\text{s}}={{a}}\,\dfrac{1}{\text{ns}}$. Tehossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Vaikka teho on vain nanowatteja, fotoneja tulee miljardeja sekunnissa, koska yhden fotonin energia on hyvin pieni.

**Esimerkkiarvonta** (heikko): Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Himmeästä lampusta tulee mittauslaitteeseen atomien siirtymän $E_3\rightarrow E_1$ fotoneja teholla $0,766\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 0,956 1/ns**

### `e4e1`

**Tilanteet**

- *ilmaisin*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Ilmaisimeen osuu atomien siirtymän $E_4\rightarrow E_1$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *heikko*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Himmeästä lampusta tulee mittauslaitteeseen atomien siirtymän $E_4\rightarrow E_1$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *kirkas*: Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Suotimen läpi valokennolle tulee atomien siirtymän $E_4\rightarrow E_1$ fotoneja teholla ${{P}}\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$.

![](../../../assets/pics/fy8/rutiini-tasot.png)

Kuvan vaihtoehtoteksti: Erään kuvitteellisen atomin energiatasokaavio: tasot E1 = −8,0 eV, E2 = −5,0 eV, E3 = −3,0 eV ja E4 = −2,0 eV.

**Kysymys:** Kuinka monta fotonia laitteeseen osuu keskimäärin yhdessä nanosekunnissa?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{nW}$, ja kuvasta luetaan $E_4=-2{,}0\,\text{eV}$ ja $E_1=-8{,}0\,\text{eV}$. Kysytty: fotonien määrä nanosekunnissa $N/t$.
2. **Periaate.** Teho kertoo, kuinka paljon energiaa tulee sekunnissa. Yhden fotonin energia on siirtymän tasojen erotus.
3. **Kaava.** $E_\text{f}=E_4-E_1$ ja $P=\dfrac{N}{t}E_\text{f}$, joten $\dfrac{N}{t}=\dfrac{P}{E_\text{f}}$.
4. **Muunnokset.** $E_\text{f}=-2{,}0\,\text{eV}-(-8{,}0\,\text{eV})=6{,}0\,\text{eV}$ ja $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$. Teho $P={{P}}\,\text{nW}={{P}}\cdot10^{-9}\,\text{J/s}$.
5. **Sijoitus.** $\dfrac{N}{t}=\dfrac{{{P}}\cdot10^{-9}\,\text{J/s}}{6{,}0\cdot1{,}602\cdot10^{-19}\,\text{J}}$
6. **Vastaus.** $\dfrac{N}{t}\approx{{a}}\cdot10^{9}\,\dfrac{1}{\text{s}}={{a}}\,\dfrac{1}{\text{ns}}$. Tehossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Vaikka teho on vain nanowatteja, fotoneja tulee miljardeja sekunnissa, koska yhden fotonin energia on hyvin pieni.

**Esimerkkiarvonta** (heikko): Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Himmeästä lampusta tulee mittauslaitteeseen atomien siirtymän $E_4\rightarrow E_1$ fotoneja teholla $0,832\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 0,866 1/ns**

### `laser`

**Tilanteet**

- *punainen*: Punaisen laserin valon aallonpituus on ${{lam}}\,\text{nm}$. Säde vaimennetaan suotimilla niin, että ilmaisimeen osuu ${{P}}\,\text{nW}$:n teho. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *vihrea*: Vihreän laserin valon aallonpituus on ${{lam}}\,\text{nm}$. Säde vaimennetaan suotimilla niin, että ilmaisimeen osuu ${{P}}\,\text{nW}$:n teho. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *sininen*: Sinisen laserin valon aallonpituus on ${{lam}}\,\text{nm}$. Säde vaimennetaan suotimilla niin, että ilmaisimeen osuu ${{P}}\,\text{nW}$:n teho. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *violetti*: Violetin laserin valon aallonpituus on ${{lam}}\,\text{nm}$. Säde vaimennetaan suotimilla niin, että ilmaisimeen osuu ${{P}}\,\text{nW}$:n teho. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja $c=2{,}998\cdot10^{8}\,\text{m/s}$.

**Kysymys:** Kuinka monta fotonia ilmaisimeen osuu keskimäärin yhdessä nanosekunnissa?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$, $P={{P}}\,\text{nW}$ sekä vakiot $h$ ja $c$. Kysytty: fotonien määrä nanosekunnissa $N/t$.
2. **Periaate.** Teho kertoo, kuinka paljon energiaa tulee sekunnissa. Energia tulee fotoneina, joista jokaisella on sama energia.
3. **Kaava.** $\begin{aligned}E_\text{f}&=\dfrac{hc}{\lambda}\\[4pt]P&=\dfrac{N}{t}E_\text{f}\\[4pt]\dfrac{N}{t}&=\dfrac{P\lambda}{hc}\end{aligned}$
4. **Muunnokset.** $\lambda={{lam}}\cdot10^{-9}\,\text{m}$, $P={{P}}\cdot10^{-9}\,\text{J/s}$ ja $hc=6{,}626\cdot10^{-34}\cdot2{,}998\cdot10^{8}\,\text{J}\cdot\text{m}\approx1{,}98647\cdot10^{-25}\,\text{J}\cdot\text{m}$.
5. **Sijoitus.** $\dfrac{N}{t}=\dfrac{ {{P}}\cdot10^{-9}\,\text{J/s}\cdot{{lam}}\cdot10^{-9}\,\text{m}}{1{,}98647\cdot10^{-25}\,\text{J}\cdot\text{m}}$
6. **Vastaus.** $\dfrac{N}{t}\approx{{a}}\cdot10^{9}\,\dfrac{1}{\text{s}}={{a}}\,\dfrac{1}{\text{ns}}$. Lähtöarvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Näkyvän valon fotonin energia on vain muutama elektronivoltti, joten jo nanowattien teholla fotoneja tulee miljardeja sekunnissa.

**Esimerkkiarvonta** (violetti): Violetin laserin valon aallonpituus on $400\,\text{nm}$. Säde vaimennetaan suotimilla niin, että ilmaisimeen osuu $1,00\,\text{nW}$:n teho. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja $c=2{,}998\cdot10^{8}\,\text{m/s}$. **Vastaus: 2,01 1/ns**

### Virhepalautteet

- `e4e2-jouleina`: Käytit fotonin energiaa elektronivoltteina kuin se olisi jouleina. Muunna energia ensin: $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- `e4e2-sekunnissa`: Laskit fotonien määrän sekunnissa. Kysytään määrää nanosekunnissa, ja $1\,\text{s}=10^{9}\,\text{ns}$.
- `e4e2-ylempi`: Käytit vain ylemmän tason energiaa. Fotonin energia on siirtymän kahden tason erotus.
- `e4e2-alempi`: Käytit vain alemman tason energiaa. Fotonin energia on siirtymän kahden tason erotus.
- `e3e1-jouleina`: Käytit fotonin energiaa elektronivoltteina kuin se olisi jouleina. Muunna energia ensin: $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- `e3e1-sekunnissa`: Laskit fotonien määrän sekunnissa. Kysytään määrää nanosekunnissa, ja $1\,\text{s}=10^{9}\,\text{ns}$.
- `e3e1-ylempi`: Käytit vain ylemmän tason energiaa. Fotonin energia on siirtymän kahden tason erotus.
- `e3e1-alempi`: Käytit vain alemman tason energiaa. Fotonin energia on siirtymän kahden tason erotus.
- `e4e1-jouleina`: Käytit fotonin energiaa elektronivoltteina kuin se olisi jouleina. Muunna energia ensin: $1\,\text{eV}=1{,}602\cdot10^{-19}\,\text{J}$.
- `e4e1-sekunnissa`: Laskit fotonien määrän sekunnissa. Kysytään määrää nanosekunnissa, ja $1\,\text{s}=10^{9}\,\text{ns}$.
- `e4e1-ylempi`: Käytit vain ylemmän tason energiaa. Fotonin energia on siirtymän kahden tason erotus.
- `e4e1-alempi`: Käytit vain alemman tason energiaa. Fotonin energia on siirtymän kahden tason erotus.
- `laser-sekunnissa`: Laskit fotonien määrän sekunnissa. Kysytään määrää nanosekunnissa, ja $1\,\text{s}=10^{9}\,\text{ns}$.
- `laser-elektronivoltit`: Jaoit tehon fotonin energialla, joka oli elektronivoltteina. Teho on jouleina sekunnissa, joten myös fotonin energian pitää olla jouleina.

## Elektronin de Broglien aallonpituus (`fy8-r-debroglie`)


### `debroglie-v`

**Tilanteet**

- *rako*: Elektronien kaksoisrakokokeessa jokainen elektroni liikkuu nopeudella ${{v}}\cdot10^{6}\,\text{m/s}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$.
- *putki*: Tyhjiöputkessa elektronisuihkun elektronit liikkuvat nopeudella ${{v}}\cdot10^{6}\,\text{m/s}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$.
- *kide*: Kidediffraktiokokeessa elektronit osuvat ohueen kiteeseen nopeudella ${{v}}\cdot10^{6}\,\text{m/s}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$.

**Kysymys:** Mikä on elektronin de Broglien aallonpituus yksikössä $\text{pm}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $v={{v}}\cdot10^{6}\,\text{m/s}$, $h$ ja $m_\text{e}$. Kysytty: aallonpituus $\lambda$ yksikössä $\text{pm}$.
2. **Periaate.** Liikkuvalla hiukkasella on de Broglien aallonpituus, joka on sitä lyhyempi, mitä suurempi on hiukkasen liikemäärä.
3. **Kaava.** $\lambda=\dfrac{h}{p}$ ja $p=m_\text{e}v$, joten $\lambda=\dfrac{h}{m_\text{e}v}$.
4. **Muunnokset.** $1\,\text{pm}=10^{-12}\,\text{m}$. Nopeus on jo yksikössä $\text{m/s}$, kun kymmenpotenssi on mukana.
5. **Sijoitus.** $\begin{aligned}\lambda&=\dfrac{6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}}{9{,}109\cdot10^{-31}\,\text{kg}\cdot v}\\v&={{v}}\cdot10^{6}\,\text{m/s}\end{aligned}$
6. **Vastaus.** $\lambda={{a}}\,\text{pm}$. Annetuissa arvoissa on kolme merkitsevää numeroa, joten vastauksessa on kolme.
7. **Järkevyys.** Aallonpituus on atomien koon ($10^{-10}\,\text{m}$) luokkaa, joten se voi näkyä diffraktiona kiteessä. Nopeus on alle $4\,\%$ valon nopeudesta, joten suhteellisuuskorjausta ei tarvita.

**Esimerkkiarvonta** (putki): Tyhjiöputkessa elektronisuihkun elektronit liikkuvat nopeudella $6,57\cdot10^{6}\,\text{m/s}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$. **Vastaus: 111 pm**

### `debroglie-u`

**Tilanteet**

- *tykki*: Elektronitykissä elektroni kiihdytetään levosta jännitteellä ${{U}}\,\text{V}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$. Alkeisvaraus on $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *pinta*: Kiteen pintaa tutkitaan elektroneilla, jotka on kiihdytetty levosta jännitteellä ${{U}}\,\text{V}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$. Alkeisvaraus on $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *putki*: Diffraktioputkessa elektroni kiihdytetään levosta jännitteellä ${{U}}\,\text{V}$ ennen kuin se osuu grafiittikalvoon. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$. Alkeisvaraus on $e=1{,}602\cdot10^{-19}\,\text{C}$.

**Kysymys:** Mikä on elektronin de Broglien aallonpituus yksikössä $\text{pm}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$, $h$, $m_\text{e}$ ja $e$. Kysytty: aallonpituus $\lambda$ yksikössä $\text{pm}$.
2. **Periaate.** Sähkökenttä tekee elektroniin työn $eU$, joka muuttuu liike-energiaksi. Liike-energiasta saadaan liikemäärä, ja liikemäärästä de Broglien aallonpituus.
3. **Kaava.** $eU=\dfrac{p^2}{2m_\text{e}}$, joten $p=\sqrt{2m_\text{e}eU}$ ja $\lambda=\dfrac{h}{p}=\dfrac{h}{\sqrt{2m_\text{e}eU}}$.
4. **Muunnokset.** $1\,\text{pm}=10^{-12}\,\text{m}$. Muut yksiköt ovat SI-yksiköitä.
5. **Sijoitus.** $\begin{aligned}\lambda&=\dfrac{6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}}{\sqrt{D}}\\D&=2\cdot9{,}109\cdot10^{-31}\,\text{kg}\\&\quad\cdot1{,}602\cdot10^{-19}\,\text{C}\cdot{{U}}\,\text{V}\end{aligned}$
6. **Vastaus.** $\lambda={{a}}\,\text{pm}$. Annetuissa arvoissa on kolme merkitsevää numeroa, joten vastauksessa on kolme.
7. **Järkevyys.** Aallonpituus on atomien koon luokkaa, joten elektronit voivat diffraktoitua kiteessä. Suurempi jännite antaisi lyhyemmän aallonpituuden.

**Esimerkkiarvonta** (pinta): Kiteen pintaa tutkitaan elektroneilla, jotka on kiihdytetty levosta jännitteellä $357\,\text{V}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$. Alkeisvaraus on $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 64,9 pm**

### Virhepalautteet

- `db-v-ei-potenssia`: Nopeudesta puuttuu kymmenpotenssi $10^{6}$. Sijoita koko nopeus, myös $10^{6}$.
- `db-v-metreina`: Tulos on metreinä. Muunna se pikometreiksi: $1\,\text{pm}=10^{-12}\,\text{m}$.
- `db-v-kaanteinen`: Jako on väärin päin. De Broglien aallonpituus on $\lambda=h/p$, jossa $p$ on nimittäjässä.
- `db-u-ei-kaksi`: Juuren alta puuttuu tekijä 2. Koska $eU=p^2/(2m_\text{e})$, liikemäärä on $p=\sqrt{2m_\text{e}eU}$.
- `db-u-ei-juurta`: Neliöjuuri puuttuu. Liikemäärä on $p=\sqrt{2m_\text{e}eU}$, ei $2m_\text{e}eU$.
- `db-u-metreina`: Tulos on metreinä. Muunna se pikometreiksi: $1\,\text{pm}=10^{-12}\,\text{m}$.

## LEDin kynnysjännite (`fy8-r-led`)


### `led-kuva`

**Tilanteet**

- *merkki*: Laitteen merkkivalon LEDin kynnysjännite on $U_\text{k}={{U}}\,\text{V}$. Kuvassa on mittauksiin sovitettu suora, ja tämänkin LEDin oletetaan olevan sillä. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *koriste*: Koristevalon LEDin kynnysjännite on $U_\text{k}={{U}}\,\text{V}$. Kuvassa on mittauksiin sovitettu suora, ja tämänkin LEDin oletetaan olevan sillä. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *tyo*: Työvalon LEDin kynnysjännite on $U_\text{k}={{U}}\,\text{V}$. Kuvassa on mittauksiin sovitettu suora, ja tämänkin LEDin oletetaan olevan sillä. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.

![](../../../assets/pics/fy8/rutiini-led.png)

Kuvan vaihtoehtoteksti: Kuvaaja: LEDin kynnysjännite U_k (V) valon taajuuden f (10^14 Hz) funktiona. Eriväristen LEDien mittauspisteet ovat lähellä nousevaa suoraa. Vaaka-akseli alkaa arvosta 4 ja pystyakseli arvosta 1,5, ja ruudukko auttaa lukemisessa. Suora kulkee ruudukon pisteiden (4,6; 1,80) ja (7,0; 2,80) kautta.

**Kysymys:** Mikä on kuvan suoran mukaan tämän LEDin valon aallonpituus yksikössä $\text{nm}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $U_\text{k}={{U}}\,\text{V}$, kuvaaja ja $c$. Kysytty: aallonpituus $\lambda$ yksikössä $\text{nm}$.
2. **Periaate.** Suora kertoo, miten kynnysjännite riippuu taajuudesta. Aallonpituus saadaan taajuudesta aaltoliikkeen perusyhtälöllä $c=f\lambda$.
3. **Kaava.** **Kuvaajan lukeminen:** suora kulkee pisteiden, joissa $f_1=4{,}6\cdot10^{14}\,\text{Hz}$, $U_1=1{,}80\,\text{V}$ ja $f_2=7{,}0\cdot10^{14}\,\text{Hz}$, $U_2=2{,}80\,\text{V}$ kautta. Siis $f=f_1+(U_\text{k}-U_1)\dfrac{\Delta f}{\Delta U}$ ja $\lambda=\dfrac{c}{f}$.
4. **Muunnokset.** $\Delta f=2{,}4\cdot10^{14}\,\text{Hz}$ ja $\Delta U=1{,}00\,\text{V}$. Lopuksi $1\,\text{nm}=10^{-9}\,\text{m}$.
5. **Sijoitus.** $\begin{aligned}f&=4{,}6\cdot10^{14}\,\text{Hz}\\&+({{U}}-1{,}80)\,\text{V}\cdot2{,}4\cdot10^{14}\,\tfrac{\text{Hz}}{\text{V}}\\\lambda&=\dfrac{2{,}998\cdot10^{8}\,\text{m/s}}{f}\end{aligned}$
6. **Vastaus.** $\lambda={{a}}\,\text{nm}$. Annetuissa arvoissa on kolme merkitsevää numeroa, joten vastauksessa on kolme.
7. **Järkevyys.** Tulos on näkyvän valon alueella, ja suurempi kynnysjännite vastaa lyhyempää aallonpituutta. Suora ei kulje origon kautta, joten yhtälö $eU_\text{k}=hc/\lambda$ antaisi vain likiarvon.

**Esimerkkiarvonta** (koriste): Koristevalon LEDin kynnysjännite on $U_\text{k}=2,37\,\text{V}$. Kuvassa on mittauksiin sovitettu suora, ja tämänkin LEDin oletetaan olevan sillä. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$. **Vastaus: 502 nm**

### `led-eu`

**Tilanteet**

- *punainen*: Punaisen LEDin valon aallonpituus on $\lambda={{lam}}\,\text{nm}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, valon nopeus $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja alkeisvaraus $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *vihrea*: Vihreän LEDin valon aallonpituus on $\lambda={{lam}}\,\text{nm}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, valon nopeus $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja alkeisvaraus $e=1{,}602\cdot10^{-19}\,\text{C}$.
- *sininen*: Sinisen tai violetin LEDin valon aallonpituus on $\lambda={{lam}}\,\text{nm}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, valon nopeus $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja alkeisvaraus $e=1{,}602\cdot10^{-19}\,\text{C}$.

**Kysymys:** Kuinka suuri on LEDin kynnysjännite arvion $eU_\text{k}=hc/\lambda$ mukaan yksikössä $\text{V}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\lambda={{lam}}\,\text{nm}$, $h$, $c$ ja $e$. Kysytty: kynnysjännite $U_\text{k}$ yksikössä $\text{V}$.
2. **Periaate.** Elektroni saa jännitelähteeltä energian $eU_\text{k}$, ja se luovuttaa sen likimain yhtenä fotonina, jonka energia on $hc/\lambda$.
3. **Kaava.** $eU_\text{k}=\dfrac{hc}{\lambda}$, joten $U_\text{k}=\dfrac{hc}{e\lambda}$.
4. **Muunnokset.** $\lambda={{lam}}\cdot10^{-9}\,\text{m}$, koska $1\,\text{nm}=10^{-9}\,\text{m}$.
5. **Sijoitus.** $\begin{aligned}U_\text{k}&=\dfrac{6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}}{1{,}602\cdot10^{-19}\,\text{C}}\\&\quad\cdot\dfrac{2{,}998\cdot10^{8}\,\text{m/s}}{{{lam}}\cdot10^{-9}\,\text{m}}\end{aligned}$
6. **Vastaus.** $U_\text{k}={{a}}\,\text{V}$. Annetuissa arvoissa on kolme merkitsevää numeroa, joten vastauksessa on kolme.
7. **Järkevyys.** Näkyvän valon fotonin energia on noin $1{,}8$–$3{,}1\,\text{eV}$, joten jännite on samaa luokkaa. Todellinen kynnysjännite voi poiketa tästä arviosta.

**Esimerkkiarvonta** (vihrea): Vihreän LEDin valon aallonpituus on $\lambda=530\,\text{nm}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, valon nopeus $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja alkeisvaraus $e=1{,}602\cdot10^{-19}\,\text{C}$. **Vastaus: 2,34 V**

### Virhepalautteet

- `led-pikkuruutu`: Vaaka-akselin yksi pieni ruutu vastaa taajuutta $0{,}2\cdot10^{14}\,\text{Hz}$, ei $0{,}1\cdot10^{14}\,\text{Hz}$. Laske ruudut kahden numeron väliltä.
- `led-akselin-alku`: Vaaka-akseli ei ala nollasta vaan arvosta $4\cdot10^{14}\,\text{Hz}$. Taajuus on akselilta luettu arvo, ei etäisyys akselin alusta.
- `led-ei-nm`: Aallonpituus on vielä nanometreinä. Muunna se metreiksi: $1\,\text{nm}=10^{-9}\,\text{m}$.
- `led-kaanteinen`: Yhtälö on ratkaistu väärin päin. Yhtälöstä $eU_\text{k}=hc/\lambda$ saadaan $U_\text{k}=hc/(e\lambda)$.

## Näytteen aktiivisuus (`fy8-r-aktiivisuus`)


### `akt-i131`

**Tilanteet**

- *sairaala*: Sairaalan isotooppiosastolle toimitetussa näytteessä on ${{m}}\,\text{ng}$ jodi-131:tä. Puoliintumisaika on $T_{1/2}=8{,}02\,\text{d}$, moolimassa $M=131\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.
- *kalibrointi*: Mittalaitteen kalibrointilähteessä on ${{m}}\,\text{ng}$ jodi-131:tä. Puoliintumisaika on $T_{1/2}=8{,}02\,\text{d}$, moolimassa $M=131\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.
- *laboratorio*: Laboratorion näytteessä on ${{m}}\,\text{ng}$ jodi-131:tä. Puoliintumisaika on $T_{1/2}=8{,}02\,\text{d}$, moolimassa $M=131\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.

**Kysymys:** Mikä on näytteen aktiivisuus yksikössä $\text{MBq}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{ng}$, $T_{1/2}$, $M$ ja $N_\text{A}$. Kysytty: aktiivisuus $A$ yksikössä $\text{MBq}$.
2. **Periaate.** Aktiivisuus on hajoamisten määrä sekunnissa, $A=\lambda N$. Ydinten määrä $N$ saadaan massasta ja hajoamisvakio $\lambda$ puoliintumisajasta.
3. **Kaava.** $\begin{aligned}N&=\dfrac{mN_\text{A}}{M}\\[4pt]\lambda&=\dfrac{\ln 2}{T_{1/2}}\\[4pt]A&=\lambda N\\[4pt]&=\dfrac{\ln 2}{T_{1/2}}\cdot\dfrac{mN_\text{A}}{M}\end{aligned}$
4. **Muunnokset.** $m={{m}}\cdot10^{-9}\,\text{g}$ ja $T_{1/2}=8{,}02\,\text{d}\cdot86\,400\,\tfrac{\text{s}}{\text{d}}$. Lopuksi $1\,\text{MBq}=10^{6}\,\text{Bq}$.
5. **Sijoitus.** $\begin{aligned}A&=\dfrac{\ln 2}{8{,}02\,\text{d}\cdot86\,400\,\tfrac{\text{s}}{\text{d}}}\\&\quad\cdot\dfrac{{{m}}\cdot10^{-9}\,\text{g}}{131\,\text{g/mol}}\\&\quad\cdot6{,}022\cdot10^{23}\,\text{mol}^{-1}\end{aligned}$
6. **Vastaus.** $A={{a}}\,\text{MBq}$. Massassa, puoliintumisajassa ja moolimassassa on kolme merkitsevää numeroa, joten vastauksessa on kolme.
7. **Järkevyys.** Ytimiä $N=mN_\text{A}/M$ on noin $10^{12}$–$10^{14}$, ja sekunnissa niistä hajoaa vain pieni osa. Lyhyempi puoliintumisaika antaisi samasta ydinmäärästä suuremman aktiivisuuden.

**Esimerkkiarvonta** (kalibrointi): Mittalaitteen kalibrointilähteessä on $2,85\,\text{ng}$ jodi-131:tä. Puoliintumisaika on $T_{1/2}=8{,}02\,\text{d}$, moolimassa $M=131\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$. **Vastaus: 13,1 MBq**

### `akt-f18`

**Tilanteet**

- *pet*: PET-kuvausta varten mitatussa annoksessa on ${{m}}\,\text{pg}$ fluori-18:aa. Puoliintumisaika on $T_{1/2}=110\,\text{min}$, moolimassa $M=18{,}0\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.
- *tutkimus*: Tutkimuslaboratorion näytteessä on ${{m}}\,\text{pg}$ fluori-18:aa. Puoliintumisaika on $T_{1/2}=110\,\text{min}$, moolimassa $M=18{,}0\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.
- *elain*: Koe-eläimen PET-kuvaukseen mitatussa annoksessa on ${{m}}\,\text{pg}$ fluori-18:aa. Puoliintumisaika on $T_{1/2}=110\,\text{min}$, moolimassa $M=18{,}0\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.

**Kysymys:** Mikä on näytteen aktiivisuus yksikössä $\text{MBq}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{pg}$, $T_{1/2}$, $M$ ja $N_\text{A}$. Kysytty: aktiivisuus $A$ yksikössä $\text{MBq}$.
2. **Periaate.** Aktiivisuus on hajoamisten määrä sekunnissa, $A=\lambda N$. Ydinten määrä $N$ saadaan massasta ja hajoamisvakio $\lambda$ puoliintumisajasta.
3. **Kaava.** $\begin{aligned}N&=\dfrac{mN_\text{A}}{M}\\[4pt]\lambda&=\dfrac{\ln 2}{T_{1/2}}\\[4pt]A&=\lambda N\\[4pt]&=\dfrac{\ln 2}{T_{1/2}}\cdot\dfrac{mN_\text{A}}{M}\end{aligned}$
4. **Muunnokset.** $m={{m}}\cdot10^{-12}\,\text{g}$ ja $T_{1/2}=110\,\text{min}\cdot60\,\tfrac{\text{s}}{\text{min}}$. Lopuksi $1\,\text{MBq}=10^{6}\,\text{Bq}$.
5. **Sijoitus.** $\begin{aligned}A&=\dfrac{\ln 2}{110\,\text{min}\cdot60\,\tfrac{\text{s}}{\text{min}}}\\&\quad\cdot\dfrac{{{m}}\cdot10^{-12}\,\text{g}}{18{,}0\,\text{g/mol}}\\&\quad\cdot6{,}022\cdot10^{23}\,\text{mol}^{-1}\end{aligned}$
6. **Vastaus.** $A={{a}}\,\text{MBq}$. Massassa, puoliintumisajassa ja moolimassassa on kolme merkitsevää numeroa, joten vastauksessa on kolme.
7. **Järkevyys.** Ytimiä $N=mN_\text{A}/M$ on noin $10^{10}$–$10^{13}$, ja sekunnissa niistä hajoaa vain pieni osa. Lyhyempi puoliintumisaika antaisi samasta ydinmäärästä suuremman aktiivisuuden.

**Esimerkkiarvonta** (elain): Koe-eläimen PET-kuvaukseen mitatussa annoksessa on $3,95\,\text{pg}$ fluori-18:aa. Puoliintumisaika on $T_{1/2}=110\,\text{min}$, moolimassa $M=18{,}0\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$. **Vastaus: 13,9 MBq**

### `akt-tc99m`

**Tilanteet**

- *kuvaus*: Isotooppikuvauksen annoksessa on ${{m}}\,\text{ng}$ teknetium-99m:ää. Puoliintumisaika on $T_{1/2}=6{,}01\,\text{h}$, moolimassa $M=99{,}0\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.
- *generaattori*: Teknetiumgeneraattorista otetussa näytteessä on ${{m}}\,\text{ng}$ teknetium-99m:ää. Puoliintumisaika on $T_{1/2}=6{,}01\,\text{h}$, moolimassa $M=99{,}0\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.
- *laboratorio*: Laboratorion näytteessä on ${{m}}\,\text{ng}$ teknetium-99m:ää. Puoliintumisaika on $T_{1/2}=6{,}01\,\text{h}$, moolimassa $M=99{,}0\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$.

**Kysymys:** Mikä on näytteen aktiivisuus yksikössä $\text{MBq}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{ng}$, $T_{1/2}$, $M$ ja $N_\text{A}$. Kysytty: aktiivisuus $A$ yksikössä $\text{MBq}$.
2. **Periaate.** Aktiivisuus on hajoamisten määrä sekunnissa, $A=\lambda N$. Ydinten määrä $N$ saadaan massasta ja hajoamisvakio $\lambda$ puoliintumisajasta.
3. **Kaava.** $\begin{aligned}N&=\dfrac{mN_\text{A}}{M}\\[4pt]\lambda&=\dfrac{\ln 2}{T_{1/2}}\\[4pt]A&=\lambda N\\[4pt]&=\dfrac{\ln 2}{T_{1/2}}\cdot\dfrac{mN_\text{A}}{M}\end{aligned}$
4. **Muunnokset.** $m={{m}}\cdot10^{-9}\,\text{g}$ ja $T_{1/2}=6{,}01\,\text{h}\cdot3600\,\tfrac{\text{s}}{\text{h}}$. Lopuksi $1\,\text{MBq}=10^{6}\,\text{Bq}$.
5. **Sijoitus.** $\begin{aligned}A&=\dfrac{\ln 2}{6{,}01\,\text{h}\cdot3600\,\tfrac{\text{s}}{\text{h}}}\\&\quad\cdot\dfrac{{{m}}\cdot10^{-9}\,\text{g}}{99{,}0\,\text{g/mol}}\\&\quad\cdot6{,}022\cdot10^{23}\,\text{mol}^{-1}\end{aligned}$
6. **Vastaus.** $A={{a}}\,\text{MBq}$. Massassa, puoliintumisajassa ja moolimassassa on kolme merkitsevää numeroa, joten vastauksessa on kolme.
7. **Järkevyys.** Ytimiä $N=mN_\text{A}/M$ on noin $10^{12}$–$10^{14}$, ja sekunnissa niistä hajoaa vain pieni osa. Lyhyempi puoliintumisaika antaisi samasta ydinmäärästä suuremman aktiivisuuden.

**Esimerkkiarvonta** (generaattori): Teknetiumgeneraattorista otetussa näytteessä on $1,96\,\text{ng}$ teknetium-99m:ää. Puoliintumisaika on $T_{1/2}=6{,}01\,\text{h}$, moolimassa $M=99{,}0\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$. **Vastaus: 382 MBq**

### Virhepalautteet

- `akt-i131-ei-sek`: Puoliintumisaikaa ei ole muunnettu sekunneiksi. Becquerel on yksi hajoaminen sekunnissa, joten $T_{1/2}$ on annettava sekunteina.
- `akt-i131-ei-ln2`: Kertoimesta puuttuu $\ln 2$. Hajoamisvakio on $\lambda=\ln 2/T_{1/2}$, ei $1/T_{1/2}$.
- `akt-i131-ei-ng`: Massa on käytetty grammoina muuntamatta. Muunna nanogrammat: $1\,\text{ng}=10^{-9}\,\text{g}$.
- `akt-f18-ei-sek`: Puoliintumisaikaa ei ole muunnettu sekunneiksi. Becquerel on yksi hajoaminen sekunnissa, joten $T_{1/2}$ on annettava sekunteina.
- `akt-f18-ei-ln2`: Kertoimesta puuttuu $\ln 2$. Hajoamisvakio on $\lambda=\ln 2/T_{1/2}$, ei $1/T_{1/2}$.
- `akt-tc-ei-sek`: Puoliintumisaikaa ei ole muunnettu sekunneiksi. Becquerel on yksi hajoaminen sekunnissa, joten $T_{1/2}$ on annettava sekunteina.
- `akt-tc-ei-ln2`: Kertoimesta puuttuu $\ln 2$. Hajoamisvakio on $\lambda=\ln 2/T_{1/2}$, ei $1/T_{1/2}$.
- `akt-tc-ei-ng`: Massa on käytetty grammoina muuntamatta. Muunna nanogrammat: $1\,\text{ng}=10^{-9}\,\text{g}$.
- `akt-f18-ei-pg`: Massa on käytetty grammoina muuntamatta. Muunna pikogrammat: $1\,\text{pg}=10^{-12}\,\text{g}$.

## Säteilyannos (`fy8-r-annos`)


### `d`

**Tilanteet**

- *keuhkot*: Keuhkoihin, joiden massa on ${{m}}\,\text{kg}$, absorboituu säteilystä energia ${{E}}\,\text{mJ}$.
- *maksa*: Maksaan, jonka massa on ${{m}}\,\text{kg}$, absorboituu säteilystä energia ${{E}}\,\text{mJ}$.
- *aivot*: Aivoihin, joiden massa on ${{m}}\,\text{kg}$, absorboituu säteilystä energia ${{E}}\,\text{mJ}$.

**Kysymys:** Kuinka suuri on absorboitunut annos yksikössä $\text{mGy}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{mJ}$, $m={{m}}\,\text{kg}$. Kysytty: absorboitunut annos $D$.
2. **Periaate.** Absorboitunut annos on kudoksen absorboima energia jaettuna sen massalla.
3. **Kaava.** $D=\dfrac{E}{m}$
4. **Muunnokset.** Energia on millijouleina ja massa kilogrammoina, joten osamäärä tulee suoraan milliyksikköinä: $1\,\tfrac{\text{mJ}}{\text{kg}}=1\,\text{mGy}$.
5. **Sijoitus.** $D=\dfrac{ {{E}}\,\text{mJ} }{ {{m}}\,\text{kg} }$
6. **Vastaus.** $D={{a}}\,\text{mGy}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: $Dm$ antaa takaisin energian: ${{a}}\,\text{mGy}\cdot{{m}}\,\text{kg}\approx{{E}}\,\text{mJ}$.

**Esimerkkiarvonta** (maksa): Maksaan, jonka massa on $1,38\,\text{kg}$, absorboituu säteilystä energia $2,95\,\text{mJ}$. **Vastaus: 2,14 mGy**

### `ht`

**Tilanteet**

- *keuhkot*: Hengitetystä radonista keuhkoihin, joiden massa on ${{m}}\,\text{kg}$, absorboituu alfasäteilystä energia ${{E}}\,\text{mJ}$. Alfasäteilyn painotuskerroin on $w_\text{R}={{wr}}$.
- *luuydin*: Elimistöön joutunut alfasäteilijä antaa punaiseen luuytimeen, jonka massa on ${{m}}\,\text{kg}$, energian ${{E}}\,\text{mJ}$. Alfasäteilyn painotuskerroin on $w_\text{R}={{wr}}$.
- *mahalaukku*: Nielty alfasäteilijä antaa mahalaukun seinämään, jonka massa on ${{m}}\,\text{kg}$, energian ${{E}}\,\text{mJ}$. Alfasäteilyn painotuskerroin on $w_\text{R}={{wr}}$.

**Kysymys:** Kuinka suuri on kudoksen ekvivalenttiannos yksikössä $\text{mSv}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{mJ}$, $m={{m}}\,\text{kg}$, $w_\text{R}={{wr}}$. Kysytty: ekvivalenttiannos $H_\text{T}$.
2. **Periaate.** Ensin lasketaan absorboitunut annos. Ekvivalenttiannos ottaa lisäksi huomioon säteilylajin painotuskertoimella $w_\text{R}$.
3. **Kaava.** $H_\text{T}=w_\text{R}D=w_\text{R}\dfrac{E}{m}$
4. **Muunnokset.** Koska $1\,\tfrac{\text{mJ}}{\text{kg}}=1\,\text{mGy}$ ja $w_\text{R}$ on paljas luku, tulos tulee yksikössä $\text{mSv}$.
5. **Sijoitus.** $H_\text{T}={{wr}}\cdot\dfrac{ {{E}}\,\text{mJ} }{ {{m}}\,\text{kg} }$
6. **Vastaus.** $H_\text{T}={{a}}\,\text{mSv}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Alfasäteily jättää tiheän ionisaatiojäljen, joten sen ekvivalenttiannos on $w_\text{R}={{wr}}$ kertaa suurempi kuin absorboitunut annos luvuin ilmaistuna.

**Esimerkkiarvonta** (luuydin): Elimistöön joutunut alfasäteilijä antaa punaiseen luuytimeen, jonka massa on $1,41\,\text{kg}$, energian $2,88\,\text{mJ}$. Alfasäteilyn painotuskerroin on $w_\text{R}=20$. **Vastaus: 40,9 mSv**

### `he`

**Tilanteet**

- *keuhkot*: Hengitetystä radonista keuhkoihin, joiden massa on ${{m}}\,\text{kg}$, absorboituu alfasäteilystä energia ${{E}}\,\text{mJ}$. Alfasäteilyn painotuskerroin on $w_\text{R}={{wr}}$. Kudoksen painotuskerroin on $w_\text{T}={{wt}}$. Muut kudokset eivät saa säteilyä.
- *luuydin*: Elimistöön joutunut alfasäteilijä antaa punaiseen luuytimeen, jonka massa on ${{m}}\,\text{kg}$, energian ${{E}}\,\text{mJ}$. Alfasäteilyn painotuskerroin on $w_\text{R}={{wr}}$. Kudoksen painotuskerroin on $w_\text{T}={{wt}}$. Muut kudokset eivät saa säteilyä.
- *mahalaukku*: Nielty alfasäteilijä antaa mahalaukun seinämään, jonka massa on ${{m}}\,\text{kg}$, energian ${{E}}\,\text{mJ}$. Alfasäteilyn painotuskerroin on $w_\text{R}={{wr}}$. Kudoksen painotuskerroin on $w_\text{T}={{wt}}$. Muut kudokset eivät saa säteilyä.

**Kysymys:** Kuinka suuri on efektiivinen annos yksikössä $\text{mSv}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{mJ}$, $m={{m}}\,\text{kg}$, $w_\text{R}={{wr}}$, $w_\text{T}={{wt}}$. Kysytty: efektiivinen annos $H_\text{E}$.
2. **Periaate.** Efektiivinen annos painottaa ekvivalenttiannosta kudoksen herkkyydellä. Vain yksi kudos säteilytetään, joten summassa on yksi termi.
3. **Kaava.** $H_\text{E}=w_\text{T}H_\text{T}=w_\text{T}w_\text{R}\dfrac{E}{m}$
4. **Muunnokset.** Koska $1\,\tfrac{\text{mJ}}{\text{kg}}=1\,\text{mGy}$ ja kertoimet ovat paljaita lukuja, tulos tulee yksikössä $\text{mSv}$.
5. **Sijoitus.** $H_\text{E}={{wt}}\cdot{{wr}}\cdot\dfrac{ {{E}}\,\text{mJ} }{ {{m}}\,\text{kg} }$
6. **Vastaus.** $H_\text{E}={{a}}\,\text{mSv}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Efektiivinen annos on pienempi kuin kudoksen ekvivalenttiannos, koska $w_\text{T}={{wt}}<1$.

**Esimerkkiarvonta** (luuydin): Elimistöön joutunut alfasäteilijä antaa punaiseen luuytimeen, jonka massa on $1,49\,\text{kg}$, energian $3,06\,\text{mJ}$. Alfasäteilyn painotuskerroin on $w_\text{R}=20$. Kudoksen painotuskerroin on $w_\text{T}=0,12$. Muut kudokset eivät saa säteilyä. **Vastaus: 4,93 mSv**

### `kuva`

**Tilanteet**

- *seina5*: Työntekijä huoltaa laitetta betoniseinän takana. Seinän paksuus on $5{,}0\,\text{cm}$. Kuvassa on annosnopeus betonin paksuuden funktiona. Työntekijä on seinän takana ${{t}}\,\text{h}$.
- *seina10*: Säteilylähteen ja valvomon välissä on betoniseinä. Seinän paksuus on $10\,\text{cm}$. Kuvassa on annosnopeus betonin paksuuden funktiona. Työntekijä on seinän takana ${{t}}\,\text{h}$.
- *seina15*: Varastotyöntekijä työskentelee säteilylähteen varaston betoniseinän takana. Seinän paksuus on $15\,\text{cm}$. Kuvassa on annosnopeus betonin paksuuden funktiona. Työntekijä on seinän takana ${{t}}\,\text{h}$.

![](../../../assets/pics/fy8/rutiini-betoni.png)

Kuvan vaihtoehtoteksti: Kuvaaja: annosnopeus betonin paksuuden funktiona. Vaaka-akselilla on paksuus senttimetreinä, pystyakselilla annosnopeus mikrosieverteinä tunnissa. Käyrä laskee loiventuen. Käyrä kulkee ruudukon pisteiden (0; 80), (5; 40), (10; 20), (15; 10) ja (20; 5) kautta.

**Kysymys:** Kuinka suuren annoksen työntekijä saa yksikössä $\mu\text{Sv}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $t={{t}}\,\text{h}$ ja seinän paksuus. Kysytty: annos $H$.
2. **Periaate.** Annosnopeus pysyy vakiona, joten annos on annosnopeus kertaa aika. Annosnopeus seinän takana luetaan kuvasta seinän paksuuden kohdalta: $\dot{H}={{r}}\,\mu\text{Sv/h}$.
3. **Kaava.** $H=\dot{H}t$
4. **Muunnokset.** Ei tarvita: annosnopeus on yksikössä $\mu\text{Sv/h}$ ja aika tunteina.
5. **Sijoitus.** $H={{r}}\,\mu\text{Sv/h}\cdot{{t}}\,\text{h}$
6. **Vastaus.** $H={{a}}\,\mu\text{Sv}$. Vastaus annetaan kolmella merkitsevällä numerolla kuten aika; kuvasta luettu arvo on tasan ruudukon viivalla.
7. **Järkevyys.** Ilman seinää annosnopeus olisi $80\,\mu\text{Sv/h}$, joten seinän takana annos on pienempi.

**Esimerkkiarvonta** (seina10): Säteilylähteen ja valvomon välissä on betoniseinä. Seinän paksuus on $10\,\text{cm}$. Kuvassa on annosnopeus betonin paksuuden funktiona. Työntekijä on seinän takana $4,52\,\text{h}$. **Vastaus: 90,4 µSv**

### Virhepalautteet

- `d-kerrottu`: Energia on kerrottu massalla. Absorboitunut annos on energia jaettuna massalla: $D=\dfrac{E}{m}$.
- `d-kaannetty`: Jakolasku on väärin päin. Annos kertoo energian massaa kohti: $D=\dfrac{E}{m}$.
- `ht-ilman-wr`: Säteilyn painotuskerroin puuttuu, joten tulos on absorboitunut annos. Ekvivalenttiannos on $H_\text{T}=w_\text{R}D$.
- `ht-jaettu-wr`: Painotuskertoimella on jaettu. Haitallisempi säteily suurentaa annosta: $H_\text{T}=w_\text{R}D$.
- `ht-ilman-massaa`: Energiaa ei ole jaettu massalla. Ensin lasketaan $D=\dfrac{E}{m}$ ja sitten $H_\text{T}=w_\text{R}D$.
- `he-ilman-wr`: Säteilyn painotuskerroin $w_\text{R}$ puuttuu. Ensin $H_\text{T}=w_\text{R}D$, sitten $H_\text{E}=w_\text{T}H_\text{T}$.
- `he-ilman-wt`: Kudoksen painotuskerroin $w_\text{T}$ puuttuu, joten tulos on ekvivalenttiannos. Efektiivinen annos on $H_\text{E}=w_\text{T}H_\text{T}$.
- `he-jaettu-wt`: Kudoksen painotuskertoimella on jaettu. Se on alle yksi ja pienentää annosta: $H_\text{E}=w_\text{T}H_\text{T}$.
- `he-ilman-massaa`: Energiaa ei ole jaettu massalla. Annos on aina energiaa massaa kohti: $D=\dfrac{E}{m}$.
- `kuva-ilman-suojaa`: Annosnopeus on luettu kohdasta, jossa betonia ei ole. Lue kuvasta arvo seinän paksuuden kohdalta.
- `kuva-jaettu`: Annosnopeus on jaettu ajalla. Annos kasvaa ajan mukana: $H=\dot{H}t$.

## Massa ja energia (`fy8-r-massa-energia`)


### `defekti`

**Tilanteet**

- *reaktio*: Ydinreaktiossa massa pienenee määrällä $\Delta m={{dm}}\,\text{u}$. Käytä arvoa $1\,\text{u}\cdot c^{2}=931{,}5\,\text{MeV}$.
- *fuusio*: Fuusioreaktiossa syntyvien hiukkasten yhteismassa on $\Delta m={{dm}}\,\text{u}$ pienempi kuin lähtöytimien. Käytä arvoa $1\,\text{u}\cdot c^{2}=931{,}5\,\text{MeV}$.
- *alfa*: Alfahajoamisessa tytärytimen ja alfahiukkasen yhteismassa on $\Delta m={{dm}}\,\text{u}$ pienempi kuin emoytimen. Käytä arvoa $1\,\text{u}\cdot c^{2}=931{,}5\,\text{MeV}$.

**Kysymys:** Kuinka paljon energiaa vapautuu yksikössä $\text{MeV}$?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $\Delta m={{dm}}\,\text{u}$ ja $1\,\text{u}\cdot c^{2}=931{,}5\,\text{MeV}$. Kysytty: vapautuva energia $E$.
2. **Periaate.** Massan ja energian ekvivalenssin mukaan massan pienenemistä vastaava energia vapautuu reaktiossa.
3. **Kaava.** $E=\Delta m\,c^{2}$
4. **Muunnokset.** Massa on atomimassayksikköinä, joten sijoitetaan yksikön paikalle $1\,\text{u}\cdot c^{2}$. Tekijä $c^{2}$ on tällöin mukana.
5. **Sijoitus.** $E={{dm}}\cdot931{,}5\,\text{MeV}$
6. **Vastaus.** $E={{a}}\,\text{MeV}$. Massan muutoksessa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: yhden atomimassayksikön suuruinen massa vastaa lähes gigaelektronivolttia, joten tuhannesosat antavat megaelektronivoltteja.

**Esimerkkiarvonta** (fuusio): Fuusioreaktiossa syntyvien hiukkasten yhteismassa on $\Delta m=0,00707\,\text{u}$ pienempi kuin lähtöytimien. Käytä arvoa $1\,\text{u}\cdot c^{2}=931{,}5\,\text{MeV}$. **Vastaus: 6,59 MeV**

### `teho-massa`

**Tilanteet**

- *pieni*: Ydinvoimalassa pienen painevesireaktorin lämpöteho on ${{P}}\,\text{GW}$, ja reaktori käy tällä teholla ${{t}}\,\text{d}$. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *keski*: Ydinvoimalassa kiehutusvesireaktorin lämpöteho on ${{P}}\,\text{GW}$, ja reaktori käy tällä teholla ${{t}}\,\text{d}$. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *suuri*: Ydinvoimalassa suuren painevesireaktorin lämpöteho on ${{P}}\,\text{GW}$, ja reaktori käy tällä teholla ${{t}}\,\text{d}$. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.

**Kysymys:** Kuinka monta grammaa polttoaineen massa pienenee tänä aikana?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{GW}$, $t={{t}}\,\text{d}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$. Kysytty: massan pieneneminen $\Delta m$.
2. **Periaate.** Reaktorin tuottama energia on teho kertaa aika. Tämä energia vastaa massan pienenemistä.
3. **Kaava.** $\begin{aligned}E&=Pt\\E&=\Delta m\,c^{2}\\\Delta m&=\dfrac{Pt}{c^{2}}\end{aligned}$
4. **Muunnokset.** $1\,\text{GW}=10^{9}\,\text{W}$ ja $1\,\text{d}=86\,400\,\text{s}$. Tulos on kilogrammoina ja muunnetaan grammoiksi.
5. **Sijoitus.** $\begin{aligned}E&={{P}}\cdot10^{9}\,\text{W}\\&\quad\cdot{{t}}\cdot86\,400\,\text{s}\\\Delta m&=\dfrac{E}{(2{,}998\cdot10^{8}\,\text{m/s})^{2}}\end{aligned}$
6. **Vastaus.** $\Delta m={{a}}\,\text{g}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Gigawattiluokan reaktorissa polttoaineen massa pienenee vain grammoja tai satoja grammoja kuukausissa, koska $c^{2}$ on valtava.

**Esimerkkiarvonta** (keski): Ydinvoimalassa kiehutusvesireaktorin lämpöteho on $2,53\,\text{GW}$, ja reaktori käy tällä teholla $30,2\,\text{d}$. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$. **Vastaus: 73,4 g**

### `teho-aika`

**Tilanteet**

- *pieni*: Ydinvoimalassa pienen painevesireaktorin lämpöteho on ${{P}}\,\text{GW}$. Polttoaineen massa pienenee ydinreaktioissa yhteensä ${{dm}}\,\text{g}$. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *keski*: Ydinvoimalassa kiehutusvesireaktorin lämpöteho on ${{P}}\,\text{GW}$. Polttoaineen massa pienenee ydinreaktioissa yhteensä ${{dm}}\,\text{g}$. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.
- *suuri*: Ydinvoimalassa suuren painevesireaktorin lämpöteho on ${{P}}\,\text{GW}$. Polttoaineen massa pienenee ydinreaktioissa yhteensä ${{dm}}\,\text{g}$. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$.

**Kysymys:** Kuinka monessa vuorokaudessa massa pienenee näin paljon, kun teho pysyy samana?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{GW}$, $\Delta m={{dm}}\,\text{g}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$. Kysytty: aika $t$.
2. **Periaate.** Massan pienenemistä vastaava energia tuotetaan vakioteholla, joten energia on sekä $\Delta m\,c^{2}$ että $Pt$.
3. **Kaava.** $\begin{aligned}Pt&=\Delta m\,c^{2}\\t&=\dfrac{\Delta m\,c^{2}}{P}\end{aligned}$
4. **Muunnokset.** $1\,\text{g}=10^{-3}\,\text{kg}$, $1\,\text{GW}=10^{9}\,\text{W}$ ja $1\,\text{d}=86\,400\,\text{s}$.
5. **Sijoitus.** $\begin{aligned}E&={{dm}}\cdot10^{-3}\,\text{kg}\\&\quad\cdot(2{,}998\cdot10^{8}\,\text{m/s})^{2}\\t&=\dfrac{E}{ {{P}}\cdot10^{9}\,\text{W} }\cdot\dfrac{1\,\text{d}}{86\,400\,\text{s}}\end{aligned}$
6. **Vastaus.** $t={{a}}\,\text{d}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: suurempi teho kuluttaa saman massan lyhyemmässä ajassa, ja suurempi massan muutos vie pidemmän ajan.

**Esimerkkiarvonta** (keski): Ydinvoimalassa kiehutusvesireaktorin lämpöteho on $2,30\,\text{GW}$. Polttoaineen massa pienenee ydinreaktioissa yhteensä $61,4\,\text{g}$. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$. **Vastaus: 27,8 d**

### Virhepalautteet

- `defekti-jaettu`: Massan muutos on jaettu luvulla. Energia saadaan kertomalla, koska $1\,\text{u}\cdot c^{2}=931{,}5\,\text{MeV}$.
- `defekti-kilo`: Tulos on kiloelektronivoltteina. Kun käytät lukua megaelektronivoltteina, tuhannella ei kerrota.
- `defekti-kaannetty`: Jakolasku on väärin päin. Energia kasvaa massan muutoksen mukana, joten kerrotaan massan muutos vakiolla.
- `teho-massa-ilman-nelioa`: Valon nopeutta ei ole korotettu toiseen. Energian ja massan yhteys on $E=\Delta m\,c^{2}$.
- `teho-massa-tunnit`: Vuorokaudet on kerrottu luvulla 3600, joka on yhden tunnin sekuntimäärä. Vuorokaudessa on $86\,400\,\text{s}$.
- `teho-massa-kg`: Tulos on kilogrammoina. Kysytty yksikkö on gramma, joten muunna kilogrammat grammoiksi.
- `teho-aika-g`: Massa on sijoitettu grammoina. Energian laskussa massan pitää olla kilogrammoina.
- `teho-aika-sekunnit`: Tulos on sekunteina. Muunna se vuorokausiksi: $1\,\text{d}=86\,400\,\text{s}$.
- `teho-aika-ilman-nelioa`: Valon nopeutta ei ole korotettu toiseen. Energian ja massan yhteys on $E=\Delta m\,c^{2}$.
- `teho-aika-tunnit`: Sekunnit on muunnettu tunneiksi, mutta kysytty yksikkö on vuorokausi.

## Hajoamisyhtälöt (`fy8-r-hajoamisyhtalot`)


### `alfa-ra226`

**Tilanne**

Ydin radium-226 (${}^{226}_{88}\text{Ra}$) hajoaa alfahajoamisella.

**Kysymys:** Mikä tytärydin syntyy?

**Vaihtoehdot** (ensimmäinen on oikea):

- radon-222 ($A=222$, $Z=86$)
- radon-226 ($A=226$, $Z=86$)
- radium-222 ($A=222$, $Z=88$)
- polonium-224 ($A=224$, $Z=84$)

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: emoydin ${}^{226}_{88}\text{Ra}$ ($A=226$, $Z=88$). Kysytty: tytärydin.
2. **Periaate.** Alfahiukkasessa on kaksi protonia ja kaksi neutronia. Massalukujen summa ja varauslukujen summa säilyvät.
3. **Kaava.** ${}^{A}_{Z}\text{X}\to{}^{A-4}_{Z-2}\text{Y}+{}^{4}_{2}\text{He}$ $\begin{aligned}A'&=A-4\\Z'&=Z-2\end{aligned}$
4. **Muunnokset.** Muunnoksia ei tarvita, koska massaluku ja järjestysluku ovat kokonaislukuja.
5. **Sijoitus.** $\begin{aligned}A'&=226-4=222\\Z'&=88-2=86\end{aligned}$
6. **Vastaus.** Järjestysluku $86$ vastaa alkuainetta radon, joten syntyy radon-222. Luvut ovat lukumääriä, joten merkitseviä numeroita ei tarvitse miettiä.
7. **Järkevyys.** Tarkistus: massaluvut $222+4=226$ ja varausluvut $86+2=88$ täsmäävät molemmin puolin.

### `bm-c14`

**Tilanne**

Ydin hiili-14 (${}^{14}_{6}\text{C}$) hajoaa beeta miinus -hajoamisella.

**Kysymys:** Mikä tytärydin syntyy?

**Vaihtoehdot** (ensimmäinen on oikea):

- typpi-14 ($A=14$, $Z=7$)
- boori-14 ($A=14$, $Z=5$)
- hiili-13 ($A=13$, $Z=6$)
- typpi-13 ($A=13$, $Z=7$)

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: emoydin ${}^{14}_{6}\text{C}$ ($A=14$, $Z=6$). Kysytty: tytärydin.
2. **Periaate.** Neutroni muuttuu protoniksi, ja ytimestä lähtee elektroni ja antineutriino. Massalukujen summa ja varauslukujen summa säilyvät.
3. **Kaava.** ${}^{A}_{Z}\text{X}\to{}^{A}_{Z+1}\text{Y}+{}^{0}_{-1}\text{e}+\bar{\nu}$ $\begin{aligned}A'&=A\\Z'&=Z+1\end{aligned}$
4. **Muunnokset.** Muunnoksia ei tarvita, koska massaluku ja järjestysluku ovat kokonaislukuja.
5. **Sijoitus.** $\begin{aligned}A'&=14\\Z'&=6+1=7\end{aligned}$
6. **Vastaus.** Järjestysluku $7$ vastaa alkuainetta typpi, joten syntyy typpi-14. Luvut ovat lukumääriä, joten merkitseviä numeroita ei tarvitse miettiä.
7. **Järkevyys.** Tarkistus: massaluvut $14+0=14$ ja varausluvut $7-1=6$ täsmäävät molemmin puolin.

### `bp-f18`

**Tilanne**

Ydin fluori-18 (${}^{18}_{9}\text{F}$) hajoaa beeta plus -hajoamisella.

**Kysymys:** Mikä tytärydin syntyy?

**Vaihtoehdot** (ensimmäinen on oikea):

- happi-18 ($A=18$, $Z=8$)
- neon-18 ($A=18$, $Z=10$)
- happi-17 ($A=17$, $Z=8$)
- happi-19 ($A=19$, $Z=8$)

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: emoydin ${}^{18}_{9}\text{F}$ ($A=18$, $Z=9$). Kysytty: tytärydin.
2. **Periaate.** Protoni muuttuu neutroniksi, ja ytimestä lähtee positroni ja neutriino. Massalukujen summa ja varauslukujen summa säilyvät.
3. **Kaava.** ${}^{A}_{Z}\text{X}\to{}^{A}_{Z-1}\text{Y}+{}^{0}_{+1}\text{e}+\nu$ $\begin{aligned}A'&=A\\Z'&=Z-1\end{aligned}$
4. **Muunnokset.** Muunnoksia ei tarvita, koska massaluku ja järjestysluku ovat kokonaislukuja.
5. **Sijoitus.** $\begin{aligned}A'&=18\\Z'&=9-1=8\end{aligned}$
6. **Vastaus.** Järjestysluku $8$ vastaa alkuainetta happi, joten syntyy happi-18. Luvut ovat lukumääriä, joten merkitseviä numeroita ei tarvitse miettiä.
7. **Järkevyys.** Tarkistus: massaluvut $18+0=18$ ja varausluvut $8+1=9$ täsmäävät molemmin puolin.

### Kaikki 24 ydintä ja vaihtoehdot

Tekstit ovat samanlaiset kuin yllä; vain ydin ja luvut vaihtuvat.

- `alfa-ra226`: radon-222 ($A=222$, $Z=86$) / radon-226 ($A=226$, $Z=86$) / radium-222 ($A=222$, $Z=88$) / polonium-224 ($A=224$, $Z=84$)
- `alfa-u238`: torium-234 ($A=234$, $Z=90$) / torium-238 ($A=238$, $Z=90$) / uraani-234 ($A=234$, $Z=92$) / radium-236 ($A=236$, $Z=88$)
- `alfa-rn222`: polonium-218 ($A=218$, $Z=84$) / polonium-222 ($A=222$, $Z=84$) / radon-218 ($A=218$, $Z=86$) / lyijy-220 ($A=220$, $Z=82$)
- `alfa-am241`: neptunium-237 ($A=237$, $Z=93$) / neptunium-241 ($A=241$, $Z=93$) / amerikium-237 ($A=237$, $Z=95$) / protaktinium-239 ($A=239$, $Z=91$)
- `alfa-po210`: lyijy-206 ($A=206$, $Z=82$) / lyijy-210 ($A=210$, $Z=82$) / polonium-206 ($A=206$, $Z=84$) / elohopea-208 ($A=208$, $Z=80$)
- `alfa-th232`: radium-228 ($A=228$, $Z=88$) / radium-232 ($A=232$, $Z=88$) / torium-228 ($A=228$, $Z=90$) / radon-230 ($A=230$, $Z=86$)
- `alfa-pu239`: uraani-235 ($A=235$, $Z=92$) / uraani-239 ($A=239$, $Z=92$) / plutonium-235 ($A=235$, $Z=94$) / torium-237 ($A=237$, $Z=90$)
- `alfa-po218`: lyijy-214 ($A=214$, $Z=82$) / lyijy-218 ($A=218$, $Z=82$) / polonium-214 ($A=214$, $Z=84$) / elohopea-216 ($A=216$, $Z=80$)
- `bm-c14`: typpi-14 ($A=14$, $Z=7$) / boori-14 ($A=14$, $Z=5$) / hiili-13 ($A=13$, $Z=6$) / typpi-13 ($A=13$, $Z=7$)
- `bm-cs137`: barium-137 ($A=137$, $Z=56$) / ksenon-137 ($A=137$, $Z=54$) / cesium-136 ($A=136$, $Z=55$) / barium-136 ($A=136$, $Z=56$)
- `bm-co60`: nikkeli-60 ($A=60$, $Z=28$) / rauta-60 ($A=60$, $Z=26$) / koboltti-59 ($A=59$, $Z=27$) / nikkeli-59 ($A=59$, $Z=28$)
- `bm-sr90`: yttrium-90 ($A=90$, $Z=39$) / rubidium-90 ($A=90$, $Z=37$) / strontium-89 ($A=89$, $Z=38$) / yttrium-89 ($A=89$, $Z=39$)
- `bm-i131`: ksenon-131 ($A=131$, $Z=54$) / telluuri-131 ($A=131$, $Z=52$) / jodi-130 ($A=130$, $Z=53$) / ksenon-130 ($A=130$, $Z=54$)
- `bm-p32`: rikki-32 ($A=32$, $Z=16$) / pii-32 ($A=32$, $Z=14$) / fosfori-31 ($A=31$, $Z=15$) / rikki-31 ($A=31$, $Z=16$)
- `bm-pb214`: vismutti-214 ($A=214$, $Z=83$) / tallium-214 ($A=214$, $Z=81$) / lyijy-213 ($A=213$, $Z=82$) / vismutti-213 ($A=213$, $Z=83$)
- `bm-na24`: magnesium-24 ($A=24$, $Z=12$) / neon-24 ($A=24$, $Z=10$) / natrium-23 ($A=23$, $Z=11$) / magnesium-23 ($A=23$, $Z=12$)
- `bp-f18`: happi-18 ($A=18$, $Z=8$) / neon-18 ($A=18$, $Z=10$) / happi-17 ($A=17$, $Z=8$) / happi-19 ($A=19$, $Z=8$)
- `bp-c11`: boori-11 ($A=11$, $Z=5$) / typpi-11 ($A=11$, $Z=7$) / boori-10 ($A=10$, $Z=5$) / boori-12 ($A=12$, $Z=5$)
- `bp-n13`: hiili-13 ($A=13$, $Z=6$) / happi-13 ($A=13$, $Z=8$) / hiili-12 ($A=12$, $Z=6$) / hiili-14 ($A=14$, $Z=6$)
- `bp-o15`: typpi-15 ($A=15$, $Z=7$) / fluori-15 ($A=15$, $Z=9$) / typpi-14 ($A=14$, $Z=7$) / typpi-16 ($A=16$, $Z=7$)
- `bp-na22`: neon-22 ($A=22$, $Z=10$) / magnesium-22 ($A=22$, $Z=12$) / neon-21 ($A=21$, $Z=10$) / neon-23 ($A=23$, $Z=10$)
- `bp-ga68`: sinkki-68 ($A=68$, $Z=30$) / germanium-68 ($A=68$, $Z=32$) / sinkki-67 ($A=67$, $Z=30$) / sinkki-69 ($A=69$, $Z=30$)
- `bp-al26`: magnesium-26 ($A=26$, $Z=12$) / pii-26 ($A=26$, $Z=14$) / magnesium-25 ($A=25$, $Z=12$) / magnesium-27 ($A=27$, $Z=12$)
- `bp-k38`: argon-38 ($A=38$, $Z=18$) / kalsium-38 ($A=38$, $Z=20$) / argon-37 ($A=37$, $Z=18$) / argon-39 ($A=39$, $Z=18$)

### Virhepalautteet

- `alfa-a-ei-muutu`: Massaluku ei ole muuttunut. Alfahiukkanen vie mukanaan neljä nukleonia.
- `alfa-z-ei-muutu`: Järjestysluku ei ole muuttunut. Alfahiukkanen vie mukanaan kaksi protonia, joten alkuaine vaihtuu.
- `alfa-vaihdettu`: Muutokset ovat vaihtuneet keskenään. Alfahiukkasen massaluku on neljä ja järjestysluku kaksi.
- `bm-suunta`: Järjestysluvun muutoksen suunta on väärä. Kun neutroni muuttuu protoniksi, protoneja on yksi enemmän.
- `bm-neutroni-lahtee`: Neutroni ei lähde ytimestä, vaan muuttuu protoniksi. Nukleonien määrä pysyy samana, mutta järjestysluku muuttuu.
- `bm-a-pienenee`: Massaluku on pienentynyt. Elektroni ei ole nukleoni, joten sen lähtö ei muuta massalukua.
- `bp-suunta`: Järjestysluvun muutoksen suunta on väärä. Kun protoni muuttuu neutroniksi, protoneja on yksi vähemmän.
- `bp-protoni-lahtee`: Protoni ei lähde ytimestä, vaan muuttuu neutroniksi. Nukleonien määrä pysyy samana.
- `bp-a-kasvaa`: Massaluku on kasvanut. Positroni ei ole nukleoni, joten massaluku säilyy.
