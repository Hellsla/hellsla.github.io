# FY2:n rutiiniharjoitukset: hyväksyttävät suomenkieliset tekstit ja kuvat (työjono 101.1)

Tekstit on poimittu sanasta sanaan pohjien tekstitiedostoista (`content/fi/FY2/rutiinit/`). `{{E}}`, `{{a}}` jne. ovat paikkoja, joihin sivu arpoo luvun (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä). Englanninkieliset ja selkosuomen tekstit noudattavat näitä.

Kuvat ja kaappaukset (390 px ja 1280 px) ovat kunkin pohjan lopussa. Kaappauksessa näkyy yksi arvottu variantti, ratkaisu avattuna väärän vastauksen jälkeen. Kuvat ovat uusia PNG-versioita valmiista oppituntikuvista; oppituntien kuvat eivät muutu. Energiavirtakuvasta on poistettu luvut ja sanat.

## 1. Energian yksiköt

### kwh-mj

- Tilanne (sauna): Sähkösaunan lämmitys kuluttaa ${{E}}\,\text{kWh}$ sähköenergiaa.
- Tilanne (varaaja): Lämminvesivaraaja kuluttaa vuorokaudessa ${{E}}\,\text{kWh}$ sähköenergiaa.
- Tilanne (sahkoauto): Sähköauton akkuun ladataan ${{E}}\,\text{kWh}$ energiaa.
- Kysymys: Kuinka monta megajoulea se on?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{kWh}$. Kysytty: energia $E$ yksikössä $\text{MJ}$.
2. **Periaate.** Energian määrä ei muutu, vain yksikkö vaihtuu. Kilowattitunti on energia, jonka $1\,\text{kW}$:n laite muuntaa tunnissa ($E=P\,t$).
3. **Kaava.** $1\,\text{kWh}=1000\,\text{W}\cdot3600\,\text{s}=3{,}6\,\text{MJ}$
4. **Muunnokset.** Jokainen kilowattitunti on $3{,}6\,\text{MJ}$, joten lukuarvo kerrotaan luvulla $3{,}6$.
5. **Sijoitus.** $E={{E}}\cdot3{,}6\,\text{MJ}$
6. **Vastaus.** $E={{a}}\,\text{MJ}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Kilowattitunti on suurempi yksikkö kuin megajoule, joten megajouleja on enemmän kuin kilowattitunteja. Takaisin: ${{a}}\,\text{MJ}:3{,}6\,\text{MJ/kWh}\approx{{E}}\,\text{kWh}$.

### mj-kwh

- Tilanne (ruoka): Aikuisen päivän ruoassa on ${{E}}\,\text{MJ}$ kemiallista energiaa.
- Tilanne (takka): Takassa poltetuista puista vapautuu ${{E}}\,\text{MJ}$ energiaa.
- Tilanne (auto): Automatkalla kuluneen bensiinin kemiallinen energia on ${{E}}\,\text{MJ}$.
- Kysymys: Kuinka monta kilowattituntia se on?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{MJ}$. Kysytty: energia $E$ yksikössä $\text{kWh}$.
2. **Periaate.** Energian määrä ei muutu, vain yksikkö vaihtuu. Kilowattitunti on energia, jonka $1\,\text{kW}$:n laite muuntaa tunnissa ($E=P\,t$).
3. **Kaava.** $1\,\text{kWh}=1000\,\text{W}\cdot3600\,\text{s}=3{,}6\,\text{MJ}$
4. **Muunnokset.** Yhteen kilowattituntiin tarvitaan $3{,}6\,\text{MJ}$, joten lukuarvo jaetaan luvulla $3{,}6$.
5. **Sijoitus.** $E=\dfrac{ {{E}} }{3{,}6}\,\text{kWh}$
6. **Vastaus.** $E={{a}}\,\text{kWh}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Kilowattitunti on suurempi yksikkö kuin megajoule, joten kilowattitunteja on vähemmän kuin megajouleja. Takaisin: ${{a}}\,\text{kWh}\cdot3{,}6\,\text{MJ/kWh}\approx{{E}}\,\text{MJ}$.

### kj-kwh

- Tilanne (keitin): Vedenkeitin muuntaa veden lämmityksessä ${{E}}\,\text{kJ}$ sähköenergiaa.
- Tilanne (paahdin): Leivänpaahdin muuntaa leivän paahtamisessa ${{E}}\,\text{kJ}$ sähköenergiaa.
- Tilanne (kuivain): Hiustenkuivain muuntaa hiusten kuivaamisessa ${{E}}\,\text{kJ}$ sähköenergiaa.
- Kysymys: Kuinka monta kilowattituntia se on?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{kJ}$. Kysytty: energia $E$ yksikössä $\text{kWh}$.
2. **Periaate.** Energian määrä ei muutu, vain yksikkö vaihtuu. Kilowattitunti on energia, jonka $1\,\text{kW}$:n laite muuntaa tunnissa ($E=P\,t$).
3. **Kaava.** $1\,\text{kWh}=1\,\text{kW}\cdot3600\,\text{s}=3600\,\text{kJ}$
4. **Muunnokset.** Yhteen kilowattituntiin tarvitaan $3600\,\text{kJ}$, joten lukuarvo jaetaan luvulla $3600$.
5. **Sijoitus.** $E=\dfrac{ {{E}} }{3600}\,\text{kWh}$
6. **Vastaus.** $E={{a}}\,\text{kWh}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Energiaa on alle $3600\,\text{kJ}$, joten tuloksen pitää olla alle $1\,\text{kWh}$. Takaisin: ${{a}}\,\text{kWh}\cdot3600\,\text{kJ/kWh}\approx{{E}}\,\text{kJ}$.

### Palautteet tyypillisiin virheisiin

- `kwh-mj-jaettu`: Muunnos meni väärin päin. Yksi kilowattitunti on $3{,}6\,\text{MJ}$, joten megajouleiksi muunnettaessa kerrotaan.
- `kwh-mj-kilojoule`: Käytit kerrointa $3600$, jolla saadaan kilojouleja. Megajouleina $1\,\text{kWh}=3{,}6\,\text{MJ}$.
- `mj-kwh-kerrottu`: Muunnos meni väärin päin. Yhteen kilowattituntiin tarvitaan $3{,}6\,\text{MJ}$, joten kilowattitunteja saadaan jakamalla.
- `mj-kwh-3600`: Luku $3600$ on kilowattitunnin energia kilojouleina. Energia on megajouleina, joten käytä $1\,\text{kWh}=3{,}6\,\text{MJ}$.
- `kj-kwh-kerrottu`: Muunnos meni väärin päin. Yhteen kilowattituntiin tarvitaan $3600\,\text{kJ}$, joten kilowattitunteja saadaan jakamalla.
- `kj-kwh-36`: Luku $3{,}6$ on kilowattitunnin energia megajouleina. Energia on kilojouleina, joten käytä $1\,\text{kWh}=3600\,\text{kJ}$.

390 px: ![390 px](kaappaukset/fy2-r-energiayksikot-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-energiayksikot-fi-1280.png)

## 2. Teho

### teho

- Tilanne (keitin): Vedenkeitin muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa ajassa ${{t}}\,\text{s}$.
- Tilanne (kuivain): Hiustenkuivain muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa ajassa ${{t}}\,\text{s}$.
- Tilanne (silitysrauta): Silitysrauta muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa ajassa ${{t}}\,\text{s}$.
- Kysymys: Mikä on laitteen teho kilowatteina?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $\Delta E={{E}}\,\text{kJ}$, $\Delta t={{t}}\,\text{s}$. Kysytty: teho $P$ yksikössä $\text{kW}$.
2. **Periaate.** Teho kertoo, kuinka nopeasti energiaa muuntuu tai siirtyy: teho on energia jaettuna ajalla.
3. **Kaava.** $P=\dfrac{\Delta E}{\Delta t}$
4. **Muunnokset.** Ei tarvita: energia on kilojouleina ja aika sekunteina, joten teho tulee suoraan kilowatteina ($1\,\text{kJ/s}=1\,\text{kW}$).
5. **Sijoitus.** $P=\dfrac{ {{E}}\,\text{kJ} }{ {{t}}\,\text{s} }$
6. **Vastaus.** $P={{a}}\,\text{kW}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Kodin suurten sähkölaitteiden tehot ovat tyypillisesti yhdestä kolmeen kilowattia. Takaisin: ${{a}}\,\text{kW}\cdot{{t}}\,\text{s}\approx{{E}}\,\text{kJ}$.

