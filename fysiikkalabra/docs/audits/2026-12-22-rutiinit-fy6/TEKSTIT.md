# FY6:n rutiiniharjoitukset: tekstit, esimerkkivastaukset ja kuvat (103.6, vaihe 2)

Kaikki opiskelijalle näkyvät uudet tekstit kolmella kielellä. `{{…}}` on paikka, johon sivu arpoo luvun (`{{a}}` vastaus, `{{sn}}` merkitsevien numeroiden määrä).
Jokaisesta variantista on yksi esimerkki luvuin. Vastaus on laskettu pohjien testeissä erillään generaattorista.

Esimerkkitehtävät kuvina: [OPETTAJALLE.md](OPETTAJALLE.md).

## Poikkeamat hyväksytystä luettelosta (B 589)

- **Tyyppi 10:** protonivariantti jäi pois, koska sen keV-vastaus on sama luku kuin annettu jännite. Tilalla ovat ionit (2e tai 3e) ja joulevariantin sijasta varattu pallo (µJ).
- **Tyyppi 2:** resistiivisyys kirjoitetaan muodossa µΩ·m, ja tehtävä selittää yksikön: 1 µΩ·m = 10⁻⁶ Ω·m.
- **Tyyppi 7:** vain energiavariantit. Hintavariantti lisätään, kun generaattori tuntee yksiköt € ja snt.
- **Tyyppi 8:** ”suurin lisäteho” jäi pois. Valintavariantti kysyy, ylikuormittuuko ryhmäjohto (yli 16 A), ei sitä, palaako sulake: 16 A:n sulake kestää vielä noin 18–20 A.
- **Sisäinen resistanssi:** litiumioniakun rivit jäivät pois, koska arvot eivät olleet fysikaalisesti mahdollisia.
- **Kondensaattori:** suurimman sallitun jännitteen sijasta kysytään läpilyöntijännitettä (raja-arvon pyöristys ylöspäin olisi antanut väärän vastauksen).
- **Tyyppi 4:** ei erillistä ”pelkkä rinnankytkentä” -varianttia. **Tyyppi 5:** ei varianttia, jossa kysytään I₂.

## 1. Virta, varaus ja aika (fy6-1)

Suomi: Virta, varaus ja aika · English: Current, charge and time · Selkosuomi: Virta, varaus ja aika

### Variantti `varaus`

**Suomi: esimerkki.** Lampun läpi kulkee $0{,}350\,\text{A}$ virta $24{,}0\,\text{min}$ ajan. Kuinka suuri sähkövaraus siirtyy tässä ajassa? → **504 C**

- Tilanne: (lamppu) Lampun läpi kulkee ${{I}}\,\text{A}$ virta ${{t}}\,\text{min}$ ajan. / (laturi) Laturi antaa akkuun ${{I}}\,\text{A}$ virran ${{t}}\,\text{min}$ ajan.
- Kysymys: Kuinka suuri sähkövaraus siirtyy tässä ajassa?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $I={{I}}\,\text{A}$ ja $t={{t}}\,\text{min}$. Kysytty: varaus $Q$.
  2. **Periaate.** Sähkövirta kertoo, kuinka paljon varausta kulkee sekunnissa.
  3. **Kaava.** $I=\dfrac{Q}{t}$, josta $Q=It$.
  4. **Muunnos.** Aika muunnetaan sekunneiksi: $1\,\text{min}=60\,\text{s}$.
  5. **Sijoitus.** $Q={{I}}\,\text{A}\cdot {{t}}\cdot 60\,\text{s}$
  6. **Vastaus.** $Q={{a}}\,\text{C}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Ampeeri on coulombi sekunnissa, joten tulon yksikkö on $\text{C}$.
- Virhepalautteet:
  - `varaus-min`: Aika on vielä minuutteina. Muunna se sekunneiksi ennen kertomista.
  - `varaus-jako`: Aika on jaettu virralla. Ratkaise yhtälöstä $I=Q:t$ varaus kertomalla $t$:llä.

**English: esimerkki.** A current of $0.350\,\text{A}$ flows through a lamp for $24.0\,\text{min}$. How much charge is transferred in this time? → **504 C**

- Tilanne: (lamppu) A current of ${{I}}\,\text{A}$ flows through a lamp for ${{t}}\,\text{min}$. / (laturi) A charger gives a battery a current of ${{I}}\,\text{A}$ for ${{t}}\,\text{min}$.
- Kysymys: How much charge is transferred in this time?
- Ratkaisu:
  1. **Given and asked.** Given: $I={{I}}\,\text{A}$ and $t={{t}}\,\text{min}$. Asked: the charge $Q$.
  2. **Principle.** Electric current tells how much charge passes each second.
  3. **Formula.** $I=\dfrac{Q}{t}$, so $Q=It$.
  4. **Conversion.** Convert the time to seconds: $1\,\text{min}=60\,\text{s}$.
  5. **Substitution.** $Q={{I}}\,\text{A}\cdot {{t}}\cdot 60\,\text{s}$
  6. **Answer.** $Q={{a}}\,\text{C}$. The data give the answer {{sn}} significant figures.
  7. **Check.** An ampere is a coulomb per second, so the unit of the product is $\text{C}$.
- Virhepalautteet:
  - `varaus-min`: The time is still in minutes. Convert it to seconds before multiplying.
  - `varaus-jako`: The time was divided by the current. Solve $I=Q:t$ for the charge by multiplying by $t$.

**Selkosuomi: esimerkki.** Lampun läpi kulkee sähkövirta $0{,}350\,\text{A}$. Aika on $24{,}0\,\text{min}$. Kuinka paljon sähkövarausta siirtyy? → **504 C**

- Tilanne: (lamppu) Lampun läpi kulkee sähkövirta ${{I}}\,\text{A}$. Aika on ${{t}}\,\text{min}$. / (laturi) Laturi lataa akkua virralla ${{I}}\,\text{A}$. Aika on ${{t}}\,\text{min}$.
- Kysymys: Kuinka paljon sähkövarausta siirtyy?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $I={{I}}\,\text{A}$ ja $t={{t}}\,\text{min}$. Kysytään: varaus $Q$.
  2. **Idea.** Sähkövirta kertoo, kuinka paljon varausta kulkee yhdessä sekunnissa.
  3. **Kaava.** $I=\dfrac{Q}{t}$, joten $Q=It$.
  4. **Yksiköt.** Muuta minuutit sekunneiksi: $1\,\text{min}=60\,\text{s}$.
  5. **Sijoita.** $Q={{I}}\,\text{A}\cdot {{t}}\cdot 60\,\text{s}$
  6. **Vastaus.** $Q={{a}}\,\text{C}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Varauksen yksikkö on coulombi, $\text{C}$.
- Virhepalautteet:
  - `varaus-min`: Aika on vielä minuutteina. Muuta se ensin sekunneiksi.
  - `varaus-jako`: Jaoit ajan virralla. Ratkaise yhtälöstä $I=Q:t$ varaus: kerro $t$:llä.

### Variantti `aika`

**Suomi: esimerkki.** Lampun läpi kulkee $0{,}350\,\text{A}$ virta, kunnes siirtynyt varaus on $504\,\text{C}$. Kuinka monta minuuttia tämä kestää? → **24{,}0 min**

- Tilanne: Lampun läpi kulkee ${{I}}\,\text{A}$ virta, kunnes siirtynyt varaus on ${{Q}}\,\text{C}$.
- Kysymys: Kuinka monta minuuttia tämä kestää?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $Q={{Q}}\,\text{C}$ ja $I={{I}}\,\text{A}$. Kysytty: aika $t$.
  2. **Periaate.** Sähkövirta on varaus jaettuna ajalla.
  3. **Kaava.** $I=\dfrac{Q}{t}$, josta $t=\dfrac{Q}{I}$.
  4. **Muunnos.** Tulos saadaan sekunteina ja jaetaan lopuksi luvulla $60$.
  5. **Sijoitus.** $t=\dfrac{ {{Q}}\,\text{C} }{ {{I}}\,\text{A} }$, ja minuutteina jaetaan vielä luvulla $60$.
  6. **Vastaus.** $t={{a}}\,\text{min}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** $\text{C}:\text{A}=\text{s}$, joten yksikkö on aika.
- Virhepalautteet:
  - `aika-s`: Tulos on sekunteina. Kysymys pyytää ajan minuutteina.
  - `aika-kerto`: Varaus on kerrottu virralla. Ajassa varaus jaetaan virralla.

**English: esimerkki.** A current of $0.350\,\text{A}$ flows through a lamp until a charge of $504\,\text{C}$ has passed. How many minutes does this take? → **24.0 min**

- Tilanne: A current of ${{I}}\,\text{A}$ flows through a lamp until a charge of ${{Q}}\,\text{C}$ has passed.
- Kysymys: How many minutes does this take?
- Ratkaisu:
  1. **Given and asked.** Given: $Q={{Q}}\,\text{C}$ and $I={{I}}\,\text{A}$. Asked: the time $t$.
  2. **Principle.** Current is charge divided by time.
  3. **Formula.** $I=\dfrac{Q}{t}$, so $t=\dfrac{Q}{I}$.
  4. **Conversion.** The result is in seconds; divide by $60$ at the end.
  5. **Substitution.** $t=\dfrac{ {{Q}}\,\text{C} }{ {{I}}\,\text{A} }$, then divide by $60$ for minutes.
  6. **Answer.** $t={{a}}\,\text{min}$. The data give the answer {{sn}} significant figures.
  7. **Check.** $\text{C}:\text{A}=\text{s}$, so the unit is a time.
- Virhepalautteet:
  - `aika-s`: The result is in seconds. The question asks for minutes.
  - `aika-kerto`: The charge was multiplied by the current. For the time, divide the charge by the current.

**Selkosuomi: esimerkki.** Lampun läpi kulkee virta $0{,}350\,\text{A}$. Lampun läpi siirtyy varaus $504\,\text{C}$. Kuinka monta minuuttia siihen menee? → **24{,}0 min**

- Tilanne: Lampun läpi kulkee virta ${{I}}\,\text{A}$. Lampun läpi siirtyy varaus ${{Q}}\,\text{C}$.
- Kysymys: Kuinka monta minuuttia siihen menee?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $Q={{Q}}\,\text{C}$ ja $I={{I}}\,\text{A}$. Kysytään: aika $t$.
  2. **Idea.** Virta on varaus jaettuna ajalla.
  3. **Kaava.** $I=\dfrac{Q}{t}$, joten $t=\dfrac{Q}{I}$.
  4. **Yksiköt.** Saat ensin sekunnit. Jaa sitten luvulla $60$.
  5. **Sijoita.** $t=\dfrac{ {{Q}}\,\text{C} }{ {{I}}\,\text{A} }$, ja jaa vielä luvulla $60$.
  6. **Vastaus.** $t={{a}}\,\text{min}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** $\text{C}:\text{A}=\text{s}$, joten yksikkö on aika.
- Virhepalautteet:
  - `aika-s`: Tämä on sekunteina. Kysytään minuutteja.
  - `aika-kerto`: Kerroit. Jaa varaus virralla.

## 2. Johtimen resistanssi (fy6-3)

Suomi: Johtimen resistanssi · English: Resistance of a wire · Selkosuomi: Johdon resistanssi

### Variantti `resistanssi`

**Suomi: esimerkki.** Kuparijohtimen pituus on $2{,}00\,\text{m}$ ja poikkipinta-ala $6{,}00\,\text{mm}^2$. Aineen resistiivisyys on $\rho=0{,}027\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. Mikä on johtimen resistanssi? → **0{,}0090 Ω**

- Tilanne: (kupari) Kuparijohtimen pituus on ${{l}}\,\text{m}$ ja poikkipinta-ala ${{A}}\,\text{mm}^2$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (alumiini) Alumiinijohtimen pituus on ${{l}}\,\text{m}$ ja poikkipinta-ala ${{A}}\,\text{mm}^2$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (konstantaani) Konstantaanilangan pituus on ${{l}}\,\text{m}$ ja poikkipinta-ala ${{A}}\,\text{mm}^2$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$.
- Kysymys: Mikä on johtimen resistanssi?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $l={{l}}\,\text{m}$, $A={{A}}\,\text{mm}^2$ ja $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Kysytty: resistanssi $R$.
  2. **Periaate.** Resistanssi kasvaa pituuden mukana ja pienenee, kun johdin paksunee.
  3. **Kaava.** $R=\rho\dfrac{l}{A}$
  4. **Muunnos.** $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$ ja $1\,\text{mm}^2=10^{-6}\,\text{m}^2$. Kertoimet supistuvat.
  5. **Sijoitus.** $R={{rho}}\cdot 10^{-6}\,\Omega\cdot\text{m}\cdot\dfrac{ {{l}}\,\text{m} }{ {{A}}\cdot 10^{-6}\,\text{m}^2 }$
  6. **Vastaus.** $R={{a}}\,\Omega$. Resistiivisyydessä on kaksi merkitsevää numeroa, joten vastauksessa on kaksi.
  7. **Järkevyys.** Johtimen resistanssi on pienempi, jos se on lyhyt, paksu ja hyvää johdetta.
- Virhepalautteet:
  - `resistanssi-ei-mm2`: Poikkipinta-alan yksikkö jäi muuntamatta. $1\,\text{mm}^2=10^{-6}\,\text{m}^2$.
  - `resistanssi-vaihto`: Pituus ja poikkipinta-ala ovat vaihtaneet paikkaa: $R=\rho l:A$.

**English: esimerkki.** The length of a copper wire is $2.00\,\text{m}$ and its cross-sectional area $6.00\,\text{mm}^2$. The resistivity is $\rho=0.027\,\mu\Omega\cdot\text{m}$. Note that $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. What is the resistance of the wire? → **0.0090 Ω**

- Tilanne: (kupari) The length of a copper wire is ${{l}}\,\text{m}$ and its cross-sectional area ${{A}}\,\text{mm}^2$. The resistivity is $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Note that $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (alumiini) The length of an aluminium wire is ${{l}}\,\text{m}$ and its cross-sectional area ${{A}}\,\text{mm}^2$. The resistivity is $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Note that $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (konstantaani) The length of a constantan wire is ${{l}}\,\text{m}$ and its cross-sectional area ${{A}}\,\text{mm}^2$. The resistivity is $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Note that $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$.
- Kysymys: What is the resistance of the wire?
- Ratkaisu:
  1. **Given and asked.** Given: $l={{l}}\,\text{m}$, $A={{A}}\,\text{mm}^2$ and $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Asked: the resistance $R$.
  2. **Principle.** Resistance grows with length and falls when the wire is thicker.
  3. **Formula.** $R=\rho\dfrac{l}{A}$
  4. **Conversion.** $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$ and $1\,\text{mm}^2=10^{-6}\,\text{m}^2$. The factors cancel.
  5. **Substitution.** $R={{rho}}\cdot 10^{-6}\,\Omega\cdot\text{m}\cdot\dfrac{ {{l}}\,\text{m} }{ {{A}}\cdot 10^{-6}\,\text{m}^2 }$
  6. **Answer.** $R={{a}}\,\Omega$. The resistivity has two significant figures, so the answer has two.
  7. **Check.** A short, thick wire of a good conductor has a small resistance.
- Virhepalautteet:
  - `resistanssi-ei-mm2`: The area was not converted. $1\,\text{mm}^2=10^{-6}\,\text{m}^2$.
  - `resistanssi-vaihto`: Length and area have changed places: $R=\rho l:A$.

**Selkosuomi: esimerkki.** Kuparijohdon pituus on $2{,}00\,\text{m}$. Sen poikkipinta-ala (leikkauksen pinta-ala) on $6{,}00\,\text{mm}^2$. Aineen resistiivisyys on $\rho=0{,}027\,\mu\Omega\cdot\text{m}$. Yksiköistä: $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. Mikä on johdon resistanssi? → **0{,}0090 Ω**

- Tilanne: (kupari) Kuparijohdon pituus on ${{l}}\,\text{m}$. Sen poikkipinta-ala (leikkauksen pinta-ala) on ${{A}}\,\text{mm}^2$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Yksiköistä: $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (alumiini) Alumiinijohdon pituus on ${{l}}\,\text{m}$. Sen poikkipinta-ala (leikkauksen pinta-ala) on ${{A}}\,\text{mm}^2$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Yksiköistä: $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (konstantaani) Konstantaanilangan pituus on ${{l}}\,\text{m}$. Sen poikkipinta-ala (leikkauksen pinta-ala) on ${{A}}\,\text{mm}^2$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Yksiköistä: $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$.
- Kysymys: Mikä on johdon resistanssi?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $l={{l}}\,\text{m}$, $A={{A}}\,\text{mm}^2$ ja $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Kysytään: resistanssi $R$.
  2. **Idea.** Pitkässä johdossa resistanssi on suuri. Paksussa johdossa se on pieni.
  3. **Kaava.** $R=\rho\dfrac{l}{A}$
  4. **Yksiköt.** $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$ ja $1\,\text{mm}^2=10^{-6}\,\text{m}^2$.
  5. **Sijoita.** $R={{rho}}\cdot 10^{-6}\,\Omega\cdot\text{m}\cdot\dfrac{ {{l}}\,\text{m} }{ {{A}}\cdot 10^{-6}\,\text{m}^2 }$
  6. **Vastaus.** $R={{a}}\,\Omega$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** Yksikkö on ohmi, $\Omega$.
- Virhepalautteet:
  - `resistanssi-ei-mm2`: Muunna neliömillimetrit: $1\,\text{mm}^2=10^{-6}\,\text{m}^2$.
  - `resistanssi-vaihto`: Laske $R=\rho l:A$.

### Variantti `pituus`

**Suomi: esimerkki.** Kuparijohtimen poikkipinta-ala on $1{,}50\,\text{mm}^2$ ja resistanssi $0{,}28\,\Omega$. Aineen resistiivisyys on $\rho=0{,}017\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. Kuinka pitkä johdin on? → **25 m**

