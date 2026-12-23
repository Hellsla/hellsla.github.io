# FY6:n rutiiniharjoitukset: tekstit, esimerkkivastaukset ja kuvat (103.6, erä 2)

Kaikki opiskelijalle näkyvät uudet tekstit kolmella kielellä. `{{…}}` on paikka, johon sivu arpoo luvun (`{{a}}` vastaus, `{{sn}}` merkitsevien numeroiden määrä).
Jokaisesta variantista on yksi esimerkki luvuin. Vastaus on laskettu pohjien testeissä erillään generaattorista.

Esimerkkitehtävät kuvina: [OPETTAJALLE.md](OPETTAJALLE.md).

## Aiheet

Hyväksytyn luettelon 12 tyyppiä tehtiin erässä 1. Tässä erässä on tyypin 7 pois jäänyt hintalasku (pohja 1) ja seitsemän uutta aihetta (pohjat 2–8), joita ei ole vielä hyväksytty.

## 1. Sähkön hinta (fy6-7)

Suomi: Sähkön hinta · English: The price of electricity · Selkosuomi: Sähkön hinta

### Variantti `kuukausi`

**Suomi: esimerkki.** Laitteen teho on $1{,}20\,\text{kW}$, ja se on päällä $3{,}00\,\text{h}$ vuorokaudessa. Sähkön hinta on $12{,}5\,\text{snt/kWh}$. Kuinka paljon sähkö maksaa $30$ vuorokaudelta? Vastaa euroina. → **13{,}5 €**

- Tilanne: Laitteen teho on ${{P}}\,\text{kW}$, ja se on päällä ${{t}}\,\text{h}$ vuorokaudessa. Sähkön hinta on ${{c}}\,\text{snt/kWh}$.
- Kysymys: Kuinka paljon sähkö maksaa $30$ vuorokaudelta? Vastaa euroina.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, $t={{t}}\,\text{h}$ vuorokaudessa ja hinta ${{c}}\,\text{snt/kWh}$. Kysytty: $30$ vuorokauden hinta.
  2. **Periaate.** Hinta saadaan energiasta, ja energia on teho kertaa aika.
  3. **Kaava.** $W=Pt$, ja hinta on $W$ kertaa kilowattitunnin hinta.
  4. **Muunnos.** Tunnit lasketaan koko ajalle: $30\cdot {{t}}\,\text{h}$. Lopuksi $100\,\text{snt}=1\,\text{€}$.
  5. **Sijoitus.** $W={{P}}\,\text{kW}\cdot 30\cdot {{t}}\,\text{h}$, ja hinta on $W\cdot {{c}}\,\text{snt/kWh}$.
  6. **Vastaus.** Hinta on ${{a}}\,\text{€}$. Vastaus annetaan kolmella merkitsevällä numerolla.
  7. **Järkevyys.** Suurempi teho, pidempi käyttö tai kalliimpi sähkö kasvattaa hintaa.
- Virhepalautteet:
  - `kuukausi-vuorokausi`: Laskit vain yhden vuorokauden. Kysytään $30$ vuorokautta.
  - `kuukausi-sentit`: Tulos on sentteinä. Muunna euroiksi: $100\,\text{snt}=1\,\text{€}$.

**English: esimerkki.** A device has a power of $1.20\,\text{kW}$ and is on for $3.00\,\text{h}$ a day. The price of electricity is $12.5\,\text{snt/kWh}$ (cents per kilowatt hour). How much does the electricity for $30$ days cost? Answer in euros. → **13.5 €**

- Tilanne: A device has a power of ${{P}}\,\text{kW}$ and is on for ${{t}}\,\text{h}$ a day. The price of electricity is ${{c}}\,\text{snt/kWh}$ (cents per kilowatt hour).
- Kysymys: How much does the electricity for $30$ days cost? Answer in euros.
- Ratkaisu:
  1. **Given and asked.** Given: $P={{P}}\,\text{kW}$, $t={{t}}\,\text{h}$ a day and the price ${{c}}\,\text{snt/kWh}$. Asked: the cost for $30$ days.
  2. **Principle.** The cost comes from the energy, and energy is power times time.
  3. **Formula.** $W=Pt$, and the cost is $W$ times the price of a kilowatt hour.
  4. **Conversion.** Count the hours for the whole time: $30\cdot {{t}}\,\text{h}$. Then $100\,\text{snt}=1\,\text{€}$.
  5. **Substitution.** $W={{P}}\,\text{kW}\cdot 30\cdot {{t}}\,\text{h}$, and the cost is $W\cdot {{c}}\,\text{snt/kWh}$.
  6. **Answer.** The cost is ${{a}}\,\text{€}$. The answer is given to three significant figures.
  7. **Check.** A higher power, a longer use or a higher price gives a larger cost.
- Virhepalautteet:
  - `kuukausi-vuorokausi`: You calculated only one day. The question asks for $30$ days.
  - `kuukausi-sentit`: The result is in cents. Convert it to euros: $100\,\text{snt}=1\,\text{€}$.

**Selkosuomi: esimerkki.** Laitteen teho on $1{,}20\,\text{kW}$. Laite on päällä $3{,}00\,\text{h}$ joka päivä. Yksi kilowattitunti maksaa $12{,}5\,\text{snt}$. Paljonko sähkö maksaa $30$ päivässä? Vastaa euroina. → **13{,}5 €**

- Tilanne: Laitteen teho on ${{P}}\,\text{kW}$. Laite on päällä ${{t}}\,\text{h}$ joka päivä. Yksi kilowattitunti maksaa ${{c}}\,\text{snt}$.
- Kysymys: Paljonko sähkö maksaa $30$ päivässä? Vastaa euroina.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $P={{P}}\,\text{kW}$, $t={{t}}\,\text{h}$ päivässä ja hinta ${{c}}\,\text{snt/kWh}$. Kysytään: $30$ päivän hinta.
  2. **Idea.** Ensin lasket energian. Energia on teho kertaa aika.
  3. **Kaava.** $W=Pt$, ja hinta on $W$ kertaa yhden kilowattitunnin hinta.
  4. **Yksiköt.** Laske kaikki tunnit: $30\cdot {{t}}\,\text{h}$. Muista, että $100\,\text{snt}=1\,\text{€}$.
  5. **Sijoita.** $W={{P}}\,\text{kW}\cdot 30\cdot {{t}}\,\text{h}$. Hinta on $W\cdot {{c}}\,\text{snt/kWh}$.
  6. **Vastaus.** Hinta on ${{a}}\,\text{€}$. Vastauksessa on kolme merkitsevää numeroa.
  7. **Tarkista.** Jos teho, aika tai hinta on suurempi, sähkö maksaa enemmän.
- Virhepalautteet:
  - `kuukausi-vuorokausi`: Laskit vain yhden päivän. Kysytään $30$ päivää.
  - `kuukausi-sentit`: Tämä on sentteinä. $100\,\text{snt}=1\,\text{€}$.

### Variantti `vuosikulutus`

**Suomi: esimerkki.** Laite kuluttaa vuodessa sähköenergiaa $101\,\text{kWh}$. Sähkön hinta on $5{,}00\,\text{snt/kWh}$. Kuinka paljon vuoden sähkö maksaa? Vastaa euroina. → **5{,}05 €**

- Tilanne: Laite kuluttaa vuodessa sähköenergiaa ${{W}}\,\text{kWh}$. Sähkön hinta on ${{c}}\,\text{snt/kWh}$.
- Kysymys: Kuinka paljon vuoden sähkö maksaa? Vastaa euroina.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $W={{W}}\,\text{kWh}$ ja hinta ${{c}}\,\text{snt/kWh}$. Kysytty: vuoden hinta.
  2. **Periaate.** Sähkö laskutetaan kulutetun energian mukaan.
  3. **Kaava.** Hinta on $W$ kertaa kilowattitunnin hinta.
  4. **Muunnos.** $100\,\text{snt}=1\,\text{€}$.
  5. **Sijoitus.** Hinta on ${{W}}\,\text{kWh}\cdot {{c}}\,\text{snt/kWh}$.
  6. **Vastaus.** Hinta on ${{a}}\,\text{€}$. Vastaus annetaan kolmella merkitsevällä numerolla.
  7. **Järkevyys.** Kilowattitunnit supistuvat, ja jäljelle jää raha.
- Virhepalautteet:
  - `vuosikulutus-sentit`: Tulos on sentteinä. Muunna euroiksi: $100\,\text{snt}=1\,\text{€}$.
  - `vuosikulutus-jako`: Energia on jaettu hinnalla. Kerro energia kilowattitunnin hinnalla.

**English: esimerkki.** A device uses $101\,\text{kWh}$ of electrical energy in a year. The price of electricity is $5.00\,\text{snt/kWh}$ (cents per kilowatt hour). How much does a year of this electricity cost? Answer in euros. → **5.05 €**

- Tilanne: A device uses ${{W}}\,\text{kWh}$ of electrical energy in a year. The price of electricity is ${{c}}\,\text{snt/kWh}$ (cents per kilowatt hour).
- Kysymys: How much does a year of this electricity cost? Answer in euros.
- Ratkaisu:
  1. **Given and asked.** Given: $W={{W}}\,\text{kWh}$ and the price ${{c}}\,\text{snt/kWh}$. Asked: the cost of a year.
  2. **Principle.** Electricity is charged by the energy used.
  3. **Formula.** The cost is $W$ times the price of a kilowatt hour.
  4. **Conversion.** $100\,\text{snt}=1\,\text{€}$.
  5. **Substitution.** The cost is ${{W}}\,\text{kWh}\cdot {{c}}\,\text{snt/kWh}$.
  6. **Answer.** The cost is ${{a}}\,\text{€}$. The answer is given to three significant figures.
  7. **Check.** The kilowatt hours cancel and money is left.
- Virhepalautteet:
  - `vuosikulutus-sentit`: The result is in cents. Convert it to euros: $100\,\text{snt}=1\,\text{€}$.
  - `vuosikulutus-jako`: The energy was divided by the price. Multiply the energy by the price of a kilowatt hour.

**Selkosuomi: esimerkki.** Laite kuluttaa vuodessa energiaa $101\,\text{kWh}$. Yksi kilowattitunti maksaa $5{,}00\,\text{snt}$. Paljonko vuoden sähkö maksaa? Vastaa euroina. → **5{,}05 €**

- Tilanne: Laite kuluttaa vuodessa energiaa ${{W}}\,\text{kWh}$. Yksi kilowattitunti maksaa ${{c}}\,\text{snt}$.
- Kysymys: Paljonko vuoden sähkö maksaa? Vastaa euroina.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $W={{W}}\,\text{kWh}$ ja hinta ${{c}}\,\text{snt/kWh}$. Kysytään: vuoden hinta.
  2. **Idea.** Sähkön hinta lasketaan käytetystä energiasta.
  3. **Kaava.** Hinta on $W$ kertaa yhden kilowattitunnin hinta.
  4. **Yksiköt.** $100\,\text{snt}=1\,\text{€}$.
  5. **Sijoita.** Hinta on ${{W}}\,\text{kWh}\cdot {{c}}\,\text{snt/kWh}$.
  6. **Vastaus.** Hinta on ${{a}}\,\text{€}$. Vastauksessa on kolme merkitsevää numeroa.
  7. **Tarkista.** Kilowattitunnit supistuvat. Jäljelle jää raha.
- Virhepalautteet:
  - `vuosikulutus-sentit`: Tämä on sentteinä. $100\,\text{snt}=1\,\text{€}$.
  - `vuosikulutus-jako`: Kerro, älä jaa: energia kertaa hinta.

## 2. Yleismittarin virheraja (fy6-2)

Suomi: Yleismittarin virheraja · English: The error limit of a multimeter · Selkosuomi: Mittarin virheraja

### Variantti `jannite`