### energia

- Tilanne (keitin): Vedenkeitin toimii ${{P}}\,\text{kW}$:n teholla ajan ${{t}}\,\text{s}$.
- Tilanne (kuivain): Hiustenkuivain toimii ${{P}}\,\text{kW}$:n teholla ajan ${{t}}\,\text{s}$.
- Tilanne (lammitin): Sähkölämmitin toimii ${{P}}\,\text{kW}$:n teholla ajan ${{t}}\,\text{s}$.
- Kysymys: Kuinka paljon sähköenergiaa se muuntaa? Anna vastaus kilojouleina.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, $\Delta t={{t}}\,\text{s}$. Kysytty: energia $\Delta E$ yksikössä $\text{kJ}$.
2. **Periaate.** Teho kertoo, kuinka nopeasti energiaa muuntuu tai siirtyy: teho on energia jaettuna ajalla.
3. **Kaava.** $P=\dfrac{\Delta E}{\Delta t}\ \Rightarrow\ \Delta E=P\,\Delta t$
4. **Muunnokset.** Ei tarvita: $1\,\text{kW}=1\,\text{kJ/s}$, joten tulo tulee suoraan kilojouleina.
5. **Sijoitus.** $\Delta E={{P}}\,\text{kW}\cdot{{t}}\,\text{s}$
6. **Vastaus.** $\Delta E={{a}}\,\text{kJ}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{kJ}:{{t}}\,\text{s}\approx{{P}}\,\text{kW}$.

### aika

- Tilanne (keitin): Vedenkeitin muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa. Sen teho on ${{P}}\,\text{kW}$.
- Tilanne (kuivain): Hiustenkuivain muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa. Sen teho on ${{P}}\,\text{kW}$.
- Tilanne (lammitin): Sähkölämmitin muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa. Sen teho on ${{P}}\,\text{kW}$.
- Kysymys: Kuinka monta sekuntia siihen kuluu?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $\Delta E={{E}}\,\text{kJ}$, $P={{P}}\,\text{kW}$. Kysytty: aika $\Delta t$ yksikössä $\text{s}$.
2. **Periaate.** Teho kertoo, kuinka nopeasti energiaa muuntuu tai siirtyy: teho on energia jaettuna ajalla.
3. **Kaava.** $P=\dfrac{\Delta E}{\Delta t}\ \Rightarrow\ \Delta t=\dfrac{\Delta E}{P}$
4. **Muunnokset.** Ei tarvita: $\text{kJ}:\text{kW}=\text{s}$, koska $1\,\text{kW}=1\,\text{kJ/s}$.
5. **Sijoitus.** $\Delta t=\dfrac{ {{E}}\,\text{kJ} }{ {{P}}\,\text{kW} }$
6. **Vastaus.** $\Delta t={{a}}\,\text{s}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{P}}\,\text{kW}\cdot{{a}}\,\text{s}\approx{{E}}\,\text{kJ}$.

### teho-min

- Tilanne (keitin): Vedenkeitin muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa ajassa ${{t}}\,\text{min}$.
- Tilanne (kuivain): Hiustenkuivain muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa ajassa ${{t}}\,\text{min}$.
- Tilanne (silitysrauta): Silitysrauta muuntaa ${{E}}\,\text{kJ}$ sähköenergiaa ajassa ${{t}}\,\text{min}$.
- Kysymys: Mikä on laitteen teho kilowatteina?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $\Delta E={{E}}\,\text{kJ}$, $\Delta t={{t}}\,\text{min}$. Kysytty: teho $P$ yksikössä $\text{kW}$.
2. **Periaate.** Teho kertoo, kuinka nopeasti energiaa muuntuu tai siirtyy: teho on energia jaettuna ajalla.
3. **Kaava.** $P=\dfrac{\Delta E}{\Delta t}$
4. **Muunnokset.** Aika on minuutteina: $1\,\text{min}=60\,\text{s}$, joten $\Delta t={{t}}\cdot60\,\text{s}$. Silloin teho tulee kilowatteina ($1\,\text{kJ/s}=1\,\text{kW}$).
5. **Sijoitus.** $P=\dfrac{ {{E}}\,\text{kJ} }{ {{t}}\cdot60\,\text{s} }$
6. **Vastaus.** $P={{a}}\,\text{kW}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Kodin suurten sähkölaitteiden tehot ovat tyypillisesti yhdestä kolmeen kilowattia. Takaisin: ${{a}}\,\text{kW}\cdot{{t}}\cdot60\,\text{s}\approx{{E}}\,\text{kJ}$.

### Palautteet tyypillisiin virheisiin

- `teho-tulo`: Energian ja ajan tulo ei ole teho. Teho on energia jaettuna ajalla: $P=\Delta E/\Delta t$.
- `teho-kaanteinen`: Jako meni väärin päin. Teho on energia jaettuna ajalla, ei aika jaettuna energialla.
- `teho-watit`: Tulos on watteina. Kun energia on kilojouleina ja aika sekunteina, teho on suoraan kilowatteina: $1\,\text{kJ/s}=1\,\text{kW}$.
- `energia-jaettu`: Energia ei ole teho jaettuna ajalla. Ratkaise energia kaavasta $P=\Delta E/\Delta t$: kerro teho ajalla.
- `energia-joulet`: Tulos on jouleina. Kun teho on kilowatteina ja aika sekunteina, tulo on suoraan kilojouleina: $1\,\text{kW}=1\,\text{kJ/s}$.
- `aika-tulo`: Energian ja tehon tulo ei ole aika. Ratkaise aika kaavasta $P=\Delta E/\Delta t$: jaa energia teholla.
- `aika-watit`: Muunsit tehon watteiksi, mutta energia jäi kilojouleiksi. Käytä samaa etuliitettä kummassakin: $\text{kJ}:\text{kW}=\text{s}$.
- `teho-min-ei-muunnosta`: Aika on vielä minuutteina. Muunna se sekunneiksi: $1\,\text{min}=60\,\text{s}$, jolloin jakajassa on $60\,\Delta t$.
- `teho-min-kerrottu-60`: Kerroin 60 meni väärin päin. Minuutit muutetaan sekunneiksi kertomalla ajan luku 60:llä, ja se tulee jakajaan: $P=\Delta E/(60\,\Delta t)$.
- `teho-min-tulo`: Energian ja ajan tulo ei ole teho. Teho on energia jaettuna ajalla: $P=\Delta E/\Delta t$.

390 px: ![390 px](kaappaukset/fy2-r-teho-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-teho-fi-1280.png)

## 3. Teho kuvaajasta

### energia-a