- Tilanne: (kupari) Kuparijohtimen poikkipinta-ala on ${{A}}\,\text{mm}^2$ ja resistanssi ${{R}}\,\Omega$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (alumiini) Alumiinijohtimen poikkipinta-ala on ${{A}}\,\text{mm}^2$ ja resistanssi ${{R}}\,\Omega$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (konstantaani) Konstantaanilangan poikkipinta-ala on ${{A}}\,\text{mm}^2$ ja resistanssi ${{R}}\,\Omega$. Aineen resistiivisyys on $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Huomaa, että $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$.
- Kysymys: Kuinka pitkä johdin on?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $R={{R}}\,\Omega$, $A={{A}}\,\text{mm}^2$ ja $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Kysytty: pituus $l$.
  2. **Periaate.** Resistanssi on suoraan verrannollinen johtimen pituuteen.
  3. **Kaava.** $R=\rho\dfrac{l}{A}$, josta $l=\dfrac{RA}{\rho}$.
  4. **Muunnos.** $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$ ja $1\,\text{mm}^2=10^{-6}\,\text{m}^2$. Kertoimet supistuvat.
  5. **Sijoitus.** $l=\dfrac{ {{R}}\,\Omega\cdot {{A}}\cdot 10^{-6}\,\text{m}^2 }{ {{rho}}\cdot 10^{-6}\,\Omega\cdot\text{m} }$
  6. **Vastaus.** $l={{a}}\,\text{m}$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Järkevyys.** $\Omega\cdot\text{m}^2:(\Omega\cdot\text{m})=\text{m}$, joten yksikkö on pituus.
- Virhepalautteet:
  - `pituus-vaarin`: Kaava on ratkaistu väärin. Pituus on $l=RA:\rho$.
  - `pituus-kertoimet`: Tarkista muunnokset: molemmissa on kerroin $10^{-6}$, ja ne supistuvat.

**English: esimerkki.** The cross-sectional area of a copper wire is $1.50\,\text{mm}^2$ and its resistance $0.28\,\Omega$. The resistivity is $\rho=0.017\,\mu\Omega\cdot\text{m}$. Note that $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. How long is the wire? → **25 m**

- Tilanne: (kupari) The cross-sectional area of a copper wire is ${{A}}\,\text{mm}^2$ and its resistance ${{R}}\,\Omega$. The resistivity is $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Note that $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (alumiini) The cross-sectional area of an aluminium wire is ${{A}}\,\text{mm}^2$ and its resistance ${{R}}\,\Omega$. The resistivity is $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Note that $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (konstantaani) The cross-sectional area of a constantan wire is ${{A}}\,\text{mm}^2$ and its resistance ${{R}}\,\Omega$. The resistivity is $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Note that $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$.
- Kysymys: How long is the wire?
- Ratkaisu:
  1. **Given and asked.** Given: $R={{R}}\,\Omega$, $A={{A}}\,\text{mm}^2$ and $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Asked: the length $l$.
  2. **Principle.** Resistance is directly proportional to the length of the wire.
  3. **Formula.** $R=\rho\dfrac{l}{A}$, so $l=\dfrac{RA}{\rho}$.
  4. **Conversion.** $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$ and $1\,\text{mm}^2=10^{-6}\,\text{m}^2$. The factors cancel.
  5. **Substitution.** $l=\dfrac{ {{R}}\,\Omega\cdot {{A}}\cdot 10^{-6}\,\text{m}^2 }{ {{rho}}\cdot 10^{-6}\,\Omega\cdot\text{m} }$
  6. **Answer.** $l={{a}}\,\text{m}$. The answer has two significant figures.
  7. **Check.** $\Omega\cdot\text{m}^2:(\Omega\cdot\text{m})=\text{m}$, so the unit is a length.
- Virhepalautteet:
  - `pituus-vaarin`: The formula was solved wrongly. The length is $l=RA:\rho$.
  - `pituus-kertoimet`: Check the conversions: both have the factor $10^{-6}$, and they cancel.

**Selkosuomi: esimerkki.** Kuparijohdon poikkipinta-ala (leikkauksen pinta-ala) on $1{,}50\,\text{mm}^2$. Resistanssi on $0{,}28\,\Omega$ ja resistiivisyys $\rho=0{,}017\,\mu\Omega\cdot\text{m}$. Yksiköistä: $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. Kuinka pitkä johto on? → **25 m**

- Tilanne: (kupari) Kuparijohdon poikkipinta-ala (leikkauksen pinta-ala) on ${{A}}\,\text{mm}^2$. Resistanssi on ${{R}}\,\Omega$ ja resistiivisyys $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Yksiköistä: $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (alumiini) Alumiinijohdon poikkipinta-ala (leikkauksen pinta-ala) on ${{A}}\,\text{mm}^2$. Resistanssi on ${{R}}\,\Omega$ ja resistiivisyys $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Yksiköistä: $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$. / (konstantaani) Konstantaanilangan poikkipinta-ala (leikkauksen pinta-ala) on ${{A}}\,\text{mm}^2$. Resistanssi on ${{R}}\,\Omega$ ja resistiivisyys $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Yksiköistä: $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$.
- Kysymys: Kuinka pitkä johto on?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $R={{R}}\,\Omega$, $A={{A}}\,\text{mm}^2$ ja $\rho={{rho}}\,\mu\Omega\cdot\text{m}$. Kysytään: pituus $l$.
  2. **Idea.** Mitä pidempi johto, sitä suurempi resistanssi.
  3. **Kaava.** $R=\rho\dfrac{l}{A}$, joten $l=\dfrac{RA}{\rho}$.
  4. **Yksiköt.** $1\,\mu\Omega\cdot\text{m}=10^{-6}\,\Omega\cdot\text{m}$ ja $1\,\text{mm}^2=10^{-6}\,\text{m}^2$.
  5. **Sijoita.** $l=\dfrac{ {{R}}\,\Omega\cdot {{A}}\cdot 10^{-6}\,\text{m}^2 }{ {{rho}}\cdot 10^{-6}\,\Omega\cdot\text{m} }$
  6. **Vastaus.** $l={{a}}\,\text{m}$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** $\Omega\cdot\text{m}^2:(\Omega\cdot\text{m})=\text{m}$, joten yksikkö on metri.
- Virhepalautteet:
  - `pituus-vaarin`: Ratkaise kaava näin: $l=RA:\rho$.
  - `pituus-kertoimet`: Molemmissa on kerroin $10^{-6}$. Ne supistuvat pois.

## 3. Ominaiskäyrän lukeminen (fy6-3)

Suomi: Ominaiskäyrän lukeminen · English: Reading a characteristic curve · Selkosuomi: Vastuksen kuvaajan lukeminen

![Koordinaatisto, jossa vaaka-akselilla on virta 0–500 milliampeeria ja pystyakselilla jännite 0–10 volttia. Origosta lähtee kaksi suoraa: A kulkee pisteen 500 mA, 10 V kautta ja B pisteen 200 mA, 10 V kautta.](../../../assets/pics/fy6/rutiini-ominaiskayra.png)

### Variantti `virta-a`

**Suomi: esimerkki.** Kuvaaja näyttää vastusten A ja B ominaiskäyrät. Vastuksen A jännite on $7{,}40\,\text{V}$. Kuinka suuri virta kulkee vastuksen A läpi milliampeereina? → **370 mA**

- Tilanne: Kuvaaja näyttää vastusten A ja B ominaiskäyrät. Vastuksen A jännite on ${{U}}\,\text{V}$.
- Kysymys: Kuinka suuri virta kulkee vastuksen A läpi milliampeereina?
- Kuvan vaihtoteksti: Koordinaatisto, jossa vaaka-akselilla on virta 0–500 milliampeeria ja pystyakselilla jännite 0–10 volttia. Origosta lähtee kaksi suoraa: A kulkee pisteen 500 mA, 10 V kautta ja B pisteen 200 mA, 10 V kautta.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$ ja suora A. Kysytty: virta $I$.
  2. **Periaate.** Suora kulkee origon kautta, joten vastus noudattaa Ohmin lakia.
  3. **Kaava.** Suoralta luetaan piste $500\,\text{mA}$, $10\,\text{V}$, joten $R=U:I$. Sitten $I=\dfrac{U}{R}$.
  4. **Muunnos.** $R=10\,\text{V}:0{,}5\,\text{A}=20\,\Omega$
  5. **Sijoitus.** $I=\dfrac{ {{U}}\,\text{V} }{ 20\,\Omega }$
  6. **Vastaus.** $I={{a}}\,\text{mA}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Pienempi jännite kuin $10\,\text{V}$ antaa pienemmän virran kuin $500\,\text{mA}$.
- Virhepalautteet:
  - `virta-a-toinen`: Luit väärän suoran. Tarkista kirjain.

**English: esimerkki.** The graph shows the characteristic curves of resistors A and B. The voltage across resistor A is $7.40\,\text{V}$. What is the current through resistor A in milliamperes? → **370 mA**

- Tilanne: The graph shows the characteristic curves of resistors A and B. The voltage across resistor A is ${{U}}\,\text{V}$.
- Kysymys: What is the current through resistor A in milliamperes?
- Kuvan vaihtoteksti: A graph with current from 0 to 500 milliamperes on the horizontal axis and voltage from 0 to 10 volts on the vertical axis. Two straight lines start at the origin: A passes through 500 mA, 10 V and B through 200 mA, 10 V.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$ and line A. Asked: the current $I$.
  2. **Principle.** The line passes through the origin, so the resistor obeys Ohm's law.
  3. **Formula.** Read the point $500\,\text{mA}$, $10\,\text{V}$ from the line: $R=U:I$. Then $I=\dfrac{U}{R}$.
  4. **Conversion.** $R=10\,\text{V}:0.5\,\text{A}=20\,\Omega$
  5. **Substitution.** $I=\dfrac{ {{U}}\,\text{V} }{ 20\,\Omega }$
  6. **Answer.** $I={{a}}\,\text{mA}$. The data give the answer {{sn}} significant figures.
  7. **Check.** A voltage below $10\,\text{V}$ gives a current below $500\,\text{mA}$.
- Virhepalautteet:
  - `virta-a-toinen`: You read the wrong line. Check the letter.

**Selkosuomi: esimerkki.** Kuvassa ovat vastusten A ja B kuvaajat (ominaiskäyrät). Vastuksen A jännite on $7{,}40\,\text{V}$. Kuinka suuri virta kulkee vastuksen A läpi? Vastaa milliampeereina. → **370 mA**

- Tilanne: Kuvassa ovat vastusten A ja B kuvaajat (ominaiskäyrät). Vastuksen A jännite on ${{U}}\,\text{V}$.
- Kysymys: Kuinka suuri virta kulkee vastuksen A läpi? Vastaa milliampeereina.
- Kuvan vaihtoteksti: Kuvaaja. Vaaka-akselilla on virta (mA) ja pystyakselilla jännite (V). Suora A menee pisteeseen 500 mA, 10 V. Suora B menee pisteeseen 200 mA, 10 V.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$ ja suora A. Kysytään: virta $I$.
  2. **Idea.** Suora alkaa nollasta. Siksi voit käyttää Ohmin lakia.
  3. **Kaava.** Lue suoralta piste $500\,\text{mA}$, $10\,\text{V}$. Laske $R=U:I$ ja sitten $I=\dfrac{U}{R}$.
  4. **Yksiköt.** $R=10\,\text{V}:0{,}5\,\text{A}=20\,\Omega$
  5. **Sijoita.** $I=\dfrac{ {{U}}\,\text{V} }{ 20\,\Omega }$
  6. **Vastaus.** $I={{a}}\,\text{mA}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Virta on alle $500\,\text{mA}$, koska jännite on alle $10\,\text{V}$.
- Virhepalautteet:
  - `virta-a-toinen`: Katsoit väärää suoraa. Tarkista kirjain.

### Variantti `virta-b`

**Suomi: esimerkki.** Kuvaaja näyttää vastusten A ja B ominaiskäyrät. Vastuksen B jännite on $7{,}40\,\text{V}$. Kuinka suuri virta kulkee vastuksen B läpi milliampeereina? → **148 mA**

- Tilanne: Kuvaaja näyttää vastusten A ja B ominaiskäyrät. Vastuksen B jännite on ${{U}}\,\text{V}$.
- Kysymys: Kuinka suuri virta kulkee vastuksen B läpi milliampeereina?
- Kuvan vaihtoteksti: Koordinaatisto, jossa vaaka-akselilla on virta 0–500 milliampeeria ja pystyakselilla jännite 0–10 volttia. Origosta lähtee kaksi suoraa: A kulkee pisteen 500 mA, 10 V kautta ja B pisteen 200 mA, 10 V kautta.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$ ja suora B. Kysytty: virta $I$.
  2. **Periaate.** Suora kulkee origon kautta, joten vastus noudattaa Ohmin lakia.
  3. **Kaava.** Suoralta luetaan piste $200\,\text{mA}$, $10\,\text{V}$, joten $R=U:I$. Sitten $I=\dfrac{U}{R}$.
  4. **Muunnos.** $R=10\,\text{V}:0{,}2\,\text{A}=50\,\Omega$
  5. **Sijoitus.** $I=\dfrac{ {{U}}\,\text{V} }{ 50\,\Omega }$
  6. **Vastaus.** $I={{a}}\,\text{mA}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Pienempi jännite kuin $10\,\text{V}$ antaa pienemmän virran kuin $200\,\text{mA}$.
- Virhepalautteet:
  - `virta-b-toinen`: Luit väärän suoran. Tarkista kirjain.

**English: esimerkki.** The graph shows the characteristic curves of resistors A and B. The voltage across resistor B is $7.40\,\text{V}$. What is the current through resistor B in milliamperes? → **148 mA**

- Tilanne: The graph shows the characteristic curves of resistors A and B. The voltage across resistor B is ${{U}}\,\text{V}$.
- Kysymys: What is the current through resistor B in milliamperes?
- Kuvan vaihtoteksti: A graph with current from 0 to 500 milliamperes on the horizontal axis and voltage from 0 to 10 volts on the vertical axis. Two straight lines start at the origin: A passes through 500 mA, 10 V and B through 200 mA, 10 V.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$ and line B. Asked: the current $I$.
  2. **Principle.** The line passes through the origin, so the resistor obeys Ohm's law.
  3. **Formula.** Read the point $200\,\text{mA}$, $10\,\text{V}$ from the line: $R=U:I$. Then $I=\dfrac{U}{R}$.
  4. **Conversion.** $R=10\,\text{V}:0.2\,\text{A}=50\,\Omega$
  5. **Substitution.** $I=\dfrac{ {{U}}\,\text{V} }{ 50\,\Omega }$
  6. **Answer.** $I={{a}}\,\text{mA}$. The data give the answer {{sn}} significant figures.
  7. **Check.** A voltage below $10\,\text{V}$ gives a current below $200\,\text{mA}$.
- Virhepalautteet:
  - `virta-b-toinen`: You read the wrong line. Check the letter.

**Selkosuomi: esimerkki.** Kuvassa ovat vastusten A ja B kuvaajat (ominaiskäyrät). Vastuksen B jännite on $7{,}40\,\text{V}$. Kuinka suuri virta kulkee vastuksen B läpi? Vastaa milliampeereina. → **148 mA**

- Tilanne: Kuvassa ovat vastusten A ja B kuvaajat (ominaiskäyrät). Vastuksen B jännite on ${{U}}\,\text{V}$.
- Kysymys: Kuinka suuri virta kulkee vastuksen B läpi? Vastaa milliampeereina.
- Kuvan vaihtoteksti: Kuvaaja. Vaaka-akselilla on virta (mA) ja pystyakselilla jännite (V). Suora A menee pisteeseen 500 mA, 10 V. Suora B menee pisteeseen 200 mA, 10 V.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$ ja suora B. Kysytään: virta $I$.
  2. **Idea.** Suora alkaa nollasta. Siksi voit käyttää Ohmin lakia.
  3. **Kaava.** Lue suoralta piste $200\,\text{mA}$, $10\,\text{V}$. Laske $R=U:I$ ja sitten $I=\dfrac{U}{R}$.
  4. **Yksiköt.** $R=10\,\text{V}:0{,}2\,\text{A}=50\,\Omega$
  5. **Sijoita.** $I=\dfrac{ {{U}}\,\text{V} }{ 50\,\Omega }$
  6. **Vastaus.** $I={{a}}\,\text{mA}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Virta on alle $200\,\text{mA}$, koska jännite on alle $10\,\text{V}$.
- Virhepalautteet:
  - `virta-b-toinen`: Katsoit väärää suoraa. Tarkista kirjain.

## 4. Sekakytkentä (fy6-4)

Suomi: Sekakytkentä · English: Series and parallel combined · Selkosuomi: Sekakytkentä

![Kytkentäkaavio: jännitelähde, vastus R1 ja sen jälkeen rinnan vastukset R2 ja R3.](../../../assets/pics/fy6/rutiini-sekakytkenta.png)

### Variantti `resistanssi`

**Suomi: esimerkki.** Piirissä $R_1=15{,}0\,\Omega$, $R_2=33{,}0\,\Omega$ ja $R_3=47{,}0\,\Omega$. Mikä on kytkennän kokonaisresistanssi? → **34{,}4 Ω**

