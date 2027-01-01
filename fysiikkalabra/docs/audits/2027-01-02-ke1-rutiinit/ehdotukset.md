# KE1-rutiinitehtävät: pohjaehdotukset (työjono 125.3)

Luvut on laskenut `laske.py` (`python3 -I laske.py`). Suomenkieliset tekstit ovat **luonnoksia**: opettaja ei ole hyväksynyt niitä.
Seitsemän ratkaisuvaihetta on lyhennetty runkona; varsinainen pohja kirjoittaa ne kokonaisin lausein, kunkin kontekstin kohdalla omalla moolimassakaavalla.
`$$…$$`-lohkot näytetään sivulla omina kaavoinaan. Kun sama aine on kahdessa pohjassa, sama moolimassakaava käytetään molemmissa.

## 1. Ytimen hiukkaset (`ke1-r-ydin`)

**Tavoite.** Opiskelija lukee atomin merkinnästä järjestysluvun ja massaluvun ja laskee niistä ytimen hiukkaset (luku *Atomin rakenne ja elektronikuorimalli*).

**Tehtävä.**

- Variantti A: *Atomin merkintä on $\ce{^{A}_{Z}X}$.* Kysymys: *Kuinka monta neutronia atomin ytimessä on?*
- Variantti B: *Atomin ytimessä on $Z$ protonia ja $N$ neutronia.* Kysymys: *Mikä on atomin massaluku?*

**Muuttujat ja arvot.**

Todelliset isotoopit (vakiot $Z$ ja $A$ kontekstikohtaisesti): $\ce{^{7}_{3}Li}$, $\ce{^{19}_{9}F}$, $\ce{^{25}_{12}Mg}$, $\ce{^{31}_{15}P}$, $\ce{^{37}_{17}Cl}$, $\ce{^{40}_{18}Ar}$, $\ce{^{41}_{19}K}$, $\ce{^{44}_{20}Ca}$, $\ce{^{56}_{26}Fe}$, $\ce{^{63}_{29}Cu}$, $\ce{^{65}_{29}Cu}$, $\ce{^{79}_{35}Br}$, $\ce{^{127}_{53}I}$, $\ce{^{197}_{79}Au}$, $\ce{^{238}_{92}U}$. Vastaukset ovat kokonaislukuja: A 4–146, B 7–238.

**Vastaus.** Kokonaisluku, ei yksikköä, vain tarkka arvo kelpaa.

**Vihje.** Alaindeksi on järjestysluku eli protonien lukumäärä. Yläindeksi on massaluku eli protonien ja neutronien yhteismäärä.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $Z$ ja $A$ (tai $Z$ ja $N$). Kysytty: $N$ (B: $A$).
- **Periaate.** Järjestysluku $Z$ on protonien lukumäärä. Massaluku $A$ on protonien ja neutronien yhteismäärä.
- **Kaava.** $N = A - Z$ (B: $A = Z + N$).
- **Muunnokset.** Ei muunnoksia.
- **Sijoitus.** Luvut kaavaan.
- **Vastaus.** Lukumäärät ovat tarkkoja.
- **Järkevyys.** Massaluku on vähintään yhtä suuri kuin järjestysluku.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| A: massaluku vastattu | $A$ | Vastasit massaluvun. Siinä ovat mukana myös protonit. Vähennä massaluvusta järjestysluku. |
| A: järjestysluku vastattu | $Z$ | Vastasit protonien lukumäärän. Neutronit saat vähentämällä järjestysluvun massaluvusta. |
| B: erotus | $|N - Z|$ | Massaluku on protonien ja neutronien summa, ei erotus. |

**Esimerkki 1.**

Atomin merkintä on $\ce{^{25}_{12}Mg}$ (magnesium). Kuinka monta neutronia atomin ytimessä on?

Annettu: $Z = 12$, $A = 25$. Kysytty: neutronien lukumäärä $N$.

$N = A - Z = 25 - 12 = 13$. Vastaus: ytimessä on $13$ neutronia.


**Esimerkki 2.**

Atomin merkintä on $\ce{^{56}_{26}Fe}$ (rauta). Kuinka monta neutronia atomin ytimessä on?

Annettu: $Z = 26$, $A = 56$. Kysytty: neutronien lukumäärä $N$.

$N = A - Z = 56 - 26 = 30$. Vastaus: ytimessä on $30$ neutronia.


**Esimerkki 3.**

Erään klooriatomin ytimessä on $17$ protonia ja $20$ neutronia. Mikä on atomin massaluku?

$A = Z + N = 17 + 20 = 37$. Vastaus: massaluku on $37$.

*Huomio:* Isotooppi, jolla neutronit = protonit, on jätetty pois, jotta virhearvo erottuu vastauksesta. Nykyisissä tehtävissä käytettyjä Al-27, O-16 ja C-12/14 ei toisteta.

## 2. Elektronien jakautuminen kuorille (`ke1-r-elektronit`)

**Tavoite.** Opiskelija jakaa neutraalin atomin elektronit kuorille (Z = 3–20) ja lukee siitä ulkoelektronit ja jakson.

**Tehtävä.**

*Alkuaineen järjestysluku on $Z$.* (Nimi annetaan.)
- Variantti A: *Kuinka monta ulkoelektronia neutraalilla atomilla on?*
- Variantti B: *Kuinka monella elektronikuorella neutraalilla atomilla on elektroneja?*

**Muuttujat ja arvot.**

$Z$ = 3–20 (vakiot $Z$, nimi ja kuorijako kontekstikohtaisesti). Vety ja helium pois. Vastaus A 1–8, B 2–4.

**Vastaus.** Kokonaisluku, ei yksikköä, vain tarkka arvo kelpaa.

**Vihje.** K-kuorelle mahtuu 2 ja L-kuorelle 8 elektronia. Kaliumilla ja kalsiumilla M-kuorelle jää 8 elektronia, ja loput menevät N-kuorelle.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $Z$. Kysytty: ulkoelektronit (kuorien lukumäärä).
- **Periaate.** Neutraalissa atomissa on $Z$ elektronia. Ne asettuvat kuorille, joilla niiden energia on pienin.
- **Kaava.** Kuoret täyttyvät järjestyksessä K (enintään 2), L (enintään 8). M-kuorelle tulee 8, ja kun $Z$ on 19 tai 20, loput menevät N-kuorelle.
- **Muunnokset.** Ei muunnoksia.
- **Sijoitus.** Kuorijako kirjoitetaan näkyviin, esimerkiksi $2, 8, 7$.
- **Vastaus.** Uloimman kuoren elektronit (tai kuorien lukumäärä).
- **Järkevyys.** Kuorien elektronien summa on $Z$.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| A: koko elektronimäärä | $Z$ | Vastasit kaikkien elektronien lukumäärän. Ulkoelektroneja ovat vain uloimman kuoren elektronit. |
| A: kuorien lukumäärä | kuorien määrä | Tämä on kuorien lukumäärä. Laske, montako elektronia uloimmalla kuorella on. |
| B: ulkoelektronit | uloimman kuoren elektronit | Tämä on uloimman kuoren elektronien lukumäärä. Nyt kysyttiin kuorien lukumäärää. |

**Esimerkki 1.**

Fosforin järjestysluku on $15$. Kuinka monta ulkoelektronia neutraalilla fosforiatomilla on?

Neutraalissa atomissa on $15$ elektronia. Kuoret täyttyvät: K $2$, L $8$, M $5$. Ulkoelektroneja on uloimmalla kuorella: $5$.


**Esimerkki 2.**

Kaliumin järjestysluku on $19$. Kuinka monta ulkoelektronia neutraalilla kaliumatomilla on?

Neutraalissa atomissa on $19$ elektronia. Kuoret täyttyvät: K $2$, L $8$, M $8$, N $1$. Ulkoelektroneja on uloimmalla kuorella: $1$.


**Esimerkki 3.**

Alumiinin järjestysluku on $13$. Kuinka monella elektronikuorella neutraalilla alumiiniatomilla on elektroneja?