- Tilanne (laite): Kuvaajassa on kahden laitteen, A ja B, muuntama energia ajan funktiona. Kumpikin laite muuntaa energiaa tasaisella teholla.
- Kysymys: Kuinka paljon energiaa laite A muuntaa ajassa ${{t}}\,\text{s}$? Anna vastaus kilojouleina.
- Kuvan vaihtoehtoinen teksti: Kuvaaja: energia E (kJ) ajan t (s) funktiona. Laitteiden A ja B suorat alkavat origosta, ja A nousee jyrkemmin. Suora A kulkee pisteen (40 s; 60 kJ) ja suora B pisteen (40 s; 20 kJ) kautta. Aika-akseli on 0–80 s ja energia-akseli 0–120 kJ.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $t={{t}}\,\text{s}$ ja suora A kuvaajasta. Kysytty: energia $E$ kilojouleina.
2. **Periaate.** Teho on muuntunut energia jaettuna ajalla. Energia–aika-kuvaajassa suoran jyrkkyys on teho, ja se luetaan yhdestä selvästä ruudukon pisteestä.
3. **Kaava.** $P=\dfrac{E}{t}\ \Rightarrow\ E=Pt$
4. **Muunnokset.** Muunnoksia ei tarvita: $\text{kW}$ kertaa $\text{s}$ on $\text{kJ}$. Suora A kulkee ruudukon pisteen $(40\,\text{s};\ 60\,\text{kJ})$ kautta. Kuvaajasta: $P=\dfrac{\Delta E}{\Delta t}=\dfrac{60\,\text{kJ}}{40\,\text{s}}=1{,}50\,\text{kW}$
5. **Sijoitus.** $E=Pt={{P}}\,\text{kW}\cdot{{t}}\,\text{s}$
6. **Vastaus.** $E={{a}}\,\text{kJ}$. Aika on annettu kolmella numerolla ja teho luettu ruudukon pisteestä, joten vastauksessa on {{sn}} merkitsevää numeroa.
7. **Järkevyys.** Kuvaajan suora A on $80\,\text{s}$:n kohdalla arvossa $120\,\text{kJ}$. Aika on lyhyempi kuin $80\,\text{s}$, joten energiaa ei voi olla enempää kuin $120\,\text{kJ}$.

### energia-b

- Tilanne (laite): Kuvaajassa on kahden laitteen, A ja B, muuntama energia ajan funktiona. Kumpikin laite muuntaa energiaa tasaisella teholla.
- Kysymys: Kuinka paljon energiaa laite B muuntaa ajassa ${{t}}\,\text{s}$? Anna vastaus kilojouleina.
- Kuvan vaihtoehtoinen teksti: Kuvaaja: energia E (kJ) ajan t (s) funktiona. Laitteiden A ja B suorat alkavat origosta, ja A nousee jyrkemmin. Suora A kulkee pisteen (40 s; 60 kJ) ja suora B pisteen (40 s; 20 kJ) kautta. Aika-akseli on 0–80 s ja energia-akseli 0–120 kJ.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $t={{t}}\,\text{s}$ ja suora B kuvaajasta. Kysytty: energia $E$ kilojouleina.
2. **Periaate.** Teho on muuntunut energia jaettuna ajalla. Energia–aika-kuvaajassa suoran jyrkkyys on teho, ja se luetaan yhdestä selvästä ruudukon pisteestä.
3. **Kaava.** $P=\dfrac{E}{t}\ \Rightarrow\ E=Pt$
4. **Muunnokset.** Muunnoksia ei tarvita: $\text{kW}$ kertaa $\text{s}$ on $\text{kJ}$. Suora B kulkee ruudukon pisteen $(40\,\text{s};\ 20\,\text{kJ})$ kautta. Kuvaajasta: $P=\dfrac{\Delta E}{\Delta t}=\dfrac{20\,\text{kJ}}{40\,\text{s}}=0{,}500\,\text{kW}$
5. **Sijoitus.** $E=Pt={{P}}\,\text{kW}\cdot{{t}}\,\text{s}$
6. **Vastaus.** $E={{a}}\,\text{kJ}$. Aika on annettu kolmella numerolla ja teho luettu ruudukon pisteestä, joten vastauksessa on {{sn}} merkitsevää numeroa.
7. **Järkevyys.** Kuvaajan suora B on $80\,\text{s}$:n kohdalla arvossa $40\,\text{kJ}$. Aika on lyhyempi kuin $80\,\text{s}$, joten energiaa ei voi olla enempää kuin $40\,\text{kJ}$.

### aika-a

- Tilanne (laite): Kuvaajassa on kahden laitteen, A ja B, muuntama energia ajan funktiona. Kumpikin laite muuntaa energiaa tasaisella teholla.
- Kysymys: Kuinka kauan laitteelta A kestää muuntaa ${{e}}\,\text{kJ}$ energiaa? Anna vastaus sekunteina.
- Kuvan vaihtoehtoinen teksti: Kuvaaja: energia E (kJ) ajan t (s) funktiona. Laitteiden A ja B suorat alkavat origosta, ja A nousee jyrkemmin. Suora A kulkee pisteen (40 s; 60 kJ) ja suora B pisteen (40 s; 20 kJ) kautta. Aika-akseli on 0–80 s ja energia-akseli 0–120 kJ.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E={{e}}\,\text{kJ}$ ja suora A kuvaajasta. Kysytty: aika $t$ sekunteina.
2. **Periaate.** Teho on muuntunut energia jaettuna ajalla. Energia–aika-kuvaajassa suoran jyrkkyys on teho, ja se luetaan yhdestä selvästä ruudukon pisteestä.
3. **Kaava.** $P=\dfrac{E}{t}\ \Rightarrow\ t=\dfrac{E}{P}$
4. **Muunnokset.** Muunnoksia ei tarvita: $\text{kJ}$ jaettuna $\text{kW}$:lla on $\text{s}$. Suora A kulkee ruudukon pisteen $(40\,\text{s};\ 60\,\text{kJ})$ kautta. Kuvaajasta: $P=\dfrac{\Delta E}{\Delta t}=\dfrac{60\,\text{kJ}}{40\,\text{s}}=1{,}50\,\text{kW}$
5. **Sijoitus.** $t=\dfrac{E}{P}=\dfrac{ {{e}}\,\text{kJ} }{ {{P}}\,\text{kW} }$
6. **Vastaus.** $t={{a}}\,\text{s}$. Energia on annettu kolmella numerolla ja teho luettu ruudukon pisteestä, joten vastauksessa on {{sn}} merkitsevää numeroa.
7. **Järkevyys.** Aika on alle $80\,\text{s}$, mikä sopii kuvaajaan. Lisäksi tulo $Pt$ on likimain annettu energia ${{e}}\,\text{kJ}$.

### aika-b

- Tilanne (laite): Kuvaajassa on kahden laitteen, A ja B, muuntama energia ajan funktiona. Kumpikin laite muuntaa energiaa tasaisella teholla.
- Kysymys: Kuinka kauan laitteelta B kestää muuntaa ${{e}}\,\text{kJ}$ energiaa? Anna vastaus sekunteina.
- Kuvan vaihtoehtoinen teksti: Kuvaaja: energia E (kJ) ajan t (s) funktiona. Laitteiden A ja B suorat alkavat origosta, ja A nousee jyrkemmin. Suora A kulkee pisteen (40 s; 60 kJ) ja suora B pisteen (40 s; 20 kJ) kautta. Aika-akseli on 0–80 s ja energia-akseli 0–120 kJ.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E={{e}}\,\text{kJ}$ ja suora B kuvaajasta. Kysytty: aika $t$ sekunteina.
2. **Periaate.** Teho on muuntunut energia jaettuna ajalla. Energia–aika-kuvaajassa suoran jyrkkyys on teho, ja se luetaan yhdestä selvästä ruudukon pisteestä.
3. **Kaava.** $P=\dfrac{E}{t}\ \Rightarrow\ t=\dfrac{E}{P}$
4. **Muunnokset.** Muunnoksia ei tarvita: $\text{kJ}$ jaettuna $\text{kW}$:lla on $\text{s}$. Suora B kulkee ruudukon pisteen $(40\,\text{s};\ 20\,\text{kJ})$ kautta. Kuvaajasta: $P=\dfrac{\Delta E}{\Delta t}=\dfrac{20\,\text{kJ}}{40\,\text{s}}=0{,}500\,\text{kW}$
5. **Sijoitus.** $t=\dfrac{E}{P}=\dfrac{ {{e}}\,\text{kJ} }{ {{P}}\,\text{kW} }$
6. **Vastaus.** $t={{a}}\,\text{s}$. Energia on annettu kolmella numerolla ja teho luettu ruudukon pisteestä, joten vastauksessa on {{sn}} merkitsevää numeroa.
7. **Järkevyys.** Aika on alle $80\,\text{s}$, mikä sopii kuvaajaan. Lisäksi tulo $Pt$ on likimain annettu energia ${{e}}\,\text{kJ}$.