- Tilanne: Piirissä $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $R_3={{r3}}\,\Omega$.
- Kysymys: Mikä on kytkennän kokonaisresistanssi?
- Kuvan vaihtoteksti: Kytkentäkaavio: jännitelähde, vastus R1 ja sen jälkeen rinnan vastukset R2 ja R3.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $R_3={{r3}}\,\Omega$. Kysytty: kokonaisresistanssi $R$.
  2. **Periaate.** Ensin yhdistetään rinnankytkentä yhdeksi vastukseksi, sitten lisätään sarjassa oleva vastus.
  3. **Kaava.** $R=R_1+R_{23}$, jossa $R_{23}=\dfrac{R_2R_3}{R_2+R_3}$
  4. **Muunnos.** Muunnoksia ei tarvita, kaikki ovat ohmeina.
  5. **Sijoitus.** $R_{23}=\dfrac{ {{r2}}\cdot {{r3}} }{ {{r2}}+{{r3}} }\,\Omega$, ja $R={{r1}}\,\Omega+R_{23}$
  6. **Vastaus.** $R={{a}}\,\Omega$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Kokonaisresistanssi on suurempi kuin $R_1$. Rinnankytkentä on pienempi kuin kumpikaan haara.
- Virhepalautteet:
  - `resistanssi-sarjassa`: Kaikki laskettiin sarjaan. $R_2$ ja $R_3$ ovat rinnan.
  - `resistanssi-kaanteis`: Laskit käänteisluvut yhteen mutta et kääntänyt tulosta. $R_{23}$ on summan $1:R_2+1:R_3$ käänteisluku.

**English: esimerkki.** In the circuit $R_1=15.0\,\Omega$, $R_2=33.0\,\Omega$ and $R_3=47.0\,\Omega$. What is the total resistance of the circuit? → **34.4 Ω**

- Tilanne: In the circuit $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ and $R_3={{r3}}\,\Omega$.
- Kysymys: What is the total resistance of the circuit?
- Kuvan vaihtoteksti: Circuit diagram: a voltage source, resistor R1 and then resistors R2 and R3 in parallel.
- Ratkaisu:
  1. **Given and asked.** Given: $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ and $R_3={{r3}}\,\Omega$. Asked: the total resistance $R$.
  2. **Principle.** First replace the parallel part by one resistor, then add the resistor in series.
  3. **Formula.** $R=R_1+R_{23}$, where $R_{23}=\dfrac{R_2R_3}{R_2+R_3}$
  4. **Conversion.** No conversions: everything is in ohms.
  5. **Substitution.** $R_{23}=\dfrac{ {{r2}}\cdot {{r3}} }{ {{r2}}+{{r3}} }\,\Omega$, and $R={{r1}}\,\Omega+R_{23}$
  6. **Answer.** $R={{a}}\,\Omega$. The data give the answer {{sn}} significant figures.
  7. **Check.** The total is larger than $R_1$. The parallel part is smaller than either branch.
- Virhepalautteet:
  - `resistanssi-sarjassa`: Everything was added in series. $R_2$ and $R_3$ are in parallel.
  - `resistanssi-kaanteis`: You added the reciprocals but did not invert the sum. $R_{23}$ is the reciprocal of $1:R_2+1:R_3$.

**Selkosuomi: esimerkki.** Piirissä $R_1=15{,}0\,\Omega$, $R_2=33{,}0\,\Omega$ ja $R_3=47{,}0\,\Omega$. Mikä on koko kytkennän resistanssi? → **34{,}4 Ω**

- Tilanne: Piirissä $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $R_3={{r3}}\,\Omega$.
- Kysymys: Mikä on koko kytkennän resistanssi?
- Kuvan vaihtoteksti: Piirikaavio. Vastus R1 on sarjassa. Vastukset R2 ja R3 ovat rinnan.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $R_3={{r3}}\,\Omega$. Kysytään: kokonaisresistanssi $R$.
  2. **Idea.** Laske ensin rinnakkain olevat vastukset yhdeksi. Lisää sitten sarjassa oleva vastus.
  3. **Kaava.** $R=R_1+R_{23}$, ja $R_{23}=\dfrac{R_2R_3}{R_2+R_3}$
  4. **Yksiköt.** Kaikki ovat jo ohmeina.
  5. **Sijoita.** $R_{23}=\dfrac{ {{r2}}\cdot {{r3}} }{ {{r2}}+{{r3}} }\,\Omega$, ja $R={{r1}}\,\Omega+R_{23}$
  6. **Vastaus.** $R={{a}}\,\Omega$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** $R$ on suurempi kuin $R_1$.
- Virhepalautteet:
  - `resistanssi-sarjassa`: $R_2$ ja $R_3$ ovat rinnan, eivät peräkkäin.
  - `resistanssi-kaanteis`: Muista lopuksi käänteisluku: $R_{23}$ on summan $1:R_2+1:R_3$ käänteisluku.

### Variantti `virta`

**Suomi: esimerkki.** Lähteen jännite on $12{,}0\,\text{V}$, ja $R_1=15{,}0\,\Omega$, $R_2=33{,}0\,\Omega$ ja $R_3=47{,}0\,\Omega$. Kuinka suuri virta kulkee lähteen läpi? → **0{,}349 A**

- Tilanne: Lähteen jännite on ${{U}}\,\text{V}$, ja $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $R_3={{r3}}\,\Omega$.
- Kysymys: Kuinka suuri virta kulkee lähteen läpi?
- Kuvan vaihtoteksti: Kytkentäkaavio: jännitelähde, vastus R1 ja sen jälkeen rinnan vastukset R2 ja R3.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $R_3={{r3}}\,\Omega$. Kysytty: päävirta $I$.
  2. **Periaate.** Koko piiri korvataan yhdellä resistanssilla, ja siihen sovelletaan Ohmin lakia.
  3. **Kaava.** $R=R_1+\dfrac{R_2R_3}{R_2+R_3}$ ja $I=\dfrac{U}{R}$
  4. **Muunnos.** Muunnoksia ei tarvita.
  5. **Sijoitus.** $R={{r1}}\,\Omega+\dfrac{ {{r2}}\cdot {{r3}} }{ {{r2}}+{{r3}} }\,\Omega$, ja $I={{U}}\,\text{V}:R$
  6. **Vastaus.** $I={{a}}\,\text{A}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Virta on pienempi kuin $U:R_1$, koska rinnankytkentäkin vastustaa virtaa.
- Virhepalautteet:
  - `virta-sarjassa`: Kaikki vastukset laskettiin sarjaan. $R_2$ ja $R_3$ ovat rinnan.
  - `virta-vain-r1`: Päävirta kulkee koko kytkennän läpi. Käytä kokonaisresistanssia.

**English: esimerkki.** The source voltage is $12.0\,\text{V}$, and $R_1=15.0\,\Omega$, $R_2=33.0\,\Omega$ and $R_3=47.0\,\Omega$. What is the current through the source? → **0.349 A**

- Tilanne: The source voltage is ${{U}}\,\text{V}$, and $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ and $R_3={{r3}}\,\Omega$.
- Kysymys: What is the current through the source?
- Kuvan vaihtoteksti: Circuit diagram: a voltage source, resistor R1 and then resistors R2 and R3 in parallel.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ and $R_3={{r3}}\,\Omega$. Asked: the main current $I$.
  2. **Principle.** Replace the whole circuit by one resistance and apply Ohm's law to it.
  3. **Formula.** $R=R_1+\dfrac{R_2R_3}{R_2+R_3}$ and $I=\dfrac{U}{R}$
  4. **Conversion.** No conversions are needed.
  5. **Substitution.** $R={{r1}}\,\Omega+\dfrac{ {{r2}}\cdot {{r3}} }{ {{r2}}+{{r3}} }\,\Omega$, and $I={{U}}\,\text{V}:R$
  6. **Answer.** $I={{a}}\,\text{A}$. The data give the answer {{sn}} significant figures.
  7. **Check.** The current is smaller than $U:R_1$, because the parallel part also resists it.
- Virhepalautteet:
  - `virta-sarjassa`: All resistors were added in series. $R_2$ and $R_3$ are in parallel.
  - `virta-vain-r1`: The main current flows through the whole circuit. Use the total resistance.

**Selkosuomi: esimerkki.** Lähteen jännite on $12{,}0\,\text{V}$. Lisäksi $R_1=15{,}0\,\Omega$, $R_2=33{,}0\,\Omega$ ja $R_3=47{,}0\,\Omega$. Kuinka suuri virta kulkee lähteen läpi? → **0{,}349 A**

- Tilanne: Lähteen jännite on ${{U}}\,\text{V}$. Lisäksi $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $R_3={{r3}}\,\Omega$.
- Kysymys: Kuinka suuri virta kulkee lähteen läpi?
- Kuvan vaihtoteksti: Piirikaavio. Vastus R1 on sarjassa. Vastukset R2 ja R3 ovat rinnan.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$, $R_1={{r1}}\,\Omega$, $R_2={{r2}}\,\Omega$ ja $R_3={{r3}}\,\Omega$. Kysytään: virta $I$.
  2. **Idea.** Laske ensin koko piirin resistanssi. Käytä sitten Ohmin lakia.
  3. **Kaava.** $R=R_1+\dfrac{R_2R_3}{R_2+R_3}$ ja $I=\dfrac{U}{R}$
  4. **Yksiköt.** Yksiköitä ei tarvitse muuttaa.
  5. **Sijoita.** $R={{r1}}\,\Omega+\dfrac{ {{r2}}\cdot {{r3}} }{ {{r2}}+{{r3}} }\,\Omega$, ja $I={{U}}\,\text{V}:R$
  6. **Vastaus.** $I={{a}}\,\text{A}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Virta on pienempi kuin $U:R_1$.
- Virhepalautteet:
  - `virta-sarjassa`: $R_2$ ja $R_3$ ovat rinnan.
  - `virta-vain-r1`: Käytä koko piirin resistanssia.

## 5. Haarautuva virtapiiri (fy6-5)

Suomi: Haarautuva virtapiiri · English: Branching circuit · Selkosuomi: Haarautuva virtapiiri

![Kaavio: virta I1 tulee haarautumiskohtaan ja jakautuu kahteen rinnakkaiseen haaraan: ylempänä R2 ja virta I2, alempana R3 ja virta I3.](../../../assets/pics/fy6/rutiini-haarat.png)

### Variantti `paavirta`

**Suomi: esimerkki.** Rinnakkaisissa haaroissa $R_2=22{,}0\,\Omega$, $R_3=33{,}0\,\Omega$ ja $I_2=0{,}300\,\text{A}$. Kuinka suuri virta $I_1$ tulee haarautumiskohtaan? → **0{,}500 A**

- Tilanne: Rinnakkaisissa haaroissa $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ ja $I_2={{i2}}\,\text{A}$.
- Kysymys: Kuinka suuri virta $I_1$ tulee haarautumiskohtaan?
- Kuvan vaihtoteksti: Kaavio: virta I1 tulee haarautumiskohtaan ja jakautuu kahteen rinnakkaiseen haaraan: ylempänä R2 ja virta I2, alempana R3 ja virta I3.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ ja $I_2={{i2}}\,\text{A}$. Kysytty: $I_1$.
  2. **Periaate.** Rinnakkaisissa haaroissa on sama jännite, ja haarautumiskohtaan tuleva virta on haarojen virtojen summa.
  3. **Kaava.** $U=R_2I_2$, $I_3=\dfrac{U}{R_3}$ ja $I_1=I_2+I_3$
  4. **Muunnos.** Muunnoksia ei tarvita.
  5. **Sijoitus.** $U={{r2}}\,\Omega\cdot {{i2}}\,\text{A}$, ja $I_1={{i2}}\,\text{A}+\dfrac{U}{ {{r3}}\,\Omega }$
  6. **Vastaus.** $I_1={{a}}\,\text{A}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Pienemmän resistanssin haarassa kulkee suurempi virta.
- Virhepalautteet:
  - `paavirta-sama`: Haaroihin ei mene samaa virtaa, kun vastukset ovat erisuuret. Rinnankytkennässä jännite on sama.
  - `paavirta-suhde`: Resistanssien suhde on väärin päin. Suuremman vastuksen haarassa virta on pienempi.

**English: esimerkki.** In the parallel branches $R_2=22.0\,\Omega$, $R_3=33.0\,\Omega$ and $I_2=0.300\,\text{A}$. What current $I_1$ enters the junction? → **0.500 A**

- Tilanne: In the parallel branches $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ and $I_2={{i2}}\,\text{A}$.
- Kysymys: What current $I_1$ enters the junction?
- Kuvan vaihtoteksti: Diagram: current I1 enters a junction and splits into two parallel branches: R2 with current I2 above, R3 with current I3 below.
- Ratkaisu:
  1. **Given and asked.** Given: $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ and $I_2={{i2}}\,\text{A}$. Asked: $I_1$.
  2. **Principle.** Parallel branches have the same voltage, and the current into a junction is the sum of the branch currents.
  3. **Formula.** $U=R_2I_2$, $I_3=\dfrac{U}{R_3}$ and $I_1=I_2+I_3$
  4. **Conversion.** No conversions are needed.
  5. **Substitution.** $U={{r2}}\,\Omega\cdot {{i2}}\,\text{A}$, and $I_1={{i2}}\,\text{A}+\dfrac{U}{ {{r3}}\,\Omega }$
  6. **Answer.** $I_1={{a}}\,\text{A}$. The data give the answer {{sn}} significant figures.
  7. **Check.** The branch with the smaller resistance carries the larger current.
- Virhepalautteet:
  - `paavirta-sama`: The branches do not carry the same current when the resistances differ. The voltage is the same.
  - `paavirta-suhde`: The ratio of the resistances is the wrong way round. The branch with the larger resistance carries less current.

**Selkosuomi: esimerkki.** Kaksi haaraa on rinnan. $R_2=22{,}0\,\Omega$, $R_3=33{,}0\,\Omega$ ja $I_2=0{,}300\,\text{A}$. Kuinka suuri virta $I_1$ tulee haarautumiskohtaan? → **0{,}500 A**

- Tilanne: Kaksi haaraa on rinnan. $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ ja $I_2={{i2}}\,\text{A}$.
- Kysymys: Kuinka suuri virta $I_1$ tulee haarautumiskohtaan?
- Kuvan vaihtoteksti: Kuva. Virta I1 jakautuu kahteen haaraan. Ylähaarassa on R2 ja virta I2. Alahaarassa on R3 ja virta I3.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ ja $I_2={{i2}}\,\text{A}$. Kysytään: $I_1$.
  2. **Idea.** Rinnakkaisissa haaroissa jännite on sama. Risteykseen tulee yhtä paljon virtaa kuin sieltä lähtee.
  3. **Kaava.** $U=R_2I_2$, $I_3=\dfrac{U}{R_3}$ ja $I_1=I_2+I_3$
  4. **Yksiköt.** Yksiköitä ei tarvitse muuttaa.
  5. **Sijoita.** $U={{r2}}\,\Omega\cdot {{i2}}\,\text{A}$, ja $I_1={{i2}}\,\text{A}+\dfrac{U}{ {{r3}}\,\Omega }$
  6. **Vastaus.** $I_1={{a}}\,\text{A}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Pieni resistanssi päästää enemmän virtaa.
- Virhepalautteet:
  - `paavirta-sama`: Vastukset ovat erisuuret, joten virrat ovat erisuuret.
  - `paavirta-suhde`: Suuri resistanssi päästää vähemmän virtaa.

### Variantti `haaravirta`

**Suomi: esimerkki.** Rinnakkaisissa haaroissa $R_2=22{,}0\,\Omega$, $R_3=33{,}0\,\Omega$ ja $I_2=0{,}300\,\text{A}$. Kuinka suuri virta $I_3$ kulkee alemmassa haarassa? → **0{,}200 A**

- Tilanne: Rinnakkaisissa haaroissa $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ ja $I_2={{i2}}\,\text{A}$.
- Kysymys: Kuinka suuri virta $I_3$ kulkee alemmassa haarassa?
- Kuvan vaihtoteksti: Kaavio: virta I1 tulee haarautumiskohtaan ja jakautuu kahteen rinnakkaiseen haaraan: ylempänä R2 ja virta I2, alempana R3 ja virta I3.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ ja $I_2={{i2}}\,\text{A}$. Kysytty: $I_3$.
  2. **Periaate.** Rinnakkaisissa haaroissa on sama jännite, ja haarautumiskohtaan tuleva virta on haarojen virtojen summa.
  3. **Kaava.** $U=R_2I_2$ ja $I_3=\dfrac{U}{R_3}$
  4. **Muunnos.** Muunnoksia ei tarvita.
  5. **Sijoitus.** $U={{r2}}\,\Omega\cdot {{i2}}\,\text{A}$, ja $I_3=\dfrac{U}{ {{r3}}\,\Omega }$
  6. **Vastaus.** $I_3={{a}}\,\text{A}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Pienemmän resistanssin haarassa kulkee suurempi virta.
- Virhepalautteet:
  - `haaravirta-suhde`: Resistanssien suhde on väärin päin. $I_3=I_2R_2:R_3$.
  - `haaravirta-jannite`: Tämä on haaran jännite voltteina. Jaa se vielä resistanssilla $R_3$.

**English: esimerkki.** In the parallel branches $R_2=22.0\,\Omega$, $R_3=33.0\,\Omega$ and $I_2=0.300\,\text{A}$. What current $I_3$ flows in the lower branch? → **0.200 A**

- Tilanne: In the parallel branches $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ and $I_2={{i2}}\,\text{A}$.
- Kysymys: What current $I_3$ flows in the lower branch?
- Kuvan vaihtoteksti: Diagram: current I1 enters a junction and splits into two parallel branches: R2 with current I2 above, R3 with current I3 below.
- Ratkaisu:
  1. **Given and asked.** Given: $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ and $I_2={{i2}}\,\text{A}$. Asked: $I_3$.
  2. **Principle.** Parallel branches have the same voltage, and the current into a junction is the sum of the branch currents.
  3. **Formula.** $U=R_2I_2$ and $I_3=\dfrac{U}{R_3}$
  4. **Conversion.** No conversions are needed.
  5. **Substitution.** $U={{r2}}\,\Omega\cdot {{i2}}\,\text{A}$, and $I_3=\dfrac{U}{ {{r3}}\,\Omega }$
  6. **Answer.** $I_3={{a}}\,\text{A}$. The data give the answer {{sn}} significant figures.
  7. **Check.** The branch with the smaller resistance carries the larger current.