Elektronit jakautuvat kuorille: K $2$, L $8$, M $3$. Kuoria, joilla on elektroneja, on $3$, joten alkuaine on jaksossa $3$.

*Huomio:* Palaute virheelle näytetään vain, kun väärä arvo eroaa vastauksesta (esim. litiumilla kuorien määrä 2 ja ulkoelektronit 1). Kun arvot ovat samat, virhe jää pois (yhteinen muutos, README kohta 2).

## 3. Ionin elektronien lukumäärä (`ke1-r-ionin-elektronit`)

**Tavoite.** Opiskelija laskee ionin elektronien lukumäärän järjestysluvusta ja varauksesta.

**Tehtävä.**

*Alkuaineen järjestysluku on $Z$. Atomi muodostaa ionin X.* Kysymys: *Kuinka monta elektronia ionissa on?*

**Muuttujat ja arvot.**

Li, O, F, Na, Mg, Al, Cl, K (ionit $\ce{Li+}$, $\ce{O^2-}$, $\ce{F-}$, $\ce{Na+}$, $\ce{Mg^2+}$, $\ce{Al^3+}$, $\ce{Cl-}$, $\ce{K+}$); vastaukset 2–18.

**Vastaus.** Kokonaisluku, ei yksikköä, vain tarkka arvo kelpaa.

**Vihje.** Positiivinen ioni on luovuttanut elektroneja, negatiivinen on vastaanottanut niitä. Protonien määrä ei muutu.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $Z$ ja ionin varaus $q$. Kysytty: elektronien lukumäärä $N_\text{e}$.
- **Periaate.** Ioni syntyy, kun atomi luovuttaa tai vastaanottaa elektroneja. Neutraalissa atomissa on $Z$ elektronia.
- **Kaava.** $N_\text{e} = Z - q$, missä $q$ on varausluku merkkeineen.
- **Muunnokset.** Ei muunnoksia.
- **Sijoitus.** Luvut kaavaan.
- **Vastaus.** Lukumäärä on tarkka.
- **Järkevyys.** Positiivisessa ionissa on vähemmän elektroneja kuin protoneja, negatiivisessa enemmän.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| Varaus väärään suuntaan | $Z + q$ | Muutit elektronien määrää väärään suuntaan. Positiivinen ioni on luovuttanut elektroneja, negatiivinen on vastaanottanut niitä. |
| Atomin elektronit | $Z$ | Tämä on neutraalin atomin elektronien määrä. Ionissa niitä on varauksen verran vähemmän tai enemmän. |

**Esimerkki 1.**

Magnesiumin järjestysluku on $12$. Magnesiumatomi muodostaa ionin $\ce{Mg^{2+}}$. Kuinka monta elektronia ionissa on?

Ionin varaus on $q = +2$, joten atomi on luovuttanut $2$ elektronia. $N_\text{e} = Z - q = 12 - (+2) = 10$.


**Esimerkki 2.**

Kloorin järjestysluku on $17$. Klooriatomi muodostaa ionin $\ce{Cl^{-}}$. Kuinka monta elektronia ionissa on?

Ionin varaus on $q = -1$, joten atomi on vastaanottanut $1$ elektronin. $N_\text{e} = Z - q = 17 - (-1) = 18$.

## 4. Tyypillisen ionin varaus (`ke1-r-ionin-varaus`)

**Tavoite.** Opiskelija päättelee pääryhmän alkuaineen tyypillisen ionin ryhmän numerosta.

**Tehtävä.**

*X kuuluu ryhmään $r$.* Kysymys: *Minkä ionin X-atomi tyypillisesti muodostaa?* Monivalinta: $\ce{X+}$, $\ce{X^2+}$, $\ce{X^3+}$, $\ce{X^-}$, $\ce{X^2-}$.

**Muuttujat ja arvot.**

Ryhmät 1, 2, 13, 16 ja 17: Li, Na, K, Mg, Al, O, F, Cl (ei rikkiä eikä kalsiumia, koska ne ovat luvun tehtävässä tai esimerkissä).

**Vastaus.** Monivalinta, yksi oikea.

**Vihje.** Katso ryhmän numerosta ulkoelektronit ja vertaa lähimpään jalokaasuun.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: alkuaineen ryhmä. Kysytty: ioni.
- **Periaate.** Pääryhmän atomi luovuttaa tai vastaanottaa elektroneja niin, että se saa lähimmän jalokaasun elektronirakenteen.
- **Kaava.** Ryhmän numerosta saadaan ulkoelektronit: ryhmissä 1 ja 2 sama luku, ryhmissä 13–17 luku miinus 10.
- **Muunnokset.** Ei muunnoksia.
- **Sijoitus.** Ulkoelektronit ja lähin jalokaasu.
- **Vastaus.** Ioni.
- **Järkevyys.** Metalli muodostaa positiivisen ionin, epämetalli negatiivisen.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| Väärä merkki | vastamerkkinen vaihtoehto | Tarkista, luovuttaako vai vastaanottaako atomi elektroneja, kun se saa lähimmän jalokaasun rakenteen. |
| Väärä suuruus | muu vaihtoehto | Laske, montako elektronia atomin pitää luovuttaa tai vastaanottaa, jotta se saa lähimmän jalokaasun rakenteen. |

**Esimerkki 1.**

Fluori kuuluu ryhmään $17$. Minkä ionin fluoriatomi tyypillisesti muodostaa?

Fluoriatomilla on $7$ ulkoelektronia. Kun se vastaanottaa yhden elektronin, se saa neonin elektronirakenteen. Vastaus: $\ce{F^-}$.


**Esimerkki 2.**

Litium kuuluu ryhmään $1$. Minkä ionin litiumatomi tyypillisesti muodostaa?

Litiumatomilla on $1$ ulkoelektroni. Kun se luovuttaa sen, se saa heliumin elektronirakenteen. Vastaus: $\ce{Li+}$.

*Huomio:* Negatiivista vastausta generaattori ei hyväksy, siksi varaus kysytään monivalintana.

## 5. Yhdisteen moolimassa (`ke1-r-moolimassa`)

**Tavoite.** Opiskelija laskee yhdisteen moolimassan kaavasta, myös sulkujen ja alaindeksien kanssa.

**Tehtävä.**

*Aineen kemiallinen kaava on X (nimi).* Kysymys: *Mikä on aineen moolimassa? Ilmoita vastaus yksikössä $\text{g/mol}$.*
- Variantti A: kaavassa ei ole sulkuja. Variantti B: kaavassa on sulut.

**Muuttujat ja arvot.**

A: $\ce{H2O}$, $\ce{NH3}$, $\ce{CH4}$, $\ce{C2H5OH}$, $\ce{C6H8O6}$, $\ce{NaHCO3}$, $\ce{KNO3}$, $\ce{MgCl2}$, $\ce{Na2SO4}$, $\ce{C8H10N4O2}$. B: $\ce{Ca(NO3)2}$, $\ce{Mg(NO3)2}$, $\ce{Al(NO3)3}$, $\ce{Fe2(SO4)3}$.

Atomimassat (g/mol): H 1,008, C 12,01, N 14,01, O 16,00, Na 22,99, Mg 24,31, Al 26,98, S 32,06, Cl 35,45, K 39,10, Ca 40,08, Fe 55,85, Cu 63,55. N, Mg ja K varmistetaan taulukkokirjasta ennen julkaisua (AVOIN).

**Vastaus.** Moolimassa g/mol, pyöristämätön summa. Toleranssi $0{,}5\,\%$ (sama kuin luvun tehtävässä ke1-7-L1-01), ks. README, avoin kysymys 2.