### Palautteet tyypillisiin virheisiin

- `energia-a-toinen-suora`: Luit väärää suoraa. Kysytään laitetta A, ei laitetta B.
- `energia-b-toinen-suora`: Luit väärää suoraa. Kysytään laitetta B, ei laitetta A.
- `energia-a-jaettu`: Jaoit ajan teholla. Energia on teho kertaa aika: $E=Pt$.
- `energia-b-jaettu`: Jaoit ajan teholla. Energia on teho kertaa aika: $E=Pt$.
- `aika-a-kerrottu`: Kerroit energian teholla. Aika on energia jaettuna teholla: $t=E/P$.
- `aika-b-kerrottu`: Kerroit energian teholla. Aika on energia jaettuna teholla: $t=E/P$.
- `aika-a-toinen-suora`: Käytit laitteen B tehoa. Lue teho suorasta A.
- `aika-b-toinen-suora`: Käytit laitteen A tehoa. Lue teho suorasta B.

Kuva: ![Teho kuvaajasta](../../../assets/pics/fy2/rutiini-teho-kuvaaja.png)

390 px: ![390 px](kaappaukset/fy2-r-teho-kuvaaja-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-teho-kuvaaja-fi-1280.png)

## 4. Energia tehosta ja ajasta

### koti

- Tilanne (kiuas): Sähkökiuas toimii ${{P}}\,\text{kW}$:n teholla ${{t}}\,\text{h}$.
- Tilanne (lammitin): Sähkölämmitin toimii ${{P}}\,\text{kW}$:n teholla ${{t}}\,\text{h}$.
- Tilanne (uuni): Sähköuuni toimii ${{P}}\,\text{kW}$:n teholla ${{t}}\,\text{h}$.
- Kysymys: Kuinka monta kilowattituntia sähköenergiaa se muuntaa?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, $t={{t}}\,\text{h}$. Kysytty: energia $E$ yksikössä $\text{kWh}$.
2. **Periaate.** Tasaisella teholla toimivan laitteen energia on teho kertaa aika ($P=E/t$).
3. **Kaava.** $P=\dfrac{E}{t}\ \Rightarrow\ E=P\,t$
4. **Muunnokset.** Ei tarvita: kun teho on kilowatteina ja aika tunteina, tulo on suoraan kilowattitunteina.
5. **Sijoitus.** $E={{P}}\,\text{kW}\cdot{{t}}\,\text{h}$
6. **Vastaus.** $E={{a}}\,\text{kWh}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{kWh}:{{t}}\,\text{h}\approx{{P}}\,\text{kW}$.

### voimala

- Tilanne (tuuli): Tuulivoimala tuottaa sähköä ${{P}}\,\text{MW}$:n teholla ${{t}}\,\text{h}$.
- Tilanne (vesi): Vesivoimala tuottaa sähköä ${{P}}\,\text{MW}$:n teholla ${{t}}\,\text{h}$.
- Tilanne (aurinko): Aurinkovoimala tuottaa sähköä ${{P}}\,\text{MW}$:n teholla ${{t}}\,\text{h}$.
- Kysymys: Kuinka paljon sähköenergiaa se tuottaa? Anna vastaus megawattitunteina.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{MW}$, $t={{t}}\,\text{h}$. Kysytty: energia $E$ yksikössä $\text{MWh}$.
2. **Periaate.** Tasaisella teholla toimivan laitteen energia on teho kertaa aika ($P=E/t$).
3. **Kaava.** $P=\dfrac{E}{t}\ \Rightarrow\ E=P\,t$
4. **Muunnokset.** Ei tarvita: kun teho on megawatteina ja aika tunteina, tulo on suoraan megawattitunteina.
5. **Sijoitus.** $E={{P}}\,\text{MW}\cdot{{t}}\,\text{h}$
6. **Vastaus.** $E={{a}}\,\text{MWh}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{a}}\,\text{MWh}:{{t}}\,\text{h}\approx{{P}}\,\text{MW}$.

### aika

- Tilanne (kiuas): Sähkökiuas toimii ${{P}}\,\text{kW}$:n teholla. Se muuntaa ${{E}}\,\text{kWh}$ sähköenergiaa.
- Tilanne (lammitin): Sähkölämmitin toimii ${{P}}\,\text{kW}$:n teholla. Se muuntaa ${{E}}\,\text{kWh}$ sähköenergiaa.
- Tilanne (auto): Sähköauton akkua ladataan ${{P}}\,\text{kW}$:n teholla. Akkuun siirtyy ${{E}}\,\text{kWh}$ energiaa.
- Kysymys: Kuinka monta tuntia siihen kuluu?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{kWh}$, $P={{P}}\,\text{kW}$. Kysytty: aika $t$ yksikössä $\text{h}$.
2. **Periaate.** Tasaisella teholla toimivan laitteen energia on teho kertaa aika ($P=E/t$).
3. **Kaava.** $P=\dfrac{E}{t}\ \Rightarrow\ t=\dfrac{E}{P}$
4. **Muunnokset.** Ei tarvita: $\text{kWh}:\text{kW}=\text{h}$.
5. **Sijoitus.** $t=\dfrac{ {{E}}\,\text{kWh} }{ {{P}}\,\text{kW} }$
6. **Vastaus.** $t={{a}}\,\text{h}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Tarkistus: ${{P}}\,\text{kW}\cdot{{a}}\,\text{h}\approx{{E}}\,\text{kWh}$.

### Palautteet tyypillisiin virheisiin

- `koti-jaettu`: Energia ei ole teho jaettuna ajalla. Ratkaise energia kaavasta $P=E/t$: kerro teho ajalla.
- `koti-megajoulet`: Tulos on megajouleina. Kun teho on kilowatteina ja aika tunteina, tulo on suoraan kilowattitunteja: kerrointa $3{,}6$ ei tarvita.
- `voimala-jaettu`: Energia ei ole teho jaettuna ajalla. Ratkaise energia kaavasta $P=E/t$: kerro teho ajalla.
- `voimala-sekunnit`: Muunsit ajan sekunneiksi, jolloin tulos on megajouleina. Kun teho on megawatteina ja aika tunteina, tulo on suoraan megawattitunteja.
- `kaytto-tulo`: Energian ja tehon tulo ei ole aika. Ratkaise aika kaavasta $P=E/t$: jaa energia teholla.
- `kaytto-kaanteinen`: Jako meni väärin päin. Aika on energia jaettuna teholla, ei teho jaettuna energialla.

390 px: ![390 px](kaappaukset/fy2-r-energia-teho-aika-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-energia-teho-aika-fi-1280.png)

## 5. Hyötysuhde

### eta-energia

- Tilanne (moottori): Sähkömoottori ottaa ${{eo}}\,\text{kJ}$ sähköenergiaa ja antaa hyötyenergiaa ${{ea}}\,\text{kJ}$.
- Tilanne (laturi): Laturi ottaa verkosta ${{eo}}\,\text{kJ}$ energiaa, ja akkuun päätyy hyötyenergiaa ${{ea}}\,\text{kJ}$.
- Tilanne (keitin): Vedenkeitin ottaa ${{eo}}\,\text{kJ}$ sähköenergiaa, ja veteen siirtyy lämpöenergiaa ${{ea}}\,\text{kJ}$.
- Kysymys: Mikä on laitteen hyötysuhde prosentteina?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E_\text{a}={{ea}}\,\text{kJ}$, $E_\text{o}={{eo}}\,\text{kJ}$. Kysytty: hyötysuhde $\eta$.
2. **Periaate.** Hyötysuhde on hyötyenergian osuus laitteeseen otetusta energiasta.
3. **Kaava.** $\eta=\dfrac{E_\text{a}}{E_\text{o}}$
4. **Muunnokset.** Ei tarvita: energiat ovat samassa yksikössä. Suhdeluku muutetaan prosenteiksi kertomalla se luvulla $100\,\%$.
5. **Sijoitus.** $\eta=\dfrac{ {{ea}}\,\text{kJ} }{ {{eo}}\,\text{kJ} }\cdot100\,\%$
6. **Vastaus.** $\eta={{a}}\,\%$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Hyötyenergia on pienempi kuin otettu energia, joten hyötysuhde on alle $100\,\%$.