- Virhepalautteet:
  - `haaravirta-suhde`: The ratio is the wrong way round. $I_3=I_2R_2:R_3$.
  - `haaravirta-jannite`: This is the branch voltage in volts. Divide it by $R_3$.

**Selkosuomi: esimerkki.** Kaksi haaraa on rinnan. $R_2=22{,}0\,\Omega$, $R_3=33{,}0\,\Omega$ ja $I_2=0{,}300\,\text{A}$. Kuinka suuri virta $I_3$ kulkee alahaarassa? → **0{,}200 A**

- Tilanne: Kaksi haaraa on rinnan. $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ ja $I_2={{i2}}\,\text{A}$.
- Kysymys: Kuinka suuri virta $I_3$ kulkee alahaarassa?
- Kuvan vaihtoteksti: Kuva. Virta I1 jakautuu kahteen haaraan. Ylähaarassa on R2 ja virta I2. Alahaarassa on R3 ja virta I3.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $R_2={{r2}}\,\Omega$, $R_3={{r3}}\,\Omega$ ja $I_2={{i2}}\,\text{A}$. Kysytään: $I_3$.
  2. **Idea.** Rinnakkaisissa haaroissa jännite on sama. Risteykseen tulee yhtä paljon virtaa kuin sieltä lähtee.
  3. **Kaava.** $U=R_2I_2$ ja $I_3=\dfrac{U}{R_3}$
  4. **Yksiköt.** Yksiköitä ei tarvitse muuttaa.
  5. **Sijoita.** $U={{r2}}\,\Omega\cdot {{i2}}\,\text{A}$, ja $I_3=\dfrac{U}{ {{r3}}\,\Omega }$
  6. **Vastaus.** $I_3={{a}}\,\text{A}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Pieni resistanssi päästää enemmän virtaa.
- Virhepalautteet:
  - `haaravirta-suhde`: Laske $I_3=I_2R_2:R_3$.
  - `haaravirta-jannite`: Tämä on jännite. Jaa se vielä $R_3$:lla.

## 6. Vastuksen teho (fy6-6)

Suomi: Vastuksen teho · English: Power in a resistor · Selkosuomi: Vastuksen teho

### Variantti `virrasta`

**Suomi: esimerkki.** Vastuksen resistanssi on $47{,}0\,\Omega$, ja sen läpi kulkee $0{,}250\,\text{A}$ virta. Mikä on vastuksen teho? → **2{,}94 W**

- Tilanne: Vastuksen resistanssi on ${{R}}\,\Omega$, ja sen läpi kulkee ${{I}}\,\text{A}$ virta.
- Kysymys: Mikä on vastuksen teho?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $R={{R}}\,\Omega$ ja $I={{I}}\,\text{A}$. Kysytty: teho $P$.
  2. **Periaate.** Joulen lain mukaan vastus muuttaa sähköenergiaa sisäenergiaksi.
  3. **Kaava.** $P=UI$ ja $U=RI$, joten $P=RI^2$.
  4. **Muunnos.** Muunnoksia ei tarvita.
  5. **Sijoitus.** $P={{R}}\,\Omega\cdot({{I}}\,\text{A})^2$
  6. **Vastaus.** $P={{a}}\,\text{W}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Teho kasvaa virran neliön mukana: kaksinkertainen virta antaa nelinkertaisen tehon.
- Virhepalautteet:
  - `virrasta-ei-nelio`: Virta jäi neliöimättä: $P=RI^2$.

**English: esimerkki.** A resistor of $47.0\,\Omega$ carries a current of $0.250\,\text{A}$. What is the power of the resistor? → **2.94 W**

- Tilanne: A resistor of ${{R}}\,\Omega$ carries a current of ${{I}}\,\text{A}$.
- Kysymys: What is the power of the resistor?
- Ratkaisu:
  1. **Given and asked.** Given: $R={{R}}\,\Omega$ and $I={{I}}\,\text{A}$. Asked: the power $P$.
  2. **Principle.** By Joule's law the resistor turns electrical energy into internal energy.
  3. **Formula.** $P=UI$ and $U=RI$, so $P=RI^2$.
  4. **Conversion.** No conversions are needed.
  5. **Substitution.** $P={{R}}\,\Omega\cdot({{I}}\,\text{A})^2$
  6. **Answer.** $P={{a}}\,\text{W}$. The data give the answer {{sn}} significant figures.
  7. **Check.** Power grows with the square of the current: twice the current gives four times the power.
- Virhepalautteet:
  - `virrasta-ei-nelio`: The current was not squared: $P=RI^2$.

**Selkosuomi: esimerkki.** Vastuksen resistanssi on $47{,}0\,\Omega$. Virta on $0{,}250\,\text{A}$. Mikä on vastuksen teho? → **2{,}94 W**

- Tilanne: Vastuksen resistanssi on ${{R}}\,\Omega$. Virta on ${{I}}\,\text{A}$.
- Kysymys: Mikä on vastuksen teho?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $R={{R}}\,\Omega$ ja $I={{I}}\,\text{A}$. Kysytään: teho $P$.
  2. **Idea.** Vastus lämpenee, kun virta kulkee sen läpi.
  3. **Kaava.** $P=UI$ ja $U=RI$, joten $P=RI^2$.
  4. **Yksiköt.** Yksiköitä ei tarvitse muuttaa.
  5. **Sijoita.** $P={{R}}\,\Omega\cdot({{I}}\,\text{A})^2$
  6. **Vastaus.** $P={{a}}\,\text{W}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Kun virta on kaksinkertainen, teho on nelinkertainen.
- Virhepalautteet:
  - `virrasta-ei-nelio`: Neliöi virta: $P=RI^2$.

### Variantti `jannitteesta`

**Suomi: esimerkki.** Vastuksen resistanssi on $33{,}0\,\Omega$, ja sen jännite on $12{,}0\,\text{V}$. Mikä on vastuksen teho? → **4{,}36 W**

- Tilanne: Vastuksen resistanssi on ${{R}}\,\Omega$, ja sen jännite on ${{U}}\,\text{V}$.
- Kysymys: Mikä on vastuksen teho?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$ ja $R={{R}}\,\Omega$. Kysytty: teho $P$.
  2. **Periaate.** Teho on jännitteen ja virran tulo, ja virta saadaan Ohmin laista.
  3. **Kaava.** $P=UI$ ja $I=\dfrac{U}{R}$, joten $P=\dfrac{U^2}{R}$.
  4. **Muunnos.** Muunnoksia ei tarvita.
  5. **Sijoitus.** $P=\dfrac{ ({{U}}\,\text{V})^2 }{ {{R}}\,\Omega }$
  6. **Vastaus.** $P={{a}}\,\text{W}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Samalla jännitteellä pienempi resistanssi antaa suuremman tehon.
- Virhepalautteet:
  - `jannitteesta-ei-nelio`: Tämä on virta. Jännite pitää neliöidä: $P=U^2:R$.

**English: esimerkki.** The voltage across a resistor of $33.0\,\Omega$ is $12.0\,\text{V}$. What is the power of the resistor? → **4.36 W**

- Tilanne: The voltage across a resistor of ${{R}}\,\Omega$ is ${{U}}\,\text{V}$.
- Kysymys: What is the power of the resistor?
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$ and $R={{R}}\,\Omega$. Asked: the power $P$.
  2. **Principle.** Power is voltage times current, and Ohm's law gives the current.
  3. **Formula.** $P=UI$ and $I=\dfrac{U}{R}$, so $P=\dfrac{U^2}{R}$.
  4. **Conversion.** No conversions are needed.
  5. **Substitution.** $P=\dfrac{ ({{U}}\,\text{V})^2 }{ {{R}}\,\Omega }$
  6. **Answer.** $P={{a}}\,\text{W}$. The data give the answer {{sn}} significant figures.
  7. **Check.** At the same voltage a smaller resistance gives a larger power.
- Virhepalautteet:
  - `jannitteesta-ei-nelio`: This is the current. Square the voltage: $P=U^2:R$.

**Selkosuomi: esimerkki.** Vastuksen resistanssi on $33{,}0\,\Omega$. Jännite on $12{,}0\,\text{V}$. Mikä on vastuksen teho? → **4{,}36 W**

- Tilanne: Vastuksen resistanssi on ${{R}}\,\Omega$. Jännite on ${{U}}\,\text{V}$.
- Kysymys: Mikä on vastuksen teho?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$ ja $R={{R}}\,\Omega$. Kysytään: teho $P$.
  2. **Idea.** Teho on jännite kertaa virta. Virta saadaan Ohmin laista.
  3. **Kaava.** $P=UI$ ja $I=\dfrac{U}{R}$, joten $P=\dfrac{U^2}{R}$.
  4. **Yksiköt.** Yksiköitä ei tarvitse muuttaa.
  5. **Sijoita.** $P=\dfrac{ ({{U}}\,\text{V})^2 }{ {{R}}\,\Omega }$
  6. **Vastaus.** $P={{a}}\,\text{W}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Samalla jännitteellä pienempi resistanssi antaa suuremman tehon.
- Virhepalautteet:
  - `jannitteesta-ei-nelio`: Neliöi jännite: $P=U^2:R$.

### Variantti `resistanssi`

**Suomi: esimerkki.** Lämmitysvastuksen teho on $6{,}00\,\text{W}$, kun sen jännite on $12{,}0\,\text{V}$. Mikä on vastuksen resistanssi? → **24{,}0 Ω**

- Tilanne: Lämmitysvastuksen teho on ${{P}}\,\text{W}$, kun sen jännite on ${{U}}\,\text{V}$.
- Kysymys: Mikä on vastuksen resistanssi?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{W}$ ja $U={{U}}\,\text{V}$. Kysytty: resistanssi $R$.
  2. **Periaate.** Teho riippuu jännitteestä ja resistanssista.
  3. **Kaava.** $P=\dfrac{U^2}{R}$, josta $R=\dfrac{U^2}{P}$.
  4. **Muunnos.** Muunnoksia ei tarvita.
  5. **Sijoitus.** $R=\dfrac{ ({{U}}\,\text{V})^2 }{ {{P}}\,\text{W} }$
  6. **Vastaus.** $R={{a}}\,\Omega$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** $\text{V}^2:\text{W}=\Omega$, joten yksikkö on oikea.
- Virhepalautteet:
  - `resistanssi-ei-nelio`: Jännite jäi neliöimättä: $R=U^2:P$.
  - `resistanssi-vaarin`: Osamäärä on väärin päin: $R=U^2:P$.

**English: esimerkki.** A heating resistor has a power of $6.00\,\text{W}$ when the voltage across it is $12.0\,\text{V}$. What is its resistance? → **24.0 Ω**

- Tilanne: A heating resistor has a power of ${{P}}\,\text{W}$ when the voltage across it is ${{U}}\,\text{V}$.
- Kysymys: What is its resistance?
- Ratkaisu:
  1. **Given and asked.** Given: $P={{P}}\,\text{W}$ and $U={{U}}\,\text{V}$. Asked: the resistance $R$.
  2. **Principle.** The power depends on the voltage and the resistance.
  3. **Formula.** $P=\dfrac{U^2}{R}$, so $R=\dfrac{U^2}{P}$.
  4. **Conversion.** No conversions are needed.
  5. **Substitution.** $R=\dfrac{ ({{U}}\,\text{V})^2 }{ {{P}}\,\text{W} }$
  6. **Answer.** $R={{a}}\,\Omega$. The data give the answer {{sn}} significant figures.
  7. **Check.** $\text{V}^2:\text{W}=\Omega$, so the unit is right.
- Virhepalautteet:
  - `resistanssi-ei-nelio`: The voltage was not squared: $R=U^2:P$.
  - `resistanssi-vaarin`: The fraction is upside down: $R=U^2:P$.

**Selkosuomi: esimerkki.** Lämmitysvastuksen teho on $6{,}00\,\text{W}$. Jännite on $12{,}0\,\text{V}$. Mikä on vastuksen resistanssi? → **24{,}0 Ω**

- Tilanne: Lämmitysvastuksen teho on ${{P}}\,\text{W}$. Jännite on ${{U}}\,\text{V}$.
- Kysymys: Mikä on vastuksen resistanssi?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $P={{P}}\,\text{W}$ ja $U={{U}}\,\text{V}$. Kysytään: resistanssi $R$.
  2. **Idea.** Teho riippuu jännitteestä ja resistanssista.
  3. **Kaava.** $P=\dfrac{U^2}{R}$, joten $R=\dfrac{U^2}{P}$.
  4. **Yksiköt.** Yksiköitä ei tarvitse muuttaa.
  5. **Sijoita.** $R=\dfrac{ ({{U}}\,\text{V})^2 }{ {{P}}\,\text{W} }$
  6. **Vastaus.** $R={{a}}\,\Omega$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** $\text{V}^2:\text{W}=\Omega$, joten yksikkö on ohmi.
- Virhepalautteet:
  - `resistanssi-ei-nelio`: Neliöi jännite: $R=U^2:P$.
  - `resistanssi-vaarin`: Osamäärä on väärin päin. Laske $R=U^2:P$.

## 7. Sähkölaskun energia (fy6-7)

Suomi: Sähkölaskun energia · English: Energy on the electricity bill · Selkosuomi: Sähkölaskun energia

![Piirros: lämmityspatteri, kello ja sähkömittari.](../../../assets/pics/fy6/rutiini-sahkolasku.png)

### Variantti `tunnit`

**Suomi: esimerkki.** Laitteen teho on $2{,}20\,\text{kW}$, ja se on päällä $1{,}25\,\text{h}$ vuorokaudessa. Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa? → **82{,}5 kWh**

- Tilanne: Laitteen teho on ${{P}}\,\text{kW}$, ja se on päällä ${{t}}\,\text{h}$ vuorokaudessa.
- Kysymys: Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa?
- Kuvan vaihtoteksti: Piirros: lämmityspatteri, kello ja sähkömittari.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, ${{t}}\,\text{h}$ vuorokaudessa ja $30$ vuorokautta. Kysytty: energia $E$.
  2. **Periaate.** Energia on tehon ja käyttöajan tulo.
  3. **Kaava.** $E=Pt$, jossa $t$ on koko käyttöaika.
  4. **Muunnos.** Teho on kilowatteina ja aika tunteina, joten energia saadaan suoraan kilowattitunteina.
  5. **Sijoitus.** $E=30\cdot {{P}}\,\text{kW}\cdot {{t}}\,\text{h}$
  6. **Vastaus.** $E={{a}}\,\text{kWh}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Suurempi teho tai pidempi käyttö kuluttaa enemmän energiaa.
- Virhepalautteet:
  - `tunnit-vrk`: Tämä on yhden vuorokauden energia. Kysytään $30$ vuorokautta.

**English: esimerkki.** A device has a power of $2.20\,\text{kW}$ and is on for $1.25\,\text{h}$ a day. How much electrical energy does it use in $30$ days? → **82.5 kWh**

- Tilanne: A device has a power of ${{P}}\,\text{kW}$ and is on for ${{t}}\,\text{h}$ a day.
- Kysymys: How much electrical energy does it use in $30$ days?
- Kuvan vaihtoteksti: Drawing: a radiator, a clock and an electricity meter.
- Ratkaisu:
  1. **Given and asked.** Given: $P={{P}}\,\text{kW}$, ${{t}}\,\text{h}$ a day and $30$ days. Asked: the energy $E$.
  2. **Principle.** Energy is power times the time of use.
  3. **Formula.** $E=Pt$, where $t$ is the total time of use.
  4. **Conversion.** Power in kilowatts and time in hours give the energy directly in kilowatt hours.
  5. **Substitution.** $E=30\cdot {{P}}\,\text{kW}\cdot {{t}}\,\text{h}$
  6. **Answer.** $E={{a}}\,\text{kWh}$. The data give the answer {{sn}} significant figures.
  7. **Check.** More power or longer use takes more energy.
- Virhepalautteet:
  - `tunnit-vrk`: This is the energy for one day. The question asks for $30$ days.

**Selkosuomi: esimerkki.** Laitteen teho on $2{,}20\,\text{kW}$. Se on päällä $1{,}25\,\text{h}$ joka vuorokausi. Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa? → **82{,}5 kWh**

- Tilanne: Laitteen teho on ${{P}}\,\text{kW}$. Se on päällä ${{t}}\,\text{h}$ joka vuorokausi.
- Kysymys: Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa?
- Kuvan vaihtoteksti: Kuvassa on lämpöpatteri, kello ja sähkömittari.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $P={{P}}\,\text{kW}$, ${{t}}\,\text{h}$ vuorokaudessa ja $30$ vuorokautta. Kysytään: energia $E$.
  2. **Idea.** Energia on teho kertaa aika.
  3. **Kaava.** $E=Pt$, jossa $t$ on koko aika.
  4. **Yksiköt.** Teho on kilowatteina ja aika tunteina, joten energia saadaan suoraan kilowattitunteina.
  5. **Sijoita.** $E=30\cdot {{P}}\,\text{kW}\cdot {{t}}\,\text{h}$
  6. **Vastaus.** $E={{a}}\,\text{kWh}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Vastauksen yksikkö on kilowattitunti.
- Virhepalautteet:
  - `tunnit-vrk`: Tämä on vain yhden päivän energia. Kerro luvulla $30$.

### Variantti `minuutit`

**Suomi: esimerkki.** Laitteen teho on $0{,}100\,\text{kW}$, ja se on päällä $10{,}0\,\text{min}$ vuorokaudessa. Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa? → **0{,}500 kWh**