**Vihje.** Laske ensin, montako atomia kutakin alkuainetta kaavassa on. Sulkujen jälkeinen alaindeksi koskee kaikkia sulkujen sisällä olevia atomeja.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: aineen kaava. Kysytty: $M$.
- **Periaate.** Moolimassa on kaavan atomien moolimassojen summa.
- **Kaava.** $M = \sum (\text{atomien lukumäärä}) \cdot M(\text{alkuaine})$ (näytetään aineen omana kaavana).
- **Muunnokset.** Ei muunnoksia.
- **Sijoitus.** Aineen moolimassan kaava kertoimineen, sijoitus yksiköineen ja tulos omana kaavanaan (ks. esimerkit).
- **Vastaus.** Moolimassaa ei pyöristetä.
- **Järkevyys.** Moolimassa on suurempi kuin yhdenkään yksittäisen alkuaineen moolimassa kaavassa.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| Alaindeksit unohtuivat | jokainen alkuaine kerran | Laskit jokaisen alkuaineen vain kerran. Alaindeksi kertoo, montako kyseistä atomia kaavassa on. |
| B: sulkujen kerroin vain ensimmäiseen | kerroin vain sulkujen ensimmäiseen atomiin | Sulkujen jälkeinen alaindeksi koskee kaikkia sulkujen sisällä olevia atomeja. |

**Esimerkki 1.**

Laske etanolin $\ce{C2H5OH}$ moolimassa. Ilmoita vastaus yksikössä $\text{g/mol}$.

$$\begin{aligned} M(\ce{C2H5OH}) &= 2 \cdot M(\ce{C}) + 6 \cdot M(\ce{H}) + M(\ce{O}) \\ &= 2 \cdot 12{,}01\,\text{g/mol} + 6 \cdot 1{,}008\,\text{g/mol} + 16{,}00\,\text{g/mol} \\ &= 46{,}068\,\text{g/mol} \end{aligned}$$

Vetyatomeja on $5 + 1 = 6$.


**Esimerkki 2.**

Laske kalsiumnitraatin $\ce{Ca(NO3)2}$ moolimassa. Ilmoita vastaus yksikössä $\text{g/mol}$.

$$\begin{aligned} M(\ce{Ca(NO3)2}) &= M(\ce{Ca}) + 2 \cdot M(\ce{N}) + 6 \cdot M(\ce{O}) \\ &= 40{,}08\,\text{g/mol} + 2 \cdot 14{,}01\,\text{g/mol} + 6 \cdot 16{,}00\,\text{g/mol} \\ &= 164{,}10\,\text{g/mol} \end{aligned}$$

Sulkujen sisällä on yksi $\ce{N}$ ja kolme $\ce{O}$, ja niitä on kahdesti.

## 6. Massa ja ainemäärä (`ke1-r-ainemaara`)

**Tavoite.** Opiskelija muuntaa massan ainemääräksi ja ainemäärän massaksi (luku *Ainemäärä ja moolimassa*).

**Tehtävä.**

- Variantti A: *Näytteessä on $m$ g ainetta X.* Kysymys: *Kuinka suuri on X:n ainemäärä? Ilmoita vastaus mooleina.* (X nimetään.)
- Variantti B: *Tarvitset $n$ mol ainetta X.* Kysymys: *Kuinka monta grammaa se on? Ilmoita vastaus grammoina.*

**Muuttujat ja arvot.**

X: $\ce{H2O}$, $\ce{CO2}$, $\ce{NaCl}$, $\ce{C6H12O6}$, $\ce{CaCO3}$, $\ce{NaOH}$. A: $m$ = 2,00–99,0 g (3 mn). B: $n$ = 0,100–2,50 mol (3 mn).

**Vastaus.** Yksikkö mol (A) tai g (B), 3 merkitsevää numeroa, toleranssi $\pm 2\,\%$.

**Vihje.** Variantti A ja B: moolimassa kertoo, montako grammaa yksi mooli ainetta painaa. Laske se ensin.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $m$ (B: $n$). Kysytty: $n$ (B: $m$).
- **Periaate.** Moolimassa kertoo yhden moolin massan.
- **Kaava.** $n = \dfrac{m}{M}$, josta $m = nM$.
- **Moolimassa.** Aineen moolimassan kaava omana kaavanaan.
- **Sijoitus.** Suureyhtälö, sitten luvut yksiköineen.
- **Vastaus.** 3 mn lähtöarvon mukaan.
- **Järkevyys.** Kun massa on moolimassaa pienempi, ainemäärä on alle $1\,\text{mol}$.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| A: kertolasku | $m \cdot M$ | Kerroit massan moolimassalla. Ainemäärä saadaan jakamalla massa moolimassalla. |
| A: käännetty jako | $M / m$ | Jaoit moolimassan massalla. Jaa massa moolimassalla. |
| B: jakolasku | $n / M$ | Jaoit ainemäärän moolimassalla. Massa saadaan kertomalla ainemäärä moolimassalla. |

**Esimerkki 1.**

Näytteessä on $11{,}5\,\text{g}$ hiilidioksidia $\ce{CO2}$. Kuinka suuri on sen ainemäärä? Ilmoita vastaus mooleina.

Annettu: $m(\ce{CO2}) = 11{,}5\,\text{g}$. Kysytty: $n(\ce{CO2})$.

$$\begin{aligned} M(\ce{CO2}) &= M(\ce{C}) + 2 \cdot M(\ce{O}) \\ &= 12{,}01\,\text{g/mol} + 2 \cdot 16{,}00\,\text{g/mol} \\ &= 44{,}01\,\text{g/mol} \end{aligned}$$

$n(\ce{CO2}) = \dfrac{m(\ce{CO2})}{M(\ce{CO2})} = \dfrac{11{,}5\,\text{g}}{44{,}01\,\text{g/mol}} \approx 0{,}261\,\text{mol}$


**Esimerkki 2.**

Näytteessä on $45{,}0\,\text{g}$ glukoosia $\ce{C6H12O6}$. Kuinka suuri on sen ainemäärä? Ilmoita vastaus mooleina.

Annettu: $m(\ce{C6H12O6}) = 45{,}0\,\text{g}$. Kysytty: $n(\ce{C6H12O6})$.

$$\begin{aligned} M(\ce{C6H12O6}) &= 6 \cdot M(\ce{C}) + 12 \cdot M(\ce{H}) + 6 \cdot M(\ce{O}) \\ &= 6 \cdot 12{,}01\,\text{g/mol} + 12 \cdot 1{,}008\,\text{g/mol} + 6 \cdot 16{,}00\,\text{g/mol} \\ &= 180{,}156\,\text{g/mol} \end{aligned}$$

$n(\ce{C6H12O6}) = \dfrac{m(\ce{C6H12O6})}{M(\ce{C6H12O6})} = \dfrac{45{,}0\,\text{g}}{180{,}156\,\text{g/mol}} \approx 0{,}250\,\text{mol}$


**Esimerkki 3.**

Tarvitset $0{,}350\,\text{mol}$ kalsiumkarbonaattia $\ce{CaCO3}$. Kuinka monta grammaa se on? Ilmoita vastaus grammoina.

$$\begin{aligned} M(\ce{CaCO3}) &= M(\ce{Ca}) + M(\ce{C}) + 3 \cdot M(\ce{O}) \\ &= 40{,}08\,\text{g/mol} + 12{,}01\,\text{g/mol} + 3 \cdot 16{,}00\,\text{g/mol} \\ &= 100{,}09\,\text{g/mol} \end{aligned}$$

$m(\ce{CaCO3}) = n(\ce{CaCO3}) \cdot M(\ce{CaCO3}) = 0{,}350\,\text{mol} \cdot 100{,}09\,\text{g/mol} \approx 35{,}0\,\text{g}$


**Esimerkki 4.**

Tarvitset $0{,}125\,\text{mol}$ natriumhydroksidia $\ce{NaOH}$. Kuinka monta grammaa se on? Ilmoita vastaus grammoina.

$$\begin{aligned} M(\ce{NaOH}) &= M(\ce{Na}) + M(\ce{O}) + M(\ce{H}) \\ &= 22{,}99\,\text{g/mol} + 16{,}00\,\text{g/mol} + 1{,}008\,\text{g/mol} \\ &= 39{,}998\,\text{g/mol} \end{aligned}$$

