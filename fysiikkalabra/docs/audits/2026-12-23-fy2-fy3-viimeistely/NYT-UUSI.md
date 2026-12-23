# FY2 ja FY3: viimeistelyn NYT → UUSI (5d, 2026-12-23)

Sisältöön ei ole viety mitään tämän tiedoston ehdotuksista (osat B ja C). Osa A on jo #1769:ssä.
NYT-tekstit: FY3 haarasta `claude/5d-clipped-fy3` (#1769, 49593b5cba), FY2 haarasta `claude/5d-clipped-fy2`.
Suomi on annettu; fi-easy ja en tehdään hyväksynnän jälkeen, ellei niitä ole tässä.

## B. Kuusi avointa kohtaa

### B1. FY3-koe 4a: 922 vai 923 kJ

Oikea arvo on **922 kJ**: 20,064 + 399,6 + 502,8 = 922,464 kJ. 923 syntyy vain pyöristettyjen välitulosten summasta.
`FY3/koe/solutions.md` (Sijoitus) ja `tasks.json` (4a, calculation), kaikki kolme kieltä:

- NYT: $Q = 20\,\text{kJ} + 400\,\text{kJ} + 503\,\text{kJ} \approx 922\,\text{kJ}$
- UUSI: $Q = 20{,}1\,\text{kJ} + 399{,}6\,\text{kJ} + 502{,}8\,\text{kJ} \approx 922\,\text{kJ}$
- Samalla välitulosten rivit: $\approx 20\,\text{kJ}$ → $\approx 20{,}1\,\text{kJ}$, $\approx 400\,\text{kJ}$ → $\approx 399{,}6\,\text{kJ}$, $\approx 503\,\text{kJ}$ → $\approx 502{,}8\,\text{kJ}$.

### B2. FY3-koe 6d: Δt 7,6 vai 7,61 min

Pisteisiin sovitetut suorat leikkaavat kohdassa 7,60 min (pisteet 8–13) tai 7,61 min (pisteet 9–13). Kuvaajalta luettu arvo on **7,6 min**,
kuten kohdassa b, Annettu-rivillä ja arvosteluohjeessa. 7,6 · 60 s on 456 s, ei 457 s (mainissa nyt 7,6 ja 457).
Lisäksi 126 000 J / 0,400 kg = 315 000, ei 316 000, joten välitulos tarvitsee yhden numeron lisää. Loppuvastaus 320 kJ/kg ei muutu.

- NYT: $\Delta t = 7{,}61 \cdot 60\,\text{s} \approx 457\,\text{s}$
- UUSI: $\Delta t = 7{,}6 \cdot 60\,\text{s} = 456\,\text{s}$
- NYT: $Q = 277\,\text{W} \cdot 457\,\text{s} \approx 126\,000\,\text{J}$
- UUSI: $Q = 277\,\text{W} \cdot 456\,\text{s} \approx 126\,300\,\text{J}$
- NYT: $s = \dfrac{126\,000\,\text{J}}{0{,}400\,\text{kg}} \approx 316\,000\,\tfrac{\text{J}}{\text{kg}}$
- UUSI: $s = \dfrac{126\,300\,\text{J}}{0{,}400\,\text{kg}} \approx 316\,000\,\tfrac{\text{J}}{\text{kg}}$
- `tasks.json` 6d NYT: $\Delta t \approx 7{,}61\,\text{min} \approx 457\,\text{s}$
- UUSI: $\Delta t \approx 7{,}6\,\text{min} = 456\,\text{s}$

### B3. fy3-14, tiivistelmän kaava (`lesson.md`, fi rivi 226, fi-easy rivi 235, en vastaava)

Kaavasta puuttuu lähtölämpötila, joten se antaa lämpötilan muutoksen. Luvun kaavaosassa 0 °C on mukana.

- NYT: $T = \tfrac{Q_\text{v} - Q_\text{j}}{c_\text{v}(m_\text{v} + m_\text{j})}$
- UUSI: $T = 0\,{}^\circ\text{C} + \tfrac{Q_\text{v} - Q_\text{j}}{c_\text{v}(m_\text{v} + m_\text{j})}$

Leveys on mitattava 360 px:ssä, kun muutos viedään.

### B4. fy3-11 L2-05, symboli $P_1$

Suositus: **ei muutosta symboliin**. Luvun esimerkki käyttää samaa merkintää (polttoaineteho $P_1$, vrt. $Q_1$). $P_1$:n merkitys sanotaan Periaatteessa sanoin,
joten halutessa vain symboli lisätään siihen:

- NYT: Polttoaineteho on kulutus kertaa lämpöarvo.
- UUSI: Polttoaineteho $P_1$ on kulutus kertaa lämpöarvo.

### B5. fy2-5 L1-06, oikea vaihtoehto pisin

FY2-haarassa väärät vaihtoehdot on jo lyhennetty, ja oikea on enää yhden merkin pisintä väärää pidempi. `text` ja `answer` muutetaan yhdessä.

- NYT: Yhdestä kilogrammasta bensiiniä vapautuu palaessa energiaa $43\,\text{MJ}$.
- UUSI: Kilogrammasta bensiiniä vapautuu palaessa energiaa $43\,\text{MJ}$.
- en NYT: When one kilogram of petrol burns, an energy of $43\,\text{MJ}$ is released.
- en UUSI: Burning one kilogram of petrol releases $43\,\text{MJ}$ of energy.

### B6. fy3-2 check-c2, vaihtoehdon "590 J" palaute

Koskee työtä $W = Fs$, kun voima ja liike ovat samansuuntaiset. Kurssin määritelmä säilytetään ("Kun vakiovoima on liikkeen suuntainen…").
"Liikkeen suuntainen matka" on virheellinen ilmaus, koska matka on aina liikkeen suuntainen.

- fi NYT: Työ on voiman ja liikkeen suuntaisen matkan tulo. Vaakasuoralla matkalla voima ei ole liikkeen suuntainen, joten sen osuus on nolla.
- fi UUSI: Työ on voiman ja matkan tulo, kun voima on liikkeen suuntainen. Vaakasuoralla matkalla voima on kohtisuorassa liikettä vastaan, joten se ei tee työtä.
- fi-easy UUSI: Työ on voiman ja matkan tulo, kun voima on liikkeen suuntainen. Vaakasuoralla matkalla voima on kohtisuorassa liikettä vastaan. Siksi se ei tee työtä.
- en: ei muutosta ("in the direction of the force" on oikein).

## A. FY3, kohta 13 (B 624): jo viety #1769:ään (6a4358377c)

Tiedoksi; NYT tarkoittaa tässä mainin tekstiä.

Nimetyt esimerkit fy3-12 ja fy3-7 on tehty sanasta sanaan (niissä lisäksi poistettu vaihtoehto "Laskussa ei ole virhettä…").

### fy3-1 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Massa pitää muuttaa kilogrammoiksi: $$\begin{aligned} G &= 0{,}500\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \\ &\approx 4{,}91\,\text{N} \end{aligned}$$.
- UUSI: Massa pitää muuttaa kilogrammoiksi.

Palautteen loppuun
- UUSI lisäys: Tässä $G = 0{,}500\,\text{kg} \cdot 9{,}81\,\text{m/s}^2 \approx 4{,}91\,\text{N}$.

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-2 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Voima ei ole $40\,\text{N}$ koko matkalla. Työ on $(s, F)$-kuvaajan kolmion pinta-ala, $\tfrac{1}{2} \cdot 40\,\text{N} \cdot 0{,}20\,\text{m} = 4{,}0\,\text{J}$.
- UUSI: Voima ei ole $40\,\text{N}$ koko matkalla.

Palautteen loppuun
- UUSI lisäys: Tässä työ on $(s, F)$-kuvaajan kolmion pinta-ala, $\tfrac{1}{2} \cdot 40\,\text{N} \cdot 0{,}20\,\text{m} = 4{,}0\,\text{J}$.

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-3 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Lämpötilojen suhde pitää laskea kelvineinä: $313\,\text{K} / 293\,\text{K} \approx 1{,}07$, joten paine on noin $128\,\text{kPa}$.
- UUSI: Lämpötilojen suhde pitää laskea kelvineinä.

Palaute: ennallaan (lasku on siinä jo).

Poistettu vaihtoehto
- NYT: Päättelyssä ei ole virhettä.
- UUSI: (poistettu)

### fy3-4 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Syvyys mitataan pinnasta, ei pohjasta: $h = 3{,}0\,\text{m}$, joten $\rho g h \approx 29\,\text{kPa}$.
- UUSI: Syvyys mitataan pinnasta, ei pohjasta.

Palaute: ennallaan (lasku on siinä jo).

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-5 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Kaasu tekee työtä ympäristöön, joten $W = -90\,\text{J}$ ja $\Delta U = 250\,\text{J} - 90\,\text{J} = 160\,\text{J}$.
- UUSI: Kaasu tekee työtä ympäristöön, joten $W$ on negatiivinen.

Palautteen loppuun
- UUSI lisäys: Tässä $W = -90\,\text{J}$ ja $\Delta U = 250\,\text{J} - 90\,\text{J} = 160\,\text{J}$.

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-6 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Hän siirsi $T$:n termit samalle puolelle vaihtamatta etumerkkejä oikein. Oikea ratkaisu on $$\begin{aligned} T &= \dfrac{c_1 m_1 T_1 + c_2 m_2 T_2}{c_1 m_1 + c_2 m_2} \\ &\approx 30{,}0\,{}^\circ\text{C} \end{aligned}$$.
- UUSI: Hän siirsi $T$:n termit samalle puolelle vaihtamatta etumerkkejä oikein.

Palautteen loppuun
- UUSI lisäys: Oikea ratkaisu on $$\begin{aligned} T &= \dfrac{c_1 m_1 T_1 + c_2 m_2 T_2}{c_1 m_1 + c_2 m_2} \\ &\approx 30{,}0\,{}^\circ\text{C} \end{aligned}$$.

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä; vesi jäähtyy, koska alumiinin lämpökapasiteetti on pieni.
- UUSI: (poistettu)

### fy3-8 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Kaavaan kuuluu lämpötilan muutos, ei loppulämpötila kelvineinä: $$\begin{aligned} \Delta T &= 30\,{}^\circ\text{C} - 10\,{}^\circ\text{C} \\ &= 20\,\text{K} \end{aligned}$$, ja $\Delta l \approx 1{,}8\,\text{mm}$.
- UUSI: Kaavaan kuuluu lämpötilan muutos, ei loppulämpötila kelvineinä.

Palaute: ennallaan (lasku on siinä jo).

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-9 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Tilavuuksien suhde on käännetty väärin päin. Boylen laista $p_2 = \dfrac{p_1 V_1}{V_2} \approx 250\,\text{kPa}$.
- UUSI: Tilavuuksien suhde on käännetty väärin päin.

Palaute: ennallaan (lasku on siinä jo).

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-10 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Lämpötila on celsiusasteina. Kelvineinä $T = 293{,}15\,\text{K}$, ja $n \approx 0{,}083\,\text{mol}$.
- UUSI: Lämpötila on celsiusasteina.

Palaute: ennallaan (lasku on siinä jo).

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-11 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Työn etumerkissä: pääsäännössä $W$ on kaasuun tehty työ, ja laajenevaan kaasuun tehty työ on $W = -240\,\text{J}$, joten $\Delta U = Q + W = 360\,\text{J}$.
- UUSI: Työn etumerkissä: pääsäännössä $W$ on kaasuun tehty työ, ja laajenevaan kaasuun tehty työ on negatiivinen.

Palaute: ennallaan (lasku on siinä jo).

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-13 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Kaavaan $\theta_0 = -p_0/k$ pitää sijoittaa paine lämpötilassa $0\,{}^\circ\text{C}$, ei pisteen $40\,{}^\circ\text{C}$ paine. Oikein $$\begin{aligned} \theta_0 &= 40\,{}^\circ\text{C} \\ &- \dfrac{116\,\text{kPa}}{0{,}367\,\text{kPa}/{}^\circ\text{C}} \\ &\approx -276\,{}^\circ\text{C} \end{aligned}$$.
- UUSI: Kaavaan $\theta_0 = -p_0/k$ pitää sijoittaa paine lämpötilassa $0\,{}^\circ\text{C}$, ei pisteen $40\,{}^\circ\text{C}$ paine.

Palautteen loppuun
- UUSI lisäys: Tässä $$\begin{aligned} \theta_0 &= 40\,{}^\circ\text{C} \\ &- \dfrac{116\,\text{kPa}}{0{,}367\,\text{kPa}/{}^\circ\text{C}} \\ &\approx -276\,{}^\circ\text{C} \end{aligned}$$.


### fy3-14 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Oletus kaiken jään sulamisesta on väärä: vesi voi luovuttaa vain $25\,140\,\text{J}$, mutta jään sulattaminen vaatii $100\,200\,\text{J}$. Jäätä jää jäljelle, ja lämpötila on $0\,{}^\circ\text{C}$.
- UUSI: Oletus kaiken jään sulamisesta on väärä.

Palautteen loppuun
- UUSI lisäys: Tässä vesi voi luovuttaa vain $25\,140\,\text{J}$, mutta jään sulattaminen vaatii $100\,200\,\text{J}$.

Poistettu vaihtoehto
- NYT: Seos voi todella jäähtyä alle $0\,{}^\circ\text{C}$:n, koska jää on kylmää; laskussa ei ole virhettä.
- UUSI: (poistettu)

### fy3-15 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Hyötysuhteet kerrotaan: $0{,}90 \cdot 0{,}40 \cdot 0{,}95 = 0{,}342$, joten sähköteho on $342\,\text{MW}$.
- UUSI: Hyötysuhteet kerrotaan, niistä ei lasketa keskiarvoa.

Palautteen loppuun
- UUSI lisäys: Tässä $0{,}90 \cdot 0{,}40 \cdot 0{,}95 = 0{,}342$.

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä, koska energia säilyy ja keskiarvo kuvaa koko ketjua.
- UUSI: (poistettu)

### fy3-16 (inquiry.json, virhe)

Oikea vaihtoehto
- NYT: Laskussa ei huomioitu jään sulamista: vesi voi luovuttaa vain $4190 \cdot 0{,}60 \cdot 25\,\text{J} \approx 63\,\text{kJ}$, mutta kaiken jään sulattaminen vaatisi $$\begin{aligned} &334\,\text{kJ/kg} \cdot 0{,}80\,\text{kg} \\ &\approx 267\,\text{kJ} \end{aligned}$$. Jää sulaa vain osittain, ja lämpötila on $0\,{}^\circ\text{C}$.
- UUSI: Laskussa ei huomioitu jään sulamista.

Palautteen loppuun
- UUSI lisäys: Tässä vesi voi luovuttaa vain $4190 \cdot 0{,}60 \cdot 25\,\text{J} \approx 63\,\text{kJ}$, mutta kaiken jään sulattaminen vaatisi $$\begin{aligned} &334\,\text{kJ/kg} \cdot 0{,}80\,\text{kg} \\ &\approx 267\,\text{kJ} \end{aligned}$$.

Poistettu vaihtoehto
- NYT: Laskussa ei ole virhettä, koska seoksen lämpötila on aina lähtölämpötilojen välissä.
- UUSI: (poistettu)

## C. FY2: monivalintojen pituuskorjaukset (ehdotus)

Mallina t50.md kohta 1: oikea vaihtoehto ei erotu pituudesta, lisätieto jää palautteeseen, väärät pysyvät väärinä.
Järjestys ja oikean vaihtoehdon paikka säilyvät. Luettelon koe j on jo korjattu (hyväksytty).
Hyväksymisen jälkeen: sama muutos en- ja fi-easy-tiedostoihin; kentät `answer` päivitetään oikean vaihtoehdon mukana.

### 1. koe/tasks.json, fy2-k1 a

| | NYT | UUSI |
|---|---|---|
| väärä | sähköenergia → liike-energia → säteilyenergia | sähköenergia → liike-energia → kemiallinen energia → säteilyenergia |
| **oikea** | ravinnon kemiallinen energia → liike-energia → sähköenergia → säteilyenergia | (ennallaan) |
| väärä | liike-energia → kemiallinen energia → säteilyenergia | liike-energia → kemiallinen energia → sähköenergia → säteilyenergia |
| väärä | säteilyenergia → sähköenergia → liike-energia | säteilyenergia → sähköenergia → liike-energia → kemiallinen energia |

### 2. koe/tasks.json, fy2-k1 b

| | NYT | UUSI |
|---|---|---|
| **oikea** | Energia muuttuu vähitellen pallon ja lattian lämpöenergiaksi ja ääneksi, eikä kokonaisenergia muutu. | Energia muuttuu lämpöenergiaksi ja ääneksi, eikä kokonaisenergia muutu. |
| väärä | Pallon energia häviää vähitellen. | Pallon energia häviää vähitellen, koska pallo lopulta pysähtyy lattialle. |
| väärä | Energia muuttuu pallon potentiaalienergiaksi, joka jää lattialle. | Energia muuttuu pallon potentiaalienergiaksi, joka jää talteen lattialle. |
| väärä | Energia säilyy vain, jos pallo pomppaa yhtä korkealle. | Energia säilyy vain, jos pallo pomppaa joka kerta yhtä korkealle kuin ennen. |

Tieto "pallon ja lattian" on jo kokeen ratkaisun perustelussa.

### 3. fy2-8-L2-12, perustelut

| | NYT | UUSI |
|---|---|---|
| väärä | Massa on energian ja lämpöarvon tulo, $m = HE$. | Massa saadaan kertomalla polttoaineen energia lämpöarvolla, $m = HE$. |
| **oikea** | Polttoaineen energia on lämpö jaettuna hyötysuhteella, ja massa on tämä energia jaettuna lämpöarvolla. | Lämpö jaetaan hyötysuhteella ja lämpöarvolla, $m = \tfrac{E_\text{hyöty}}{\eta H}$. |
| väärä | Kattila hukkaa energiaa, joten hyötysuhteella kerrotaan: $m = \tfrac{\eta E_\text{hyöty}}{H}$. | Lämpö kerrotaan hyötysuhteella ja jaetaan lämpöarvolla, $m = \tfrac{\eta E_\text{hyöty}}{H}$. |
| väärä | Kaasu on kevyttä, joten talo polttaa vuodessa vain kymmeniä kiloja. | Kaasu on kevyttä, joten talo polttaa sitä vuodessa vain kymmeniä kiloja. |

### 4. fy2-7 inquiry, check-c2

| | NYT | UUSI |
|---|---|---|
| **oikea** | Se muuttuu johtimissa lämmöksi, joka siirtyy ympäröivään ilmaan. | Se lämmittää johtimia ja ympäröivää ilmaa. |
| väärä | Se katoaa matkalla, koska sitä ei saada perille asti. | Se katoaa matkalla eikä päädy mihinkään. |
| väärä | Se jää johtimiin varastoon ja palaa verkkoon myöhemmin. | Se varastoituu johtimiin myöhempää varten. |
| väärä | Se palaa voimalaitokselle käyttämättä jääneenä sähkönä. | Se palaa käyttämättömänä voimalaitokselle. |

### 5. fy2-4-L2-07

| | NYT | UUSI |
|---|---|---|
| **oikea** | Moottorin B hyötysuhde on suurempi: se muuttaa $80\,\%$ otetusta tehosta hyödyksi, moottori A vain $75\,\%$. | Moottorin B hyötysuhde on suurempi, koska sen häviöiden osuus otetusta tehosta on pienempi. |
| väärä | Moottorin A hyötysuhde on suurempi, koska se antaa suuremman hyötytehon. | Moottorin A hyötysuhde on suurempi, koska sen antama hyötyteho on moninkertainen B:hen verrattuna. |
| väärä | Moottoreiden hyötysuhde on sama, koska kummankin häviöteho on $0{,}5\,\text{kW}$. | Moottoreiden hyötysuhde on yhtä suuri, koska kummankin moottorin häviöteho on $0{,}5\,\text{kW}$. |
| väärä | Hyötysuhteita ei voi verrata, koska moottoreiden tehot ovat eri suuret. | Moottoreiden hyötysuhteita ei voi verrata, koska niiden ottamat tehot ovat aivan eri suuret. |

Luvut $80\,\%$ ja $75\,\%$ ovat jo oikean vaihtoehdon palautteessa. Tarkistus: häviöosuudet B $100 : 500 = 20\,\%$, A $0{,}5 : 2{,}0 = 25\,\%$.

### 6. fy2-7-L2-11, perustelut

| | NYT | UUSI |
|---|---|---|
| väärä | Teho $0{,}5\,\text{kW}$ kerrotaan vuoden sekuntimäärällä $3{,}2\cdot10^{7}\,\text{s}$ suoraan, ja tulos luetaan jouleiksi. | Teho $0{,}5\,\text{kW}$ kerrotaan vuoden sekunneilla $3{,}2\cdot10^{7}\,\text{s}$, ja tulo on suoraan jouleja. |
| **oikea** | Teho on $0{,}5\,\text{kW}$ ja aika $8760\,\text{h}$, joten $E = Pt$ antaa kilowattitunteja. Ne muunnetaan jouleiksi kertoimella $3{,}6\cdot10^{6}\,\text{J/kWh}$. | $E = Pt$ antaa vuoden tunneilla kilowattitunteja, ja $1\,\text{kWh}$ on $3{,}6\cdot10^{6}\,\text{J}$. |
| väärä | Kotitalouden teho voi olla hetkellä useita kilowatteja, joten keskitehoksi kelpaa $5\,\text{kW}$. | Hetkellinen teho voi olla useita kilowatteja, joten keskitehoksi kelpaa $5\,\text{kW}$. |
| väärä | Kilowattitunti on $3600\,\text{J}$, koska tunnissa on $3600\,\text{s}$, joten $4380\,\text{kWh}$ on $4380\cdot 3600\,\text{J}$. | Tunnissa on $3600\,\text{s}$, joten $1\,\text{kWh}$ on $3600\,\text{J}$ ja kerroin on $3600\,\text{J/kWh}$. |

### 7. fy2-4 inquiry, ennuste-2

| | NYT | UUSI |
|---|---|---|
| väärä | Noin $90\,\%$, koska lampun tehtävä on tuottaa valoa. | (ennallaan) |
| väärä | Noin $60\,\%$, koska valo on lampun päätuote, mutta osa menee lämpönä. | Noin $60\,\%$, koska valo on päätuote ja vain osa on lämpöä. |
| väärä | Noin $30\,\%$, koska lamppu on lähes yhtä hyvä kuin ledilamppu. | Noin $30\,\%$, koska se on lähes yhtä hyvä kuin ledilamppu. |
| **oikea** | Noin $5\,\%$, koska hehkulanka kuumenee ja suurin osa energiasta muuttuu lämpöenergiaksi. | Noin $5\,\%$, koska kuuma lanka tuottaa enimmäkseen lämpöä. |

### 8. fy2-3-L2-09, perustelut

| | NYT | UUSI |
|---|---|---|
| väärä | Teho on energiaa, joten teho on $10\,\text{MJ} = 10^{7}\,\text{W}$. | Teho on energiaa, joten $10\,\text{MJ}$ energiaa on teho $10^{7}\,\text{W}$. |
| **oikea** | Teho on energia jaettuna ajalla, $P = \Delta E/\Delta t$, ja vuorokausi on muunnettu sekunneiksi: $86\,400\,\text{s}$. | Energia jaetaan vuorokauden sekunneilla, $P = \Delta E/\Delta t$. |
| väärä | Energia muuntuu vain syödessä, esimerkiksi $30\,\text{min}$:ssa, joten $\Delta t = 1800\,\text{s}$. | Energia muuntuu vain syödessä, joten aika on $\Delta t = 1800\,\text{s}$. |
| väärä | Teho on energian ja ajan tulo, $P = \Delta E \cdot \Delta t$. | Energia kerrotaan vuorokauden sekunneilla, $P = \Delta E \cdot \Delta t$. |

### Huomio

mc-pituus.tsv:n alkutekstit ovat osin vanhempia kuin sisältö (check-c2: "sisäenergiaksi", sisällössä nyt "lämmöksi"). NYT-sarake on nykyisestä sisällöstä.