- Tilanne: Laitteen teho on ${{P}}\,\text{kW}$, ja se on päällä ${{t}}\,\text{min}$ vuorokaudessa.
- Kysymys: Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa?
- Kuvan vaihtoteksti: Piirros: lämmityspatteri, kello ja sähkömittari.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $P={{P}}\,\text{kW}$, ${{t}}\,\text{min}$ vuorokaudessa ja $30$ vuorokautta. Kysytty: energia $E$.
  2. **Periaate.** Energia on tehon ja käyttöajan tulo.
  3. **Kaava.** $E=Pt$, jossa $t$ on koko käyttöaika.
  4. **Muunnos.** Aika muunnetaan tunneiksi: $1\,\text{h}=60\,\text{min}$.
  5. **Sijoitus.** $E=30\cdot {{P}}\,\text{kW}\cdot\dfrac{ {{t}} }{60}\,\text{h}$
  6. **Vastaus.** $E={{a}}\,\text{kWh}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Suurempi teho tai pidempi käyttö kuluttaa enemmän energiaa.
- Virhepalautteet:
  - `minuutit-vrk`: Tämä on yhden vuorokauden energia. Kysytään $30$ vuorokautta.
  - `minuutit-min`: Minuutit on käytetty tunteina. Muunna ensin aika tunneiksi.

**English: esimerkki.** A device has a power of $0.100\,\text{kW}$ and is on for $10.0\,\text{min}$ a day. How much electrical energy does it use in $30$ days? → **0.500 kWh**

- Tilanne: A device has a power of ${{P}}\,\text{kW}$ and is on for ${{t}}\,\text{min}$ a day.
- Kysymys: How much electrical energy does it use in $30$ days?
- Kuvan vaihtoteksti: Drawing: a radiator, a clock and an electricity meter.
- Ratkaisu:
  1. **Given and asked.** Given: $P={{P}}\,\text{kW}$, ${{t}}\,\text{min}$ a day and $30$ days. Asked: the energy $E$.
  2. **Principle.** Energy is power times the time of use.
  3. **Formula.** $E=Pt$, where $t$ is the total time of use.
  4. **Conversion.** Convert the time to hours: $1\,\text{h}=60\,\text{min}$.
  5. **Substitution.** $E=30\cdot {{P}}\,\text{kW}\cdot\dfrac{ {{t}} }{60}\,\text{h}$
  6. **Answer.** $E={{a}}\,\text{kWh}$. The data give the answer {{sn}} significant figures.
  7. **Check.** More power or longer use takes more energy.
- Virhepalautteet:
  - `minuutit-vrk`: This is the energy for one day. The question asks for $30$ days.
  - `minuutit-min`: Minutes were used as hours. Convert the time to hours first.

**Selkosuomi: esimerkki.** Laitteen teho on $0{,}100\,\text{kW}$. Se on päällä $10{,}0\,\text{min}$ joka vuorokausi. Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa? → **0{,}500 kWh**

- Tilanne: Laitteen teho on ${{P}}\,\text{kW}$. Se on päällä ${{t}}\,\text{min}$ joka vuorokausi.
- Kysymys: Kuinka paljon sähköenergiaa laite käyttää $30$ vuorokaudessa?
- Kuvan vaihtoteksti: Kuvassa on lämpöpatteri, kello ja sähkömittari.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $P={{P}}\,\text{kW}$, ${{t}}\,\text{min}$ vuorokaudessa ja $30$ vuorokautta. Kysytään: energia $E$.
  2. **Idea.** Energia on teho kertaa aika.
  3. **Kaava.** $E=Pt$, jossa $t$ on koko aika.
  4. **Yksiköt.** Aika muunnetaan tunneiksi: $1\,\text{h}=60\,\text{min}$.
  5. **Sijoita.** $E=30\cdot {{P}}\,\text{kW}\cdot\dfrac{ {{t}} }{60}\,\text{h}$
  6. **Vastaus.** $E={{a}}\,\text{kWh}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Vastauksen yksikkö on kilowattitunti.
- Virhepalautteet:
  - `minuutit-vrk`: Tämä on vain yhden päivän energia. Kerro luvulla $30$.
  - `minuutit-min`: Muuta ensin minuutit tunneiksi.

## 8. Sulake ja ryhmäjohdon virta (fy6-15)

Suomi: Sulake ja ryhmäjohdon virta · English: Fuse and current of a branch circuit · Selkosuomi: Sulake ja virta

![Kytkentäkaavio: vaihtojännitelähde, sulake ja kolme rinnankytkettyä laitetta, joiden tehot ovat P1, P2 ja P3.](../../../assets/pics/fy6/rutiini-sulake.png)

### Variantti `virta`

**Suomi: esimerkki.** Saman sulakkeen takana ovat laitteet, joiden tehot ovat $850\,\text{W}$, $455\,\text{W}$ ja $75{,}0\,\text{W}$. Verkkojännite on $230\,\text{V}$. Kuinka suuri virta kulkee sulakkeen läpi? → **6{,}00 A**

- Tilanne: Saman sulakkeen takana ovat laitteet, joiden tehot ovat ${{p1}}\,\text{W}$, ${{p2}}\,\text{W}$ ja ${{p3}}\,\text{W}$. Verkkojännite on $230\,\text{V}$.
- Kysymys: Kuinka suuri virta kulkee sulakkeen läpi?
- Kuvan vaihtoteksti: Kytkentäkaavio: vaihtojännitelähde, sulake ja kolme rinnankytkettyä laitetta, joiden tehot ovat P1, P2 ja P3.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: tehot ${{p1}}\,\text{W}$, ${{p2}}\,\text{W}$ ja ${{p3}}\,\text{W}$ sekä $U=230\,\text{V}$. Kysytty: ryhmäjohdon virta.
  2. **Periaate.** Laitteet ovat rinnan, joten niiden virrat lasketaan yhteen sulakkeessa.
  3. **Kaava.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Muunnos.** Tehot ovat jo watteina.
  5. **Sijoitus.** $I=\dfrac{ {{p1}}\,\text{W}+{{p2}}\,\text{W}+{{p3}}\,\text{W} }{230\,\text{V}}$
  6. **Vastaus.** $I={{a}}\,\text{A}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Mitä enemmän laitteita on päällä, sitä suurempi virta sulakkeen läpi kulkee.
- Virhepalautteet:
  - `virta-suurin`: Laskit vain yhden laitteen virran. Sulakkeen läpi kulkevat kaikkien virrat.

**English: esimerkki.** Behind one fuse there are devices with powers $850\,\text{W}$, $455\,\text{W}$ and $75.0\,\text{W}$. The mains voltage is $230\,\text{V}$. What current flows through the fuse? → **6.00 A**

- Tilanne: Behind one fuse there are devices with powers ${{p1}}\,\text{W}$, ${{p2}}\,\text{W}$ and ${{p3}}\,\text{W}$. The mains voltage is $230\,\text{V}$.
- Kysymys: What current flows through the fuse?
- Kuvan vaihtoteksti: Circuit diagram: an AC source, a fuse and three devices in parallel with powers P1, P2 and P3.
- Ratkaisu:
  1. **Given and asked.** Given: powers ${{p1}}\,\text{W}$, ${{p2}}\,\text{W}$ and ${{p3}}\,\text{W}$ and $U=230\,\text{V}$. Asked: the current of the branch circuit.
  2. **Principle.** The devices are in parallel, so their currents add in the fuse.
  3. **Formula.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Conversion.** The powers are already in watts.
  5. **Substitution.** $I=\dfrac{ {{p1}}\,\text{W}+{{p2}}\,\text{W}+{{p3}}\,\text{W} }{230\,\text{V}}$
  6. **Answer.** $I={{a}}\,\text{A}$. The data give the answer {{sn}} significant figures.
  7. **Check.** The more devices are on, the larger the current through the fuse.
- Virhepalautteet:
  - `virta-suurin`: You used only one device. All the currents pass through the fuse.

**Selkosuomi: esimerkki.** Yhden sulakkeen takana on kolme laitetta. Niiden tehot ovat $850\,\text{W}$, $455\,\text{W}$ ja $75{,}0\,\text{W}$. Jännite on $230\,\text{V}$. Kuinka suuri virta kulkee sulakkeen läpi? → **6{,}00 A**

- Tilanne: Yhden sulakkeen takana on kolme laitetta. Niiden tehot ovat ${{p1}}\,\text{W}$, ${{p2}}\,\text{W}$ ja ${{p3}}\,\text{W}$. Jännite on $230\,\text{V}$.
- Kysymys: Kuinka suuri virta kulkee sulakkeen läpi?
- Kuvan vaihtoteksti: Piirikaavio. Sulakkeen takana on kolme laitetta rinnan: P1, P2 ja P3.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: tehot ${{p1}}\,\text{W}$, ${{p2}}\,\text{W}$ ja ${{p3}}\,\text{W}$ ja $U=230\,\text{V}$. Kysytään: sulakkeen läpi kulkeva virta.
  2. **Idea.** Laitteet ovat rinnan. Sulakkeessa niiden virrat lasketaan yhteen.
  3. **Kaava.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Yksiköt.** Tehot ovat jo watteina.
  5. **Sijoita.** $I=\dfrac{ {{p1}}\,\text{W}+{{p2}}\,\text{W}+{{p3}}\,\text{W} }{230\,\text{V}}$
  6. **Vastaus.** $I={{a}}\,\text{A}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Mitä useampi laite on päällä, sitä suurempi virta on.
- Virhepalautteet:
  - `virta-suurin`: Laske kaikkien laitteiden virrat yhteen.

### Variantti `ylikuorma-ei`

**Suomi: esimerkki.** Saman sulakkeen takana ovat laitteet, joiden tehot ovat $1{,}50\,\text{kW}$, $1{,}00\,\text{kW}$ ja $0{,}450\,\text{kW}$. Verkkojännite on $230\,\text{V}$. Sulake on $16\,\text{A}$. Ylikuormittuuko ryhmäjohto, eli onko virta suurempi kuin sulakkeen $16\,\text{A}$? → **Ei: virta on alle $16\,\text{A}$.**

- Tilanne: Saman sulakkeen takana ovat laitteet, joiden tehot ovat ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ ja ${{p3}}\,\text{kW}$. Verkkojännite on $230\,\text{V}$. Sulake on $16\,\text{A}$.
- Kysymys: Ylikuormittuuko ryhmäjohto, eli onko virta suurempi kuin sulakkeen $16\,\text{A}$?
- Vaihtoehdot: Ei: virta on alle $16\,\text{A}$. / Kyllä: virta on yli $16\,\text{A}$.
- Kuvan vaihtoteksti: Kytkentäkaavio: vaihtojännitelähde, sulake ja kolme rinnankytkettyä laitetta, joiden tehot ovat P1, P2 ja P3.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: tehot ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ ja ${{p3}}\,\text{kW}$ sekä $U=230\,\text{V}$. Kysytty: ryhmäjohdon virta.
  2. **Periaate.** Laitteet ovat rinnan, joten niiden virrat lasketaan yhteen sulakkeessa.
  3. **Kaava.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Muunnos.** Kun jännite ilmoitetaan kilovoltteina, $U=0{,}230\,\text{kV}$, tehot voi pitää kilowatteina.
  5. **Sijoitus.** Laitteiden yhteisteho on $P=({{p1}}+{{p2}}+{{p3}})\,\text{kW}$. Sitä verrataan tehoon, jolla virta on $16\,\text{A}$: $P_\text{max}=UI=0{,}230\,\text{kV}\cdot16\,\text{A}=3{,}68\,\text{kW}$.
  6. **Vastaus.** $P<3{,}68\,\text{kW}$, joten $I<16\,\text{A}$ eikä johto ylikuormitu.
  7. **Järkevyys.** Ylikuormitettu sulake katkaisee virran ajan kuluessa ja suojaa johtoa.
- Virhepalautteet:
  - `ylikuorma-kylla`: Laske virta $I=P:U$ ja vertaa sitä rajaan. Tehoja ei verrata ampeereihin.

**English: esimerkki.** Behind one fuse there are devices with powers $1.50\,\text{kW}$, $1.00\,\text{kW}$ and $0.450\,\text{kW}$. The mains voltage is $230\,\text{V}$. The fuse is rated $16\,\text{A}$. Is the branch circuit overloaded, that is, is the current larger than the $16\,\text{A}$ of the fuse? → **No: the current is below $16\,\text{A}$.**

- Tilanne: Behind one fuse there are devices with powers ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ and ${{p3}}\,\text{kW}$. The mains voltage is $230\,\text{V}$. The fuse is rated $16\,\text{A}$.
- Kysymys: Is the branch circuit overloaded, that is, is the current larger than the $16\,\text{A}$ of the fuse?
- Vaihtoehdot: No: the current is below $16\,\text{A}$. / Yes: the current is above $16\,\text{A}$.
- Kuvan vaihtoteksti: Circuit diagram: an AC source, a fuse and three devices in parallel with powers P1, P2 and P3.
- Ratkaisu:
  1. **Given and asked.** Given: powers ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ and ${{p3}}\,\text{kW}$ and $U=230\,\text{V}$. Asked: the current of the branch circuit.
  2. **Principle.** The devices are in parallel, so their currents add in the fuse.
  3. **Formula.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Conversion.** With the voltage in kilovolts, $U=0.230\,\text{kV}$, the powers can stay in kilowatts.
  5. **Substitution.** The total power of the devices is $P=({{p1}}+{{p2}}+{{p3}})\,\text{kW}$. Compare it with the power at which the current is $16\,\text{A}$: $P_\text{max}=UI=0.230\,\text{kV}\cdot16\,\text{A}=3.68\,\text{kW}$.
  6. **Answer.** $P<3.68\,\text{kW}$, so $I<16\,\text{A}$ and the circuit is not overloaded.
  7. **Check.** An overloaded fuse opens the circuit after a while and protects the wire.
- Virhepalautteet:
  - `ylikuorma-kylla`: Calculate $I=P:U$ and compare it with the rating. Do not compare watts with amperes.

**Selkosuomi: esimerkki.** Yhden sulakkeen takana on kolme laitetta. Niiden tehot ovat $1{,}50\,\text{kW}$, $1{,}00\,\text{kW}$ ja $0{,}450\,\text{kW}$. Jännite on $230\,\text{V}$. Sulakkeen raja on $16\,\text{A}$. Ylikuormittuuko johto? Toisin sanoen: onko virta suurempi kuin $16\,\text{A}$? → **Ei. Virta on alle $16\,\text{A}$.**

- Tilanne: Yhden sulakkeen takana on kolme laitetta. Niiden tehot ovat ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ ja ${{p3}}\,\text{kW}$. Jännite on $230\,\text{V}$. Sulakkeen raja on $16\,\text{A}$.
- Kysymys: Ylikuormittuuko johto? Toisin sanoen: onko virta suurempi kuin $16\,\text{A}$?
- Vaihtoehdot: Ei. Virta on alle $16\,\text{A}$. / Kyllä. Virta on yli $16\,\text{A}$.
- Kuvan vaihtoteksti: Piirikaavio. Sulakkeen takana on kolme laitetta rinnan: P1, P2 ja P3.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: tehot ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ ja ${{p3}}\,\text{kW}$ ja $U=230\,\text{V}$. Kysytään: sulakkeen läpi kulkeva virta.
  2. **Idea.** Laitteet ovat rinnan. Sulakkeessa niiden virrat lasketaan yhteen.
  3. **Kaava.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Yksiköt.** Muuta jännite kilovolteiksi: $U=0{,}230\,\text{kV}$. Tehot voivat olla kilowatteina.
  5. **Sijoita.** Laitteiden teho yhteensä on $P=({{p1}}+{{p2}}+{{p3}})\,\text{kW}$. Vertaa sitä tehoon, jolla virta on $16\,\text{A}$: $P_\text{max}=UI=0{,}230\,\text{kV}\cdot16\,\text{A}=3{,}68\,\text{kW}$.
  6. **Vastaus.** $P<3{,}68\,\text{kW}$, joten $I<16\,\text{A}$. Johto ei ylikuormitu.
  7. **Tarkista.** Jos virta on liian suuri, sulake katkaisee sen jonkin ajan kuluttua.
- Virhepalautteet:
  - `ylikuorma-kylla`: Laske ensin virta $I=P:U$.

### Variantti `ylikuorma-kylla`

**Suomi: esimerkki.** Saman sulakkeen takana ovat laitteet, joiden tehot ovat $2{,}00\,\text{kW}$, $2{,}10\,\text{kW}$ ja $0{,}600\,\text{kW}$. Verkkojännite on $230\,\text{V}$. Sulake on $16\,\text{A}$. Ylikuormittuuko ryhmäjohto, eli onko virta suurempi kuin sulakkeen $16\,\text{A}$? → **Kyllä: virta on yli $16\,\text{A}$.**

- Tilanne: Saman sulakkeen takana ovat laitteet, joiden tehot ovat ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ ja ${{p3}}\,\text{kW}$. Verkkojännite on $230\,\text{V}$. Sulake on $16\,\text{A}$.
- Kysymys: Ylikuormittuuko ryhmäjohto, eli onko virta suurempi kuin sulakkeen $16\,\text{A}$?
- Vaihtoehdot: Ei: virta on alle $16\,\text{A}$. / Kyllä: virta on yli $16\,\text{A}$.
- Kuvan vaihtoteksti: Kytkentäkaavio: vaihtojännitelähde, sulake ja kolme rinnankytkettyä laitetta, joiden tehot ovat P1, P2 ja P3.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: tehot ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ ja ${{p3}}\,\text{kW}$ sekä $U=230\,\text{V}$. Kysytty: ryhmäjohdon virta.
  2. **Periaate.** Laitteet ovat rinnan, joten niiden virrat lasketaan yhteen sulakkeessa.
  3. **Kaava.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Muunnos.** Kun jännite ilmoitetaan kilovoltteina, $U=0{,}230\,\text{kV}$, tehot voi pitää kilowatteina.
  5. **Sijoitus.** Laitteiden yhteisteho on $P=({{p1}}+{{p2}}+{{p3}})\,\text{kW}$. Sitä verrataan tehoon, jolla virta on $16\,\text{A}$: $P_\text{max}=UI=0{,}230\,\text{kV}\cdot16\,\text{A}=3{,}68\,\text{kW}$.
  6. **Vastaus.** $P>3{,}68\,\text{kW}$, joten $I>16\,\text{A}$ ja johto ylikuormittuu.
  7. **Järkevyys.** Ylikuormitettu sulake katkaisee virran ajan kuluessa ja suojaa johtoa.