**Suomi: esimerkki.** Yleismittarilla mitataan jännite alueella $2\,\text{V}$. Lukema on $1{,}450\,\text{V}$, ja alueen resoluutio (näytön pienin askel) on $0{,}001\,\text{V}$. Valmistaja ilmoittaa virherajaksi $\pm(0{,}5\,\%+2\ \text{numeroa})$. Mikä on lukeman virheraja? → **0{,}009 V**

- Tilanne: Yleismittarilla mitataan jännite alueella $2\,\text{V}$. Lukema on ${{U}}\,\text{V}$, ja alueen resoluutio (näytön pienin askel) on ${{r}}\,\text{V}$. Valmistaja ilmoittaa virherajaksi $\pm({{p}}\,\%+2\ \text{numeroa})$.
- Kysymys: Mikä on lukeman virheraja?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: lukema ${{U}}\,\text{V}$, resoluutio ${{r}}\,\text{V}$ ja virheraja $\pm({{p}}\,\%+2\ \text{numeroa})$. Kysytty: virheraja.
  2. **Periaate.** Virheraja on prosenttiosuus lukemasta ja lisäksi muutama näytön pienin askel.
  3. **Kaava.** $\Delta x=p\cdot x+2\cdot r$, missä $x$ on lukema.
  4. **Muunnos.** Prosentti kirjoitetaan desimaalilukuna.
  5. **Sijoitus.** $\Delta x={{p}}\,\%\cdot {{U}}\,\text{V}+2\cdot {{r}}\,\text{V}$
  6. **Vastaus.** $\Delta x={{a}}\,\text{V}$. Virheraja pyöristetään yhteen merkitsevään numeroon kuten virhearvio.
  7. **Järkevyys.** Virheraja on paljon pienempi kuin lukema.
- Virhepalautteet:
  - `jannite-prosentti`: Numeroiden osa puuttuu: lisää myös näytön askeleet.
  - `jannite-numerot`: Prosenttiosa puuttuu: laske myös osuus lukemasta.

**English: esimerkki.** A multimeter measures a voltage on the range $2\,\text{V}$. The reading is $1.450\,\text{V}$ and the resolution of the range (the smallest step of the display) is $0.001\,\text{V}$. The maker gives the error limit as $\pm(0.5\,\%+2\ \text{digits})$. What is the error limit of the reading? → **0.009 V**

- Tilanne: A multimeter measures a voltage on the range $2\,\text{V}$. The reading is ${{U}}\,\text{V}$ and the resolution of the range (the smallest step of the display) is ${{r}}\,\text{V}$. The maker gives the error limit as $\pm({{p}}\,\%+2\ \text{digits})$.
- Kysymys: What is the error limit of the reading?
- Ratkaisu:
  1. **Given and asked.** Given: the reading ${{U}}\,\text{V}$, the resolution ${{r}}\,\text{V}$ and the error limit $\pm({{p}}\,\%+2\ \text{digits})$. Asked: the error limit.
  2. **Principle.** The error limit is a percentage of the reading plus a few smallest steps of the display.
  3. **Formula.** $\Delta x=p\cdot x+2\cdot r$, where $x$ is the reading.
  4. **Conversion.** Write the percentage as a decimal.
  5. **Substitution.** $\Delta x={{p}}\,\%\cdot {{U}}\,\text{V}+2\cdot {{r}}\,\text{V}$
  6. **Answer.** $\Delta x={{a}}\,\text{V}$. The error limit is rounded to one significant figure, like an error estimate.
  7. **Check.** The error limit is much smaller than the reading.
- Virhepalautteet:
  - `jannite-prosentti`: The digit part is missing: add the steps of the display too.
  - `jannite-numerot`: The percentage part is missing: add the share of the reading too.

**Selkosuomi: esimerkki.** Mitataan jännite yleismittarilla. Mittarin alue on $2\,\text{V}$. Lukema on $1{,}450\,\text{V}$. Näytön pienin askel (resoluutio) on $0{,}001\,\text{V}$. Virheraja on $\pm(0{,}5\,\%+2\ \text{numeroa})$. Kuinka suuri lukeman virheraja on? → **0{,}009 V**

- Tilanne: Mitataan jännite yleismittarilla. Mittarin alue on $2\,\text{V}$. Lukema on ${{U}}\,\text{V}$. Näytön pienin askel (resoluutio) on ${{r}}\,\text{V}$. Virheraja on $\pm({{p}}\,\%+2\ \text{numeroa})$.
- Kysymys: Kuinka suuri lukeman virheraja on?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: lukema ${{U}}\,\text{V}$, askel ${{r}}\,\text{V}$ ja virheraja $\pm({{p}}\,\%+2\ \text{numeroa})$. Kysytään: virheraja.
  2. **Idea.** Virheraja kertoo, kuinka paljon lukema voi poiketa oikeasta arvosta. Siinä on prosenttiosa ja näytön askeleita.
  3. **Kaava.** $\Delta x=p\cdot x+2\cdot r$, missä $x$ on lukema.
  4. **Yksiköt.** Kirjoita prosentti desimaalilukuna.
  5. **Sijoita.** $\Delta x={{p}}\,\%\cdot {{U}}\,\text{V}+2\cdot {{r}}\,\text{V}$
  6. **Vastaus.** $\Delta x={{a}}\,\text{V}$. Virheraja pyöristetään yhteen merkitsevään numeroon.
  7. **Tarkista.** Virheraja on paljon pienempi kuin lukema.
- Virhepalautteet:
  - `jannite-prosentti`: Lisää myös näytön askeleet.
  - `jannite-numerot`: Laske myös prosenttiosa lukemasta.

### Variantti `virta`

**Suomi: esimerkki.** Yleismittarilla mitataan virta alueella $200\,\text{mA}$. Lukema on $59{,}4\,\text{mA}$, ja alueen resoluutio (näytön pienin askel) on $0{,}1\,\text{mA}$. Valmistaja ilmoittaa virherajaksi $\pm(1{,}0\,\%+2\ \text{numeroa})$. Mikä on lukeman virheraja? → **0{,}8 mA**

- Tilanne: Yleismittarilla mitataan virta alueella $200\,\text{mA}$. Lukema on ${{I}}\,\text{mA}$, ja alueen resoluutio (näytön pienin askel) on ${{r}}\,\text{mA}$. Valmistaja ilmoittaa virherajaksi $\pm({{p}}\,\%+2\ \text{numeroa})$.
- Kysymys: Mikä on lukeman virheraja?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: lukema ${{I}}\,\text{mA}$, resoluutio ${{r}}\,\text{mA}$ ja virheraja $\pm({{p}}\,\%+2\ \text{numeroa})$. Kysytty: virheraja.
  2. **Periaate.** Virheraja on prosenttiosuus lukemasta ja lisäksi muutama näytön pienin askel.
  3. **Kaava.** $\Delta x=p\cdot x+2\cdot r$, missä $x$ on lukema.
  4. **Muunnos.** Prosentti kirjoitetaan desimaalilukuna.
  5. **Sijoitus.** $\Delta x={{p}}\,\%\cdot {{I}}\,\text{mA}+2\cdot {{r}}\,\text{mA}$
  6. **Vastaus.** $\Delta x={{a}}\,\text{mA}$. Virheraja pyöristetään yhteen merkitsevään numeroon kuten virhearvio.
  7. **Järkevyys.** Virheraja on paljon pienempi kuin lukema.
- Virhepalautteet:
  - `virta-prosentti`: Numeroiden osa puuttuu: lisää myös näytön askeleet.
  - `virta-numerot`: Prosenttiosa puuttuu: laske myös osuus lukemasta.

**English: esimerkki.** A multimeter measures a current on the range $200\,\text{mA}$. The reading is $59.4\,\text{mA}$ and the resolution of the range (the smallest step of the display) is $0.1\,\text{mA}$. The maker gives the error limit as $\pm(1.0\,\%+2\ \text{digits})$. What is the error limit of the reading? → **0.8 mA**

- Tilanne: A multimeter measures a current on the range $200\,\text{mA}$. The reading is ${{I}}\,\text{mA}$ and the resolution of the range (the smallest step of the display) is ${{r}}\,\text{mA}$. The maker gives the error limit as $\pm({{p}}\,\%+2\ \text{digits})$.
- Kysymys: What is the error limit of the reading?
- Ratkaisu:
  1. **Given and asked.** Given: the reading ${{I}}\,\text{mA}$, the resolution ${{r}}\,\text{mA}$ and the error limit $\pm({{p}}\,\%+2\ \text{digits})$. Asked: the error limit.
  2. **Principle.** The error limit is a percentage of the reading plus a few smallest steps of the display.
  3. **Formula.** $\Delta x=p\cdot x+2\cdot r$, where $x$ is the reading.
  4. **Conversion.** Write the percentage as a decimal.
  5. **Substitution.** $\Delta x={{p}}\,\%\cdot {{I}}\,\text{mA}+2\cdot {{r}}\,\text{mA}$
  6. **Answer.** $\Delta x={{a}}\,\text{mA}$. The error limit is rounded to one significant figure, like an error estimate.
  7. **Check.** The error limit is much smaller than the reading.
- Virhepalautteet:
  - `virta-prosentti`: The digit part is missing: add the steps of the display too.
  - `virta-numerot`: The percentage part is missing: add the share of the reading too.

**Selkosuomi: esimerkki.** Mitataan virta yleismittarilla. Mittarin alue on $200\,\text{mA}$. Lukema on $59{,}4\,\text{mA}$. Näytön pienin askel (resoluutio) on $0{,}1\,\text{mA}$. Virheraja on $\pm(1{,}0\,\%+2\ \text{numeroa})$. Kuinka suuri lukeman virheraja on? → **0{,}8 mA**

- Tilanne: Mitataan virta yleismittarilla. Mittarin alue on $200\,\text{mA}$. Lukema on ${{I}}\,\text{mA}$. Näytön pienin askel (resoluutio) on ${{r}}\,\text{mA}$. Virheraja on $\pm({{p}}\,\%+2\ \text{numeroa})$.
- Kysymys: Kuinka suuri lukeman virheraja on?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: lukema ${{I}}\,\text{mA}$, askel ${{r}}\,\text{mA}$ ja virheraja $\pm({{p}}\,\%+2\ \text{numeroa})$. Kysytään: virheraja.
  2. **Idea.** Virheraja kertoo, kuinka paljon lukema voi poiketa oikeasta arvosta. Siinä on prosenttiosa ja näytön askeleita.
  3. **Kaava.** $\Delta x=p\cdot x+2\cdot r$, missä $x$ on lukema.
  4. **Yksiköt.** Kirjoita prosentti desimaalilukuna.
  5. **Sijoita.** $\Delta x={{p}}\,\%\cdot {{I}}\,\text{mA}+2\cdot {{r}}\,\text{mA}$
  6. **Vastaus.** $\Delta x={{a}}\,\text{mA}$. Virheraja pyöristetään yhteen merkitsevään numeroon.
  7. **Tarkista.** Virheraja on paljon pienempi kuin lukema.
- Virhepalautteet:
  - `virta-prosentti`: Lisää myös näytön askeleet.
  - `virta-numerot`: Laske myös prosenttiosa lukemasta.

## 3. Latausaika (fy6-16)

Suomi: Latausaika · English: Charging time · Selkosuomi: Latausaika

### Variantti `aika`

**Suomi: esimerkki.** Sähköauton akkuun ladataan kotipistorasiasta energiaa $30{,}0\,\text{kWh}$. Verkosta otettu teho on $2{,}30\,\text{kW}$ ja latauksen hyötysuhde $85\,\%$. Kuinka monta tuntia lataus kestää? Teho oletetaan vakioksi. → **15 h**