$m(\ce{NaOH}) = n(\ce{NaOH}) \cdot M(\ce{NaOH}) = 0{,}125\,\text{mol} \cdot 39{,}998\,\text{g/mol} \approx 5{,}00\,\text{g}$

## 7. Ainemäärä ja hiukkasten lukumäärä (`ke1-r-hiukkaset`)

**Tavoite.** Opiskelija muuntaa ainemäärän hiukkasten lukumääräksi ja hiukkasten lukumäärän ainemääräksi Avogadron vakiolla.

**Tehtävä.**

- Variantti A: *Näytteessä on ainetta X $n$ mol.* Kysymys: *Kuinka monta molekyyliä (atomia) siinä on?*
- Variantti B: *Näytteessä on $N$ molekyyliä (atomia) ainetta X.* Kysymys: *Kuinka suuri on ainemäärä? Ilmoita vastaus mooleina.*

**Muuttujat ja arvot.**

X: $\ce{H2O}$, $\ce{CO2}$, $\ce{NH3}$, $\ce{Fe}$, $\ce{Cu}$. A: $n$ = 0,100–9,50 mol. B: $N$ = $1{,}00\cdot10^{23}$ – $6{,}00\cdot10^{24}$. Ei $n = 1$.

**Vastaus.** A: lukumäärä, 3 mn, $\pm 2\,\%$ (kymmenpotenssimuoto; tarkistaja lukee myös muodon 2,71e23, joten tehtävässä voi sanoa: ”Voit kirjoittaa esimerkiksi 2,71e23.”). B: mol, 3 mn, $\pm 2\,\%$.

**Vihje.** Yhdessä moolissa on $6{,}022\cdot10^{23}$ hiukkasta.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $n$ (B: $N$). Kysytty: $N$ (B: $n$).
- **Periaate.** Ainemäärä kertoo, montako kertaa Avogadron vakion verran hiukkasia on.
- **Kaava.** $n = \dfrac{N}{N_\text{A}}$, josta $N = n N_\text{A}$.
- **Muunnokset.** Ei muunnoksia.
- **Sijoitus.** $N_\text{A} = 6{,}022\cdot10^{23}\,\text{1/mol}$.
- **Vastaus.** 3 mn.
- **Järkevyys.** Alle yhden moolin näytteessä on alle $6\cdot10^{23}$ hiukkasta.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| A: jako | $n / N_\text{A}$ | Jaoit ainemäärän Avogadron vakiolla. Hiukkasten lukumäärä saadaan kertomalla. |
| B: kertolasku | $N \cdot N_\text{A}$ | Kerroit lukumäärän Avogadron vakiolla. Ainemäärä saadaan jakamalla lukumäärä Avogadron vakiolla. |

**Esimerkki 1.**

Näytteessä on $0{,}450\,\text{mol}$ vettä $\ce{H2O}$. Kuinka monta molekyyliä siinä on?

$N(\ce{H2O}) = n(\ce{H2O}) \cdot N_\text{A} = 0{,}450\,\text{mol} \cdot 6{,}022\cdot 10^{23}\,\text{1/mol} \approx 2{,}71\cdot 10^{23}$


**Esimerkki 2.**

Näytteessä on $2{,}50\,\text{mol}$ rautaa $\ce{Fe}$. Kuinka monta atomia siinä on?

$N(\ce{Fe}) = n(\ce{Fe}) \cdot N_\text{A} = 2{,}50\,\text{mol} \cdot 6{,}022\cdot 10^{23}\,\text{1/mol} \approx 1{,}51\cdot 10^{24}$


**Esimerkki 3.**

Näytteessä on $3{,}50\cdot 10^{23}$ hiilidioksidimolekyyliä. Kuinka suuri on ainemäärä? Ilmoita vastaus mooleina.

$n(\ce{CO2}) = \dfrac{N(\ce{CO2})}{N_\text{A}} = \dfrac{3{,}50\cdot 10^{23}}{6{,}022\cdot 10^{23}\,\text{1/mol}} \approx 0{,}581\,\text{mol}$


**Esimerkki 4.**

Näytteessä on $1{,}80\cdot 10^{23}$ kupariatomia. Kuinka suuri on ainemäärä? Ilmoita vastaus mooleina.

$n(\ce{Cu}) = \dfrac{N(\ce{Cu})}{N_\text{A}} = \dfrac{1{,}80\cdot 10^{23}}{6{,}022\cdot 10^{23}\,\text{1/mol}} \approx 0{,}299\,\text{mol}$

## 8. Kidevesi (`ke1-r-kidevesi`)

**Tavoite.** Opiskelija lukee kaavasta kidevesimolekyylien määrän, ottaa kideveden mukaan moolimassaan ja laskee näytteen kideveden ainemäärän tai massan.

**Tehtävä.**

*Näytteessä on $m$ g kidevedellistä ainetta $\ce{X.xH2O}$.*
- Variantti A: *Kuinka monta moolia kidevettä näytteessä on?*
- Variantti B: *Kuinka monta grammaa kidevettä näytteessä on?*

**Muuttujat ja arvot.**

Aine: $\ce{Na2CO3.10H2O}$, $\ce{MgSO4.7H2O}$, $\ce{CaCl2.2H2O}$, $\ce{BaCl2.2H2O}$. $m$ = 2,00–40,0 g (3 mn). Ba:n atomimassa (137,3) varmistetaan taulukkokirjasta.

**Vastaus.** A: mol, B: g; 3 mn, $\pm 2\,\%$.

**Vihje.** Kidevesi kuuluu moolimassaan. Yhtä kaavayksikköä kohti on niin monta vesimolekyyliä kuin kaavassa on pisteen jälkeen.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $m$ ja kaava. Kysytty: $n(\ce{H2O})$ (B: $m(\ce{H2O})$).
- **Periaate.** Yhdessä moolissa ainetta $\ce{X.xH2O}$ on $x$ moolia vettä.
- **Kaava.** A: $n(\ce{H2O}) = x \cdot \dfrac{m}{M}$. B: $m(\ce{H2O}) = x \cdot \dfrac{m}{M} \cdot M(\ce{H2O})$, missä $M$ on kidevedellisen aineen moolimassa.
- **Moolimassat.** Suolan, veden ja kidevedellisen aineen moolimassat omina kaavoinaan.
- **Sijoitus.** Suureyhtälö, sitten luvut yksiköineen.
- **Vastaus.** 3 mn.
- **Järkevyys.** Kideveden massa on pienempi kuin näytteen massa.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| A: veden määrä unohtui | $m / M(\text{hydraatti})$ | Tämä on kidevedellisen aineen ainemäärä. Yhtä moolia kohti kidevedellistä ainetta on useampi mooli vettä. |
| A: koko massa vetenä | $m / M(\ce{H2O})$ | Laskit kuin koko näyte olisi vettä. Laske ensin aineen ainemäärä kidevedellisen aineen moolimassalla. |
| B: veden määrä unohtui | $m / M(\text{hydraatti}) \cdot M(\ce{H2O})$ | Yhtä kaavayksikköä kohti vesimolekyylejä on useampi. Kerro ainemäärä niiden lukumäärällä. |
| B: kidevesi pois moolimassasta | $x \cdot m / M(\text{suola}) \cdot M(\ce{H2O})$ | Kidevesi kuuluu aineen moolimassaan. |

**Esimerkki 1.**

Näytteessä on $7{,}50\,\text{g}$ kidevedellistä natriumkarbonaattia $\ce{Na2CO3.10H2O}$. Kuinka suuri on kideveden ainemäärä? Ilmoita vastaus mooleina.

$$\begin{aligned} M(\ce{Na2CO3}) &= 2 \cdot M(\ce{Na}) + M(\ce{C}) + 3 \cdot M(\ce{O}) \\ &= 2 \cdot 22{,}99\,\text{g/mol} + 12{,}01\,\text{g/mol} + 3 \cdot 16{,}00\,\text{g/mol} \\ &= 105{,}99\,\text{g/mol} \end{aligned}$$