- Virhepalautteet:
  - `ylikuorma-ei`: Laske kaikkien laitteiden yhteinen virta ja vertaa sitä rajaan.

**English: esimerkki.** Behind one fuse there are devices with powers $2.00\,\text{kW}$, $2.10\,\text{kW}$ and $0.600\,\text{kW}$. The mains voltage is $230\,\text{V}$. The fuse is rated $16\,\text{A}$. Is the branch circuit overloaded, that is, is the current larger than the $16\,\text{A}$ of the fuse? → **Yes: the current is above $16\,\text{A}$.**

- Tilanne: Behind one fuse there are devices with powers ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ and ${{p3}}\,\text{kW}$. The mains voltage is $230\,\text{V}$. The fuse is rated $16\,\text{A}$.
- Kysymys: Is the branch circuit overloaded, that is, is the current larger than the $16\,\text{A}$ of the fuse?
- Vaihtoehdot: No: the current is below $16\,\text{A}$. / Yes: the current is above $16\,\text{A}$.
- Kuvan vaihtoteksti: Circuit diagram: an AC source, a fuse and three devices in parallel with powers P1, P2 and P3.
- Ratkaisu:
  1. **Given and asked.** Given: powers ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ and ${{p3}}\,\text{kW}$ and $U=230\,\text{V}$. Asked: the current of the branch circuit.
  2. **Principle.** The devices are in parallel, so their currents add in the fuse.
  3. **Formula.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Conversion.** With the voltage in kilovolts, $U=0.230\,\text{kV}$, the powers can stay in kilowatts.
  5. **Substitution.** The total power of the devices is $P=({{p1}}+{{p2}}+{{p3}})\,\text{kW}$. Compare it with the power at which the current is $16\,\text{A}$: $P_\text{max}=UI=0.230\,\text{kV}\cdot16\,\text{A}=3.68\,\text{kW}$.
  6. **Answer.** $P>3.68\,\text{kW}$, so $I>16\,\text{A}$ and the circuit is overloaded.
  7. **Check.** An overloaded fuse opens the circuit after a while and protects the wire.
- Virhepalautteet:
  - `ylikuorma-ei`: Add up the current of all the devices and compare it with the rating.

**Selkosuomi: esimerkki.** Yhden sulakkeen takana on kolme laitetta. Niiden tehot ovat $2{,}00\,\text{kW}$, $2{,}10\,\text{kW}$ ja $0{,}600\,\text{kW}$. Jännite on $230\,\text{V}$. Sulakkeen raja on $16\,\text{A}$. Ylikuormittuuko johto? Toisin sanoen: onko virta suurempi kuin $16\,\text{A}$? → **Kyllä. Virta on yli $16\,\text{A}$.**

- Tilanne: Yhden sulakkeen takana on kolme laitetta. Niiden tehot ovat ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ ja ${{p3}}\,\text{kW}$. Jännite on $230\,\text{V}$. Sulakkeen raja on $16\,\text{A}$.
- Kysymys: Ylikuormittuuko johto? Toisin sanoen: onko virta suurempi kuin $16\,\text{A}$?
- Vaihtoehdot: Ei. Virta on alle $16\,\text{A}$. / Kyllä. Virta on yli $16\,\text{A}$.
- Kuvan vaihtoteksti: Piirikaavio. Sulakkeen takana on kolme laitetta rinnan: P1, P2 ja P3.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: tehot ${{p1}}\,\text{kW}$, ${{p2}}\,\text{kW}$ ja ${{p3}}\,\text{kW}$ ja $U=230\,\text{V}$. Kysytään: sulakkeen läpi kulkeva virta.
  2. **Idea.** Laitteet ovat rinnan. Sulakkeessa niiden virrat lasketaan yhteen.
  3. **Kaava.** $I=\dfrac{P_1+P_2+P_3}{U}$
  4. **Yksiköt.** Muuta jännite kilovolteiksi: $U=0{,}230\,\text{kV}$. Tehot voivat olla kilowatteina.
  5. **Sijoita.** Laitteiden teho yhteensä on $P=({{p1}}+{{p2}}+{{p3}})\,\text{kW}$. Vertaa sitä tehoon, jolla virta on $16\,\text{A}$: $P_\text{max}=UI=0{,}230\,\text{kV}\cdot16\,\text{A}=3{,}68\,\text{kW}$.
  6. **Vastaus.** $P>3{,}68\,\text{kW}$, joten $I>16\,\text{A}$. Johto ylikuormittuu eli siinä on liikaa virtaa.
  7. **Tarkista.** Jos virta on liian suuri, sulake katkaisee sen jonkin ajan kuluttua.
- Virhepalautteet:
  - `ylikuorma-ei`: Laske kaikki virrat yhteen ja vertaa rajaan.

## 9. Sisäinen resistanssi (fy6-8)

Suomi: Sisäinen resistanssi · English: Internal resistance · Selkosuomi: Pariston sisäinen resistanssi

### Variantti `resistanssi`

**Suomi: esimerkki.** AA-pariston napajännite on $1{,}48\,\text{V}$, kun virta on $0{,}200\,\text{A}$, ja $1{,}24\,\text{V}$, kun virta on $0{,}800\,\text{A}$. Mikä on sisäinen resistanssi? → **0{,}40 Ω**

- Tilanne: (aa) AA-pariston napajännite on ${{u1}}\,\text{V}$, kun virta on ${{i1}}\,\text{A}$, ja ${{u2}}\,\text{V}$, kun virta on ${{i2}}\,\text{A}$. / (yhdeksan) Yhdeksän voltin pariston napajännite on ${{u1}}\,\text{V}$, kun virta on ${{i1}}\,\text{A}$, ja ${{u2}}\,\text{V}$, kun virta on ${{i2}}\,\text{A}$.
- Kysymys: Mikä on sisäinen resistanssi?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U_1={{u1}}\,\text{V}$, $I_1={{i1}}\,\text{A}$, $U_2={{u2}}\,\text{V}$ ja $I_2={{i2}}\,\text{A}$. Kysytty: $R_\text{s}$.
  2. **Periaate.** Napajännite pienenee virran kasvaessa, koska sisäisessä resistanssissa on jännitehäviö.
  3. **Kaava.** $R_\text{s}=-\dfrac{\Delta U}{\Delta I}=\dfrac{U_1-U_2}{I_2-I_1}$
  4. **Muunnos.** Muunnoksia ei tarvita.
  5. **Sijoitus.** $R_\text{s}=\dfrac{ {{u1}}\,\text{V}-{{u2}}\,\text{V} }{ {{i2}}\,\text{A}-{{i1}}\,\text{A} }$
  6. **Vastaus.** $R_\text{s}={{a}}\,\Omega$. Jännite-erossa on kaksi merkitsevää numeroa, joten vastauksessa on kaksi.
  7. **Järkevyys.** Sisäinen resistanssi on paristoissa tyypillisesti murto-osia ohmista tai muutama ohmi, ja lähdejännite on hieman napajännitettä suurempi.
- Virhepalautteet:
  - `resistanssi-osamaara`: Yksittäisen mittauksen $U:I$ on kuorman resistanssi. Käytä jännitteen ja virran muutoksia.
  - `resistanssi-kaanteis`: Osamäärä on väärin päin: jännitteen muutos jaetaan virran muutoksella.

**English: esimerkki.** The terminal voltage of an AA cell is $1.48\,\text{V}$ at a current of $0.200\,\text{A}$ and $1.24\,\text{V}$ at $0.800\,\text{A}$. What is the internal resistance? → **0.40 Ω**

- Tilanne: (aa) The terminal voltage of an AA cell is ${{u1}}\,\text{V}$ at a current of ${{i1}}\,\text{A}$ and ${{u2}}\,\text{V}$ at ${{i2}}\,\text{A}$. / (yhdeksan) The terminal voltage of a nine-volt battery is ${{u1}}\,\text{V}$ at a current of ${{i1}}\,\text{A}$ and ${{u2}}\,\text{V}$ at ${{i2}}\,\text{A}$.
- Kysymys: What is the internal resistance?
- Ratkaisu:
  1. **Given and asked.** Given: $U_1={{u1}}\,\text{V}$, $I_1={{i1}}\,\text{A}$, $U_2={{u2}}\,\text{V}$ and $I_2={{i2}}\,\text{A}$. Asked: $R_\text{s}$.
  2. **Principle.** The terminal voltage falls as the current grows, because of the voltage drop in the internal resistance.
  3. **Formula.** $R_\text{s}=-\dfrac{\Delta U}{\Delta I}=\dfrac{U_1-U_2}{I_2-I_1}$
  4. **Conversion.** No conversions are needed.
  5. **Substitution.** $R_\text{s}=\dfrac{ {{u1}}\,\text{V}-{{u2}}\,\text{V} }{ {{i2}}\,\text{A}-{{i1}}\,\text{A} }$
  6. **Answer.** $R_\text{s}={{a}}\,\Omega$. The voltage difference has two significant figures, so the answer has two.
  7. **Check.** A cell's internal resistance is typically a fraction of an ohm to a few ohms, and the emf is a little above the terminal voltage.
- Virhepalautteet:
  - `resistanssi-osamaara`: $U:I$ of one reading is the resistance of the load. Use the changes of voltage and current.
  - `resistanssi-kaanteis`: The fraction is upside down: divide the change of voltage by the change of current.

**Selkosuomi: esimerkki.** AA-pariston napojen jännite on $1{,}48\,\text{V}$, kun virta on $0{,}200\,\text{A}$. Kun virta on $0{,}800\,\text{A}$, jännite on $1{,}24\,\text{V}$. Mikä on sisäinen resistanssi? → **0{,}40 Ω**

- Tilanne: (aa) AA-pariston napojen jännite on ${{u1}}\,\text{V}$, kun virta on ${{i1}}\,\text{A}$. Kun virta on ${{i2}}\,\text{A}$, jännite on ${{u2}}\,\text{V}$. / (yhdeksan) 9 voltin pariston napojen jännite on ${{u1}}\,\text{V}$, kun virta on ${{i1}}\,\text{A}$. Kun virta on ${{i2}}\,\text{A}$, jännite on ${{u2}}\,\text{V}$.
- Kysymys: Mikä on sisäinen resistanssi?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U_1={{u1}}\,\text{V}$, $I_1={{i1}}\,\text{A}$, $U_2={{u2}}\,\text{V}$ ja $I_2={{i2}}\,\text{A}$. Kysytään: $R_\text{s}$.
  2. **Idea.** Kun virta kasvaa, pariston napojen jännite pienenee. Syy on pariston sisäinen resistanssi.
  3. **Kaava.** $R_\text{s}=-\dfrac{\Delta U}{\Delta I}=\dfrac{U_1-U_2}{I_2-I_1}$
  4. **Yksiköt.** Yksiköitä ei tarvitse muuttaa.
  5. **Sijoita.** $R_\text{s}=\dfrac{ {{u1}}\,\text{V}-{{u2}}\,\text{V} }{ {{i2}}\,\text{A}-{{i1}}\,\text{A} }$
  6. **Vastaus.** $R_\text{s}={{a}}\,\Omega$. Vastauksessa on kaksi merkitsevää numeroa.
  7. **Tarkista.** Lähdejännite on vähän suurempi kuin napajännite.
- Virhepalautteet:
  - `resistanssi-osamaara`: Yhden mittauksen $U:I$ on kuorman resistanssi. Käytä muutoksia: jännite-ero jaettuna virta-erolla.
  - `resistanssi-kaanteis`: Jaa jännite-ero virta-erolla.

### Variantti `lahdejannite`

**Suomi: esimerkki.** AA-pariston napajännite on $1{,}48\,\text{V}$, kun virta on $0{,}200\,\text{A}$, ja $1{,}24\,\text{V}$, kun virta on $0{,}800\,\text{A}$. Mikä on lähdejännite? → **1{,}56 V**

- Tilanne: (aa) AA-pariston napajännite on ${{u1}}\,\text{V}$, kun virta on ${{i1}}\,\text{A}$, ja ${{u2}}\,\text{V}$, kun virta on ${{i2}}\,\text{A}$. / (yhdeksan) Yhdeksän voltin pariston napajännite on ${{u1}}\,\text{V}$, kun virta on ${{i1}}\,\text{A}$, ja ${{u2}}\,\text{V}$, kun virta on ${{i2}}\,\text{A}$.
- Kysymys: Mikä on lähdejännite?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U_1={{u1}}\,\text{V}$, $I_1={{i1}}\,\text{A}$, $U_2={{u2}}\,\text{V}$ ja $I_2={{i2}}\,\text{A}$. Kysytty: $E$.
  2. **Periaate.** Napajännite pienenee virran kasvaessa, koska sisäisessä resistanssissa on jännitehäviö.
  3. **Kaava.** $E=U_1+R_\text{s}I_1=U_1+\dfrac{U_1-U_2}{I_2-I_1}\,I_1$
  4. **Muunnos.** Muunnoksia ei tarvita.
  5. **Sijoitus.** $E={{u1}}\,\text{V}+\dfrac{({{u1}}-{{u2}})\,\text{V}}{({{i2}}-{{i1}})\,\text{A}}\cdot {{i1}}\,\text{A}$
  6. **Vastaus.** $E={{a}}\,\text{V}$.
  7. **Järkevyys.** Sisäinen resistanssi on paristoissa tyypillisesti murto-osia ohmista tai muutama ohmi, ja lähdejännite on hieman napajännitettä suurempi.
- Virhepalautteet:
  - `lahdejannite-etumerkki`: Lähdejännite on suurempi kuin napajännite: $E=U+R_\text{s}I$.

**English: esimerkki.** The terminal voltage of an AA cell is $1.48\,\text{V}$ at a current of $0.200\,\text{A}$ and $1.24\,\text{V}$ at $0.800\,\text{A}$. What is the source voltage (emf)? → **1.56 V**

- Tilanne: (aa) The terminal voltage of an AA cell is ${{u1}}\,\text{V}$ at a current of ${{i1}}\,\text{A}$ and ${{u2}}\,\text{V}$ at ${{i2}}\,\text{A}$. / (yhdeksan) The terminal voltage of a nine-volt battery is ${{u1}}\,\text{V}$ at a current of ${{i1}}\,\text{A}$ and ${{u2}}\,\text{V}$ at ${{i2}}\,\text{A}$.
- Kysymys: What is the source voltage (emf)?
- Ratkaisu:
  1. **Given and asked.** Given: $U_1={{u1}}\,\text{V}$, $I_1={{i1}}\,\text{A}$, $U_2={{u2}}\,\text{V}$ and $I_2={{i2}}\,\text{A}$. Asked: $E$.
  2. **Principle.** The terminal voltage falls as the current grows, because of the voltage drop in the internal resistance.
  3. **Formula.** $E=U_1+R_\text{s}I_1=U_1+\dfrac{U_1-U_2}{I_2-I_1}\,I_1$
  4. **Conversion.** No conversions are needed.
  5. **Substitution.** $E={{u1}}\,\text{V}+\dfrac{({{u1}}-{{u2}})\,\text{V}}{({{i2}}-{{i1}})\,\text{A}}\cdot {{i1}}\,\text{A}$
  6. **Answer.** $E={{a}}\,\text{V}$.
  7. **Check.** A cell's internal resistance is typically a fraction of an ohm to a few ohms, and the emf is a little above the terminal voltage.
- Virhepalautteet:
  - `lahdejannite-etumerkki`: The emf is larger than the terminal voltage: $E=U+R_\text{s}I$.

**Selkosuomi: esimerkki.** AA-pariston napojen jännite on $1{,}48\,\text{V}$, kun virta on $0{,}200\,\text{A}$. Kun virta on $0{,}800\,\text{A}$, jännite on $1{,}24\,\text{V}$. Mikä on lähdejännite? → **1{,}56 V**

- Tilanne: (aa) AA-pariston napojen jännite on ${{u1}}\,\text{V}$, kun virta on ${{i1}}\,\text{A}$. Kun virta on ${{i2}}\,\text{A}$, jännite on ${{u2}}\,\text{V}$. / (yhdeksan) 9 voltin pariston napojen jännite on ${{u1}}\,\text{V}$, kun virta on ${{i1}}\,\text{A}$. Kun virta on ${{i2}}\,\text{A}$, jännite on ${{u2}}\,\text{V}$.
- Kysymys: Mikä on lähdejännite?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U_1={{u1}}\,\text{V}$, $I_1={{i1}}\,\text{A}$, $U_2={{u2}}\,\text{V}$ ja $I_2={{i2}}\,\text{A}$. Kysytään: $E$.
  2. **Idea.** Kun virta kasvaa, pariston napojen jännite pienenee. Syy on pariston sisäinen resistanssi.
  3. **Kaava.** $E=U_1+R_\text{s}I_1=U_1+\dfrac{U_1-U_2}{I_2-I_1}\,I_1$
  4. **Yksiköt.** Yksiköitä ei tarvitse muuttaa.
  5. **Sijoita.** $E={{u1}}\,\text{V}+\dfrac{({{u1}}-{{u2}})\,\text{V}}{({{i2}}-{{i1}})\,\text{A}}\cdot {{i1}}\,\text{A}$
  6. **Vastaus.** $E={{a}}\,\text{V}$.
  7. **Tarkista.** Lähdejännite on vähän suurempi kuin napajännite.