### eta-teho

- Tilanne (moottori): Sähkömoottori ottaa tehon ${{po}}\,\text{W}$, ja sen hyötyteho on ${{pa}}\,\text{W}$.
- Tilanne (virtalahde): Tietokoneen virtalähde ottaa tehon ${{po}}\,\text{W}$, ja sen hyötyteho on ${{pa}}\,\text{W}$.
- Tilanne (laturi): Laturi ottaa tehon ${{po}}\,\text{W}$, ja sen hyötyteho on ${{pa}}\,\text{W}$.
- Kysymys: Mikä on laitteen hyötysuhde prosentteina?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $P_\text{a}={{pa}}\,\text{W}$, $P_\text{o}={{po}}\,\text{W}$. Kysytty: hyötysuhde $\eta$.
2. **Periaate.** Hyötysuhde on hyötytehon osuus laitteeseen otetusta tehosta.
3. **Kaava.** $\eta=\dfrac{P_\text{a}}{P_\text{o}}$
4. **Muunnokset.** Ei tarvita: tehot ovat samassa yksikössä. Suhdeluku muutetaan prosenteiksi kertomalla se luvulla $100\,\%$.
5. **Sijoitus.** $\eta=\dfrac{ {{pa}}\,\text{W} }{ {{po}}\,\text{W} }\cdot100\,\%$
6. **Vastaus.** $\eta={{a}}\,\%$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Hyötyteho on pienempi kuin otettu teho, joten hyötysuhde on alle $100\,\%$.

### hyoty

- Tilanne (moottori): Sähkömoottorin hyötysuhde on ${{eta}}\,\%$, ja se ottaa ${{eo}}\,\text{kJ}$ sähköenergiaa.
- Tilanne (keitin): Vedenkeittimen hyötysuhde on ${{eta}}\,\%$, ja se ottaa ${{eo}}\,\text{kJ}$ sähköenergiaa.
- Tilanne (ledi): LED-lampun hyötysuhde on ${{eta}}\,\%$, ja se ottaa ${{eo}}\,\text{kJ}$ sähköenergiaa.
- Kysymys: Kuinka paljon hyötyenergiaa laite antaa?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $\eta={{eta}}\,\%$, $E_\text{o}={{eo}}\,\text{kJ}$. Kysytty: hyötyenergia $E_\text{a}$.
2. **Periaate.** Hyötysuhde on hyötyenergian osuus laitteeseen otetusta energiasta.
3. **Kaava.** $\eta=\dfrac{E_\text{a}}{E_\text{o}}\ \Rightarrow\ E_\text{a}=\eta\,E_\text{o}$
4. **Muunnokset.** Prosentti muutetaan luvuksi: $1\,\%=0{,}01$, joten $\eta={{eta}}\cdot0{,}01$.
5. **Sijoitus.** $E_\text{a}={{eta}}\cdot0{,}01\cdot{{eo}}\,\text{kJ}$
6. **Vastaus.** $E_\text{a}={{a}}\,\text{kJ}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Hyötyenergia on pienempi kuin otettu energia ${{eo}}\,\text{kJ}$, kuten pitää.

### otettu

- Tilanne (moottori): Sähkömoottorin hyötysuhde on ${{eta}}\,\%$, ja se antaa hyötyenergiaa ${{ea}}\,\text{kJ}$.
- Tilanne (keitin): Vedenkeittimen hyötysuhde on ${{eta}}\,\%$, ja veteen siirtyy lämpöenergiaa ${{ea}}\,\text{kJ}$.
- Tilanne (ledi): LED-lampun hyötysuhde on ${{eta}}\,\%$, ja se antaa valoenergiaa ${{ea}}\,\text{kJ}$.
- Kysymys: Kuinka paljon sähköenergiaa laite ottaa?

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $\eta={{eta}}\,\%$, $E_\text{a}={{ea}}\,\text{kJ}$. Kysytty: otettu energia $E_\text{o}$.
2. **Periaate.** Hyötysuhde on hyötyenergian osuus laitteeseen otetusta energiasta.
3. **Kaava.** $\eta=\dfrac{E_\text{a}}{E_\text{o}}\ \Rightarrow\ E_\text{o}=\dfrac{E_\text{a}}{\eta}$
4. **Muunnokset.** Prosentti muutetaan luvuksi: $1\,\%=0{,}01$, joten $\eta={{eta}}\cdot0{,}01$.
5. **Sijoitus.** $E_\text{o}=\dfrac{ {{ea}}\,\text{kJ} }{ {{eta}}\cdot0{,}01 }$
6. **Vastaus.** $E_\text{o}={{a}}\,\text{kJ}$. Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}.
7. **Järkevyys.** Otettu energia on suurempi kuin hyötyenergia ${{ea}}\,\text{kJ}$, kuten pitää.

### Palautteet tyypillisiin virheisiin

- `eta-kaanteinen`: Jako meni väärin päin. Hyötysuhde on hyötyenergia jaettuna otetulla energialla.
- `eta-haviot`: Laskit häviöiden osuuden. Hyötysuhde on hyötyenergian osuus otetusta energiasta.
- `eta-suhdeluku`: Tulos on vielä suhdeluku. Muuta se prosenteiksi kertomalla luvulla $100\,\%$.
- `teho-kaanteinen`: Jako meni väärin päin. Hyötysuhde on hyötyteho jaettuna otetulla teholla.
- `teho-haviot`: Laskit häviötehon osuuden. Hyötysuhde on hyötytehon osuus otetusta tehosta.
- `teho-suhdeluku`: Tulos on vielä suhdeluku. Muuta se prosenteiksi kertomalla luvulla $100\,\%$.
- `hyoty-ei-prosentti`: Käytit prosenttilukua sellaisenaan. Muuta se ensin luvuksi: $1\,\%=0{,}01$.
- `hyoty-jaettu`: Jaoit otetun energian hyötysuhteella. Hyötyenergia on osuus otetusta energiasta: $E_\text{a}=\eta\,E_\text{o}$.
- `hyoty-haviot`: Laskit häviöt. Kysytty on hyötyenergia, joka saadaan hyötysuhteella: $E_\text{a}=\eta\,E_\text{o}$.
- `otettu-kerrottu`: Kerroit hyötyenergian hyötysuhteella. Otettu energia on suurempi kuin hyötyenergia: $E_\text{o}=E_\text{a}/\eta$.
- `otettu-ei-prosentti`: Jaoit prosenttiluvulla. Muuta se ensin luvuksi: $1\,\%=0{,}01$.

390 px: ![390 px](kaappaukset/fy2-r-hyotysuhde-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-hyotysuhde-fi-1280.png)

## 6. Energiavirtakuva

### hyoty