- Tilanne: (pistorasia) Sähköauton akkuun ladataan kotipistorasiasta energiaa ${{W}}\,\text{kWh}$. Verkosta otettu teho on ${{P}}\,\text{kW}$ ja latauksen hyötysuhde ${{eta}}\,\%$. / (kolme) Sähköauton akkuun ladataan latausasemalta energiaa ${{W}}\,\text{kWh}$. Verkosta otettu teho on ${{P}}\,\text{kW}$ ja latauksen hyötysuhde ${{eta}}\,\%$. / (asema) Sähköauton akkuun ladataan nopeammalta latausasemalta energiaa ${{W}}\,\text{kWh}$. Verkosta otettu teho on ${{P}}\,\text{kW}$ ja latauksen hyötysuhde ${{eta}}\,\%$.
- Kysymys: Kuinka monta tuntia lataus kestää? Teho oletetaan vakioksi.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $W_\text{akku}={{W}}\,\text{kWh}$, $P={{P}}\,\text{kW}$ ja $\eta={{eta}}\,\%$. Kysytty: aika $t$.
  2. **Periaate.** Hyötysuhde kertoo, mikä osa verkosta otetusta energiasta päätyy akkuun. Verkosta otetaan siis enemmän kuin akkuun menee.
  3. **Kaava.** $\eta=\dfrac{W_\text{akku}}{W_\text{verkko}}$ ja $W_\text{verkko}=Pt$, joten $t=\dfrac{W_\text{akku}}{\eta P}$.
  4. **Muunnos.** Prosentti kirjoitetaan desimaalilukuna.
  5. **Sijoitus.** $t=\dfrac{ {{W}}\,\text{kWh} }{ {{eta}}\,\%\cdot {{P}}\,\text{kW} }$
  6. **Vastaus.** $t={{a}}\,\text{h}$. Hyötysuhteessa on kaksi merkitsevää numeroa, joten vastauksessa on kaksi.
  7. **Järkevyys.** $\text{kWh}:\text{kW}=\text{h}$. Hyötysuhteen takia aika on pidempi kuin $W:P$.
- Virhepalautteet:
  - `aika-ei-hyotysuhdetta`: Hyötysuhde puuttuu: akkuun menee vain osa verkosta otetusta energiasta.
  - `aika-kerto`: Hyötysuhteella on kerrottu, kun sillä pitää jakaa: verkosta otetaan enemmän kuin akkuun menee.

**English: esimerkki.** Energy $30.0\,\text{kWh}$ is charged into an electric car's battery from a household socket. The power taken from the grid is $2.30\,\text{kW}$ and the efficiency of charging is $85\,\%$. How many hours does the charging take? Assume the power stays constant. → **15 h**

- Tilanne: (pistorasia) Energy ${{W}}\,\text{kWh}$ is charged into an electric car's battery from a household socket. The power taken from the grid is ${{P}}\,\text{kW}$ and the efficiency of charging is ${{eta}}\,\%$. / (kolme) Energy ${{W}}\,\text{kWh}$ is charged into an electric car's battery from a charging station. The power taken from the grid is ${{P}}\,\text{kW}$ and the efficiency of charging is ${{eta}}\,\%$. / (asema) Energy ${{W}}\,\text{kWh}$ is charged into an electric car's battery from a faster charging station. The power taken from the grid is ${{P}}\,\text{kW}$ and the efficiency of charging is ${{eta}}\,\%$.
- Kysymys: How many hours does the charging take? Assume the power stays constant.
- Ratkaisu:
  1. **Given and asked.** Given: $W_\text{battery}={{W}}\,\text{kWh}$, $P={{P}}\,\text{kW}$ and $\eta={{eta}}\,\%$. Asked: the time $t$.
  2. **Principle.** The efficiency tells which part of the energy from the grid ends up in the battery. So more is taken from the grid than goes into the battery.
  3. **Formula.** $\eta=\dfrac{W_\text{battery}}{W_\text{grid}}$ and $W_\text{grid}=Pt$, so $t=\dfrac{W_\text{battery}}{\eta P}$.
  4. **Conversion.** Write the percentage as a decimal.
  5. **Substitution.** $t=\dfrac{ {{W}}\,\text{kWh} }{ {{eta}}\,\%\cdot {{P}}\,\text{kW} }$
  6. **Answer.** $t={{a}}\,\text{h}$. The efficiency has two significant figures, so the answer has two.
  7. **Check.** $\text{kWh}:\text{kW}=\text{h}$. Because of the efficiency the time is longer than $W:P$.
- Virhepalautteet:
  - `aika-ei-hyotysuhdetta`: The efficiency is missing: only part of the energy from the grid goes into the battery.
  - `aika-kerto`: You multiplied by the efficiency instead of dividing by it: more is taken from the grid than goes into the battery.

**Selkosuomi: esimerkki.** Sähköauton akkuun ladataan kotipistorasiasta energiaa $30{,}0\,\text{kWh}$. Laturi ottaa verkosta tehon $2{,}30\,\text{kW}$. Hyötysuhde on $85\,\%$. Kuinka monta tuntia lataus kestää? Teho pysyy samana. → **15 h**

- Tilanne: (pistorasia) Sähköauton akkuun ladataan kotipistorasiasta energiaa ${{W}}\,\text{kWh}$. Laturi ottaa verkosta tehon ${{P}}\,\text{kW}$. Hyötysuhde on ${{eta}}\,\%$. / (kolme) Sähköauton akkuun ladataan latausasemalta energiaa ${{W}}\,\text{kWh}$. Laturi ottaa verkosta tehon ${{P}}\,\text{kW}$. Hyötysuhde on ${{eta}}\,\%$. / (asema) Sähköauton akkuun ladataan nopeammalta latausasemalta energiaa ${{W}}\,\text{kWh}$. Laturi ottaa verkosta tehon ${{P}}\,\text{kW}$. Hyötysuhde on ${{eta}}\,\%$.
- Kysymys: Kuinka monta tuntia lataus kestää? Teho pysyy samana.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $W_\text{akku}={{W}}\,\text{kWh}$, $P={{P}}\,\text{kW}$ ja $\eta={{eta}}\,\%$. Kysytään: aika $t$.
  2. **Idea.** Hyötysuhde kertoo, kuinka suuri osa energiasta menee akkuun. Verkosta otetaan enemmän energiaa kuin akkuun menee.
  3. **Kaava.** $\eta=\dfrac{W_\text{akku}}{W_\text{verkko}}$ ja $W_\text{verkko}=Pt$, joten $t=\dfrac{W_\text{akku}}{\eta P}$.
  4. **Yksiköt.** Kirjoita prosentti desimaalilukuna.
  5. **Sijoita.** $t=\dfrac{ {{W}}\,\text{kWh} }{ {{eta}}\,\%\cdot {{P}}\,\text{kW} }$
  6. **Vastaus.** $t={{a}}\,\text{h}$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** $\text{kWh}:\text{kW}=\text{h}$. Hyötysuhteen takia aika on pidempi kuin $W:P$.
- Virhepalautteet:
  - `aika-ei-hyotysuhdetta`: Muista hyötysuhde. Vain osa energiasta menee akkuun.
  - `aika-kerto`: Jaa hyötysuhteella, älä kerro.

### Variantti `energia`

**Suomi: esimerkki.** Sähköautoa ladataan kotipistorasiasta $8{,}00\,\text{h}$. Verkosta otettu teho on $2{,}30\,\text{kW}$ ja hyötysuhde $85\,\%$. Kuinka paljon energiaa akkuun varastoituu? Teho oletetaan vakioksi. → **16 kWh**

- Tilanne: (pistorasia) Sähköautoa ladataan kotipistorasiasta ${{t}}\,\text{h}$. Verkosta otettu teho on ${{P}}\,\text{kW}$ ja hyötysuhde ${{eta}}\,\%$. / (kolme) Sähköautoa ladataan latausasemalta ${{t}}\,\text{h}$. Verkosta otettu teho on ${{P}}\,\text{kW}$ ja hyötysuhde ${{eta}}\,\%$. / (asema) Sähköautoa ladataan nopeammalta latausasemalta ${{t}}\,\text{h}$. Verkosta otettu teho on ${{P}}\,\text{kW}$ ja hyötysuhde ${{eta}}\,\%$.
- Kysymys: Kuinka paljon energiaa akkuun varastoituu? Teho oletetaan vakioksi.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $t={{t}}\,\text{h}$, $P={{P}}\,\text{kW}$ ja $\eta={{eta}}\,\%$. Kysytty: akkuun varastoitunut energia.
  2. **Periaate.** Verkosta otettu energia on teho kertaa aika, ja siitä akkuun päätyy hyötysuhteen verran.
  3. **Kaava.** $W_\text{akku}=\eta Pt$
  4. **Muunnos.** Prosentti kirjoitetaan desimaalilukuna.
  5. **Sijoitus.** $W_\text{akku}={{eta}}\,\%\cdot {{P}}\,\text{kW}\cdot {{t}}\,\text{h}$
  6. **Vastaus.** $W_\text{akku}={{a}}\,\text{kWh}$. Hyötysuhteessa on kaksi merkitsevää numeroa, joten vastauksessa on kaksi.
  7. **Järkevyys.** Akkuun päätyy vähemmän kuin verkosta otetaan.
- Virhepalautteet:
  - `energia-ei-hyotysuhdetta`: Laskit verkosta otetun energian. Akkuun päätyy siitä vain hyötysuhteen osa.
  - `energia-jako`: Hyötysuhteella on jaettu, kun sillä pitää kertoa.

**English: esimerkki.** An electric car is charged from a household socket for $8.00\,\text{h}$. The power taken from the grid is $2.30\,\text{kW}$ and the efficiency is $85\,\%$. How much energy is stored in the battery? Assume the power stays constant. → **16 kWh**

- Tilanne: (pistorasia) An electric car is charged from a household socket for ${{t}}\,\text{h}$. The power taken from the grid is ${{P}}\,\text{kW}$ and the efficiency is ${{eta}}\,\%$. / (kolme) An electric car is charged from a charging station for ${{t}}\,\text{h}$. The power taken from the grid is ${{P}}\,\text{kW}$ and the efficiency is ${{eta}}\,\%$. / (asema) An electric car is charged from a faster charging station for ${{t}}\,\text{h}$. The power taken from the grid is ${{P}}\,\text{kW}$ and the efficiency is ${{eta}}\,\%$.
- Kysymys: How much energy is stored in the battery? Assume the power stays constant.
- Ratkaisu:
  1. **Given and asked.** Given: $t={{t}}\,\text{h}$, $P={{P}}\,\text{kW}$ and $\eta={{eta}}\,\%$. Asked: the energy stored in the battery.
  2. **Principle.** The energy from the grid is power times time, and the efficiency tells how much of it reaches the battery.
  3. **Formula.** $W_\text{battery}=\eta Pt$
  4. **Conversion.** Write the percentage as a decimal.
  5. **Substitution.** $W_\text{battery}={{eta}}\,\%\cdot {{P}}\,\text{kW}\cdot {{t}}\,\text{h}$
  6. **Answer.** $W_\text{battery}={{a}}\,\text{kWh}$. The efficiency has two significant figures, so the answer has two.
  7. **Check.** Less goes into the battery than is taken from the grid.
- Virhepalautteet:
  - `energia-ei-hyotysuhdetta`: You calculated the energy from the grid. Only the efficiency's share reaches the battery.
  - `energia-jako`: You divided by the efficiency instead of multiplying.

**Selkosuomi: esimerkki.** Sähköautoa ladataan kotipistorasiasta $8{,}00\,\text{h}$. Verkosta otetaan teho $2{,}30\,\text{kW}$. Hyötysuhde on $85\,\%$. Kuinka paljon energiaa menee akkuun? Teho pysyy samana. → **16 kWh**