- Virhepalautteet:
  - `lahdejannite-etumerkki`: Lisää häviö napajännitteeseen: $E=U+R_\text{s}I$.

## 10. Jännitteen antama energia (fy6-12)

Suomi: Jännitteen antama energia · English: Energy from a voltage · Selkosuomi: Energia jännitteestä

![Piirros: kaksi vastakkaisesti varattua levyä, niiden välissä kenttäviivat ja positiivinen hiukkanen.](../../../assets/pics/fy6/rutiini-kentta.png)

### Variantti `ioni`

**Suomi: esimerkki.** Alfahiukkanen (varaus $2e$) kiihdytetään levosta jännitteellä $2{,}50\,\text{kV}$. Kuinka suuren liike-energian se saa kiloelektronivoltteina? → **5{,}00 keV**

- Tilanne: (alfa) Alfahiukkanen (varaus $2e$) kiihdytetään levosta jännitteellä ${{U}}\,\text{kV}$. / (ioni) Ioni, jonka varaus on $3e$, kiihdytetään levosta jännitteellä ${{U}}\,\text{kV}$.
- Kysymys: Kuinka suuren liike-energian se saa kiloelektronivoltteina?
- Kuvan vaihtoteksti: Piirros: kaksi vastakkaisesti varattua levyä, niiden välissä kenttäviivat ja positiivinen hiukkanen.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{kV}$ ja varaus $q={{q}}e$. Kysytty: liike-energia.
  2. **Periaate.** Sähkökentän tekemä työ muuttuu hiukkasen liike-energiaksi.
  3. **Kaava.** $\Delta E=qU$
  4. **Muunnos.** $1\,\text{keV}$ on energia, jonka varaus $e$ saa jännitteestä $1\,\text{kV}$.
  5. **Sijoitus.** $\Delta E={{q}}e\cdot {{U}}\,\text{kV}$
  6. **Vastaus.** $\Delta E={{a}}\,\text{keV}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Energia on verrannollinen sekä varaukseen että jännitteeseen.
- Virhepalautteet:
  - `ioni-yksi-e`: Hiukkasen varaus on useita alkeisvarauksia, ei yksi.
  - `ioni-kv`: Tämä on elektronivoltteina. Kysytään kiloelektronivoltteja.

**English: esimerkki.** An alpha particle (charge $2e$) is accelerated from rest through a voltage of $2.50\,\text{kV}$. How much kinetic energy does it gain, in kiloelectronvolts? → **5.00 keV**

- Tilanne: (alfa) An alpha particle (charge $2e$) is accelerated from rest through a voltage of ${{U}}\,\text{kV}$. / (ioni) An ion with charge $3e$ is accelerated from rest through a voltage of ${{U}}\,\text{kV}$.
- Kysymys: How much kinetic energy does it gain, in kiloelectronvolts?
- Kuvan vaihtoteksti: Drawing: two oppositely charged plates with field lines and a positive particle between them.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{kV}$ and charge $q={{q}}e$. Asked: the kinetic energy.
  2. **Principle.** The work done by the electric field becomes the particle's kinetic energy.
  3. **Formula.** $\Delta E=qU$
  4. **Conversion.** $1\,\text{keV}$ is the energy a charge $e$ gains through $1\,\text{kV}$.
  5. **Substitution.** $\Delta E={{q}}e\cdot {{U}}\,\text{kV}$
  6. **Answer.** $\Delta E={{a}}\,\text{keV}$. The data give the answer {{sn}} significant figures.
  7. **Check.** The energy is proportional to both the charge and the voltage.
- Virhepalautteet:
  - `ioni-yksi-e`: The particle carries several elementary charges, not one.
  - `ioni-kv`: This is in electronvolts. The question asks for kiloelectronvolts.

**Selkosuomi: esimerkki.** Alfahiukkanen (sen varaus on $2e$) on aluksi paikallaan. Jännite $2{,}50\,\text{kV}$ saa sen liikkeelle. Kuinka suuri liike-energia sille tulee? Vastaa kiloelektronivoltteina (keV). → **5{,}00 keV**

- Tilanne: (alfa) Alfahiukkanen (sen varaus on $2e$) on aluksi paikallaan. Jännite ${{U}}\,\text{kV}$ saa sen liikkeelle. / (ioni) Ioni (sen varaus on $3e$) on aluksi paikallaan. Jännite ${{U}}\,\text{kV}$ saa sen liikkeelle.
- Kysymys: Kuinka suuri liike-energia sille tulee? Vastaa kiloelektronivoltteina (keV).
- Kuvan vaihtoteksti: Kuvassa on kaksi varattua levyä. Niiden välissä on positiivinen hiukkanen.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{kV}$ ja varaus $q={{q}}e$. Kysytään: liike-energia.
  2. **Idea.** Sähkökenttä tekee työtä, ja hiukkanen saa liike-energiaa.
  3. **Kaava.** $\Delta E=qU$
  4. **Yksiköt.** Kun varaus $e$ kulkee jännitteen $1\,\text{kV}$, se saa energian $1\,\text{keV}$.
  5. **Sijoita.** $\Delta E={{q}}e\cdot {{U}}\,\text{kV}$
  6. **Vastaus.** $\Delta E={{a}}\,\text{keV}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Suurempi jännite antaa enemmän energiaa.
- Virhepalautteet:
  - `ioni-yksi-e`: Varaus on monta kertaa $e$, ei yksi.
  - `ioni-kv`: Tämä on eV. Vastaa keV.

### Variantti `pallo`

**Suomi: esimerkki.** Pieni pallo, jonka varaus on $+25{,}0\,\text{nC}$, siirtyy levyltä toiselle, kun levyjen jännite on $3{,}20\,\text{kV}$. Kuinka suuren työn sähkökenttä tekee palloon? Vastaa mikrojouleina. → **80{,}0 µJ**

- Tilanne: Pieni pallo, jonka varaus on $+{{Q}}\,\text{nC}$, siirtyy levyltä toiselle, kun levyjen jännite on ${{U}}\,\text{kV}$.
- Kysymys: Kuinka suuren työn sähkökenttä tekee palloon? Vastaa mikrojouleina.
- Kuvan vaihtoteksti: Piirros: kaksi vastakkaisesti varattua levyä, niiden välissä kenttäviivat ja positiivinen hiukkanen.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $q={{Q}}\,\text{nC}$ ja $U={{U}}\,\text{kV}$. Kysytty: työ $W$.
  2. **Periaate.** Sähkökentän tekemä työ on varauksen ja jännitteen tulo.
  3. **Kaava.** $W=qU$
  4. **Muunnos.** $1\,\text{nC}\cdot 1\,\text{kV}=10^{-9}\,\text{C}\cdot 10^{3}\,\text{V}=1\,\mu\text{J}$
  5. **Sijoitus.** $W={{Q}}\,\text{nC}\cdot {{U}}\,\text{kV}$
  6. **Vastaus.** $W={{a}}\,\mu\text{J}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Pieni varaus antaa pienen työn, vaikka jännite on suuri.
- Virhepalautteet:
  - `pallo-jako`: Varaus on jaettu jännitteellä. Työ on $W=qU$.

**English: esimerkki.** A small ball with charge $+25.0\,\text{nC}$ moves from one plate to the other when the voltage between the plates is $3.20\,\text{kV}$. How much work does the electric field do on the ball? Answer in microjoules. → **80.0 µJ**

- Tilanne: A small ball with charge $+{{Q}}\,\text{nC}$ moves from one plate to the other when the voltage between the plates is ${{U}}\,\text{kV}$.
- Kysymys: How much work does the electric field do on the ball? Answer in microjoules.
- Kuvan vaihtoteksti: Drawing: two oppositely charged plates with field lines and a positive particle between them.
- Ratkaisu:
  1. **Given and asked.** Given: $q={{Q}}\,\text{nC}$ and $U={{U}}\,\text{kV}$. Asked: the work $W$.
  2. **Principle.** The work done by the field is charge times voltage.
  3. **Formula.** $W=qU$
  4. **Conversion.** $1\,\text{nC}\cdot 1\,\text{kV}=10^{-9}\,\text{C}\cdot 10^{3}\,\text{V}=1\,\mu\text{J}$
  5. **Substitution.** $W={{Q}}\,\text{nC}\cdot {{U}}\,\text{kV}$
  6. **Answer.** $W={{a}}\,\mu\text{J}$. The data give the answer {{sn}} significant figures.
  7. **Check.** A small charge gives little work even at a high voltage.
- Virhepalautteet:
  - `pallo-jako`: The charge was divided by the voltage. The work is $W=qU$.

**Selkosuomi: esimerkki.** Pienen pallon varaus on $+25{,}0\,\text{nC}$. Se siirtyy levyltä toiselle. Levyjen jännite on $3{,}20\,\text{kV}$. Kuinka suuren työn sähkökenttä tekee? Vastaa mikrojouleina. → **80{,}0 µJ**

- Tilanne: Pienen pallon varaus on $+{{Q}}\,\text{nC}$. Se siirtyy levyltä toiselle. Levyjen jännite on ${{U}}\,\text{kV}$.
- Kysymys: Kuinka suuren työn sähkökenttä tekee? Vastaa mikrojouleina.
- Kuvan vaihtoteksti: Kuvassa on kaksi varattua levyä. Niiden välissä on positiivinen hiukkanen.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $q={{Q}}\,\text{nC}$ ja $U={{U}}\,\text{kV}$. Kysytään: työ $W$.
  2. **Idea.** Työ on varaus kertaa jännite.
  3. **Kaava.** $W=qU$
  4. **Yksiköt.** $1\,\text{nC}\cdot 1\,\text{kV}=10^{-9}\,\text{C}\cdot 10^{3}\,\text{V}=1\,\mu\text{J}$
  5. **Sijoita.** $W={{Q}}\,\text{nC}\cdot {{U}}\,\text{kV}$
  6. **Vastaus.** $W={{a}}\,\mu\text{J}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Vastauksen yksikkö on mikrojoule.
- Virhepalautteet:
  - `pallo-jako`: Kerro: $W=qU$.

## 11. Kondensaattorin varaus ja jännite (fy6-13)

Suomi: Kondensaattorin varaus ja jännite · English: Charge and voltage of a capacitor · Selkosuomi: Kondensaattori: varaus ja jännite

### Variantti `varaus`

**Suomi: esimerkki.** Kondensaattorin kapasitanssi on $470\,\mu\text{F}$, ja sen jännite on $7{,}60\,\text{V}$. Kuinka suuri on kondensaattorin varaus millicoulombeina? → **3{,}57 mC**

- Tilanne: Kondensaattorin kapasitanssi on ${{C}}\,\mu\text{F}$, ja sen jännite on ${{U}}\,\text{V}$.
- Kysymys: Kuinka suuri on kondensaattorin varaus millicoulombeina?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $C={{C}}\,\mu\text{F}$ ja $U={{U}}\,\text{V}$. Kysytty: varaus $Q$.
  2. **Periaate.** Kapasitanssi kertoo, kuinka paljon varausta kertyy yhtä volttia kohti.
  3. **Kaava.** $C=\dfrac{Q}{U}$, josta $Q=CU$.
  4. **Muunnos.** $1\,\mu\text{F}=10^{-6}\,\text{F}$
  5. **Sijoitus.** $Q={{C}}\cdot 10^{-6}\,\text{F}\cdot {{U}}\,\text{V}$
  6. **Vastaus.** $Q={{a}}\,\text{mC}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Suurempi jännite tuo levyille enemmän varausta.
- Virhepalautteet:
  - `varaus-mikro`: Etuliite $\mu$ jäi huomiotta: $1\,\mu\text{F}=10^{-6}\,\text{F}$.
  - `varaus-jako`: Kapasitanssi on jaettu jännitteellä. Varaus on $Q=CU$.

**English: esimerkki.** A capacitor has a capacitance of $470\,\mu\text{F}$ and a voltage of $7.60\,\text{V}$ across it. What is the charge of the capacitor in millicoulombs? → **3.57 mC**

- Tilanne: A capacitor has a capacitance of ${{C}}\,\mu\text{F}$ and a voltage of ${{U}}\,\text{V}$ across it.
- Kysymys: What is the charge of the capacitor in millicoulombs?
- Ratkaisu:
  1. **Given and asked.** Given: $C={{C}}\,\mu\text{F}$ and $U={{U}}\,\text{V}$. Asked: the charge $Q$.
  2. **Principle.** Capacitance tells how much charge is stored per volt.
  3. **Formula.** $C=\dfrac{Q}{U}$, so $Q=CU$.
  4. **Conversion.** $1\,\mu\text{F}=10^{-6}\,\text{F}$
  5. **Substitution.** $Q={{C}}\cdot 10^{-6}\,\text{F}\cdot {{U}}\,\text{V}$
  6. **Answer.** $Q={{a}}\,\text{mC}$. The data give the answer {{sn}} significant figures.
  7. **Check.** A higher voltage puts more charge on the plates.
- Virhepalautteet:
  - `varaus-mikro`: The prefix $\mu$ was ignored: $1\,\mu\text{F}=10^{-6}\,\text{F}$.
  - `varaus-jako`: The capacitance was divided by the voltage. The charge is $Q=CU$.

**Selkosuomi: esimerkki.** Kondensaattorin kapasitanssi on $470\,\mu\text{F}$. Jännite on $7{,}60\,\text{V}$. Kuinka suuri on varaus millicoulombeina? → **3{,}57 mC**

- Tilanne: Kondensaattorin kapasitanssi on ${{C}}\,\mu\text{F}$. Jännite on ${{U}}\,\text{V}$.
- Kysymys: Kuinka suuri on varaus millicoulombeina?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $C={{C}}\,\mu\text{F}$ ja $U={{U}}\,\text{V}$. Kysytään: varaus $Q$.
  2. **Idea.** Kapasitanssi kertoo, kuinka paljon varausta tulee yhtä volttia kohti.
  3. **Kaava.** $C=\dfrac{Q}{U}$, joten $Q=CU$.
  4. **Yksiköt.** $1\,\mu\text{F}=10^{-6}\,\text{F}$
  5. **Sijoita.** $Q={{C}}\cdot 10^{-6}\,\text{F}\cdot {{U}}\,\text{V}$
  6. **Vastaus.** $Q={{a}}\,\text{mC}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Suurempi jännite antaa suuremman varauksen.
- Virhepalautteet:
  - `varaus-mikro`: Muista etuliite $\mu$: $1\,\mu\text{F}=10^{-6}\,\text{F}$.
  - `varaus-jako`: Kerro: $Q=CU$.

### Variantti `kapasitanssi`

**Suomi: esimerkki.** Kondensaattorin varaus on $7{,}52\,\text{mC}$, kun sen jännite on $16{,}0\,\text{V}$. Mikä on kondensaattorin kapasitanssi mikrofaradeina? → **470 µF**

- Tilanne: Kondensaattorin varaus on ${{Q}}\,\text{mC}$, kun sen jännite on ${{U}}\,\text{V}$.
- Kysymys: Mikä on kondensaattorin kapasitanssi mikrofaradeina?
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $Q={{Q}}\,\text{mC}$ ja $U={{U}}\,\text{V}$. Kysytty: kapasitanssi $C$.
  2. **Periaate.** Kapasitanssi on varaus jaettuna jännitteellä.
  3. **Kaava.** $C=\dfrac{Q}{U}$
  4. **Muunnos.** $1\,\text{mC}=10^{-3}\,\text{C}$ ja $1\,\text{F}=10^{6}\,\mu\text{F}$
  5. **Sijoitus.** $C=\dfrac{ {{Q}}\cdot 10^{-3}\,\text{C} }{ {{U}}\,\text{V} }$
  6. **Vastaus.** $C={{a}}\,\mu\text{F}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Samalla jännitteellä suurempi varaus tarkoittaa suurempaa kapasitanssia.
- Virhepalautteet:
  - `kapasitanssi-kerto`: Varaus on kerrottu jännitteellä. Kapasitanssi on $C=Q:U$.
  - `kapasitanssi-milli`: Tulos on millifaradeina. Kysytään mikrofaradeja.

**English: esimerkki.** A capacitor holds a charge of $7.52\,\text{mC}$ at a voltage of $16.0\,\text{V}$. What is its capacitance in microfarads? → **470 µF**

- Tilanne: A capacitor holds a charge of ${{Q}}\,\text{mC}$ at a voltage of ${{U}}\,\text{V}$.
- Kysymys: What is its capacitance in microfarads?
- Ratkaisu:
  1. **Given and asked.** Given: $Q={{Q}}\,\text{mC}$ and $U={{U}}\,\text{V}$. Asked: the capacitance $C$.
  2. **Principle.** Capacitance is charge divided by voltage.
  3. **Formula.** $C=\dfrac{Q}{U}$
  4. **Conversion.** $1\,\text{mC}=10^{-3}\,\text{C}$ and $1\,\text{F}=10^{6}\,\mu\text{F}$
  5. **Substitution.** $C=\dfrac{ {{Q}}\cdot 10^{-3}\,\text{C} }{ {{U}}\,\text{V} }$
  6. **Answer.** $C={{a}}\,\mu\text{F}$. The data give the answer {{sn}} significant figures.
  7. **Check.** At the same voltage a larger charge means a larger capacitance.
- Virhepalautteet:
  - `kapasitanssi-kerto`: The charge was multiplied by the voltage. The capacitance is $C=Q:U$.
  - `kapasitanssi-milli`: The result is in millifarads. The question asks for microfarads.

**Selkosuomi: esimerkki.** Kondensaattorin varaus on $7{,}52\,\text{mC}$. Jännite on $16{,}0\,\text{V}$. Mikä on kapasitanssi mikrofaradeina? → **470 µF**