$$\begin{aligned} M(\ce{H2O}) &= 2 \cdot M(\ce{H}) + M(\ce{O}) \\ &= 2 \cdot 1{,}008\,\text{g/mol} + 16{,}00\,\text{g/mol} \\ &= 18{,}016\,\text{g/mol} \end{aligned}$$

$$\begin{aligned} M(\ce{Na2CO3.10H2O}) &= M(\ce{Na2CO3}) + 10 \cdot M(\ce{H2O}) \\ &= 105{,}99\,\text{g/mol} + 10 \cdot 18{,}016\,\text{g/mol} \\ &= 286{,}150\,\text{g/mol} \end{aligned}$$

$n(\ce{Na2CO3.10H2O}) = \dfrac{m(\ce{Na2CO3.10H2O})}{M(\ce{Na2CO3.10H2O})} = \dfrac{7{,}50\,\text{g}}{286{,}150\,\text{g/mol}} \approx 0{,}02621\,\text{mol}$

$n(\ce{H2O}) = x \cdot n(\ce{Na2CO3.10H2O}) = 10 \cdot 0{,}02621\,\text{mol} \approx 0{,}262\,\text{mol}$


**Esimerkki 2.**

Näytteessä on $18{,}5\,\text{g}$ kidevedellistä magnesiumsulfaattia $\ce{MgSO4.7H2O}$. Kuinka suuri on kideveden massa? Ilmoita vastaus grammoina.

$$\begin{aligned} M(\ce{MgSO4}) &= M(\ce{Mg}) + M(\ce{S}) + 4 \cdot M(\ce{O}) \\ &= 24{,}31\,\text{g/mol} + 32{,}06\,\text{g/mol} + 4 \cdot 16{,}00\,\text{g/mol} \\ &= 120{,}37\,\text{g/mol} \end{aligned}$$

$$\begin{aligned} M(\ce{H2O}) &= 2 \cdot M(\ce{H}) + M(\ce{O}) \\ &= 2 \cdot 1{,}008\,\text{g/mol} + 16{,}00\,\text{g/mol} \\ &= 18{,}016\,\text{g/mol} \end{aligned}$$

$$\begin{aligned} M(\ce{MgSO4.7H2O}) &= M(\ce{MgSO4}) + 7 \cdot M(\ce{H2O}) \\ &= 120{,}37\,\text{g/mol} + 7 \cdot 18{,}016\,\text{g/mol} \\ &= 246{,}482\,\text{g/mol} \end{aligned}$$

$n(\ce{MgSO4.7H2O}) = \dfrac{m(\ce{MgSO4.7H2O})}{M(\ce{MgSO4.7H2O})} = \dfrac{18{,}5\,\text{g}}{246{,}482\,\text{g/mol}}$

$m(\ce{H2O}) = x \cdot n(\ce{MgSO4.7H2O}) \cdot M(\ce{H2O}) = 7 \cdot 0{,}07506\,\text{mol} \cdot 18{,}016\,\text{g/mol} \approx 9{,}47\,\text{g}$

## 9. Massaprosentti (`ke1-r-massaprosentti`)

**Tavoite.** Opiskelija laskee liuoksen massaprosentin ja liuenneen aineen massan (luku *Pitoisuus*).

**Tehtävä.**

- Variantti A: *Liuos valmistetaan liuottamalla $m_\text{a}$ grammaa ainetta (ruokasuola / sokeri / glukoosi) $m_\text{v}$ grammaan vettä.* Kysymys: *Mikä on liuoksen massaprosentti? Ilmoita vastaus prosentteina.*
- Variantti B: *Liuosta on $m$ g, ja aineen X massaprosentti on $p$ %.* Kysymys: *Kuinka monta grammaa ainetta liuoksessa on?*

**Muuttujat ja arvot.**

A: $m_\text{a}$ = 7,0–60 g (2 mn), $m_\text{v}$ = 105–450 g (3 mn), rajoite $0{,}06\,m_\text{v} \le m_\text{a} \le 0{,}25\,m_\text{v}$ (massaprosentti enintään 20, joten myös ruokasuola liukenee, ja virhearvo erottuu). B: $m$ = 120–880 g (3 mn), massaprosentti 1,5–20 % (2 mn).

**Vastaus.** A: %, B: g; 2 mn, $\pm 2\,\%$.

**Vihje.** A: liuoksen massa on liuenneen aineen ja veden massojen summa. B: massaprosentti on aineen osuus koko liuoksen massasta.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: A: $m(\text{aine})$ ja $m(\text{vesi})$; B: $m(\text{liuos})$ ja massaprosentti. Kysytty: A: massaprosentti; B: $m(\text{aine})$.
- **Periaate.** Massaprosentti kertoo, kuinka suuri osa liuoksen massasta on liuennutta ainetta.
- **Kaava.** massaprosentti = $\dfrac{m(\text{aine})}{m(\text{liuos})}\cdot100\,\%$.
- **Muunnokset.** $m(\text{liuos}) = m(\text{aine}) + m(\text{vesi})$.
- **Sijoitus.** Suureyhtälö, sitten luvut.
- **Vastaus.** 2 mn.
- **Järkevyys.** Massaprosentti on alle $100\,\%$.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| A: jakaja väärä | $m_\text{a}/m_\text{v}\cdot100\,\%$ | Jaoit veden massalla. Nimittäjässä on koko liuoksen massa, johon kuuluu myös liuennut aine. |
| B: prosentti ilman jakoa 100:lla | $p \cdot m$ | Prosenttiluku on jaettava sadalla. |
| B: käännetty jako | $m/p$ | Aineen massa on prosenttiosuus liuoksen massasta. Kerro, älä jaa. |

**Esimerkki 1.**

Liuos valmistetaan liuottamalla $14\,\text{g}$ ruokasuolaa $186\,\text{g}$:aan vettä. Mikä on liuoksen massaprosentti? Ilmoita vastaus prosentteina.

$\text{massaprosentti}(\ce{NaCl}) = \dfrac{m(\ce{NaCl})}{m(\text{liuos})} \cdot 100\,\% = \dfrac{14\,\text{g}}{14\,\text{g} + 186\,\text{g}} \cdot 100\,\% = 7{,}0\,\%$


**Esimerkki 2.**

Liuos valmistetaan liuottamalla $34\,\text{g}$ sokeria $166\,\text{g}$:aan vettä. Mikä on liuoksen massaprosentti? Ilmoita vastaus prosentteina.

$\text{massaprosentti}(\ce{C12H22O11}) = \dfrac{m(\ce{C12H22O11})}{m(\text{liuos})} \cdot 100\,\% = \dfrac{34\,\text{g}}{34\,\text{g} + 166\,\text{g}} \cdot 100\,\% = 17\,\%$


**Esimerkki 3.**

Liuosta on $450\,\text{g}$, ja ruokasuolan massaprosentti on $3{,}5\,\%$. Kuinka monta grammaa ruokasuolaa liuoksessa on?

$m(\ce{NaCl}) = \dfrac{\text{massaprosentti}(\ce{NaCl}) \cdot m(\text{liuos})}{100\,\%} = \dfrac{3{,}5\,\% \cdot 450\,\text{g}}{100\,\%} \approx 16\,\text{g}$


**Esimerkki 4.**

Liuosta on $250\,\text{g}$, ja glukoosin massaprosentti on $12\,\%$. Kuinka monta grammaa glukoosia liuoksessa on?

$m(\ce{C6H12O6}) = \dfrac{\text{massaprosentti}(\ce{C6H12O6}) \cdot m(\text{liuos})}{100\,\%} = \dfrac{12\,\% \cdot 250\,\text{g}}{100\,\%} = 30\,\text{g}$

*Huomio:* Tehtävien ke1-8-L1-01/02 luvut eivät esiinny esimerkeissä. Generaattorin arvot arvotaan; yksittäinen rivi voi osua luvun tehtävän lukuihin, mikä on hyväksyttävää.

## 10. Massaprosentti veden lisäämisen jälkeen (`ke1-r-laimennus`)

