# FY8:n rutiiniharjoitukset (103.8, toinen erä): tyyppien 7, 8 ja 12 suomenkieliset tekstit

Paikkamerkit `{{…}}` ovat arvottavia lukuja (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä). Englannin- ja selkokieliset tekstit ovat tiedostoissa `content/en/FY8/rutiinit/` ja `content/fi-easy/FY8/rutiinit/`.

## Hajoamislaki (`fy8-r-hajoamislaki`)


### `aktiivisuus`

**Tilanteet**

- *ruisku*: PET-kuvausta varten täytetyssä ruiskussa on fluori-18:lla merkittyä merkkiainetta (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Käsittele kuvasta luettuja arvoja tarkkoina. Täytöstä on kulunut $ {{t}}\,\text{min}$.
- *odotus*: Potilas odottaa PET-kuvausta, ja hänelle varatussa ruiskussa on fluori-18:lla merkittyä merkkiainetta (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Käsittele kuvasta luettuja arvoja tarkkoina. Täytöstä on kulunut $ {{t}}\,\text{min}$.
- *kuvaus*: Sairaalan isotooppiosastolla täytetään ruisku fluori-18:lla merkityllä merkkiaineella (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Käsittele kuvasta luettuja arvoja tarkkoina. Täytöstä on kulunut $ {{t}}\,\text{min}$.

![](../../../assets/pics/fy8/rutiini-fdg.png)

Kuvan vaihtoehtoteksti: Kuvaaja: FDG-ruiskun aktiivisuus A (MBq) ajan t (min) funktiona. Käyrä laskee yhä loivemmin. Se alkaa arvosta 480 MBq, on 240 MBq kohdassa 110 min, 120 MBq kohdassa 220 min ja 60 MBq kohdassa 330 min.

**Kysymys:** Mikä on ruiskun aktiivisuus silloin?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $t={{t}}\,\text{min}$, $T_{1/2}=110\,\text{min}$ ja kuvaaja. Kysytty: aktiivisuus $A$ yksikössä $\text{MBq}$.
2. **Periaate.** Jokaisella fluori-18-ytimellä on sama hajoamistodennäköisyys aikayksikössä. Siksi aktiivisuus puolittuu aina samassa ajassa, puoliintumisajassa $T_{1/2}$. **Kuvaajan lukeminen:** käyrä alkaa arvosta $A_0=480\,\text{MBq}$.
3. **Kaava.** $A=A_0\left(\tfrac{1}{2}\right)^{t/T_{1/2}}$
4. **Muunnokset.** Ei tarvita: $t$ ja $T_{1/2}$ ovat molemmat minuutteina, joten suhde $t/T_{1/2}$ on paljas luku.
5. **Sijoitus.** $\begin{aligned}A&=480\,\text{MBq}\\&\quad\cdot\left(\tfrac{1}{2}\right)^{ {{t}}\,\text{min}/110\,\text{min}}\end{aligned}$
6. **Vastaus.** $A\approx{{a}}\,\text{MBq}$. Ajassa ja puoliintumisajassa on kolme merkitsevää numeroa ja kuvasta luettu arvo on tarkka, joten vastauksessa on kolme merkitsevää numeroa.
7. **Järkevyys.** Aikaa on kulunut yli yksi puoliintumisaika, joten aktiivisuuden pitää olla alle $240\,\text{MBq}$. Tuloksen voi tarkistaa kuvasta kohdassa $t={{t}}\,\text{min}$.

**Esimerkkiarvonta** (odotus): Potilas odottaa PET-kuvausta, ja hänelle varatussa ruiskussa on fluori-18:lla merkittyä merkkiainetta (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Käsittele kuvasta luettuja arvoja tarkkoina. Täytöstä on kulunut $ 264\,\text{min}$. **Vastaus: 90,9 MBq**

### `aika`

**Tilanteet**

- *ruisku*: PET-kuvausta varten täytetyssä ruiskussa on fluori-18:lla merkittyä merkkiainetta (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Käsittele kuvasta luettuja arvoja tarkkoina. Ruiskun aktiivisuus on pudonnut arvoon $A={{A}}\,\text{MBq}$.
- *odotus*: Potilas odottaa PET-kuvausta, ja hänelle varatussa ruiskussa on fluori-18:lla merkittyä merkkiainetta (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Käsittele kuvasta luettuja arvoja tarkkoina. Ruiskun aktiivisuus on pudonnut arvoon $A={{A}}\,\text{MBq}$.
- *kuvaus*: Sairaalan isotooppiosastolla täytetään ruisku fluori-18:lla merkityllä merkkiaineella (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Käsittele kuvasta luettuja arvoja tarkkoina. Ruiskun aktiivisuus on pudonnut arvoon $A={{A}}\,\text{MBq}$.

![](../../../assets/pics/fy8/rutiini-fdg.png)

Kuvan vaihtoehtoteksti: Kuvaaja: FDG-ruiskun aktiivisuus A (MBq) ajan t (min) funktiona. Käyrä laskee yhä loivemmin. Se alkaa arvosta 480 MBq, on 240 MBq kohdassa 110 min, 120 MBq kohdassa 220 min ja 60 MBq kohdassa 330 min.

**Kysymys:** Kuinka monta minuuttia täytöstä on kulunut?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $A={{A}}\,\text{MBq}$, $T_{1/2}=110\,\text{min}$ ja kuvaaja. Kysytty: kulunut aika $t$ yksikössä $\text{min}$.
2. **Periaate.** Aktiivisuus puolittuu aina yhdessä puoliintumisajassa $T_{1/2}$. Aika saadaan hajoamislaista logaritmin avulla. **Kuvaajan lukeminen:** käyrä alkaa arvosta $A_0=480\,\text{MBq}$.
3. **Kaava.** $\begin{aligned}A&=A_0\left(\tfrac{1}{2}\right)^{t/T_{1/2}}\\[4pt]\ln\dfrac{A_0}{A}&=\dfrac{t}{T_{1/2}}\ln 2\\[4pt]t&=T_{1/2}\,\dfrac{\ln(A_0/A)}{\ln 2}\end{aligned}$
4. **Muunnokset.** Ei tarvita: $T_{1/2}$ on minuutteina ja suhde $A_0/A$ on paljas luku.
5. **Sijoitus.** $t=110\,\text{min}\cdot\dfrac{\ln\dfrac{480\,\text{MBq}}{ {{A}}\,\text{MBq}}}{\ln 2}$
6. **Vastaus.** $t\approx{{a}}\,\text{min}$. Aktiivisuudessa ja puoliintumisajassa on kolme merkitsevää numeroa ja kuvasta luettu arvo on tarkka, joten vastauksessa on kolme merkitsevää numeroa.
7. **Järkevyys.** Aktiivisuus on alle puolet alkuarvosta, joten aikaa on pitänyt kulua yli $110\,\text{min}$. Tuloksen voi tarkistaa kuvasta.

**Esimerkkiarvonta** (odotus): Potilas odottaa PET-kuvausta, ja hänelle varatussa ruiskussa on fluori-18:lla merkittyä merkkiainetta (FDG). Kuvassa on ruiskun aktiivisuus $A$ ajan $t$ funktiona, kun $t=0$ on täyttöhetki. Fluori-18:n puoliintumisaika on $110\,\text{min}$. Käsittele kuvasta luettuja arvoja tarkkoina. Ruiskun aktiivisuus on pudonnut arvoon $A=87,3\,\text{MBq}$. **Vastaus: 270 min**

### Virhepalautteet

- `akt-e`: Käytit potenssissa lukua $e$ ja eksponenttina $-t/T_{1/2}$. Puoliintumisajalla kantaluku on $\tfrac{1}{2}$. Jos käytät lukua $e$, eksponentissa on myös $\ln 2$.
- `akt-kaannetty`: Eksponentissa on osamäärä väärin päin. Puoliintumisaikojen määrä on $t/T_{1/2}$ eli kulunut aika jaettuna puoliintumisajalla.
- `aika-lineaarinen`: Oletit, että aktiivisuus vähenee saman verran joka minuutti. Aktiivisuus vähenee samalla osuudella, joten tarvitaan logaritmi.
- `aika-kaannetty`: Osamäärä on väärin päin. Yhtälöstä $\ln(A_0/A)=(t/T_{1/2})\ln 2$ saadaan $t=T_{1/2}\ln(A_0/A)/\ln 2$.

## Gammasäteilyn vaimeneminen (`fy8-r-vaimeneminen`)


### `taajuus`

**Tilanteet**

- *mittaus*: Gammalähteen ja GM-putken väliin lisätään tuntemattoman aineen levyjä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Levyjen kokonaispaksuus on $d={{d}}\,\text{mm}$. Vastauksen yksikkö $\text{min}^{-1}$ tarkoittaa pulsseja minuutissa.
- *koulu*: Fysiikan työssä opiskelija lisää gammalähteen ja GM-putken väliin tuntemattoman aineen levyjä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Levyjen kokonaispaksuus on $d={{d}}\,\text{mm}$. Vastauksen yksikkö $\text{min}^{-1}$ tarkoittaa pulsseja minuutissa.
- *testi*: Laboratoriossa testataan tuntemattoman aineen levyjen kykyä vaimentaa gammasäteilyä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Levyjen kokonaispaksuus on $d={{d}}\,\text{mm}$. Vastauksen yksikkö $\text{min}^{-1}$ tarkoittaa pulsseja minuutissa.

![](../../../assets/pics/fy8/rutiini-vaimennus.png)

Kuvan vaihtoehtoteksti: Kuvaaja: gammasäteilyn nettopulssitaajuus (pulssia/min) tuntemattoman aineen levyjen kokonaispaksuuden d (mm) funktiona. Käyrä on 800 paksuudella 0 mm, 400 paksuudella 12 mm, 200 paksuudella 24 mm, 100 paksuudella 36 mm ja 50 paksuudella 48 mm.

**Kysymys:** Mikä on nettopulssitaajuus levyjen takana?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $d={{d}}\,\text{mm}$ ja kuvaaja. Kysytty: nettopulssitaajuus $I$ yksikössä $\text{min}^{-1}$.
2. **Periaate.** Jokainen puoliintumispaksuuden verran ainetta puolittaa säteilyn. Nettopulssitaajuus on verrannollinen intensiteettiin, joten sille pätee sama laki. **Kuvaajan lukeminen:** ilman levyjä nettopulssitaajuus on $I_0=800\,\text{pulssia/min}$. Puolet siitä, $400\,\text{pulssia/min}$, on kohdassa $12\,\text{mm}$, joten $d_{1/2}=12\,\text{mm}$.
3. **Kaava.** $I=I_0\left(\tfrac{1}{2}\right)^{d/d_{1/2}}$
4. **Muunnokset.** Ei tarvita: $d$ ja $d_{1/2}$ ovat molemmat millimetreinä, joten niiden suhde on paljas luku.
5. **Sijoitus.** $\begin{aligned}I&=800\,\text{min}^{-1}\\&\quad\cdot\left(\tfrac{1}{2}\right)^{ {{d}}\,\text{mm}/12\,\text{mm}}\end{aligned}$
6. **Vastaus.** $I\approx{{a}}\,\text{min}^{-1}$ eli pulssia minuutissa. Paksuudessa on kolme merkitsevää numeroa ja kuvasta luetut arvot ovat tarkkoja, joten vastauksessa on kolme merkitsevää numeroa.
7. **Järkevyys.** Paksuus on suurempi kuin $d_{1/2}=12\,\text{mm}$, joten pulssitaajuuden pitää olla alle $400\,\text{min}^{-1}$.

**Esimerkkiarvonta** (koulu): Fysiikan työssä opiskelija lisää gammalähteen ja GM-putken väliin tuntemattoman aineen levyjä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Levyjen kokonaispaksuus on $d=34,5\,\text{mm}$. Vastauksen yksikkö $\text{min}^{-1}$ tarkoittaa pulsseja minuutissa. **Vastaus: 109 min^-1**

### `paksuus`

**Tilanteet**

- *mittaus*: Gammalähteen ja GM-putken väliin lisätään tuntemattoman aineen levyjä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Nettopulssitaajuudesta halutaan jäävän $ {{p}}\,\%$ alkuperäisestä.
- *koulu*: Fysiikan työssä opiskelija lisää gammalähteen ja GM-putken väliin tuntemattoman aineen levyjä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Nettopulssitaajuudesta halutaan jäävän $ {{p}}\,\%$ alkuperäisestä.
- *testi*: Laboratoriossa testataan tuntemattoman aineen levyjen kykyä vaimentaa gammasäteilyä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Nettopulssitaajuudesta halutaan jäävän $ {{p}}\,\%$ alkuperäisestä.

![](../../../assets/pics/fy8/rutiini-vaimennus.png)

Kuvan vaihtoehtoteksti: Kuvaaja: gammasäteilyn nettopulssitaajuus (pulssia/min) tuntemattoman aineen levyjen kokonaispaksuuden d (mm) funktiona. Käyrä on 800 paksuudella 0 mm, 400 paksuudella 12 mm, 200 paksuudella 24 mm, 100 paksuudella 36 mm ja 50 paksuudella 48 mm.

**Kysymys:** Kuinka paksu levykerroksen pitää olla millimetreinä?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: läpäisevä osuus $I/I_0={{p}}\,\%$ ja kuvaaja. Kysytty: paksuus $d$ yksikössä $\text{mm}$.
2. **Periaate.** Jokainen puoliintumispaksuuden verran ainetta puolittaa säteilyn. Paksuus saadaan vaimenemislaista logaritmin avulla. **Kuvaajan lukeminen:** ilman levyjä nettopulssitaajuus on $I_0=800\,\text{pulssia/min}$. Puolet siitä, $400\,\text{pulssia/min}$, on kohdassa $12\,\text{mm}$, joten $d_{1/2}=12\,\text{mm}$.
3. **Kaava.** $\begin{aligned}I&=I_0\left(\tfrac{1}{2}\right)^{d/d_{1/2}}\\[4pt]\ln\dfrac{I_0}{I}&=\dfrac{d}{d_{1/2}}\ln 2\\[4pt]d&=d_{1/2}\,\dfrac{\ln(I_0/I)}{\ln 2}\end{aligned}$
4. **Muunnokset.** Prosentti on sadasosa, joten $I/I_0={{p}}/100$ ja $I_0/I=100/ {{p}}$.
5. **Sijoitus.** $d=12\,\text{mm}\cdot\dfrac{\ln(100/ {{p}})}{\ln 2}$
6. **Vastaus.** $d\approx{{a}}\,\text{mm}$. Osuudessa on kolme merkitsevää numeroa ja kuvasta luetut arvot ovat tarkkoja, joten vastauksessa on kolme merkitsevää numeroa.
7. **Järkevyys.** Alle puolet säteilystä pääsee läpi, joten paksuuden pitää olla yli $12\,\text{mm}$.

**Esimerkkiarvonta** (koulu): Fysiikan työssä opiskelija lisää gammalähteen ja GM-putken väliin tuntemattoman aineen levyjä. Kuvassa on nettopulssitaajuus, josta taustasäteily on vähennetty, levyjen kokonaispaksuuden $d$ funktiona. Käsittele kuvasta luettuja arvoja tarkkoina. Nettopulssitaajuudesta halutaan jäävän $ 8,09\,\%$ alkuperäisestä. **Vastaus: 43,5 mm**

### Virhepalautteet

- `taa-jako`: Puolittuminen toistuu: jokainen puoliintumispaksuus puolittaa säteilyn uudelleen. Siksi määrä $d/d_{1/2}$ on eksponenttina eikä jakajana.
- `taa-e`: Käytit potenssissa lukua $e$ ja eksponenttina $-d/d_{1/2}$. Puoliintumispaksuudella kantaluku on $\tfrac{1}{2}$. Jos käytät lukua $e$, eksponentissa on myös $\ln 2$.
- `pak-lineaarinen`: Oletit, että jokainen millimetri poistaa saman määrän säteilyä. Jokainen yhtä paksu kerros poistaa saman osuuden, joten tarvitaan logaritmi.
- `pak-ln2`: Unohdit jakaa luvulla $\ln 2$. Yhtälöstä $\ln(I_0/I)=(d/d_{1/2})\ln 2$ saadaan $d=d_{1/2}\ln(I_0/I)/\ln 2$.

## Punasiirtymä ja etäisyys (`fy8-r-punasiirtyma`)


### `etaisyys`

**Tilanteet**

- *spektri*: Tähtitieteilijät mittaavat galaksin spektrin, ja sen punasiirtymä on $z={{z}}$. Kuvassa on yhdeksän galaksin etääntymisnopeus $v$ etäisyyden $d$ funktiona ja pisteisiin sovitettu suora. Valon nopeus on $c=2{,}998\cdot10^{5}\,\text{km/s}$. Käsittele kuvasta luettuja arvoja tarkkoina.
- *kartoitus*: Taivaan kartoituksessa löytyy galaksi, jonka punasiirtymä on $z={{z}}$. Kuvassa on yhdeksän galaksin etääntymisnopeus $v$ etäisyyden $d$ funktiona ja pisteisiin sovitettu suora. Valon nopeus on $c=2{,}998\cdot10^{5}\,\text{km/s}$. Käsittele kuvasta luettuja arvoja tarkkoina.
- *vety*: Galaksin vedyn spektriviivat ovat siirtyneet pidempiin aallonpituuksiin, ja punasiirtymä on $z={{z}}$. Kuvassa on yhdeksän galaksin etääntymisnopeus $v$ etäisyyden $d$ funktiona ja pisteisiin sovitettu suora. Valon nopeus on $c=2{,}998\cdot10^{5}\,\text{km/s}$. Käsittele kuvasta luettuja arvoja tarkkoina.

![](../../../assets/pics/fy8/rutiini-hubble.png)

Kuvan vaihtoehtoteksti: Kuvaaja: yhdeksän galaksin etääntymisnopeus v (km/s) etäisyyden d (Mpc) funktiona. Pisteet ovat lähellä origon kautta kulkevaa suoraa, joka kulkee pisteen d = 250 Mpc, v = 18 000 km/s kautta.

**Kysymys:** Kuinka kaukana galaksi on kuvan aineiston perusteella?

**Ratkaisu**

1. **Annettu ja kysytty.** Annettu: $z={{z}}$, $c=2{,}998\cdot10^{5}\,\text{km/s}$ ja kuvaaja. Kysytty: etäisyys $d$ yksikössä $\text{Mpc}$.
2. **Periaate.** Hubblen ja Lemaîtren lain mukaan galaksin etääntymisnopeus on suoraan verrannollinen etäisyyteen. Pienellä punasiirtymällä nopeus on $v=cz$. **Kuvaajan lukeminen:** suora kulkee origon ja pisteen, jossa $d=250\,\text{Mpc}$ ja $v=18\,000\,\text{km/s}$, kautta, joten sen kulmakerroin on $H_0=72{,}0\,\tfrac{\text{km/s}}{\text{Mpc}}$.
3. **Kaava.** $\begin{aligned}v&=cz\\[4pt]v&=H_0\,d\\[4pt]d&=\dfrac{cz}{H_0}\end{aligned}$
4. **Muunnokset.** Ei tarvita: nopeus on kilometreinä sekunnissa ja $H_0$ yksikössä $\tfrac{\text{km/s}}{\text{Mpc}}$, joten etäisyys tulee megaparsekeina.
5. **Sijoitus.** $\begin{aligned}d&=\dfrac{2{,}998\cdot10^{5}\,\text{km/s}\cdot{{z}} }{72{,}0\,\tfrac{\text{km/s}}{\text{Mpc}}}\end{aligned}$
6. **Vastaus.** $d\approx{{a}}\,\text{Mpc}$. Punasiirtymässä on kolme merkitsevää numeroa ja kuvasta luetut arvot ovat tarkkoja, joten vastauksessa on kolme merkitsevää numeroa.
7. **Järkevyys.** Punasiirtymä on alle $0{,}1$, joten $v=cz$ pätee likimain. Etäisyys on kuvan alueella, alle $300\,\text{Mpc}$.

**Esimerkkiarvonta** (kartoitus): Taivaan kartoituksessa löytyy galaksi, jonka punasiirtymä on $z=0,0335$. Kuvassa on yhdeksän galaksin etääntymisnopeus $v$ etäisyyden $d$ funktiona ja pisteisiin sovitettu suora. Valon nopeus on $c=2{,}998\cdot10^{5}\,\text{km/s}$. Käsittele kuvasta luettuja arvoja tarkkoina. **Vastaus: 139 Mpc**

### Virhepalautteet

- `et-ei-jaettu`: Laskit vain etääntymisnopeuden $cz$. Etäisyys saadaan, kun nopeus jaetaan Hubblen vakiolla: $d=v/H_0$.
- `et-valonnopeus`: Käytit nopeutena valon nopeutta. Galaksin etääntymisnopeus on $v=cz$.