- Tilanne: Kondensaattorin varaus on ${{Q}}\,\text{mC}$. Jännite on ${{U}}\,\text{V}$.
- Kysymys: Mikä on kapasitanssi mikrofaradeina?
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $Q={{Q}}\,\text{mC}$ ja $U={{U}}\,\text{V}$. Kysytään: kapasitanssi $C$.
  2. **Idea.** Kapasitanssi on varaus jaettuna jännitteellä.
  3. **Kaava.** $C=\dfrac{Q}{U}$
  4. **Yksiköt.** $1\,\text{mC}=10^{-3}\,\text{C}$ ja $1\,\text{F}=10^{6}\,\mu\text{F}$
  5. **Sijoita.** $C=\dfrac{ {{Q}}\cdot 10^{-3}\,\text{C} }{ {{U}}\,\text{V} }$
  6. **Vastaus.** $C={{a}}\,\mu\text{F}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Yksikkö on mikrofaradi.
- Virhepalautteet:
  - `kapasitanssi-kerto`: Jaa: $C=Q:U$.
  - `kapasitanssi-milli`: Vastaa mikrofaradeina.

### Variantti `suurin-jannite`

**Suomi: esimerkki.** Paperieristeen paksuus on $0{,}050\,\text{mm}$ ja läpilyöntilujuus $16\,\text{MV/m}$. Millä jännitteellä eriste pettää? Vastaa kilovoltteina. → **0{,}80 kV**

- Tilanne: (paperi) Paperieristeen paksuus on ${{d}}\,\text{mm}$ ja läpilyöntilujuus ${{E}}\,\text{MV/m}$. / (lasi) Lasieristeen paksuus on ${{d}}\,\text{mm}$ ja läpilyöntilujuus ${{E}}\,\text{MV/m}$. / (teflon) Teflon-eristeen paksuus on ${{d}}\,\text{mm}$ ja läpilyöntilujuus ${{E}}\,\text{MV/m}$.
- Kysymys: Millä jännitteellä eriste pettää? Vastaa kilovoltteina.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $E_\text{max}={{E}}\,\text{MV/m}$ ja $d={{d}}\,\text{mm}$. Kysytty: läpilyöntijännite $U_\text{max}$.
  2. **Periaate.** Eriste pettää, kun kentänvoimakkuus ylittää läpilyöntilujuuden.
  3. **Kaava.** $U_\text{max}=E_\text{max}d$
  4. **Muunnos.** $1\,\text{MV/m}\cdot 1\,\text{mm}=10^{6}\,\tfrac{\text{V}}{\text{m}}\cdot 10^{-3}\,\text{m}=1\,\text{kV}$
  5. **Sijoitus.** $U_\text{max}={{E}}\,\text{MV/m}\cdot {{d}}\,\text{mm}$
  6. **Vastaus.** $U_\text{max}={{a}}\,\text{kV}$. Lähtöarvoissa on kaksi merkitsevää numeroa.
  7. **Järkevyys.** Paksumpi eriste kestää suuremman jännitteen.
- Virhepalautteet:
  - `suurin-jannite-jako`: Lujuus on jaettu paksuudella. Läpilyöntijännite on $U_\text{max}=E_\text{max}d$.
  - `suurin-jannite-mm`: Millimetrit on käytetty metreinä: $1\,\text{mm}=10^{-3}\,\text{m}$.

**English: esimerkki.** A paper dielectric is $0.050\,\text{mm}$ thick and its dielectric strength is $16\,\text{MV/m}$. At what voltage does the dielectric break down? Answer in kilovolts. → **0.80 kV**

- Tilanne: (paperi) A paper dielectric is ${{d}}\,\text{mm}$ thick and its dielectric strength is ${{E}}\,\text{MV/m}$. / (lasi) A glass dielectric is ${{d}}\,\text{mm}$ thick and its dielectric strength is ${{E}}\,\text{MV/m}$. / (teflon) A teflon dielectric is ${{d}}\,\text{mm}$ thick and its dielectric strength is ${{E}}\,\text{MV/m}$.
- Kysymys: At what voltage does the dielectric break down? Answer in kilovolts.
- Ratkaisu:
  1. **Given and asked.** Given: $E_\text{max}={{E}}\,\text{MV/m}$ and $d={{d}}\,\text{mm}$. Asked: the breakdown voltage $U_\text{max}$.
  2. **Principle.** The dielectric breaks down when the field exceeds its dielectric strength.
  3. **Formula.** $U_\text{max}=E_\text{max}d$
  4. **Conversion.** $1\,\text{MV/m}\cdot 1\,\text{mm}=10^{6}\,\tfrac{\text{V}}{\text{m}}\cdot 10^{-3}\,\text{m}=1\,\text{kV}$
  5. **Substitution.** $U_\text{max}={{E}}\,\text{MV/m}\cdot {{d}}\,\text{mm}$
  6. **Answer.** $U_\text{max}={{a}}\,\text{kV}$. The data have two significant figures.
  7. **Check.** A thicker dielectric withstands a higher voltage.
- Virhepalautteet:
  - `suurin-jannite-jako`: The strength was divided by the thickness. The breakdown voltage is $U_\text{max}=E_\text{max}d$.
  - `suurin-jannite-mm`: Millimetres were used as metres: $1\,\text{mm}=10^{-3}\,\text{m}$.

**Selkosuomi: esimerkki.** Paperieristeen paksuus on $0{,}050\,\text{mm}$. Se kestää enintään kentän $16\,\text{MV/m}$ (läpilyöntilujuus). Millä jännitteellä eriste pettää? Vastaa kilovoltteina. → **0{,}80 kV**

- Tilanne: (paperi) Paperieristeen paksuus on ${{d}}\,\text{mm}$. Se kestää enintään kentän ${{E}}\,\text{MV/m}$ (läpilyöntilujuus). / (lasi) Lasieristeen paksuus on ${{d}}\,\text{mm}$. Se kestää enintään kentän ${{E}}\,\text{MV/m}$ (läpilyöntilujuus). / (teflon) Teflon-eristeen paksuus on ${{d}}\,\text{mm}$. Se kestää enintään kentän ${{E}}\,\text{MV/m}$ (läpilyöntilujuus).
- Kysymys: Millä jännitteellä eriste pettää? Vastaa kilovoltteina.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $E_\text{max}={{E}}\,\text{MV/m}$ ja $d={{d}}\,\text{mm}$. Kysytään: läpilyöntijännite $U_\text{max}$ (jännite, jolla eriste pettää).
  2. **Idea.** Jos kenttä on liian suuri, eristeen läpi syntyy kipinä.
  3. **Kaava.** $U_\text{max}=E_\text{max}d$
  4. **Yksiköt.** $1\,\text{MV/m}\cdot 1\,\text{mm}=10^{6}\,\tfrac{\text{V}}{\text{m}}\cdot 10^{-3}\,\text{m}=1\,\text{kV}$
  5. **Sijoita.** $U_\text{max}={{E}}\,\text{MV/m}\cdot {{d}}\,\text{mm}$
  6. **Vastaus.** $U_\text{max}={{a}}\,\text{kV}$.
  7. **Tarkista.** Paksu eriste kestää enemmän.
- Virhepalautteet:
  - `suurin-jannite-jako`: Kerro: $U_\text{max}=E_\text{max}d$.
  - `suurin-jannite-mm`: Muuta millimetrit: $1\,\text{mm}=10^{-3}\,\text{m}$.

## 12. LEDin etuvastus (fy6-14)

Suomi: LEDin etuvastus · English: Series resistor of an LED · Selkosuomi: LEDin etuvastus

![Kytkentäkaavio: jännitelähde U, etuvastus R ja LED, jonka jännite on U_D, sarjassa.](../../../assets/pics/fy6/rutiini-etuvastus.png)

### Variantti `resistanssi`

**Suomi: esimerkki.** LED kytketään $9{,}00\,\text{V}$ lähteeseen. LEDin jännite on $2{,}00\,\text{V}$, ja virran pitää olla $15{,}0\,\text{mA}$. Kuinka suuri etuvastus tarvitaan? → **467 Ω**

- Tilanne: LED kytketään ${{U}}\,\text{V}$ lähteeseen. LEDin jännite on ${{ud}}\,\text{V}$, ja virran pitää olla ${{I}}\,\text{mA}$.
- Kysymys: Kuinka suuri etuvastus tarvitaan?
- Kuvan vaihtoteksti: Kytkentäkaavio: jännitelähde U, etuvastus R ja LED, jonka jännite on U_D, sarjassa.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$, $U_\text{D}={{ud}}\,\text{V}$ ja $I={{I}}\,\text{mA}$. Kysytty: resistanssi $R$.
  2. **Periaate.** Sarjakytkennässä lähteen jännite jakautuu vastukselle ja LEDille.
  3. **Kaava.** $U_R=U-U_\text{D}$ ja $R=\dfrac{U-U_\text{D}}{I}$
  4. **Muunnos.** $1\,\text{mA}=10^{-3}\,\text{A}$
  5. **Sijoitus.** $R=\dfrac{ {{U}}\,\text{V}-{{ud}}\,\text{V} }{ {{I}}\cdot 10^{-3}\,\text{A} }$
  6. **Vastaus.** $R={{a}}\,\Omega$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Vastukselle jäävä jännite on lähteen jännitettä pienempi.
- Virhepalautteet:
  - `resistanssi-ei-vahennysta`: LEDin jännite pitää vähentää lähteen jännitteestä: $U_R=U-U_\text{D}$.
  - `resistanssi-lisays`: LEDin jännite vähennetään, ei lisätä.

**English: esimerkki.** An LED is connected to a $9.00\,\text{V}$ source. The LED voltage is $2.00\,\text{V}$ and the current must be $15.0\,\text{mA}$. What series resistance is needed? → **467 Ω**

- Tilanne: An LED is connected to a ${{U}}\,\text{V}$ source. The LED voltage is ${{ud}}\,\text{V}$ and the current must be ${{I}}\,\text{mA}$.
- Kysymys: What series resistance is needed?
- Kuvan vaihtoteksti: Circuit diagram: a source U, a series resistor R and an LED with voltage U_D.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$, $U_\text{D}={{ud}}\,\text{V}$ and $I={{I}}\,\text{mA}$. Asked: the resistance $R$.
  2. **Principle.** In a series circuit the source voltage is shared between the resistor and the LED.
  3. **Formula.** $U_R=U-U_\text{D}$ and $R=\dfrac{U-U_\text{D}}{I}$
  4. **Conversion.** $1\,\text{mA}=10^{-3}\,\text{A}$
  5. **Substitution.** $R=\dfrac{ {{U}}\,\text{V}-{{ud}}\,\text{V} }{ {{I}}\cdot 10^{-3}\,\text{A} }$
  6. **Answer.** $R={{a}}\,\Omega$. The data give the answer {{sn}} significant figures.
  7. **Check.** The voltage across the resistor is smaller than the source voltage.
- Virhepalautteet:
  - `resistanssi-ei-vahennysta`: Subtract the LED voltage from the source voltage: $U_R=U-U_\text{D}$.
  - `resistanssi-lisays`: The LED voltage is subtracted, not added.

**Selkosuomi: esimerkki.** LED (valoa antava diodi) kytketään $9{,}00\,\text{V}$ lähteeseen. LEDin jännite on $2{,}00\,\text{V}$. Virran pitää olla $15{,}0\,\text{mA}$. Kuinka suuri vastus tarvitaan? → **467 Ω**

- Tilanne: LED (valoa antava diodi) kytketään ${{U}}\,\text{V}$ lähteeseen. LEDin jännite on ${{ud}}\,\text{V}$. Virran pitää olla ${{I}}\,\text{mA}$.
- Kysymys: Kuinka suuri vastus tarvitaan?
- Kuvan vaihtoteksti: Piirikaavio. Lähde U, vastus R ja LED ovat sarjassa.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$, $U_\text{D}={{ud}}\,\text{V}$ ja $I={{I}}\,\text{mA}$. Kysytään: resistanssi $R$.
  2. **Idea.** Lähteen jännite jakautuu vastukselle ja LEDille.
  3. **Kaava.** $U_R=U-U_\text{D}$ ja $R=\dfrac{U-U_\text{D}}{I}$
  4. **Yksiköt.** $1\,\text{mA}=10^{-3}\,\text{A}$
  5. **Sijoita.** $R=\dfrac{ {{U}}\,\text{V}-{{ud}}\,\text{V} }{ {{I}}\cdot 10^{-3}\,\text{A} }$
  6. **Vastaus.** $R={{a}}\,\Omega$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Ilman vastusta virta olisi liian suuri.
- Virhepalautteet:
  - `resistanssi-ei-vahennysta`: Vähennä ensin LEDin jännite: $U_R=U-U_\text{D}$.
  - `resistanssi-lisays`: Vähennä, älä lisää.

### Variantti `virta`

**Suomi: esimerkki.** LED ja $470\,\Omega$ etuvastus on kytketty sarjaan $9{,}00\,\text{V}$ lähteeseen. LEDin jännite on $2{,}00\,\text{V}$. Kuinka suuri virta LEDin läpi kulkee milliampeereina? → **14{,}9 mA**

- Tilanne: LED ja ${{R}}\,\Omega$ etuvastus on kytketty sarjaan ${{U}}\,\text{V}$ lähteeseen. LEDin jännite on ${{ud}}\,\text{V}$.
- Kysymys: Kuinka suuri virta LEDin läpi kulkee milliampeereina?
- Kuvan vaihtoteksti: Kytkentäkaavio: jännitelähde U, etuvastus R ja LED, jonka jännite on U_D, sarjassa.
- Ratkaisu:
  1. **Annettu ja kysytty.** Annettu: $U={{U}}\,\text{V}$, $U_\text{D}={{ud}}\,\text{V}$ ja $R={{R}}\,\Omega$. Kysytty: virta $I$.
  2. **Periaate.** Vastuksen jännite on lähteen jännite miinus LEDin jännite, ja sarjassa virta on sama.
  3. **Kaava.** $I=\dfrac{U-U_\text{D}}{R}$
  4. **Muunnos.** $1\,\text{A}=1000\,\text{mA}$
  5. **Sijoitus.** $I=\dfrac{ {{U}}\,\text{V}-{{ud}}\,\text{V} }{ {{R}}\,\Omega }$
  6. **Vastaus.** $I={{a}}\,\text{mA}$. Lähtöarvojen mukaan vastauksessa on {{sn}} merkitsevää numeroa.
  7. **Järkevyys.** Suurempi vastus pienentää virtaa.
- Virhepalautteet:
  - `virta-ei-vahennysta`: Vähennä LEDin jännite ennen jakamista.

**English: esimerkki.** An LED and a $470\,\Omega$ series resistor are connected to a $9.00\,\text{V}$ source. The LED voltage is $2.00\,\text{V}$. What current flows through the LED, in milliamperes? → **14.9 mA**

- Tilanne: An LED and a ${{R}}\,\Omega$ series resistor are connected to a ${{U}}\,\text{V}$ source. The LED voltage is ${{ud}}\,\text{V}$.
- Kysymys: What current flows through the LED, in milliamperes?
- Kuvan vaihtoteksti: Circuit diagram: a source U, a series resistor R and an LED with voltage U_D.
- Ratkaisu:
  1. **Given and asked.** Given: $U={{U}}\,\text{V}$, $U_\text{D}={{ud}}\,\text{V}$ and $R={{R}}\,\Omega$. Asked: the current $I$.
  2. **Principle.** The resistor voltage is the source voltage minus the LED voltage, and the current is the same in series.
  3. **Formula.** $I=\dfrac{U-U_\text{D}}{R}$
  4. **Conversion.** $1\,\text{A}=1000\,\text{mA}$
  5. **Substitution.** $I=\dfrac{ {{U}}\,\text{V}-{{ud}}\,\text{V} }{ {{R}}\,\Omega }$
  6. **Answer.** $I={{a}}\,\text{mA}$. The data give the answer {{sn}} significant figures.
  7. **Check.** A larger resistor gives a smaller current.
- Virhepalautteet:
  - `virta-ei-vahennysta`: Subtract the LED voltage before dividing.

**Selkosuomi: esimerkki.** LED ja vastus $470\,\Omega$ ovat sarjassa. Lähde on $9{,}00\,\text{V}$, ja LEDin jännite on $2{,}00\,\text{V}$. Kuinka suuri virta kulkee LEDin läpi? Vastaa milliampeereina. → **14{,}9 mA**

- Tilanne: LED ja vastus ${{R}}\,\Omega$ ovat sarjassa. Lähde on ${{U}}\,\text{V}$, ja LEDin jännite on ${{ud}}\,\text{V}$.
- Kysymys: Kuinka suuri virta kulkee LEDin läpi? Vastaa milliampeereina.
- Kuvan vaihtoteksti: Piirikaavio. Lähde U, vastus R ja LED ovat sarjassa.
- Ratkaisu:
  1. **Mitä tiedät ja mitä kysytään.** Tiedät: $U={{U}}\,\text{V}$, $U_\text{D}={{ud}}\,\text{V}$ ja $R={{R}}\,\Omega$. Kysytään: virta $I$.
  2. **Idea.** Vastuksen jännite on lähteen jännite miinus LEDin jännite.
  3. **Kaava.** $I=\dfrac{U-U_\text{D}}{R}$
  4. **Yksiköt.** $1\,\text{A}=1000\,\text{mA}$
  5. **Sijoita.** $I=\dfrac{ {{U}}\,\text{V}-{{ud}}\,\text{V} }{ {{R}}\,\Omega }$
  6. **Vastaus.** $I={{a}}\,\text{mA}$. Vastauksessa on {{sn}} merkitsevää numeroa, kuten lähtöarvoissa.
  7. **Tarkista.** Suuri vastus antaa pienen virran.
- Virhepalautteet:
  - `virta-ei-vahennysta`: Vähennä ensin LEDin jännite.