**Tavoite.** Opiskelija huomaa, että laimennettaessa liuenneen aineen massa pysyy samana, ja laskee uuden massaprosentin.

**Tehtävä.**

*Liuosta on $m_1$ g, ja aineen X massaprosentti on $p_1$ %. Liuokseen lisätään $m_\text{v}$ g vettä.* Kysymys: *Mikä on X:n massaprosentti lisäyksen jälkeen? Ilmoita vastaus prosentteina.*

**Muuttujat ja arvot.**

$m_1$ = 105–450 g (3 mn), massaprosentti 6,0–25 % (2 mn), $m_\text{v}$ = 105–400 g (3 mn).

**Vastaus.** %, 2 mn, $\pm 2\,\%$.

**Vihje.** Veden lisääminen ei muuta liuenneen aineen massaa. Laske se ensin.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $m_1$, massaprosentti$_1$ ja $m(\text{vesi})$. Kysytty: massaprosentti$_2$.
- **Periaate.** Laimennettaessa liuenneen aineen massa säilyy.
- **Kaava.** $m(\text{aine}) = \dfrac{\text{massaprosentti}_1 \cdot m_1}{100\,\%}$ ja $\text{massaprosentti}_2 = \dfrac{m(\text{aine})}{m_2}\cdot100\,\%$.
- **Muunnokset.** $m_2 = m_1 + m(\text{vesi})$.
- **Sijoitus.** Suureyhtälö, sitten luvut.
- **Vastaus.** 2 mn.
- **Järkevyys.** Laimennetun liuoksen massaprosentti on pienempi kuin alkuperäisen.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| Jaettu veden massalla | $p_1 m_1 / m_\text{v}$ | Nimittäjässä on uuden liuoksen massa, ei pelkän lisätyn veden massa. |
| Prosentti ennallaan | $p_1$ | Liuenneen aineen massa pysyy, mutta liuoksen massa kasvaa, joten massaprosentti pienenee. |

**Esimerkki 1.**

Ruokasuolaliuosta on $180\,\text{g}$, ja sen massaprosentti on $15\,\%$. Liuokseen lisätään $120\,\text{g}$ vettä. Mikä on liuoksen massaprosentti nyt? Ilmoita vastaus prosentteina.

Liuenneen suolan massa ei muutu: $m(\ce{NaCl}) = \dfrac{\text{massaprosentti}_1 \cdot m_1}{100\,\%} = \dfrac{15\,\% \cdot 180\,\text{g}}{100\,\%} = 27\,\text{g}$

Uuden liuoksen massa: $m_2 = m_1 + m(\text{vesi}) = 180\,\text{g} + 120\,\text{g} = 300\,\text{g}$

$\text{massaprosentti}_2 = \dfrac{m(\ce{NaCl})}{m_2}\cdot100\,\% = \dfrac{27\,\text{g}}{300\,\text{g}}\cdot100\,\% = 9{,}0\,\%$


**Esimerkki 2.**

Ruokasuolaliuosta on $300\,\text{g}$, ja sen massaprosentti on $8{,}0\,\%$. Liuokseen lisätään $200\,\text{g}$ vettä. Mikä on liuoksen massaprosentti nyt? Ilmoita vastaus prosentteina.

Liuenneen suolan massa ei muutu: $m(\ce{NaCl}) = \dfrac{\text{massaprosentti}_1 \cdot m_1}{100\,\%} = \dfrac{8{,}0\,\% \cdot 300\,\text{g}}{100\,\%} = 24{,}0\,\text{g}$

Uuden liuoksen massa: $m_2 = m_1 + m(\text{vesi}) = 300\,\text{g} + 200\,\text{g} = 500\,\text{g}$

$\text{massaprosentti}_2 = \dfrac{m(\ce{NaCl})}{m_2}\cdot100\,\% = \dfrac{24{,}0\,\text{g}}{500\,\text{g}}\cdot100\,\% = 4{,}8\,\%$

*Huomio:* Luvussa ke1-8 laimennuslaskua ei opeteta (ks. README, avoin kysymys).

## 11. Lisättävän veden massa (`ke1-r-laimennus-vesi`)

**Tavoite.** Soveltava: opiskelija laskee, paljonko vettä lisätään, jotta liuos laimenee haluttuun massaprosenttiin.

**Tehtävä.**

*Liuosta on $m_1$ g, ja aineen X massaprosentti on $p_1$ %. Liuos laimennetaan vedellä niin, että massaprosentiksi tulee $p_2$ %.* Kysymys: *Kuinka monta grammaa vettä lisätään?*

**Muuttujat ja arvot.**

$m_1$ = 105–300 g (3 mn), $p_1 \in \{12{,}0; 15{,}0; 18{,}0; 24{,}0\}$ %, $p_2 \in \{5{,}00; 6{,}00; 8{,}00\}$ %, siis aina $p_2 < p_1$.

**Vastaus.** g, 3 mn, $\pm 2\,\%$.

**Vihje.** Laske ensin, paljonko liuennutta ainetta on. Sama määrä on myös laimennetussa liuoksessa.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $m_1$, massaprosentti$_1$ ja massaprosentti$_2$. Kysytty: $m(\text{vesi})$.
- **Periaate.** Laimennettaessa liuenneen aineen massa säilyy.
- **Kaava.** $m_2 = \dfrac{m(\text{aine}) \cdot 100\,\%}{\text{massaprosentti}_2}$ ja $m(\text{vesi}) = m_2 - m_1$.
- **Muunnokset.** Ei muunnoksia.
- **Sijoitus.** Suureyhtälö, sitten luvut.
- **Vastaus.** 3 mn.
- **Järkevyys.** Mitä suurempi laimennus, sitä enemmän vettä lisätään.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| Koko uuden liuoksen massa | $m_2$ | Tämä on laimennetun liuoksen massa. Vähennä siitä alkuperäisen liuoksen massa. |
| Suhde väärin päin | $m_1 p_2 / p_1$ | Laimennetussa liuoksessa massaprosentti on pienempi, joten liuosta on enemmän kuin alussa. |

**Esimerkki 1.**

Glukoosiliuosta on $150\,\text{g}$, ja sen massaprosentti on $12{,}0\,\%$. Liuos laimennetaan vedellä niin, että massaprosentiksi tulee $8{,}00\,\%$. Kuinka monta grammaa vettä lisätään?

Liuenneen glukoosin massa ei muutu: $m(\ce{C6H12O6}) = \dfrac{\text{massaprosentti}_1 \cdot m_1}{100\,\%} = \dfrac{12{,}0\,\% \cdot 150\,\text{g}}{100\,\%} = 18{,}0\,\text{g}$

$m_2 = \dfrac{m(\ce{C6H12O6}) \cdot 100\,\%}{\text{massaprosentti}_2} = \dfrac{18{,}0\,\text{g} \cdot 100\,\%}{8{,}00\,\%} = 225\,\text{g}$

$m(\text{vesi}) = m_2 - m_1 = 225\,\text{g} - 150\,\text{g} = 75{,}0\,\text{g}$


**Esimerkki 2.**

Glukoosiliuosta on $200\,\text{g}$, ja sen massaprosentti on $18{,}0\,\%$. Liuos laimennetaan vedellä niin, että massaprosentiksi tulee $6{,}00\,\%$. Kuinka monta grammaa vettä lisätään?

Liuenneen glukoosin massa ei muutu: $m(\ce{C6H12O6}) = \dfrac{\text{massaprosentti}_1 \cdot m_1}{100\,\%} = \dfrac{18{,}0\,\% \cdot 200\,\text{g}}{100\,\%} = 36{,}0\,\text{g}$

$m_2 = \dfrac{m(\ce{C6H12O6}) \cdot 100\,\%}{\text{massaprosentti}_2} = \dfrac{36{,}0\,\text{g} \cdot 100\,\%}{6{,}00\,\%} = 600\,\text{g}$

$m(\text{vesi}) = m_2 - m_1 = 600\,\text{g} - 200\,\text{g} = 400\,\text{g}$