- Tilanne: (pistorasia) Sähköautoa ladataan kotipistorasiasta ${{t}}\,\text{h}$. Verkosta otetaan teho ${{P}}\,\text{kW}$. Hyötysuhde on ${{eta}}\,\%$. / (kolme) Sähköautoa ladataan latausasemalta ${{t}}\,\text{h}$. Verkosta otetaan teho ${{P}}\,\text{kW}$. Hyötysuhde on ${{eta}}\,\%$. / (asema) Sähköautoa ladataan nopeammalta latausasemalta ${{t}}\,\text{h}$. Verkosta otetaan teho ${{P}}\,\text{kW}$. Hyötysuhde on ${{eta}}\,\%$.
- Kysymys: Kuinka paljon energiaa menee akkuun? Teho pysyy samana.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $t={{t}}\,\text{h}$, $P={{P}}\,\text{kW}$ ja $\eta={{eta}}\,\%$. Kysytään: akkuun menevä energia.
  2. **Idea.** Verkosta saatu energia on teho kertaa aika. Vain osa siitä menee akkuun.
  3. **Kaava.** $W_\text{akku}=\eta Pt$
  4. **Yksiköt.** Kirjoita prosentti desimaalilukuna.
  5. **Sijoita.** $W_\text{akku}={{eta}}\,\%\cdot {{P}}\,\text{kW}\cdot {{t}}\,\text{h}$
  6. **Vastaus.** $W_\text{akku}={{a}}\,\text{kWh}$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** Akkuun menee vähemmän kuin verkosta otetaan.
- Virhepalautteet:
  - `energia-ei-hyotysuhdetta`: Tämä on verkosta otettu energia. Kerro vielä hyötysuhteella.
  - `energia-jako`: Kerro hyötysuhteella, älä jaa.

## 4. Coulombin voiman muuttuminen (fy6-10)

Suomi: Coulombin voiman muuttuminen · English: How the Coulomb force changes · Selkosuomi: Coulombin voiman muuttuminen

### Variantti `etaisyys`

**Suomi: esimerkki.** Kahden pienen varatun pallon välinen sähköinen voima on $4{,}50\,\text{mN}$, kun etäisyys on $3{,}0\,\text{cm}$. Etäisyys muutetaan arvoon $6{,}0\,\text{cm}$, eivätkä varaukset muutu. Kuinka suuri voima on nyt? → **1{,}1 mN**

- Tilanne: Kahden pienen varatun pallon välinen sähköinen voima on ${{F}}\,\text{mN}$, kun etäisyys on ${{r1}}\,\text{cm}$. Etäisyys muutetaan arvoon ${{r2}}\,\text{cm}$, eivätkä varaukset muutu.
- Kysymys: Kuinka suuri voima on nyt?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $F_1={{F}}\,\text{mN}$, $r_1={{r1}}\,\text{cm}$ ja $r_2={{r2}}\,\text{cm}$. Kysytty: $F_2$.
  2. **Periaate.** Coulombin lain mukaan voima on kääntäen verrannollinen etäisyyden neliöön.
  3. **Kaava.** $F=k\dfrac{\lvert q_1q_2\rvert}{r^2}$, joten $\dfrac{F_2}{F_1}=\left(\dfrac{r_1}{r_2}\right)^2$.
  4. **Muunnos.** Etäisyyksien suhteessa yksiköt supistuvat.
  5. **Sijoitus.** $F_2={{F}}\,\text{mN}\cdot\left(\dfrac{ {{r1}}\,\text{cm} }{ {{r2}}\,\text{cm} }\right)^2$
  6. **Vastaus.** $F_2={{a}}\,\text{mN}$. Etäisyyksissä on kaksi merkitsevää numeroa.
  7. **Järkevyys.** Kun etäisyys kasvaa, voima pienenee, ja päinvastoin.
- Virhepalautteet:
  - `etaisyys-lineaarinen`: Voima ei ole kääntäen verrannollinen etäisyyteen vaan sen neliöön.
  - `etaisyys-vaarin`: Suhde on väärin päin: kun etäisyys kasvaa, voima pienenee.

**English: esimerkki.** The electric force between two small charged balls is $4.50\,\text{mN}$ when they are $3.0\,\text{cm}$ apart. The distance is changed to $6.0\,\text{cm}$ and the charges stay the same. What is the force now? → **1.1 mN**

- Tilanne: The electric force between two small charged balls is ${{F}}\,\text{mN}$ when they are ${{r1}}\,\text{cm}$ apart. The distance is changed to ${{r2}}\,\text{cm}$ and the charges stay the same.
- Kysymys: What is the force now?
- Ratkaisu:
  1. **Given and asked.** Given: $F_1={{F}}\,\text{mN}$, $r_1={{r1}}\,\text{cm}$ and $r_2={{r2}}\,\text{cm}$. Asked: $F_2$.
  2. **Principle.** By Coulomb's law the force is inversely proportional to the square of the distance.
  3. **Formula.** $F=k\dfrac{\lvert q_1q_2\rvert}{r^2}$, so $\dfrac{F_2}{F_1}=\left(\dfrac{r_1}{r_2}\right)^2$.
  4. **Conversion.** The units cancel in the ratio of the distances.
  5. **Substitution.** $F_2={{F}}\,\text{mN}\cdot\left(\dfrac{ {{r1}}\,\text{cm} }{ {{r2}}\,\text{cm} }\right)^2$
  6. **Answer.** $F_2={{a}}\,\text{mN}$. The distances have two significant figures.
  7. **Check.** When the distance grows the force falls, and the other way round.
- Virhepalautteet:
  - `etaisyys-lineaarinen`: The force is not inversely proportional to the distance but to its square.
  - `etaisyys-vaarin`: The ratio is the wrong way round: when the distance grows, the force falls.

**Selkosuomi: esimerkki.** Kaksi pientä varattua palloa on $3{,}0\,\text{cm}$ päässä toisistaan. Niiden välinen voima on $4{,}50\,\text{mN}$. Sitten etäisyys on $6{,}0\,\text{cm}$. Varaukset eivät muutu. Kuinka suuri voima on nyt? → **1{,}1 mN**

- Tilanne: Kaksi pientä varattua palloa on ${{r1}}\,\text{cm}$ päässä toisistaan. Niiden välinen voima on ${{F}}\,\text{mN}$. Sitten etäisyys on ${{r2}}\,\text{cm}$. Varaukset eivät muutu.
- Kysymys: Kuinka suuri voima on nyt?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $F_1={{F}}\,\text{mN}$, $r_1={{r1}}\,\text{cm}$ ja $r_2={{r2}}\,\text{cm}$. Kysytään: $F_2$.
  2. **Idea.** Voima pienenee nopeasti, kun etäisyys kasvaa: kaksinkertainen etäisyys antaa neljäsosan voimasta.
  3. **Kaava.** $F=k\dfrac{\lvert q_1q_2\rvert}{r^2}$, joten $\dfrac{F_2}{F_1}=\left(\dfrac{r_1}{r_2}\right)^2$.
  4. **Yksiköt.** Etäisyyksien yksiköt supistuvat pois.
  5. **Sijoita.** $F_2={{F}}\,\text{mN}\cdot\left(\dfrac{ {{r1}}\,\text{cm} }{ {{r2}}\,\text{cm} }\right)^2$
  6. **Vastaus.** $F_2={{a}}\,\text{mN}$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** Pidempi etäisyys antaa pienemmän voiman.
- Virhepalautteet:
  - `etaisyys-lineaarinen`: Korota etäisyyksien suhde toiseen potenssiin.
  - `etaisyys-vaarin`: Suhde on väärin päin: $r_1:r_2$.

### Variantti `varaukset`

**Suomi: esimerkki.** Kahden pienen varatun pallon välinen sähköinen voima on $4{,}50\,\text{mN}$. Toisen pallon varaus kerrotaan luvulla $2{,}0$ ja toisen luvulla $3{,}0$. Etäisyys ei muutu. Kuinka suuri voima on nyt? → **27 mN**

- Tilanne: Kahden pienen varatun pallon välinen sähköinen voima on ${{F}}\,\text{mN}$. Toisen pallon varaus kerrotaan luvulla ${{k1}}$ ja toisen luvulla ${{k2}}$. Etäisyys ei muutu.
- Kysymys: Kuinka suuri voima on nyt?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $F_1={{F}}\,\text{mN}$ ja varausten kertoimet ${{k1}}$ ja ${{k2}}$. Kysytty: $F_2$.
  2. **Periaate.** Coulombin lain mukaan voima on suoraan verrannollinen varausten tuloon.
  3. **Kaava.** $F=k\dfrac{\lvert q_1q_2\rvert}{r^2}$, joten $F_2=a_1a_2F_1$, missä $a_1$ ja $a_2$ ovat varausten kertoimet.
  4. **Muunnos.** Yksikkömuunnoksia ei tarvita.
  5. **Sijoitus.** $F_2={{k1}}\cdot {{k2}}\cdot {{F}}\,\text{mN}$
  6. **Vastaus.** $F_2={{a}}\,\text{mN}$. Kertoimissa on kaksi merkitsevää numeroa.
  7. **Järkevyys.** Molemmat kertoimet ovat yli yksi, joten voima kasvaa.
- Virhepalautteet:
  - `varaukset-summa`: Kertoimet on laskettu yhteen. Voima on verrannollinen varausten tuloon, joten kertoimet kerrotaan.
  - `varaukset-yksi`: Vain yksi varaus on huomioitu. Molemmat varaukset muuttuvat.

**English: esimerkki.** The electric force between two small charged balls is $4.50\,\text{mN}$. The charge of one ball is multiplied by $2.0$ and that of the other by $3.0$. The distance does not change. What is the force now? → **27 mN**

- Tilanne: The electric force between two small charged balls is ${{F}}\,\text{mN}$. The charge of one ball is multiplied by ${{k1}}$ and that of the other by ${{k2}}$. The distance does not change.
- Kysymys: What is the force now?
- Ratkaisu:
  1. **Given and asked.** Given: $F_1={{F}}\,\text{mN}$ and the factors of the charges ${{k1}}$ and ${{k2}}$. Asked: $F_2$.
  2. **Principle.** By Coulomb's law the force is directly proportional to the product of the charges.
  3. **Formula.** $F=k\dfrac{\lvert q_1q_2\rvert}{r^2}$, so $F_2=a_1a_2F_1$, where $a_1$ and $a_2$ are the factors of the charges.
  4. **Conversion.** No unit conversions are needed.
  5. **Substitution.** $F_2={{k1}}\cdot {{k2}}\cdot {{F}}\,\text{mN}$
  6. **Answer.** $F_2={{a}}\,\text{mN}$. The factors have two significant figures.
  7. **Check.** Both factors are above one, so the force grows.
- Virhepalautteet:
  - `varaukset-summa`: The factors were added. The force is proportional to the product of the charges, so the factors are multiplied.
  - `varaukset-yksi`: Only one charge was taken into account. Both charges change.

**Selkosuomi: esimerkki.** Kahden pienen varatun pallon välinen voima on $4{,}50\,\text{mN}$. Ensimmäisen pallon varaus kerrotaan luvulla $2{,}0$. Toisen pallon varaus kerrotaan luvulla $3{,}0$. Etäisyys ei muutu. Kuinka suuri voima on nyt? → **27 mN**

- Tilanne: Kahden pienen varatun pallon välinen voima on ${{F}}\,\text{mN}$. Ensimmäisen pallon varaus kerrotaan luvulla ${{k1}}$. Toisen pallon varaus kerrotaan luvulla ${{k2}}$. Etäisyys ei muutu.
- Kysymys: Kuinka suuri voima on nyt?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $F_1={{F}}\,\text{mN}$ ja kertoimet ${{k1}}$ ja ${{k2}}$. Kysytään: $F_2$.
  2. **Idea.** Kun varaus kasvaa, voima kasvaa samassa suhteessa.
  3. **Kaava.** $F=k\dfrac{\lvert q_1q_2\rvert}{r^2}$, joten $F_2=a_1a_2F_1$, missä $a_1$ ja $a_2$ ovat varausten kertoimet.
  4. **Yksiköt.** Muunnoksia ei tarvita.
  5. **Sijoita.** $F_2={{k1}}\cdot {{k2}}\cdot {{F}}\,\text{mN}$
  6. **Vastaus.** $F_2={{a}}\,\text{mN}$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** Voima on suurempi kuin ennen.
- Virhepalautteet:
  - `varaukset-summa`: Kerro kertoimet, älä laske niitä yhteen.
  - `varaukset-yksi`: Molemmat varaukset muuttuvat.

## 5. Potentiaali ja jännite sarjapiirissä (fy6-5)

