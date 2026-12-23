# FY9, osa 1: loppuluvun korjaukset opettajalle

Raportti: `FY9-1.md` (PR #1975). Haara `claude/loppuluku-fy9-1-korjaukset`. Mikään vastausavain ei muutu.
Suomen tekstit odottavat opettajan hyväksyntää. En ja fi-easy sanovat saman; ne näkyvät PR:n muutoksissa.

## Virheet

### 1. Voimat, s4 b: auto peilijäällä. d-kohta antaa autolle jäällä kiihtyvyyden, joten se pääsee liikkeelle. (V1)

`units/fy9-voimat/sovella/solutions.md:320`

- **NYT:** Siksi auto ei pääse liikkeelle peilijäällä, vaikka moottori kävisi täysillä: pyörät vain sutivat, koska kitka ei riitä.
- **UUSI:** Siksi auto kiihtyy peilijäällä vain hitaasti, vaikka moottori kävisi täysillä: tien renkaisiin kohdistama suurin mahdollinen kitkavoima on pieni, ja jos moottori pyörittää pyöriä liian voimakkaasti, ne sutivat.

### 2. Kokeellisuus, s9 a: kytkentäkaavion ruudunlukijateksti (kuva ei muutu). Ampeerimittari on pariston ja volttimittarin liitoskohdan välissä. (K1)

`units/fy9-kokeellisuus/sovella/solutions.md:598`

- **NYT:** Ampeerimittari on siis pariston ja muuttuvan vastuksen välissä sarjassa, eikä se ole volttimittarin ja pariston välissä.
- **UUSI:** Ampeerimittari on siis sarjassa pariston ja volttimittarin liitoskohdan välissä.

### 3. Mittaaminen, s1 a: nopeuden tarkkuus. Epävarmuus on $0{,}12\,\text{m/s}$, joten jo kymmenesosat ovat epävarmoja. (M1)

`units/fy9-mittaaminen/sovella/solutions.md:10`

- **NYT:** Kolme merkitsevää numeroa: kellojen lukemat poikkeavat toisistaan kymmenesosasekunteja eli noin prosentin, joten nopeudessakin vasta sadasosat metriä sekunnissa ovat epävarmoja. (b-kohdan epävarmuus $0{,}12\,\text{m/s}$ vahvistaa tämän.)
- **UUSI:** Kolme merkitsevää numeroa: kellojen lukemat poikkeavat keskiarvosta enintään $0{,}19\,\text{s}$ eli noin $1{,}4\,\%$, joten nopeuden epävarmuus on noin $0{,}1\,\text{m/s}$. Epävarmuus näkyy siis jo kymmenesosissa. Sadasosat pidetään mukana, koska epävarmuus $0{,}12\,\text{m/s}$ (b-kohta) ilmoitetaan sadasosina; neljättä numeroa ei kannata ilmoittaa.

### 4. Energia, pankin p-13 ja p-23: kertauslinkki. Kilowattitunti opetetaan luvussa *Teho* (fy2-3), ei luvussa fy2-2. (E1)

`FY9/pankki/fy9-energia.json:434`

- **NYT:** "fy2-2"
- **UUSI:** "fy2-3"

### 5. Energia, pankin p-22: palaute. Luku $0{,}03$ syntyy, kun vain aika jää muuntamatta. (E2)

`FY9/pankki/fy9-energia.json:762`

- **NYT:** Tässä aikaa $15$ ei ole muutettu sekunneiksi ja tehoa watteiksi.
- **UUSI:** Tässä aikaa $15\,\text{min}$ ei ole muutettu sekunneiksi.

### 6. Liike, pankin p-26: kertauslinkki. $s = \tfrac{1}{2}gt^2$ opetetaan luvussa fy4-2, ei luvussa fy1-6. (L1)

`FY9/pankki/fy9-liike.json:887`

- **NYT:** "fy1-6"
- **UUSI:** "fy4-2"

### 7. Liike, pankin p-8: virhearvon etumerkki. $4 : (-8) = -0{,}5$; palaute ei tullut näkyviin. (L2)

`FY9/pankki/fy9-liike.json:271`

- **NYT:** "value": 0.5,
- **UUSI:** "value": -0.5,

## Epäselvät

### 8. Voimat, pankin p-5: kuva vaihtuu valmiiseen kuvaan, jossa ei lue kysyttyä massaa (kärryt A ja B). (V2)

`FY9/pankki/fy9-voimat.json:151`

- **NYT:** "figure": "fy4-4/kuvaaja",
- **UUSI:** "figure": "fy4-4/kuvaaja-ab",

### 9. Mittaaminen, s5 a: pisteitä saa viidestä puutteesta, joten tehtävä pyytää viittä. (M4)

`units/fy9-mittaaminen/sovella/tasks.json:645`

- **NYT:** Nimeä ainakin neljä puutetta
- **UUSI:** Nimeä viisi puutetta

### 10. Mittaaminen, s10 c: pisteytys. Rivi $t = 2\,\text{s}$ kuuluu jarrutuksen suoralle, ja a-kohta käyttää sitä. (M5)

`units/fy9-mittaaminen/sovella/tasks.json:1482`

- **NYT:** Rivit $t = 0\ldots 2\,\text{s}$ ovat reaktioaikaa, vakionopeutta, ja rivit $t = 7$ ja $8\,\text{s}$ pysähtyneen auton nopeus $0$: kumpikaan ei kuulu jarrutuksen suoralle, joka on välillä $2\ldots 7\,\text{s}$.
- **UUSI:** Välillä $0\ldots 2\,\text{s}$ nopeus on vakio (reaktioaika), ja hetkestä $7\,\text{s}$ alkaen auto on pysähtynyt. Jarrutuksen suora on vain välillä $2\ldots 7\,\text{s}$: rivi $t = 2\,\text{s}$ on sen alkupiste, mutta rivit $t = 0$, $1$ ja $8\,\text{s}$ eivät kuulu sille.

`units/fy9-mittaaminen/sovella/solutions.md:1004`, samaan kohtaan mallivastaukseen lisätään virke

- **NYT:** joten jarrutus ei ole vielä alkanut.
- **UUSI:** joten jarrutus ei ole vielä alkanut. Rivi $t = 2\,\text{s}$ on samalla jarrutuksen suoran alkupiste.

### 11. Kokeellisuus, s9 b ja s10 a: kulmakerroin luetaan sovitetulta suoralta, kuten yksikkö opettaa (ratkaisu ja vihjeet). (K2)

`units/fy9-kokeellisuus/sovella/solutions.md:624`

- **NYT:** Kulmakerroin luetaan kahdesta kaukana toisistaan olevasta rivistä
- **UUSI:** Pisteisiin sovitetaan suora. Se kulkee tässä ensimmäisen ja viimeisen pisteen kautta, joten kulmakerroin luetaan niistä

`units/fy9-kokeellisuus/sovella/solutions.md:686`

- **NYT:** Kulmakerroin lasketaan kahdesta kaukana toisistaan olevasta rivistä
- **UUSI:** Pisteisiin sovitetaan suora. Sen kulmakerroin on tässä lähes sama kuin ensimmäisen ja viimeisen rivin välillä, joten se lasketaan niistä

`units/fy9-kokeellisuus/sovella/tasks.json:1263`

- **NYT:** Laske $\dfrac{\Delta U}{\Delta I}$ kahden kaukana toisistaan olevan rivin avulla.
- **UUSI:** Sovita pisteisiin suora ja laske $\dfrac{\Delta U}{\Delta I}$ kahdesta kaukana toisistaan olevasta suoran pisteestä.

`units/fy9-kokeellisuus/sovella/tasks.json:1411`

- **NYT:** $n = \dfrac{\Delta(\sin\alpha_1)}{\Delta(\sin\alpha_2)}$ kahden kaukana toisistaan olevan rivin avulla.
- **UUSI:** $n = \dfrac{\Delta(\sin\alpha_1)}{\Delta(\sin\alpha_2)}$ on pisteisiin sovitetun suoran kulmakerroin. Laske se kahdesta kaukana toisistaan olevasta suoran pisteestä.

`units/fy9-kokeellisuus/sovella/tasks.json:1412`, s10 a:n kolmas vihje

- **NYT:** Laske sinit rivien
- **UUSI:** Ensimmäinen ja viimeinen rivi ovat tässä lähes suoralla. Laske sinit rivien

### 12. Kokeellisuus, s6 b ja s7 a: origon kautta kulkeminen on tulos, ei oletus. (K3)

`units/fy9-kokeellisuus/sovella/solutions.md:386`

- **NYT:** Suora piirretään origon kautta, koska nollanopeudella jarrutusmatka on nolla.
- **UUSI:** Suora sovitetaan pisteisiin, ja se kulkee origon kautta mittaustarkkuuden rajoissa, kuten malli ennustaa.

`units/fy9-kokeellisuus/sovella/solutions.md:438`

- **NYT:** Kun tukivoima on $0\,\text{N}$, kitkavoima on nolla, joten suoran täytyy kulkea origon kautta.
- **UUSI:** Kun tukivoima on $0\,\text{N}$, kitkavoima on mallin mukaan nolla. Pisteisiin sovitettu suora kulkee origon kautta, joten aineisto sopii malliin.

`units/fy9-kokeellisuus/sovella/tasks.json:773`

- **NYT:** suora kulkee origon kautta, koska nollanopeudella jarrutusmatka on nolla.
- **UUSI:** sovitettu suora kulkee origon kautta mittaustarkkuuden rajoissa, kuten malli ennustaa.

### 13. Kokeellisuus, s5 c: "yli $3\,\%$" -sääntö oli ristiriidassa oman johtopäätöksensä kanssa (ratkaisu ja pisteytys). (K4)

`units/fy9-kokeellisuus/sovella/solutions.md:288`

- **NYT:** alueita voi erottaa vain, jos ne ovat yli $3\,\%$:n päässä toisistaan.
- **UUSI:** tulosvälin yläraja $2760\,\text{kg/m}^3$ jää vain $40\,\text{kg/m}^3$ basaltin alarajan alle, joten yli $120\,\text{kg/m}^3$:n epävarmuus (noin $4{,}5\,\%$) veisi välin myös basaltin alueelle.

### 14. Kokeellisuus, s1 a: pisteytyksestä puuttui mallivastauksen käyttämä kaltevuusmittari (ratkaisu ja pisteytys). (K5)

`units/fy9-kokeellisuus/sovella/solutions.md:16`

- **NYT:** jousivaa'an asteikkoväli $0{,}2\,\text{N}$ ja keittiövaa'an resoluutio $1\,\text{g}$.
- **UUSI:** kallistuksessa kaltevuusmittarin resoluutio $0{,}1^\circ$, vedossa jousivaa'an asteikkoväli $0{,}2\,\text{N}$ ja keittiövaa'an resoluutio $1\,\text{g}$.

### 15. Liike, pankin p-25: ratkaisu käyttää yksikön omia kaavoja. Vastaus $50\,\text{m}$ ei muutu. (L3)

`FY9/pankki/fy9-liike.json:872`

- **NYT:** vakiokiihtyvyydellä $v^2 = v_0^2 + 2as$, josta $s = \dfrac{v^2 - v_0^2}{2a}$.
- **UUSI:** vakiokiihtyvyydellä $v = v_0 + at$, josta $t = \dfrac{v - v_0}{a}$, ja matka on $s = \dfrac{v_0 + v}{2}\,t$.

`FY9/pankki/fy9-liike.json:873`

- **NYT:** $s = \dfrac{0 - (20\,\text{m/s})^2}{2\cdot(-4{,}0\,\text{m/s}^2)} = \dfrac{-400\,\text{m}^2/\text{s}^2}{-8{,}0\,\text{m/s}^2} = 50\,\text{m}$.
- **UUSI:** $t = \dfrac{0 - 20\,\text{m/s}}{-4{,}0\,\text{m/s}^2} = 5{,}0\,\text{s}$ ja $s = \dfrac{20\,\text{m/s} + 0}{2}\cdot 5{,}0\,\text{s} = 50\,\text{m}$.

`FY9/pankki/fy9-liike.json:874`

- **NYT:** jarrutus kestää $\dfrac{20}{4{,}0}\,\text{s} = 5{,}0\,\text{s}$ ja keskinopeus on $10\,\text{m/s}$, joten matka on $50\,\text{m}$.
- **UUSI:** matka on puolet siitä, minkä auto kulkisi samassa ajassa täydellä nopeudella: $20\,\text{m/s} \cdot 5{,}0\,\text{s} = 100\,\text{m}$.

### 16. Energia, s4 a: mallivastauksen lause ei ollut ymmärrettävä. (fi-easy oli jo kunnossa.) (E3)

`units/fy9-energia/sovella/solutions.md:248`

- **NYT:** Sähköä ei kuitenkaan voi käyttää silloin, kun sitä tuotetaan vuoden aikana keskimäärin: tyynellä
- **UUSI:** Vuoden keskiarvo ei kuitenkaan riitä, koska sähköä on tuotettava joka hetki yhtä paljon kuin sitä kulutetaan: tyynellä

## Ei toteutettu

- **Opettajan päätös:** V2:n p-12 ja p-15 (saako voimakuvio näkyä kuvassa), V3 ja E8 (vähimmäisarvo ylöspäin: $20^\circ$ ja $1{,}9\,\text{kWh}$).
- **Kuvamuutos:** M2 (epävarmuusjanat), M3 (kulmakertoimen kolmio), K6 (kulmien arvot) ja V7 (kuvan teksti suoran päällä).
- **Pienet löydökset:** loput 26 pientä jäivät tästä erästä pois; ehdotukset ovat raportissa.