## 12. Konsentraatio (`ke1-r-konsentraatio`)

**Tavoite.** Opiskelija laskee konsentraation ainemäärästä tai massasta ja muuntaa millilitrat litroiksi.

**Tehtävä.**

- Variantti A: *Liuosta on $V$ ml, ja siinä on $n$ mol ainetta X.* Kysymys: *Mikä on X:n konsentraatio? Ilmoita vastaus yksikössä mol/l.* (X nimetään.)
- Variantti B: *Liuokseen on liuotettu $m$ g ainetta X, ja liuosta on $V$ l.* Sama kysymys.

**Muuttujat ja arvot.**

A: X = NaCl, glukoosi, NaOH, KNO$_3$; $n$ = 0,0100–0,200 mol (enintään 1,9 mol/l, joten kaikki aineet liukenevat), $V$ = 105–895 ml (3 mn). B: $m$ = 2,00–45,0 g, $V$ = 0,250–2,00 l (3 mn).

**Vastaus.** mol/l, 3 mn, $\pm 2\,\%$.

**Vihje.** Konsentraatio on ainemäärä liuoksen tilavuutta kohti. Tilavuuden pitää olla litroina.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $n$ (B: $m$) ja $V$. Kysytty: $c$.
- **Periaate.** Konsentraatio kertoo, montako moolia liuennutta ainetta on litrassa liuosta.
- **Kaava.** $c = \dfrac{n}{V}$, ja B:ssä $n = \dfrac{m}{M}$.
- **Muunnokset.** $1\,\textsf{l} = 1000\,\textsf{ml}$. B:ssä moolimassa omana kaavanaan.
- **Sijoitus.** Suureyhtälö, sitten luvut.
- **Vastaus.** Lähtöarvojen tarkkuus.
- **Järkevyys.** Jos liuosta on alle litra, konsentraation lukuarvo on suurempi kuin ainemäärän.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| A: millilitrat muuntamatta | $n/V_\text{ml}$ | Muunna millilitrat litroiksi ennen jakamista. |
| A: kertolasku | $n V$ | Kerroit ainemäärän tilavuudella. Konsentraatio saadaan jakamalla ainemäärä tilavuudella. |
| B: moolimassa unohtui | $m/V$ | Tämä on massa litraa kohti. Muunna massa ensin ainemääräksi. |

**Esimerkki 1.**

Liuoksessa on $0{,}120\,\text{mol}$ natriumkloridia $\ce{NaCl}$, ja liuosta on $300\,\textsf{ml}$. Mikä on natriumkloridin konsentraatio? Ilmoita vastaus yksikössä mol/l.

$V = 300\,\textsf{ml} = 0{,}300\,\textsf{l}$

$c(\ce{NaCl}) = \dfrac{n(\ce{NaCl})}{V} = \dfrac{0{,}120\,\text{mol}}{0{,}300\,\textsf{l}} = 0{,}400\,\text{mol/}\textsf{l}$


**Esimerkki 2.**

Liuoksessa on $0{,}0450\,\text{mol}$ glukoosia $\ce{C6H12O6}$, ja liuosta on $150\,\textsf{ml}$. Mikä on glukoosin konsentraatio? Ilmoita vastaus yksikössä mol/l.

$V = 150\,\textsf{ml} = 0{,}150\,\textsf{l}$

$c(\ce{C6H12O6}) = \dfrac{n(\ce{C6H12O6})}{V} = \dfrac{0{,}0450\,\text{mol}}{0{,}150\,\textsf{l}} = 0{,}300\,\text{mol/}\textsf{l}$


**Esimerkki 3.**

Liuokseen on liuotettu $8{,}00\,\text{g}$ natriumhydroksidia $\ce{NaOH}$, ja liuosta on $0{,}500\,\textsf{l}$. Mikä on natriumhydroksidin konsentraatio? Ilmoita vastaus yksikössä mol/l.

$$\begin{aligned} M(\ce{NaOH}) &= M(\ce{Na}) + M(\ce{O}) + M(\ce{H}) \\ &= 22{,}99\,\text{g/mol} + 16{,}00\,\text{g/mol} + 1{,}008\,\text{g/mol} \\ &= 39{,}998\,\text{g/mol} \end{aligned}$$

$c(\ce{NaOH}) = \dfrac{n(\ce{NaOH})}{V} = \dfrac{m(\ce{NaOH})}{M(\ce{NaOH}) \cdot V} = \dfrac{8{,}00\,\text{g}}{39{,}998\,\text{g/mol} \cdot 0{,}500\,\textsf{l}} \approx 0{,}400\,\text{mol/}\textsf{l}$


**Esimerkki 4.**

Liuokseen on liuotettu $12{,}5\,\text{g}$ kaliumnitraattia $\ce{KNO3}$, ja liuosta on $0{,}750\,\textsf{l}$. Mikä on kaliumnitraatin konsentraatio? Ilmoita vastaus yksikössä mol/l.

$$\begin{aligned} M(\ce{KNO3}) &= M(\ce{K}) + M(\ce{N}) + 3 \cdot M(\ce{O}) \\ &= 39{,}10\,\text{g/mol} + 14{,}01\,\text{g/mol} + 3 \cdot 16{,}00\,\text{g/mol} \\ &= 101{,}11\,\text{g/mol} \end{aligned}$$

$c(\ce{KNO3}) = \dfrac{n(\ce{KNO3})}{V} = \dfrac{m(\ce{KNO3})}{M(\ce{KNO3}) \cdot V} = \dfrac{12{,}5\,\text{g}}{101{,}11\,\text{g/mol} \cdot 0{,}750\,\textsf{l}} \approx 0{,}165\,\text{mol/}\textsf{l}$

*Huomio:* Tilavuudet valitaan niin, ettei tuloksesta tule harhauttavaa monitulkintaista lukua.

## 13. Liuokseen tarvittava massa (`ke1-r-punnitus`)

**Tavoite.** Opiskelija laskee, paljonko ainetta tarvitaan, kun tiedetään konsentraatio ja tilavuus.

**Tehtävä.**

*Liuosta valmistetaan $V$ ml, ja aineen X konsentraation pitää olla $c$ mol/l.* Kysymys: *Kuinka monta grammaa ainetta X tarvitaan?*

**Muuttujat ja arvot.**

X = NaCl, glukoosi, NaOH, KNO$_3$; $c$ = 0,100–1,50 mol/l, $V$ = 105–895 ml (3 mn).

**Vastaus.** g, 3 mn, $\pm 2\,\%$.

**Vihje.** Laske ensin ainemäärä kaavalla $n = cV$. Sen jälkeen käytä kaavaa $m = nM$.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $V$ ja $c$. Kysytty: $m$.
- **Periaate.** Konsentraatiosta ja tilavuudesta saadaan ainemäärä, ainemäärästä massa.
- **Kaava.** $m = cVM$.
- **Muunnokset.** Millilitrat litroiksi, moolimassa omana kaavanaan.
- **Sijoitus.** Suureyhtälö, sitten luvut.
- **Vastaus.** 3 mn.
- **Järkevyys.** Litraan liuosta tarvittaisiin $cM$ grammaa. Liuosta on alle litra, joten massan pitää olla tätä pienempi.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| Millilitrat muuntamatta | $c V_\text{ml} M$ | Muunna millilitrat litroiksi. |
| Moolimassa unohtui | $cV$ | Tämä on ainemäärä. Kerro se moolimassalla, niin saat massan. |

**Esimerkki 1.**

Liuosta valmistetaan $250\,\textsf{ml}$, ja natriumkloridin $\ce{NaCl}$ konsentraation pitää olla $0{,}150\,\text{mol/}\textsf{l}$. Kuinka monta grammaa ainetta tarvitaan? Ilmoita vastaus grammoina.

$$\begin{aligned} M(\ce{NaCl}) &= M(\ce{Na}) + M(\ce{Cl}) \\ &= 22{,}99\,\text{g/mol} + 35{,}45\,\text{g/mol} \\ &= 58{,}44\,\text{g/mol} \end{aligned}$$