Suomi: Potentiaali ja jännite sarjapiirissä · English: Potential and voltage in a series circuit · Selkosuomi: Potentiaali sarjapiirissä

![Kytkentäkaavio: jännitelähde, jonka plusnapa on kohdassa A, ja sarjassa vastukset R1 ja R2. Kohta B on vastusten välissä ja kohta F miinusnavan puolella.](../../../assets/pics/fy6/rutiini-potentiaali.png)

### Variantti `potentiaali`

**Suomi: esimerkki.** Lähteen jännite on $9{,}00\,\text{V}$, $R_1=20{,}0\,\Omega$ ja $R_2=10{,}0\,\Omega$. Kohdan $F$ potentiaali on nolla. Mikä on kohdan $B$ potentiaali? → **3{,}00 V**

- Tilanne: Lähteen jännite on ${{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$ ja $R_2={{r2}}\,\Omega$. Kohdan $F$ potentiaali on nolla.
- Kysymys: Mikä on kohdan $B$ potentiaali?
- Kuvan vaihtoteksti: Kytkentäkaavio: jännitelähde, jonka plusnapa on kohdassa A, ja sarjassa vastukset R1 ja R2. Kohta B on vastusten välissä ja kohta F miinusnavan puolella.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $V_F=0$. Kysytty: $V_B$.
  2. **Periaate.** Sarjapiirissä kummankin vastuksen läpi kulkee sama virta, ja jännitteet yhdessä ovat lähteen jännite.
  3. **Kaava.** $I=\dfrac{U}{R_1+R_2}$ ja $V_B=R_2I$.
  4. **Muunnos.** Yksikkömuunnoksia ei tarvita.
  5. **Sijoitus.** $V_B=R_2I=\dfrac{ {{r2}}\,\Omega\cdot {{U}}\,\text{V} }{ {{r1}}\,\Omega+{{r2}}\,\Omega }$
  6. **Vastaus.** Vastaus on ${{a}}\,\text{V}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Vastauksen täytyy olla nollan ja lähteen jännitteen välillä.
- Virhepalautteet:
  - `potentiaali-toinen`: Laskit vastuksen $R_1$ jännitteen. Kohdan $B$ ja nollakohdan $F$ välissä on $R_2$.

**English: esimerkki.** The voltage of the source is $9.00\,\text{V}$, $R_1=20.0\,\Omega$ and $R_2=10.0\,\Omega$. The potential at point $F$ is zero. What is the potential at point $B$? → **3.00 V**

- Tilanne: The voltage of the source is ${{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$ and $R_2={{r2}}\,\Omega$. The potential at point $F$ is zero.
- Kysymys: What is the potential at point $B$?
- Kuvan vaihtoteksti: Circuit diagram: a voltage source with its plus terminal at point A, and resistors R1 and R2 in series. Point B is between the resistors and point F on the minus side.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ and $V_F=0$. Asked: $V_B$.
  2. **Principle.** In a series circuit the same current flows through both resistors, and their voltages add up to the voltage of the source.
  3. **Formula.** $I=\dfrac{U}{R_1+R_2}$ and $V_B=R_2I$.
  4. **Conversion.** No unit conversions are needed.
  5. **Substitution.** $V_B=R_2I=\dfrac{ {{r2}}\,\Omega\cdot {{U}}\,\text{V} }{ {{r1}}\,\Omega+{{r2}}\,\Omega }$
  6. **Answer.** The answer is ${{a}}\,\text{V}$. The data give the answer {{sn}} significant figures.
  7. **Check.** The answer has to be between zero and the voltage of the source.
- Virhepalautteet:
  - `potentiaali-toinen`: You calculated the voltage of $R_1$. Between point $B$ and the zero point $F$ there is $R_2$.

**Selkosuomi: esimerkki.** Lähteen jännite on $9{,}00\,\text{V}$. Vastukset ovat $R_1=20{,}0\,\Omega$ ja $R_2=10{,}0\,\Omega$. Kohdan $F$ potentiaali on nolla. Mikä on kohdan $B$ potentiaali? → **3{,}00 V**

- Tilanne: Lähteen jännite on ${{U}}\,\text{V}$. Vastukset ovat $R_1={{r1}}\,\Omega$ ja $R_2={{r2}}\,\Omega$. Kohdan $F$ potentiaali on nolla.
- Kysymys: Mikä on kohdan $B$ potentiaali?
- Kuvan vaihtoteksti: Piirikaavio. Lähteen plusnapa on kohdassa A. Vastukset R1 ja R2 ovat sarjassa. Kohta B on vastusten välissä. Kohta F on miinusnavan puolella.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $V_F=0$. Kysytään: $V_B$.
  2. **Idea.** Sama virta kulkee molempien vastusten läpi. Vastusten jännitteet ovat yhdessä lähteen jännite.
  3. **Kaava.** $I=\dfrac{U}{R_1+R_2}$ ja $V_B=R_2I$.
  4. **Yksiköt.** Muunnoksia ei tarvita.
  5. **Sijoita.** $V_B=R_2I=\dfrac{ {{r2}}\,\Omega\cdot {{U}}\,\text{V} }{ {{r1}}\,\Omega+{{r2}}\,\Omega }$
  6. **Vastaus.** Vastaus on ${{a}}\,\text{V}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Vastaus on suurempi kuin nolla ja pienempi kuin lähteen jännite.
- Virhepalautteet:
  - `potentiaali-toinen`: Laskit $R_1$:n jännitteen. $B$:n ja $F$:n välissä on $R_2$.

### Variantti `jannite`

**Suomi: esimerkki.** Lähteen jännite on $9{,}00\,\text{V}$, $R_1=20{,}0\,\Omega$ ja $R_2=10{,}0\,\Omega$. Kohdan $F$ potentiaali on nolla. Kuinka suuri jännite on vastuksen $R_1$ päiden välillä? → **6{,}00 V**

- Tilanne: Lähteen jännite on ${{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$ ja $R_2={{r2}}\,\Omega$. Kohdan $F$ potentiaali on nolla.
- Kysymys: Kuinka suuri jännite on vastuksen $R_1$ päiden välillä?
- Kuvan vaihtoteksti: Kytkentäkaavio: jännitelähde, jonka plusnapa on kohdassa A, ja sarjassa vastukset R1 ja R2. Kohta B on vastusten välissä ja kohta F miinusnavan puolella.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $V_F=0$. Kysytty: $U_1$.
  2. **Periaate.** Sarjapiirissä kummankin vastuksen läpi kulkee sama virta, ja jännitteet yhdessä ovat lähteen jännite.
  3. **Kaava.** $I=\dfrac{U}{R_1+R_2}$ ja $U_1=R_1I$.
  4. **Muunnos.** Yksikkömuunnoksia ei tarvita.
  5. **Sijoitus.** $U_1=R_1I=\dfrac{ {{r1}}\,\Omega\cdot {{U}}\,\text{V} }{ {{r1}}\,\Omega+{{r2}}\,\Omega }$
  6. **Vastaus.** Vastaus on ${{a}}\,\text{V}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Vastauksen täytyy olla nollan ja lähteen jännitteen välillä.
- Virhepalautteet:
  - `jannite-toinen`: Laskit vastuksen $R_2$ jännitteen. Kysytään vastusta $R_1$.

**English: esimerkki.** The voltage of the source is $9.00\,\text{V}$, $R_1=20.0\,\Omega$ and $R_2=10.0\,\Omega$. The potential at point $F$ is zero. What is the voltage across resistor $R_1$? → **6.00 V**

- Tilanne: The voltage of the source is ${{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$ and $R_2={{r2}}\,\Omega$. The potential at point $F$ is zero.
- Kysymys: What is the voltage across resistor $R_1$?
- Kuvan vaihtoteksti: Circuit diagram: a voltage source with its plus terminal at point A, and resistors R1 and R2 in series. Point B is between the resistors and point F on the minus side.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ and $V_F=0$. Asked: $U_1$.
  2. **Principle.** In a series circuit the same current flows through both resistors, and their voltages add up to the voltage of the source.
  3. **Formula.** $I=\dfrac{U}{R_1+R_2}$ and $U_1=R_1I$.
  4. **Conversion.** No unit conversions are needed.
  5. **Substitution.** $U_1=R_1I=\dfrac{ {{r1}}\,\Omega\cdot {{U}}\,\text{V} }{ {{r1}}\,\Omega+{{r2}}\,\Omega }$
  6. **Answer.** The answer is ${{a}}\,\text{V}$. The data give the answer {{sn}} significant figures.
  7. **Check.** The answer has to be between zero and the voltage of the source.
- Virhepalautteet:
  - `jannite-toinen`: You calculated the voltage of $R_2$. The question is about $R_1$.

**Selkosuomi: esimerkki.** Lähteen jännite on $9{,}00\,\text{V}$. Vastukset ovat $R_1=20{,}0\,\Omega$ ja $R_2=10{,}0\,\Omega$. Kohdan $F$ potentiaali on nolla. Kuinka suuri jännite on vastuksessa $R_1$? → **6{,}00 V**

- Tilanne: Lähteen jännite on ${{U}}\,\text{V}$. Vastukset ovat $R_1={{r1}}\,\Omega$ ja $R_2={{r2}}\,\Omega$. Kohdan $F$ potentiaali on nolla.
- Kysymys: Kuinka suuri jännite on vastuksessa $R_1$?
- Kuvan vaihtoteksti: Piirikaavio. Lähteen plusnapa on kohdassa A. Vastukset R1 ja R2 ovat sarjassa. Kohta B on vastusten välissä. Kohta F on miinusnavan puolella.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $V_F=0$. Kysytään: $U_1$.
  2. **Idea.** Sama virta kulkee molempien vastusten läpi. Vastusten jännitteet ovat yhdessä lähteen jännite.
  3. **Kaava.** $I=\dfrac{U}{R_1+R_2}$ ja $U_1=R_1I$.
  4. **Yksiköt.** Muunnoksia ei tarvita.
  5. **Sijoita.** $U_1=R_1I=\dfrac{ {{r1}}\,\Omega\cdot {{U}}\,\text{V} }{ {{r1}}\,\Omega+{{r2}}\,\Omega }$
  6. **Vastaus.** Vastaus on ${{a}}\,\text{V}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Vastaus on suurempi kuin nolla ja pienempi kuin lähteen jännite.
- Virhepalautteet:
  - `jannite-toinen`: Tämä on $R_2$:n jännite. Kysytään $R_1$:tä.

## 6. Kuormitettu paristo (fy6-8)

Suomi: Kuormitettu paristo · English: A battery with a load · Selkosuomi: Kuormitettu paristo

![Kytkentäkaavio: katkoviivalla rajattu paristo, jossa on lähdejännite E ja sisäinen resistanssi Rs sarjassa, sekä pariston napoihin kytketty kuormavastus R.](../../../assets/pics/fy6/rutiini-paristo.png)

### Variantti `virta`

**Suomi: esimerkki.** AA-pariston lähdejännite on $1{,}50\,\text{V}$ ja sisäinen resistanssi $0{,}30\,\Omega$. Paristoon kytketään vastus $4{,}00\,\Omega$. Kuinka suuri virta paristosta otetaan? Vastaa ampeereina. → **0{,}35 A**

- Tilanne: (aa) AA-pariston lähdejännite on ${{E}}\,\text{V}$ ja sisäinen resistanssi ${{rs}}\,\Omega$. Paristoon kytketään vastus ${{R}}\,\Omega$. / (yhdeksan) Yhdeksän voltin pariston lähdejännite on ${{E}}\,\text{V}$ ja sisäinen resistanssi ${{rs}}\,\Omega$. Paristoon kytketään vastus ${{R}}\,\Omega$.
- Kysymys: Kuinka suuri virta paristosta otetaan? Vastaa ampeereina.
- Kuvan vaihtoteksti: Kytkentäkaavio: katkoviivalla rajattu paristo, jossa on lähdejännite E ja sisäinen resistanssi Rs sarjassa, sekä pariston napoihin kytketty kuormavastus R.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{V}$, $R_\text{s}={{rs}}\,\Omega$ ja $R={{R}}\,\Omega$. Kysytty: virta $I$.
  2. **Periaate.** Sisäinen resistanssi on sarjassa kuorman kanssa.
  3. **Kaava.** $E-R_\text{s}I-RI=0$, joten $I=\dfrac{E}{R+R_\text{s}}$.
  4. **Muunnos.** Yksikkömuunnoksia ei tarvita.
  5. **Sijoitus.** $I=\dfrac{ {{E}}\,\text{V} }{ {{R}}\,\Omega+{{rs}}\,\Omega }$
  6. **Vastaus.** $I={{a}}\,\text{A}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Virta on pienempi kuin $E:R$, koska myös sisäinen resistanssi vastustaa.
- Virhepalautteet:
  - `virta-ei-sisainen`: Sisäinen resistanssi puuttuu: se on sarjassa kuorman kanssa.
  - `virta-vain-sisainen`: Tämä on oikosulkuvirta. Piirissä on myös kuorma $R$.

**English: esimerkki.** An AA battery has an emf of $1.50\,\text{V}$ and an internal resistance of $0.30\,\Omega$. A $4.00\,\Omega$ resistor is connected to it. What current is drawn from the battery? Answer in amperes. → **0.35 A**

- Tilanne: (aa) An AA battery has an emf of ${{E}}\,\text{V}$ and an internal resistance of ${{rs}}\,\Omega$. A ${{R}}\,\Omega$ resistor is connected to it. / (yhdeksan) A nine-volt battery has an emf of ${{E}}\,\text{V}$ and an internal resistance of ${{rs}}\,\Omega$. A ${{R}}\,\Omega$ resistor is connected to it.
- Kysymys: What current is drawn from the battery? Answer in amperes.
- Kuvan vaihtoteksti: Circuit diagram: a battery inside a dashed box, with emf E and internal resistance Rs in series, and a load resistor R connected across its terminals.
- Ratkaisu:
  1. **Given and asked.** Given: $E={{E}}\,\text{V}$, $R_\text{s}={{rs}}\,\Omega$ and $R={{R}}\,\Omega$. Asked: the current $I$.
  2. **Principle.** The internal resistance is in series with the load.
  3. **Formula.** $E-R_\text{s}I-RI=0$, so $I=\dfrac{E}{R+R_\text{s}}$.
  4. **Conversion.** No unit conversions are needed.
  5. **Substitution.** $I=\dfrac{ {{E}}\,\text{V} }{ {{R}}\,\Omega+{{rs}}\,\Omega }$
  6. **Answer.** $I={{a}}\,\text{A}$. The data give the answer {{sn}} significant figures.
  7. **Check.** The current is smaller than $E:R$, because the internal resistance also resists.
- Virhepalautteet:
  - `virta-ei-sisainen`: The internal resistance is missing: it is in series with the load.
  - `virta-vain-sisainen`: This is the short-circuit current. The circuit also has the load $R$.

**Selkosuomi: esimerkki.** AA-pariston lähdejännite (jännite ilman virtaa) on $1{,}50\,\text{V}$. Sisäinen resistanssi (pariston oma vastus) on $0{,}30\,\Omega$. Paristoon kytketään vastus $4{,}00\,\Omega$. Kuinka suuri virta kulkee? Vastaa ampeereina. → **0{,}35 A**

- Tilanne: (aa) AA-pariston lähdejännite (jännite ilman virtaa) on ${{E}}\,\text{V}$. Sisäinen resistanssi (pariston oma vastus) on ${{rs}}\,\Omega$. Paristoon kytketään vastus ${{R}}\,\Omega$. / (yhdeksan) Yhdeksän voltin pariston lähdejännite (jännite ilman virtaa) on ${{E}}\,\text{V}$. Sisäinen resistanssi (pariston oma vastus) on ${{rs}}\,\Omega$. Paristoon kytketään vastus ${{R}}\,\Omega$.
- Kysymys: Kuinka suuri virta kulkee? Vastaa ampeereina.
- Kuvan vaihtoteksti: Piirikaavio. Katkoviivan sisällä on paristo: lähdejännite E ja sisäinen resistanssi Rs. Paristoon on kytketty vastus R.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $E={{E}}\,\text{V}$, $R_\text{s}={{rs}}\,\Omega$ ja $R={{R}}\,\Omega$. Kysytään: virta $I$.
  2. **Idea.** Sisäinen resistanssi on sarjassa vastuksen kanssa.
  3. **Kaava.** $E-R_\text{s}I-RI=0$, joten $I=\dfrac{E}{R+R_\text{s}}$.
  4. **Yksiköt.** Muunnoksia ei tarvita.
  5. **Sijoita.** $I=\dfrac{ {{E}}\,\text{V} }{ {{R}}\,\Omega+{{rs}}\,\Omega }$
  6. **Vastaus.** $I={{a}}\,\text{A}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Virta on pienempi kuin $E:R$, koska myös pariston oma vastus vastustaa.
- Virhepalautteet:
  - `virta-ei-sisainen`: Muista pariston sisäinen resistanssi.
  - `virta-vain-sisainen`: Tämä on oikosulkuvirta. Muista vastus $R$.

### Variantti `napajannite`

**Suomi: esimerkki.** AA-pariston lähdejännite on $1{,}40\,\text{V}$ ja sisäinen resistanssi $0{,}20\,\Omega$. Paristoon kytketään vastus $1{,}00\,\Omega$. Mikä on pariston napajännite? → **1{,}2 V**

- Tilanne: (aa) AA-pariston lähdejännite on ${{E}}\,\text{V}$ ja sisäinen resistanssi ${{rs}}\,\Omega$. Paristoon kytketään vastus ${{R}}\,\Omega$. / (yhdeksan) Yhdeksän voltin pariston lähdejännite on ${{E}}\,\text{V}$ ja sisäinen resistanssi ${{rs}}\,\Omega$. Paristoon kytketään vastus ${{R}}\,\Omega$.
- Kysymys: Mikä on pariston napajännite?
- Kuvan vaihtoteksti: Kytkentäkaavio: katkoviivalla rajattu paristo, jossa on lähdejännite E ja sisäinen resistanssi Rs sarjassa, sekä pariston napoihin kytketty kuormavastus R.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $E={{E}}\,\text{V}$, $R_\text{s}={{rs}}\,\Omega$ ja $R={{R}}\,\Omega$. Kysytty: napajännite $U$.
  2. **Periaate.** Sisäisessä resistanssissa on jännitehäviö, joten napajännite on lähdejännitettä pienempi.
  3. **Kaava.** $I=\dfrac{E}{R+R_\text{s}}$ ja $U=RI$.
  4. **Muunnos.** Yksikkömuunnoksia ei tarvita.
  5. **Sijoitus.** $U=\dfrac{ {{R}}\,\Omega\cdot {{E}}\,\text{V} }{ {{R}}\,\Omega+{{rs}}\,\Omega }$
  6. **Vastaus.** $U={{a}}\,\text{V}$. Lähtöarvoista epätarkin on sisäinen resistanssi. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Napajännite on pienempi kuin lähdejännite.
- Virhepalautteet:
  - `napajannite-lahde`: Tämä on lähdejännite. Virran kulkiessa sisäisessä resistanssissa on jännitehäviö.
  - `napajannite-havio`: Tämä on sisäisen resistanssin jännitehäviö, ei napajännite.

**English: esimerkki.** An AA battery has an emf of $1.40\,\text{V}$ and an internal resistance of $0.20\,\Omega$. A $1.00\,\Omega$ resistor is connected to it. What is the terminal voltage of the battery? → **1.2 V**

- Tilanne: (aa) An AA battery has an emf of ${{E}}\,\text{V}$ and an internal resistance of ${{rs}}\,\Omega$. A ${{R}}\,\Omega$ resistor is connected to it. / (yhdeksan) A nine-volt battery has an emf of ${{E}}\,\text{V}$ and an internal resistance of ${{rs}}\,\Omega$. A ${{R}}\,\Omega$ resistor is connected to it.
- Kysymys: What is the terminal voltage of the battery?
- Kuvan vaihtoteksti: Circuit diagram: a battery inside a dashed box, with emf E and internal resistance Rs in series, and a load resistor R connected across its terminals.
- Ratkaisu:
  1. **Given and asked.** Given: $E={{E}}\,\text{V}$, $R_\text{s}={{rs}}\,\Omega$ and $R={{R}}\,\Omega$. Asked: the terminal voltage $U$.
  2. **Principle.** The internal resistance takes some voltage, so the terminal voltage is smaller than the emf.
  3. **Formula.** $I=\dfrac{E}{R+R_\text{s}}$ and $U=RI$.
  4. **Conversion.** No unit conversions are needed.
  5. **Substitution.** $U=\dfrac{ {{R}}\,\Omega\cdot {{E}}\,\text{V} }{ {{R}}\,\Omega+{{rs}}\,\Omega }$
  6. **Answer.** $U={{a}}\,\text{V}$. The least precise datum is the internal resistance. The data give the answer {{sn}} significant figures.
  7. **Check.** The terminal voltage is smaller than the emf.
- Virhepalautteet:
  - `napajannite-lahde`: This is the emf. When current flows, the internal resistance takes some voltage.
  - `napajannite-havio`: This is the voltage across the internal resistance, not the terminal voltage.

**Selkosuomi: esimerkki.** AA-pariston lähdejännite (jännite ilman virtaa) on $1{,}40\,\text{V}$. Sisäinen resistanssi (pariston oma vastus) on $0{,}20\,\Omega$. Paristoon kytketään vastus $1{,}00\,\Omega$. Mikä on pariston napajännite (jännite pariston navoissa)? → **1{,}2 V**

- Tilanne: (aa) AA-pariston lähdejännite (jännite ilman virtaa) on ${{E}}\,\text{V}$. Sisäinen resistanssi (pariston oma vastus) on ${{rs}}\,\Omega$. Paristoon kytketään vastus ${{R}}\,\Omega$. / (yhdeksan) Yhdeksän voltin pariston lähdejännite (jännite ilman virtaa) on ${{E}}\,\text{V}$. Sisäinen resistanssi (pariston oma vastus) on ${{rs}}\,\Omega$. Paristoon kytketään vastus ${{R}}\,\Omega$.
- Kysymys: Mikä on pariston napajännite (jännite pariston navoissa)?
- Kuvan vaihtoteksti: Piirikaavio. Katkoviivan sisällä on paristo: lähdejännite E ja sisäinen resistanssi Rs. Paristoon on kytketty vastus R.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $E={{E}}\,\text{V}$, $R_\text{s}={{rs}}\,\Omega$ ja $R={{R}}\,\Omega$. Kysytään: napajännite $U$.
  2. **Idea.** Pariston oma vastus vie osan jännitteestä.
  3. **Kaava.** $I=\dfrac{E}{R+R_\text{s}}$ ja $U=RI$.
  4. **Yksiköt.** Muunnoksia ei tarvita.
  5. **Sijoita.** $U=\dfrac{ {{R}}\,\Omega\cdot {{E}}\,\text{V} }{ {{R}}\,\Omega+{{rs}}\,\Omega }$
  6. **Vastaus.** $U={{a}}\,\text{V}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Napajännite on pienempi kuin lähdejännite.
- Virhepalautteet:
  - `napajannite-lahde`: Tämä on lähdejännite. Pariston oma vastus vie osan.
  - `napajannite-havio`: Tämä on pariston sisällä häviävä jännite.

## 7. Aurinkopaneelin teho (fy6-14)

Suomi: Aurinkopaneelin teho · English: The power of a solar panel · Selkosuomi: Aurinkopaneelin teho

![Kytkentäkaavio: valaistu aurinkopaneeli, johon on kytketty vastus. Jännitemittari V on paneelin napojen välissä ja virtamittari A sarjassa.](../../../assets/pics/fy6/rutiini-paneeli.png)

### Variantti `teho`

**Suomi: esimerkki.** Aurinkopaneelin jännite on $5{,}00\,\text{V}$ ja virta $184\,\text{mA}$, kun se syöttää vastusta. Kuinka suuren sähkötehon paneeli antaa? → **0{,}920 W**

- Tilanne: Aurinkopaneelin jännite on ${{U}}\,\text{V}$ ja virta ${{I}}\,\text{mA}$, kun se syöttää vastusta.
- Kysymys: Kuinka suuren sähkötehon paneeli antaa?
- Kuvan vaihtoteksti: Kytkentäkaavio: valaistu aurinkopaneeli, johon on kytketty vastus. Jännitemittari V on paneelin napojen välissä ja virtamittari A sarjassa.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$ ja $I={{I}}\,\text{mA}$. Kysytty: teho $P$.
  2. **Periaate.** Sähköteho on jännite kertaa virta.
  3. **Kaava.** $P=UI$
  4. **Muunnos.** $1\,\text{A}=1000\,\text{mA}$.
  5. **Sijoitus.** $P={{U}}\,\text{V}\cdot {{I}}\cdot 10^{-3}\,\text{A}$
  6. **Vastaus.** $P={{a}}\,\text{W}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Pienen paneelin teho on noin yhden watin luokkaa.
- Virhepalautteet:
  - `teho-mA`: Virta jäi milliampeereiksi. Muunna ampeereiksi: $1\,\text{A}=1000\,\text{mA}$.
  - `teho-jako`: Jännite on jaettu virralla, mikä antaa resistanssin. Teho on $P=UI$.

**English: esimerkki.** A solar panel has a voltage of $5.00\,\text{V}$ and a current of $184\,\text{mA}$ while it feeds a resistor. What electrical power does the panel give? → **0.920 W**

- Tilanne: A solar panel has a voltage of ${{U}}\,\text{V}$ and a current of ${{I}}\,\text{mA}$ while it feeds a resistor.
- Kysymys: What electrical power does the panel give?
- Kuvan vaihtoteksti: Circuit diagram: an illuminated solar panel connected to a resistor. A voltmeter V is across the panel and an ammeter A is in series.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$ and $I={{I}}\,\text{mA}$. Asked: the power $P$.
  2. **Principle.** Electrical power is voltage times current.
  3. **Formula.** $P=UI$
  4. **Conversion.** $1\,\text{A}=1000\,\text{mA}$.
  5. **Substitution.** $P={{U}}\,\text{V}\cdot {{I}}\cdot 10^{-3}\,\text{A}$
  6. **Answer.** $P={{a}}\,\text{W}$. The data give the answer {{sn}} significant figures.
  7. **Check.** A small panel gives about one watt.
- Virhepalautteet:
  - `teho-mA`: The current stayed in milliamperes. Convert it to amperes: $1\,\text{A}=1000\,\text{mA}$.
  - `teho-jako`: The voltage was divided by the current, which gives a resistance. Power is $P=UI$.

**Selkosuomi: esimerkki.** Valo osuu aurinkopaneeliin. Paneelin jännite on $5{,}00\,\text{V}$ ja virta $184\,\text{mA}$. Paneeliin on kytketty vastus. Kuinka suuren sähkötehon paneeli antaa? → **0{,}920 W**

- Tilanne: Valo osuu aurinkopaneeliin. Paneelin jännite on ${{U}}\,\text{V}$ ja virta ${{I}}\,\text{mA}$. Paneeliin on kytketty vastus.
- Kysymys: Kuinka suuren sähkötehon paneeli antaa?
- Kuvan vaihtoteksti: Piirikaavio. Valo osuu aurinkopaneeliin. Paneeliin on kytketty vastus. Jännitemittari V mittaa paneelin jännitettä ja virtamittari A virtaa.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$ ja $I={{I}}\,\text{mA}$. Kysytään: teho $P$.
  2. **Idea.** Sähköteho on jännite kertaa virta.
  3. **Kaava.** $P=UI$
  4. **Yksiköt.** $1\,\text{A}=1000\,\text{mA}$.
  5. **Sijoita.** $P={{U}}\,\text{V}\cdot {{I}}\cdot 10^{-3}\,\text{A}$
  6. **Vastaus.** $P={{a}}\,\text{W}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Pienen paneelin teho on noin yksi watti.
- Virhepalautteet:
  - `teho-mA`: Muuta milliampeerit ampeereiksi: $1\,\text{A}=1000\,\text{mA}$.
  - `teho-jako`: Teho on $P=UI$.

### Variantti `kuorma`

**Suomi: esimerkki.** Aurinkopaneelin jännite on $5{,}00\,\text{V}$ ja virta $184\,\text{mA}$, kun se syöttää vastusta. Kuinka suuri paneelin syöttämän vastuksen resistanssi on? → **27{,}2 Ω**

- Tilanne: Aurinkopaneelin jännite on ${{U}}\,\text{V}$ ja virta ${{I}}\,\text{mA}$, kun se syöttää vastusta.
- Kysymys: Kuinka suuri paneelin syöttämän vastuksen resistanssi on?
- Kuvan vaihtoteksti: Kytkentäkaavio: valaistu aurinkopaneeli, johon on kytketty vastus. Jännitemittari V on paneelin napojen välissä ja virtamittari A sarjassa.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$ ja $I={{I}}\,\text{mA}$. Kysytty: resistanssi $R$.
  2. **Periaate.** Vastuksen jännite on sama kuin paneelin, ja Ohmin laki antaa resistanssin.
  3. **Kaava.** $R=\dfrac{U}{I}$
  4. **Muunnos.** $1\,\text{A}=1000\,\text{mA}$.
  5. **Sijoitus.** $R=\dfrac{ {{U}}\,\text{V} }{ {{I}}\cdot 10^{-3}\,\text{A} }$
  6. **Vastaus.** $R={{a}}\,\Omega$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Resistanssi on kymmeniä ohmeja.
- Virhepalautteet:
  - `kuorma-mA`: Virta jäi milliampeereiksi. Muunna ampeereiksi ennen jakoa.

**English: esimerkki.** A solar panel has a voltage of $5.00\,\text{V}$ and a current of $184\,\text{mA}$ while it feeds a resistor. What is the resistance of the resistor the panel feeds? → **27.2 Ω**

- Tilanne: A solar panel has a voltage of ${{U}}\,\text{V}$ and a current of ${{I}}\,\text{mA}$ while it feeds a resistor.
- Kysymys: What is the resistance of the resistor the panel feeds?
- Kuvan vaihtoteksti: Circuit diagram: an illuminated solar panel connected to a resistor. A voltmeter V is across the panel and an ammeter A is in series.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$ and $I={{I}}\,\text{mA}$. Asked: the resistance $R$.
  2. **Principle.** The resistor has the panel's voltage, and Ohm's law gives the resistance.
  3. **Formula.** $R=\dfrac{U}{I}$
  4. **Conversion.** $1\,\text{A}=1000\,\text{mA}$.
  5. **Substitution.** $R=\dfrac{ {{U}}\,\text{V} }{ {{I}}\cdot 10^{-3}\,\text{A} }$
  6. **Answer.** $R={{a}}\,\Omega$. The data give the answer {{sn}} significant figures.
  7. **Check.** The resistance is some tens of ohms.
- Virhepalautteet:
  - `kuorma-mA`: The current stayed in milliamperes. Convert it to amperes before dividing.

**Selkosuomi: esimerkki.** Valo osuu aurinkopaneeliin. Paneelin jännite on $5{,}00\,\text{V}$ ja virta $184\,\text{mA}$. Paneeliin on kytketty vastus. Kuinka suuri vastuksen resistanssi on? → **27{,}2 Ω**

- Tilanne: Valo osuu aurinkopaneeliin. Paneelin jännite on ${{U}}\,\text{V}$ ja virta ${{I}}\,\text{mA}$. Paneeliin on kytketty vastus.
- Kysymys: Kuinka suuri vastuksen resistanssi on?
- Kuvan vaihtoteksti: Piirikaavio. Valo osuu aurinkopaneeliin. Paneeliin on kytketty vastus. Jännitemittari V mittaa paneelin jännitettä ja virtamittari A virtaa.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$ ja $I={{I}}\,\text{mA}$. Kysytään: resistanssi $R$.
  2. **Idea.** Vastuksen jännite on sama kuin paneelin. Käytä Ohmin lakia.
  3. **Kaava.** $R=\dfrac{U}{I}$
  4. **Yksiköt.** $1\,\text{A}=1000\,\text{mA}$.
  5. **Sijoita.** $R=\dfrac{ {{U}}\,\text{V} }{ {{I}}\cdot 10^{-3}\,\text{A} }$
  6. **Vastaus.** $R={{a}}\,\Omega$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Resistanssi on kymmeniä ohmeja.
- Virhepalautteet:
  - `kuorma-mA`: Muuta milliampeerit ampeereiksi.

## 8. Varattu kappale tasapainossa sähkökentässä (fy6-11)

Suomi: Varattu kappale tasapainossa sähkökentässä · English: A charged object balanced in an electric field · Selkosuomi: Varattu kappale leijuu sähkökentässä

![Kaksi vaakasuoraa levyä, ylempi negatiivinen ja alempi positiivinen, etäisyys d. Levyjen välissä leijuu positiivisesti varattu pieni kappale, johon vaikuttavat painovoima mg alas ja sähköinen voima qE ylös.](../../../assets/pics/fy6/rutiini-leijunta.png)

### Variantti `kentta`

**Suomi: esimerkki.** Pieni kappale, jonka massa on $50{,}0\,\text{mg}$ ja varaus $+5{,}0\,\text{nC}$, leijuu paikallaan kahden vaakasuoran levyn välissä. $g=9{,}81\,\text{m/s}^2$. Kuinka suuri sähkökentän voimakkuus on? Vastaa kilovoltteina metriä kohti. → **98 kV/m**

- Tilanne: Pieni kappale, jonka massa on ${{m}}\,\text{mg}$ ja varaus $+{{q}}\,\text{nC}$, leijuu paikallaan kahden vaakasuoran levyn välissä. $g={{g}}\,\text{m/s}^2$.
- Kysymys: Kuinka suuri sähkökentän voimakkuus on? Vastaa kilovoltteina metriä kohti.
- Kuvan vaihtoteksti: Kaksi vaakasuoraa levyä, ylempi negatiivinen ja alempi positiivinen, etäisyys d. Levyjen välissä leijuu positiivisesti varattu pieni kappale, johon vaikuttavat painovoima mg alas ja sähköinen voima qE ylös.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{mg}$, $q={{q}}\,\text{nC}$ ja $g={{g}}\,\text{m/s}^2$. Kysytty: kentän voimakkuus $E$.
  2. **Periaate.** Kappale on paikallaan, joten sähköinen voima ylöspäin on yhtä suuri kuin paino.
  3. **Kaava.** $qE=mg$, joten $E=\dfrac{mg}{q}$.
  4. **Muunnos.** $1\,\text{mg}=10^{-6}\,\text{kg}$ ja $1\,\text{nC}=10^{-9}\,\text{C}$.
  5. **Sijoitus.** $E=\dfrac{ {{m}}\cdot 10^{-6}\,\text{kg}\cdot {{g}}\,\text{m/s}^2 }{ {{q}}\cdot 10^{-9}\,\text{C} }$
  6. **Vastaus.** $E={{a}}\,\text{kV/m}$. Varauksessa on kaksi merkitsevää numeroa.
  7. **Järkevyys.** $\text{N/C}=\text{V/m}$, joten yksikkö on kentän voimakkuus.
- Virhepalautteet:
  - `kentta-ei-g`: Paino on $mg$, ei pelkkä massa. Kerro massa putoamiskiihtyvyydellä.
  - `kentta-mg`: Massa jäi muuntamatta: $1\,\text{mg}=10^{-6}\,\text{kg}$.

**English: esimerkki.** A small object with a mass of $50.0\,\text{mg}$ and a charge of $+5.0\,\text{nC}$ floats at rest between two horizontal plates. $g=9.81\,\text{m/s}^2$. What is the electric field strength? Answer in kilovolts per metre. → **98 kV/m**

- Tilanne: A small object with a mass of ${{m}}\,\text{mg}$ and a charge of $+{{q}}\,\text{nC}$ floats at rest between two horizontal plates. $g={{g}}\,\text{m/s}^2$.
- Kysymys: What is the electric field strength? Answer in kilovolts per metre.
- Kuvan vaihtoteksti: Two horizontal plates, the upper one negative and the lower one positive, a distance d apart. A small positively charged object floats between them with its weight mg down and the electric force qE up.
- Ratkaisu:
  1. **Given and asked.** Given: $m={{m}}\,\text{mg}$, $q={{q}}\,\text{nC}$ and $g={{g}}\,\text{m/s}^2$. Asked: the field strength $E$.
  2. **Principle.** The object is at rest, so the electric force up equals its weight.
  3. **Formula.** $qE=mg$, so $E=\dfrac{mg}{q}$.
  4. **Conversion.** $1\,\text{mg}=10^{-6}\,\text{kg}$ and $1\,\text{nC}=10^{-9}\,\text{C}$.
  5. **Substitution.** $E=\dfrac{ {{m}}\cdot 10^{-6}\,\text{kg}\cdot {{g}}\,\text{m/s}^2 }{ {{q}}\cdot 10^{-9}\,\text{C} }$
  6. **Answer.** $E={{a}}\,\text{kV/m}$. The charge has two significant figures.
  7. **Check.** $\text{N/C}=\text{V/m}$, so the unit is a field strength.
- Virhepalautteet:
  - `kentta-ei-g`: The weight is $mg$, not the mass alone. Multiply the mass by the acceleration of free fall.
  - `kentta-mg`: The mass was not converted: $1\,\text{mg}=10^{-6}\,\text{kg}$.

**Selkosuomi: esimerkki.** Pienen kappaleen massa on $50{,}0\,\text{mg}$ ja varaus $+5{,}0\,\text{nC}$. Kappale leijuu (pysyy paikallaan ilmassa) kahden vaakasuoran levyn välissä. $g=9{,}81\,\text{m/s}^2$. Kuinka voimakas sähkökenttä on? Vastaa kilovoltteina metriä kohti. → **98 kV/m**

- Tilanne: Pienen kappaleen massa on ${{m}}\,\text{mg}$ ja varaus $+{{q}}\,\text{nC}$. Kappale leijuu (pysyy paikallaan ilmassa) kahden vaakasuoran levyn välissä. $g={{g}}\,\text{m/s}^2$.
- Kysymys: Kuinka voimakas sähkökenttä on? Vastaa kilovoltteina metriä kohti.
- Kuvan vaihtoteksti: Kaksi vaakasuoraa levyä. Ylempi levy on negatiivinen ja alempi positiivinen. Levyjen väli on d. Niiden välissä leijuu pieni positiivinen kappale. Paino mg vetää alas ja sähköinen voima qE työntää ylös.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $m={{m}}\,\text{mg}$, $q={{q}}\,\text{nC}$ ja $g={{g}}\,\text{m/s}^2$. Kysytään: kentän voimakkuus $E$.
  2. **Idea.** Kappale ei liiku, joten sähköinen voima ylös on yhtä suuri kuin paino alas.
  3. **Kaava.** $qE=mg$, joten $E=\dfrac{mg}{q}$.
  4. **Yksiköt.** $1\,\text{mg}=10^{-6}\,\text{kg}$ ja $1\,\text{nC}=10^{-9}\,\text{C}$.
  5. **Sijoita.** $E=\dfrac{ {{m}}\cdot 10^{-6}\,\text{kg}\cdot {{g}}\,\text{m/s}^2 }{ {{q}}\cdot 10^{-9}\,\text{C} }$
  6. **Vastaus.** $E={{a}}\,\text{kV/m}$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** $\text{N/C}=\text{V/m}$, joten yksikkö on kentän voimakkuus.
- Virhepalautteet:
  - `kentta-ei-g`: Paino on $mg$. Kerro massa luvulla $g$.
  - `kentta-mg`: Muuta milligrammat kilogrammoiksi: $1\,\text{mg}=10^{-6}\,\text{kg}$.

### Variantti `jannite`

**Suomi: esimerkki.** Pieni kappale, jonka massa on $50{,}0\,\text{mg}$ ja varaus $+5{,}0\,\text{nC}$, leijuu kahden vaakasuoran levyn välissä. Levyjen etäisyys on $4{,}0\,\text{cm}$ ja $g=9{,}81\,\text{m/s}^2$. Kuinka suuri jännite levyjen välillä on? Vastaa kilovoltteina. → **3{,}9 kV**

- Tilanne: Pieni kappale, jonka massa on ${{m}}\,\text{mg}$ ja varaus $+{{q}}\,\text{nC}$, leijuu kahden vaakasuoran levyn välissä. Levyjen etäisyys on ${{d}}\,\text{cm}$ ja $g={{g}}\,\text{m/s}^2$.
- Kysymys: Kuinka suuri jännite levyjen välillä on? Vastaa kilovoltteina.
- Kuvan vaihtoteksti: Kaksi vaakasuoraa levyä, ylempi negatiivinen ja alempi positiivinen, etäisyys d. Levyjen välissä leijuu positiivisesti varattu pieni kappale, johon vaikuttavat painovoima mg alas ja sähköinen voima qE ylös.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $m={{m}}\,\text{mg}$, $q={{q}}\,\text{nC}$, $d={{d}}\,\text{cm}$ ja $g={{g}}\,\text{m/s}^2$. Kysytty: jännite $U$.
  2. **Periaate.** Sähköinen voima ylöspäin on yhtä suuri kuin paino, ja homogeenisessa kentässä $E=U:d$.
  3. **Kaava.** $qE=mg$ ja $E=\dfrac{U}{d}$, joten $U=\dfrac{mgd}{q}$.
  4. **Muunnos.** $1\,\text{mg}=10^{-6}\,\text{kg}$, $1\,\text{nC}=10^{-9}\,\text{C}$ ja $1\,\text{cm}=10^{-2}\,\text{m}$. Kertoimista tulee $10^{-6}\cdot 10^{-2}:10^{-9}=10$.
  5. **Sijoitus.** Luvut yksiköissä mg, cm ja nC: $U=\dfrac{ {{m}}\cdot {{g}}\cdot {{d}} }{ {{q}} }\cdot 10\,\text{V}$
  6. **Vastaus.** $U={{a}}\,\text{kV}$, koska $1\,\text{kV}=1000\,\text{V}$. Varauksessa ja etäisyydessä on kaksi merkitsevää numeroa.
  7. **Järkevyys.** Suurempi levyjen väli vaatii suuremman jännitteen.
- Virhepalautteet:
  - `jannite-ei-cm`: Etäisyys jäi senttimetreiksi. $1\,\text{cm}=10^{-2}\,\text{m}$.
  - `jannite-ei-g`: Paino on $mg$, ei pelkkä massa. Kerro massa putoamiskiihtyvyydellä.

**English: esimerkki.** A small object with a mass of $50.0\,\text{mg}$ and a charge of $+5.0\,\text{nC}$ floats between two horizontal plates $4.0\,\text{cm}$ apart. $g=9.81\,\text{m/s}^2$. What is the voltage between the plates? Answer in kilovolts. → **3.9 kV**

- Tilanne: A small object with a mass of ${{m}}\,\text{mg}$ and a charge of $+{{q}}\,\text{nC}$ floats between two horizontal plates ${{d}}\,\text{cm}$ apart. $g={{g}}\,\text{m/s}^2$.
- Kysymys: What is the voltage between the plates? Answer in kilovolts.
- Kuvan vaihtoteksti: Two horizontal plates, the upper one negative and the lower one positive, a distance d apart. A small positively charged object floats between them with its weight mg down and the electric force qE up.
- Ratkaisu:
  1. **Given and asked.** Given: $m={{m}}\,\text{mg}$, $q={{q}}\,\text{nC}$, $d={{d}}\,\text{cm}$ and $g={{g}}\,\text{m/s}^2$. Asked: the voltage $U$.
  2. **Principle.** The electric force up equals the weight, and in a uniform field $E=U:d$.
  3. **Formula.** $qE=mg$ and $E=\dfrac{U}{d}$, so $U=\dfrac{mgd}{q}$.
  4. **Conversion.** $1\,\text{mg}=10^{-6}\,\text{kg}$, $1\,\text{nC}=10^{-9}\,\text{C}$ and $1\,\text{cm}=10^{-2}\,\text{m}$. The factors give $10^{-6}\cdot 10^{-2}:10^{-9}=10$.
  5. **Substitution.** With the numbers in mg, cm and nC: $U=\dfrac{ {{m}}\cdot {{g}}\cdot {{d}} }{ {{q}} }\cdot 10\,\text{V}$
  6. **Answer.** $U={{a}}\,\text{kV}$, because $1\,\text{kV}=1000\,\text{V}$. The charge and the distance have two significant figures.
  7. **Check.** A wider gap needs a higher voltage.
- Virhepalautteet:
  - `jannite-ei-cm`: The distance stayed in centimetres. $1\,\text{cm}=10^{-2}\,\text{m}$.
  - `jannite-ei-g`: The weight is $mg$, not the mass alone. Multiply the mass by the acceleration of free fall.

**Selkosuomi: esimerkki.** Pienen kappaleen massa on $50{,}0\,\text{mg}$ ja varaus $+5{,}0\,\text{nC}$. Se leijuu kahden vaakasuoran levyn välissä. Levyjen väli on $4{,}0\,\text{cm}$ ja $g=9{,}81\,\text{m/s}^2$. Kuinka suuri jännite levyjen välillä on? Vastaa kilovoltteina. → **3{,}9 kV**

- Tilanne: Pienen kappaleen massa on ${{m}}\,\text{mg}$ ja varaus $+{{q}}\,\text{nC}$. Se leijuu kahden vaakasuoran levyn välissä. Levyjen väli on ${{d}}\,\text{cm}$ ja $g={{g}}\,\text{m/s}^2$.
- Kysymys: Kuinka suuri jännite levyjen välillä on? Vastaa kilovoltteina.
- Kuvan vaihtoteksti: Kaksi vaakasuoraa levyä. Ylempi levy on negatiivinen ja alempi positiivinen. Levyjen väli on d. Niiden välissä leijuu pieni positiivinen kappale. Paino mg vetää alas ja sähköinen voima qE työntää ylös.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $m={{m}}\,\text{mg}$, $q={{q}}\,\text{nC}$, $d={{d}}\,\text{cm}$ ja $g={{g}}\,\text{m/s}^2$. Kysytään: jännite $U$.
  2. **Idea.** Sähköinen voima ylös on yhtä suuri kuin paino. Tasaisessa kentässä $E=U:d$.
  3. **Kaava.** $qE=mg$ ja $E=\dfrac{U}{d}$, joten $U=\dfrac{mgd}{q}$.
  4. **Yksiköt.** $1\,\text{mg}=10^{-6}\,\text{kg}$, $1\,\text{nC}=10^{-9}\,\text{C}$ ja $1\,\text{cm}=10^{-2}\,\text{m}$. Kertoimista tulee $10^{-6}\cdot 10^{-2}:10^{-9}=10$.
  5. **Sijoita.** Sijoita luvut yksiköissä mg, cm ja nC: $U=\dfrac{ {{m}}\cdot {{g}}\cdot {{d}} }{ {{q}} }\cdot 10\,\text{V}$
  6. **Vastaus.** $U={{a}}\,\text{kV}$, koska $1\,\text{kV}=1000\,\text{V}$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** Leveämpi väli vaatii suuremman jännitteen.
- Virhepalautteet:
  - `jannite-ei-cm`: Muuta senttimetrit metreiksi: $1\,\text{cm}=10^{-2}\,\text{m}$.
  - `jannite-ei-g`: Paino on $mg$. Kerro massa luvulla $g$.

