# FY8:n rutiiniharjoitukset: yhdeksän uutta pohjaa (103.8, PR #1782)

Jokaisesta pohjasta on alla yksi valmis esimerkkitehtävä, vastaus ja kuva. Sivu arpoo luvut ja tilanteen, joten opiskelija näkee useita muunnelmia. Kortin kuvassa (avattava) vastaus on tarkistettu ja ratkaisu auki. Kaikki opiskelijalle näkyvät tekstit suomeksi: [TEKSTIT.md](TEKSTIT.md).

## Päätökset ja korjaukset (B 657 ja B 665)

Pohjat ja kysymykset 1–3 on hyväksytty. Kohdat 4 ja 5 on tehty: LED- ja annoskuvan vaihtoteksti kertoo nyt kuvasta luettavat ruudukon pisteet (akselien suureet ja yksiköt olivat jo tekstissä); fotonivirran laserissa on violetti (400–430 nm) ja sininen (431–470 nm) erikseen; F-18 on pikogrammoina ja megabecquereleina; ylemmän tason vastaus on alle 10 eV, joten siinä on aina kaksi desimaalia. Näille viidelle tehtiin delta-katselmointi.

Huomio: monivalinnan valintanappi on 20 px korkea (klikattava rivi 79 px), ja `check_layout` hylkää sen. Korjaus on jaetussa tyylissä (#1826).

Katselmoitu 360 px:llä; `check_layout` ajettu 360–1920 px (ainoa löydös yllä). Lukujen linkit tälle sivulle tulevat #1826:n mukana.

Yhdistämisjärjestys: #1706 ja #1772 ensin, sitten #1782.

## Katselmoinnit

Tiede, pedagogiikka ja ulkoasu ovat hyväksyneet kaikki yhdeksän pohjaa (raportit: `content/fi/FY8/rutiinit/<pohja>/review/`). Ensimmäinen kierros hylkäsi kuusi pohjaa ja ne korjattiin.

## 1. Valosähköinen ilmiö (`fy8-r-valosahkoinen`)

**Tehtävä.** Cesiumpintaan osuu säteilyä, jonka aallonpituus on $378\,\text{nm}$. Cesiumin irrotustyö on $2{,}14\,\text{eV}$. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$. Kuinka suuri on irtoavien elektronien suurin liike-energia elektronivoltteina?

**Vastaus.** $1{,}14\,\text{eV}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![valosahkoinen](kuvat_opettajalle/valosahkoinen.png)

</details>

## 2. Siirtymän fotoni (`fy8-r-siirtyman-aallonpituus`)

**Tehtävä.** Kuvitteellisessa atomissa elektroni siirtyy tasolta $-0{,}500\,\text{eV}$ alemmalle tasolle $-4{,}00\,\text{eV}$, ja syntyy fotoni. Käytä arvoja $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$, $c=2{,}998\cdot10^{8}\,\text{m/s}$ ja $e=1{,}602\cdot10^{-19}\,\text{C}$. Mikä on fotonin aallonpituus?

**Vastaus.** $354\,\text{nm}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![siirtyman-aallonpituus](kuvat_opettajalle/siirtyman-aallonpituus.png)

</details>

## 3. Fotonivirta (`fy8-r-fotonivirta`)

**Tehtävä.** Kuvassa on erään kuvitteellisen atomin energiatasot. Kuvan energiatasojen arvot ovat tarkkoja. Himmeästä lampusta tulee mittauslaitteeseen atomien siirtymän $E_4\rightarrow E_2$ fotoneja teholla $0{,}500\,\text{nW}$. Käytä arvoa $e=1{,}602\cdot10^{-19}\,\text{C}$. Kuinka monta fotonia laitteeseen osuu keskimäärin yhdessä nanosekunnissa?

![Tehtävän kuva](../../../assets/pics/fy8/rutiini-tasot.png)

**Vastaus.** $1{,}04\,\text{ns}^{-1}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![fotonivirta](kuvat_opettajalle/fotonivirta.png)

</details>

## 4. Elektronin de Broglien aallonpituus (`fy8-r-debroglie`)

**Tehtävä.** Tyhjiöputkessa elektronisuihkun elektronit liikkuvat nopeudella $3{,}00\cdot10^{6}\,\text{m/s}$. Planckin vakio on $h=6{,}626\cdot10^{-34}\,\text{J}\cdot\text{s}$ ja elektronin massa $m_\text{e}=9{,}109\cdot10^{-31}\,\text{kg}$. Mikä on elektronin de Broglien aallonpituus yksikössä $\text{pm}$?

**Vastaus.** $242\,\text{pm}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![debroglie](kuvat_opettajalle/debroglie.png)

</details>

## 5. LEDin kynnysjännite (`fy8-r-led`)

**Tehtävä.** Laitteen merkkivalon LEDin kynnysjännite on $U_\text{k}=2{,}17\,\text{V}$. Kuvassa on mittauksiin sovitettu suora, ja tämänkin LEDin oletetaan olevan sillä. Valon nopeus on $c=2{,}998\cdot10^{8}\,\text{m/s}$. Mikä on kuvan suoran mukaan tämän LEDin valon aallonpituus yksikössä $\text{nm}$?

![Tehtävän kuva](../../../assets/pics/fy8/rutiini-led.png)

**Vastaus.** $546\,\text{nm}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![led](kuvat_opettajalle/led.png)

</details>

## 6. Näytteen aktiivisuus (`fy8-r-aktiivisuus`)

**Tehtävä.** Mittalaitteen kalibrointilähteessä on $1{,}00\,\text{ng}$ jodi-131:tä. Puoliintumisaika on $T_{1/2}=8{,}02\,\text{d}$, moolimassa $M=131\,\text{g/mol}$ ja Avogadron vakio $N_\text{A}=6{,}022\cdot10^{23}\,\text{mol}^{-1}$. Mikä on näytteen aktiivisuus yksikössä $\text{MBq}$?

**Vastaus.** $4{,}60\,\text{MBq}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![aktiivisuus](kuvat_opettajalle/aktiivisuus.png)

</details>

## 7. Säteilyannos (`fy8-r-annos`)

**Tehtävä.** Säteilylähteen ja valvomon välissä on betoniseinä. Seinän paksuus on $10\,\text{cm}$. Kuvassa on annosnopeus betonin paksuuden funktiona. Työntekijä on seinän takana $1{,}03\,\text{h}$. Kuinka suuren annoksen työntekijä saa yksikössä $\mu\text{Sv}$?

![Tehtävän kuva](../../../assets/pics/fy8/rutiini-betoni.png)

**Vastaus.** $20{,}6\,\text{µSv}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![annos](kuvat_opettajalle/annos.png)

</details>

## 8. Massa ja energia (`fy8-r-massa-energia`)

**Tehtävä.** Fuusioreaktiossa syntyvien hiukkasten yhteismassa on $\Delta m=0{,}00300\,\text{u}$ pienempi kuin lähtöytimien. Käytä arvoa $1\,\text{u}\cdot c^{2}=931{,}5\,\text{MeV}$. Kuinka paljon energiaa vapautuu yksikössä $\text{MeV}$?

**Vastaus.** $2{,}79\,\text{MeV}$

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![massa-energia](kuvat_opettajalle/massa-energia.png)

</details>

## 9. Hajoamisyhtälöt (`fy8-r-hajoamisyhtalot`)

**Tehtävä.** Ydin radium-226 (${}^{226}_{88}\text{Ra}$) hajoaa alfahajoamisella. Mikä tytärydin syntyy?

**Vastaus.** radon-222 ($A=222$, $Z=86$)

<details><summary>Kortti puhelimella (360 px), ratkaisu auki</summary>

![hajoamisyhtalot](kuvat_opettajalle/hajoamisyhtalot.png)

</details>