$V = 0{,}250\,\textsf{l}$

$m(\ce{NaCl}) = n(\ce{NaCl}) \cdot M(\ce{NaCl}) = c(\ce{NaCl}) \cdot V \cdot M(\ce{NaCl}) = 0{,}150\,\text{mol/}\textsf{l} \cdot 0{,}250\,\textsf{l} \cdot 58{,}44\,\text{g/mol} \approx 2{,}19\,\text{g}$


**Esimerkki 2.**

Liuosta valmistetaan $500\,\textsf{ml}$, ja glukoosin $\ce{C6H12O6}$ konsentraation pitää olla $0{,}200\,\text{mol/}\textsf{l}$. Kuinka monta grammaa ainetta tarvitaan? Ilmoita vastaus grammoina.

$$\begin{aligned} M(\ce{C6H12O6}) &= 6 \cdot M(\ce{C}) + 12 \cdot M(\ce{H}) + 6 \cdot M(\ce{O}) \\ &= 6 \cdot 12{,}01\,\text{g/mol} + 12 \cdot 1{,}008\,\text{g/mol} + 6 \cdot 16{,}00\,\text{g/mol} \\ &= 180{,}156\,\text{g/mol} \end{aligned}$$

$V = 0{,}500\,\textsf{l}$

$m(\ce{C6H12O6}) = n(\ce{C6H12O6}) \cdot M(\ce{C6H12O6}) = c(\ce{C6H12O6}) \cdot V \cdot M(\ce{C6H12O6}) = 0{,}200\,\text{mol/}\textsf{l} \cdot 0{,}500\,\textsf{l} \cdot 180{,}156\,\text{g/mol} \approx 18{,}0\,\text{g}$

## 14. Rf-arvo (`ke1-r-rf`)

**Tavoite.** Opiskelija laskee paperikromatografian Rf-arvon ja aineen kulkeman matkan (luku *Erotusmenetelmät*, soveltava).

**Tehtävä.**

- Variantti A: *Paperikromatografiassa täplän keskikohta on kulkenut lähtöviivalta $s_\text{a}$ cm ja liuotinrintama $s_\text{l}$ cm.* Kysymys: *Mikä on täplän $R_\text{f}$-arvo?*
- Variantti B: *Aineen $R_\text{f}$-arvo on $R$, ja liuotin on kulkenut $s_\text{l}$ cm.* Kysymys: *Kuinka kauas aine on kulkenut? Ilmoita vastaus senttimetreinä.*

**Muuttujat ja arvot.**

A: $s_\text{a}$ = 1,0–9,0 cm, $s_\text{l}$ = 5,5–12 cm (2 mn), rajoite $0{,}1\,s_\text{l} \le s_\text{a} \le 0{,}9\,s_\text{l}$. B: $R$ = 0,15–0,90, $s_\text{l}$ = 5,5–12 cm.

**Vastaus.** A: ei yksikköä, 2 mn; B: cm, 2 mn; $\pm 2\,\%$. $R_\text{f}$ on aina välillä 0–1.

**Vihje.** Molemmat matkat mitataan lähtöviivalta.

**Malliratkaisu (symbolit).**

- **Annettu ja kysytty.** Annettu: $s_\text{aine}$ (B: $R_\text{f}$) ja $s_\text{liuotin}$. Kysytty: $R_\text{f}$ (B: $s_\text{aine}$).
- **Periaate.** $R_\text{f}$ kertoo, kuinka suuren osan liuottimen matkasta aine on kulkenut.
- **Kaava.** $R_\text{f} = \dfrac{s_\text{aine}}{s_\text{liuotin}}$.
- **Muunnokset.** Ei muunnoksia, kun molemmat matkat ovat senttimetreinä.
- **Sijoitus.** Suureyhtälö, sitten luvut.
- **Vastaus.** 2 mn.
- **Järkevyys.** $R_\text{f}$ on alle 1.

**Virhearvot ja palautteet.**

| Virhe | Väärä arvo | Palaute |
|---|---|---|
| A: käännetty jako | $s_\text{l}/s_\text{a}$ | Jaoit liuottimen matkan aineen matkalla. $R_\text{f}$ on aineen matka jaettuna liuottimen matkalla, ja se on alle 1. |
| A: erotus | $s_\text{l}-s_\text{a}$ | $R_\text{f}$ on matkojen suhde, ei erotus. |
| B: jako | $s_\text{l}/R$ | Aineen matka on osa liuottimen matkaa. Kerro $R_\text{f}$-arvolla. |

**Esimerkki 1.**

Täplän keskikohta on kulkenut lähtöviivalta $3{,}5\,\text{cm}$ ja liuotinrintama $8{,}0\,\text{cm}$. Mikä on täplän $R_\text{f}$-arvo? Ilmoita vastaus lukuna ilman yksikköä.

$R_\text{f} = \dfrac{s_\text{aine}}{s_\text{liuotin}} = \dfrac{3{,}5\,\text{cm}}{8{,}0\,\text{cm}} \approx 0{,}44$


**Esimerkki 2.**

Täplän keskikohta on kulkenut lähtöviivalta $6{,}2\,\text{cm}$ ja liuotinrintama $9{,}5\,\text{cm}$. Mikä on täplän $R_\text{f}$-arvo? Ilmoita vastaus lukuna ilman yksikköä.

$R_\text{f} = \dfrac{s_\text{aine}}{s_\text{liuotin}} = \dfrac{6{,}2\,\text{cm}}{9{,}5\,\text{cm}} \approx 0{,}65$


**Esimerkki 3.**

Aineen $R_\text{f}$-arvo on $0{,}65$, ja liuotin on kulkenut $7{,}2\,\text{cm}$. Kuinka kauas lähtöviivalta aine on kulkenut? Ilmoita vastaus senttimetreinä.

$s_\text{aine} = R_\text{f} \cdot s_\text{liuotin} = 0{,}65 \cdot 7{,}2\,\text{cm} \approx 4{,}7\,\text{cm}$

*Huomio:* Nykyisen tehtävän ke1-6-L2-01 vastaus on 0,375; se ei toistu esimerkeissä.


## Arvoalueiden tarkistus

Kaikki arvoyhdistelmät käyty läpi (`laske.py`; karkea hila, ei generaattorin koko hila). Viimeinen sarake on niiden yhdistelmien määrä, joissa jokin virhearvo on 5 %:n sisällä oikeasta vastauksesta; generaattori pudottaa tällaiset rivit tai virheen.

| Variantti | Yhdistelmiä | Pienin vastaus | Suurin vastaus | Virhe liian lähellä |
|---|---|---|---|---|
| 5A M | 10 | 16.04 | 194.2 | 0 |
| 5B M (sulut) | 4 | 148.3 | 399.9 | 0 |
| 6A n = m/M | 834 | 0.0111 | 5.473 | 13 |
| 6B m = nM | 852 | 1.802 | 449.8 | 18 |
| 7A N = n·N_A | 255 | 6.022e+22 | 5.72e+24 | 2 |
| 7B n = N/N_A | 144 | 0.1661 | 9.902 | 1 |
| 8A n(H2O) | 436 | 0.01638 | 1.391 | 0 |
| 8B m(H2O) | 436 | 0.2951 | 25.06 | 0 |
| 9A w | 750 | 5.699 | 19.88 | 0 |
| 9B m | 1215 | 1.8 | 171 | 45 |
| 10 uusi p | 7290 | 1.263 | 19.56 | 0 |
| 11 lisätty vesi | 336 | 52.5 | 1117 | 0 |
| 12A c (ml) | 6640 | 0.01117 | 1.891 | 0 |
| 12B c (g) | 15552 | 0.005551 | 4.48 | 0 |
| 13 m = cVM | 13120 | 0.42 | 241.9 | 0 |
| 14A Rf | 465 | 0.1 | 0.9 | 3 |
| 14B s | 364 | 0.825 | 10.8 | 26 |