- Tilanne (leluauto): Leluauton pieni sähkömoottori ottaa sähköenergiaa ${{e}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Tilanne (tuuletin): Pienen pöytätuulettimen sähkömoottori ottaa sähköenergiaa ${{e}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Tilanne (pumppu): Akvaarion pienen vesipumpun sähkömoottori ottaa sähköenergiaa ${{e}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Kysymys: Kuinka paljon hyötyenergiaa moottori antaa? Anna vastaus jouleina.
- Kuvan vaihtoehtoinen teksti: Energiavirtakuvio ruutupaperilla. Vasemmalta moottoriin tuleva nuoli E o on 8 ruutua paksu. Oikealle lähtevä vihreä nuoli E a on 2 ruutua paksu ja alas kaartuva oranssi nuoli E h on 6 ruutua paksu.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E_\text{o}={{e}}\,\text{J}$ ja energiavirtakuva. Kysytty: hyötyenergia $E_\text{a}$.
2. **Periaate.** Energia säilyy, joten $E_\text{o}=E_\text{a}+E_\text{h}$. Nuolen paksuus on verrannollinen energiaan, joten ruutujen suhde on energioiden suhde.
3. **Kaava.** $\dfrac{E_\text{a}}{E_\text{o}}=\dfrac{2}{8}\ \Rightarrow\ E_\text{a}=\dfrac{2}{8}E_\text{o}$
4. **Muunnokset.** Kuvasta: tulevan nuolen $E_\text{o}$ paksuus on $8$ ruutua, hyötynuolen $E_\text{a}$ $2$ ruutua ja häviönuolen $E_\text{h}$ $6$ ruutua. Muunnoksia ei tarvita: energiat ovat jouleina.
5. **Sijoitus.** $E_\text{a}=\dfrac{2}{8}\cdot{{e}}\,\text{J}$
6. **Vastaus.** $E_\text{a}={{a}}\,\text{J}$. Annetussa arvossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}. Ruutujen lukumäärät ovat tarkkoja.
7. **Järkevyys.** Hyötynuoli on kapea, joten hyötyenergian pitää olla selvästi pienempi kuin otettu energia ${{e}}\,\text{J}$: ${{a}}\,\text{J}$ on.

### havio

- Tilanne (leluauto): Leluauton pieni sähkömoottori ottaa sähköenergiaa ${{e}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Tilanne (tuuletin): Pienen pöytätuulettimen sähkömoottori ottaa sähköenergiaa ${{e}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Tilanne (pumppu): Akvaarion pienen vesipumpun sähkömoottori ottaa sähköenergiaa ${{e}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Kysymys: Kuinka paljon energiaa menee häviöihin? Anna vastaus jouleina.
- Kuvan vaihtoehtoinen teksti: Energiavirtakuvio ruutupaperilla. Vasemmalta moottoriin tuleva nuoli E o on 8 ruutua paksu. Oikealle lähtevä vihreä nuoli E a on 2 ruutua paksu ja alas kaartuva oranssi nuoli E h on 6 ruutua paksu.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E_\text{o}={{e}}\,\text{J}$ ja energiavirtakuva. Kysytty: häviöenergia $E_\text{h}$.
2. **Periaate.** Energia säilyy, joten $E_\text{o}=E_\text{a}+E_\text{h}$. Nuolen paksuus on verrannollinen energiaan, joten ruutujen suhde on energioiden suhde.
3. **Kaava.** $\dfrac{E_\text{h}}{E_\text{o}}=\dfrac{6}{8}\ \Rightarrow\ E_\text{h}=\dfrac{6}{8}E_\text{o}$
4. **Muunnokset.** Kuvasta: tulevan nuolen $E_\text{o}$ paksuus on $8$ ruutua, hyötynuolen $E_\text{a}$ $2$ ruutua ja häviönuolen $E_\text{h}$ $6$ ruutua. Muunnoksia ei tarvita: energiat ovat jouleina.
5. **Sijoitus.** $E_\text{h}=\dfrac{6}{8}\cdot{{e}}\,\text{J}$
6. **Vastaus.** $E_\text{h}={{a}}\,\text{J}$. Annetussa arvossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}. Ruutujen lukumäärät ovat tarkkoja.
7. **Järkevyys.** Häviönuoli on suurin osa tulevasta nuolesta, mutta ei koko nuoli: ${{a}}\,\text{J}$ on pienempi kuin ${{e}}\,\text{J}$ ja yli puolet siitä.

### otto

- Tilanne (leluauto): Leluauton pieni sähkömoottori antaa hyötyenergiaa ${{u}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Tilanne (tuuletin): Pienen pöytätuulettimen sähkömoottori antaa hyötyenergiaa ${{u}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Tilanne (pumppu): Akvaarion pienen vesipumpun sähkömoottori antaa hyötyenergiaa ${{u}}\,\text{J}$. Kuva näyttää moottorin energiavirrat: nuolen paksuus on suoraan verrannollinen energiaan.
- Kysymys: Kuinka paljon sähköenergiaa moottori ottaa? Anna vastaus jouleina.
- Kuvan vaihtoehtoinen teksti: Energiavirtakuvio ruutupaperilla. Vasemmalta moottoriin tuleva nuoli E o on 8 ruutua paksu. Oikealle lähtevä vihreä nuoli E a on 2 ruutua paksu ja alas kaartuva oranssi nuoli E h on 6 ruutua paksu.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E_\text{a}={{u}}\,\text{J}$ ja energiavirtakuva. Kysytty: otettu energia $E_\text{o}$.
2. **Periaate.** Energia säilyy, joten $E_\text{o}=E_\text{a}+E_\text{h}$. Nuolen paksuus on verrannollinen energiaan, joten ruutujen suhde on energioiden suhde.
3. **Kaava.** $\dfrac{E_\text{a}}{E_\text{o}}=\dfrac{2}{8}\ \Rightarrow\ E_\text{o}=\dfrac{8}{2}E_\text{a}$
4. **Muunnokset.** Kuvasta: tulevan nuolen $E_\text{o}$ paksuus on $8$ ruutua, hyötynuolen $E_\text{a}$ $2$ ruutua ja häviönuolen $E_\text{h}$ $6$ ruutua. Muunnoksia ei tarvita: energiat ovat jouleina.
5. **Sijoitus.** $E_\text{o}=\dfrac{8}{2}\cdot{{u}}\,\text{J}$
6. **Vastaus.** $E_\text{o}={{a}}\,\text{J}$. Annetussa arvossa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}. Ruutujen lukumäärät ovat tarkkoja.
7. **Järkevyys.** Otetun energian nuoli on neljä kertaa niin paksu kuin hyötynuoli, joten vastauksen pitää olla selvästi suurempi kuin hyötyenergia ${{u}}\,\text{J}$: ${{a}}\,\text{J}$ on.

### Palautteet tyypillisiin virheisiin

- `hyoty-haviot`: Laskit häviönuolen osuuden. Hyötyä on vain vihreä nuoli.
- `hyoty-havioiden-suhde`: Vertasit hyötynuolta häviönuoleen. Vertaa sitä tulevaan nuoleen.
- `havio-hyoty`: Laskit hyötyenergian. Häviöt ovat oranssi nuoli.
- `havio-jaettu`: Jaoit häviöiden osuudella. Häviöt ovat osuus otetusta energiasta, joten otettu energia kerrotaan osuudella.
- `otto-kerrottu`: Kerroit hyötyenergian hyödyn osuudella. Otettu energia on suurempi kuin hyötyenergia, joten ruutujen suhde on toisin päin.
- `otto-vain-haviot`: Laskit häviöt. Kysytään koko tulevaa energiaa, joka on hyöty ja häviöt yhteensä.

Kuva: ![Energiavirtakuva](../../../assets/pics/fy2/rutiini-energiavirta.png)

390 px: ![390 px](kaappaukset/fy2-r-energiavirta-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-energiavirta-fi-1280.png)

## 7. Lämpöarvo ja energia

### energia

- Tilanne (takka): Takassa poltetaan ${{m}}\,\text{kg}$ ilmakuivaa polttopuuta.
- Tilanne (pelletti): Pellettikattilassa poltetaan ${{m}}\,\text{kg}$ puupellettiä.
- Tilanne (auto): Auton moottorissa palaa ${{m}}\,\text{kg}$ dieselöljyä.
- Tilanne (ahjo): Sepän ahjossa poltetaan ${{m}}\,\text{kg}$ kivihiiltä.
- Kysymys: Kuinka paljon energiaa vapautuu? Anna vastaus megajouleina.
- Kuvan vaihtoehtoinen teksti: Pylväskaavio polttoaineiden lämpöarvoista (MJ/kg): maakaasu 48, bensiini 43, diesel 43, kivihiili 26, puupelletti 17, polttopuu 15 ja turve 10.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{kg}$ ja lämpöarvo kuvasta. Kysytty: vapautuva energia $E$ megajouleina.
2. **Periaate.** Lämpöarvo $H$ on polttoaineen vapauttama energia yhtä kilogrammaa kohti. Se luetaan kuvasta, ja vapautuva energia on verrannollinen massaan.
3. **Kaava.** $E=Hm$
4. **Muunnokset.** Kuvasta $H={{H}}\,\text{MJ/kg}$. Massa on kilogrammoina, joten muunnoksia ei tarvita.
5. **Sijoitus.** $E=Hm={{H}}\,\text{MJ/kg}\cdot{{m}}\,\text{kg}$
6. **Vastaus.** $E\approx{{a}}\,\text{MJ}$. Massassa ja lämpöarvossa on kaksi numeroa, joten vastauksessa on {{sn}} merkitsevää numeroa.
7. **Järkevyys.** Yhdestä kilogrammasta vapautuu ${{H}}\,\text{MJ}$, ja massa on vähintään $1\,\text{kg}$, joten energiaa vapautuu vähintään ${{H}}\,\text{MJ}$.

### massa

- Tilanne (takka): Takassa vapautuu ${{E}}\,\text{MJ}$ energiaa, kun siinä poltetaan ilmakuivaa polttopuuta.
- Tilanne (pelletti): Pellettikattilassa vapautuu ${{E}}\,\text{MJ}$ energiaa, kun siinä poltetaan puupellettiä.
- Tilanne (auto): Auton moottorissa vapautuu ${{E}}\,\text{MJ}$ energiaa, kun siinä poltetaan dieselöljyä.
- Tilanne (ahjo): Sepän ahjossa vapautuu ${{E}}\,\text{MJ}$ energiaa, kun siinä poltetaan kivihiiltä.
- Kysymys: Kuinka paljon polttoainetta palaa? Anna vastaus kilogrammoina.
- Kuvan vaihtoehtoinen teksti: Pylväskaavio polttoaineiden lämpöarvoista (MJ/kg): maakaasu 48, bensiini 43, diesel 43, kivihiili 26, puupelletti 17, polttopuu 15 ja turve 10.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{MJ}$ ja lämpöarvo kuvasta. Kysytty: polttoaineen massa $m$ kilogrammoina.
2. **Periaate.** Lämpöarvo $H$ on polttoaineen vapauttama energia yhtä kilogrammaa kohti. Se luetaan kuvasta, ja vapautuva energia on verrannollinen massaan.
3. **Kaava.** $E=Hm\ \Rightarrow\ m=\dfrac{E}{H}$
4. **Muunnokset.** Kuvasta $H={{H}}\,\text{MJ/kg}$. Energia on megajouleina, joten muunnoksia ei tarvita.
5. **Sijoitus.** $m=\dfrac{E}{H}=\dfrac{ {{E}}\,\text{MJ} }{ {{H}}\,\text{MJ/kg} }$
6. **Vastaus.** $m\approx{{a}}\,\text{kg}$. Energiassa ja lämpöarvossa on kaksi numeroa, joten vastauksessa on {{sn}} merkitsevää numeroa.
7. **Järkevyys.** Tulo $Hm$ on likimain annettu energia ${{E}}\,\text{MJ}$. Massa on muutaman kilogramman suuruusluokkaa.

### Palautteet tyypillisiin virheisiin

- `energia-jaettu`: Jaoit lämpöarvon massalla. Lämpöarvo on energia yhtä kilogrammaa kohti, joten se kerrotaan massalla: $E=Hm$.
- `massa-kerrottu`: Kerroit energian lämpöarvolla. Massa on energia jaettuna lämpöarvolla: $m=E/H$.
- `massa-nurin`: Jako on väärin päin. Jaa energia lämpöarvolla: $m=E/H$.

Kuva: ![Lämpöarvo ja energia](../../../assets/pics/fy2/rutiini-lampoarvo.png)

390 px: ![390 px](kaappaukset/fy2-r-lampoarvo-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-lampoarvo-fi-1280.png)

## 8. Siirtohäviö

### perille

- Tilanne (sahko): Sähköverkko saa voimalaitokselta ${{e}}\,\text{MWh}$ sähköenergiaa.
- Tilanne (kaukolampo): Kaukolämpöverkko saa voimalaitokselta ${{e}}\,\text{MWh}$ lämpöenergiaa.
- Kysymys: Kuinka paljon energiaa tulee perille? Anna vastaus megawattitunteina.
- Kuvan vaihtoehtoinen teksti: Energiavirtakuva. Sähköverkossa lähtevästä energiasta 96 % tulee perille ja 4 % häviää. Kaukolämpöverkossa 91 % tulee perille ja 9 % häviää.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E_\text{lähtö}={{e}}\,\text{MWh}$ ja kuva. Kysytty: perille tuleva energia $E_\text{perille}$.
2. **Periaate.** Energia säilyy: lähtevä energia jakautuu perille tulevaan energiaan ja siirtohäviöön. Kuva antaa niiden osuudet lähtevästä energiasta.
3. **Kaava.** Perille tulevan osuus on $\eta$: $E_\text{perille}=\eta E_\text{lähtö}$
4. **Muunnokset.** Kuvasta $\eta={{p}}\,\%$.
5. **Sijoitus.** $E_\text{perille}={{p}}\,\%\cdot{{e}}\,\text{MWh}$
6. **Vastaus.** Annetuissa arvoissa on kaksi numeroa, joten vastauksessa on {{sn}} merkitsevää numeroa: $E_\text{perille}\approx{{a}}\,\text{MWh}$
7. **Järkevyys.** Suurin osa tulee perille, joten vastauksen pitää olla hieman pienempi kuin ${{e}}\,\text{MWh}$: ${{a}}\,\text{MWh}$ on.

### havio

- Tilanne (sahko): Sähköverkko saa voimalaitokselta ${{e}}\,\text{MWh}$ sähköenergiaa.
- Tilanne (kaukolampo): Kaukolämpöverkko saa voimalaitokselta ${{e}}\,\text{MWh}$ lämpöenergiaa.
- Kysymys: Kuinka paljon energiaa häviää matkalla? Anna vastaus megawattitunteina.
- Kuvan vaihtoehtoinen teksti: Energiavirtakuva. Sähköverkossa lähtevästä energiasta 96 % tulee perille ja 4 % häviää. Kaukolämpöverkossa 91 % tulee perille ja 9 % häviää.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E_\text{lähtö}={{e}}\,\text{MWh}$ ja kuva. Kysytty: siirtohäviö $E_\text{häviö}$.
2. **Periaate.** Energia säilyy: lähtevä energia jakautuu perille tulevaan energiaan ja siirtohäviöön. Kuva antaa niiden osuudet lähtevästä energiasta.
3. **Kaava.** $E_\text{häviö}=hE_\text{lähtö}$, missä $h$ on häviöiden osuus.
4. **Muunnokset.** Kuvasta $h={{h}}\,\%$. Kuvan osuuksia käytetään tarkkoina.
5. **Sijoitus.** $E_\text{häviö}={{h}}\,\%\cdot{{e}}\,\text{MWh}$
6. **Vastaus.** Lähtevässä energiassa on kaksi numeroa, joten vastauksessa on {{sn}} merkitsevää numeroa: $E_\text{häviö}\approx{{a}}\,\text{MWh}$
7. **Järkevyys.** Häviöosuus on pieni, joten häviön pitää olla paljon pienempi kuin lähtevä energia ${{e}}\,\text{MWh}$: ${{a}}\,\text{MWh}$ on.

### lahetys

- Tilanne (sahko): Sähköverkko toimittaa käyttäjille ${{d}}\,\text{MWh}$ sähköenergiaa.
- Tilanne (kaukolampo): Kaukolämpöverkko toimittaa käyttäjille ${{d}}\,\text{MWh}$ lämpöenergiaa.
- Kysymys: Kuinka paljon energiaa verkkoon pitää syöttää? Anna vastaus megawattitunteina.
- Kuvan vaihtoehtoinen teksti: Energiavirtakuva. Sähköverkossa lähtevästä energiasta 96 % tulee perille ja 4 % häviää. Kaukolämpöverkossa 91 % tulee perille ja 9 % häviää.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: perille tuleva energia ${{d}}\,\text{MWh}$ ja kuva. Kysytty: verkkoon syötetty energia $E_\text{lähtö}$.
2. **Periaate.** Energia säilyy: lähtevä energia jakautuu perille tulevaan energiaan ja siirtohäviöön. Kuva antaa niiden osuudet lähtevästä energiasta.
3. **Kaava.** Perille tulevan osuus on $\eta$. Silloin $E_\text{perille}=\eta E_\text{lähtö}\ \Rightarrow\ E_\text{lähtö}=\dfrac{E_\text{perille}}{\eta}$
4. **Muunnokset.** Kuvasta $\eta={{p}}\,\%$.
5. **Sijoitus.** $E_\text{lähtö}=\dfrac{ {{d}}\,\text{MWh} }{ {{p}}\,\% }$
6. **Vastaus.** Annetuissa arvoissa on kaksi numeroa, joten vastauksessa on {{sn}} merkitsevää numeroa: $E_\text{lähtö}\approx{{a}}\,\text{MWh}$
7. **Järkevyys.** Osa energiasta häviää matkalla, joten verkkoon pitää syöttää enemmän kuin käyttäjät saavat (${{d}}\,\text{MWh}$): ${{a}}\,\text{MWh}$ on enemmän.

### Palautteet tyypillisiin virheisiin

- `perille-haviot`: Laskit häviön. Perille tulee häviön verran vähemmän kuin lähtee, joten käytä perille tulevan osuutta.
- `perille-jaettu`: Jaoit osuudella. Perille tulee osa lähtevästä energiasta, joten lähtevä energia kerrotaan osuudella.
- `havio-perille`: Laskit perille tulevan energian. Kysytään häviötä, eli käytä häviöiden osuutta.
- `lahetys-kerrottu`: Kerroit perille tulevan energian osuudella. Verkkoon pitää syöttää enemmän kuin perille tulee, joten jaa osuudella.
- `lahetys-havio-osuus`: Jaoit häviöiden osuudella. Perille tuleva energia on perille tulevan osuus lähtevästä, joten jaa sillä osuudella.

Kuva: ![Siirtohäviö](../../../assets/pics/fy2/rutiini-siirtohavio.png)

390 px: ![390 px](kaappaukset/fy2-r-siirtohavio-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-siirtohavio-fi-1280.png)

## 9. Sähkön hiilidioksidipäästö

### paasto

- Tilanne (kivihiili): Sähkö tuotetaan kivihiilellä. Talous käyttää sitä ${{E}}\,\text{kWh}$.
- Tilanne (maakaasu): Sähkö tuotetaan maakaasulla. Talous käyttää sitä ${{E}}\,\text{kWh}$.
- Tilanne (vesivoima): Sähkö tuotetaan vesivoimalla. Talous käyttää sitä ${{E}}\,\text{kWh}$.
- Tilanne (ydinvoima): Sähkö tuotetaan ydinvoimalla. Talous käyttää sitä ${{E}}\,\text{kWh}$.
- Kysymys: Kuinka paljon hiilidioksidiekvivalenttia syntyy? Anna vastaus kilogrammoina.
- Kuvan vaihtoehtoinen teksti: Pylväskaavio sähköntuotannon päästökertoimista (g CO₂-ekv./kWh): kivihiili 820, maakaasu 490, biomassa 230, aurinko 41–48, vesivoima 24, ydinvoima 12 ja tuuli 11–12.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{kWh}$ ja päästökerroin kuvasta. Kysytty: päästö $m$ kilogrammoina.
2. **Periaate.** Päästökerroin $e$ kertoo, montako grammaa hiilidioksidiekvivalenttia syntyy yhtä kilowattituntia kohti. Päästö on verrannollinen energiaan.
3. **Kaava.** $m=eE$
4. **Muunnokset.** Kuvan kerroin on grammoina kilowattituntia kohti. Kilogrammoina $e={{e}}\,\text{kg/kWh}$, koska $1\,\text{g}=0{,}001\,\text{kg}$.
5. **Sijoitus.** $m=eE={{e}}\,\text{kg/kWh}\cdot{{E}}\,\text{kWh}$
6. **Vastaus.** $m\approx{{a}}\,\text{kg}$. Kuvan päästökertoimet on pyöristetty kahteen numeroon, joten vastauksessa on {{sn}} merkitsevää numeroa.
7. **Järkevyys.** Jokaisesta kilowattitunnista syntyy ${{e}}\,\text{kg}$ päästöä, eli alle yksi kilogramma. Siksi päästön kilogrammaluvun pitää olla pienempi kuin energian kilowattituntiluku ${{E}}$.

### energia

- Tilanne (kivihiili): Sähkö tuotetaan kivihiilellä. Tuotannosta syntyy ${{m}}\,\text{kg}$ hiilidioksidiekvivalenttia.
- Tilanne (maakaasu): Sähkö tuotetaan maakaasulla. Tuotannosta syntyy ${{m}}\,\text{kg}$ hiilidioksidiekvivalenttia.
- Tilanne (vesivoima): Sähkö tuotetaan vesivoimalla. Tuotannosta syntyy ${{m}}\,\text{kg}$ hiilidioksidiekvivalenttia.
- Tilanne (ydinvoima): Sähkö tuotetaan ydinvoimalla. Tuotannosta syntyy ${{m}}\,\text{kg}$ hiilidioksidiekvivalenttia.
- Kysymys: Kuinka paljon sähköenergiaa tuotettiin? Anna vastaus kilowattitunteina.
- Kuvan vaihtoehtoinen teksti: Pylväskaavio sähköntuotannon päästökertoimista (g CO₂-ekv./kWh): kivihiili 820, maakaasu 490, biomassa 230, aurinko 41–48, vesivoima 24, ydinvoima 12 ja tuuli 11–12.

Ratkaisu:

1. **Annettu ja kysytty.** Annettu: päästö $m={{m}}\,\text{kg}$ ja päästökerroin kuvasta. Kysytty: energia $E$ kilowattitunteina.
2. **Periaate.** Päästökerroin $e$ kertoo, montako grammaa hiilidioksidiekvivalenttia syntyy yhtä kilowattituntia kohti. Päästö on verrannollinen energiaan.
3. **Kaava.** $m=eE\ \Rightarrow\ E=\dfrac{m}{e}$
4. **Muunnokset.** Kuvan kerroin on grammoina kilowattituntia kohti. Kilogrammoina $e={{e}}\,\text{kg/kWh}$, koska $1\,\text{g}=0{,}001\,\text{kg}$.
5. **Sijoitus.** $E=\dfrac{m}{e}=\dfrac{ {{m}}\,\text{kg} }{ {{e}}\,\text{kg/kWh} }$
6. **Vastaus.** $E\approx{{a}}\,\text{kWh}$. Kuvan päästökertoimet on pyöristetty kahteen numeroon, joten vastauksessa on {{sn}} merkitsevää numeroa.
7. **Järkevyys.** Tulo $eE$ on likimain annettu päästö ${{m}}\,\text{kg}$.

### Palautteet tyypillisiin virheisiin

- `paasto-grammoina`: Luku on grammoina. Muunna kilogrammoiksi: $1000\,\text{g}=1\,\text{kg}$.
- `paasto-jaettu`: Jaoit energian päästökertoimella. Päästö on kerroin kertaa energia: $m=eE$.
- `energia-ei-muunnosta`: Muunnos puuttuu: jaoit kilogrammat grammoina annetulla kertoimella. Muunna kerroin ensin kilogrammoiksi kilowattituntia kohti.
- `energia-kerrottu`: Kerroit päästön kertoimella. Energia on päästö jaettuna kertoimella: $E=m/e$.

Kuva: ![Sähkön hiilidioksidipäästö](../../../assets/pics/fy2/rutiini-co2.png)

390 px: ![390 px](kaappaukset/fy2-r-co2-fi-390.png)

1280 px: ![1280 px](kaappaukset/fy2-r-co2-fi-1280.png)
